#!/usr/bin/env python3
"""Routing dashboard v1: one box, routes each task to Claude or Gemini, logs every run.

Run:       python3 ai-research-workflow/dashboard/app.py        -> http://127.0.0.1:8765
Self-test: python3 ai-research-workflow/dashboard/app.py --selftest
Rules come from agents/ROUTING.md (Gemini section). Gemini = unmodified `agy --print` via bin/gem, one call per task
(permitted by Antigravity Additional Terms s.6, checked 2 Dec 2026); never a proxy, never reuses its sign-in.
Stdlib only, localhost only, no secrets. Logs: dashboard/logs/runs.jsonl (git-ignored: holds task text).
"""
import json, os, re, subprocess, sys, time
from datetime import datetime
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.path.dirname(REPO)
GEM = os.environ.get("GEM_BIN", os.path.join(REPO, "bin", "gem"))
CLAUDE = os.environ.get("CLAUDE_BIN", "/usr/local/bin/claude")
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-fable-5-2")
LOG = os.path.join(REPO, "dashboard", "logs", "runs.jsonl")
PORT = int(os.environ.get("PORT", "8765"))

# (task type, route, keyword regex). Claude-only rules are checked first, so they win any overlap.
RULES = [
    ("voice/application", "claude", r"cover letter|application|apply|cv\b|linkedin|email|message to|in my voice|draft .*(post|note|letter)|hirevue|interview answer"),
    ("thesis/pitch/valuation", "claude", r"thesis|pitch|valuation|\bdcf\b|comps|target price|research note|markets note|trade idea"),
    ("browser/mac", "claude", r"browser|chrome|my mac|desktop|calendar|book |fill (in|out)|submit"),
    ("red-team/second opinion", "gemini", r"red[- ]?team|second opinion|stress[- ]?test|poke holes|critique|review .* as"),
    ("web fact-check", "gemini", r"fact[- ]?check|verify|check (the )?(numbers|figures|levels|claims)|latest (level|price|yield)"),
    ("google account search", "gemini", r"gmail|google drive|\bdrive\b|inbox|[personal Google account]"),
    ("bulk vault reading", "gemini", r"across (the )?vault|all (my )?notes|bulk|list (all|every)|summari[sz]e (the |all )?(notes|folder|pdfs?)|read (all|every)"),
]


def route(task):
    t = task.lower()
    for kind, dest, rx in RULES:
        m = re.search(rx, t)
        if m:
            return dest, kind, f'"{m.group(0)}" matched {kind} -> {dest.title()} (ROUTING.md)'
    return "claude", "general", "no rule matched -> Claude (default: judgement work stays on Claude)"


def run_cmd(argv, timeout):
    t0 = time.time()
    try:
        r = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=VAULT, stdin=subprocess.DEVNULL)
        out = (r.stdout or "").strip()
        ok = r.returncode == 0 and bool(out) and "authentication required" not in out.lower()
        err = "" if ok else f"rc={r.returncode} {(r.stderr or out or 'empty output').strip()[:300]}"
    except subprocess.TimeoutExpired:
        out, ok, err = "", False, f"timed out after {timeout}s"
    except FileNotFoundError as e:
        out, ok, err = "", False, f"not found: {e}"
    return ok, out, err, round(time.time() - t0, 1)


def ask_claude(prompt, timeout=600):
    return run_cmd([CLAUDE, "-p", "--model", CLAUDE_MODEL, prompt], timeout)


def ask_gemini(prompt, timeout=420):
    return run_cmd([GEM, prompt], timeout)


def claude_check(task, answer):
    q = ("You are checking another model's answer. Task:\n" + task + "\n\nAnswer:\n" + answer[:6000] +
         "\n\nReply with one line only: PASS or FAIL, a colon, then the main reason (under 20 words). "
         "FAIL if it dodges the task, invents figures without a source, or is empty.")
    ok, out, err, _ = ask_claude(q, timeout=180)
    if not ok:
        return "n/a", f"check failed: {err}"
    line = out.strip().splitlines()[0]
    return ("pass" if line.upper().startswith("PASS") else "fail"), line


def do_task(task, override="auto", check=True):
    dest, kind, reason = route(task)
    if override in ("claude", "gemini") and override != dest:
        reason = f"override by Max: {dest} -> {override} (rule said: {reason})"
        dest = override
    rec = {"ts": datetime.now().isoformat(timespec="seconds"), "task_type": kind, "route": dest,
           "reason": reason, "task": task[:500], "fallback": False}
    if dest == "gemini":
        ok, out, err, secs = ask_gemini(task)
        rec.update(gemini_ok=ok, gemini_seconds=secs, gemini_error=err or None)
        if not ok:
            rec.update(fallback=True, route_final="claude",
                       reason=reason + f" | Gemini failed ({err}) -> auto-fallback to Claude")
            ok, out, err, secs2 = ask_claude(task)
            secs = round(secs + secs2, 1)
            rec.update(check="n/a", check_note="Claude answered (fallback)")
        else:
            rec["route_final"] = "gemini"
            if check:
                rec["check"], rec["check_note"] = claude_check(task, out)
            else:
                rec.update(check="skipped", check_note="")
    else:
        ok, out, err, secs = ask_claude(task)
        rec.update(route_final="claude", check="n/a", check_note="Claude route: no cross-check")
    rec.update(ok=ok, seconds=secs, error=err or None, answer_chars=len(out))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec, out


def recent(n=15):
    if not os.path.exists(LOG):
        return []
    return [json.loads(l) for l in open(LOG).read().splitlines()[-n:]][::-1]


PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>Claude x Gemini router</title>
<style>body{font:15px -apple-system,system-ui,sans-serif;max-width:980px;margin:32px auto;padding:0 16px;color:#1d1d1f}
textarea{width:100%;height:110px;font:inherit;padding:10px;border:1px solid #ccc;border-radius:8px}
button,select{font:inherit;padding:7px 14px;border-radius:8px;border:1px solid #bbb;background:#fff;cursor:pointer}
button.go{background:#1d1d1f;color:#fff;border-color:#1d1d1f}#why{color:#555;margin:8px 0}
pre{white-space:pre-wrap;background:#f6f6f7;padding:14px;border-radius:8px;max-height:480px;overflow:auto}
table{border-collapse:collapse;width:100%;font-size:13px}td,th{border-bottom:1px solid #eee;padding:5px;text-align:left}
.claude{color:#b4552d}.gemini{color:#1a62d6}</style></head><body>
<h2>Claude x Gemini router</h2>
<textarea id="t" placeholder="Describe the task..."></textarea>
<div id="why">Routing appears here as you type.</div>
<select id="o"><option value="auto">Auto route</option><option value="claude">Force Claude</option><option value="gemini">Force Gemini</option></select>
<label><input type="checkbox" id="c" checked> Claude checks Gemini's answer</label>
<button class="go" onclick="go()">Run</button>
<h3>Result</h3><div id="meta"></div><pre id="out">-</pre>
<h3>Recent runs</h3><table id="log"></table>
<script>
const t=document.getElementById('t');let tm;
t.oninput=()=>{clearTimeout(tm);tm=setTimeout(async()=>{const r=await (await fetch('/route',{method:'POST',body:JSON.stringify({task:t.value})})).json();
document.getElementById('why').innerHTML='<b class="'+r.route+'">'+r.route.toUpperCase()+'</b> - '+r.reason},250)};
async function go(){document.getElementById('out').textContent='Running... (Gemini can take 1-3 min)';
const r=await (await fetch('/run',{method:'POST',body:JSON.stringify({task:t.value,override:o.value,check:c.checked})})).json();
document.getElementById('meta').innerHTML='<b class="'+r.rec.route_final+'">'+r.rec.route_final.toUpperCase()+'</b> in '+r.rec.seconds+'s - '+r.rec.reason+(r.rec.check&&r.rec.check!='n/a'?' | check: <b>'+r.rec.check+'</b> '+r.rec.check_note:'');
document.getElementById('out').textContent=r.answer||r.rec.error;log()}
async function log(){const rows=await (await fetch('/log')).json();document.getElementById('log').innerHTML='<tr><th>time</th><th>type</th><th>route</th><th>s</th><th>ok</th><th>check</th><th>task</th></tr>'+
rows.map(x=>'<tr><td>'+x.ts.slice(5,16)+'</td><td>'+x.task_type+'</td><td class="'+x.route_final+'">'+x.route_final+(x.fallback?' (fallback)':'')+'</td><td>'+x.seconds+'</td><td>'+(x.ok?'yes':'no')+'</td><td>'+x.check+'</td><td>'+x.task.slice(0,60).replace(/</g,'&lt;')+'</td></tr>').join('')}
log();
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def _send(self, body, ctype="application/json"):
        b = body.encode()
        self.send_response(200); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def _body(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")

    def do_GET(self):
        if self.path == "/log":
            return self._send(json.dumps(recent()))
        self._send(PAGE, "text/html; charset=utf-8")

    def do_POST(self):
        d = self._body()
        task = (d.get("task") or "").strip()
        if self.path == "/route":
            dest, kind, reason = route(task) if task else ("claude", "-", "type a task")
            return self._send(json.dumps({"route": dest, "type": kind, "reason": reason}))
        if self.path == "/run":
            if not task:
                return self._send(json.dumps({"rec": {"route_final": "claude", "seconds": 0, "reason": "empty task", "error": "empty task"}, "answer": ""}))
            rec, out = do_task(task, d.get("override", "auto"), bool(d.get("check", True)))
            return self._send(json.dumps({"rec": rec, "answer": out}))
        self.send_response(404); self.end_headers()

    def log_message(self, *a):
        pass


def selftest():
    cases = [
        ("Write a two-line thesis on why gilts are mispriced into the December MPC. No figures.", None, "claude"),
        ("Fact-check: what was the UK 2-year gilt yield at the 1 December 2026 close? Give the number and source.", None, "gemini"),
        ("Red-team this claim in two lines: Brent at $95 means the BoE will not hike in December.", "/usr/bin/false", "claude"),
    ]
    global GEM
    real = GEM
    for task, gem_bin, want_final in cases:
        GEM = gem_bin or real
        rec, out = do_task(task, check=True)
        flag = "PASS" if rec["route_final"] == want_final and rec["ok"] else "FAIL"
        print(f"{flag} | {rec['task_type']} | {rec['route']} -> {rec['route_final']} | fallback={rec['fallback']} | {rec['seconds']}s | check={rec['check']} | {out[:90]!r}", flush=True)
    GEM = real


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        print(f"Router on http://127.0.0.1:{PORT}  (Ctrl-C to stop)")
        ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
