---
name: "revise-module"
description: "Build a plain-English revision guide (.docx) for one of Max's Y2 modules, with symbol decoder, formula sheet, exam playbook, practice set and flashcards. Use for \"revise ECB00x\", \"revision guide\", or a rebuild after \"sync Learn\"."
---

# Revise a module (plain-English revision guide)

Max is a Y2 Economics & Finance student at Loughborough, aiming for a first. He understands economic stories well but gets lost in maths symbols. The guide must make every formula readable out loud and tie it to something real. It replaces nothing: it sits alongside the full lecture digests.

Done means: one .docx at the output path with all 8 sections, a "Say it" line on every formula block, 8 to 15 practice questions, 20 to 40 flashcards, the checks in "Build and check" run, and `20 Areas/Uni.md` updated. A guide with sections marked "not found" still counts as done (verdict "partial"). If the lecture materials cannot be read, build nothing and reply "not built: <reason>"; that is a finished run.

Terms: Learn = Loughborough's online course site. "sync Learn" = Max's phrase for pulling new files from Learn in Chrome; it is not part of this skill. Digest = the full lecture-notes docx for a module. Verdicts: built (all 8 sections filled, checks passed) / partial (saved, with at least one "not found" section or a skipped check) / not built (nothing saved, reason given).

## Inputs (find them yourself)
- Course root on his Mac: `~/Documents/01 Uni/Year 2/`
- Current digest per module: `Lecture Notes (AI digests)/` (the newest file for that module code; ignore `_previous versions`).
- Raw materials: `<module folder>/1 Lectures`, `2 Tutorials & Practice` (answers, MCQ banks), `3 Exams & Feedback` (past papers, expectations tables, generic feedback), `4 Module Info` (outline, term planner).
- Stale digest: compare the digest's modified date with the newest file in `1 Lectures`. If any lecture file is newer, name those lectures at the top of the guide and in the reply, build from the digest plus those raw files, and label that material "(raw lectures, not digest)". Offer "sync Learn" afterwards; do not wait for it.
- No digest for the module: build from the raw lecture files and say so at the top of the guide.
- Mac or Desktop Commander unreachable: probe once, then reply "not built: Mac unreachable". Never build from memory.
- No past papers or feedback in `3 Exams & Feedback`: write "not found: no past papers" in the Exam playbook and each "Exam angle", and take the exam format from `4 Module Info`.

## Output
`Year 2/Revision Guides/<CODE> Revision Guide (<coverage, e.g. Topics 1-5>, <D Mon YYYY>).docx`. When rebuilding, move the old version to `Revision Guides/_previous versions/` first; if a file of the same name is already there, add `-1`, `-2` and so on. Never delete or overwrite. Write only the guide, its `_previous versions` copy, one line in `20 Areas/Uni.md`, and any new builder script in `Year 2/_tools/`. Send nothing outside the session.

One module per run of this skill. If Max asks for several modules, hand each module to its own Sonnet worker with this skill's text, at most 2 running at once, and check each saved file yourself before reporting it. Workers do not edit `20 Areas/Uni.md`: after checking, add one line per module yourself and give one combined reply, one line per module.

## Structure (in this order)
1. **The module on one page.** What the module is really asking, as a 6–10 line story ("households want smooth consumption, so…"). Then a topic map: each topic in one line, plus how the topics connect.
2. **Symbol decoder.** Every symbol that appears in the module, in a table: symbol, how to say it, what it means here. Examples: β "beta: how patient you are"; ∂ "partial: change one thing, hold the rest"; Σ "add them all up"; Δ "change in"; subscript t / t+1 "today / tomorrow". Only list symbols the module actually uses.
3. **Formula sheet: must memorise.** One block per formula:
   - **Formula**, written cleanly.
   - **Say it:** a plain sentence with no symbols.
   - **Each piece:** what each term is.
   - **Why it's true:** 2–4 lines of intuition. If there's a derivation, give the steps with a word on each ("move bY to the left", "factor out Y").
   - **Worked example:** small round numbers, every step shown.
   - **Real world:** one concrete link to markets, policy or news. Tie it to trading or markets where natural, e.g. the Euler equation and rate cuts, or CAPM beta and a tech stock.
   - **Trap:** the classic mistake or misreading.
   - Tag each formula **[Memorise]** or **[Understand only]**, based on the exam format and the lecture's own emphasis.
4. **Topic-by-topic, simply.** For each lecture or topic:
   - Big idea in 3 lines.
   - Any diagram described in words: axes, what shifts, which way, why.
   - Key definitions.
   - One real-economy example.
   - "Exam angle": the likely question type and how marks are earned, from the expectations tables, sample papers and examiner feedback.
5. **Exam playbook.** Format (sections, timing, marks), the question patterns from past papers, an answer skeleton for each type (essay vs numerical vs MCQ), and the examiner's repeated complaints.
6. **Practice set.** 8–15 questions in exam style, mixing numeric and explain-why, with full worked answers at the end. Prefer real past or tutorial questions over invented ones, and label any invented question "(practice, own)".
7. **Flashcards.** 20–40 one-line Q → A pairs covering definitions, formulas and the "which way does it shift" questions.
8. **Reading.** Link to the module's Talis reading list, plus any readings the lectures name. If neither is in the materials, write "not found".

## Style
- Plain English and British spelling. Short sentences. Explain every symbol the first time it appears in each section.
- Sound like a sharp student explaining to a friend, not a textbook or a chatbot. No filler, no "delve", minimal em dashes.
- Keep the maths, but never leave it unexplained: every equation gets its "Say it" line.
- Accuracy: only what the lecture materials or standard theory support. Label your own examples or interpretations "(own working)". Never invent figures, dates or exam details. A real-world link that states a figure or date needs a named source (publisher, year); without one, describe it in words and tag it "(own working)".
- Write equations as Unicode or plain text in the docx (e.g. Cₜ₊₁ = β(1 + r)Cₜ). Avoid images of equations.

## Build and check
- Budget: 30 tool calls per module. At 24, stop reading sources and write every remaining section from material already read; mark a section "not found" only if nothing relevant was read for it. Keep the last 6 calls for saving, the count check, the vault line and the reply. Proceed on a stated assumption for any other gap; do not ask mid-run.
- Use python-docx. Build from scratch with real Heading 1/2 styles (the default template has them), a table for the symbol decoder and bold labels for the formula blocks. Before writing a new builder script, check `Year 2/_tools/`; save any new one there.
- Save the docx after section 3 and again at the end, so a fresh session can resume from the saved file.
- After saving, reopen the file and count: 8 Heading 1 sections, formula blocks equal to "Say it" lines, 8 to 15 practice questions, 20 to 40 flashcards. Fix any miss once; if it still fails, report the count and use verdict "partial".
- Then render to PDF (LibreOffice: `soffice --headless --convert-to pdf`) and look at 2–3 pages to check tables and symbols display properly. If `soffice` is missing, do not install anything: skip the render, check tables and symbols by reopening with python-docx, and flag "visual check skipped".
- Then update the vault note `20 Areas/Uni.md` with one line (guide built, date) and set `updated:` to today. Read the line back.
- Final reply, 100 words at most: verdict | file path | heading count, formula-block count | stale-digest flag | assumptions and "not found" sections.