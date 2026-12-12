# Craft: building it the way a studio would

A generated site is recognisable in two seconds, and not because of any one thing. It is the stack: the usual font, a centred headline, three equal cards, soft shadows, a fade on every block, sentences that could sit under any logo. One of these proves nothing. Four of them and the visitor stops reading the brand and starts reading the tool.

A studio avoids the stack without trying, because it makes decisions in an order that leaves no room for defaults. This file is that order, then the list of defaults to catch, then the last pass before delivery. Numbers marked with a source are from the sources at the end; the rest is this skill's judgement and is marked so.

## The order of decisions

Do not open a code file before stage 5. Each stage ends in something written down.

**1. Position.** One sentence that only this brand could say. Test: put a competitor's name in front of it. If it still reads as true, it is not a position yet. Everything later is checked against this sentence.

**2. References.** Collect six to ten things that have the feeling: not only websites, also packaging, magazine spreads, signage, film stills, a shop interior. Note for each what exactly is right (the type, the density, the colour, the pace). Narrow to two named directions before designing ("Scandinavian quiet" or "print-shop loud"), then choose. References give a feeling and a level of ambition, never a layout to copy.

**3. One concept.** A single idea or metaphor the whole site hangs on: a shelf of four numbered things, a contact sheet, a receipt, a workshop wall, a wardrobe rail, a field guide. It decides the navigation, the shape of a product card, the motion, even the 404 page. Anything that does not serve it goes. This is the stage generated sites skip, and it is why they look alike.

**4. Type, colour, space, as systems.**
- *Type*: one display face and one text face from `references/type-library.md`, with their sizes from `assets/type/type.css`. Body 15 to 25 px with line spacing of 120 to 145% [1]; a line of 45 to 90 characters, 60 to 66 as the target [1][2][5]; capitals letterspaced 5 to 12% [1]. The headline is at least three times the body size (judgement); a timid size range is a tell.
- *Colour*: one background, one ink, one accent, and at most two supporting colours, taken from the product or its world, not from a framework. Near-black rather than pure black. Text contrast at least 4.5 to 1, large text 3 to 1 [7]. A grey on a coloured field is a tint of that field, not neutral grey.
- *Space*: one scale and nothing outside it, for example 4, 8, 12, 16, 24, 40, 64, 104, 168 px. Things that belong together sit close, groups sit far apart; grouping by distance removes the need for boxes. A grid with a stated number of columns (12 on desktop, 4 on a phone), a margin, and one maximum line width for text.

**5. Composition, on paper first.** Sketch each page as boxes before coding.
- One dominant thing per screen. If everything is medium, nothing is seen.
- Set text on a left edge and a grid. Centre only what is short and ceremonial.
- Uneven rhythm: a full-bleed moment, then something small with a lot of air, then something dense. Section spacing differs because sections differ in weight.
- Break the grid once per page, on purpose: a picture that crosses a column, a headline that runs under an image, an element that bleeds off the edge.
- Asymmetry reads as intent. A 5 and 7 column split, a caption hanging in the margin, a number set huge next to a small paragraph.
- Type can be the picture. A word at 20% of the screen width is a layout decision, not a heading.

**6. Pictures, art-directed.** A shot list written from the layout, not the other way round: which picture goes where, at what crop, with empty space on which side. One light direction and one colour treatment across the set. A separate crop for the phone. Details and textures next to the hero shots; a set of only hero shots feels like a catalogue of stock.

**7. Components and their states.** Build small things first (a button, a price, a label, a field), then cards, then sections, then pages, and test with the real names and prices, including the longest one. Every interactive thing has its hover, focus, pressed, disabled, loading, empty and error states designed. One corner decision (sharp, pill, or one radius) and one way of separating surfaces (a hairline, a colour field, or a shadow, not all three). If a shadow is used: one light source, tinted with the background's hue rather than black [8].

**8. Motion, as choreography.** One orchestrated moment when the page opens, one signature scene, and stillness around them. Feedback about 100 ms, most transitions 200 to 500 ms, exits faster than entrances [10]. Ease out to enter, ease in to leave, almost never linear [9][10]; a good default for entrances is `cubic-bezier(0.05, 0.7, 0.1, 1)` and for general movement `cubic-bezier(0.2, 0, 0, 1)` [11]. Hover responds quickly and relaxes slowly (about 125 ms in, 450 ms out) [9]. Stagger things that arrive together by 40 to 80 ms. Never `transition: all`.

**9. Words.** Written for this brand's buyer, with specifics: the weight of the fabric, the number of steps, the street the studio is on. Real quotation marks, real dashes, a real ellipsis [1]. Buttons say what happens. Error messages sound like the brand. Run the swap test from stage 1 on the headline again.

**10. The polish pass.** The last hour, and the part that reads as "made by hand": the list at the end of this file.

## The defaults to catch

Each line: the habit, then what a professional does instead. `scripts/tells_check.py` finds the mechanical ones; the rest you find by looking.

**Type**
- The usual face on everything (Inter, Poppins, Montserrat, Roboto; lately also Space Grotesk, Geist, and Instrument Serif as the "tasteful" option) → a pairing chosen from the references, set with care.
- One italic serif word dropped into a sans headline → contrast through scale or weight, or commit to the serif.
- Capitals on every label and heading → capitals for one short kind of thing, letterspaced.
- Three weights and a narrow size range → few weights, large jumps in size.

**Colour**
- A purple or indigo-to-blue gradient; gradient buttons; gradient text → flat colour and one accent from the product's world.
- Dark navy with glowing neon; coloured glows behind cards → a restrained palette, light by default unless the brand is dark.
- Mid-grey text that barely passes → ink that is clearly readable.

**Layout**
- A centred headline, a line under it, two buttons → an opening led by a picture or by type, off-centre.
- Three or four identical cards, each with an icon on top → a layout shaped by the content: a list, a table, one large and two small.
- Numbered steps and a row of big statistics → only when there are real steps and real, sourced numbers.
- Everything in a box, boxes inside boxes → grouping by space and alignment.
- The same padding on every section, the same container width, picture-left then picture-right down the page → varied density and at least one full-bleed moment.

**Components**
- A pill badge above the headline → cut it.
- Emoji as icons; a generic thin-line icon in a rounded square above each heading → one drawn set in the brand's line, or no icons.
- Frosted glass, floating blurred blobs → opaque surfaces, real imagery or a texture.
- A coloured stripe on the top or left of cards → hierarchy through type.
- Rounded corners and the same soft shadow on every surface → one corner decision, separation by hairlines or colour.

**Words**
- Weightless headlines ("Elevate your everyday", "Build faster. Ship smarter.") → a specific claim for a named buyer.
- Lists of three adjectives; "not just X, but Y"; "where X meets Y"; "Welcome to" → plain specifics.
- A dash in every other sentence → commas and full stops.
- Invented numbers and praise → verifiable proof or none.

**Pictures**
- Mixed styles, stock-like scenes, floating interface mock-ups → one consistently lit and graded set, planned from the layout.

**Motion**
- Everything fades up; every card grows on hover → one choreographed moment, then stillness.

**Finish**
- Forms with no error state, no empty bag, no 404, a default favicon → finished states.

## The polish pass

Do it by eye, on a real screen, at desktop and phone width.

1. **Squint.** Blur your eyes or zoom out to 25%. Is there one clear thing per screen, and does the page have a rhythm, or is it grey stripes?
2. **Cover the logo.** Is it still this brand? Could it be a template with new colours?
3. **Headlines.** No word alone on the last line; break lines for sense (use `text-wrap: balance`, then fix by hand). Tighten the tracking on large type until the letters hold together; loosen small capitals.
4. **Edges.** Left edges line up down the page. A round letter or an icon sits a pixel or two outside the edge so that it looks aligned, not measures aligned.
5. **Space.** Every gap is a step of the scale. More space above a heading than below it.
6. **Numbers.** Prices in tabular figures, lined up on the right; one currency format.
7. **Punctuation.** Curly quotes, real apostrophes, no double spaces, no full stop after a single-line heading.
8. **States.** Tab through the page: is focus visible everywhere? Empty bag, wrong code, bad email, a product with a very long name, a missing picture, the 404.
9. **The first and last things.** Favicon, page title, the picture and text shown when the link is shared, the footer's small print.
10. **One more removal.** Find the weakest element on each page and delete it.

Then run `python3 scripts/tells_check.py <site-dir>` and answer every line it prints.

## Sources

1. Butterick, Practical Typography, summary of key rules: practicaltypography.com/summary-of-key-rules.html
2. Every Layout, axioms and modular scale: every-layout.dev/rudiments/axioms/
4. Utopia, designing with fluid type scales: utopia.fyi/blog/designing-with-fluid-type-scales
5. web.dev, Learn Design, typography and macro layouts: web.dev/learn/design/typography
7. WCAG 2.2, contrast (minimum): w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
8. Josh Comeau, designing shadows: joshwcomeau.com/css/designing-shadows/
9. Josh Comeau, CSS transitions: joshwcomeau.com/animation/css-transitions/
10. Nielsen Norman Group, animation duration: nngroup.com/articles/animation-duration/
11. Material motion tokens: github.com/material-components/material-components-android (docs/theming/Motion.md)
12. Brad Frost, Atomic Design, chapter 2: atomicdesign.bradfrost.com/chapter-2/

The list of defaults draws on published analyses of generated and template sites (a scored review of about 1,590 launch sites at adriankrebs.ch/blog/design-slop/, practitioner write-ups and discussions) and on this skill's own observation. Those authors agree on one caution, repeated here: a single item means nothing; it is the stack that gives a site away. Several of the lists come from people who sell the alternative.
