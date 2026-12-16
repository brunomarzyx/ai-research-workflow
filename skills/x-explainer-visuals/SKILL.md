---
name: "x-explainer-visuals"
description: "Build animated explainer clips and chart cards (Manim, 3Blue1Brown style) for Max's X threads and YouTube; use whenever an X post, thread or video needs a visual."
---

# X explainer visuals

Goal: every thread's first post carries a visual that looks designed, not generated. Default is a 15-45 second animated clip; a static card is the fallback.

## Setup (workspace, once per session)
```
apt-get install -y libpango1.0-dev libcairo2-dev pkg-config   # if pip fails on manimpango
pip install --break-system-packages manim                      # Manim CE (MIT)
```
ffmpeg must be present. LaTeX is not needed: use Text(), not MathTex.

## Brand
- Background #0B1626 (navy), text #F4F1EA (cream), highlight #E8B04B (gold), secondary #6F86A6 (slate), risk/arrows #E0604F (red), muted #8FA0BA.
- Fonts: Archivo Black for headlines and big numbers, DM Sans for labels.
- 1920x1080, 30 fps. Every clip ends on a card with the source line, "@brunomahhz" and "my view, not advice" if a view is given.
- Never a face, a real firm's logo, a broadcaster clip or a copyrighted image.

## Storyboard (5 beats, ~4-6 s each)
1. Hook: 2-3 lines of headline text, last line gold ("Here's why.").
2. The number: one giant figure plus a muted label and a gold one-liner.
3. The chart: bars or a line that grow from the axis, value labels pop in, target or reference line drawn last.
4. The mechanism: two-line claim plus an arrow diagram (cause -> effect).
5. End card: what to watch next with a date, source, handle.

## Build rules
- Wrap Text in a helper that auto-fits: if width > 12.5 units, scale_to_fit_width(12.5).
- Keep titles clear of chart tops: pick scale so the tallest bar + label stays below y = 2.
- Use only numbers from usable sources (project Evidence Rules). Never invent; if a figure is an estimate, show "~" and say "estimate" in the source line.
- Render: `python3 -m manim render -qh --disable_caching file.py Scene`.
- QA before sending: pull frames at 4-6 timestamps with ffmpeg, tile them into one contact sheet, Read it, fix overlaps, overflow and wrong claims, re-render.
- Deliver the MP4 with SendUserFile; keep the .py next to it so the next clip reuses the template.

## Helper template
```python
from manim import *
BG="#0B1626"; INK="#F4F1EA"; MUTED="#8FA0BA"; GOLD="#E8B04B"; SLATE="#6F86A6"; RED="#E0604F"
HEAD="Archivo Black"; BODY="DM Sans"
config.background_color=BG; config.pixel_width,config.pixel_height,config.frame_rate=1920,1080,30
def T(s,size=36,color=INK,font=BODY):
    t=Text(s,font=font,font_size=size,color=color)
    if t.width>12.5: t.scale_to_fit_width(12.5)
    return t
```

## Static fallback
matplotlib card, same palette and fonts, 1800x1012, title + subtitle + one chart + source line + handle.

## Upgrade paths (only if Manim can't do it)
- Remotion (React video): free for individuals; better for kinetic typography and maps.
- iart-ai/motion-skills (map-animation and data-animation packs): check its licence before use.