---
name: "small-business-site-build"
description: "Design, build or redesign a small-business or client website (trades, local services, side projects): facts ledger, three-colour scheme, push buttons, free photos, gates, publish."
---

# Small-business site build

Learned on the HKL Services (tree surgeon) site, Dec 2026. Use for any website or landing page Max builds for himself or a client. Do the steps in order. Do not ask Max to approve each one; build, check, publish, then flag.

## 1. Facts ledger first
Before any design, list every fact the site will state: prices, ratings, review counts, qualifications, insurance, VAT, areas, phone, response times, service list.
- A fact is confirmed only if the owner wrote it (email, message) or it is on a page the owner controls that you opened this session. Old project notes and earlier drafts of the site confirm nothing.
- Newest written statement wins a conflict. Keep the owner's qualifier ("from", "+", "usually").
- Unconfirmed facts never go on a customer-facing page. Each becomes a question for the owner (cap about 6, most blocking first).
- Never put insurance, VAT status, a price or a review quote on the site without a confirmed source. No invented testimonials or numbers.
- If the owner narrowed the scope (for example domestic only), remove pages that contradict it and say so.

## 2. Look at the live thing before judging it
Open the current site or preview in a browser and screenshot it. Name what is wrong in plain words (no imagery, dead space, cold palette, proof buried). Bare grey "photo to come" boxes make a site read as unfinished; that was the main reason the first HKL design was rejected.

## 3. Design sources
Read the top-starred design skills and combine them rather than following one: anthropics/skills `frontend-design`, Leonxlnx/taste-skill (`design-taste-frontend`), nextlevelbuilder/ui-ux-pro-max-skill, vercel-labs/agent-skills `web-design-guidelines`. Raw SKILL.md files fetch fine from raw.githubusercontent.com. Shared rules worth keeping:
- Ground the look in the trade's own materials and vernacular.
- Spend boldness in one signature element; keep the rest quiet.
- Avoid the stock AI looks: cream with terracotta, near-black with acid green, identical rounded shadowed cards, all-caps eyebrow labels, gradient blobs, emoji.
- Sentence case, British English, no em dashes in copy.

## 4. Colour: exactly three, 60 / 30 / 10
- Pick three main colours from the subject's world: a dominant ground (60), a secondary (30), one accent kept for actions only (10). One near-white and one near-black for text do not count.
- They should sit on separate value steps (dark, mid, light) so they still separate in greyscale; a near-complementary accent against the ground reads as the one thing to press.
- Measure and write down the contrast ratio of every text and background pair. Body text and button labels at least 4.5:1. Never use the accent as text. No text directly on photographs; put captions and tags on solid chips.
- HKL example: conifer green #1F3B2D, sawn timber #E2CDA4, safety orange #F26A1B, near-white #F8F5EE, ink #16201B.

## 5. Buttons that feel pushable
- Two styles only: one primary in the accent colour (once per view), one quieter bordered secondary.
- At least 48px tall (52px for the main action), generous side padding, 700-weight label that says what happens ("WhatsApp two photos", "Call [client phone]"), icon on the left if any.
- Pushable feel: solid 4px lower edge (box-shadow 0 4px 0, no blur) in a darker shade; hover darkens and lifts 1px; :active drops 2px and the edge collapses. No glow.
- Define pressed, disabled and :focus-visible (3px ring, offset) states. Full width on phones for the main action. Transitions 120 to 180ms, off under prefers-reduced-motion.

## 6. Photos
- The owner's real job photos beat everything. Ask for 10 or more, before and afters.
- Until they arrive use free photos, never grey placeholders. From the cloud workspace, Wikimedia Commons (API at commons.wikimedia.org/w/api.php) and images.unsplash.com are reachable with curl; Pexels and Pixabay block it. Use a generic User-Agent with no email address in it. Commons rate-limits bulk downloads, so fetch few and space them out.
- Prefer local, relevant scenes (for HKL: Painshill in Cobham, Claremont in Esher). Use only CC0, public domain, CC BY or CC BY-SA; record author, licence and source for each; ship a credits page and CREDITS.md.
- Honesty: caption every stock image "Stock photo". Never present stock as the owner's work or as a before/after. Avoid photos uploaded by a competitor; if one slips in, flag it as the first to swap.
- Tell the owner in the covering message that the photos are stock and waiting for his.
- Resize to at most 1600px, compress under about 220 KB, set width and height, lazy-load everything below the hero.
- Give every page a side photo as well as a head photo, or two-column sections collapse into half-empty bands.

## 7. Layout checks that mattered
- Proof (rating, review count, qualification) and both actions visible without scrolling, on phone and desktop.
- Starting prices near the top if the owner is happy showing them; "priced on visit" where there is no confirmed figure.
- Keep font-swap layout shift down with size-adjusted fallback @font-face rules.

## 8. Gates before publishing
Render with Playwright headless Chromium at 390, 768 and 1440 px, scrolling the page first so lazy images load, then open the screenshots and critique them. All must pass:
- horizontal overflow 0; console errors 0; broken links and missing images 0
- every price on the built pages is in the ledger (grep the output)
- banned wording absent (insurance, VAT, same-day and so on, per the ledger)
- noindex on every page while it is a preview
- CLS at most 0.05 on a mobile page
Do at least two critique-and-fix rounds; one round left empty columns on the HKL site.

## 9. Publishing as a Claude artifact
- Publish the built folder with publish_files; images must be the site's own files (remote image URLs are blocked), fonts from Google Fonts are fine.
- Call list_files first on an existing artifact, pass base_version, and pass shared_live plus artifact_title if it is already shared. Use mode replace when pages were removed.
- Check the artifact's real sharing state with get_artifact; do not trust a brief that says it is private.
- Save the source (build script, CSS, JS, DESIGN.md, CREDITS.md, photo manifest) to the Project under a new versioned folder; never overwrite the previous version.

## 10. Hand-back
One short summary: the link, what changed, gate results, and flags (stock photos to swap, anything removed without being asked, unconfirmed facts turned into questions). The covering message to the owner is a draft only; Max sends it.