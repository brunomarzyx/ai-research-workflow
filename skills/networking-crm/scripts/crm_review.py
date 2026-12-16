#!/usr/bin/env python3
"""Weekly CRM review for an Obsidian CRM (schema crm-v2). Standard library only.

Reads every note in <crm_dir> and <crm_dir>/Applications/ and prints a markdown report:
overdue, due in N days, waiting on reply, live people with no next action, stage/status
conflicts, schema gaps, and applications by stage. Read-only: it never edits a note.

Usage:  python3 crm_review.py <crm_dir> [--today YYYY-MM-DD] [--days 7] [--wait 7]
        python3 crm_review.py --selftest
"""
import os, re, sys, datetime as dt

STAGES = ['1 Identified', '2 Researched', '3 Drafted', '4 Contacted', '5 Replied', '6 Call booked', '7 Met', '8 Advocate', '9 Dormant']
REQUIRED = ['schema', 'contact_kind', 'firm_link', 'segment', 'stage', 'strength', 'crm_status']
CLOSED = {'do not chase', 'dormant'}

def fm_of(text):
    m = re.match(r'---\n(.*?)\n---', text, re.S)
    if not m: return None
    d = {}
    for line in m.group(1).split('\n'):
        mm = re.match(r'^([A-Za-z_]+):\s*(.*?)\s*$', line)
        if mm:
            v = mm.group(2)
            if len(v) >= 2 and v[0] == v[-1] == '"': v = v[1:-1]
            d[mm.group(1)] = v
    return d

def date(s):
    try: return dt.date.fromisoformat(str(s)[:10])
    except ValueError: return None

def load(crm_dir):
    notes = []
    for sub in ('', 'Applications'):
        p = os.path.join(crm_dir, sub)
        if not os.path.isdir(p): continue
        for f in sorted(os.listdir(p)):
            if f.endswith('.md'):
                d = fm_of(open(os.path.join(p, f), encoding='utf-8', errors='replace').read())
                if d: d['_name'] = f[:-3]; notes.append(d)
    return notes

def review(notes, today, days=7, wait=7):
    people = [n for n in notes if n.get('type') == 'contact']
    apps = [n for n in notes if n.get('type') == 'application']
    live = [p for p in people if p.get('crm_status', '') not in CLOSED]
    out = {'overdue': [], 'due': [], 'waiting': [], 'no_next': [], 'conflicts': [], 'gaps': [], 'apps': {}, 'closed_apps': []}
    for p in live:
        nd = date(p.get('next_action_date', ''))
        if nd and nd < today: out['overdue'].append(p)
        elif nd and nd <= today + dt.timedelta(days=days): out['due'].append(p)
        lc = date(p.get('last_contact_date', ''))
        if p.get('stage') == '4 Contacted' and lc and (today - lc).days > wait: out['waiting'].append(p)
        if p.get('stage') not in ('1 Identified', '9 Dormant') and not nd and p.get('crm_next_action', '') in ('', 'None'):
            out['no_next'].append(p)
    for p in people:
        st, cs, rep = p.get('stage', ''), p.get('crm_status', ''), p.get('replied', '')
        if st and st not in STAGES: out['conflicts'].append((p, f'unknown stage "{st}"'))
        if rep == 'yes' and st in ('1 Identified', '2 Researched', '3 Drafted', '4 Contacted'): out['conflicts'].append((p, 'replied=yes but stage before 5 Replied'))
        if cs == 'not contacted' and st >= '4': out['conflicts'].append((p, 'crm_status not contacted but stage contacted or later'))
        ceil = {'1 Identified': 0, '2 Researched': 0, '3 Drafted': 0, '4 Contacted': 2, '5 Replied': 3, '6 Call booked': 3, '7 Met': 4}.get(st, 5)
        if p.get('strength', '').isdigit() and int(p['strength']) > ceil: out['conflicts'].append((p, f"strength {p['strength']} above ceiling {ceil} for stage {st}"))
        missing = [k for k in REQUIRED if not p.get(k)]
        if missing: out['gaps'].append((p, missing))
    for a in apps:
        if a.get('tracker_status') in ('Rejected', 'Closed / missed', 'Dropped', 'Not pursuing'): out['closed_apps'].append(a)
        else: out['apps'].setdefault(a.get('app_stage', 'unknown'), []).append(a)
    return out

def render(out, today):
    L = [f'# CRM weekly review ({today})', '']
    def table(title, rows, cols):
        L.append(f'## {title} ({len(rows)})')
        if not rows: L.append('none'); L.append(''); return
        L.append('| ' + ' | '.join(cols) + ' |'); L.append('|' + '---|' * len(cols))
        for r in rows: L.append('| ' + ' | '.join(str(r.get(c, '')) if c != 'name' else f"[[{r['_name']}]]" for c in cols) + ' |')
        L.append('')
    cols = ['name', 'firm', 'stage', 'crm_status', 'last_contact_date', 'crm_next_action', 'next_action_date']
    table('Overdue', sorted(out['overdue'], key=lambda p: p['next_action_date']), cols)
    table('Due soon', sorted(out['due'], key=lambda p: p['next_action_date']), cols)
    table('Waiting on reply', sorted(out['waiting'], key=lambda p: p.get('last_contact_date', '')), cols)
    table('Live, no next action', out['no_next'], cols)
    L.append(f"## Conflicts ({len(out['conflicts'])})"); L += [f"- [[{p['_name']}]]: {why}" for p, why in out['conflicts']] or ['none']; L.append('')
    L.append(f"## Schema gaps ({len(out['gaps'])})"); L += [f"- [[{p['_name']}]]: missing {', '.join(m)}" for p, m in out['gaps']] or ['none']; L.append('')
    L.append('## Applications by stage')
    for st in sorted(out['apps'], reverse=True): L.append(f"- {st}: " + ', '.join(f"[[{a['_name']}]]" for a in out['apps'][st]))
    if not out['apps']: L.append('none')
    if out['closed_apps']: L.append('- closed (tracker): ' + ', '.join(f"[[{a['_name']}]]" for a in out['closed_apps']))
    return '\n'.join(L)

def selftest():
    t = dt.date(2026, 12, 16)
    mk = lambda **k: {**dict(type='contact', schema='crm-v2', contact_kind='Person', firm_link='[[X (firm)]]', segment='S', strength='1'), **k}
    notes = [
        mk(_name='A', stage='4 Contacted', crm_status='waiting', next_action_date='2026-12-10', last_contact_date='2026-12-01', replied='no'),
        mk(_name='B', stage='4 Contacted', crm_status='chase', next_action_date='2026-12-20', last_contact_date='2026-12-15', replied='yes'),
        mk(_name='C', stage='7 Met', crm_status='active', next_action_date='', crm_next_action='', last_contact_date=''),
        mk(_name='D', stage='4 Contacted', crm_status='do not chase', next_action_date='2026-12-01'),
        dict(type='contact', _name='E', stage='Bogus', crm_status='waiting'),
        dict(type='application', _name='App1', app_stage='3 Tests'),
        dict(type='application', _name='App2', app_stage='2 Applied', tracker_status='Rejected'),
        mk(_name='F', stage='4 Contacted', crm_status='waiting', strength='5', next_action_date='2027-02-01'),
    ]
    o = review(notes, t)
    assert [p['_name'] for p in o['overdue']] == ['A'], o['overdue']
    assert [p['_name'] for p in o['due']] == ['B']
    assert [p['_name'] for p in o['waiting']] == ['A']
    assert [p['_name'] for p in o['no_next']] == ['C', 'E']
    assert any(p['_name'] == 'B' and 'replied' in w for p, w in o['conflicts'])
    assert any(p['_name'] == 'E' and 'unknown stage' in w for p, w in o['conflicts'])
    assert any(p['_name'] == 'E' for p, m in o['gaps'])
    assert 'D' not in [p['_name'] for p in o['overdue']]
    assert o['apps']['3 Tests'][0]['_name'] == 'App1'
    assert o['closed_apps'][0]['_name'] == 'App2'
    assert any(p['_name'] == 'F' and 'ceiling' in w for p, w in o['conflicts'])
    assert '# CRM weekly review' in render(o, t)
    print('selftest ok')

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: selftest(); sys.exit()
    today = date(a[a.index('--today') + 1]) if '--today' in a else dt.date.today()
    if today is None: sys.exit('bad --today, use YYYY-MM-DD')
    days = int(a[a.index('--days') + 1]) if '--days' in a else 7
    wait = int(a[a.index('--wait') + 1]) if '--wait' in a else 7
    print(render(review(load(a[0]), today, days, wait), today))
