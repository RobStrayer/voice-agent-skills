# Diagram style

[Home](../README.md) / Diagram style

Use one self-contained, hand-written SVG per figure. Keep shared figures in
[assets/diagrams/](../assets/diagrams/) and skill figures in their owning skill’s
assets directory. Editing the SVG requires no build or export step.
Build new figures with the diagram-design skill for flows, sequences,
timelines, state and decision figures, and with Archify for architecture
and system maps, then save the result as SVG in this style.

![The caller says “Tuesday at ten.” The agent waits for turn end, verifies the calendar saved the appointment and streams the spoken reply while listening for a correction.](../assets/diagrams/voice-agent-anatomy.svg)

Embed figures as plain Markdown images. GitHub and the Pages site show the
image at its intrinsic size, capped at the column width. The Pages builder
does not switch images by viewport or render Mermaid. All Mermaid blocks
and repo-owned ASCII diagrams were replaced. The three ASCII replacements
also have a one-line equivalent for readers and coding agents that consume
the Markdown as text. The two ASCII sketches under the vendored
[Twilio skills](../skills/twilio/) remain as upstream wrote them.

## Layout and type

- Set the viewBox width to 480 and the intrinsic width to 480 px. Set height to
  the viewBox height. Use a full-canvas background with a 16-unit corner
  radius, 24-unit outer margins, 14-unit padding inside cards and at least 12
  units between boxes.
- Stack the reading order top to bottom. Keep most figures below about
  1,100 units tall. If a design grows much beyond 1,400 units, split it into
  two figures with their own Markdown embeds.
- Use the system sans stack in the shared style. Titles are 22 px at weight
  700, subtitles 15 px in secondary ink, and card titles 17 px at weight 600.
  Body text and labels are at least 15 px. Eyebrows are uppercase at 15 px,
  weight 700, with 1 px of letter spacing.
- Wrap text by hand with `tspan` elements. At a 360 px viewport with 16 px
  insets, a 480 px figure scales to 328 px and 15 px text renders at about
  10.3 px. Keep every line inside its box at that size. Use one line for
  titles when possible, and balance wrapped titles and subtitles so the last
  line has at least two words.
- Use sentence case for titles, nodes and edge labels. Use **Cascade**,
  **Speech-to-speech** and **Delegated** for the three speech architectures.

The existing hero is a banner with its own layout.

## Color and shapes

Use neutrals for the canvas and most elements. Use blue for one focal path,
element or group. Use amber for interruptions, risks, exceptions and unknown
outcomes. Name the stages and outcomes in words so color adds emphasis without
carrying meaning by itself. Pair accents and warnings with their corresponding tints.
The text pairs in the palette meet WCAG AA.

| Role | Light | Dark |
| --- | --- | --- |
| Canvas | #f6f8fa | #0d1117 |
| Card | #ffffff | #161b22 |
| Border | #d0d7de | #3d444d |
| Text | #1f2328 | #e6edf3 |
| Secondary text | #59636e | #9198a1 |
| Accent | #0969da | #4493f8 |
| Accent tint | #ddf4ff | #121d2f |
| Warning | #7d4e00 | #d29922 |
| Warning tint | #fff8c5 | #2e2508 |

- Draw steps and components as 12-unit rounded cards with a 1.5 px outline.
  Draw states as pills and decisions as diamonds. Label Yes and No at 15 px
  and route Yes right or down-right and No down.
- Draw optional or pending steps with a dashed outline. Use 2 px arrows with
  a filled triangle marker. Use dashed amber arrows for interruptions and
  dashed neutral edges for control when the figure distinguishes it from media.
- Mark recommended rows with a filled accent circle of radius 4 before each
  name. Draw the same circle in a legend below the subtitle and name what it
  marks. Keep row names in primary ink. The circle and value label can use blue.
- Keep shapes inline and avoid gradients, filters, shadows, glow, blur, opacity,
  embedded images, scripts, external URLs, external fonts and use elements.

## Shared SVG style

```css
svg{--bg:#f6f8fa;--card:#ffffff;--line:#d0d7de;--ink:#1f2328;--ink2:#59636e;--accent:#0969da;--accent-t:#ddf4ff;--warn:#7d4e00;--warn-t:#fff8c5}
@media (prefers-color-scheme:dark){svg{--bg:#0d1117;--card:#161b22;--line:#3d444d;--ink:#e6edf3;--ink2:#9198a1;--accent:#4493f8;--accent-t:#121d2f;--warn:#d29922;--warn-t:#2e2508}}
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif;fill:var(--ink);font-size:15px}
.bg{fill:var(--bg);stroke:var(--line)}
.card,.state,.decision{fill:var(--card);stroke:var(--line);stroke-width:1.5}
.h1{font-size:22px;font-weight:700}
.sub,.muted{fill:var(--ink2)}
.h2{font-size:17px;font-weight:600}
.eyebrow{font-weight:700;letter-spacing:1px}
.acc{fill:var(--accent)}
.accent{fill:var(--accent-t);stroke:var(--accent)}
.warn{fill:var(--warn-t);stroke:var(--warn)}
.warning{fill:var(--warn)}
.pending{stroke-dasharray:5 4}
.arrow,.control,.interrupt,.rule,.icon{fill:none;stroke:var(--ink2);stroke-linecap:round;stroke-linejoin:round}
.arrow,.control,.interrupt,.icon{stroke-width:2}
.control,.interrupt{stroke-dasharray:5 4}
.interrupt{stroke:var(--warn)}
.rule{stroke:var(--line);stroke-width:1.5}
.tip{fill:var(--ink2)}
.warn-tip{fill:var(--warn)}
```

## Check a figure

1. Open the SVG at 480 px and at 328 px wide, using both light and dark color
   schemes. Check text against its background, text and edge spacing, arrow
   direction, and that the figure makes sense without color. Confirm the
   Markdown image resolves relative to the page.
2. Confirm the SVG has matching intrinsic and viewBox dimensions and contains
   `role="img"`, `aria-labelledby="t d"`, a title with ID t and a description with
   ID d. Write the SVG description and Markdown alt text to convey the
   relationships or events shown.
3. Run `python scripts/verify.py` to check repository invariants and SVG parsing.
   Run `python scripts/test_build_site.py` to check the Pages build.
