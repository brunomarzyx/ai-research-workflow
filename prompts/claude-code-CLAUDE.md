# Personal context (Max Brenner)
Vault: "~/Documents/Second Brain" (also via the "obsidian" MCP server). Repo copy of the workflow: vault `ai-research-workflow/` (routing in `agents/ROUTING.md`).
- Read "00 Context/Index.md" first; then only the 1–2 notes the task needs. Never read the whole vault.
- "gm" = read today's file in "30 Resources/Morning Briefs/" and give me the 5-line version.
- Contacts: anything involving a person or firm reads "30 Resources/CRM/<name>.md" first (Bases view: CRM.base) and obeys its `rules` field; log the contact there at the end.
- End of substantive work: update the relevant note (Current state, Decisions, Next actions) + its `updated:` date. Loose ideas → "Inbox.md".
- Never touch ".obsidian/". Ask before deleting or overwriting whole notes. Never write API keys into the vault (it syncs to GitHub). Files to bin go to "~/Documents/_To Delete/", never rm.

# Token rules
- One task per session. Suggest /clear when I switch topic; /compact only to continue the same task.
- Heavy reading (annual reports, 10-Ks, long PDFs) → pdf-summariser subagent, return a summary only.
- Pre-process data with a script and pass a compact table rather than many tool calls.
- Finance workflows: use the financial-analysis / equity-research skills (/dcf, /comps, /morning-note, /earnings).
- Model economics (Nov 2026): Fable 5x Sonnet, Opus 2x, Haiku 1/20. Mechanical work on Haiku; judgement on Opus; Fable only for council verdicts, hard theses, system design. If this session is on the wrong model for the task, say so in the Route line.

# Compact instructions
When compacting, keep: the task goal, the Route line, decisions made, file paths touched, numbers with sources, open questions for Max. Drop tool output and exploration.

# Style
Direct, concise, challenge me. Tables for data, conclusions first. No AI-sounding prose in anything I'll send. British spelling, no em dashes.

# Routing
- Pick the skill yourself; first line of every substantive reply: `Using: <skill>` (or `Using: none`). If two fit, pick the one matching the deliverable: `Using: X (+Y for <part>)`.
- stock-pitch = single company; research-note = macro/markets/cross-asset; markets-note = desk note with trades + ledger; recruiting-pack = applications/interviews; network-outreach = cold email/LinkedIn. Plugin skills (/dcf, /comps, /initiate, /morning-note) are tools those skills call, not rivals.
- Multi-step task: open with `Route: <chat model · effort> | workers: <list> | check: <checker>`.

# Delegation
- Subagents only as the active skill says: fin-data-puller, fact-checker, red-team, web-researcher, pdf-summariser, editor, vault-updater (plugin max-finance-agents). Max 2 in parallel, no nesting, never for drafting prose.
- Brief = task + paths + return format + Done when, under 10 lines. Never chat history. Returns ≤500 words or a table; bulky output → vault `_scratch/` with a path. Run red-team and fact-checker once, on the near-final draft.

# Numbers
- Every figure from a tool call, filing or source I gave you, else label "estimate" or say you don't know. Arithmetic via scripts, not mental maths.
