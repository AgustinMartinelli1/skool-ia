# A design that belongs to one brand

The structure of a site comes from its niche. The look must come from the brand. This file is how you keep two sites built with this skill from looking like the same template in different colours.

## Start from the brand, not from a layout

Write the brand down in five lines before drawing anything:

1. **Who buys** and what they want to feel.
2. **Three words** for the character, and the three it is not (quiet, precise, warm; not loud, not cute, not corporate).
3. **Palette**: one background, one ink, one accent, at most two supports, with hex values. Check that body text has a contrast of at least 4.5 to 1.
4. **Type**: a pairing from `references/type-library.md`, chosen for the character in line 2, with its tokens copied as given; the sizes come from `assets/type/type.css`.
5. **One signature**: a shape, a motion or a layout habit that repeats everywhere. A slanted plate, a pill, a hard square corner, an oversized number, a thin rule, a sticker.

With a brand guide, take these from it and do not add decoration the guide does not have. With no brand, invent them here.

Shape and letterforms carry meaning before a word is read: angular, heavy and tight reads as energy and strength; round and open reads as soft and friendly; thin and widely spaced reads as calm and premium; hand-drawn reads as personal. Choose on purpose, then keep to it.

## Inventing a brand

When the user has nothing: propose three names with a one-line reason each, checked with a web search for the name plus the product category, and for the name as a domain, if a search tool is available (say which you did; either way it is a quick look, not a trademark search, and say so). Draw the mark as SVG yourself, or generate options and redraw the chosen one as clean SVG. Write a one-sentence promise and a tone note. Get a yes before going on.

## Three directions

Offer three directions that differ in more than colour. For each, two lines: the feeling, and what the first screen looks like. Vary at least three of these axes between directions:

| Axis | Ends of the range |
|---|---|
| Density | airy, one idea per screen ... packed, catalogue-forward |
| Grid | strict columns ... broken, overlapping, off-axis |
| Type | huge display type as the image ... small quiet type under big pictures |
| Picture treatment | cutouts on flat colour ... full-bleed scenes ... framed like prints |
| Colour | one colour and ink ... a different field colour per section |
| Motion | still ... things drift, tilt and answer the pointer |
| Navigation | classic top bar ... side rail ... floating pill ... a menu that is a full screen |
| Hero idea | one photo ... a product to turn ... a wall of pieces ... a sentence and nothing else |

Example for a ceramics brand. A: gallery-quiet, cream paper, small serif captions, one cup per screen. B: workshop, raw grid, big numbers, pieces as cutouts on clay colours. C: table scene, full-bleed pictures, text over them, a bundle builder as the hero. Same blocks, three sites.

## Home page layout families

Pick one and bend it; do not stack every block as a centred full-width band.

- **Editorial**: big pictures, text in narrow columns, uneven rhythm.
- **Catalogue-first**: products on the first screen, filters visible, little talk.
- **Single-scroll story**: one product told top to bottom, the buy bar always there.
- **Stage**: one interactive object (a product to turn, an outfit to build) fills the first screen and the rest hangs off it.
- **Split**: a fixed half with the product or the booking form, a scrolling half with the story.
- **Index**: a typographic list of everything as the main navigation.

## Make each niche block your own

The niche file says a block must exist and what it says. Its form is yours. A bestseller row can be a row of cards, a strip that drags, a stack you flick through, a table with thumbnails, or three large cutouts on coloured fields. Choose forms that share the signature from line 5.

## Things that make a site look like a template

Avoid them unless the brand guide asks: a centred hero with a gradient and two pill buttons; three identical icon cards in a row; every section the same height and padding; a default system font with no decisions made; stock-looking pictures unrelated to the product; a purple-to-blue gradient; emoji as icons; rounded cards with soft shadows everywhere; "Welcome to [brand]" as a headline.

## Distance from other sites

- A reference site gives ideas (a builder, a reveal), never its layout, wording, pictures, type or code. Write down what a visitor would recognise that site by, and make sure none of it is on yours.
- That includes sites this skill made before. If you have seen an earlier build, do not reuse its first screen, its signature or its copy.
- Wording is written fresh in the brand's voice. Do not paraphrase another site line by line; a paraphrase keeps the structure.
- `scripts/compare_wording.py` reports shared word runs against a reference's text. Layout and motion you compare by eye.

## Copy

- The headline says what it is and why someone wants it. If the brand name were covered, would a stranger still know what is sold?
- Buttons say what happens: "Shop hoodies", "Book a cut", "Get the template".
- One voice across the site, from the hero to the error messages.
- Short words. No superlatives you cannot source ("the best", "the only", "#1"). At most one word in capitals for emphasis.
- Never write for the owner what only the owner can promise: policies, results, numbers.

## Before you build, check the direction

- Cover the logo: is the first screen still this brand?
- Put it next to the last site you built: would anyone think they share a template?
- Does the signature appear in at least four places (buttons, cards, section breaks, the popup)?
- Does it still work at 390 px wide?
