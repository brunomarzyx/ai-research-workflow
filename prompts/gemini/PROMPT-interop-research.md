Deep research brief: the best way to make Claude and Gemini work as one system for a single user. Output is a build brief that a fresh Claude session will execute, so be concrete and current (December 2026). Check every product claim against vendor documentation dated 2026.

MY SETUP (facts, do not re-research)
- One user, one MacBook Air M1. Claude Max plan (desktop app with computer use, Chrome control, terminal access, subagents, skills, scheduled tasks, MCP connectors). Gemini on a Google AI student plan (Gemini Mac app with Antigravity and its `agy` CLI, Skills, Connectors including GitHub and Google Workspace, Deep research, video and audio input, image and video generation). ChatGPT is a minor third.
- Shared memory today: an Obsidian vault of markdown notes, synced to a private GitHub repo. Rules: read Index.md first, one note per project with Current state / Decisions / Next actions / Handoff log, every AI appends a dated log line tagged with its name. A second folder in the repo holds skills (SKILL.md files), agent role files, a routing table and an AGENTS.md.
- Today Claude drives Gemini by clicking through the Gemini web app in Chrome and pasting prompts from the clipboard. It works but is slow and fragile.
- Constraints: subscriptions only where possible, API spend must be justified per task. No secrets in the repo. Nothing may delete or overwrite notes without the user approving.

GOAL
Claude orchestrates. Gemini takes the jobs it is better or cheaper at (video and audio, image and video generation, long Deep research runs, Google Workspace search, a second opinion). Hand-offs in both directions must be automatic, checkable and cheap in tokens.

QUESTIONS (one strand each)
S1 Transport: every documented way one assistant can call the other without a human pasting. Gemini CLI or Antigravity CLI in headless mode called from a terminal; Claude Code headless called by Gemini; MCP servers that wrap the other model; Google's Agent2Agent protocol; plain files in a git repo as a task queue; GitHub Actions or Issues as the bus. For each: does it run on a consumer subscription or need an API key, rate limits, what breaks.
S2 Shared context: best current practice for one instruction set that several agents read (AGENTS.md, CLAUDE.md, GEMINI.md, skills folders). How to keep one source of truth and generate the per-tool files. How each tool discovers and loads them.
S3 Shared memory: git-backed markdown vaults as multi-agent memory. Conflict handling, append-only logs, locking, who commits, how to stop two agents overwriting each other. Alternatives (MCP memory servers, vector stores) and whether they beat plain files for one user.
S4 Hand-off format: what a task packet should contain so the receiving model needs no chat history (task, inputs by path, output format, done-when, budget, verification). Published templates and evidence on what reduces errors.
S5 Routing: published, dated evidence on which tasks Gemini's current models do better or cheaper than Claude's and the reverse. Benchmarks with who ran them. A routing table I can adopt.
S6 Verification: cross-model review patterns (one model checks the other), their measured benefit and cost, and when they are theatre.
S7 Open-source repos: the best maintained GitHub projects for multi-model or multi-agent orchestration, cross-CLI bridges, MCP wrappers for Gemini or Claude, and shared-memory setups. For each: URL, stars, last commit date, licence, what it does, known problems. Exclude anything with no commit in six months.
S8 Safety and cost: prompt-injection risk when one agent reads another's output or a shared repo, permission scoping, secrets handling, and how to measure token and quota use across both.

METHOD
- At least 8 distinct sources per strand, primary first (vendor docs, repo READMEs and issues, papers, named practitioners). Grade each A (vendor doc or primary data), B (named practitioner with evidence), C (blog or forum).
- Each finding: ID (S1-F01...), one sentence, source with URL and date, grade.
- Where sources conflict show both. Say "not found" rather than guess. Never invent a repo, flag, command or citation; if a command is quoted it must come from a doc you opened.

OUTPUT
1. Answer in under 150 words: the architecture you recommend and why.
2. Findings table per strand.
3. Options table for transport: option | needs API key? | setup effort | reliability | cost | verdict ADOPT / TRIAL / SKIP.
4. Repo table (S7).
5. BUILD BRIEF FOR CLAUDE, ready to paste into a fresh session: outcome in one line; numbered steps with exact commands and file paths to create; the file templates in full (task packet, shared instruction file, routing table); tests that prove each step works; what needs the user's own sign-in or approval; done-when.
6. Open questions for the user and what you could not verify.
British spelling. Tables over prose. Conclusions first.
