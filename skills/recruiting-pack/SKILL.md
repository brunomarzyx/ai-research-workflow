---
name: "recruiting-pack"
description: "Cover letters, application answers, CV tweaks and interview / HireVue / one-way video prep for Max's Summer 2027 S&T and research applications. Use for any firm application, form fill or interview script."
---

# Recruiting Pack v3 (S&T / Research)

Start the reply with `Using: recruiting-pack`.

**Outcome:** material that gets Max to the next round: specific to the firm, sourced, in his voice, nothing that restates the CV.

**Done when:** the requested part passes its checklist (A, B and C each have one below) and the campaign row has been re-read and is correct. If the firm, role or deadline is unknown, state the assumption in line one and carry on. If the role is closed or already applied to, say so with the evidence and stop: that is a valid result.

## Route
| Part | Chat model | Workers |
|---|---|---|
| Firm brief (only if `30 Resources/Firm Briefs/<Firm>.md` is missing) | any | web-researcher (Sonnet) once, 8 calls at most, firm site / filings / press first; saves the brief under the headings Desk, Recent deals and news (with links and dates), Culture, Deadlines |
| A. Cover letter / written answers | Opus · medium | none (one voice) |
| B. CV tweaks | Sonnet · medium | none |
| C. Interview / HireVue / one-way video prep | Sonnet · medium (Opus for superdays) | none |
| Save | any | vault-updater (Haiku; edits only the one campaign row and `updated:`, returns the new row text). No subagents: edit the row yourself |
Plain chat: one short web search instead of web-researcher. If no sourced firm fact is found, write [NEEDS FACT] in the draft and say so in the hand-back; never invent one.

## Context (minimum)
`00 Context/Me.md`, `10 Projects/Summer 2027 Internship Campaign.md` (already applied/rejected? referral?), `30 Resources/Firm Briefs/<Firm>.md` if it exists. Add `30 Resources/Application Playbook.md` for A, `30 Resources/People.md` only if a contact at the firm might exist, latest Morning Brief only for C.

**Gate (before drafting):** if the campaign note shows this firm already applied to, or the firm limits applications (BofA and Barclays one per year, GS four active, Point72 one globally) and another division is already in, stop, name the existing application and ask Max which to keep.

## A. Cover letter (LFIS rules)
LFIS = Loughborough Finance & Investment Society; its cover-letter guidance is in the Application Playbook.
- 3–5 paragraphs. Formal address with firm location; named recruiter if known, else "Dear Sir/Madam". Role and how Max heard of it.
- Middle: why this firm (one specific, sourced fact: recent deal, desk news, conversation), why this role, evidence matched to the job description. Expand on what the CV doesn't show; never restate it.
- Close: thanks, CV attached, contact details. "Yours sincerely" if named, "Yours faithfully" if Sir/Madam.
- Evidence order: trading record (500+ trades, 2% risk cap, US indices/crude/FX) → Jefferies DIFC MENA equities week → LSMF Real Assets Sector Analyst → BofA / BGC → research notes (Hormuz, France).
- Checklist: firm name correct everywhere; matches CV font; one page; file name `Max_Brenner_Cover_Letter_<Firm>_<Role>`; humanize pass; never mention Pete (a contact, see `30 Resources/People.md`) when contacting Investec.

## B. CV tweaks
Main CV = Goldman Sachs version (LFIS template). Only the 3–5 line changes that map to this job description. LSMF title: "Real Assets Sector Analyst".
- Files: start from the closest of the seven master CVs in `~/Documents/02 Recruiting/CVs/` (builders in `_source/`, shared facts in `build_cvs.py`); save tailored files to `~/Documents/02 Recruiting/Sent Applications/<category>/<Firm>/`. Never overwrite a sent file.
- Email: application forms take [application email]; CVs and cover letters carry [CV email].
- Checklist: 5 changed lines at most, each tied to a job-description phrase; no new figures; still one page.

## C. Interview / HireVue / one-way video prep (each answer ≤60s spoken)
If the real questions are given (e.g. a Spark Hire invite), answer those first, then only the remaining items; note the deadline and the platform's retake and time limits.
1. Why S&T (or research): personal, links trading record to desk work.
2. Why this firm: two sourced reasons.
3. A market view: today's Morning Brief soundbite (file missing: use the latest one and state its date, or one short web search) + what would change your mind.
4. A stock: Helios Towers or current pitch name, 3 pillars + catalyst.
5. Failure / team / pressure: STAR, real examples only (Jefferies, Altius8, LSMF, trading drawdowns).
6. 5 technical questions for this desk (rates, FX, commodities, equities basics) with crisp answers.
7. 3 smart questions to ask.
HireVue: good light, camera level, dressed well, one practice on camera.
- Checklist: every answer is 150 words or fewer (about 60s); every firm fact has a source link; anything Max must supply is marked [MAX: ...], never filled in.

## Hard rules
- "Why this firm" facts must be sourced. Reason: a generic "why us" reads as a mass application.
- Real examples only, never invented. Reason: interviewers probe them.
- Assessments: coach and practise only. If Max has not said a screenshot is from a practice section, ask once before answering; for a live scored test give method, not the answer. Reason: answering a live test can void the application.

## Save
vault-updater: firm's row in the campaign note (stage, next step, date), `updated:`. Then re-read the row; if it does not show the new stage and date, write it yourself and say so. Never report a save as done unverified.

## Final message
Deliverable | file path saved | sources used (link, date) | assumptions made | campaign row status (verified or not) | what Max must do.