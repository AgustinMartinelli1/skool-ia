---
name: hf-clothing
description: "Writes prompts for product sheets of clothing and accessories: one 16:9 image with two or three equal panels on pure white (front flat lay, back, macro of the label or print), designed from text with the brand's logo files as the only references — for Seedream 5.5 in Higgsfield or any image model that takes reference images. Use whenever someone wants garment or merch mockups with their logo, flat-lay or e-commerce product shots of a hoodie, tee, pants, jacket, cap, bag or sneakers, a character sheet of a garment, front / back / label views, a consistent garment reference for later on-model photos, or asks to write, fix or vary such prompts — in any language ('сделай карточки одежды', 'флэтлей', '3 панели', 'промпт для худи с логотипом'), even if they only say 'make clothes with our logo'. Not for photos of people wearing the clothes, tech-pack or pattern drawings, retouching an existing photo, or putting another company's logo or design on a garment."
---

# HF Clothing: garment sheets

One generated image that shows one piece the way a shop would: the front laid flat, the back, and a close-up of the label — side by side on white. The piece is designed in words; the only pictures given to the model are the brand's logo files.

Why one image with several panels instead of three separate shots: the model draws the same garment in every panel, so the views agree with each other, and the finished sheet can then be handed to another generation as the reference for that garment (for photos on a model).

The work is always: **a short readme and a few questions → write the prompt in five blocks → generate a few colourways → check every sheet against a short list → repair by adding one sentence, not by rewriting.** Talk to the user in their language; write the prompt in English.

## 0. Start: a short readme, then a few questions

Most people who call this skill have not used it before, and a wrong guess about the pieces or the colours costs them a batch of pictures. So a job opens with two short things, in the user's language, before any prompt is written.

**The readme** — four or five plain lines, once per conversation, in your own words:

- what comes out: one 16:9 picture per piece, the way a shop shows it — the front, the back and a close-up of the label on white;
- what you need from them: the logo files (the icon and the word as separate pictures, black on white) and which pieces to make;
- what they get: a ready prompt for each piece with three colourways, and, if they want, the pictures generated and checked;
- that generating spends their credits, so it happens only when they ask for pictures;
- that a few questions follow and "decide yourself" is a fine answer to any of them.

No headings, no list of features, nothing about how the prompt is built. Skip the readme if it was already shown in this conversation or the user asks to get straight to it.

**The questions** — ask only what the request has not already answered, all at once, and give every question ready answers to pick from, with "decide yourself" among them. If the client has a tool for asking questions with options, use it; otherwise send one message with the questions numbered and the options under each.

1. **The logo.** If no logo files came with the request, ask for them first, in a plain sentence, and wait: nothing else can be decided well without seeing the marks. Say what the files should be (section 1).
2. **Which pieces?** Several can be picked: a hoodie, a tee or long sleeve, trousers or shorts, a jacket — or their own list (caps, bags, sneakers).
3. **Colours?** Decide yourself · the brand's colours (ask them to name them) · a quiet base of black, grey and off-white · bright.
4. **Where does the logo go?** Decide yourself · large on the chest · large on the back with a small one on the chest · small and quiet.
5. **What do they want back?** The prompts only · the prompts and the pictures (this spends credits). If nothing in the session can generate, this question changes: see "When the Higgsfield MCP is not connected" in section 2.

The logo and these four are the ceiling; drop any the request already settles. "Make a black hoodie with our logo big on the back, just the prompt" leaves nothing to ask but the files. If the user says to decide everything, or is plainly in a hurry, ask for the logo if it is missing and nothing else.

When the answers are in, repeat the brief back in two or three lines ("Making: a hoodie and shorts; colours mine; logo large on the back; prompts and pictures") and go on without waiting for a second yes.

## Whose logo, whose design

These sheets are for a brand's own marks on pieces designed from words. Keep to that:

- **Only the user's own logo.** If the files or the request carry another company's logo, name, character, team crest, band or film artwork, or a public figure's name or face, do not write the prompt. Say why in one line and offer the same piece with the user's own mark or with no mark.
- **No imitation of a known product.** Do not describe a piece as another brand's model, and do not ask for another brand's signature features (its stripe pattern, its sole unit, its monogram, its pocket stitch). Describe cut, fabric and construction in plain garment terms. "In the style of" a named brand or designer is out; an era or a category ("90s skate", "technical outerwear") is fine.
- **Keep third-party marks out of the picture.** The exclusions in section 3 already ask for no other visible text; when a sheet still shows something that looks like a real brand's mark on a zip, a sole or a label, it fails the check.
- **A sheet is a concept until the piece exists.** It shows a design, not a photograph of a product. If the user will show it to customers before the piece is made, tell them to say that it is a generated mock-up, and that the real piece must match what was shown before anything is sold.
- **No fabric or performance claims on the user's behalf.** "Heavyweight cotton fleece" in a prompt is a look. It is not a statement of what the real garment is made of; composition, weight and certifications on a product page come from the maker.
- Whether a design or a name is free to use is the user's question to settle; this skill does not check trademarks.

## 1. What to find out, and what to decide yourself

Needed before writing:

- **The logo files and their order.** Each mark is its own picture, black on white, large (about 2000 px wide): the icon alone, the wordmark alone, a lockup if one is to be printed as a lockup. The order they are attached in is how the prompt refers to them, so fix it once ("reference 1 is the wordmark, reference 2 the icon") and keep it for the whole set. Do not attach photos of other garments: the model copies them. If the brand has no clean logo files, ask for them or make them first; a logo cut out of a photo comes back distorted.
- **What the marks look like.** Open the logo files before writing. The prompt has to say what to preserve, and that depends on the mark: a slant only if the word is slanted, tips and cut-ins only if the icon has them, a direction if it points somewhere. If the files are only described to you, write from the description, hand the prompts over anyway and remind the user what the files must be.
- **The piece**: what it is and anything the user already wants (colour, fabric, where the logo goes).

Everything the answers in section 0 leave open is yours to design; "decide yourself" and a bare "make a hoodie with our logo" are normal briefs. Decide the cut, the fabric, the wash, the colour, which mark goes where and in which technique, and say in one or two lines what you chose so the user can redirect. Good defaults: one large graphic and at most two small ones per piece. The large one goes on the biggest uninterrupted surface — the chest of a pullover, the back of anything whose front is split by a zip or a placket, one leg of trousers — and the other side stays plain. One small black woven label inside the neck or the rear waistband carries the wordmark in white: it shows at the open neck in the front view, is hidden in the back view and fills the macro. Print a lockup only from a lockup file; never ask the model to assemble one from the icon and the word.

## 2. Settings

| | |
|---|---|
| Model | Seedream 5.5 (`seedream_5_5` in Higgsfield). The recipe is not tied to it: any model that takes reference images and holds text well will do. |
| Size | 16:9, 4K (3840 × 2160). The macro panel needs the pixels. |
| References | the logo files only, in the fixed order |
| Background option of the model, if it has one | automatic or opaque; the white comes from the prompt |
| Per request | one image; send three to five requests of the same piece at once, as colourways (section 4) |

Through the Higgsfield MCP this is `generate_image_batch`; look the model up with `models_explore` before the first call, because the name of the reference role and the allowed sizes differ between models, and show the finished batch once with `show_generation_by_ids`. In the Higgsfield web app the references are typed into the prompt as `@Image 1`, `@Image 2`; everywhere else, write "reference 1", "reference 2" and say what each one is. Use one way of naming them in a prompt, never two. When you do not know where the prompt will be pasted, write "reference N" and tell the user to swap in `@Image N` for the web app.

Generating spends the user's credits: write the prompts first, and run them when the user has asked for pictures, not only for prompts.

### When the Higgsfield MCP is not connected

Check before promising pictures: if the session has no Higgsfield generation tools, or the first call to one fails as unavailable, you cannot generate here. That changes the hand-over, not the work — the prompts are the same. Do not stall, do not retry, and do not make connecting the server a condition for going on.

1. **Say it in one line**, early: "I can't generate from here, so I'll give you the prompts and the exact steps to run them yourself." If they would rather have the pictures made in the conversation, they can connect the Higgsfield connector and ask again; mention it once and move on.
2. **Ask the last question of section 0 differently.** "The prompts and the pictures" is not on offer, so the choice is where they will run the prompts: the Higgsfield web app, or another image tool that takes reference pictures. Write the references accordingly — `@Image N` for the web app, "reference N" for anything else.
3. **Hand over the prompts with the steps to run them**, written out for someone who has not done it before:
   - open the image generator and choose Seedream 5.5 (in another tool: its strongest model that accepts reference images);
   - set 16:9 and the highest resolution, 4K if there is one;
   - attach the logo files in the stated order, and nothing else;
   - paste the prompt; in the Higgsfield web app, put the cursor on each `@Image N` and pick the attached picture with that number, so the mention is a real link and not plain text;
   - generate, then repeat with each of the other colorway lines, three to five sheets per piece.
4. **Offer the second half of the job.** Ask them to send the finished sheets back. Then check each one against section 6 and give the repair sentence from section 7 for whatever failed, with the corrected prompt in full so it can be pasted again. A sheet you have not seen is not checked: never report that a prompt "works" on the strength of having written it.

If the user works in another tool altogether, the same steps apply; drop the model name and keep the rest. Where a tool cannot take reference pictures at all, say plainly that the logo will be invented rather than copied, and that this recipe needs a tool that can.

## 3. The prompt: five blocks, in this order

```
[1 FRAME]
Create a photorealistic 16:9 landscape e-commerce garment sheet for one <BRAND> <piece>, with exactly three equal-width panels on one continuous solid pure white (#FFFFFF) background. Left: the complete front in a straight overhead flat lay. Center: the complete back of the same garment at the same scale, aligned with the front. Right: a sharp macro of <the label / the print / the patch>, with <all of it> visible and in focus. All exposed margins and the gaps between panels are flat pure white: no gradients, texture, vignettes or cast shadows on the background; shading stays on the fabric. Fit the whole garment, with <sleeves, hood, hems>, inside both full views. Match the fabric, finish and colours across all panels. No models, props, captions, borders or panel dividers.

[2 GARMENT]
Design <a / an> <fit> <piece> from this description alone, in <fabric, with its weight> with <finish: a garment wash for cotton, the surface for a technical cloth — matte, crisp, crinkled>. <Cut and construction: shoulders, sleeves, collar or hood, cuffs, hem, pockets, closures.> <Where the wash or the creases show.>

[3 ARTWORK]
Reference 1 is the exact <BRAND> wordmark; reference 2 is the exact <BRAND> icon. Use them as artwork only and ignore their white backgrounds.
Front: print the <mark> from reference <n> in the ink colour named in the colorway, <where>, spanning about <NN>% of the <body / leg / cuff> width, as <technique>. Preserve its exact <what this mark is made of>.
<Second graphic: which mark, where, how big, same ink.>
Back: <plain / the one large graphic>.
Label: one small black woven label stitched inside the <back neckline / rear waistband> with the wordmark from reference 1 woven in white. It is the only label on the garment.
The <BRAND> wordmark is the only visible text. No <what this piece attracts: care labels, hangtags, side-seam tabs, seals, numbers, underlines>.

[4 PANEL NOTES — only where a panel needs its own rule]
LEFT PANEL — FRONT. <…>
CENTER PANEL — BACK. <…>
RIGHT PANEL — MACRO. <…>

[5 COLORWAY — the last line, and the only one that changes between variants]
Colorway: <body colour and wash>, <ink colour>, <hardware or trim>.
```

The bracketed block names and the `<…>` slots are for you; neither goes into the prompt, and the blocks are simply separated by an empty line. The short lead-ins ("Front:", "Back:", "Label:") and the panel headings in capitals do stay: they tell the model which sentence belongs to which view. Write the rest as plain sentences, not as a list of keywords: the model follows described relations ("at the same scale, aligned with the front") much better than tags.

No colour is named above the last line. The garment block gives fabric and finish, the artwork block says "in the ink colour named in the colorway", and the colours themselves live only in the colorway line — otherwise a variant would contradict its own first paragraphs.

A finished prompt usually runs 2,000–3,000 characters. Do not trim one that says only what the piece needs; do worry about one under about 1,200, where the model starts filling the gaps itself.

Complete prompts that produced usable sheets — a hoodie, tees, sweatpants, jeans, a windbreaker, a puffer, a beanie, bags, sneakers — are in `references/examples.md`, with the brand's name replaced by `<BRAND>`. Read the nearest one or two before writing and take from them the wording that is specific to the piece: construction, placements, panel notes. Apart from that they are kept as they were sent, so they do not all follow the order or the rules here; where an example and this file disagree, this file wins, and the frame block always comes from the template above.

### What each block is for

**Frame.** Count the panels in words ("exactly three", "exactly two … no third panel, no rear view") and give their order left to right; without the count the model adds or drops a view. Say what stays white — margins *and* the gaps between panels — and that shading stays on the fabric. Ask for the same scale and alignment between front and back, and name the parts that tend to get cropped (sleeves, hood, both hems).

**Garment.** A real description of one piece: fit, fabric by name and weight, construction details a buyer would see, and where the wash shows. Vague pieces come back generic; over-described ones (ten features) come back with some of them missing, so keep to what makes this piece itself.

**Artwork.** One sentence per graphic, each with the same five facts: which mark, from which reference, where, how big, in what technique and colour. The supporting rules, each from a failed sheet:

- Give sides as **the wearer's, with the viewer's in brackets**: "on the wearer's right thigh (viewer left)". "Left" alone is a coin toss. The bracket holds for the front panel only — seen from the back, the wearer's right is the viewer's right — so centre whatever goes on the back, or spell the side out again.
- Give **size as a share of something** the piece has: "about 75% of the body width", "65% of that leg's width", "one quarter of the cuff width". "Large" and "small" drift.
- Say **"exact"** and what to preserve, in the terms of the real mark: letterforms, spacing and proportions for a word, plus its slant if it has one; outline and proportions for an icon, plus its tips, cut-ins or direction if it has them. Add "in its supplied orientation, without mirroring it" for any mark that points somewhere or is not symmetric, and always when it appears on both sides of something (shoes, pockets).
- A word that runs **down a sleeve or a leg**: "as one continuous graphic rotated 90° clockwise, the first letter nearest the waistband; do not stack or rotate the letters one by one".
- Keep graphics **off seams, zips and pockets**: "inside its fabric panel, with a clear margin from the seams".
- Name the **technique**, because it decides how the logo is rendered: matte screen print, cracked vintage plastisol, satin-stitch embroidery, debossed leather patch, woven label, rubber patch, reflective transfer, jacquard knit.
- **Count the graphics** whenever a view carries more than one: "the front carries exactly two graphics: this wordmark and this icon", "the chest print consists of exactly two elements: …".

**Panel notes.** Leave them out for a simple piece. Add them when one panel has a rule of its own:

- **A plain back.** The model likes to repeat the front print on the back, most of all on trousers. Say it flatly: "CENTER PANEL — TRUE BACK, NO GRAPHICS. The front prints face down and are fully hidden. No ink, letters, icons, bleed-through or wraparound at the side edges."
- **A large graphic on the back of a hooded piece**: "lay the hood up and flat so it cannot cover the artwork".
- **A graphic over quilting or panels**: "a single coherent transfer aligned over the quilted sections, with no segmentation".
- **The macro**: name the exact object and say "the entire label and all <n> letters in sharp focus"; it may fill its panel with fabric.

**Colorway.** One line at the very end. Everything above it stays word for word the same across a batch, so the variants differ in colour and nothing else — that is what makes them comparable.

### Exclusions

End the frame block and the artwork block with the things to leave out, and keep the list to what this kind of piece really attracts. The model adds, unasked: care labels, side-seam tabs and hangtags; a second label; captions and panel borders; on prints — circles, seals, badges, numbers, underlines and thin rules around the logo; on beanies — pom-poms, ties and tassels; on anything — a third-party-looking mark. "The <BRAND> wordmark is the only visible text" closes most of it.

## 4. Variants

Write one prompt per piece, then send it three to five times with a different last line: body colour and wash, ink colour, trim. Change a second thing (the placement, the technique) only as a separate batch, or the user cannot tell what made one sheet better.

## 5. Other shapes of sheet

The three-panel garment sheet is the default. The same five blocks carry these:

| Piece | Panels |
|---|---|
| A tee whose point is the chest print | two: full front flat lay, tight macro of the print. Say "exactly two … no back view, no third panel". |
| Trousers, shorts | three; the macro is the waistband label or the patch. The strict-back note is nearly always needed. |
| Jackets, puffers | three, shown closed. Hooded: hood up and flat. Collared: collar folded down, clear of any back graphic. The large graphic goes on the back, because the zip or the placket splits the front. Say which panels of the shell carry which fabric. |
| Beanies, caps | three: straight front, straight back, macro of the embroidery. List what a plain hat does not have. |
| Bags | three or two: front three-quarter, rear three-quarter, macro of the logo; "strap arranged so it leaves the front graphic clear". |
| Sneakers | the pair seen from above lying on their inner sides, or pair in three-quarter, one profile, macro of the side logo. One logo per outer side, "without mirroring it". |

For anything that is not laid flat, replace "overhead flat lay" with the view by name ("front three-quarter product view from a shallow angle") and keep everything else.

## 6. Check every sheet before showing it

Open each result at full size. A sheet passes when all of these hold:

1. The number and order of panels are as asked.
2. The background is one flat white, with no shadow under the garment and no line between panels.
3. It is the same garment in every panel: colour, wash, cuffs, pockets.
4. The logo matches the artwork: every tip and notch of the icon, every letter of the word, the slant, nothing mirrored.
5. Nothing was added: no extra text, label, number, badge or line, and nothing that looks like another company's mark.
6. The back is what was asked — plain, or the one graphic, whole and uncovered.
7. The label is there, readable, and the only one.
8. Nothing is cropped: sleeves, hood, both hems.

Report honestly which sheets passed. A sheet with a wrong logo is not a near miss; it is the main thing that makes these pictures useless for a brand.

## 7. Repairs

Fix a failure by adding or sharpening **one sentence in the block it belongs to**, then generate again. Rewriting the whole prompt throws away what already worked.

| What came back | What to add |
|---|---|
| Four panels, or the back is missing | "exactly three equal-width panels" at the start, and the order left to right |
| A grey floor, a soft shadow, a line between panels | "all exposed margins and gutters are flat pure white; no cast or contact shadows; no panel dividers" |
| The front print also on the back | the strict-back panel note above |
| Letters stacked or turned one by one down a leg | "one continuous graphic rotated 90° clockwise; do not stack or individually rotate the letters" |
| The print runs over a seam or a pocket | "entirely within its fabric panel, with a generous margin from the seams"; for technical pieces, "route seams and zips away from the printed area" |
| Logo on the wrong side | wearer's side with the viewer's side in brackets |
| Icon mirrored | "in its supplied orientation, without mirroring it" |
| A seal, a number, an underline around the logo | "the print consists of exactly <n> elements: …" and name the intruder in the exclusions |
| A care label, a tab at the side seam | "the black woven neck label is the only garment label; side seams, cuffs and hem are free of tags" |
| Hood lying over the back graphic | "lay the hood up and flat so it cannot cover the artwork" |
| The logo broken up by quilting | "a single coherent transfer aligned over the quilted sections, with no segmentation" |
| The macro shows a different label or only part of it | name the same label again in the macro note: "the entire label and all <n> letters" |
| Colour differs between panels | "match the fabric, wash and colours across all panels" at the end of the frame block |
| The logo is soft, redrawn or misspelt in every try | the artwork file is the problem: send a larger, cleaner black-on-white file with nothing else on it, and one mark per file |

## 8. What to hand over

For each piece: one or two lines on what you decided yourself; the prompt in a code block, ready to paste; three alternative colorway lines to swap in; the settings line (model, 16:9, 4K); and the references in their order. If pictures were generated, show them and say which passed the check in section 6. If they could not be generated here, add the steps for running the prompts by hand (section 2) and offer to check the sheets once the user sends them back. When the user picks a sheet, tell them it can now serve as the garment reference for photos on a model — attach the sheet there and describe only the person, the pose and the place.
