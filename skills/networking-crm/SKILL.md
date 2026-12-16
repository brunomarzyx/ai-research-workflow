---
name: networking-crm
description: "Runs Max's networking and recruiting CRM in the Obsidian vault: add a contact, log an interaction, move a stage, link people to firms and applications, and run the weekly follow-up review. Use for any 'add to CRM', 'log that I spoke to', 'who do I chase', 'CRM review' or tracker-to-CRM sync. Do NOT use to find targets or draft outreach (network-outreach) or to write applications (recruiting-pack)."
---

# Networking CRM v1

Start the reply with `Using: networking-crm`.

**Done means:** every person, firm or application the task touched has schema-v2 frontmatter, a dated log line, a next action with a date (or a stated reason for none), and the reply ends with the "CRM changes" table. A review that finds nothing due is a success: print every section with "none".

**Done when:** the pre-send check at the bottom passes.

## Terms
- **CRM folder:** `30 Resources/CRM/` in the vault. People notes at its root, firm notes in `Firms/`, application notes in `Applications/`. Guide: `30 Resources/CRM/CRM Guide.md` (the schema; it wins if this skill and the guide differ).
- **Person note:** `type: contact`. **Firm inbox:** a contact note for an info@ or careers@ address (`contact_kind: "Firm inbox"`).
- **Firm note:** `type: firm`, file `Firms/<Firm> (firm).md`. People link to it with `firm_link: "[[<Firm> (firm)]]"`.
- **Application note:** `type: application`, file `Applications/<Firm> - <programme>.md`. The internship tracker xlsx is **master** for application status; the note mirrors it.
- **Stage** (people, moves forward only on evidence): `1 Identified` → `2 Researched` (a hook, piece or score found) → `3 Drafted` → `4 Contacted` → `5 Replied` → `6 Call booked` → `7 Met` (spoke or met) → `8 Advocate` (would refer or vouch). Side: `9 Dormant` (one chase unanswered after 14 days, or 90 days silent). A reply from a Dormant contact sets the stage to the highest stage the evidence supports; that is the only move out of 9.
- **App stage:** `1 To apply` → `2 Applied` → `3 Tests` → `4 Video interview` → `5 Interviews` → `6 Assessment centre` → `7 Final round` → `8 Offer`. Outcome words (Rejected, On hold, Closed / missed) go in `tracker_status`, not in app_stage.
- **Polite decline** ("not hiring", "no interns"): stage `5 Replied`, crm_status `hold`, next action a thank-you plus a re-touch dated 60 to 90 days out (default 75).
- **crm_status** ("what to do now", separate from stage): `chase` · `waiting` · `active` · `hold` · `do not chase` · `not contacted` · `dormant`.
- **Strength** (0 worst, 5 best): 0 no contact · 1 contacted · 2 replied · 3 spoke or met once · 4 warm, would take a call · 5 advocate.
- **Segment:** Bulge bracket · Other large banks · Mid-market and brokers · Interdealer and exchanges · Freight and shipbroking · Commodities and energy · Buy-side (HF, AM, PE) · Prop and market makers · Research and policy · Gulf and MENA · Insurance and corporates · Uni and societies · Recruiters and careers · Personal and other. Set from the firm, never per person.
- **Log line:** `- YYYY-MM-DD | channel | out/in | one-line summary (logged by: Max or Claude)`, dated the day of the event, not the day it was logged, appended at the end of `## Log`.

## Fixed inputs
- Vault root: `~/Documents/Second Brain/` (Desktop Commander `read_file`, or `device_bash` at `$HOME/mnt/Documents/Second Brain`). Never edit `.obsidian/`.
- Tracker: `~/Documents/02 Recruiting/Max_Brenner_Internship_Tracker_2027.xlsx`, tabs Tracker and Outreach. It is often iCloud cloud-only: if a read fails with "Resource deadlock avoided", stage it with `device_stage_files` (that downloads it) and read the staged copy. Any other failure, or a failed stage: stop workflow 4, change no note, and write "blocked: tracker read (<error>)" under Flags for Max.
- Views: `CRM.base` (people, views prefixed `v2 ·`), `Firms.base`, `Applications.base`, dashboard `CRM Dashboard.md`.
- Review script: `skills/networking-crm/scripts/crm_review.py` in the ai-research-workflow repo; a working copy lives at `_scratch/crm-build/crm_review.py` in the vault. Read-only; reads people and `Applications/` (not `Firms/`); `--selftest` must print `selftest ok`. It flags strength above the stage ceiling and closed applications separately.

## Workflows (pick the one asked; first match wins)
1. **Add a contact.** Input: name + firm (or "Unknown": then `firm_link: "Unknown"`, segment `Personal and other`, a flag for Max, and no firm note) + where the facts came from. A real conversation at an event counts as `7 Met`. Search the CRM folder for the surname first; if a note exists, go to workflow 2. If two notes match, use the one with the same firm and flag the other. Create `<Name>.md` with every field in the guide; unknown values are `"Unknown"` or `"not found"`, never guessed. If the firm note does not exist, create it from the firm template in the guide. Output: the new note path.
2. **Log an interaction.** Find the note: search the CRM folder for the full name, then first name plus firm. Exactly one match: use it. None: workflow 1. Two or more: change nothing, list the candidates under Flags for Max, and stop this workflow. Then append a log line. Set `last_contact_date`. Move `stage` forward if the event earns it (a reply → 5, but a LinkedIn connection accepted with no message is not a reply: log it `in`, keep `4 Contacted`; a booked call → 6; a call or meeting held → 7; an offer to refer, or a referral made such as a CV passed on → 8; name the person referred to in the log line and add them via workflow 1 at `1 Identified`, or flag for Max if unnamed); never move it back except to 9 Dormant. Set `strength` to the higher of its current value and the stage's floor (4→1, 5→2, 6→2, 7→3, 8→5); raise it by 1 only for a logged warm signal (offered help, introduced someone); never above 3 before 7 Met, never above 4 before 8. Set `crm_next_action` + `next_action_date` (default: after a meeting, a thank-you next day; otherwise a chase in 7 days). Channel is "not stated" if Max gave none. Output: old → new stage.
3. **Move a stage / set status.** Same rules as 2, with a log line saying why.
4. **Sync from the tracker.** Read the tracker. For each row whose status is not Rejected, Closed / missed, Dropped or Not pursuing (flag any status word you have not seen before): create or update its application note (copy status; set `app_stage` to the App stage matching the tracker's furthest stage, forward only, with a log line and a dated prep next action; copy furthest stage, next action, CV used, tracker row). For each name in its "Referral / contact" column: link the person (create the note if missing, workflow 1, at `1 Identified`, crm_status `not contacted`, source "tracker row <n>", log line "added from tracker" dated today, next action "confirm how Max knows them" due in 7 days) and add the application to their `applications` list. Rejected rows stay as text lines on the firm note; if an application note already exists for a row that is now Rejected or Closed / missed, set its `tracker_status` to the tracker value, leave `app_stage` at the furthest stage reached, and log the change. Never edit the tracker unless Max asks.
5. **Weekly review.** Run `python3 crm_review.py --selftest`, then `python3 crm_review.py "<vault>/30 Resources/CRM" --today <date>`, on the machine that holds the vault (copy the script there first if needed, e.g. into `_scratch/`). If either fails, report the error under Flags for Max and do not hand-build the review; save its output to `_scratch/crm-review-<date>.md`. Reply with: overdue, due in 7 days, waiting 7+ days, and conflicts (top 10 each, by date), then one suggested action for each overdue person listed (at most 10), ending "+N more in _scratch/crm-review-<date>.md" when cut. Draft any chase text only through network-outreach; nothing is sent.

## Evidence rules
- Facts only from a source opened in this session (tracker, email, page, note); otherwise write "not found". A title from a quote is "as quoted", not a grade.
- Never guess an email. Every email field states where it was seen. Pattern guesses are forbidden.
- A blocked tool writes `blocked: <tool>` in the field, never "none" or "not found".

## Limits
- Drafts only: never send, post, connect, accept or submit. Never type in a LinkedIn message box.
- Bulk changes (more than 10 notes): back up the folder to `_scratch/crm-backup-<date>/` first, add keys only (never overwrite an existing key), except tracker-mirrored keys in workflow 4, whose old value goes in the log line, and log one line per note.
- Ask before deleting, renaming or overwriting any note. Appending is fine.
- Budget: 40 tool calls per task; at 32, finish the current person or application (log line, links, next action), start nothing new, then list unreached rows and notes by name.

## Output contract
1. `Using: networking-crm`
2. Result in one or two lines.
3. **CRM changes** table: Note | Type | Change (old → new) | Next action | Due. Empty: "No notes changed."
4. **Flags for Max** (doubts, duplicates, approvals needed), or "none".
5. `Calls: n/40`; if stopped at 32, list what was not reached.
Under 300 words, or 500 for a weekly review; trim order: table rows past 15 (say how many were cut), then flags detail.

**Pre-send check:** every touched note has `schema: "crm-v2"`, a log line added this session (dated the event day) and a next action or a reason; no field holds a guessed email; stage moves only forward (or to 9); the changes table rows plus the stated cut count equal notes touched; budget line `Calls: n/40`.
