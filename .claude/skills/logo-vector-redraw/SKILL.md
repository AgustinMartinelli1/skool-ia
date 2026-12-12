---
name: logo-vector-redraw
description: "Turns a raster logo, lettering or title — straight edges, chamfers, rounded corners, or a curved mark made of arcs, often AI-generated — into a clean vector built from scratch: digitises the outlines, measures them and redraws on one grid of construction lines (one stroke, one gap, one slant, no slop), with a proof report, SVG/PNG, comparison and construction sheets. Also leans an upright word as one piece and puts an icon and a word together by guides (row, stack, plate). Use it whenever someone sends a logo or lettering and asks to make it vector, convert to SVG, vectorize, trace, clean up or redraw it, fix crooked parts, remove slop, even out weights, gaps or slant, rebuild an icon from circles, show the construction, make a word slanted to fit the icon, fix one letter that does not match, or assemble the logo — in any language, even when the word vector is never said ('clean it up', 'now fix this one'). Not for photos, illustrations, script lettering, inventing a logo with no raster, or font files."
compatibility: "Node 18+ with no packages; macOS sips for non-PNG sources; any Chrome-family browser to render PNGs."
---

# Logo Vector Redraw

Raster logo → a vector that is **built from scratch**, not traced.

Autotracing faithfully repeats everything in the pixels: wobbly corners, stroke weights of 61–71 instead of one, gaps of 21 and 31 mixed together. Yet a logo is made of a dozen or two straight lines. So here the raster is only **measured**, and the letters are **built** from infinite construction lines: a corner of an outline is the intersection of two neighbouring lines, and the edge of the next letter is the same line shifted by the gap. Angles and weights are then right by construction (as long as each side of a stroke is derived by shifting the other one, not given a number of its own), and gaps, slits, joints and self-intersections are checked by a script.

The order is always the same: **look → digitise → measure → decide the system → build → check by script and by eye → export → report**. Talk to the user in their language; labels on the sheets and names in the code stay English.

## How deep to go

| What came in and what is asked | What to do |
|---|---|
| AI lettering, a draft, "make it vector", "fix the crooked parts" | A full redraw on one grid (sections 3–4). This is the default level: a straightened trace is not enough for such images — "remove the slop", "the weights differ", "too much air" follow right after. |
| A brand mark in use, "exactly as is", "just trace it" | An exact copy made the same way: lines are placed from the measurements of each letter, and only the directions are shared. The same shapes and proportions, but straight lines and exact angles. Improvements go into a list of suggestions, not into the file. |
| A screenshot with a circled spot | Section 7. |
| A curved mark or icon: swooshes, tips, notches, hardly a straight edge (`measure.mjs` prints dozens of short edges in wide families) | Section 8: lines **and circles** on one module, with a construction sheet. |
| A word that should lean: an oblique, "make it slanted so it fits the icon" | Section 9: build it upright, then lean the whole construction. |
| An icon and a word that are both built: "now the full logo", a row, a stack, a plate | Section 10: sizes and gaps come from guides, in units of the cap height. |

The tracer always writes the raw 1:1 trace (`trace/traced.svg`) — the fallback for when "exactly the way it was" is needed.

Sections 1–7 are for blocky and geometric artwork: straight edges, chamfers, rounded corners (a circle is a square with a radius of half its side). A mark made of curves is built the same way, from lines and full circles — section 8. Only script lettering and free calligraphic strokes stay out of reach: say so at once and offer either to geometrise the mark or to take `traced.svg` as the base for finishing by hand.

## 0. Environment and project folder

All you need is Node 18+ **with no packages** (install nothing — the pipeline does not need it), `sips` from macOS (converts JPEG/WebP to PNG; a PNG is read without it) and any Chrome-family browser (renders SVG/HTML to PNG so the result can be looked at; a different binary is set with the `CHROME` variable).

Create the project folder where the user keeps their projects — otherwise they cannot open the files:

```
<Project>/
  source.png     the source as it was sent (any name and format)
  tools/         the tools from the appendix of this file
  trace/         the digitised image: source.png, ink.png, contours.json, traced.svg, views
  logo.mjs       the drawing: the system + the letters (you write it)
  out/           the result: SVG, PNG, compare.png, grid.png
  qa/            check images
```

The tools live in the appendix at the end of this file. Extract them with one command (put in absolute paths; the first is this `SKILL.md`, whose folder Claude Code shows in the line "Base directory for this skill"):

```bash
node --input-type=module -e 'import{readFileSync as r,writeFileSync as w,mkdirSync as m}from"node:fs";import{dirname as d,join as j}from"node:path";const[s,o]=process.argv.slice(1),F="`".repeat(3);for(const x of r(s,"utf8").matchAll(new RegExp("^"+F+"\\w+ file=(\\S+)\\n([\\s\\S]*?)^"+F+"$","gm"))){const p=j(o,x[1]);m(d(p),{recursive:true});w(p,x[2]);console.log("wrote",p)}' "/abs/path/SKILL.md" "/abs/path/Project"
```

Start every following command with `cd "<project folder>" && …`: the working directory is not guaranteed between calls, and the tools read and write relative to it. Put paths with spaces in quotes.

The whole chain as a cheat sheet (details are in the sections with the same numbers):

```bash
node tools/trace.mjs <source>                   # 1  digitise -> trace/
node tools/view.mjs                             # 1  look at the trace (with a box x y w h: corners with coordinates)
node tools/measure.mjs                          # 2  angles, levels, weights, gaps;  measure.mjs <k>|all — edges as ready lines
cp tools/logo.example.mjs logo.mjs              # 4  the drawing: start from the example and redraw it
node tools/build.mjs                            # 5  SVG + construction report;  --set KEY=VALUE — try a variant
node tools/qa.mjs overlay                       # 5  by eye: overlay | crop | compare | variants | grid
node tools/build.mjs --png                      # 6  4K PNG
node tools/arcs.mjs                             # 8  curved mark: the trace as lines and circular arcs (radii, centres)
cp tools/logo.curve.example.mjs logo.mjs        # 8  the drawing for a curved mark
node tools/guides.mjs deviation                 # 8  how far the redraw strays from the trace
node tools/guides.mjs joints                    # 8  which joints are smooth and which are corners
node tools/guides.mjs sheet --fill              # 8  the construction sheet: circles, guide lines, joints
node tools/lean.mjs 23                          # 9  the upright construction leaned as one piece -> out/<NAME>-lean23*.svg
```

## 1. Look and digitise

1. Open the image and tell yourself what is in it: which letters, how many lines, whether there is a slant, which letters are joined to each other. White on transparent looks like a blank sheet in a viewer — the file is not empty; the tracer takes the shape from the alpha channel, and you look at `trace/ink.png`.
2. `node tools/trace.mjs <source>` — the table of outlines: `shape` (a fill) and `counter` (a hole, and which outline it sits in). Check the count against what you see. An extra small `shape` is a detached piece of a letter or debris; fewer outlines than letters means letters are joined or have merged.
3. `node tools/view.mjs` — an overview with outline numbers (`trace/view.png`). Then letter by letter: `node tools/view.mjs <x> <y> <w> <h> --out trace/v_A.png` — corners with numbers and coordinates. Go through every letter and every joint this way before deciding anything: the construction can only be seen up close. If the labels run together, take a smaller box or read the edges as a list (`measure.mjs <k>`).

Tracer knobs: `--bg '#000000'` — measure the difference from this colour instead of transparency (when the letters have an outline in another colour, or the background is opaque but guessed wrong); `--iso 0.35` — a lower threshold for pale or thin artwork; `--tol 1.3` — fewer false corners on a noisy JPEG (0.8 by default).

## 2. Measure — and write down what drifts

`node tools/measure.mjs` prints four blocks.

- **DIRECTIONS** — families of angles (0 is horizontal, 90 is vertical, 45 is `\`, 135 is `/`), the spread inside each and the slope `k = dx/dy` for `K(k, c)`. A narrow family next to a round value (45.0…46.8) means "meant as 45°, drawn unevenly". A wide one (a spread over 2°) is listed edge by edge: see whether it is one direction or two that have merged (45.6–47.8 and 49–50 are different strokes). Decide by the long edges: the angle of a 15–30 px cut cannot be trusted.
- **LEVELS** — the heights of horizontal edges and the step from the previous one: cap line, baseline, tops and bottoms of the bars. The steps give the bar weight and the slit height directly; vertical edges are listed the same way along x.
- **FAMILY** — every slanted family line by line: the constant `c`, the **true** distance to the previous line and a point on the line. The distance between the two sides of one stroke is its weight; between the lines of neighbouring letters it is the width of the channel. Which edges are neighbours you can tell from their numbers on the views.
- **RUNS** — the commonest lengths of ink and of gaps. The main ink peak down the columns is the bar weight; along the rows it is a stem or the horizontal cut of a diagonal (weight × √2 at 45°). Two gap peaks (say 21 and 31) mean the gaps are inconsistent.

`node tools/measure.mjs <k>` (or `all`) prints the edges of an outline as ready lines: `H(y)`, `V(x)` or `thru(k, x, y)` — a line through the middle of the edge. Nothing has to be converted into constants by hand: put in your own slope `k`, the one chosen for the family, and take the point as it is.

Write the findings down as numbers — in a comment at the top of `logo.mjs`, next to the numbers they will turn into: the height of every line, bar, stem, diagonal, gaps, slant; which repeated letters are drawn differently; what is detached, what ends in mid-air. The list is not only for you: it becomes the first part of the report ("was 21 and 31 — now 22").

Sharp tips are blunted in a raster, so a corner-to-corner chord on a short cut lies by 2–3°. The tool fits a line through the middle 60 % of the edge — trust it, not the corner coordinates. For the same reason do not chase a pixel at the tips: a vector that is rendered and digitised back comes out about 1 px shorter.

## 3. Decide the system — like a type designer

The task is not to "tidy up each letter" but to find the few numbers that everything is built from. Take rounded values near what you measured most often, and stay in source pixels.

1. **One height and shared levels.** Lines that differ by a few per cent (143 and 153) are unevenness of the generation: bring both to the height of the main line. Keep a different size only when it is clearly intended (a caption half the size) — then it is two grids that share the gap and the angles. If the letters have horizontal slits, assemble the height from them: `CAP = n × BAR + m × HAIR` (three bars and two slits, and so on) — then E, R, S, B have the same levels across the whole word. A bar that sits 5–8 px off a level in the source moves onto the level. A detail with no counterpart in other letters (the crossbar of an A) is tied to the nearest level; if that level is further away than a quarter of a bar, leave the detail where it is and even out only its weight and gap.
2. **One stroke.** Bars, stems and diagonals have one true weight. If the contrast in the source is stable (stems are heavier than bars everywhere), keep two numbers: horizontals are `BAR`, stems and diagonals are `STEM`. A special weight of one detail that repeats in every instance of the letter (a thinner crossbar in both A's) is a decision, not noise: make it a parameter and name it in the report. A stroke does not change weight along its length: a stem does not turn into a wedge for the sake of anything.
3. **One gap.** Slits inside letters, channels between letters and usually the space between lines are one value, `HAIR`. Every channel is an even band with parallel sides.
4. **Few directions.** Horizontal, one stem direction and, as a rule, two diagonals. In an upright design that is the pair `K(D, c)` and `K(-D, c)`; in an italic with stems `K(-S, c)` the same pair leans together with the stems: `K(D - S, c)` and `K(-D - S, c)`. The directions are set by the long strokes — the legs of A, V, K, the diagonal of N; short cuts and chamfers follow them: the eye does not notice a cut turned by 10–15°, but a leg at another angle changes the letter. Keep a third direction only when a long stroke stands on it that cannot be turned without spoiling the letter — and then any side that faces it across a gap runs parallel to it. A wedge between letters whose sides run at 45° and 59° reads as a mistake, even if each letter on its own is neat.
5. **Repeated letters are one drawing.** If their neighbours force them to differ (a letter is nested into the next one), keep the levels and the profile of the free side in common.
6. **Remove slop without asking.** Notches and hooks at joints, wedge-shaped slits that do not separate two strokes, steps of a few pixels, bulges on a diagonal, rounded corners in sharp artwork, detached fragments, strokes that end in mid-air. The sign: the detail is smaller than a third of the stroke or narrower than the gap, and without it the letter is still the same letter. A detail that repeats in two identical letters is not intent because of that — a generator repeats its habits, and evening them out "as they are" makes them permanent.
7. **Keep character and name it.** Character is what can be seen at 100 px and named with a word: a ligature, a spike, a "wing", an interlock, a cut at the end of a stroke. Keep it, bring it into the system and list it in the report so the user can undo it. If you want to remove a noticeable detail, deliver the work with it and ask about it in one question instead of stopping before you start.
8. **Legibility outranks fidelity.** Look at the word 100 px wide before polishing the geometry. A ligature that breaks the skeleton of a letter (a shared bar turns Z into 7) goes. A detached part of a letter is joined back. A short diagonal squeezed between two bars reads as a lump — a diagonal should run from the cap line to the baseline. A joint of strokes is no thinner than the stroke itself.
9. **Air is drawn too.** Once the gaps are evened out, "pockets" remain between the letters. They are closed by extending the **ends** of strokes to the gap line: a bar reaches out to its neighbour, a leg is cut along the neighbour's line — the stroke itself does not get heavier. A pocket that could only be closed by thickening a stem stays: it is the letter's own opening (the open bowl of R, the triangle under the crossbar of A). Give it sides that lie on the system's directions.
10. **Alignments.** Find 2–3 verticals that almost coincide in the source (a tip under a tip, a stem above the edge of the neighbouring line) and make them exact.
11. **Ends.** Decide one rule for sharp and cut ends (for example: free ends are cut by one gap, ends inside channels stay sharp) and apply it everywhere.

When rules argue, the one that stands higher wins:

1. the letter reads and stays that letter;
2. gaps are even bands of one width;
3. a stroke has one weight along its whole length;
4. shared levels;
5. fewer directions;
6. the exact position of a detail from the source.

And above all of this, the mark must stay recognisable: the silhouette, the proportions and the named details of character stay in place.

Do not ask permission for every decision — make it, and name the two or three that change the look most in the report, together with the parameter that brings each of them back.

## 4. Build: `logo.mjs`

Start from the example: `cp tools/logo.example.mjs logo.mjs` — it has two letters and the whole contract (measurements in a comment, the system `P`, levels, nesting a neighbour, a counter, the exports). Keep the structure, replace the system and the letters. There is no need to build the example itself.

How the drawing works:

- **Coordinates are source pixels.** Draw directly in raster coordinates: `X0`, `Y0` in the example are where the lettering starts in the image (the left tip of the first letter and the cap line from LEVELS). Then the numbers in `logo.mjs`, on the `view.mjs` views, in the measurements and in `qa.mjs crop` are the same numbers. Export `PLACE = { x, y, scale }` only if you draw in coordinates of your own.
- **An outline is a list of lines walked clockwise**; the corners are their intersections. Corner coordinates are never typed by hand: a line is given by a direction and one number, so "almost 45°" is impossible. `[line, r]` rounds the corner after that line; two roundings may take up an edge completely, so a square with a radius of half its side is an exact circle.
- **Few lines come from the raster, the rest are derived.** Put a reference line through the middle of its edge — `thru(k, x, y)` from `measure.mjs <k>` with your own `k`. The other side of the stroke is `shift(first, weight)`, a level is `H(Y0 + …)`, the neighbour's edge is `shift(edge, HAIR)`. The fewer independent numbers there are, the fewer places where something can drift apart.
- **A neighbour is built from its neighbour.** The left edge of the next letter is `shift(right edge of the previous one, HAIR)`. The gap comes out exact and parallel by itself instead of being fitted. Build from left to right from one point; tie the second line to the first (by a shared stroke, an alignment), not by separate coordinates.
- **`shift` moves by the true distance** — perpendicular to the line. A line at 45° then moves by `d × √2` horizontally; mixing up these two numbers is the commonest mistake.
- **A counter is the outer lines shifted inward by the stroke** (`shift(edge, ±BAR)`), as a separate part of the same glyph; the even-odd fill cuts it out by itself. That keeps the stroke the same on all sides.
- **A letter is one outer outline.** Parts of a glyph are not added together but subtracted from one another (even-odd): two overlapping pieces leave a hole where they overlap. Only counters and islands go in as separate parts.
- **Everything debatable is a parameter in `P`.** Then a variant is checked with one command (`node tools/build.mjs --set WING=51`), compared with one command (`qa.mjs variants`) and brought back with one number. `build.mjs` takes the gap for its checks from `P.HAIR`.
- **One letter is one `<path id>`**, so that letters can be animated and coloured separately. Letters joined by a shared stroke go in as one outline — say so in the report.

The kit in `tools/geom.mjs`:

| Function | What it gives |
|---|---|
| `H(y)`, `V(x)` | a horizontal, a vertical |
| `BK(c)`, `FW(c)` | the `\` line `x − y = c` and the `/` line `x + y = c`, both at 45° |
| `K(k, c)` | any line `x − k·y = c`, `k = dx/dy` (an italic stem with a 1:5 slant is `K(-0.2, c)`) |
| `thru(k, x, y)` | the line of slope `k` through a point |
| `shift(l, d)` | a parallel copy at the true distance `d` (towards +x; for `H`, downwards) |
| `move(l, tx, ty)` | a translated line — this is how a letter is repeated on another line |
| `xAt(l, y)`, `yAt(l, x)`, `meet(a, b)` | a point on a line, an intersection |
| `outline([...])` | an outline made of lines; it is also a part of a glyph in `GLYPHS` |

## 5. Check — by script and by eye

`node tools/build.mjs` writes the SVGs and prints a report; the work is not done until the report ends with `construction is clean`. Everything marked `!!` is an error.

- `!! … crosses itself` — the lines of an outline are listed in the wrong order, or there is one line too many; open `qa.mjs crop` at that spot.
- **gaps between parts** — every channel must be exactly `HAIR`. `wider than a hairline` is acceptable only where two corners face each other across a junction, not along a channel; check every such place.
- **thinnest wall around each counter** — the stroke weight around a counter; it must match your stroke.
- **narrowest place inside each outline** — a `slit` (it must be exactly `HAIR`) or a `neck` (the neck of a joint: no thinner than the stroke, otherwise the joint is weak).
- **shortest edges** — every short edge must be something you meant to draw. An edge of a couple of pixels is a forgotten step, that is, slop of your own making.

The script proves the gaps, the slits, the joints and the absence of crossings. It does not measure that the weights are equal — that holds because the sides of a stroke are derived with `shift`; where a weight is given a number of its own, check it against the walls and necks in the report.

Then by eye — every command writes a PNG and prints its path; open it and look:

- `node tools/qa.mjs overlay` — the drawing over the whole source; `node tools/qa.mjs overlay <x> <y> <w> <h> [name]` — up close, with the box in source pixels. The drawing must lie on the raster; every deviation is a decision you can name. Go through every letter up close.
- `node tools/qa.mjs crop <x> <y> <w> <h> [name]` — the drawing alone, without the raster. Look at every pair of neighbouring letters this way: is the gap an even band?
- `node tools/qa.mjs compare` — the source and the redraw side by side and at small sizes. The word must read no worse than the source at 110 and 70 px.
- `node tools/qa.mjs variants '[{"label":"A: as is"},{"label":"B: smaller wing","WING":51}]'` — a debatable decision in two versions. Do not reason blind about which one is better: render both and choose by eye.

As long as you yourself can circle a spot in the picture and say "this is crooked", fix it instead of delivering.

## 6. Export and report

```bash
cd "<Project>" && node tools/build.mjs --png && node tools/qa.mjs compare && node tools/qa.mjs grid
```

`out/` will then hold: `<NAME>.svg` (on a background; the colours change with the flags `--fg '#000000' --bg '#ffffff'`), `<NAME>-white.svg` and `<NAME>-black.svg` (transparent, tight box), `<NAME>-4k.png`, `<NAME>-white-4k.png` (with alpha), `compare.png`, `grid.png` (the grid: levels, lines and notes from `GUIDES`). Show the user the SVG, the comparison and the grid.

The report is short, in the user's language, with no internal names from the code:

```
<One sentence: what was done and on which system — height, stroke, gap, angles.>
<What the script confirmed and what was not checked (for example: not opened in Figma or Illustrator).>

What was crooked and what was fixed:
- **Gaps.** Were 21 and 31 mixed together — now 22 everywhere, with parallel sides.
- **<Letter or property>.** <was → now, with a number or an observation>

Kept as in the source: <the large characteristic details>.

Decisions that change the look more than the rest: <2–3 of them>. Any of them comes back with one parameter.

Files: <links>
```

The "was" numbers come from section 2. If something was not done or not checked, say so.

## 7. Revisions from feedback

A circled spot is an example of a class, not the only mistake: find all the places of the same kind and fix the whole class, otherwise the next screenshot will be about the neighbouring letter. Before a large rework, copy the current state into `v<N>_<what it is>/`.

| What they say | What it means |
|---|---|
| "slop", "moments like these" | Remove the whole class of small details at joints (rule 6), not only the circled ones. |
| "the weights differ", "the sizes differ", "the slant differs" | A straightened trace is not enough — one system is needed (rules 1–4). |
| "too much air", "different diagonals" | A gap must be an even band with parallel sides (rules 3, 4, 9). |
| "it doesn't read", a single letter in the screenshot | The problem is in the skeleton of the letter: a ligature, a short diagonal, a detached part (rule 8). Check at 100 px first. |
| "keep it" | The detail is intent. Keep it, bring it onto the grid and do not offer to remove it again. |
| "not rounded", arrows into the notches of a curved mark | The lead-in arcs were dropped and the notches became slots (section 8). Restore them in every notch, not only the marked ones. |
| "I don't like this letter", "it doesn't match the others" | The system is fine and one letter is not. Keep everything else fixed, make that letter's shape a set of parameters and show four to seven variants of it in the word, each with a close-up (`qa.mjs variants`, or one `--set` build per variant). They answer with a number. |
| A note on a shape that can be read two ways ("don't cut the top and bottom of the G") | Do not choose a reading and redraw: a wrong guess costs a round. Show two or three readings side by side, or ask for a scribble — a line drawn over the letter settles it at once. |
| "rounder", "softer", "more geometric" about a shape they have already approved | A small refinement of that shape, not a new system. Change one thing a little (round the tips with a small circle) and show the steps as A / B / C beside the current one. A re-systematised redraw of an approved mark — new module, new radii — usually comes back with "keep the previous one, just soften it". |
| "smaller gap", "the icon a bit bigger" about a lockup | Change the rule, not the coordinates (section 10): a new multiple of the cap height or a new guide, and say what the rule is now. |

## 8. Curved marks: lines and circles

A swoosh, a flame, a leaf, a monogram of arcs has almost no straight edges, so `measure.mjs` says little about it. The principle stays: the raster is only measured, and the mark is **built** — here from straight lines and **full circles**. A piece of the outline runs along one of them and ends where it meets the next; a tangent meeting is a smooth joint, a crossing is a sharp tip. Sections 0–1 (folder, trace, views) and 6–7 (export, report, revisions) apply unchanged.

**Measure.** `node tools/arcs.mjs` cuts every outline at its sharp corners and covers each piece with the fewest lines and arcs that stay within `--tol` px of the trace (1.5 by default). It prints each primitive — radius, centre, sweep, the angle of a straight run — and draws them over the trace with every circle shown in full (`trace/arcs.png`). Run it twice, coarse and fine (`--tol 2.5`, then `--tol 0.9 --out trace/arcs_fine.json`), and read:

- **the sharp corners** — the tips. Add up the coordinates of opposite tips: if every pair gives the same sum, the mark has half-turn symmetry about the middle of those pairs; equal x or y with mirrored partners means an axis. Symmetry found within a pixel or two is intent — build one half and get the other with `turn` (or by mirroring the anchors);
- **the radii** — they come in clusters (13–18, 350–600, 800–1000…). Each cluster is one radius of the system. The radius of a short or shallow arc is unreliable (the same edge gives 1660 coarse and 2230 fine): take the range the two runs bracket, and decide by the long arcs;
- **the straight runs** and their angles;
- **the arcs that lead into a tight turn.** A notch, a hook or the inside of a swoosh is rarely one small circle: each side runs into the end through a lead-in arc a few times larger (end r 15, lead-ins r 60–100, one of them r 440). The lead-ins are what makes a notch read as round — they are character, not slop. Joining the long edges straight to the end circle is the commonest mistake with curved marks: the numbers barely notice (6 px on a 1200 px mark), but every round notch turns into a slot, and that is the first thing the user circles.

**Decide the system** — the same thinking as section 3, in the terms of curves:

1. **One module `U`.** Take the smallest feature that repeats (the radius of a notch end, a stroke) and round it so that the whole mark comes out in whole modules: a flash 1205 × 480 with notch ends of 13–18 became 60 × 24 modules of 20.
2. **Few radii in a simple ratio** — `R : 2R : 4R`, or whole numbers of modules. Two clusters that overlap (802–1004 and 795–942) are one radius.
3. **Anchors on the grid.** Tips and the centres of small circles sit on a half-module grid around the centre of the mark (`at(u, v)` in the example); move them off it only by a quarter, and only when the overlay demands it.
4. **Circles are defined by conditions, not by fitted centres**: this radius through these two points; touching that line and that circle; through a tip and wrapping the notch end. Then tangency is exact by construction, and the only free numbers are the module, the radii and the anchors.
5. **Straight runs get round angles** (15°, 30°, 45°) when the measured angle is within a degree or so; a long edge that bulges by more than about 0.5 % of its length is an arc, not a line.
6. **A notch is an end circle and two lead-in arcs.** Each lead-in wraps the end circle and touches it (its centre lies behind the end centre, at the difference of the radii, in the direction away from the touching point), and the long edge of that side wraps the lead-in in turn. The parameters of a notch: its centre, the end radius, the two lead-in radii and the two directions in which the end circle hands over to them.
7. **Everything debatable is a parameter in `P`**, as before: radii, the position of a notch, an angle.

**Build** — start from `cp tools/logo.curve.example.mjs logo.mjs`. The kit in `tools/curves.mjs` (lines from `geom.mjs` work alongside):

| Function | What it gives |
|---|---|
| `C(cx, cy, r)` | a circle |
| `lineAt(deg, x, y)`, `lineThru(p, q)` | a line at an angle (0 horizontal, 90 vertical, 45 `\`, 135 `/`) through a point; a line through two points |
| `circleThru(p, q, r, near)` | the circle of radius `r` through two points, its centre on the `near` side |
| `circleTouching(a, b, r, near, inside)` | the circle of radius `r` that touches two lines or circles; `inside` says, per circle, whether it sits inside it |
| `circleOnLineAt(l, at, r, near)` | the circle of radius `r` that touches line `l` at the point `at` |
| `tangentFrom(p, k, near)` | the line from point `p` that touches circle `k` |
| `grow(c, d)`, `offsetLine(l, d, near)` | the same circle with the radius changed by `d`; a parallel line — the loci used for conditions the helpers above do not cover |
| `cross(a, b, near)`, `touchPoint(a, b)`, `foot(l, p)` | where two primitives meet (the answer closest to `near`); where two tangent circles touch; the point of a line closest to `p` |
| `turn(x, o)` | a point, line or circle turned half a turn about `o` |
| `curve([{ on, to, cw, tag }, ...])` | the outline: piece i runs along `on` and ends where it meets the next piece, near `to`; `cw` is the direction along a circle as seen on screen; `tag` is its label on the construction sheet |

Walk the outline clockwise. `to` and every `near` are hints that pick one of two possible answers — give a rough point from the measurements or, better, a computed one (`touchPoint`, `foot`, an anchor). An error "do not meet" or "misses a circle" means the conditions contradict each other: a radius too small to span two points, a circle asked to touch something it cannot reach.

**Check.** `node tools/build.mjs` still proves the outline (no crossings, necks, shortest edges), and `qa.mjs overlay`, `crop`, `compare` and `variants` work as before. Add:

- `node tools/guides.mjs deviation` — the median and the largest distance between the trace and the redraw, both ways, and where the largest are. A faithful redraw keeps the median under about 0.2 % of the mark's longer side and the largest under about 0.6 % (1.8 and 6 px for a 1200 px mark); a larger spot must be a decision you can name — a flare removed, an edge straightened. `--set KEY=VALUE` works here too, so a parameter can be searched in a loop and chosen by the numbers, then confirmed on the overlay.
- `node tools/guides.mjs joints` — every joint of the outline: smooth (the two pieces share a tangent) or a corner with its angle. The sharp tips should be the only corners; a corner of a degree or two is a tangent joint that was fitted instead of constructed.
- **Tips.** A razor tip disappears in small sizes and in print. When the brief allows, round every outer tip with one small circle that touches both of its edges (`circleTouching`); mind that on an acute tip this costs length — a 15° tip rounded by r becomes about 6.7 r shorter — so say what it did to the size.
- Up close (`qa.mjs overlay <box>`), look at every tip and every notch end: that is where a wrong radius or a wrong hint shows. Judge a notch by its own shape, next to the source, not by the deviation of the whole mark.
- When a script searches the parameters, tune one notch at a time and measure only its box — on the whole mark a 5 px miss at a notch is lost in the average. Score both ways (trace → redraw and redraw → trace) and reject any outline in which an arc sweeps more than half a turn: an outline that goes the long way round a circle still passes close to every trace point, so a one-way score calls it the best.

**The construction sheet.** `node tools/guides.mjs sheet --fill` writes `out/guides.svg` and `out/guides.png`: every circle in full and every line run to the edge in grey, the outline on top, a dot at each joint, the `tag` of each piece, the horizontals and verticals from `GUIDES.h` / `GUIDES.v`, the anchors from `GUIDES.points`, the notes underneath. Show it with the report. It is also a check: a circle that sits oddly among the others, or a label that needs a number like 2.37R, is a decision that has not been made yet.

In the report, name the module, the size in modules, the radii and their ratio, the angles and the symmetry; give the deviation numbers; list what was simplified (flares, a belly straightened) with the parameter that brings each back.

## 9. A leaned word: build it upright, then lean it whole

A slanted word (an oblique, "racing" lettering) is easiest to get right in two steps. Draw it upright first, where stems are verticals, bars are horizontals and every rule and check of sections 3–5 applies; then lean the finished construction as one piece. Leaning letter by letter, or drawing with `K(-S, c)` stems from the start, is worth it only when the source has true italic forms — different shapes, not the same shapes leaned.

`node tools/lean.mjs <degrees>` shears every outline of `logo.mjs` about the baseline (`--base <y>`, else `GUIDES.h.base`, else the bottom of the artwork) and writes `out/<NAME>-lean<deg>.svg`, `-white.svg` and `-black.svg`; `--png` adds a 4K PNG, and `--set`, `--pad`, `--fg`, `--bg` work as in `build.mjs`. A positive angle leans to the right. What a lean keeps and what it changes:

- **Heights, the baseline and every measure along the row stay.** A stem 92 wide is still 92 across, a gap of 8 is still 8. The true thickness of a stem shrinks by the cosine of the angle (92 → 85 at 23°), so a heavy upright word reads a little lighter once leaned — judge the weight on the leaned version, and if it lost too much, thicken the upright stems.
- **Everything upright ends up parallel.** The side of a cut, the edge of a counter, the end of a bar: whatever was vertical in the construction now runs along the stems, with no extra work. That is the reason to cut a notch with one upright side.
- **Diagonals stop being a pair.** Leaning to the right makes a `\` stroke steeper and a `/` stroke flatter, and their thickness across changes with them. Look at Z, N, A, V, K after the lean: if a diagonal now reads thin or flat, change its thickness in the upright drawing (it is a parameter) and lean again.
- **Circles become ellipses.** The tool turns every arc into curves, so round corners and bowls lean with the word. That is how an oblique should look; do not "correct" them back to circles.

Run `build.mjs` on the upright construction first: the lean keeps what was proved there (no crossings, even gaps along the row) and adds nothing to check except the look. Keep the upright project as the source of truth — a variant is `--set` on it, and every variant is leaned by the same command.

**The angle** comes from what the word has to sit next to: the direction of the icon's main stroke, the side of a plate — or from the source, if it was already slanted (the stem family in DIRECTIONS). Show two or three angles side by side on the real lockup (15° and 23°) instead of arguing about a number.

In the report give the angle, say that the word was built upright and leaned as a whole, and name what changed with it (the width grew by cap × tan of the angle).

## 10. Mark and word together: lockups by guides

When the icon and the word are both built, "put them together" is a construction too, not a nudge by eye. The user will ask why the gap is what it is, and the answer should be a line taken from the letters.

1. **One unit: the cap height of the word, `X`.** Every size and distance in a lockup is a multiple of it — icon 1.4X high, gap 0.5X, pads 0.5X and 0.4X. The lockup then scales as one thing and its rules fit in a small table.
2. **Size by weight, not by box.** An icon with thin tips has to be taller than the caps to hold its own beside a heavy word (1.25–1.5X in a row). In a stack it is as wide as the word between its visual ends (see 4), not as wide as the word's box.
3. **Distances from features, not from boxes.** Find what actually faces what: a tip, a corner, the slanted side of the first letter. Beside a leaned word, measure the gap along the horizontal from the icon's tip to the slanted edge of the first letter — one stroke of the word is a good value — and let the boxes fall where they fall, even at an odd 0.16X apart.
4. **Alignment lines from the letters.** A leaned word looks narrower than its box: its visual ends are the verticals through the top-left corner of the first letter and the bottom-right corner of the last. Centre and fit things between those two lines.
5. **A plate follows the word.** Its sides lean at the word's angle; pads and corner radius are given in X.
6. **The usual set**, each for a place: a row (the primary one, for wide places), a stack (square places, back prints), the icon alone (small sizes), the word alone, the word on a plate (labels, patches, photographs and busy grounds). Assemble every one from the same pieces; never redraw the icon or the word for a lockup.
7. **Clear space and minimum size from the same unit.** Clear space is one stroke of the word or 0.5X. Find the minimum size by rendering the lockup at falling sizes until the thinnest gap closes (a gap of 8 in a cap of 152 closes near a cap height of 16 px) and report the size you saw, not a guess.
8. **Show the guides.** A sheet with the unit, the extension lines and the labels (1.4X, 0.6X) is what makes a lockup defensible, and a label like 0.47X on it exposes a decision that has not been made yet.

The pieces are the SVGs in `out/`. Place them with whatever the project already uses; a short script that puts the paths side by side with a transform is enough, as long as the numbers in it are the multiples of X and the guides, written once.

## Pitfalls

- White on transparent looks like an empty file — see section 1.
- In zsh an unquoted variable is not split on spaces: pass the width and the height as separate arguments, not as one string. The same bites a loop over `--set` variants: build the arguments as an array (`a=(); a+=(--set "R=440")`, then `"${a[@]}"`), otherwise every variant silently runs with the defaults and prints identical numbers.
- Extract the tools from this file on disk with the command in section 0. Never retype them from the conversation: when the skill is called with words after its name, the copy shown there has those words pasted into the shell script.
- A curve built with `curves.mjs` has no letter spacing to check, so `build.mjs` prints an empty gap list for it — the proof for a curved mark is the deviation and the overlay.
- Chrome captures an SVG at the SVG's own size, so `build.mjs` makes the frame in whole pixels and sets the window itself; when you call `sh tools/shot.sh <in> <out.png> <w> <h> [scale] [rrggbbaa]` by hand, the sizes must match the frame. Chrome keeps its temporary profile outside the project, in `$TMPDIR/logo-vector-redraw-chrome`.
- `trace/source.png` is overwritten on every trace — do not put anything of your own there. If you change `NAME`, delete the files with the old name from `out/`; they do not disappear by themselves.
- Trace a multi-colour mark layer by layer (`--bg` is the colour to measure from, `--iso` is the threshold) and keep the layers as separate sets of glyphs; `build.mjs` paints everything in one colour, so add the layer colours in your copy of it.
- Take the size and the proportion of a mark from its outline, not from the control points of its curves: the points of a curve lie outside it, so a box read from them is too big (2.38 : 1 where the mark is 2.51 : 1). `build.mjs` and `lean.mjs` print the size of the artwork itself.
- A PNG of an SVG made outside the tools: wrap the SVG in a small HTML page that sets its size (an `<img>` filling the window with `object-fit: contain`). Chrome draws a bare SVG at the SVG's own size and leaves the rest of the window empty.
- Do not edit the raster and do not repair letters in the PNG: everything is decided in the drawing.
- The raster gives only numbers and proportions. If the drawing no longer looks like the source, it is already a different logo; go back to the overlay.

## Appendix — tools

There is no need to read the sources below: extract them with the command from section 0 and run them. If a particular logo needs a special sheet or measurement, edit the copy in the project folder.

### `tools/shot.sh`

```sh file=tools/shot.sh
#!/bin/sh
# Rasterise an .svg or .html file with headless Chrome (own throw-away profile; nothing gets installed).
# usage: sh tools/shot.sh <in.svg|in.html> <out.png> <width> <height> [scale=1] [background rrggbbaa=000000ff]
set -e
SRC="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
OUT="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
BIN="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
if [ ! -x "$BIN" ]; then
  for c in "/Applications/Chromium.app/Contents/MacOS/Chromium" "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" \
           "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" "$(command -v google-chrome || true)" "$(command -v chromium || true)"; do
    if [ -n "$c" ] && [ -x "$c" ]; then BIN="$c"; break; fi
  done
fi
[ -x "$BIN" ] || { echo "no Chrome-family browser found; set CHROME=/path/to/the/binary" >&2; exit 1; }
rm -f "$OUT"
"$BIN" --headless=new --disable-gpu --hide-scrollbars --no-first-run --no-default-browser-check \
  --user-data-dir="${TMPDIR:-/tmp}/logo-vector-redraw-chrome" --force-device-scale-factor="${5:-1}" \
  --default-background-color="${6:-000000ff}" --window-size="$3,$4" --screenshot="$OUT" "file://$SRC" >/dev/null 2>&1
[ -s "$OUT" ] || { echo "screenshot failed: $OUT" >&2; exit 1; }
echo "wrote $OUT"
```

### `tools/trace.mjs`

```js file=tools/trace.mjs
// trace.mjs — read a raster logo, decide where the ink is, pull out its outlines at sub-pixel accuracy
// (marching squares) and cut every outline into straight runs. Pure Node; `sips` only converts non-PNG input.
// usage (from the project folder):  node tools/trace.mjs <image> [--bg auto|#rrggbb] [--iso 0.5] [--tol 0.8] [--min 12]
// writes trace/source.png, trace/ink.png (what the tracer saw: ink white on black), trace/contours.json and
// trace/traced.svg (the raw 1:1 outline, straight between the detected corners — a fallback, not the deliverable)
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, existsSync, rmSync } from 'node:fs';
import { inflateSync, deflateSync } from 'node:zlib';
import { execFileSync } from 'node:child_process';

export function readPNG(file) {
  const b = readFileSync(file);
  if (b.length < 8 || b.readUInt32BE(0) !== 0x89504e47) throw new Error('not a PNG: ' + file);
  let p = 8, w = 0, h = 0, depth = 8, ct = 6, il = 0, pal = null, trns = null; const idat = [];
  while (p + 8 <= b.length) {
    const len = b.readUInt32BE(p), type = b.toString('latin1', p + 4, p + 8), d = b.subarray(p + 8, p + 8 + len);
    if (type === 'IHDR') { w = d.readUInt32BE(0); h = d.readUInt32BE(4); depth = d[8]; ct = d[9]; il = d[12]; }
    else if (type === 'PLTE') pal = d; else if (type === 'tRNS') trns = d; else if (type === 'IDAT') idat.push(d);
    p += 12 + len;
  }
  if (il) throw new Error('interlaced PNG');
  const ch = [1, 0, 3, 1, 2, 0, 4][ct], bits = ch * depth, bpp = Math.max(1, bits >> 3), stride = Math.ceil(w * bits / 8);
  const raw = inflateSync(Buffer.concat(idat)), px = Buffer.alloc(stride * h);
  for (let y = 0; y < h; y++) {                                  // undo the five PNG row filters
    const f = raw[y * (stride + 1)], src = y * (stride + 1) + 1, dst = y * stride;
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? px[dst + x - bpp] : 0, up = y ? px[dst + x - stride] : 0, c = x >= bpp && y ? px[dst + x - stride - bpp] : 0;
      let v = raw[src + x];
      if (f === 1) v += a; else if (f === 2) v += up; else if (f === 3) v += (a + up) >> 1;
      else if (f === 4) { const pa = Math.abs(up - c), pb = Math.abs(a - c), pc = Math.abs(a + up - 2 * c); v += pa <= pb && pa <= pc ? a : pb <= pc ? up : c; }
      px[dst + x] = v & 255;
    }
  }
  const rgba = new Uint8Array(w * h * 4), step = depth === 16 ? 2 : 1, max = (1 << depth) - 1;
  const smp = (row, i) => depth >= 8 ? px[row + i * step] : (px[row + ((i * depth) >> 3)] >> (8 - depth - ((i * depth) & 7))) & max;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const row = y * stride, o = (y * w + x) * 4; let r, g, bl, al = 255;
    if (ct === 3) { const i = smp(row, x); r = pal[i * 3]; g = pal[i * 3 + 1]; bl = pal[i * 3 + 2]; if (trns && i < trns.length) al = trns[i]; }
    else if (ct === 0 || ct === 4) { r = g = bl = depth < 8 ? smp(row, x) * 255 / max : smp(row, x * ch); if (ct === 4) al = smp(row, x * ch + 1); }
    else { r = smp(row, x * ch); g = smp(row, x * ch + 1); bl = smp(row, x * ch + 2); if (ct === 6) al = smp(row, x * ch + 3); }
    rgba[o] = r; rgba[o + 1] = g; rgba[o + 2] = bl; rgba[o + 3] = al;
  }
  return { w, h, rgba };
}

const CRC = Array.from({ length: 256 }, (_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c >>> 0; });
const crc32 = buf => { let c = 0xffffffff; for (let i = 0; i < buf.length; i++) c = CRC[(c ^ buf[i]) & 255] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
export function writeGreyPNG(file, w, h, grey) {
  const raw = Buffer.alloc((w + 1) * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) raw[y * (w + 1) + 1 + x] = grey[y * w + x];
  const chunk = (type, data) => { const td = Buffer.concat([Buffer.from(type, 'latin1'), data]), o = Buffer.alloc(8 + td.length); o.writeUInt32BE(data.length, 0); td.copy(o, 4); o.writeUInt32BE(crc32(td), 4 + td.length); return o; };
  const ihdr = Buffer.alloc(13); ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4); ihdr[8] = 8;
  writeFileSync(file, Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', deflateSync(raw)), chunk('IEND', Buffer.alloc(0))]));
}

// Where is the ink? A picture with real transparency: ink = opacity. An opaque picture: ink = colour distance from
// the background (the median colour of the outer frame). `--bg #rrggbb` forces the second way on any picture.
export function inkMap({ w, h, rgba }, bgOpt = 'auto') {
  let minA = 255; for (let i = 3; i < rgba.length; i += 4) if (rgba[i] < minA) minA = rgba[i];
  const g = new Float32Array(w * h);
  if (minA < 128 && bgOpt === 'auto') { for (let i = 0; i < w * h; i++) g[i] = rgba[i * 4 + 3]; return { w, h, g, mode: 'alpha (ink = everything opaque)' }; }
  let bg;
  if (bgOpt !== 'auto') bg = [1, 3, 5].map(i => parseInt(bgOpt.slice(i, i + 2), 16));
  else {
    const cs = [[], [], []], take = (x, y) => { const o = (y * w + x) * 4; for (let c = 0; c < 3; c++) cs[c].push(rgba[o + c]); };
    for (let x = 0; x < w; x++) { take(x, 0); take(x, h - 1); } for (let y = 0; y < h; y++) { take(0, y); take(w - 1, y); }
    bg = cs.map(a => a.sort((p, q) => p - q)[a.length >> 1]);
  }
  const hist = new Uint32Array(443); let top = 0;
  for (let i = 0; i < w * h; i++) {
    const o = i * 4, a = rgba[o + 3] / 255, d = a * Math.hypot(rgba[o] - bg[0], rgba[o + 1] - bg[1], rgba[o + 2] - bg[2]);
    g[i] = d; hist[Math.round(d)]++; if (d > top) top = d;
  }
  let n = 0, acc = 0, full = top; const from = Math.ceil(top * 0.25);
  for (let v = from; v < 443; v++) n += hist[v];
  for (let v = from; v < 443; v++) { acc += hist[v]; if (acc >= n * 0.5) { full = v; break; } }      // full ink = the median inked level
  for (let i = 0; i < w * h; i++) g[i] = Math.min(255, g[i] / (full || 1) * 255);
  return { w, h, g, mode: `distance from background #${bg.map(v => v.toString(16).padStart(2, '0')).join('')}` };
}

// marching squares; pixel centres sit at (i+.5, j+.5) so results are in image pixels
export function contours({ w, h, g }, iso = 127.5) {
  const W = w + 2, Hh = h + 2;                       // a 1px empty border closes every outline
  const v = (i, j) => (i < 1 || j < 1 || i > w || j > h) ? 0 : g[(j - 1) * w + (i - 1)];
  const segs = [], at = new Map();
  const hpt = (i, j) => { const a = v(i, j), b = v(i + 1, j); return ['h' + i + ',' + j, [i + (iso - a) / (b - a) - .5, j - .5]]; };
  const vpt = (i, j) => { const a = v(i, j), b = v(i, j + 1); return ['v' + i + ',' + j, [i - .5, j + (iso - a) / (b - a) - .5]]; };
  const add = (p, q) => { const k = segs.length; segs.push([p, q]); for (const e of [p, q]) { if (!at.has(e[0])) at.set(e[0], []); at.get(e[0]).push(k); } };
  for (let j = 0; j < Hh - 1; j++) for (let i = 0; i < W - 1; i++) {
    const a = v(i, j) > iso, b = v(i + 1, j) > iso, c = v(i + 1, j + 1) > iso, d = v(i, j + 1) > iso;
    const code = (a ? 8 : 0) | (b ? 4 : 0) | (c ? 2 : 0) | (d ? 1 : 0);
    if (code === 0 || code === 15) continue;
    const T = () => hpt(i, j), B = () => hpt(i, j + 1), Lf = () => vpt(i, j), R = () => vpt(i + 1, j);
    const mid = (v(i, j) + v(i + 1, j) + v(i + 1, j + 1) + v(i, j + 1)) / 4 > iso;
    switch (code) {
      case 1: case 14: add(Lf(), B()); break;
      case 2: case 13: add(B(), R()); break;
      case 3: case 12: add(Lf(), R()); break;
      case 4: case 11: add(T(), R()); break;
      case 6: case 9: add(T(), B()); break;
      case 7: case 8: add(Lf(), T()); break;
      case 5: if (mid) { add(Lf(), T()); add(B(), R()); } else { add(Lf(), B()); add(T(), R()); } break;
      case 10: if (mid) { add(Lf(), B()); add(T(), R()); } else { add(Lf(), T()); add(B(), R()); } break;
    }
  }
  const used = new Uint8Array(segs.length), loops = [];
  for (let s0 = 0; s0 < segs.length; s0++) {
    if (used[s0]) continue;
    const loop = []; let s = s0, from = segs[s0][0][0];
    while (!used[s]) {
      used[s] = 1;
      const [p, q] = segs[s], next = p[0] === from ? q : p;
      loop.push(p[0] === from ? p[1] : q[1]);
      from = next[0];
      const cand = at.get(from).find(k => !used[k]);
      if (cand === undefined) break;
      s = cand;
    }
    if (loop.length > 8) loops.push(loop);
  }
  return loops;
}

export const area = l => l.reduce((s, p, i) => { const q = l[(i + 1) % l.length]; return s + (p[0] * q[1] - q[0] * p[1]) / 2; }, 0);
export const inside = (pt, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a[1] > pt[1]) !== (b[1] > pt[1]) && pt[0] < (b[0] - a[0]) * (pt[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };

// Douglas–Peucker on a closed loop: the indices of the points where the outline turns
export function simplify(loop, tol) {
  const n = loop.length; let b = 0, best = -1;
  for (let i = 0; i < n; i++) { const d = (loop[i][0] - loop[0][0]) ** 2 + (loop[i][1] - loop[0][1]) ** 2; if (d > best) { best = d; b = i; } }
  const keep = new Uint8Array(n); keep[0] = keep[b] = 1;
  const rec = (i0, i1) => {
    const p = loop[i0 % n], q = loop[i1 % n], dx = q[0] - p[0], dy = q[1] - p[1], len = Math.hypot(dx, dy) || 1;
    let m = -1, mi = -1;
    for (let i = i0 + 1; i < i1; i++) { const r = loop[i % n], d = Math.abs((r[0] - p[0]) * dy - (r[1] - p[1]) * dx) / len; if (d > m) { m = d; mi = i; } }
    if (m > tol) { keep[mi % n] = 1; rec(i0, mi); rec(mi, i1); }
  };
  rec(0, b); rec(b, n);
  const idx = []; for (let i = 0; i < n; i++) if (keep[i]) idx.push(i);
  return idx;
}

if (process.argv[1] && process.argv[1].endsWith('trace.mjs')) {
  const args = process.argv.slice(2), opt = (name, def) => { const i = args.indexOf('--' + name); return i < 0 ? def : args.splice(i, 2)[1]; };
  const bgOpt = opt('bg', 'auto'), iso = +opt('iso', 0.5), tol = +opt('tol', 0.8), minArea = +opt('min', 12), src = args[0];
  if (!src || !existsSync(src)) { console.error(src ? 'no such file: ' + src : 'usage: node tools/trace.mjs <image> [--bg auto|#rrggbb] [--iso 0.5] [--tol 0.8] [--min 12]'); process.exit(1); }
  mkdirSync('trace', { recursive: true }); rmSync('trace/source.png', { force: true });      // never trace a stale copy
  const viaSips = () => { try { execFileSync('sips', ['-s', 'format', 'png', src, '--out', 'trace/source.png'], { stdio: 'pipe' }); } catch { /* checked below */ }
    if (!existsSync('trace/source.png')) { console.error('cannot convert ' + src + ' to PNG (this step needs macOS `sips`); save it as a plain, non-interlaced PNG and pass that'); process.exit(1); } };
  let img;
  if (/\.png$/i.test(src)) { copyFileSync(src, 'trace/source.png'); try { img = readPNG('trace/source.png'); } catch { viaSips(); } } else viaSips();
  img = img || readPNG('trace/source.png');
  const ink = inkMap(img, bgOpt);
  writeGreyPNG('trace/ink.png', ink.w, ink.h, Uint8Array.from(ink.g, v => Math.round(v)));
  const loops = contours(ink, iso * 255).filter(l => Math.abs(area(l)) > minArea).sort((p, q) => Math.abs(area(q)) - Math.abs(area(p)));
  const bb = l => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const p of l) { if (p[0] < a) a = p[0]; if (p[1] < b) b = p[1]; if (p[0] > c) c = p[0]; if (p[1] > d) d = p[1]; } return [a, b, c, d]; };
  const out = loops.map((l, k) => {
    let depth = 0, parent = -1; for (let j = 0; j < k; j++) if (inside(l[0], loops[j])) { depth++; parent = j; }
    return { k, kind: depth % 2 ? 'counter' : 'shape', parent, area: +Math.abs(area(l)).toFixed(1), n: l.length, bbox: bb(l).map(v => +v.toFixed(1)), pts: l.map(p => [+p[0].toFixed(3), +p[1].toFixed(3)]), corners: simplify(l, tol) };
  });
  writeFileSync('trace/contours.json', JSON.stringify({ source: src, w: img.w, h: img.h, mode: ink.mode, iso, tol, loops: out }));
  writeFileSync('trace/traced.svg', `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${img.w} ${img.h}" width="${img.w}" height="${img.h}">\n<title>raw 1:1 trace, not cleaned</title>\n<rect width="${img.w}" height="${img.h}" fill="#000"/>\n<path id="traced" fill="#fff" fill-rule="evenodd" d="${out.map(o => 'M' + o.corners.map(c => o.pts[c].map(v => +v.toFixed(1)).join(' ')).join('L') + 'Z').join(' ')}"/>\n</svg>\n`);
  console.log(`${img.w} x ${img.h}  ink: ${ink.mode}  —  ${out.filter(o => o.kind === 'shape').length} shapes, ${out.filter(o => o.kind === 'counter').length} counters`);
  for (const o of out) console.log(String(o.k).padStart(3), o.kind.padEnd(7), o.parent < 0 ? '      ' : ('in ' + o.parent).padEnd(6), 'area', String(o.area).padStart(9), 'corners', String(o.corners.length).padStart(3), ' bbox', o.bbox.join(' '));
}
```

### `tools/view.mjs`

```js file=tools/view.mjs
// view.mjs — look at the trace: ink map dimmed, traced outlines in red, corners numbered "outline.corner x,y".
// usage (from the project folder):  node tools/view.mjs [x y w h] [--out trace/view.png] [--px 1800]
// Without a box it shows the whole picture with outline numbers only; give a box to read corner coordinates.
import { readFileSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args.splice(i, 2)[1]; };
const out = opt('out', 'trace/view.png'), px = +opt('px', 1800);
const T = JSON.parse(readFileSync('trace/contours.json', 'utf8'));
const [X, Y, Wd, Hd] = args.length >= 4 ? args.slice(0, 4).map(Number) : [0, 0, T.w, T.h];
const Z = px / Wd, Hpx = Math.round(Hd * Z), labels = args.length >= 4;
const txt = (x, y, size, s) => `<text x="${x}" y="${y}" font-size="${size / Z}" fill="#ff0" stroke="#000" stroke-width="${2.5 / Z}" paint-order="stroke" font-family="Menlo,monospace">${s}</text>`;
let s = '';
for (const o of T.loops) {
  s += `<path d="M${o.pts.map(p => p.join(',')).join('L')}Z" fill="none" stroke="#f33" stroke-width="${1.2 / Z}"/>`;
  if (!labels) { s += txt((o.bbox[0] + o.bbox[2]) / 2, (o.bbox[1] + o.bbox[3]) / 2, 20, o.k); continue; }
  o.corners.forEach((ci, n) => {
    const p = o.pts[ci];
    if (p[0] < X - 2 || p[0] > X + Wd + 2 || p[1] < Y - 2 || p[1] > Y + Hd + 2) return;
    s += `<circle cx="${p[0]}" cy="${p[1]}" r="${2.2 / Z}" fill="#0f0"/>` + txt(p[0] + 3 / Z, p[1] - 3 / Z, 11, `${o.k}.${n} ${p[0].toFixed(0)},${p[1].toFixed(0)}`);
  });
}
const html = out.replace(/\.png$/, '.html');
writeFileSync(html, `<!doctype html><body style="margin:0;background:#222"><svg xmlns="http://www.w3.org/2000/svg" width="${px}" height="${Hpx}" viewBox="${X} ${Y} ${Wd} ${Hd}"><image href="${pathToFileURL(resolve('trace/ink.png')).href}" width="${T.w}" height="${T.h}" opacity=".5"/>${s}</svg></body>`);
execFileSync('sh', [fileURLToPath(new URL('./shot.sh', import.meta.url)), html, out, String(px), String(Hpx)], { stdio: 'inherit' });
```

### `tools/measure.mjs`

```js file=tools/measure.mjs
// measure.mjs — what is this lettering built from? Fits a line to the middle of every straight run of the trace
// (acute tips are blunted in a raster, so corner-to-corner chords lie by 2-3 degrees) and reports:
//   DIRECTIONS  the angle families and how much each one wobbles (0 = horizontal, 90 = vertical, 45 = "\", 135 = "/");
//               a family wider than 2 degrees is listed edge by edge — it may be two directions run together
//   LEVELS      y of the horizontal edges / x of the vertical ones, merged within 2 px, with the step between them
//   FAMILY      every other family line by line: the step to the previous line is a stroke weight or a gap width
//               measured squarely; `mid` is a point on the line, ready for thru(k, x, y) in logo.mjs
//   RUNS        commonest ink and gap lengths along columns and rows (bar / stem weights, slits, line gap)
// usage (from the project folder):  node tools/measure.mjs            the summary
//                                   node tools/measure.mjs <k>|all    every edge of outline k (or of all outlines)
import { readFileSync } from 'node:fs';
import { readPNG } from './trace.mjs';
const T = JSON.parse(readFileSync('trace/contours.json', 'utf8')), only = process.argv[2];
const edges = [];
for (const o of T.loops) {
  const n = o.pts.length, m = o.corners.length;
  for (let e = 0; e < m; e++) {
    const i0 = o.corners[e], i1 = o.corners[(e + 1) % m], run = [];
    for (let i = i0; ; i = (i + 1) % n) { run.push(o.pts[i]); if (i === i1) break; }
    const p = run[0], q = run[run.length - 1], len = Math.hypot(q[0] - p[0], q[1] - p[1]);
    const cut = Math.floor(run.length * .2), mid = run.length > 9 ? run.slice(cut, run.length - cut) : run;
    const mx = mid.reduce((s, r) => s + r[0], 0) / mid.length, my = mid.reduce((s, r) => s + r[1], 0) / mid.length;
    let sxx = 0, sxy = 0, syy = 0; for (const r of mid) { sxx += (r[0] - mx) ** 2; sxy += (r[0] - mx) * (r[1] - my); syy += (r[1] - my) ** 2; }
    let th = run.length > 9 ? .5 * Math.atan2(2 * sxy, sxx - syy) : Math.atan2(q[1] - p[1], q[0] - p[0]);
    th = ((th * 180 / Math.PI) % 180 + 180) % 180; if (th > 178.5) th -= 180;
    edges.push({ id: `${o.k}.${e}`, k: o.k, p, q, len, th, mx, my });
  }
}
const f = (v, w = 7, d = 1) => v.toFixed(d).padStart(w), slope = th => 1 / Math.tan(th * Math.PI / 180);
const isH = th => Math.abs(th) < 1.5, isV = th => Math.abs(th - 90) < 1.5;
if (only !== undefined) {
  console.log('edge     from -> to                              len   angle   line (fitted through the middle of the edge)');
  for (const e of edges.filter(e => only === 'all' || String(e.k) === only))
    console.log(e.id.padEnd(7), `(${f(e.p[0], 6)},${f(e.p[1], 6)}) -> (${f(e.q[0], 6)},${f(e.q[1], 6)})`, f(e.len, 6), f(e.th, 7, 2), ' ',
      isH(e.th) ? `H(${e.my.toFixed(1)})` : isV(e.th) ? `V(${e.mx.toFixed(1)})` : `thru(${slope(e.th).toFixed(3)}, ${e.mx.toFixed(1)}, ${e.my.toFixed(1)})`, e.len < 12 ? '  (too short to trust)' : '');
  process.exit(0);
}
const long = edges.filter(e => e.len >= Math.max(12, Math.min(T.w, T.h) / 60)).sort((a, b) => a.th - b.th);
const fams = []; for (const e of long) { const g = fams[fams.length - 1]; if (g && e.th - g.at(-1).th < 1.5) g.push(e); else fams.push([e]); }
const wsum = (g, fn) => g.reduce((s, e) => s + fn(e) * e.len, 0) / g.reduce((s, e) => s + e.len, 0);
console.log(`${T.w} x ${T.h}, ${T.loops.length} outlines, ${edges.length} edges (${long.length} long enough to fit)\n\nDIRECTIONS (angle, total length, edges, spread, slope k = dx/dy for K(k, c))`);
const big = fams.map(g => ({ g, th: wsum(g, e => e.th), len: g.reduce((s, e) => s + e.len, 0) })).sort((a, b) => b.len - a.len);
for (const F of big) {
  console.log(f(F.th, 8, 2) + ' deg', f(F.len, 8, 0) + ' px', String(F.g.length).padStart(4), `  ${f(F.g[0].th, 0, 2)} .. ${f(F.g.at(-1).th, 0, 2)}`, `  k ${isH(F.th) ? '—' : slope(F.th).toFixed(3)}`);
  if (F.g.at(-1).th - F.g[0].th > 2) console.log('           wide family, edge by edge (long edges are the trustworthy ones):  ' + F.g.map(e => `${e.id} ${e.th.toFixed(1)}° ${e.len.toFixed(0)}px`).join(',  '));
}
const total = big.reduce((s, F) => s + F.len, 0);
for (const F of big.filter(F => F.len > total * 0.02)) {
  const h = isH(F.th), v = isV(F.th), k = h ? 0 : slope(F.th), unit = h || v ? 1 : Math.hypot(1, k);
  const rows = F.g.map(e => ({ c: h ? e.my : v ? e.mx : e.mx - k * e.my, e })).sort((a, b) => a.c - b.c), lines = [];
  for (const r of rows) { const g = lines[lines.length - 1]; if (g && (r.c - g.last) / unit < 2) { g.es.push(r.e); g.cs.push(r.c); g.last = r.c; } else lines.push({ last: r.c, es: [r.e], cs: [r.c] }); }
  for (const g of lines) { const L = g.es.reduce((s, e) => s + e.len, 0); g.c = g.es.reduce((s, e, i) => s + g.cs[i] * e.len, 0) / L; g.len = L; g.mx = wsum(g.es, e => e.mx); g.my = wsum(g.es, e => e.my); }
  console.log(h ? '\nLEVELS: horizontal edges  (y, step from the previous one, length, edges)' : v ? '\nLEVELS: vertical edges  (x, step from the previous one, length, edges)'
    : `\nFAMILY ${F.th.toFixed(1)} deg, k = ${k.toFixed(3)}  (c = x - k*y, TRUE distance from the previous line, length, a point on the line, edges)`);
  lines.forEach((g, i) => console.log(f(g.c, 9), i ? f((g.c - lines[i - 1].c) / unit, 8) : '        ', f(g.len, 7, 0), h || v ? '' : `  mid (${g.mx.toFixed(1)}, ${g.my.toFixed(1)})`.padEnd(24), ' ', g.es.map(e => e.id).join(' ')));
}
const ink = readPNG('trace/ink.png'), on = (x, y) => ink.rgba[(y * ink.w + x) * 4] > (T.iso ?? 0.5) * 255;
const runs = (W, Hh, at) => { const inkH = new Map(), gapH = new Map(), bump = (m, n) => m.set(n, (m.get(n) || 0) + 1);
  for (let a = 0; a < W; a++) { let prev = false, start = 0, seen = false; for (let b = 0; b <= Hh; b++) { const v = b < Hh && at(a, b); if (v !== prev) { if (prev) { bump(inkH, b - start); seen = true; } else if (seen && b < Hh) bump(gapH, b - start); start = b; prev = v; } } }
  return [inkH, gapH]; };
const peaks = m => { const all = [...m.values()].reduce((s, v) => s + v, 0), bins = [...m.entries()].sort((a, b) => b[1] - a[1]), outp = [], taken = new Set();
  for (const [len] of bins) { if (taken.has(len) || outp.length >= 6) continue; let n = 0, sum = 0; for (let d = -2; d <= 2; d++) if (m.has(len + d) && !taken.has(len + d)) { n += m.get(len + d); sum += (len + d) * m.get(len + d); taken.add(len + d); } outp.push(`${(sum / n).toFixed(1)} px (${(100 * n / all).toFixed(0)}%)`); }
  return outp.join('   '); };
const [ci, cg] = runs(ink.w, ink.h, (x, y) => on(x, y)), [ri, rg] = runs(ink.h, ink.w, (y, x) => on(x, y));
console.log(`\nRUNS (commonest lengths, share of all runs)\n  down columns  ink: ${peaks(ci)}\n                gap: ${peaks(cg)}\n  along rows    ink: ${peaks(ri)}\n                gap: ${peaks(rg)}`);
```

### `tools/geom.mjs`

```js file=tools/geom.mjs
// geom.mjs — construction-line kit. An outline is an ordered list of infinite lines, walked clockwise as seen on
// screen; its corners are the intersections of neighbours, so edges are straight and angles exact by construction.
// Image coordinates: x right, y down.
export const line = (a, b, c) => ({ a, b, c });          // a*x + b*y = c
export const H = y => line(0, 1, y);                     // horizontal
export const V = x => line(1, 0, x);                     // vertical
export const K = (k, c) => line(1, -k, c);               // x - k*y = c with k = dx/dy:  0 vertical, 1 "\" at 45deg, -1 "/" at 45deg, -0.2 an italic stem
export const BK = c => K(1, c);                          // "\"  x - y = c
export const FW = c => K(-1, c);                         // "/"  x + y = c
export const thru = (k, x, y) => K(k, x - k * y);        // the line of slope k through a point
export const shift = (l, d) => ({ ...l, c: l.c + d * Math.hypot(l.a, l.b) });   // parallel copy at a TRUE distance d: towards +x (for H: towards +y)
export const move = (l, tx, ty) => ({ ...l, c: l.c + l.a * tx + l.b * ty });    // translate
export const xAt = (l, y) => (l.c - l.b * y) / l.a;
export const yAt = (l, x) => (l.c - l.a * x) / l.b;
export const meet = (p, q) => {
  const det = p.a * q.b - q.a * p.b;
  if (Math.abs(det) < 1e-9) throw new Error('two neighbouring lines of an outline are parallel');
  return [(p.c * q.b - q.c * p.b) / det, (p.a * q.c - q.a * p.c) / det];
};

// outline([l0, l1, [l2, r], ...]): corner i = line(i) ∩ line(i+1); writing [line, r] rounds that corner with radius r.
// Two rounded corners may share an edge completely, so a square with r = half its side is an exact circle.
export function outline(spec) {
  const lines = spec.map(s => Array.isArray(s) ? s[0] : s), radii = spec.map(s => Array.isArray(s) ? s[1] : 0), n = lines.length;
  return { pts: lines.map((l, i) => meet(l, lines[(i + 1) % n])), radii };
}

const f = v => (Math.round(v * 100) / 100).toString();
// -> { d: SVG path data, poly: the same outline as points (arcs sampled) for the checks }
export function toPath(o) {
  if (o.d && o.poly) return o;                             // an outline built from arcs (tools/curves.mjs) arrives ready-made
  const { pts, radii = [] } = o;
  const n = pts.length; let d = '', last = null; const poly = [];
  const to = p => { if (last && Math.abs(p[0] - last[0]) < 0.005 && Math.abs(p[1] - last[1]) < 0.005) return; d += (d ? 'L' : 'M') + f(p[0]) + ' ' + f(p[1]); last = p; };   // never a zero-length segment
  for (let i = 0; i < n; i++) {
    const P = pts[(i + n - 1) % n], Vx = pts[i], N = pts[(i + 1) % n], r = radii[i];
    if (!r) { to(Vx); poly.push(Vx); continue; }
    const u1 = [Vx[0] - P[0], Vx[1] - P[1]], u2 = [N[0] - Vx[0], N[1] - Vx[1]], l1 = Math.hypot(...u1), l2 = Math.hypot(...u2);
    const d1 = [u1[0] / l1, u1[1] / l1], d2 = [u2[0] / l2, u2[1] / l2];
    const cross = d1[0] * d2[1] - d1[1] * d2[0], turn = Math.atan2(Math.abs(cross), d1[0] * d2[0] + d1[1] * d2[1]);
    let t = r * Math.tan(turn / 2), rr = r; const lim = Math.min(l1, l2) * 0.5;
    if (t > lim) { t = lim; rr = t / Math.tan(turn / 2); }
    const A = [Vx[0] - d1[0] * t, Vx[1] - d1[1] * t], B = [Vx[0] + d2[0] * t, Vx[1] + d2[1] * t];
    to(A); d += `A${f(rr)} ${f(rr)} 0 0 ${cross > 0 ? 1 : 0} ${f(B[0])} ${f(B[1])}`; last = B;
    const nrm = cross > 0 ? [-d1[1], d1[0]] : [d1[1], -d1[0]], C = [A[0] + nrm[0] * rr, A[1] + nrm[1] * rr];
    const a0 = Math.atan2(A[1] - C[1], A[0] - C[0]); let da = Math.atan2(B[1] - C[1], B[0] - C[0]) - a0;
    if (cross > 0) { while (da < 0) da += 2 * Math.PI; } else { while (da > 0) da -= 2 * Math.PI; }
    for (let k = 0; k <= 8; k++) poly.push([C[0] + rr * Math.cos(a0 + da * k / 8), C[1] + rr * Math.sin(a0 + da * k / 8)]);
  }
  return { d: d + 'Z', poly: poly.filter((p, i) => { const q = poly[(i + 1) % poly.length]; return Math.hypot(p[0] - q[0], p[1] - q[1]) > 1e-6; }) };
}
```

### `tools/build.mjs`

```js file=tools/build.mjs
// build.mjs — write the vector files and prove the construction.
// usage (from the project folder):  node tools/build.mjs [--png] [--pad 96] [--fg #ffffff] [--bg #000000] [--set KEY=VALUE ...]
// reads ./logo.mjs: export GLYPHS = [{ id, parts: [outline, ...] }], NAME = 'file-prefix', and the hairline as P.HAIR (or HAIR)
// --set overrides a parameter of P for this run (through globalThis.LOGO_OVERRIDE), so a variant can be proved without editing
// writes out/<NAME>.svg (on a background), out/<NAME>-white.svg and -black.svg (transparent, tight); --png adds 3840 px PNGs
import { writeFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { toPath } from './geom.mjs';
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args.splice(i, 2)[1]; };
const pad = +opt('pad', 96), fg = opt('fg', '#ffffff'), bg = opt('bg', '#000000'), png = args.includes('--png'), over = {};
for (let v; (v = opt('set')) !== undefined;) { const [key, val] = v.split('='); over[key] = isNaN(+val) ? val : +val; }
globalThis.LOGO_OVERRIDE = over;
const M = await import(pathToFileURL(resolve('logo.mjs')).href), { GLYPHS, NAME = 'logo' } = M, HAIR = M.HAIR ?? M.P?.HAIR;
if (Object.keys(over).length) console.log('with', JSON.stringify(over));
const made = GLYPHS.map(gl => ({ id: gl.id, parts: gl.parts.map(toPath) }));
let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
for (const gl of made) for (const p of gl.parts) for (const q of p.poly) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); }
const r2 = v => Math.round(v * 100) / 100;
const box = p => { const w = Math.ceil(x1 - x0 + 2 * p), h = Math.ceil(y1 - y0 + 2 * p); return [r2((x0 + x1 - w) / 2), r2((y0 + y1 - h) / 2), w, h]; };   // whole-pixel frame, artwork centred
const svg = (fill, back, b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${b.join(' ')}" width="${b[2]}" height="${b[3]}">
<title>${NAME}</title>
${back ? `<rect id="background" x="${b[0]}" y="${b[1]}" width="${b[2]}" height="${b[3]}" fill="${back}"/>\n` : ''}<g id="${NAME}">
${made.map(gl => `  <path id="${gl.id}" fill="${fill}" fill-rule="evenodd" d="${gl.parts.map(p => p.d).join(' ')}"/>`).join('\n')}
</g>
</svg>
`;
mkdirSync('out', { recursive: true });
const big = box(pad), tight = box(24);
writeFileSync(`out/${NAME}.svg`, svg(fg, bg, big));
writeFileSync(`out/${NAME}-white.svg`, svg('#ffffff', null, tight));
writeFileSync(`out/${NAME}-black.svg`, svg('#000000', null, tight));
console.log(`artwork ${r2(x1 - x0)} x ${r2(y1 - y0)}   frame ${big[2]} x ${big[3]}   ${made.length} paths -> out/${NAME}.svg, -white.svg, -black.svg`);

let bad = 0;
const segX = (a, b, c, d) => { const o = (p, q, r) => Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])); return o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b); };
for (const gl of made) gl.parts.forEach((p, pi) => { const n = p.poly.length; for (let i = 0; i < n; i++) for (let j = i + 2; j < n; j++) { if (i === 0 && j === n - 1) continue; if (segX(p.poly[i], p.poly[(i + 1) % n], p.poly[j], p.poly[(j + 1) % n])) { bad++; console.log(`!! ${gl.id} part ${pi} crosses itself near (${p.poly[i].map(v => v.toFixed(0))}) — the line order of that outline is wrong`); } } });
const pd = (p, a, b) => { const vx = b[0] - a[0], vy = b[1] - a[1], L = vx * vx + vy * vy || 1; let t = ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - vx * t, p[1] - a[1] - vy * t); };
const gap = (P, Q) => { let best = 1e9, at = null; for (const [A, Bq] of [[P, Q], [Q, P]]) for (const p of A) for (let i = 0; i < Bq.length; i++) { const d = pd(p, Bq[i], Bq[(i + 1) % Bq.length]); if (d < best) { best = d; at = p; } } return [best, at]; };
const inside = (pt, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a[1] > pt[1]) !== (b[1] > pt[1]) && pt[0] < (b[0] - a[0]) * (pt[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
const flat = []; for (const gl of made) gl.parts.forEach((p, pi) => flat.push({ name: gl.id + (gl.parts.length > 1 ? '.' + pi : ''), poly: p.poly }));
const near = HAIR ? HAIR * 2 : (y1 - y0) * 0.06;
const walls = [], counters = new Set();
console.log(`\ngaps between parts under ${r2(near)}${HAIR ? ` (hairline = ${HAIR})` : ' (put HAIR into P in logo.mjs to have them checked)'}:`);
for (let i = 0; i < flat.length; i++) for (let j = i + 1; j < flat.length; j++) {
  const [d, at] = gap(flat[i].poly, flat[j].poly);
  const jIn = inside(flat[j].poly[0], flat[i].poly), iIn = inside(flat[i].poly[0], flat[j].poly);
  if (jIn || iIn) { counters.add(flat[jIn ? j : i].name); walls.push([d, at, flat[i].name, flat[j].name]); continue; }   // a counter inside its letter
  if (d >= near) continue;
  let note = ''; if (d < 0.01) { note = '   !! they touch or overlap'; bad++; } else if (HAIR && d < HAIR - 0.01) { note = '   !! tighter than a hairline'; bad++; } else if (HAIR && d > HAIR + 0.01) note = '   (wider than a hairline: fine if these are two corners facing each other, not a channel)';
  console.log(`  ${flat[i].name.padEnd(7)}- ${flat[j].name.padEnd(7)} ${d.toFixed(2).padStart(7)} near (${at[0].toFixed(0)},${at[1].toFixed(0)})${note}`);
}
if (walls.length) console.log('\nthinnest wall around each counter (the stroke weight there):');
for (const [d, at, a, b] of walls) { const thin = HAIR && d < HAIR - 0.01; if (thin) bad++; console.log(`  ${a.padEnd(7)}- ${b.padEnd(7)} ${d.toFixed(2).padStart(7)} near (${at[0].toFixed(0)},${at[1].toFixed(0)})${thin ? '   !! thinner than a hairline' : ''}`); }
console.log('\nnarrowest place inside each outline (slit = air between two of its sides, neck = ink between them; tips and curves are ignored):');
for (const p of flat) {
  const n = p.poly.length, s = [0]; let best = 1e9, at = null, kind = '';
  for (let i = 0; i < n; i++) s.push(s[i] + Math.hypot(p.poly[(i + 1) % n][0] - p.poly[i][0], p.poly[(i + 1) % n][1] - p.poly[i][1]));
  const along = (a, b) => { const v = Math.abs(a - b); return Math.min(v, s[n] - v); };
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    if (j === i || (j + 1) % n === i) continue;
    const a = p.poly[j], b = p.poly[(j + 1) % n], q = p.poly[i], d = pd(q, a, b);
    if (d >= best || d < 0.01 || Math.min(along(s[i], s[j]), along(s[i], s[j + 1])) <= 3 * d) continue;       // must be far apart along the outline, close across it
    const vx = b[0] - a[0], vy = b[1] - a[1], t = Math.max(0, Math.min(1, ((q[0] - a[0]) * vx + (q[1] - a[1]) * vy) / (vx * vx + vy * vy || 1)));
    best = d; at = q; kind = inside([(q[0] + a[0] + vx * t) / 2, (q[1] + a[1] + vy * t) / 2], p.poly) !== counters.has(p.name) ? 'neck' : 'slit';   // a counter is air, so there it is the other way round
  }
  const thin = at && HAIR && best < HAIR - 0.01; if (thin) bad++;
  console.log(`  ${p.name.padEnd(7)} ${at ? `${best.toFixed(2).padStart(7)} ${kind} near (${at[0].toFixed(0)},${at[1].toFixed(0)})${thin ? '   !! narrower than a hairline' : ''}` : '      — none'}`);
}
const short = [];
for (const gl of GLYPHS) gl.parts.forEach((o, pi) => o.pts.forEach((p, i) => { const q = o.pts[(i + 1) % o.pts.length]; short.push([Math.hypot(q[0] - p[0], q[1] - p[1]), `${gl.id}${gl.parts.length > 1 ? '.' + pi : ''} at (${p.map(v => v.toFixed(0))})`]); }));
short.sort((a, b) => a[0] - b[0]);
console.log('\nshortest edges (each one must be something you meant to draw):\n' + short.slice(0, 8).map(s => `  ${s[0].toFixed(2).padStart(7)}  ${s[1]}`).join('\n'));
if (png) {
  const shot = fileURLToPath(new URL('./shot.sh', import.meta.url)), run = (...a) => execFileSync('sh', [shot, ...a.map(String)], { stdio: 'inherit' });
  run(`out/${NAME}.svg`, `out/${NAME}-4k.png`, big[2], big[3], (3840 / big[2]).toFixed(4));
  run(`out/${NAME}-white.svg`, `out/${NAME}-white-4k.png`, tight[2], tight[3], (3840 / tight[2]).toFixed(4), '00000000');
}
if (bad) { console.log(`\n${bad} problem(s) marked !! above`); process.exitCode = 1; } else console.log('\nconstruction is clean');
```

### `tools/qa.mjs`

```js file=tools/qa.mjs
// qa.mjs — look before you trust. Every command renders a PNG and prints its path; open it and look.
//   node tools/qa.mjs overlay [x y w h] [name]       redraw (cyan, pink edge) over the traced source; with a box
//                                                    (source pixels) it zooms in                      -> qa/overlay.png
//   node tools/qa.mjs crop <x> <y> <w> <h> [name]    close-up of the redraw alone, drawing coordinates -> qa/<name>.png
//   node tools/qa.mjs variants '<json>' [name]       stack parameter sets for an A/B, e.g.
//                                                    '[{"label":"A: as is"},{"label":"B: smaller wing","WING":51}]'
//   node tools/qa.mjs compare                        source | redraw at one scale + both at small sizes -> out/compare.png
//   node tools/qa.mjs grid                           proof sheet drawn from the GUIDES export          -> out/grid.png
// Optional exports of logo.mjs used here:  PLACE = { x, y, scale }  only if the drawing is NOT in source pixels: where its origin sits on the source;
//   GUIDES = { h: { label: y }, v: { label: x }, lines: [line, ...], notes: ['text', ...] }
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { toPath } from './geom.mjs';
const [cmd, ...rest] = process.argv.slice(2);
const shotSh = fileURLToPath(new URL('./shot.sh', import.meta.url));
const shot = (name, html, w, h, scale = 1) => { writeFileSync(name + '.html', html); execFileSync('sh', [shotSh, name + '.html', name + '.png', String(Math.ceil(w)), String(Math.ceil(h)), String(scale)], { stdio: 'inherit' }); };
let nth = 0;
const load = async (ov = {}) => { globalThis.LOGO_OVERRIDE = ov; return import(pathToFileURL(resolve('logo.mjs')).href + '?v=' + (nth++)); };
const polys = m => m.GLYPHS.flatMap(g => g.parts.map(toPath));
const art = (m, attrs = 'fill="#fff"') => `<g fill-rule="evenodd" ${attrs}>${m.GLYPHS.map(g => `<path d="${g.parts.map(p => toPath(p).d).join(' ')}"/>`).join('')}</g>`;
const bbox = m => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const p of polys(m)) for (const q of p.poly) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); } return [x0, y0, x1, y1]; };
const page = (body, bg = '#000') => `<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;background:${bg};color:#9aa0a6;font:17px Helvetica,Arial,sans-serif}.lab{height:20px;margin:30px 0 12px;letter-spacing:.06em}.row{display:flex;gap:60px;align-items:flex-start;margin:0 50px}</style></head><body>${body}</body></html>`;
const trace = () => JSON.parse(readFileSync('trace/contours.json', 'utf8'));
const ink = () => pathToFileURL(resolve('trace/ink.png')).href;
mkdirSync('qa', { recursive: true }); mkdirSync('out', { recursive: true });

if (cmd === 'overlay') {
  const m = await load(), T = trace(), P = { x: 0, y: 0, scale: 1, ...(m.PLACE || {}) }, zoom = rest.length >= 4, [x, y, w, h] = zoom ? rest.map(Number) : [0, 0, T.w, T.h];
  const W = zoom ? 1800 : Math.min(2400, T.w), H = W * h / w;
  shot('qa/' + ((zoom ? rest[4] : rest[0]) || 'overlay'), page(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="${x} ${y} ${w} ${h}"><image href="${ink()}" width="${T.w}" height="${T.h}" opacity=".55"/><g transform="translate(${P.x} ${P.y}) scale(${P.scale})">${art(m, `fill="#00e0ff" fill-opacity=".45" stroke="#ff2a6d" stroke-width="${1.5 * w / W / P.scale}"`)}</g></svg>`), W, H);
} else if (cmd === 'crop') {
  const [x, y, w, h] = rest.map(Number), name = rest[4] || 'crop', W = 1800, H = W * h / w, m = await load();
  shot('qa/' + name, page(`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="${x} ${y} ${w} ${h}">${art(m)}</svg>`), W, H);
} else if (cmd === 'variants') {
  const list = JSON.parse(rest[0]), name = rest[1] || 'variants', W = 1700; let body = '', H = 0;
  for (const { label, ...ov } of list) {
    const m = await load(ov), [x0, y0, x1, y1] = bbox(m), w = x1 - x0 + 80, h = y1 - y0 + 60, hh = W * h / w;
    body += `<div class="lab" style="margin-left:20px">${label}</div><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${hh}" viewBox="${x0 - 40} ${y0 - 30} ${w} ${h}" style="display:block">${art(m)}</svg>`; H += hh + 62;
  }
  shot('qa/' + name, page(body), W, H);
} else if (cmd === 'compare') {
  const m = await load(), T = trace(), P = { x: 0, y: 0, scale: 1, ...(m.PLACE || {}) }, pad = 24;
  const sx0 = Math.min(...T.loops.map(o => o.bbox[0])) - pad, sy0 = Math.min(...T.loops.map(o => o.bbox[1])) - pad, sw = Math.max(...T.loops.map(o => o.bbox[2])) + pad - sx0, sh = Math.max(...T.loops.map(o => o.bbox[3])) + pad - sy0;
  const [x0, y0, x1, y1] = bbox(m), lp = pad / P.scale, lw = x1 - x0 + 2 * lp, lh = y1 - y0 + 2 * lp;
  const ras = f => `<div style="width:${sw * f}px;height:${sh * f}px;overflow:hidden;position:relative;flex:none"><img src="${ink()}" style="position:absolute;left:${-sx0 * f}px;top:${-sy0 * f}px;width:${T.w * f}px"></div>`;
  const vec = f => `<svg xmlns="http://www.w3.org/2000/svg" width="${lw * P.scale * f}" height="${lh * P.scale * f}" viewBox="${x0 - lp} ${y0 - lp} ${lw} ${lh}" style="flex:none">${art(m)}</svg>`;
  const F = 900 / Math.max(sw, lw * P.scale), small = [300, 180, 110, 70].map(w => w / sw), col = (label, body) => `<div style="width:900px"><div class="lab">${label}</div>${body}</div>`;
  const strip = fn => `<div style="display:flex;gap:44px;align-items:center">${small.map(fn).join('')}</div>`;
  const H = 62 + Math.max(sh, lh * P.scale) * F + 62 + Math.max(sh, lh * P.scale) * small[0] + 40;
  shot('out/compare', page(`<div class="row">${col('SOURCE (raster, as traced)', ras(F))}${col('REDRAW (vector)', vec(F))}</div><div class="row">${col('SOURCE, small sizes', strip(ras))}${col('REDRAW, small sizes', strip(vec))}</div>`), 1960, H, 2);
} else if (cmd === 'grid') {
  const m = await load(), G = { h: {}, v: {}, lines: [], notes: [], ...(m.GUIDES || {}) }, [x0, y0, x1, y1] = bbox(m), px = (x1 - x0) * 0.09, py = (y1 - y0) * 0.16;
  const X0 = x0 - px, X1 = x1 + px, Y0 = y0 - py, Y1 = y1 + py * 0.6, fs = (y1 - y0) / 36, W = X1 - X0, H = Y1 - Y0 + fs * 2.2 * (G.notes.length + 1.5), r = v => Math.round(v * 100) / 100;
  const hs = Object.entries(G.h).map(([k, y]) => `<line x1="${X0 + fs}" x2="${X1 - fs}" y1="${y}" y2="${y}"/><text x="${X0 + fs}" y="${y - fs * 0.3}" stroke="none">${k}</text>`).join('');
  const vs = Object.entries(G.v).map(([k, x], i) => `<line x1="${x}" x2="${x}" y1="${Y0 + fs}" y2="${Y1 - fs * (1 + i % 3)}"/><text x="${x + fs * 0.4}" y="${Y1 - fs * (1 + i % 3)}" stroke="none">${k}</text>`).join('');
  const ln = l => Math.abs(l.a) < 1e-9 ? '' : `<line stroke="${l.a * l.b < 0 ? '#3ddc84' : '#ffd23f'}" x1="${r((l.c - l.b * Y0) / l.a)}" y1="${Y0}" x2="${r((l.c - l.b * Y1) / l.a)}" y2="${Y1}"/>`;
  const notes = G.notes.map((t, i) => `<text x="${X0 + fs}" y="${Y1 + fs * 2.2 * (i + 1)}">${t.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`).join('');
  const k = 1900 / W;
  shot('out/grid', page(`<svg xmlns="http://www.w3.org/2000/svg" width="${W * k}" height="${H * k}" viewBox="${X0} ${Y0} ${W} ${H}" font-family="Helvetica,Arial,sans-serif" font-size="${fs}"><rect x="${X0}" y="${Y0}" width="${W}" height="${H}" fill="#0b0c10"/>${art(m, 'fill="#fff" fill-opacity=".82"')}<g stroke-width="${1.4 / k}" opacity=".75">${G.lines.map(ln).join('')}</g><g stroke="#22d3ee" fill="#22d3ee" stroke-width="${1.2 / k}">${hs}</g><g stroke="#ff4d8d" fill="#ff4d8d" stroke-width="${2 / k}" stroke-dasharray="${7 / k} ${6 / k}">${vs}</g><g fill="#d7dae0" font-size="${fs * 1.35}">${notes}</g></svg>`, '#0b0c10'), W * k, H * k);
} else { console.error('usage: node tools/qa.mjs overlay [x y w h] [name] | crop x y w h [name] | variants \'<json>\' [name] | compare | grid'); process.exit(1); }
```

### `tools/logo.example.mjs`

```js file=tools/logo.example.mjs
// logo.example.mjs — a two-letter starter ("A" + "E") that shows the whole contract of logo.mjs.
// Copy it to ./logo.mjs in the project folder and redraw: keep the structure, replace the system and the letters.
import { H, V, BK, FW, shift, xAt, outline } from './tools/geom.mjs';

// WHAT THE RASTER SAYS — keep the measurements here, next to the numbers they turned into, e.g.
//   cap 219-221 in both lines | bars 58-63 | slits 18-22, channels 19-31 | all diagonals 44.6-46.8 deg | E top arm 9 px short

// 1. THE SYSTEM — every number the lettering is built from. Draw in SOURCE PIXELS: X0, Y0 is where the lettering starts
//    on the raster, so coordinates here, in trace/view.png and in the measurements are the same numbers.
//    `--set KEY=VALUE` and `qa.mjs variants` override anything in P, so every judgment call belongs here.
export const P = { X0: 0, Y0: 0, BAR: 60, HAIR: 20, FLAT: 20, E_ARM: 240, ...(globalThis.LOGO_OVERRIDE || {}) };
const CAP = 3 * P.BAR + 2 * P.HAIR;                                // three bars and two slits fill the cap height
const y = { T: P.Y0, y1: P.Y0 + P.BAR, y2: P.Y0 + P.BAR + P.HAIR, y3: P.Y0 + 2 * P.BAR + P.HAIR, y4: P.Y0 + 2 * P.BAR + 2 * P.HAIR, B: P.Y0 + CAP };   // levels every letter shares

// 2. THE LETTERS — an outline is a list of lines walked clockwise; its corners are the intersections of neighbours.
const aLeft = FW(P.X0 + y.B), aRight = BK(P.X0 + CAP + P.FLAT - y.T);          // "/" through the foot tip (X0, B); "\" from the top-right corner
const A = outline([H(y.T), aRight, H(y.B), aLeft]);
const aEye = outline([shift(aLeft, P.BAR), shift(aRight, -P.BAR), H(y.y4)]);   // counter = the outer lines moved in by one stroke: same weight on every side

const eLeft = shift(aRight, P.HAIR);                               // the E hugs the A: one hairline away and parallel BY CONSTRUCTION
const eSpine = shift(eLeft, P.BAR), eR = xAt(eLeft, y.B) + P.E_ARM;            // this E has no upright stem — its spine is the edge that follows the A.
const E = outline([H(y.T), V(eR), H(y.y1), eSpine, H(y.y2), V(eR), H(y.y3), eSpine, H(y.y4), V(eR), H(y.B), eLeft]);   // In lettering with real stems keep the stem a constant stroke and let only bar ends follow the neighbour.

// 3. WHAT THE TOOLS READ
export const NAME = 'example-logo';                                // file prefix in out/
export const GLYPHS = [{ id: 'A', parts: [A, aEye] }, { id: 'E', parts: [E] }];   // one <path id> per letter; counters are extra parts (even-odd)
export const GUIDES = {                                            // what `qa.mjs grid` draws on the proof sheet
  h: y, v: { 'E side': eR }, lines: [aLeft, aRight, eLeft],
  notes: [`CAP ${CAP} = 3 x BAR ${P.BAR} + 2 x HAIR ${P.HAIR}`, 'one stroke weight, one hairline, edges: horizontal, vertical, 45 deg'],
};
```

### `tools/arcs.mjs`

```js file=tools/arcs.mjs
// arcs.mjs — measure a CURVED mark: cut every traced outline at its sharp corners, then cover each piece with the
// fewest straight lines and circular arcs that stay within a tolerance of the trace. The list it prints is what the
// mark is built from: radii, centres, directions, and where one primitive hands over to the next.
// usage (from the project folder):  node tools/arcs.mjs [--tol 1.5] [--corner 40] [--out trace/arcs.json]
//   --tol     how far (source px) a line or an arc may stray from the trace before a new primitive starts
//   --corner  turning angle (degrees, over about 12 px of outline) that counts as a sharp corner
// writes trace/arcs.json and trace/arcs.png (lines green, arcs orange with their full circles faint, corners white)
import { readFileSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';

export function fitLine(pts) {
  const n = pts.length, mx = pts.reduce((s, p) => s + p[0], 0) / n, my = pts.reduce((s, p) => s + p[1], 0) / n;
  let sxx = 0, sxy = 0, syy = 0;
  for (const p of pts) { sxx += (p[0] - mx) ** 2; sxy += (p[0] - mx) * (p[1] - my); syy += (p[1] - my) ** 2; }
  const th = 0.5 * Math.atan2(2 * sxy, sxx - syy), nx = -Math.sin(th), ny = Math.cos(th);
  let dev = 0; for (const p of pts) dev = Math.max(dev, Math.abs((p[0] - mx) * nx + (p[1] - my) * ny));
  return { kind: 'line', mx, my, th, dev };
}

export function fitCircle(pts) {
  const n = pts.length, mx = pts.reduce((s, p) => s + p[0], 0) / n, my = pts.reduce((s, p) => s + p[1], 0) / n;
  let suu = 0, suv = 0, svv = 0, suuu = 0, svvv = 0, suvv = 0, svuu = 0;
  for (const p of pts) { const u = p[0] - mx, v = p[1] - my; suu += u * u; suv += u * v; svv += v * v; suuu += u * u * u; svvv += v * v * v; suvv += u * v * v; svuu += v * u * u; }
  const det = suu * svv - suv * suv;
  if (Math.abs(det) < 1e-9) return null;
  const a = 0.5 * (suuu + suvv), b = 0.5 * (svvv + svuu), uc = (a * svv - b * suv) / det, vc = (b * suu - a * suv) / det;
  const cx = uc + mx, cy = vc + my, r = Math.sqrt(uc * uc + vc * vc + (suu + svv) / n);
  let dev = 0; for (const p of pts) dev = Math.max(dev, Math.abs(Math.hypot(p[0] - cx, p[1] - cy) - r));
  return { kind: 'arc', cx, cy, r, dev };
}

const turnAt = (pts, i, k) => {
  const n = pts.length, a = pts[(i - k + n) % n], b = pts[i], c = pts[(i + k) % n];
  const v1 = [b[0] - a[0], b[1] - a[1]], v2 = [c[0] - b[0], c[1] - b[1]];
  return Math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1]) * 180 / Math.PI;
};

export function corners(pts, deg = 40, span = 6) {
  const n = pts.length, t = pts.map((_, i) => Math.abs(turnAt(pts, i, span))), out = [];
  for (let i = 0; i < n; i++) {
    if (t[i] < deg) continue;
    let top = true; for (let d = -span; d <= span; d++) if (t[(i + d + n) % n] > t[i] || (t[(i + d + n) % n] === t[i] && d < 0)) top = false;
    if (top) out.push(i);
  }
  return out;
}

function best(run, tol) {
  const l = fitLine(run); if (l.dev <= tol) return l;
  const c = run.length >= 5 ? fitCircle(run) : null;
  return c && c.dev <= tol && c.r < 1e5 ? c : null;
}

export function cover(run, tol) {
  const out = []; let i = 0;
  while (i < run.length - 1) {
    let lo = Math.min(i + 2, run.length - 1), hi = run.length - 1, pick = best(run.slice(i, lo + 1), tol) || fitLine(run.slice(i, lo + 1));
    if (best(run.slice(i, hi + 1), tol)) { lo = hi; pick = best(run.slice(i, hi + 1), tol); }
    else while (hi - lo > 1) { const mid = (lo + hi) >> 1, f = best(run.slice(i, mid + 1), tol); if (f) { lo = mid; pick = f; } else hi = mid; }
    out.push({ ...pick, from: run[i], to: run[lo], n: lo - i + 1 }); i = lo;
  }
  return out;
}

if (process.argv[1] && process.argv[1].endsWith('arcs.mjs')) {
  const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args.splice(i, 2)[1]; };
  const tol = +opt('tol', 1.5), deg = +opt('corner', 40), outFile = opt('out', 'trace/arcs.json');
  const T = JSON.parse(readFileSync('trace/contours.json', 'utf8')), f = (v, w = 8, d = 1) => v.toFixed(d).padStart(w), result = [];
  let svg = '';
  for (const o of T.loops) {
    const pts = o.pts, n = pts.length, cs = corners(pts, deg);
    console.log(`\noutline ${o.k} (${o.kind}): ${cs.length} sharp corners`);
    console.log('  piece  kind   from             to                 length   radius   centre             sweep    dev');
    const cuts = cs.length ? cs : [0], prims = [];
    cuts.forEach((c0, ci) => {
      const c1 = cuts[(ci + 1) % cuts.length], run = [];
      for (let i = c0; ; i = (i + 1) % n) { run.push(pts[i]); if (i === c1 && run.length > 1) break; }
      cover(run, tol).forEach((p, pi) => {
        const len = Math.hypot(p.to[0] - p.from[0], p.to[1] - p.from[1]); let extra = '';
        if (p.kind === 'arc') {
          const a0 = Math.atan2(p.from[1] - p.cy, p.from[0] - p.cx), a1 = Math.atan2(p.to[1] - p.cy, p.to[0] - p.cx);
          const m = run[Math.min(run.length - 1, run.indexOf(p.from) + (p.n >> 1))], am = Math.atan2(m[1] - p.cy, m[0] - p.cx);
          const norm = v => ((v % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI), cw = norm(am - a0) < norm(a1 - a0);
          p.sweep = (cw ? norm(a1 - a0) : -norm(a0 - a1)) * 180 / Math.PI;
          extra = `${f(p.r)} (${f(p.cx, 7)},${f(p.cy, 7)}) ${f(p.sweep, 7)}°`;
        } else { p.angle = ((p.th * 180 / Math.PI) % 180 + 180) % 180; extra = `   line at ${f(p.angle, 6, 2)}°`.padEnd(39); }
        console.log(`  ${String(ci).padStart(2)}.${pi}  ${p.kind.padEnd(5)} (${f(p.from[0], 6)},${f(p.from[1], 6)}) (${f(p.to[0], 6)},${f(p.to[1], 6)}) ${f(len, 7)}  ${extra} ${f(p.dev, 5, 2)}`);
        prims.push({ piece: ci, ...p });
        svg += p.kind === 'line' ? `<path d="M${p.from}L${p.to}" stroke="#3ddc84"/>`
          : `<circle cx="${p.cx}" cy="${p.cy}" r="${p.r}" stroke="#ff9f1c" stroke-opacity=".28"/><path d="M${p.from}A${p.r} ${p.r} 0 ${Math.abs(p.sweep) > 180 ? 1 : 0} ${p.sweep > 0 ? 1 : 0} ${p.to}" stroke="#ff9f1c"/>`;
      });
    });
    for (const c of cs) svg += `<circle cx="${pts[c][0]}" cy="${pts[c][1]}" r="4" fill="#fff" stroke="none"/>`;
    result.push({ k: o.k, corners: cs.map(c => pts[c]), prims });
  }
  writeFileSync(outFile, JSON.stringify(result));
  const W = 1900, H = Math.round(W * T.h / T.w), html = outFile.replace(/\.json$/, '.html'), png = outFile.replace(/\.json$/, '.png');
  writeFileSync(html, `<!doctype html><body style="margin:0;background:#111"><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${T.w} ${T.h}"><image href="${pathToFileURL(resolve('trace/ink.png')).href}" width="${T.w}" height="${T.h}" opacity=".35"/><g fill="none" stroke-width="${2.2 * T.w / W}">${svg}</g></svg></body>`);
  execFileSync('sh', [fileURLToPath(new URL('./shot.sh', import.meta.url)), html, png, String(W), String(H)], { stdio: 'inherit' });
}
```

### `tools/curves.mjs`

```js file=tools/curves.mjs
// curves.mjs — construction kit for CURVED marks. An outline is an ordered list of straight lines and full circles;
// each piece of the outline runs along one of them, and its ends are where it meets its neighbours. Nothing is
// drawn freehand: an arc has a centre and a radius, a joint is an intersection or a point of tangency.
// Image coordinates: x right, y down. Angles as in measure.mjs: 0 horizontal, 90 vertical, 45 "\", 135 "/".
import { meet } from './geom.mjs';

export const C = (cx, cy, r) => ({ circle: true, cx, cy, r });
export const lineAt = (deg, x, y) => { const t = deg * Math.PI / 180, a = -Math.sin(t), b = Math.cos(t); return { a, b, c: a * x + b * y }; };
export const lineThru = (p, q) => lineAt(Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI, p[0], p[1]);
export const grow = (c, d) => C(c.cx, c.cy, c.r + d);                     // the same centre, radius changed by d
export const dist = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]);
const nearest = (sols, near) => sols.reduce((best, s) => !best || dist(s, near) < dist(best, near) ? s : best, null);

// where two primitives meet; of the two answers a circle gives, the one closest to `near`.
// Tangent primitives meet in one point: a miss smaller than `slack` px counts as touching.
export function cross(p, q, near, slack = 0.05) {
  if (!p.circle && !q.circle) return meet(p, q);
  if (p.circle && q.circle) {
    const dx = q.cx - p.cx, dy = q.cy - p.cy, d = Math.hypot(dx, dy), a = (d * d + p.r * p.r - q.r * q.r) / (2 * d);
    let h2 = p.r * p.r - a * a;
    if (h2 < 0) { if (Math.sqrt(-h2) > Math.sqrt(2 * slack * Math.min(p.r, q.r))) throw new Error(`two circles do not meet near (${near.map(v => v.toFixed(0))})`); h2 = 0; }
    const h = Math.sqrt(h2), mx = p.cx + a * dx / d, my = p.cy + a * dy / d;
    return nearest([[mx - h * dy / d, my + h * dx / d], [mx + h * dy / d, my - h * dx / d]], near);
  }
  const L = p.circle ? q : p, K = p.circle ? p : q, n = Math.hypot(L.a, L.b), off = (L.a * K.cx + L.b * K.cy - L.c) / n;
  const fx = K.cx - L.a / n * off, fy = K.cy - L.b / n * off; let h2 = K.r * K.r - off * off;
  if (h2 < 0) { if (Math.abs(off) - K.r > slack) throw new Error(`a line misses a circle near (${near.map(v => v.toFixed(0))})`); h2 = 0; }
  const h = Math.sqrt(h2);
  return nearest([[fx - L.b / n * h, fy + L.a / n * h], [fx + L.b / n * h, fy - L.a / n * h]], near);
}

// constructions — each returns a circle or a line that is exact by definition, not fitted
export const circleThru = (p, q, r, near) => { const c = cross(C(p[0], p[1], r), C(q[0], q[1], r), near); return C(c[0], c[1], r); };   // radius r through two points, centre on the `near` side
export const circleOnLineAt = (l, at, r, near) => { const n = Math.hypot(l.a, l.b), c = nearest([[at[0] + l.a / n * r, at[1] + l.b / n * r], [at[0] - l.a / n * r, at[1] - l.b / n * r]], near); return C(c[0], c[1], r); };   // touches line l at the point `at`
export const offsetLine = (l, d, near) => { const n = Math.hypot(l.a, l.b), a = { ...l, c: l.c + d * n }, b = { ...l, c: l.c - d * n }, far = k => Math.abs(k.a * near[0] + k.b * near[1] - k.c); return far(a) < far(b) ? a : b; };   // parallel at distance d, on the `near` side
// a circle of radius r that touches two primitives; `inside` says, per circle, whether the new one sits inside it
export function circleTouching(p, q, r, near, inside = [true, true]) {
  const locus = (k, i) => k.circle ? grow(k, inside[i] ? -r : r) : offsetLine(k, r, near);
  const c = cross(locus(p, 0), locus(q, 1), near); return C(c[0], c[1], r);
}
// the line from point p that touches circle k; of the two, the one whose touching point is closest to `near`
export function tangentFrom(p, k, near) {
  const d = dist(p, [k.cx, k.cy]), th = Math.atan2(p[1] - k.cy, p[0] - k.cx), al = Math.acos(k.r / d);
  const touch = nearest([th + al, th - al].map(t => [k.cx + k.r * Math.cos(t), k.cy + k.r * Math.sin(t)]), near);
  return lineThru(p, touch);
}
export const touchPoint = (a, b) => { const d = dist([a.cx, a.cy], [b.cx, b.cy]) || 1, s = (d < Math.max(a.r, b.r) ? (a.r > b.r ? 1 : -1) : 1) * a.r / d;   // where two tangent circles touch
  return a.r >= b.r || d >= a.r + b.r - 1e-6 ? [a.cx + (b.cx - a.cx) * s, a.cy + (b.cy - a.cy) * s] : touchPoint(b, a); };
export const foot = (l, p) => { const n2 = l.a * l.a + l.b * l.b, k = (l.a * p[0] + l.b * p[1] - l.c) / n2; return [p[0] - l.a * k, p[1] - l.b * k]; };   // the point of line l closest to p
export const turn = (x, o) => Array.isArray(x) ? [2 * o[0] - x[0], 2 * o[1] - x[1]]                       // half-turn about o: a point,
  : x.circle ? C(2 * o[0] - x.cx, 2 * o[1] - x.cy, x.r) : { ...x, c: 2 * (x.a * o[0] + x.b * o[1]) - x.c };   // a circle, a line

// curve([{ on, to, cw }, ...]) — walk the outline: piece i runs along `on` and ends where it meets the next piece,
// near the point `to`. For a circle, `cw: true` means the piece is travelled clockwise as seen on screen.
export function curve(steps) {
  const n = steps.length, pts = steps.map((s, i) => cross(s.on, steps[(i + 1) % n].on, s.to));
  const f = v => (Math.round(v * 100) / 100).toString(), two = 2 * Math.PI, norm = v => ((v % two) + two) % two;
  let d = 'M' + f(pts[n - 1][0]) + ' ' + f(pts[n - 1][1]); const poly = [], arcs = [];
  steps.forEach((s, i) => {
    const a = pts[(i + n - 1) % n], b = pts[i], k = s.on;
    if (!k.circle) { d += 'L' + f(b[0]) + ' ' + f(b[1]); poly.push(a); return; }
    const a0 = Math.atan2(a[1] - k.cy, a[0] - k.cx), a1 = Math.atan2(b[1] - k.cy, b[0] - k.cx), span = s.cw ? norm(a1 - a0) : norm(a0 - a1);
    d += `A${f(k.r)} ${f(k.r)} 0 ${span > Math.PI ? 1 : 0} ${s.cw ? 1 : 0} ${f(b[0])} ${f(b[1])}`;
    const m = Math.max(2, Math.ceil(span * k.r / 3));
    for (let j = 0; j < m; j++) { const t = a0 + (s.cw ? 1 : -1) * span * j / m; poly.push([k.cx + k.r * Math.cos(t), k.cy + k.r * Math.sin(t)]); }
    arcs.push({ i, span: span * 180 / Math.PI });
  });
  return { d: d + 'Z', poly, pts, steps, arcs };
}
```

### `tools/guides.mjs`

```js file=tools/guides.mjs
// guides.mjs — for marks built with tools/curves.mjs.
//   node tools/guides.mjs deviation [--set KEY=VALUE ...]   how far the redraw strays from the trace, in source pixels: the largest
//                                            and typical distance both ways, and where the largest ones are
//   node tools/guides.mjs joints             every joint: smooth (a shared tangent) or a corner and its angle;
//                                            a corner under 3 degrees is a tangent joint that was missed
//   node tools/guides.mjs sheet [--fill]     the construction sheet -> out/guides.png and out/guides.svg: every circle
//                                            drawn in full, every line run to the edge, the outline on top, a dot at
//                                            each joint, a label on each piece (its `tag`), grid lines from GUIDES
// GUIDES it reads from logo.mjs: unit, centre [x, y], points { name: [x, y] }, h { name: y }, v { name: x }, notes [...]
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { toPath } from './geom.mjs';

const [cmd, ...rest] = process.argv.slice(2), over = {};
for (let i; (i = rest.indexOf('--set')) >= 0;) { const [key, val] = rest.splice(i, 2)[1].split('='); over[key] = isNaN(+val) ? val : +val; }   // --set KEY=VALUE, as in build.mjs
globalThis.LOGO_OVERRIDE = over;
const M = await import(pathToFileURL(resolve('logo.mjs')).href), parts = M.GLYPHS.flatMap(g => g.parts.map(toPath)), G = { points: {}, h: {}, v: {}, notes: [], ...(M.GUIDES || {}) };
const segDist = (p, a, b) => { const vx = b[0] - a[0], vy = b[1] - a[1], L = vx * vx + vy * vy || 1; let t = ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / L; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - vx * t, p[1] - a[1] - vy * t); };
const toPolys = (p, polys) => { let best = 1e9; for (const poly of polys) for (let i = 0; i < poly.length; i++) { const d = segDist(p, poly[i], poly[(i + 1) % poly.length]); if (d < best) best = d; } return best; };

if (cmd === 'deviation') {
  const T = JSON.parse(readFileSync('trace/contours.json', 'utf8')), P = { x: 0, y: 0, scale: 1, ...(M.PLACE || {}) };
  const mine = parts.map(p => p.poly.map(q => [q[0] * P.scale + P.x, q[1] * P.scale + P.y])), theirs = T.loops.map(o => o.pts);
  const report = (label, from, to) => {
    const all = []; for (const poly of from) for (let i = 0; i < poly.length; i += 2) all.push([toPolys(poly[i], to), poly[i]]);
    all.sort((a, b) => a[0] - b[0]);
    const q = f => all[Math.min(all.length - 1, Math.floor(all.length * f))][0], worst = [];
    for (let i = all.length - 1; i >= 0 && worst.length < 5; i--) if (worst.every(w => Math.hypot(w[1][0] - all[i][1][0], w[1][1] - all[i][1][1]) > 60)) worst.push(all[i]);
    console.log(`${label}: median ${q(0.5).toFixed(2)}   90% within ${q(0.9).toFixed(2)}   largest ${all.at(-1)[0].toFixed(2)} px`);
    console.log('   largest at: ' + worst.map(w => `${w[0].toFixed(1)} near (${w[1].map(v => v.toFixed(0))})`).join(',  '));
  };
  report('trace -> redraw', theirs, mine); report('redraw -> trace', mine, theirs);
} else if (cmd === 'joints') {
  // every joint of every outline: smooth (the two pieces share a tangent) or a corner, and by how many degrees
  for (const [pi, p] of parts.entries()) {
    if (!p.steps) continue;
    let smooth = 0, loose = 0; const cornersList = [];
    p.steps.forEach((st, i) => {
      const nx = p.steps[(i + 1) % p.steps.length], T = p.pts[i], dir = k => k.circle ? [-(T[1] - k.cy), T[0] - k.cx] : [k.b, -k.a];
      const u = dir(st.on), v = dir(nx.on), ang = Math.asin(Math.min(1, Math.abs(u[0] * v[1] - u[1] * v[0]) / (Math.hypot(...u) * Math.hypot(...v)))) * 180 / Math.PI;
      if (ang < 0.01) smooth++; else { cornersList.push(`${ang.toFixed(1)}° at (${T.map(q => q.toFixed(0))})`); if (ang < 3) loose++; }
    });
    console.log(`part ${pi}: ${p.steps.length} joints, ${smooth} smooth, ${cornersList.length} corners${cornersList.length ? ': ' + cornersList.join(',  ') : ''}`);
    if (loose) console.log(`   !! ${loose} corner(s) under 3°: meant as a tangent joint but the two pieces do not quite touch — define one of them by a tangency condition`);
  }
} else if (cmd === 'sheet') {
  mkdirSync('out', { recursive: true });
  const fill = rest.includes('--fill');
  let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const p of parts) for (const q of p.poly) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); }
  const m = Math.max(x1 - x0, y1 - y0) * 0.28, X0 = x0 - m, Y0 = y0 - m, W = x1 - x0 + 2 * m, notesH = (G.notes.length ? G.notes.length + 1.5 : 0), k = 2200 / W, px = 1 / k;
  const fs = 15 * px, H = y1 - y0 + 2 * m + notesH * fs * 1.9, r = v => Math.round(v * 100) / 100, seen = new Set();
  const lineEnds = l => { const pts = []; for (const [x, y] of [[X0, null], [X0 + W, null], [null, Y0], [null, Y0 + H]]) { const q = x !== null ? (Math.abs(l.b) > 1e-9 ? [x, (l.c - l.a * x) / l.b] : null) : (Math.abs(l.a) > 1e-9 ? [(l.c - l.b * y) / l.a, y] : null); if (q && q[0] >= X0 - 1 && q[0] <= X0 + W + 1 && q[1] >= Y0 - 1 && q[1] <= Y0 + H + 1) pts.push(q); } return pts.slice(0, 2); };
  let guides = '', dots = '', labels = '';
  for (const y of Object.values(G.h)) guides += `<path d="M${r(X0)} ${r(y)}H${r(X0 + W)}"/>`;
  for (const x of Object.values(G.v)) guides += `<path d="M${r(x)} ${r(Y0)}V${r(Y0 + H)}"/>`;
  for (const p of parts) {
    if (!p.steps) continue;
    p.steps.forEach((s, i) => {
      const key = s.on.circle ? `c${r(s.on.cx)},${r(s.on.cy)},${r(s.on.r)}` : `l${r(s.on.a / Math.hypot(s.on.a, s.on.b))},${r(s.on.c / Math.hypot(s.on.a, s.on.b))}`;
      if (!seen.has(key)) { seen.add(key); if (s.on.circle) guides += `<circle cx="${r(s.on.cx)}" cy="${r(s.on.cy)}" r="${r(s.on.r)}"/>`; else { const e = lineEnds(s.on); if (e.length === 2) guides += `<path d="M${r(e[0][0])} ${r(e[0][1])}L${r(e[1][0])} ${r(e[1][1])}"/>`; } }
      const a = p.pts[(i + p.pts.length - 1) % p.pts.length], b = p.pts[i];
      dots += `<circle cx="${r(b[0])}" cy="${r(b[1])}" r="${r(5.5 * px)}"/>`;
      if (!s.tag) return;
      let mid, out;
      if (s.on.circle) { const a0 = Math.atan2(a[1] - s.on.cy, a[0] - s.on.cx), a1 = Math.atan2(b[1] - s.on.cy, b[0] - s.on.cx), two = 2 * Math.PI, nrm = v => ((v % two) + two) % two, sp = s.cw ? nrm(a1 - a0) : nrm(a0 - a1), t = a0 + (s.cw ? 1 : -1) * sp / 2;
        mid = [s.on.cx + s.on.r * Math.cos(t), s.on.cy + s.on.r * Math.sin(t)]; out = [Math.cos(t), Math.sin(t)]; if (s.on.r > 60 * px) out = [-out[0], -out[1]]; }
      else { mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; const n = Math.hypot(s.on.a, s.on.b); out = [s.on.a / n, s.on.b / n]; if (out[1] > 0) out = [-out[0], -out[1]]; }
      labels += `<text x="${r(mid[0] + out[0] * 26 * px)}" y="${r(mid[1] + out[1] * 26 * px + fs * 0.35)}" text-anchor="middle">${s.tag}</text>`;
    });
  }
  let named = '';
  if (G.centre) named += `<path d="M${r(G.centre[0] - 9 * px)} ${r(G.centre[1])}h${r(18 * px)}M${r(G.centre[0])} ${r(G.centre[1] - 9 * px)}v${r(18 * px)}" stroke="#000" stroke-width="${r(1.2 * px)}" fill="none"/>`;
  for (const q of Object.values(G.points)) named += `<circle cx="${r(q[0])}" cy="${r(q[1])}" r="${r(3 * px)}" fill="#fff" stroke="#000" stroke-width="${r(1.2 * px)}"/>`;
  const notes = G.notes.map((t, i) => `<text x="${r(X0 + m * 0.25)}" y="${r(y1 + m + fs * 1.9 * (i + 1))}">${t.replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`).join('');
  const outline = parts.map(p => p.d).join(' ');
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${r(X0)} ${r(Y0)} ${r(W)} ${r(H)}" width="${Math.round(W * k)}" height="${Math.round(H * k)}" font-family="Helvetica,Arial,sans-serif" font-size="${r(fs)}">
<rect x="${r(X0)}" y="${r(Y0)}" width="${r(W)}" height="${r(H)}" fill="#fff"/>
<g id="guides" fill="none" stroke="#c9c9c9" stroke-width="${r(1.1 * px)}">${guides}</g>
<path id="outline" d="${outline}" fill="${fill ? '#000' : 'none'}" fill-opacity="${fill ? 0.06 : 1}" fill-rule="evenodd" stroke="#000" stroke-width="${r(1.6 * px)}" stroke-linejoin="round"/>
<g id="joints" fill="#000">${dots}</g>
<g id="anchors">${named}</g>
<g id="labels" fill="#000">${labels}</g>
<g id="notes" fill="#000">${notes}</g>
</svg>
`;
  writeFileSync('out/guides.svg', svg);
  execFileSync('sh', [fileURLToPath(new URL('./shot.sh', import.meta.url)), 'out/guides.svg', 'out/guides.png', String(Math.round(W * k)), String(Math.round(H * k)), '1', 'ffffffff'], { stdio: 'inherit' });
} else { console.error('usage: node tools/guides.mjs deviation | joints | sheet [--fill]'); process.exit(1); }
```

### `tools/logo.curve.example.mjs`

```js file=tools/logo.curve.example.mjs
// logo.curve.example.mjs — a starter for CURVED marks: a leaf with one round-ended notch, built from lines and circles.
// Copy it to ./logo.mjs and redraw: keep the structure, replace the system, the anchors and the pieces.
import { lineAt, circleThru, circleTouching, foot, curve } from './tools/curves.mjs';

// WHAT THE TRACE SAYS — keep the numbers from `arcs.mjs` here, next to what they turned into, e.g.
//   top arc r 290-315, bottom arc r 580-640 | tips 480 apart, level | notch end r 18-22 on the centre line | notch sides 9-11 deg off vertical

// 1. THE SYSTEM — a module, radii in a simple ratio, anchors on the module grid. Source pixels, as in logo.example.mjs.
export const P = { U: 20, R: 300, NOTCH: 20, LEAN: 10, ...(globalThis.LOGO_OVERRIDE || {}) };
const { U, R } = P, O = [400, 300], at = (u, v) => [O[0] + u * U, O[1] + v * U];
const left = at(-12, 0), right = at(12, 0);                                       // the two tips

// 2. THE PIECES — every circle is defined by a condition (through these points, touching those lines), never by a fitted centre
const top = circleThru(left, right, R, at(0, R / U));                             // R through both tips, centre below: the arc bulges up
const bottom = circleThru(left, right, 2 * R, at(0, -2 * R / U));                 // 2R through both tips, centre above
const sideA = lineAt(90 + P.LEAN, ...at(-2, 2.5)), sideB = lineAt(90 - P.LEAN, ...at(2, 2.5));   // the notch: two straight sides that lean together
const end = circleTouching(sideA, sideB, P.NOTCH, at(0, -3));                     // and one circle of a module that touches both

// 3. THE OUTLINE — walk it clockwise as seen on screen; a piece ends where it meets the next one, near `to`.
//    Tangent neighbours give a smooth joint, crossing neighbours a sharp corner. `cw` is the direction along a circle.
const leaf = curve([
  { on: top, to: right, cw: true, tag: 'R' },
  { on: bottom, to: at(2, 2.4), cw: true, tag: '2R' },
  { on: sideB, to: foot(sideB, [end.cx, end.cy]), tag: `${P.LEAN}°` },
  { on: end, to: foot(sideA, [end.cx, end.cy]), cw: false, tag: 'U' },
  { on: sideA, to: at(-2, 2.4) },
  { on: bottom, to: left, cw: true },
]);

// 4. WHAT THE TOOLS READ
export const NAME = 'example-leaf';
export const GLYPHS = [{ id: 'leaf', parts: [leaf] }];
export const GUIDES = {                                                           // what `guides.mjs sheet` adds to the circles and lines
  unit: U, centre: O, points: { left, right, 'notch end': [end.cx, end.cy] }, h: { axis: O[1] }, v: { centre: O[0] },
  notes: [`module U = ${U}   radii R : 2R = ${R} : ${2 * R}   notch end ${P.NOTCH}, sides ${P.LEAN}° off vertical   tips 24 U apart`],
};
```

### `tools/lean.mjs`

```js file=tools/lean.mjs
// lean.mjs — lean a construction that was built upright: shear every outline about the baseline, as one piece.
// usage (from the project folder):  node tools/lean.mjs <degrees> [--base <y>] [--png] [--pad 96] [--fg #ffffff] [--bg #000000] [--set KEY=VALUE ...]
// reads ./logo.mjs like build.mjs. The baseline is --base, else GUIDES.h.base, else the bottom of the artwork; points on it stay where they are.
// A positive angle leans to the right. Straight edges stay straight; circular arcs become curves, because a leaned circle is an ellipse.
// writes out/<NAME>-lean<deg>.svg (on a background), -white.svg and -black.svg (transparent, tight); --png adds a 3840 px PNG
import { writeFileSync, mkdirSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { toPath } from './geom.mjs';
const args = process.argv.slice(2), opt = (n, d) => { const i = args.indexOf('--' + n); return i < 0 ? d : args.splice(i, 2)[1]; };
const pad = +opt('pad', 96), fg = opt('fg', '#ffffff'), bg = opt('bg', '#000000'), baseArg = opt('base'), over = {};
for (let v; (v = opt('set')) !== undefined;) { const [key, val] = v.split('='); over[key] = isNaN(+val) ? val : +val; }
const png = args.includes('--png'), deg = +args.find(a => !a.startsWith('--'));
if (!isFinite(deg)) { console.error('usage: node tools/lean.mjs <degrees> [--base <y>] [--png] [--pad 96] [--fg #ffffff] [--bg #000000] [--set KEY=VALUE ...]'); process.exit(1); }
globalThis.LOGO_OVERRIDE = over;
const M = await import(pathToFileURL(resolve('logo.mjs')).href), { GLYPHS, NAME = 'logo', GUIDES = {} } = M;
if (Object.keys(over).length) console.log('with', JSON.stringify(over));
const made = GLYPHS.map(gl => ({ id: gl.id, parts: gl.parts.map(toPath) }));
let top = 1e9, bottom = -1e9;
for (const gl of made) for (const p of gl.parts) for (const q of p.poly) { top = Math.min(top, q[1]); bottom = Math.max(bottom, q[1]); }
const base = baseArg !== undefined ? +baseArg : (GUIDES.h?.base ?? bottom), k = Math.tan(deg * Math.PI / 180), lean = ([x, y]) => [x + k * (base - y), y];

// an SVG arc (start, radius, flags, end) as cubic curves of at most a quarter turn each
function arcToCubics(p0, r, large, sweep, p1) {
  const mx = (p0[0] - p1[0]) / 2, my = (p0[1] - p1[1]) / 2, h = Math.sqrt(Math.max(0, r * r / (mx * mx + my * my) - 1)) * (large === sweep ? -1 : 1);
  const cx = (p0[0] + p1[0]) / 2 + h * my, cy = (p0[1] + p1[1]) / 2 - h * mx;
  const a0 = Math.atan2(p0[1] - cy, p0[0] - cx); let da = Math.atan2(p1[1] - cy, p1[0] - cx) - a0;
  if (sweep && da < 0) da += 2 * Math.PI; if (!sweep && da > 0) da -= 2 * Math.PI;
  const n = Math.max(1, Math.ceil(Math.abs(da) / (Math.PI / 2) - 1e-9)), step = da / n, t = 4 / 3 * Math.tan(step / 4), out = [];
  for (let i = 0; i < n; i++) {
    const a = a0 + step * i, b = a + step, at = q => [cx + r * Math.cos(q), cy + r * Math.sin(q)], A = at(a), B = at(b);
    out.push([A, [A[0] - t * r * Math.sin(a), A[1] + t * r * Math.cos(a)], [B[0] + t * r * Math.sin(b), B[1] - t * r * Math.cos(b)], B]);
  }
  return out;
}

const f = v => (Math.round(v * 100) / 100).toString(), pt = p => f(p[0]) + ' ' + f(p[1]);
let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
const see = p => { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); };
function leaned(d) {
  let out = '', at = [0, 0];
  for (const m of d.matchAll(/([MLAZ])([^MLAZ]*)/g)) {
    const v = m[2].trim().split(/[\s,]+/).filter(Boolean).map(Number);
    if (m[1] === 'Z') { out += 'Z'; continue; }
    if (m[1] === 'A') {
      for (const c of arcToCubics(at, v[0], v[3], v[4], [v[5], v[6]])) {
        const q = c.map(lean);
        for (let i = 1; i <= 16; i++) { const s = i / 16, u = 1 - s; see([0, 1].map(j => u * u * u * q[0][j] + 3 * u * u * s * q[1][j] + 3 * u * s * s * q[2][j] + s * s * s * q[3][j])); }   // the box follows the curve, not its control points
        out += 'C' + q.slice(1).map(pt).join(' ');
      }
      at = [v[5], v[6]];
    } else { at = v; const q = lean(v); see(q); out += m[1] + pt(q); }
  }
  return out;
}

const paths = made.map(gl => ({ id: gl.id, d: gl.parts.map(p => leaned(p.d)).join(' ') })), name = `${NAME}-lean${deg}`, r2 = v => Math.round(v * 100) / 100;
const box = p => { const w = Math.ceil(x1 - x0 + 2 * p), h = Math.ceil(y1 - y0 + 2 * p); return [r2((x0 + x1 - w) / 2), r2((y0 + y1 - h) / 2), w, h]; };
const svg = (fill, back, b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${b.join(' ')}" width="${b[2]}" height="${b[3]}">
<title>${name}</title>
${back ? `<rect id="background" x="${b[0]}" y="${b[1]}" width="${b[2]}" height="${b[3]}" fill="${back}"/>\n` : ''}<g id="${name}">
${paths.map(g => `  <path id="${g.id}" fill="${fill}" fill-rule="evenodd" d="${g.d}"/>`).join('\n')}
</g>
</svg>
`;
mkdirSync('out', { recursive: true });
const big = box(pad), tight = box(24);
writeFileSync(`out/${name}.svg`, svg(fg, bg, big));
writeFileSync(`out/${name}-white.svg`, svg('#ffffff', null, tight));
writeFileSync(`out/${name}-black.svg`, svg('#000000', null, tight));
console.log(`leaned ${deg} deg about y = ${r2(base)} (dx/dy ${k.toFixed(4)})   artwork ${r2(x1 - x0)} x ${r2(y1 - y0)}   -> out/${name}.svg, -white.svg, -black.svg`);
console.log(`widths along the row are unchanged; an upright stroke is now ${(Math.cos(deg * Math.PI / 180) * 100).toFixed(1)}% as thick across, and the top of a ${r2(base - top)} high letter moved ${r2(k * (base - top))} sideways`);
if (png) {
  const shot = fileURLToPath(new URL('./shot.sh', import.meta.url)), run = (...a) => execFileSync('sh', [shot, ...a.map(String)], { stdio: 'inherit' });
  run(`out/${name}.svg`, `out/${name}-4k.png`, big[2], big[3], (3840 / big[2]).toFixed(4));
}
```
