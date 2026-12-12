---
name: higgsfield-website-skill
description: Build a selling website from scratch for any brand or business - clothing, beauty and skincare, a hero product or small product range, a service business, or a digital product - designed the way a studio would (one concept, a checked type pairing, a spacing system, a hand polish pass, and a check for the habits that give generated sites away), with every picture, product photoshoot, model shot and 360 spin generated through the Higgsfield MCP (Seedream 5.5 for products and people) and the site itself written as code. The skill starts with a short questionnaire (is there a brand, what niche, what the site must do, are there product photos), picks the proven page structure for that niche, designs a look that belongs to this brand only, generates the imagery, writes the pages with working interactions (bag, discount popup, outfit or bundle builder, quiz, 360 spin) and a library of thirty award-style motion effects (scroll-scrubbed product sequences, zoom-through and wipe scenes, exploded views, card-to-page morphs, decks, horizontal sections) that adapt to phones, and checks the result. Use it whenever someone wants a website, store, landing page, lookbook or drop page for a brand or business - "make a site for my clothing brand", "I need a landing page for my skincare line", "build a website for my studio", "site for my course" - including when they have no brand yet and want one invented.
---

# Higgsfield Website Skill

> **How to use this file.** This is the whole skill in one Markdown file. Attach it to a chat with Claude that has the Higgsfield MCP connected and say what site you want.
>
> **Claude, read this first.** Everything under "Bundled files" at the end of this document is a real file of the skill, between a `@@@ FILE: path @@@` line and a `@@@ END @@@` line. When a step says to read `references/...`, read that block. When a step says to copy from `assets/...` or run `scripts/...`, the files must be on disk first: if you can run code and this document is saved as a file, unpack it once with the script below; if you cannot, write out only the files you need, exactly as given. Paths the bundle leaves out (`assets/components/demo.html`, the demo pictures, `assets/type/specimen.html`, `assets/type/pairings.json`) are optional: the wiring of every component is in the comment at the top of its file, and the pairings are in `references/type-library.md`. Start with step 1, the questionnaire, before designing or generating anything.

```python
# unpack.py: python3 unpack.py higgsfield-website-skill.md higgsfield-website-skill
import pathlib, sys
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
name, buf = None, []
for line in src.read_text(encoding="utf-8").split("\n"):
    if name is None and line.startswith("@@@ FILE: ") and line.endswith(" @@@"):
        name, buf = line[10:-4], []
    elif name is not None and line == "@@@ END @@@":
        path = dst / name
        if dst.resolve() not in path.resolve().parents: raise SystemExit("bad path " + name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(buf), encoding="utf-8")
        name = None
    elif name is not None:
        buf.append(line)
```

You build a selling website from zero: you ask a few questions, choose the structure that sells in that niche, design a look for this brand, generate every image through Higgsfield, write the site as code, and check it. Every site is its own design. Two people who run this skill for two brands must not get the same site in different colours.

Work through the steps in order. Each step names the reference to read first.

## What it needs

1. **The Higgsfield MCP connected.** Check that `generate_image`, `generate_video`, `remove_background`, `media_upload`, `estimate_image_cost`, `estimate_video_cost` and `transactions` are available. If they are not, stop and tell the user to connect Higgsfield first: without it there are no pictures, and a selling site without pictures is not worth building.
2. **A place to write and open files.** The site is plain HTML, CSS and JavaScript. Run `python3 scripts/preflight.py` once: it says whether this machine can also build 360 spins from video.
3. **The user's answers.** Step 1.

Models, as used and priced when this skill was written (December 2026); confirm ids and prices with `models_explore` and the estimate tools before spending, because both change. If the user names a model for a job, use theirs and quote its price:

| Job | Model | Typical cost |
|---|---|---|
| Product pictures, product photoshoots, people and models, edits | Seedream 5.5 (`seedream_5_5`) | 2.5 credits per 4K image |
| Transparent cutouts | Higgsfield background remover (`remove_background`) | 1 credit per image |
| 360 turntable clip of a product | Seedance 2.5 (`seedance_2_5`) | 24 draft, 128 final at 1080p, 224 at 4K |

## Step 1: the questionnaire

Read `references/questionnaire.md` and ask its questions before anything else. Use the question tool with answer options when the environment has one (for example AskUserQuestion); otherwise ask in chat as short numbered questions with lettered options. Ask in the user's language. Skip any question the folder or the conversation already answers. A detailed first request does not replace the questionnaire: confirm what it already answers in one line and ask the rest.

The questions, in short:

1. **Brand.** Do you already have a brand? (Yes, with a logo and colours / A name only / Nothing yet, invent one)
2. **Niche.** What is it? (Clothing and fashion / Beauty and skincare / A product or small product range / A service business / A digital product or course / Something else)
3. **Job of the site.** What should a visitor do? (Buy / Leave an email / Book or call / Join a waitlist)
4. **Products or services.** How many, their names and prices.
5. **Pictures.** Do you have product photos? (Yes, good ones / A few, rough / None, generate them)
6. **Offer.** What does the popup give for an email? (A discount / Free shipping / A free sample or guide / No popup)
7. **Checkout.** Where does the money go? (I have payment or booking links / Not yet, make it a demo)
8. **Scope and spend.** How much interaction, and the credit estimate that goes with it.
9. **People.** May people appear in the pictures? (Yes, generated models / Hands and details only / Products only)

Then reply with a one-screen plan: the niche structure you will use, the three design directions (step 3), what will be generated and what it costs in credits from the estimate tools, what stays the user's job (payment links, policies, a domain), and what the site will and will not do. Wait for a yes on the spend.

## Step 2: structure for the niche

Read the one file that matches the niche. Each lists the blocks of every page in order, what each block says, which interactions earn their place, what the law and common sense require, and where each recommendation comes from.

| Niche | Reference |
|---|---|
| Clothing, fashion, streetwear, accessories | `references/niches/clothing.md` |
| Beauty, skincare, cosmetics, personal care | `references/niches/beauty.md` |
| A hero product or small range: gadgets, home, food and drink | `references/niches/product.md` |
| Services: salon, studio, clinic, agency, consultant, coach | `references/niches/services.md` |
| Digital products: course, templates, presets, ebook, community, small app | `references/niches/digital.md` |

For "something else", take the closest file and say which one you took. Write the page list and the block order for this site before designing: the structure comes from the niche, the look comes from the brand.

## Step 3: a design that belongs to this brand

Work the way a studio does. Read `references/craft.md` first: it gives the order of decisions (a position, references, one concept, then type, colour and space as systems, then composition on paper) and the list of habits that make a site read as generated. Then `references/design-variation.md` for the tokens and layout family, and `references/type-library.md` for the typefaces: choose one of its eighteen checked pairings from the brand's character, never a default. Offer the user three clearly different directions in two lines each before building; each names its concept and its type pairing. If there is no brand, invent the name, the mark and the voice here and get a yes.

Then read `references/wow-library.md` and choose the motion: one signature scene built around this brand's product, two or three effects for continuity, and no more. A 360 view and a quiz are what every store has; the signature scene is what makes this one remembered. Name it in the plan, because step 4 has to generate the pictures it needs.

Hard rules: no reuse of another site's layout, copy or images, including sites this skill built before; the first screen must be recognisable as this brand with the logo covered; every block from step 2 is present, but its form is designed for this brand.

## Step 4: generate the imagery

Read `references/generation.md`. In this order, cheapest first, looking at each batch before the next:

1. **Product pictures.** If the user has good photos, use them and cut them out. If they have rough ones, use them as references and re-shoot with Seedream 5.5. If they have none, generate each product from its description, then generate its other views from the first picture so the product stays the same.
2. **People and models** with Seedream 5.5, wearing or using the real products as references. Adults only.
3. **Product photoshoot**: lifestyle and campaign pictures for the hero, the story blocks and the product pages. Every site gets one.
4. **Cutouts** for cards, bags and builders.
5. **Pictures for the signature scene**: the two matching frames for a wipe, the layers for an exploded view, the clip for a scroll sequence (`references/generation.md`, section 6).
6. **360 spins** for the products the user chose, if the scope includes them: a turntable clip, then frames (`scripts/build_spin.py`).

The product is the thing that must not change between pictures. Check every batch against the first approved picture of each product before using it.

## Step 5: write the site

Read `references/build.md`. The site is static files with no build step: `index.html`, more pages as needed, one stylesheet, small scripts, an `assets/` folder. Write the markup and styles for this design from scratch.

The interactions are ready in `assets/components/` and are already tested; copy the ones you need and style them with the brand tokens. Open `assets/components/demo.html` to see each one wired.

| File | Gives you |
|---|---|
| `spin360.js` | drag-to-rotate 360 view from numbered frames |
| `store.js` | bag drawer, one discount code, totals from a single function, the offer popup |
| `interact.js` | before/after slider, mixer (outfit, routine or bundle builder with a live total), recommendation quiz, image hotspots, reveal on scroll |
| `components.css` | structure only; all colour, radius and type come from your tokens |
| `../wow/wow.js`, `wow.css` | the motion library: thirty effects switched on with `data-wow`, see `references/wow-library.md` and `assets/wow/demo.html` |

Checkout has three honest modes. Pick with the user and say on the page which one it is:

- **Links**: every buy or book button goes to the payment, booking or marketplace link the user gave. Real sales, no bag needed.
- **Hand-off**: the bag collects the order and passes it to the user's own service through `onCheckout`. Only when they have such a service.
- **Demo**: the bag and popup work in the browser and the page says nothing is charged, sent or stored.

The same goes for the email field: it reaches a list only if the user gives a form endpoint or service of their own (`onEmail`). Otherwise the page says the address is not stored.

## Step 6: check

0. Do the polish pass at the end of `references/craft.md` by eye, then run `python3 scripts/tells_check.py <site-dir>` and answer every line it prints: each is a decision you can defend for this brand, or something to redesign.
1. Open every page from disk and from a local server at 1440, 1024 and 390 wide. No console errors, no horizontal scroll, every button does something. A desktop browser window will not go narrower than about 500 px, and a headless screenshot at 390 is silently laid out wider: use the browser's device emulation, or load the page in a 390 px wide iframe, and confirm with `document.documentElement.clientWidth`.
2. `python3 scripts/claims_check.py <site-dir>`: lists every promise in the copy (shipping, returns, discounts, scarcity, reviews, results, email delivery). Each one is either confirmed by the user or removed; pass each confirmed wording with `--allow "…"` and run again until it exits clean. It matches patterns, so read its hits: some will be harmless.
3. If the user named reference sites: `python3 scripts/compare_wording.py <site-dir> <reference.txt>` and a comparison by eye. Ideas may be shared; layout, wording and images may not.
4. Weight: the first screen's largest picture is a still image under about 300 KB; videos and 360 frames load after it.
5. Read the first screen aloud as a stranger: what is it, who is it for, what do I do next. If any of the three is missing, fix the hero.

## Step 7: deliver

A zip of the site folder, a short README (how to open it, what is real and what is demo, what the user must still supply), and hosting only if the user asks, on their account. Close with a report: what was built, what was checked and on what, what was not checked, credits spent, and every number or line you chose yourself. Keep your own ledger as you go: the quoted cost of every job you submit. The account's transaction log is the cross-check, not the source, because it lists everything spent on the account, including other people's and other sessions' jobs, with no job ids.

## Honest site rules

These hold for every niche and are not optional.

- **Only promises the owner made.** Shipping, returns, guarantees, stock, delivery dates, prices, discounts: given by the user or left out.
- **No invented proof.** No reviews, ratings, customer photos, press logos, client lists, student counts, sales counters or countdown timers unless the user supplies real ones. Generated people are never presented as customers.
- **No results or health claims without evidence** the user holds. Nothing cures, treats or guarantees income.
- **Say what is generated.** A plain footer line says the imagery was made with AI. If a product shown does not exist yet, the page says it is a concept.
- **People are invented adults.** Nobody who reads as under 18, no real person's face or name without their written permission.
- **Only this brand's marks.** No other company's logos, characters, product designs or slogans.
- **One popup, after the visitor has seen something.** Never on load, never stacked with a cookie notice, always easy to close.
- **Consent under every form:** what will be sent, by whom, and a privacy link.
- **Name tools plainly.** "Images made with Seedream 5.5 on Higgsfield." Never call a model the brand's own.
- **Promise the site, not the sales.**
- **Their accounts, their keys.** Sign-ins, payments and domains are the user's to do.

## What is in this skill

| Path | Read or use it when |
|---|---|
| `references/questionnaire.md` | step 1 |
| `references/niches/*.md` | step 2, one file |
| `references/craft.md` | step 3, first; step 6, the polish pass |
| `references/design-variation.md` | step 3 |
| `references/type-library.md`, `assets/type/` | step 3: the pairings, the specimen page and the type scale |
| `references/wow-library.md` | step 3, when choosing the motion; step 5, when wiring it |
| `references/generation.md` | step 4, before any paid generation |
| `references/build.md` | step 5 |
| `assets/components/` | step 5: tested interactions and a demo page |
| `assets/wow/` | step 5: the motion library and its demo page |
| `scripts/preflight.py` | once, at the start |
| `scripts/build_spin.py`, `scripts/frames.swift` | step 4.5: video to 360 frames |
| `scripts/tells_check.py`, `scripts/claims_check.py`, `scripts/compare_wording.py` | step 6 |

# Bundled files

Files: `references/build.md`, `references/craft.md`, `references/design-variation.md`, `references/generation.md`, `references/niches/beauty.md`, `references/niches/clothing.md`, `references/niches/digital.md`, `references/niches/product.md`, `references/niches/services.md`, `references/questionnaire.md`, `references/type-library.md`, `references/wow-library.md`, `assets/components/components.css`, `assets/components/interact.js`, `assets/components/spin360.js`, `assets/components/store.js`, `assets/type/type.css`, `assets/wow/demo.html`, `assets/wow/wow.css`, `assets/wow/wow.js`, `scripts/build_spin.py`, `scripts/claims_check.py`, `scripts/compare_wording.py`, `scripts/frames.swift`, `scripts/imgcore.py`, `scripts/preflight.py`, `scripts/tells_check.py`

@@@ FILE: references/build.md @@@
# Writing the site

The site is code you write for this brand: static files, no framework, no build step. It opens by double-click and from any static host.

## Files

```
site/
  index.html            home
  shop.html             catalogue, when there is one
  product.html          one page that renders any product from data (?id=...), or one file per product for a small range
  <service>.html        one per main service, for service sites
  css/site.css          tokens, layout, every block
  css/components.css    copied from assets/components/, structure only
  js/data.js            window.SITE = { brand, products: [...], ... }: the one place names and prices live
  js/site.js            this site's own behaviour
  js/spin360.js, store.js, interact.js   copied from assets/components/ as needed
  js/wow.js, css/wow.css                 copied from assets/wow/ when the site uses the motion library
  assets/               pictures (WebP), spin frames, logo SVG, favicon
  README.md             how to open it, what is real, what is demo
```

Keep the 4K originals and working files outside `site/`.

## Tokens first

Open `css/site.css` with the brand's decisions as custom properties, and style everything from them:

```css
:root {
  --paper: #f4f1ea;  --ink: #141414;  --accent: #e4572e;  --accent-ink: #fff;  --line: #14141422;
  --font: "Space Grotesk", system-ui, sans-serif;  --display: var(--font);
  --radius: 0px;  --gap: clamp(16px, 2vw, 28px);  --page: min(1280px, 100vw - 2 * var(--gap));
}
```

`components.css` reads `--ink`, `--paper`, `--accent`, `--accent-ink`, `--line`, `--radius` and `--font`, so the bag, popup and hotspots take the brand's look without edits. Fonts: copy the link and the token block of the chosen pairing from `references/type-library.md`, and load `assets/type/type.css` (as `css/type.css`) after the tokens for the size scale; a brand's own typefaces replace the pairing when it has the right to use them on the web.

## Data in one place

Every product, price and option lives in `js/data.js`. Cards, the product page, the builder and the bag read from it, so a price changes once. Example:

```js
window.SITE = {
  brand: "Name", currency: "$",
  promo: { code: "WELCOME10", rate: 0.10 },
  products: [
    { id: "hoodie-sand", name: "Heavy Hoodie", color: "Sand", price: 118, sizes: ["S", "M", "L", "XL"],
      type: "tops", images: ["hoodie-sand-front.webp", "hoodie-sand-back.webp", "hoodie-sand-detail.webp"],
      cut: "hoodie-sand-cut.webp", spin: 60, blurb: "…", details: [["Fabric", "…"], ["Care", "…"]],
      buyUrl: "" }
  ]
};
```

**Order matters when the page is built from data.** The components wire themselves once, when the page has finished loading. If `js/site.js` creates cards, builders or scenes, either load it before the component scripts and build synchronously, or call `Interact.init()`, `Spin360.all()` and `Wow.init()` after building. Content that should animate in must not depend on a script to be visible: the reveal styles apply only once `interact.js` has run.

Build markup from data with DOM calls and `textContent`. Never put a value from data or from the address bar into `innerHTML` without escaping it.

## The components

Open `assets/components/demo.html` once: it shows each one wired, with placeholder pictures.

**360 view** (`spin360.js`)

```html
<div class="spin" data-spin="assets/spin/hoodie-sand/{i}.webp" data-frames="60" aria-label="Heavy Hoodie, 360 view">
  <img src="assets/spin/hoodie-sand/00.webp" alt="">
</div>
```

It shows frame 0 at once, loads the rest in passes when it nears the screen, turns on drag with inertia and on the arrow keys, and does not move on its own.

**Bag, discount code, offer popup** (`store.js`)

```js
Store.init({ key: "brandname", currency: "$", taxRate: 0, shipping: 0,
             promo: SITE.promo, mode: "demo", onEmail: null, onCheckout: null });
```

- `data-add='{"id":…,"name":…,"price":…,"variant":…,"img":…}'` on a button adds to the bag; `data-bag-open`, `data-bag-count`, `<aside data-bag hidden>`.
- The popup is a `<dialog data-offer>` holding a `<form data-offer-form>` with an email input. Add `data-auto` to open it once per visit after `offerDelay` milliseconds (default 1,300; set 6,000 to 10,000, see the niche file). `data-offer-open` on any button opens it by hand.
- The bag redraws itself on every change and already contains the discount code field with Apply and Remove; do not add a second one or put your own nodes inside `[data-bag]`. `Store.on(fn)` runs after the redraw.
- `note: "…"` in `Store.init` is a line that always shows at the bottom of the bag (the demo notice). `labels: { checkout: "…", empty: "…" }` replaces any of the bag's words, for another language or the brand's voice. Escape closes the bag.
- `Store.totals()` is the only place sums are computed: subtotal, discount, shipping, tax, total. Use it everywhere a number is shown.
- `mode: "demo"`: Checkout prints that nothing is charged. `mode: "handoff"` with `onCheckout(items, totals)`: pass the order to the user's own service.
- `onEmail(email)` is where the user's own email service is called; return `true` when it accepted the address. Without it the popup says the address was not sent or stored.
- For **Links** mode skip the bag: every buy button is a plain link to `buyUrl`.

**Before/after, mixer, quiz, hotspots, reveal** (`interact.js`)

```html
<div data-compare><img src="after.webp" alt="After"><img src="before.webp" alt="Before"></div>

<section data-mixer data-currency="$">
  <div data-slot="Top"><img data-slot-img alt=""><button data-pick='{"id":…,"name":…,"price":…,"img":…}'>…</button>…</div>
  <output data-mixer-total></output>
  <button data-mixer-remix>Remix</button><button data-mixer-add>Add all to bag</button>
</section>

<figure data-hotspots><img …><button data-spot data-x="40" data-y="30" aria-expanded="false" aria-label="…">+</button><p hidden>…</p></figure>

<div data-reveal>…</div>
```

```js
Interact.quiz(el, { questions: [{ q: "…", options: [{ label: "…", tags: ["dry"] }] }],
                    results: [{ tags: ["dry"], title: "…", text: "…", url: "product.html?id=…", cta: "See it" }] });
```

The mixer is the outfit builder, the routine builder and the bundle builder: slots are whatever the niche needs. For clothing, put size buttons (`data-size="M"`) inside each slot: the chosen size travels with the item into the bag, and "Add all" should stay disabled in your markup until every slot that needs a size has one. To show the whole outfit on one shared stage instead of a picture per slot, listen for `mixer:change` and draw `event.detail.items`. A button with `data-pick="none"` leaves its slot empty ("Skip this step"), and empty slots are not added to the bag. Leave the Remix button out where random picks make no sense, as in a routine. It fires `mixer:change` with the chosen items and the total.

**Motion** (`wow.js`, `wow.css`): thirty effects switched on with `data-wow`. The catalogue, the markup for each and the limits are in `references/wow-library.md`. Load `wow.js` after `store.js` so the fly-to-bag effect finds the bag button.

These files give behaviour, not looks. Design the builder, the bag and the popup for this brand: their layout, the buttons, what the stage looks like. Anything not covered here (a scroll-driven scene, a drifting strip, a filterable gallery) you write in `js/site.js`.

## Every page

- **Head**: a real title and description, `lang`, viewport, favicon, Open Graph title, description and image.
- **One `h1`**, headings in order, `alt` on every picture that carries meaning, labels on every field, visible focus, buttons that are buttons.
- **Pictures**: WebP, sized to their slot, `width` and `height` set so the page does not jump, `loading="lazy"` below the first screen, the hero picture preloaded.
- **Phones first**: test at 390 px. Tap targets at least 44 px. Nothing scrolls sideways. The main button stays reachable.
- **Motion**: respect `prefers-reduced-motion`. The mouse wheel scrolls the page and nothing else; do not hold the page while something animates.
- **Speed**: the first screen needs one stylesheet, one hero picture and the font. Videos and spin frames come after.
- **A Content-Security-Policy meta tag** that allows the site's own files and the font host, plus only the endpoints the user's services need. Keep scripts in files (`script-src 'self'`); the demo pages in this skill use inline scripts and styles for brevity and are not the pattern to copy. Inline `style` attributes, which the motion library relies on for `--len` and positions, need `style-src 'self' 'unsafe-inline'`.

## The small pages a real store needs

Shipping, returns, contact, privacy, terms, and for clothing a size guide. Write them only from what the owner gave you. Where the owner gave nothing, make the page a short honest placeholder ("Shipping details are being finalised. Write to …") rather than inventing a policy, and list it in the report as something they must supply before selling.

## Service and local sites

Add LocalBusiness structured data (JSON-LD) with the name, address, phone, hours and the most specific type, exactly as they appear on the page. Phone numbers are `tel:` links. The booking button goes to the owner's booking link.

## Check as you go

After each page: open it from disk, look at the console, drag everything that drags, add to the bag, apply the code, submit the popup with a bad and a good address, and read it at 390 px. Then run the step 6 checks from SKILL.md.

@@@ END @@@

@@@ FILE: references/craft.md @@@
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

@@@ END @@@

@@@ FILE: references/design-variation.md @@@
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

@@@ END @@@

@@@ FILE: references/generation.md @@@
# Generating the imagery with Higgsfield

Read this before any paid generation. It gives the order of work, the settings that were used, and prompt patterns. Sections marked **proven** were run on a real store build in December 2026 and are quoted from it; sections marked **pattern** follow the same rules but were not run in exactly this form, so look at the first result before making a batch.

## Rules for spending

- Model ids, parameters and prices change. Before the first run call `models_explore` for the model and the estimate tool for the exact request.
- Quote the batch, wait for the user's yes, then report credits from `transactions`, not from memory.
- One picture first, look at it, then the batch. Video: always a draft first.
- A safety or spending check that stops a batch is not an error to work around. Tell the user what was stopped and what it costs.

## Tools and settings

| Job | Tool and model | Settings that were used |
|---|---|---|
| Product pictures, people, photoshoots, edits | `generate_image`, `seedream_5_5` | `resolution: "4k"`, `aspect_ratio` per use, `background: "opaque"` or `"transparent"`, references in `medias` with role `image_references` |
| Cutouts | `remove_background` (model `image_background_remover`) | one image per call, 1 credit |
| Product turntable clip | `generate_video`, `seedance_2_5` | `mode: "omni_reference"`, `aspect_ratio: "1:1"`, `duration: 8`, `generate_audio: false`, `draft: true` first |
| Local files as references | `media_upload`, one HTTP PUT of the file to the URL it returns, then `media_confirm` | the media id goes into `medias[].value` |

Aspect ratios by use: 3:4 product card, 16:9 hero on desktop with a 3:4 or 9:16 picture for phones, 1:1 turntable, 3:4 or 9:16 on-model and lookbook. Ask only for ratios the model lists: Seedream 5.5 has no 4:5 and silently returns 3:4. "4k" is a size class, not a pixel promise (a test run got 2880x2880 for 1:1 and 2480x3312 for 3:4), so read the real size from the result before laying anything out.

## 1. Product pictures

The product must be one object across every picture. Make one **master** picture per product, get it approved, and derive everything else from it as a reference.

**If the user has good photos**: use them as they are. Cut out (section 4). Go to section 3.

**If the user has rough photos** (pattern): re-shoot with the photo as the reference.

> Product photo of the exact item from Image 1. Keep every design detail exactly as in the reference: the same shape, proportions, colours, materials, seams, print, logo and its placement. Shown alone, front view, upright, centred, the whole item in frame with a margin on every side. Pure white seamless background, soft even studio light, one faint contact shadow. No props, no hands, no text overlay, no watermark. Photorealistic, sharp, high detail.

**If there are no photos** (pattern): generate the master from a description. Describe it like a spec sheet, not like an advert: type, cut or shape, material, exact colours, every graphic and where it sits, hardware, size cues.

> Product photo of a heavyweight oversized hoodie in washed sand cotton fleece: dropped shoulders, kangaroo pocket, ribbed cuffs and hem, flat drawcords with metal tips. A small black embroidered wordmark "[NAME]" on the left chest, 6 cm wide. Presented as a ghost-mannequin garment, filled by an invisible torso, front view, upright, centred, the whole garment in frame with a margin on every side. Pure white seamless background, soft even studio light, one faint contact shadow. No person, no hanger, no props, no extra text. Photorealistic, sharp, high detail.

Then the other views, each with the approved master as Image 1:

> The exact same hoodie as Image 1, seen from directly behind. Same colour, fabric, proportions and details. The back is plain, with the hood hanging down. Same white background, light and framing.

> Macro detail of the exact same hoodie as Image 1: the embroidered wordmark on the chest and the fleece texture around it. Same colours. Shallow depth, sharp on the stitching.

Colourways: "The exact same hoodie as Image 1, changed only in colour to [colour]. Everything else identical."

For a non-clothing product replace the ghost-mannequin sentence with how it stands or lies (upright on its base, three-quarter view at 30 degrees, lying flat seen from above).

"Pure white" backgrounds often come back light grey. For pictures that sit on the page's own colour, do not fight it: cut the product out (section 4). For the turntable clip see section 5.

Check each view against the master: shape, colour, logo spelling and place. Brand text must be spelled exactly; if the model misspells it, regenerate rather than fix it by hand.

## 2. People and models

Seedream 5.5, adults only. Decide the cast first: how many people, clearly different from one another, matched to who buys. Write each person once (age range, build, hair, skin tone, expression) and reuse that description word for word.

Make a **character sheet** per person (pattern; the three-panel layout is proven):

> A three-panel fashion reference sheet of one adult woman, about 28: [her description]. Left panel: full length from the front. Centre panel: full length from directly behind. Right panel: head-and-shoulders portrait, straight on. Standing, arms at her sides, relaxed, neutral expression. She wears plain black: fitted T-shirt, straight trousers, simple shoes. Plain light-grey seamless studio backdrop, soft even light, the same in all three panels. Photorealistic fashion photography, natural skin texture, sharp focus. One person repeated in three panels; no other people, no text, no watermark.

Then dress the person in the real products (proven pattern): the sheet as Image 1, each product's master as Images 2 to 6.

> Edit Image 1. It is a three-panel reference sheet of one person. Keep the sheet exactly as it is: the same person, face, hair, body, the same three panels, poses, framing, backdrop and light. Change only what they wear.
>
> Dress them in: the hoodie from Image 2, worn [how]; the trousers from Image 3, [how]; the shoes from Image 4, fully visible.
>
> Reproduce every item with the exact colours, panels, fabric, seams, labels and logo artwork of its reference, in the same place, sharp and correctly spelled. All three panels show the same complete outfit. Nothing of the old black clothes remains.
>
> Photorealistic fashion photography, natural folds and weight, true colours, sharp focus. No added text, no watermark.

Rules: every branded or featured item on a person is a real product from the catalogue, so the page can link to it. What the catalogue does not have (trousers for a knitwear brand, shoes) is plain and unbranded, described in one neutral phrase, and never listed or linked as a product. A line-up shows different styles, not one outfit in several colours. Never give a generated person a name, a quote or a role as a customer.

For beauty and products, people appear as hands, a shoulder, a face at rest holding or using the product. Do not generate skin "results".

## 3. The product photoshoot

Every site gets one: the pictures for the hero, the story blocks, the lookbook and the product pages. These are text-and-reference pictures; no video is needed.

What to put in the request, in this order: who or what is in the picture and what they do; the product, by reference, and that it must stay exactly as it is; the place; the camera position and framing; the light; the mood in two or three plain words. Keep it short. A person does not need camera settings to get a good picture; they need a clear scene.

> The woman from Image 1 wearing the hoodie from Image 2 and the trousers from Image 3, exactly as in the references. She leans on a concrete stair rail outside a brutalist building, looking off to the left. Shot from slightly below, full length, she fills two thirds of the frame. Overcast daylight, soft shadows. Calm, a little cold. Photorealistic editorial fashion photography.

Three rules that make a set look like a real shoot rather than one picture repeated:

1. **Change the camera.** Ask for a close-up, a full-length shot, one from above, one from behind, a detail of the fabric or the pack.
2. **Change the place**, within one world: three or four locations that belong together.
3. **Change the person or the arrangement.** Different models, pairs, a still life with no person.

Plan the set against the page: one wide picture for the hero with empty space where the headline goes (say on which side), two to four for the story blocks, one or two on-model or in-use pictures per product, three to six for a lookbook. Ask for the phone crop of the hero as its own picture instead of cropping the wide one.

Check every picture: the product matches its master; hands and faces are right; no stray text or logos of other brands in the background.

## 4. Cutouts

Cards, bags, builders and anything on a coloured field need the product on transparency. Run `remove_background` on the front view (1 credit). Pale products on white are where cheap masks leave a halo: look at every cutout on each of the site's background colours and on black at 100%. Do not mirror a product to change its direction; a logo flips. Re-shoot the view.

## 5. A 360 spin (proven)

Per product that turns: a front and a back picture as references, a draft, a check, a final, then frames.

Two ways to set the references. The second came out of a later test and is the one to start with: with two plain reference images a draft made only half a turn; with the front as both first and last frame it made one clean turn.

- **Start here**: the front picture as `start_image` and as `end_image`, the back picture as the only `image_references`, and the turn spelled out against the clock in the prompt ("[0s] front. [2s] its right side. [4s] the back, matching the reference. [6s] its left side. [8s] the same front view again.").
- **Alternative**: front and back both as `image_references`, as in the request below.

A draft that shows less or more than one full turn is not usable; fix the references and the timing before paying for a final.

Draft request:

```json
{
  "model": "seedance_2_5",
  "mode": "omni_reference",
  "aspect_ratio": "1:1",
  "duration": 8,
  "generate_audio": false,
  "draft": true,
  "medias": [
    {"role": "image_references", "value": "<front picture media id>"},
    {"role": "image_references", "value": "<back picture media id>"}
  ],
  "prompt": "..."
}
```

The prompt, word for word from a run that worked; replace the description with your product's:

> E-commerce product 360-degree turntable video. @image1 shows the exact garment from the front and @image2 shows its back: an oversized heavyweight hoodie in washed ice-blue cotton fleece, kangaroo pocket, ribbed cuffs and hem, a bold navy italic wordmark printed across the chest, a small black woven neck label; the back is completely plain ice-blue with the hood hanging down. Present it as a VOLUMETRIC ghost-mannequin garment, filled by an invisible torso, sleeves gently inflated and hanging naturally, floating centred against a pure white seamless studio backdrop with soft even lighting. The garment occupies at most two-thirds of the frame width with generous margins and stays fully in frame at every angle. CAMERA LOCKED, zero camera movement, no zoom. The garment rotates smoothly around its vertical axis at PERFECTLY CONSTANT speed, exactly ONE full 360 degree revolution across the whole video, turning clockwise seen from above, starting and ending facing the camera front. All printed graphics and labels stay rigidly locked to the fabric through every angle; the back view matches @image2 exactly. Only a soft contact shadow directly beneath it. Nothing else in frame: no mannequin, no hanger, no floor line, no text, no props.

Keep in every version: a plain description of both sides naming each graphic and where it sits; camera locked; constant speed; exactly one revolution, starting and ending on the front; a size limit with margins; pure white and nothing else in frame. For a rigid object (a bottle, a speaker, a shoe) say "standing on an invisible turntable" instead of the ghost-mannequin sentence.

Check the draft: one full even turn, the back matches, nothing leaves the frame, graphics stay put. Then finalise: send the whole original request again, with `draft: true` removed, plus `draft_job_id` and `resolution` ("1080p" is sharp enough for a viewer up to about 1,000 px; "4k" leaves room for a larger one). A finalise call without the prompt and medias is refused.

Frames:

```bash
swiftc -O scripts/frames.swift -o frames && ./frames clip.mp4 work/frames
```

On a machine without Swift, any extractor that writes `f_0000.jpg`, `f_0001.jpg`, ... works, for example `ffmpeg -i clip.mp4 -q:v 2 -start_number 0 work/frames/f_%04d.jpg`.

```bash
python3 scripts/build_spin.py work/frames site/assets/spin/<product-id> 60 1000
```

It finds where the loop closes, takes 60 evenly spaced frames, flattens the backdrop to pure white, crops one square around the object so it never changes size, and writes `00.webp` to `59.webp` and `meta.json`. Look at the frames: when the clip came back with a grey floor or a reflection under the object, a patch of it survives beside the object and the crop is tight. Then either regenerate the draft with "no floor, no reflection, no shadow other than a faint contact shadow" stressed, or place the viewer on a field of the same light grey so the patch does not show. On the page: `data-spin="assets/spin/<product-id>/{i}.webp" data-frames="60"`.

A person turning on the first screen is the same idea with a 9:16 clip, the front picture as first and last frame and the back as the only reference, both on the same plain backdrop. It is the most expensive and fragile asset: two drafts per person, and cutting the person out of every frame needs a matting step that this skill does not ship. Offer it only in the Showpiece scope and say so.

## 6. Pictures for a signature scene (pattern)

Plan these with the scene chosen in `references/wow-library.md`.

- **Wipe** (two states of one thing): generate the first picture, then the second as an edit of the first so the framing is identical: "Edit Image 1. Keep the camera, framing, light and background exactly. Change only: the jacket is now unzipped and open." Closed and open, empty and full, day and night, bare and styled.
- **Exploded view**: generate the whole object, then each part alone on a transparent background, same angle and light, one request per part with the whole object as the reference. Stack them in the page; the effect moves them apart.
- **Scroll sequence that is not a spin**: one short Seedance 2.5 clip with a locked camera in which one thing happens once, at constant speed: a zip opening, a lid lifting, cream spreading, a box unpacking, a garment unfolding. Draft first. Then frames as in section 5, without `build_spin.py`: resize to at most 1,000 px, save 40 to 90 evenly spaced frames as WebP named `00.webp`, `01.webp`, …
- **Gather, deck, horizontal section, peek list**: these use the photoshoot and product pictures you already have; make sure there are enough different ones (section 3, the three rules).
- **Zoom-through**: one wide picture whose subject sits in the middle third, because the frame starts as a small window on it.

## 7. Other pictures

- **Logo and marks**: draw as SVG in code. Generated logos are sketches to redraw, not files to ship.
- **Textures and loops** (beauty, food): a macro picture of the product itself; a short loop only if the scope has video.
- **Scenes for services**: the space, tools, hands at work. Never the real team, premises or results.
- **Icons and illustrations**: inline SVG in the brand's line and colour.

## Before the pictures go on the site

Resize to what the page shows (a card rarely needs more than 1,200 px), save as WebP, keep the 4K originals outside the site folder, and name files by product id and view (`hoodie-sand-front.webp`).

@@@ END @@@

@@@ FILE: references/niches/beauty.md @@@
# Beauty, skincare, cosmetics, personal care

The structure a beauty store needs, page by page, with what each block says. Marks: **[study]** backed by a usability study, benchmark or regulator (sources at the end), **[seen]** common on well-known direct-to-consumer skincare sites looked at in December 2026, **[judgement]** this skill's own call. The numbers are for your decisions; do not print them on the user's site.

This niche has the strictest rules on what a page may claim. Read "Claims" before writing a single headline.

## Pages

Home, collection, product, a quiz or routine page, and shipping, returns, contact, privacy. An ingredients glossary is optional.

## Home page, top to bottom

1. **Announcement bar.** The free-shipping threshold and one offer. [seen]
2. **Hero.** One promise about how skin or hair looks or feels, in cosmetic words ("looks smoother", "feels hydrated"), the hero product in the picture, one button to that product or to the quiz. [seen]
3. **Bestseller row.** Four to eight cards, each with a one-line benefit and the price. [seen]
4. **Shop by concern or skin type.** "Not sure where to begin?" tiles: dryness, texture, redness, breakouts, dullness. [seen]
5. **Quiz or routine builder.** "Your routine in two minutes", with a set price if the owner offers one. The interactive block. [seen]
6. **Ingredients story.** What is in it, at what percentage, and why, in plain words. [seen]
7. **Texture.** Macro pictures or short loops of the product itself: the cream, the drop, the foam. [study]
8. **Results.** Only real customer photos with the period of use. With none, leave the block out; never generate it. [seen, and see Claims]
9. **Reviews.** Real ones, showing the reviewer's skin type. [study]
10. **Credentials.** Only what can be proved: tested, cruelty-free certificates, where it is made. [seen]
11. **Founder or brand story.** Short: why this exists. [seen]
12. **Email capture**, then the **footer** with shipping, returns, contact, policies and the line that campaign imagery is AI-generated.

## Collection page

- **Filters**: concern, skin type, product type, key ingredient. Visitors leave when they cannot narrow by these. [study]
- **Card**: name, one-line benefit, size, price, rating with count (real only), key ingredient, badge. Show the price per unit when sizes differ. [study]
- **Shades** as visible swatches with depth and undertone, never a dropdown. [study]

## Product page

- **Benefit-led name and one line under it**, sizes, price.
- **Next to the buy button**: shipping threshold and returns. [seen]
- **A facts block**: what it targets, who it suits, format, key ingredients. [seen]
- **Full ingredient list (INCI).** Half of beauty shoppers in testing needed it. [study]
- **How to use**, how often, in what order of a routine, patch-test advice, what not to combine it with. [seen]
- **Pictures**: the pack, the texture, the product on skin; shades shown on matching skin tones. Cutout-only galleries lose buyers. [study]
- **When to expect a difference**, stated carefully, with the basis for any measured claim written under it (how many people, how long). [seen]
- **Reviews** with photos and reviewer attributes, real only. [study]
- **Routine or bundle cross-sell**, subscribe-and-save if the owner offers it (state saving, cadence, how to cancel).
- **FAQ.**

## Popup and email capture

- Typical offer: 10% off or a free gift. [seen] A quiz that ends in a routine is the strongest lead magnet in this niche; let people see the result without giving an email, and offer to send it. [judgement]
- Timing as everywhere: after about 6 to 10 seconds or some scrolling, never on load, one field, easy close. [study]

## Interactions that earn their place

For the scene that makes the site memorable, choose from `references/wow-library.md`: the list below is the working furniture, not the wow.

1. **Skin or hair quiz that ends in a routine** (`interact.js` quiz).
2. **Routine builder**: cleanser, treatment, moisturiser, SPF; a live total; add all (`interact.js` mixer).
3. **Texture loops and swatches on skin**: low effort, strong.
4. **Ingredient hotspots** on the pack or on a formula picture (`interact.js` hotspots).
5. **"Do not use with" checker**: pick two products, see whether they go together. Only from the owner's own guidance.
6. **Before/after slider** (`interact.js` compare): only with real, dated customer photos. The highest compliance risk on the list.
7. **360 view**: little value for a bottle; use it for a pack with an unusual shape or a set.

## Claims: what the page may and may not say

- **Cosmetic, not medical.** A cosmetic changes how skin looks or feels. Words such as treats, heals, cures, repairs, removes wrinkles, boosts collagen, stops hair loss, or treats acne turn it into a drug claim under US FDA rules. Write "the look of", "appears", "feels".
- **"Clinically proven", "dermatologist recommended", percentages**: only with evidence on the finished product that the owner holds, and say what it was (people, weeks).
- **Before/after pictures are claims.** Real customers only, same light, no retouching, period of use stated. "Results not typical" does not rescue an unusual result.
- **Never generate results, skin, texture-on-skin "proof" or reviews.** Generated pictures are for packs, campaign and lifestyle scenes, and are labelled as generated. The EU AI Act asks that realistic AI-made images be labelled.
- **Reviews**: real, not written by staff without saying so, negatives kept, free-product reviews disclosed (FTC, 16 CFR 465 and Endorsement Guides).
- **EU sellers**: claims and pictures must match the evidence in the product file (Regulation 655/2013); "free from" claims that run down legal ingredients are not allowed.
- **Sunscreen is not a cosmetic in the US.** Anything sold with an SPF is an over-the-counter drug there, with its own labelling rules. Do not print an SPF number, "broad spectrum" or "water resistant" unless the owner gives them from the real product's label, and say in the report that this product needs the owner's regulatory check.
- **When the owner has given no ingredients, results or credentials**: leave those blocks out, write the product pages around use, texture and who it is for, and list in the report what is missing before the site can sell. Never fill them with plausible-sounding ingredients or percentages.
- If the user asks for a claim you cannot support, leave it out and tell them why. This is a check for obvious problems, not legal advice.

## Mistakes to avoid

Drug language; no ingredient list or how-to-use; shade names without undertone; only five-star reviews; a popup at zero seconds; cutout-only pictures; unsupported badges; generated "results"; a quiz that hides the result behind an email with no skip; a hidden shipping threshold.

## Sources

- Baymard Institute: baymard.com/blog/health-and-beauty-ux-research, /research-articles/product-descriptions, /research-articles/current-state-product-list-and-filtering
- Nielsen Norman Group: nngroup.com/articles/popups/
- Omnisend popup statistics (platform data, 2025): omnisend.com/blog/email-popup-statistics/
- US FDA: fda.gov/cosmetics/cosmetics-laws-regulations/it-cosmetic-drug-or-both-or-it-soap, fda.gov/cosmetics/cosmetic-products/wrinkle-treatments-and-other-anti-aging-products
- US FTC: ecfr.gov/current/title-16/chapter-I/subchapter-D/part-465, ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking, ftc.gov/business-guidance/resources/health-products-compliance-guidance
- EU: eur-lex.europa.eu/eli/reg/2013/655/oj; AI Act transparency rules, Article 50

@@@ END @@@

@@@ FILE: references/niches/clothing.md @@@
# Clothing, fashion, streetwear, accessories

The structure a clothing store needs, page by page, with what each block says. Marks: **[study]** backed by a usability study or benchmark (sources at the end), **[seen]** common on well-known direct-to-consumer fashion home pages looked at in December 2026, **[judgement]** this skill's own call. The numbers are for your decisions; do not print them on the user's site.

## Pages

Home, collection (catalogue), product, and the small pages every store needs: shipping, returns, size guide, contact, privacy. A lookbook page is optional.

## Home page, top to bottom

1. **Announcement bar.** One to three short lines: the free-shipping threshold, the returns window, the first-order offer. Only what the owner confirmed. [seen]
2. **Navigation.** Who it is for first (Women, Men, or the brand's own split), then New, Bestsellers, types, Sale. Keep search and the bag visible. [seen]
3. **Hero.** One collection or one look, the brand name readable, a short headline, one line under it, one or two buttons ("Shop the drop", "Shop women" and "Shop men"). A still picture or one video, not an auto-rotating carousel: visitors miss rotating slides. [study] If the first-order offer exists, name it here or in the bar, not in a popup on load.
4. **Category tiles.** Four to seven ways in: hoodies, tees, bottoms, outerwear, accessories. Showing one product type on the home page makes the range look narrow. [study]
5. **Product row.** "New in" or "Bestsellers" with a "View all" link. Use "Bestsellers" only if there are sales to rank. [seen]
6. **Try it on / build the look.** The interactive block: an outfit builder, a shoppable look, or a 360 view of the hero piece. This is where the site becomes memorable. [judgement]
7. **Lookbook or campaign.** Three to six photoshoot pictures of people wearing the pieces, each linked to the pieces. [seen]
8. **Brand statement.** One or two sentences on what the brand is and how the clothes are made, with two or three tiles (fabric, fit, origin). Optional. [seen]
9. **Proof.** Customer photos or reviews, only real ones. With none, leave the block out. [seen]
10. **Email capture.** The same offer as the popup, inline. [seen]
11. **Footer.** Separate links for Shipping and Returns (not one "Help" link) [study], size guide, contact, privacy, terms, socials, the line that the imagery is AI-generated.

## Collection page

- **Filters**: size first and open by default; then type, colour, price. On a phone keep the filter button on screen and show "Show N results". [study]
- **Sort**: newest, price low to high, price high to low, bestselling. [study]
- **Card**: a picture on a person or a clean cutout, a second picture on hover or swipe, name, price, colour swatches. One card per product with its colours as swatches, not one card per colour. [study] Badges ("New") and quick add are common. [seen]
- **Loading**: a "Load more" button rather than endless scroll, and Back returns to the same place. [study]
- With fewer than about twelve pieces, skip filters and show one grid grouped by type. [judgement]

## Product page

- **Gallery**: on a person, flat or cutout, back, a detail close-up. Apparel pages with one picture or no model lose buyers. [study] Add the 360 view first in the gallery if the piece has one.
- **Name, price, colour swatches, sizes as buttons** (not a dropdown). [study]
- **Size guide per product**, in cm and inches, with how to measure, plus a fit note: "Model is 185 cm and wears M". Poor size information is the most common gap on clothing sites. [study] If the model is generated, give the garment's measurements instead and do not invent a model height.
- **Next to the buy button**: delivery estimate, the free-shipping threshold, the returns window. Visitors miss these when they live only in the top bar. [study]
- **Details in accordions**: fabric and weight, care, origin.
- **Complete the look**: two to four pieces that go with it.
- **Reviews** with a fit scale (runs small / true / runs large), only real ones. [study]
- **Sticky add-to-bag bar on phones**: reasonable, evidence is mixed. [study, weak]

## Popup and email capture

- Typical offer: 10% off the first order; 15 to 20% is the upper end. [seen]
- Show it after the visitor has seen something: a delay of about 6 to 10 seconds or some scrolling, never on load, never over checkout, one field, an obvious close. [study]
- A discount in the offer and a short form both raise sign-ups in vendor benchmarks; a countdown timer inside the popup does not. [study, vendor data]

## Interactions that earn their place

For the scene that makes the site memorable, choose from `references/wow-library.md`: the list below is the working furniture, not the wow.

Ranked by effect for effort. Pick one signature interaction and one or two small ones.

1. **Second picture on hover or swipe, and zoom.** Cheap, well supported.
2. **Shoppable look**: a campaign picture with hotspots on each piece (`interact.js` hotspots).
3. **Outfit builder**: pick a top, a bottom, shoes, an accessory; a live total; add all to the bag (`interact.js` mixer). Suits brands whose pieces are designed to be worn together.
4. **360 view** of one hero piece per type (`spin360.js`).
5. **Video or a moving hero**: a short on-model clip, with a still poster as the first thing that loads.
6. **Size-finder quiz**: three questions, a size suggestion (`interact.js` quiz). Only with real size data from the owner.
7. **Turning model on the first screen**: memorable and the most work; needs video generation and frame cutting.

Virtual try-on with the visitor's own photo is out of scope.

## Trust and law basics

- Returns window and who pays, shipping times and costs before checkout, a contact email, a size guide, privacy and terms. Sellers to the EU add the right of withdrawal.
- Top reasons clothes come back: not as described, wrong size, looked different from the photo. [study] So generated pictures must show the real garment: the same cut, colour, print and logo as the product reference. Shoppers say AI product images lower their confidence [study]; keep product pictures faithful and label campaign imagery as generated.
- Reviews: real only. Fake or AI-written reviews are banned under US rules (FTC, 16 CFR 465).

## Mistakes to avoid

A generic size chart; size dropdowns; free shipping mentioned only in the top bar; a popup on load; an auto-rotating hero; heavy hero media that loads slowly; endless scroll that loses the place; each colour as its own card; shipping cost revealed only at checkout; a hero that shows a mood and no clothes.

## Sources

- Baymard Institute: baymard.com/blog/apparel-5-best-practices, /research-articles/apparel-size-information, /blog/apparel-and-accessories-quantitative-ux-insights-2026, /blog/current-state-product-list-and-filtering, /blog/combine-variations-one-list-item, /blog/avoid-banners-only-free-shipping, /blog/footer-needs-return-shipping-links, /blog/ux-tips-reduce-ecommerce-return-rates
- Nielsen Norman Group: nngroup.com/articles/popups/, nngroup.com/articles/designing-effective-carousels/
- Omnisend popup statistics (platform data, 2025): omnisend.com/blog/email-popup-statistics/
- Google web.dev case studies on page speed: web.dev/case-studies/nuvemshop
- FTC rule on reviews: federalregister.gov/documents/2024/08/22/2024-18519

@@@ END @@@

@@@ FILE: references/niches/digital.md @@@
# Digital products and creator offers

Courses, templates, presets, ebooks, paid communities and newsletters, small apps and tools. The page's job is a purchase through a checkout link, a waitlist sign-up, or a free sample sign-up. Marks: **[study]** backed by a study, benchmark or official source (sources at the end), **[seen]** the convention on creator and small-software sales pages, **[judgement]** this skill's own call. The numbers are for your decisions; do not print them on the user's site.

## Pages

One sales page does most of the work. Add terms, privacy and the refund policy. A waitlist page replaces the sales page before launch.

## Sales page, top to bottom

1. **Hero.** The outcome in the headline ("Do X without Y"), one line on who it is for, a picture of the product itself, one button with the price or "free". Plain words: simpler copy converts better in benchmark data. [study]
2. **Proof strip.** Number of customers or students, a rating with its source, logos: only real and dated. A new product uses the creator's own verifiable facts instead. [seen]
3. **The problem.** Two or three sentences in the buyer's own words. Optional on a short page. [seen]
4. **What is inside.** Modules, files or features as a list, with real previews: screenshots, sample pages, a sample lesson. [seen]
5. **The interactive block.** A playable sample, a preview gallery, a before/after slider, a demo. [judgement]
6. **What changes, or three uses.** Concrete, no income promises. [seen]
7. **Who made it.** Two or three checkable facts and a photo the creator supplies. Near-universal for courses. [seen]
8. **Testimonials.** Name, role, a specific result. Real only. [seen]
9. **Pricing.** See below.
10. **Guarantee and refund terms**, in plain words, next to the price. [seen]
11. **FAQ.** Access, format, refunds, updates, licence, "is this for me". [seen]
12. **Final call to action** repeating the promise and the button; **footer** with terms, privacy, refund policy, contact, the line that the imagery is AI-generated.

**Long or short?** No rule wins everywhere. Cheap offer and a warm audience: short. Expensive, complex or cold traffic: long. [study]

## Pricing block

- Always show the price. Hiding it adds effort and looks evasive. [study]
- One to three tiers. Mark one as recommended only if it is.
- Honest anchors: a real higher tier, real separate prices, a price that was really charged. No invented "total value" stacks. [judgement]
- One payment for finite goods (a course, templates, an ebook); a subscription for ongoing value (a community, a tool). State the period, renewal and how to cancel.
- Beside the button: the full price with taxes or fees, payment methods, the refund line, what happens after payment. Surprise costs and distrust at payment are leading reasons people abandon. [study]

## Waitlist or free-sample variant

Hero with the promise and one email field; what they get and when; three bullets or a preview; who is behind it; the launch date, or an honest "no date yet"; a consent line; a thank-you page with a next step. No pricing table, no "spots left" unless spots are limited.

Consent: the person takes a clear action, no pre-ticked boxes, say what will be sent and by whom, link the privacy policy, make leaving as easy as joining (GDPR). Emails need an honest subject, a postal address and a working unsubscribe (US CAN-SPAM). Example line: "Send me the free chapter and occasional emails about [product]. Unsubscribe any time."

The email reaches a list only through the user's own email service. Without one, the page is a preview and must not say "you are on the list".

## Popup and email capture

One popup, with something concrete (a free chapter, a sample pack), after scrolling or a delay or on exit, never over the checkout. Full-page popups on arrival can also hurt search ranking. [study]

## Interactions that earn their place

For the scene that makes the site memorable, choose from `references/wow-library.md`: the list below is the working furniture, not the wow.

1. **Curriculum accordion with one playable sample lesson** (courses).
2. **Preview gallery or carousel with "open preview"** (templates).
3. **Before/after slider** (`interact.js` compare): presets, filters, colour grades.
4. **Click-through demo or sandbox** (small apps).
5. **Flip through sample pages** (ebooks).
6. **Savings or time calculator** with the assumptions visible.
7. **Quiz that recommends a tier or a starting point** (`interact.js` quiz).
8. **Scroll storytelling.** Memorable, heavy, no evidence it sells.

## What to generate, and what not to

Generate covers, mock-ups of the product on a screen or as a book, scene pictures and illustrations, labelled as generated. Do not generate screenshots of results, student work, income or analytics screens, testimonials, or the creator's face. Previews must be the real product.

## Trust and law basics

- **Earnings and results**: a claim needs a reasonable basis when it is made; an unusual success story misleads even when true, and "results not typical" may not fix it (FTC). Leave income figures out unless the creator has typical-result data.
- **Reviews and counts**: no fake or bought reviews, no invented student numbers (FTC rule, in force since October 2024).
- **Urgency**: a timer only for a real deadline that does not reset; fake scarcity is a named dark pattern (FTC, 2022).
- **Refund policy** visible at the price and in the footer.

## Mistakes to avoid

A headline with no outcome; no preview of the product; a hidden price or total; invented value stacks, timers, counts or testimonials; income promises; a popup on load; several competing buttons; missing refund terms; jargon; pre-ticked consent; heavy animation on phones; nothing about what happens after payment.

## Sources

- Unbounce Conversion Benchmark Report: unbounce.com/conversion-benchmark-report/
- CXL: cxl.com/blog/long-form-or-short-form/, cxl.com/blog/pricing-page/
- Nielsen Norman Group: nngroup.com/articles/popups/, nngroup.com/articles/b2b-trust-from-b2c/
- Google Search Central: developers.google.com/search/docs/appearance/avoid-intrusive-interstitials
- Baymard Institute: baymard.com/blog/cart-abandonment-rate
- US FTC: CAN-SPAM compliance guide; the 2024 rule on consumer reviews and testimonials; the notice on money-making opportunities; the 2022 report on dark patterns
- EU: EDPB Guidelines 05/2020 on consent

@@@ END @@@

@@@ FILE: references/niches/product.md @@@
# A hero product or a small product range

Gadgets, home goods, accessories, packaged food and drink: one product that carries the brand, or three to fifteen of them. Marks: **[study]** backed by a usability study, benchmark or regulator (sources at the end), **[seen]** common on well-known hero-product brand sites looked at in December 2026, **[judgement]** this skill's own call. The numbers are for your decisions; do not print them on the user's site.

## Pages

One long landing page that sells the hero product, a product page or buy box, a small catalogue if there is a range, and shipping, returns, contact, privacy. Established brands lead their home page with promotions and a product grid; the long story page is what a new brand needs, because nobody knows the product yet. [seen, judgement]

## Landing page, top to bottom

1. **Announcement bar.** One offer or the free-shipping threshold. [seen]
2. **Hero.** The product, large; one sentence that says what it does for the buyer; one button ("Shop the kettle", not "Learn more"). Name the product, not only the brand. Plain words convert better than expert language. [study]
3. **Trust strip.** Rating and count, units sold, press, a guarantee: only real ones. With nothing real, use facts the owner can stand behind (materials, where it is made, warranty length). [seen]
4. **Problem, then the fix.** Two or three sentences on the old way and what changes. Needed when the product is a new kind of thing. [judgement]
5. **Benefits, one per screen**, each with a picture or loop that shows it. Show the product at scale, in a hand or a room: many buyers judge size from pictures. [study]
6. **How it works in three steps.** Needed for anything unfamiliar or sold by subscription. [study]
7. **The interactive block.** A 360 view, hotspots on the product, a colour picker that changes every picture, or a calculator. [judgement]
8. **Compare.** An honest table against the usual alternative (the old way, not a named competitor), or between the brand's own models. [seen]
9. **Buy block.** Sets and bundles with the price per unit and the saving, add to bag. [seen]
10. **Reviews and customer photos.** Real only, negatives kept. [seen]
11. **Guarantee and returns**, in plain terms. [seen]
12. **FAQ.** Shipping, returns, what is in the box, compatibility or ingredients. [judgement]
13. **Final call to action**, inline **email capture**, **footer** with shipping and returns links and the line that the imagery is AI-generated.

## Buy box and product page

- **Variants as buttons**, not dropdowns. [study]
- **Price per unit** on multi-packs. Most sites leave it out. [study]
- **The total with shipping**, or the shipping cost, near the button: surprise costs at checkout are the top reason people abandon. [study]
- **Returns policy linked in the buy box**, delivery given as a date range rather than a speed. [study]
- **Subscribe and save** for consumables: the saving, how often, "cancel any time" next to the switch, and only if the owner runs subscriptions.
- **Crossed-out prices** only for a price that was really charged.
- **What is in the box, specs, nutrition facts** on the page itself, not behind a subpage. [study]
- **Sticky buy bar on phones**: common, evidence mixed. [study, weak]

## Small catalogue (3 to 15 products)

One grid, no filters, grouped by line or by use. Each card: the product at scale, name, a one-line difference from its neighbours, price and price per unit, quick add. Put bundles first and add a compare link or a finder quiz. [seen]

## Popup and email capture

- Typical offer: 10% off the first order. After about 6 to 10 seconds or some scrolling, never on load, one to three fields, easy close; prefer a corner or a bar to a full-screen modal. [study]
- A discount raises sign-ups in vendor benchmarks; a countdown timer inside the popup does not. [study, vendor data]
- Spin-to-win wheels collect more emails in vendor data and also more fake ones. Optional; never rig the odds. [study, vendor data; judgement]

## Interactions that earn their place

For the scene that makes the site memorable, choose from `references/wow-library.md`: the list below is the working furniture, not the wow.

1. **Short loops in the benefit blocks.** Low effort.
2. **Bundle builder or a savings/servings calculator** (`interact.js` mixer). Show the assumptions.
3. **Finder quiz plus a compare table** (`interact.js` quiz) when there are several models.
4. **Colour or variant picker that changes every picture on the page.**
5. **Hotspots on the product** (`interact.js`), or a before/after slider for a product with a visible effect.
6. **360 view** (`spin360.js`): strongest for objects with a shape worth turning.
7. **Scroll-driven reveal or exploded view.** Memorable and heavy: keep the first screen fast, since load time measurably affects sales. [study]

## Trust and law basics

- **Reviews**: no fake or AI-written reviews, no hidden staff reviews, no hiding the bad ones (FTC rule, in force since October 2024).
- **Urgency**: fake countdown timers, fees added late and pre-ticked boxes are named dark patterns by the FTC. A timer only for a real deadline that does not reset.
- **Shipping**: ship in the time stated; where none is stated US rules assume 30 days.
- **Food and drink**: nothing that says or implies it cures, treats or prevents a disease; health benefits only with evidence the owner holds; nutrition facts as on the label.
- Contact details and policy links on every page.

## Mistakes to avoid

Shipping cost shown only at checkout; no returns policy near the button; a popup on load; fake timers; invented reviews; dropdown variants; no picture at scale; no price per unit; a hero that names the brand and not the product; animation that slows a phone; health claims without evidence.

## Sources

- Baymard Institute: baymard.com/blog/current-state-ecommerce-product-page-ux, /lists/cart-abandonment-rate, /blog/footer-needs-return-shipping-links, /blog/new-research-consumables-subscription-services
- Nielsen Norman Group: nngroup.com/articles/popups/
- Unbounce Conversion Benchmark Report: unbounce.com/conversion-benchmark-report/
- Omnisend popup statistics (platform data, 2025): omnisend.com/blog/email-popup-statistics/
- Google web.dev: web.dev/case-studies/milliseconds-make-millions
- US FTC: ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers; the 2022 report on dark patterns; ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule; ftc.gov/business-guidance/resources/health-products-compliance-guidance
- US FDA: fda.gov/food/nutrition-food-labeling-and-critical-foods/structurefunction-claims

@@@ END @@@

@@@ FILE: references/niches/services.md @@@
# Service businesses

Local services (salon, barbershop, fitness or yoga studio, clinic, photographer, cleaning, repair, cafe) and expert services (agency, consultant, coach, freelancer). The site's job is a booking, a call or a lead form, not a bag. Marks: **[study]** backed by a study, benchmark or official documentation (sources at the end), **[seen]** observed on real service sites in December 2026, **[judgement]** this skill's own call. The numbers are for your decisions; do not print them on the user's site.

## Pages

Home, one page per main service, about or team, contact and booking, privacy. Expert services add case studies.

## Home page, top to bottom

1. **Header** with the phone number as tappable text and the main button repeated ("Book now", "Get a quote"). [seen]
2. **Hero.** What you do, for whom, and where, in one sentence; one main button. Local: the city or neighbourhood in the headline and a tap-to-call button on phones. Expert: the outcome the client gets and "Book a call". [seen]
3. **Trust strip.** Rating and number of reviews with their source, years in business, clients served, licences. Real only. Most people expect four stars or more and a meaningful number of reviews. [study] A new business uses what it has: qualifications, the guarantee, who is behind it.
4. **Services.** Three to six cards, each linking to its page. Local: a "from" price and the duration. Expert: packages or a typical range. Price is the first thing buyers look for; show a range when it varies. [study]
5. **How it works.** Three steps, the last one saying what happens after the form is sent. [judgement]
6. **Proof of work.** Local: a gallery or before and after. Expert: two or three cases with numbers the client agreed to. [seen]
7. **The interactive block.** A before/after slider, a quote estimator, a service finder, or a gallery with filters. [judgement]
8. **Team or founder.** Faces and credentials. Strong for clinics, coaches and consultants. [judgement]
9. **Testimonials.** Named, recent, specific. Readers mostly trust recent reviews. [study]
10. **Intro offer**, if there is one: a first-visit price, a free week, a free consultation. [seen]
11. **Area, map, hours.** Local only. Expert: offices or "remote". [judgement]
12. **FAQ.** Price, cancellation, parking, insurance, timelines. [judgement]
13. **Final call to action**: the booking widget or a short form, with an honest promise of when the reply comes. [judgement]
14. **Footer.** Name, address and phone as text, hours, licence numbers, privacy link, the line that the imagery is AI-generated.

## Service page

Outcome in the headline; who it is for and who it is not for; what is included; how long it takes; the price or a "from" price; the steps; proof for this service; FAQ; the button at the top and at the bottom. Write at a level a twelve-year-old follows: simpler pages convert better in benchmark data. [study]

## Booking and lead capture

- **Form**: three to five fields as a default. Extra text areas, phone, age and street address at first contact cost the most. [study, observational]
- **Phones**: most visits are mobile [study]; make calling one tap and keep the main button in a bar that stays on screen.
- **Scheduler or form**: a scheduler for fixed-price local services, a form or a call for quoted work. [judgement] The scheduler is the user's own booking link; this skill does not build one.
- **Say what happens next** and when. Fast replies win leads; promise only a time the owner will keep. [study, via secondary sources]
- **Consent line and privacy link** under every form.

## Popups and offers

Service sites do better with a sticky bar or an inline offer block than with a modal. If there is a popup: one, after scrolling or near the end of the page, never on arrival on a phone. [study]

## Interactions that earn their place

For the scene that makes the site memorable, choose from `references/wow-library.md`: the list below is the working furniture, not the wow.

1. **Sticky bar on phones**: Call, Book, Directions.
2. **Before/after slider** (`interact.js` compare): clinic, dentist, cleaning, renovation. Real work only, with the client's permission.
3. **Gallery or case grid with filters**: photographer, agency.
4. **Founder or studio video**, 30 to 60 seconds, with a still poster.
5. **Service finder quiz**, three or four questions (`interact.js` quiz).
6. **Quote estimator**: two or three inputs, a range as the answer, the assumptions shown. Complicated configurators cause errors. [study]
7. **Area checker or map** for businesses that travel to the client.

A live "next free slot" needs the owner's booking system; without it, do not fake one.

## What to generate, and what not to

Generate the atmosphere: the space, the tools, hands at work, a mood for the hero, illustrations for services, labelled as generated. Do not generate the things a client relies on: the team's faces, the actual premises presented as real, results, before and after, case photos, certificates. Ask the owner for those; where they have none, leave the block out.

## Trust and law basics

- **Reviews**: real only, no staff reviews without saying so, negatives kept (FTC rule, in force since October 2024).
- **Health and aesthetic services**: no promised results; claims need evidence the owner holds; testimonials cannot claim what the business could not.
- **Local search**: the same name, address and phone everywhere; add LocalBusiness structured data with name, address, phone, hours and the most specific type. Do not mark up the site's own testimonials as ratings. [study, Google documentation]
- Licence and registration numbers where the trade requires them.

## Mistakes to avoid

No price signal at all; a phone number as an image; the button only at the bottom; a popup on arrival; a long first-contact form; old, undated or anonymous testimonials; nothing about what happens after the form; jargon; a hero whose button leads somewhere other than booking.

## Sources

- BrightLocal Local Consumer Review Survey: brightlocal.com/research/local-consumer-review-survey/
- Unbounce Conversion Benchmark Report: unbounce.com/conversion-benchmark-report/
- Nielsen Norman Group: nngroup.com/articles/show-price/, nngroup.com/articles/popups/
- Google Search Central: developers.google.com/search/docs/appearance/structured-data/local-business, developers.google.com/search/docs/appearance/avoid-intrusive-interstitials
- HubSpot on form fields: blog.hubspot.com (landing page form field analysis); CXL: cxl.com/blog/reduce-form-fields/
- US FTC: the 2024 rule on consumer reviews and testimonials; Health Products Compliance Guidance

@@@ END @@@

@@@ FILE: references/questionnaire.md @@@
# The questionnaire

Ask these before designing or generating anything. They decide the structure, the look, what gets generated and what it costs.

## How to ask

- Use the question tool with answer options if the environment has one (for example AskUserQuestion: up to four questions per call, two to four options each, the user can always type their own). Ask in two rounds: questions 1 to 4 first, then 5 to 8, because the second round depends on the niche.
- With no such tool, ask in chat: short numbered questions, lettered options, "reply like 1b 2a 3c".
- Ask in the user's language. One sentence per question.
- Do not ask what you can see. A logo in the folder answers question 1; product photos answer question 5.
- If the user says "you decide", decide, and list your choices in the plan so they can change one.

## Round one

**1. Do you already have a brand?**
- Yes: name, logo and colours. Ask for the files or the brand guide.
- A name only. You design the mark and the look.
- Nothing yet. You invent the name, the mark and the voice in step 3 and get a yes before building.

**2. What is the site for?** (the niche)
- Clothing, fashion, accessories
- Beauty, skincare, personal care
- A product or a small range (gadget, home, food and drink)
- A service (salon, studio, clinic, agency, coach)
- A digital product (course, templates, presets, ebook, app)
- Something else: ask for one sentence, then take the closest structure and say which.

Then one free-text follow-up: "Describe it in a sentence: what you sell and who buys it." The answer feeds the headline and the design directions.

**3. What should a visitor do on the site?**
- Buy now
- Leave an email (for a discount, a launch, a sample)
- Book or call
- Join a waitlist: the product is not ready

**4. What do you sell, and for how much?**
Names, prices and currency; for clothing also sizes and colours; for services the duration. If there is no list yet, offer to draft one for the niche (five to ten items) and mark every invented name and price as a placeholder to confirm.

## Round two

**5. Do you have photos of the product (or of your work, for services)?**
- Yes, good ones. Use them; cut them out; generate only campaign pictures around them.
- A few, rough. Use them as references and re-shoot each product cleanly.
- None. Generate the products from descriptions. Say plainly: generated pictures show a concept, and a real product must match what the page shows before anything is sold.

For services ask instead: photos of the place, the team and real work. Those are never generated as if real.

**6. What does a new visitor get for their email?**
- A discount (ask the size; 10% is the usual first-order offer)
- Free shipping
- A free sample, guide or chapter
- No popup

And: where should emails go? If the user has an email service or form endpoint, use it. If not, the field is a demo and the page says so.

**7. Where does the money or the booking go?**
- I have payment, shop or booking links. Buttons go there.
- I have my own checkout service to hand the order to.
- Nothing yet. Build a demo: the bag works, nothing is charged, and the page says so.

**8. How rich should it be?** Give the estimate for each from the estimate tools, not from memory.
- **Essential**: product pictures, a photoshoot, one or two motion effects that need no video. About 30 to 60 credits for a small range.
- **Interactive**: plus a builder or quiz and one video-based scene (a 360 view or a scroll sequence of the hero product). Each video scene adds about 150 credits at 1080p (a 24-credit draft and a 128-credit final), so about 200 in total with one.
- **Showpiece**: several video scenes, or a turning model on the first screen. 400 credits and up, the most time, and it needs the machine check from `preflight.py`.

These are December 2026 prices from one test build; quote from the estimate tools.

**9. May people appear in the pictures?** (Yes, generated models / Hands and details only / Products only). Generated people are always adults and are never presented as customers.

## Also collect, without making it a question each

- Language of the site and the market it sells to (this decides currency, units and which legal notes apply).
- Sites the user likes and what exactly they like in each. Ideas only; nothing is copied.
- Policies the owner really has: shipping, returns, guarantee. Missing ones are left off the page.
- Reviews, press, customer photos, certificates: only if real.
- Where it will live: a zip, or hosting on their account.

## The plan you send back

One screen, before any spend:

1. **What I understood**: brand, niche, the visitor's one action.
2. **Pages and blocks**: the list from the niche file, with the one signature interaction named.
3. **Three design directions**, two lines each (step 3).
4. **What I will generate**: how many product pictures, people, photoshoot pictures, cutouts, spins.
5. **Cost** in credits, from the estimate tools, and roughly how long.
6. **What I need from you**: links, policies, anything real.
7. **What the site will not do** in the chosen checkout mode.

Wait for a yes. A yes to the plan is a yes to that spend, not to more.

@@@ END @@@

@@@ FILE: references/type-library.md @@@
# The type library

Type is most of what makes a site look expensive or cheap, and it is the first place a generated site gives itself away. This file is a set of eighteen pairings that were checked to load, with the settings that make each one work, and the rules for setting type properly. Open `assets/type/specimen.html` to see them all; the data is in `assets/type/pairings.json`; the sizes come from `assets/type/type.css`.

Every family here is distributed by Google Fonts under an open licence, which allows use on a client's commercial site, self-hosting and subsetting. Each combined link below was requested and answered on 6 December 2026; families are added and changed, so if a link fails, request the family without its axis list.

## How to choose

1. **From the concept, not from this list's order.** Write three words for the brand's character (stage 1 to 3 of `references/craft.md`), then find the pairing whose mood matches. If two fit, take the less expected one.
2. **Not the same pairing twice.** If you built a site recently, do not reuse its pairing. Two brands in one niche get different pairings.
3. **Check the language.** Four pairings carry full Cyrillic (15 to 18). For another script, check the family's page before promising it.
4. **A brand that already has typefaces uses them.** This library is for brands that do not.
5. **You may build your own pairing** from the families in the tables at the end, by the rules in "Pairing rules". Verify the link loads.

## What not to reach for

These are fine typefaces. They are also what a generated site uses when nobody chose, so on a new brand they read as nobody having chosen.

| The default | Why it reads as a default | Take instead |
|---|---|---|
| Inter, Roboto, Open Sans, Lato | the most used text faces on the web; Inter on a centred headline is the best-known sign of a generated page | Hanken Grotesk, Host Grotesk, Onest |
| Poppins, Montserrat | the geometric defaults of site builders | Funnel Display, Mona Sans, Geologica |
| Space Grotesk | the "designer" default of the last few years | Bricolage Grotesque, Familjen Grotesk |
| Instrument Serif with Geist or Inter, and one italic word in the headline | the current "tasteful" default; named as a sign of a generated site in a 2026 review of about 1,590 launch pages | Newsreader, Gloock or Fraunces, set without the italic accent word |
| Playfair Display | the old default for "elegant" | Playfair (the newer family with optical sizes), Bodoni Moda |
| Bebas Neue, Oswald | the default condensed capitals | League Gothic, Big Shoulders, Archivo at 62% width |

One of these in a considered design is not a problem. `scripts/tells_check.py` reports them so that the choice is deliberate.

## Setting it properly

Load `assets/type/type.css` after your tokens. It gives fluid sizes with no breakpoints: text steps `--t-m2` to `--t2` (11 to 28 px) and display steps `--d1` to `--d5` (28 to 190 px across a phone and a desktop).

- **Size contrast is the design.** The main headline is at least three times the body size, often six to ten. A page where the largest type is 40 px looks timid whatever the typeface.
- **Body**: 16 to 20 px, line height about 1.5 (1.4 for a large sans, 1.6 for a small serif), lines of 60 to 66 characters and never more than 90.
- **Headlines**: line height falls as size rises: about 1.2 at 24 to 32 px, 1.05 to 1.1 at 40 to 64 px, 0.86 to 1.0 above that. Tighten the tracking as size rises: about -0.01em, -0.02em, then -0.03 to -0.05em for heavy grotesques. Serifs need less tightening than grotesques.
- **Capitals**: letterspace them by 0.05 to 0.12em when small; set large condensed capitals tight. Never letterspace lowercase.
- **Two families, three with a mono.** Three or four weights at most, or one variable file. A mono for labels, prices and metadata is the cheapest way to make a page feel considered.
- **Italic** for a title or one emphasised phrase in running text. Not as decoration in a headline.
- **Figures**: prices and tables in tabular lining figures (`.price`), aligned on the right.
- **Wrapping**: `text-wrap: balance` on headings and `pretty` on paragraphs are set for you; then fix the bad breaks by hand with a non-breaking space or a `<br>` at the widths that matter.
- **Real punctuation**: curly quotes and apostrophes, an en dash for ranges, a real ellipsis.
- **Optical sizes**: families with an `opsz` axis (Bodoni Moda, Fraunces, Newsreader, Source Serif 4, Literata, Playfair, Bricolage Grotesque, Big Shoulders) adjust themselves; leave `font-optical-sizing: auto` on.
- **A word as the picture**: `.poster` sets one short word or line at about a sixth of the screen width. Use it once.

## Pairing rules

- Contrast or kinship, not near-misses: a serif with a sans, a condensed with a normal width, or one family in two very different settings. Two similar grotesques together look like a mistake.
- The display face carries the character and appears little; the text face is quiet and appears everywhere.
- Match proportions: a display face with a small x-height wants a text face that is not huge beside it. Check the pair at real sizes, side by side, before committing.
- One-family pairings (7, 9, 11) work by changing width, weight and size hard.

## The pairings

### 1. Atelier: Bodoni Moda + Hanken Grotesk
*Quiet luxury, high contrast.* Suits: luxury fashion, jewellery, fragrance. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..900;1,6..96,400..900&family=Hanken+Grotesk:ital,wght@0,100..900;1,100..900&display=swap">
```
```css
:root { --display: "Bodoni Moda", Georgia, serif; --text: "Hanken Grotesk", system-ui, sans-serif; --mono: "Hanken Grotesk", system-ui, sans-serif; --display-weight: 400; --track-display: -0.02em; --lead-display: 0.95; }
h1, h2, .display { font-optical-sizing: auto; }
```
Set the display large and light; the hairlines need size. Never below 40 px. Text small and widely leaded.

### 2. Orchard: Fraunces + Hanken Grotesk
*Soft, warm, a little odd.* Suits: skincare, food, ceramics, wellness. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,100..900,0..100,0..1;1,9..144,100..900,0..100,0..1&family=Hanken+Grotesk:ital,wght@0,100..900;1,100..900&display=swap">
```
```css
:root { --display: "Fraunces", Georgia, serif; --text: "Hanken Grotesk", system-ui, sans-serif; --mono: "Hanken Grotesk", system-ui, sans-serif; --display-weight: 400; --track-display: -0.03em; --lead-display: 0.95; }
h1, h2, .display { font-variation-settings: 'SOFT' 100,'WONK' 1; }
```
Turn SOFT up for friendliness and WONK on for character; use the same settings everywhere. Italic for one line at most.

### 3. Reader: Newsreader + Hanken Grotesk
*Calm, literate, trustworthy.* Suits: beauty, wellness, clinics, journals. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800&family=Hanken+Grotesk:ital,wght@0,100..900;1,100..900&display=swap">
```
```css
:root { --display: "Newsreader", Georgia, serif; --text: "Hanken Grotesk", system-ui, sans-serif; --mono: "Hanken Grotesk", system-ui, sans-serif; --display-weight: 400; --track-display: -0.025em; --lead-display: 1.0; }
h1, h2, .display { font-optical-sizing: auto; }
```
Newsreader can also carry the body text; then keep the sans for labels, prices and buttons only.

### 4. Masthead: Gloock + Source Serif 4 + DM Mono
*Editorial with an edge.* Suits: wine, coffee, magazines, galleries. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Source+Serif+4:ital,opsz,wght@0,8..60,200..900;1,8..60,200..900&family=DM+Mono:ital,wght@0,300;0,400;0,500;1,400&display=swap">
```
```css
:root { --display: "Gloock", Georgia, serif; --text: "Source Serif 4", Georgia, serif; --mono: "DM Mono", ui-monospace, monospace; --display-weight: 400; --track-display: -0.02em; --lead-display: 0.95; }
```
A serif on a serif works because the mono does the small jobs: labels, dates, prices, navigation.

### 5. Pressroom: League Gothic + Source Serif 4
*Poster and print.* Suits: cafes, food, events, bars. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=League+Gothic:wdth@75..100&family=Source+Serif+4:ital,opsz,wght@0,8..60,200..900;1,8..60,200..900&display=swap">
```
```css
:root { --display: "League Gothic", system-ui, sans-serif; --text: "Source Serif 4", Georgia, serif; --mono: "Source Serif 4", Georgia, serif; --display-weight: 400; --track-display: 0.005em; --lead-display: 0.86; }
h1, h2, .display { text-transform: uppercase; font-stretch: 100%; }
```
Display in capitals, huge and tight; it is the picture. Everything else is quiet serif text.

### 6. Works: Big Shoulders + Hanken Grotesk
*Industrial, blunt.* Suits: sport, hardware, workwear, gyms. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders:opsz,wght@10..72,100..900&family=Hanken+Grotesk:ital,wght@0,100..900;1,100..900&display=swap">
```
```css
:root { --display: "Big Shoulders", system-ui, sans-serif; --text: "Hanken Grotesk", system-ui, sans-serif; --mono: "Hanken Grotesk", system-ui, sans-serif; --display-weight: 800; --track-display: 0em; --lead-display: 0.88; }
h1, h2, .display { text-transform: uppercase; font-optical-sizing: auto; }
```
Heavy capitals in one or two sizes only. Pair with flat colour and hard corners.

### 7. Gauge: Archivo alone
*One family, every width.* Suits: streetwear, music, skate. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,100..900;1,62..125,100..900&display=swap">
```
```css
:root { --display: "Archivo", system-ui, sans-serif; --text: "Archivo", system-ui, sans-serif; --mono: "Archivo", system-ui, sans-serif; --display-weight: 800; --track-display: -0.02em; --lead-display: 0.9; }
h1, h2, .display { text-transform: uppercase; font-stretch: 62%; }
```
The contrast is width: display at 62% (condensed) or 125% (extended), text at 100%. Pick one display width and keep it.

### 8. Elastic: Anybody + Mona Sans
*Loud, stretchy, playful.* Suits: streetwear, youth brands, music. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anybody:ital,wdth,wght@0,50..150,100..900;1,50..150,100..900&family=Mona+Sans:ital,wdth,wght@0,75..125,200..900;1,75..125,200..900&display=swap">
```
```css
:root { --display: "Anybody", system-ui, sans-serif; --text: "Mona Sans", system-ui, sans-serif; --mono: "Mona Sans", system-ui, sans-serif; --display-weight: 800; --track-display: -0.02em; --lead-display: 0.88; }
h1, h2, .display { text-transform: uppercase; font-stretch: 140%; }
```
Very wide or very narrow, never in between. Animate the width on hover or scroll if the brand is playful.

### 9. Bureau: Host Grotesk alone + Geist Mono
*Precise, swiss, unshowy.* Suits: studios, agencies, tech products. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Host+Grotesk:ital,wght@0,300..800;1,300..800&family=Geist+Mono:wght@100..900&display=swap">
```
```css
:root { --display: "Host Grotesk", system-ui, sans-serif; --text: "Host Grotesk", system-ui, sans-serif; --mono: "Geist Mono", ui-monospace, monospace; --display-weight: 500; --track-display: -0.045em; --lead-display: 0.95; }
```
One grotesque in two weights; the drama comes from size and tight tracking. The mono carries metadata.

### 10. Bulletin: Schibsted Grotesk + Newsreader
*Newsy, direct.* Suits: media, local business, brands with a lot to say. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:ital,wght@0,400..900;1,400..900&family=Newsreader:ital,opsz,wght@0,6..72,200..800;1,6..72,200..800&display=swap">
```
```css
:root { --display: "Schibsted Grotesk", system-ui, sans-serif; --text: "Newsreader", Georgia, serif; --mono: "Newsreader", Georgia, serif; --display-weight: 800; --track-display: -0.04em; --lead-display: 0.95; }
```
Sans headlines over serif text: the reverse of the fashionable order, which is the point.

### 11. Workshop: Bricolage Grotesque alone
*Quirky craft.* Suits: food, lifestyle goods, small studios. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800&display=swap">
```
```css
:root { --display: "Bricolage Grotesque", system-ui, sans-serif; --text: "Bricolage Grotesque", system-ui, sans-serif; --mono: "Bricolage Grotesque", system-ui, sans-serif; --display-weight: 700; --track-display: -0.04em; --lead-display: 0.92; }
h1, h2, .display { font-stretch: 85%; }
```
The ink traps show at size; let the display get big. One family, so vary weight and width instead.

### 12. Signal: Funnel Display + Funnel Sans
*Geometric, friendly, modern.* Suits: consumer products, apps, services. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@300..800&family=Funnel+Sans:ital,wght@0,300..800;1,300..800&display=swap">
```
```css
:root { --display: "Funnel Display", system-ui, sans-serif; --text: "Funnel Sans", system-ui, sans-serif; --mono: "Funnel Sans", system-ui, sans-serif; --display-weight: 600; --track-display: -0.035em; --lead-display: 0.98; }
```
A designed pair. Keep the display for headlines only; its shapes tire at text size.

### 13. Parish: Literata + Familjen Grotesk
*Bookish, local, kind.* Suits: local services, bakeries, bookshops, schools. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:ital,opsz,wght@0,7..72,200..900;1,7..72,200..900&family=Familjen+Grotesk:ital,wght@0,400..700;1,400..700&display=swap">
```
```css
:root { --display: "Literata", Georgia, serif; --text: "Familjen Grotesk", system-ui, sans-serif; --mono: "Familjen Grotesk", system-ui, sans-serif; --display-weight: 500; --track-display: -0.02em; --lead-display: 1.02; }
h1, h2, .display { font-optical-sizing: auto; }
```
Literata has Cyrillic; Familjen Grotesk does not, so swap the sans for Onest on a Cyrillic site.

### 14. Drawing room: Cormorant Garamond + Mona Sans
*Delicate against technical.* Suits: fashion studios, florists, interiors. Cyrillic: no.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=Mona+Sans:ital,wdth,wght@0,75..125,200..900;1,75..125,200..900&display=swap">
```
```css
:root { --display: "Cormorant Garamond", Georgia, serif; --text: "Mona Sans", system-ui, sans-serif; --mono: "Mona Sans", system-ui, sans-serif; --display-weight: 400; --track-display: -0.02em; --lead-display: 0.92; }
```
Cormorant is drawn for display: 48 px and up only, and a step larger than you think.

### 15. Broadcast: Unbounded + Onest + Martian Mono
*Wide, digital, loud (cyrillic).* Suits: drops, tech, gaming, events. Cyrillic: yes.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@200..900&family=Onest:wght@100..900&family=Martian+Mono:wdth,wght@75..112.5,100..800&display=swap">
```
```css
:root { --display: "Unbounded", system-ui, sans-serif; --text: "Onest", system-ui, sans-serif; --mono: "Martian Mono", ui-monospace, monospace; --display-weight: 700; --track-display: -0.03em; --lead-display: 1.0; }
```
Unbounded is wide: short headlines only, two or three words a line. Full Cyrillic across all three.

### 16. Salon: Playfair + Onest
*Classic, sharp (cyrillic).* Suits: beauty, salons, hospitality. Cyrillic: yes.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair:ital,opsz,wdth,wght@0,5..1200,87.5..112.5,300..900;1,5..1200,87.5..112.5,300..900&family=Onest:wght@100..900&display=swap">
```
```css
:root { --display: "Playfair", Georgia, serif; --text: "Onest", system-ui, sans-serif; --mono: "Onest", system-ui, sans-serif; --display-weight: 400; --track-display: -0.02em; --lead-display: 0.98; }
h1, h2, .display { font-optical-sizing: auto; }
```
This is Playfair, the newer variable family with an optical-size axis, not Playfair Display. Full Cyrillic.

### 17. Maison: Noto Serif Display + Golos Text
*Luxury (cyrillic).* Suits: jewellery, fashion, hotels. Cyrillic: yes.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+Display:ital,wdth,wght@0,62.5..100,100..900;1,62.5..100,100..900&family=Golos+Text:wght@400..900&display=swap">
```
```css
:root { --display: "Noto Serif Display", Georgia, serif; --text: "Golos Text", system-ui, sans-serif; --mono: "Golos Text", system-ui, sans-serif; --display-weight: 300; --track-display: -0.02em; --lead-display: 0.98; }
h1, h2, .display { font-stretch: 87.5%; }
```
Light weight, large size, a slightly narrowed width. Full Cyrillic in both families.

### 18. Tabloid: Sofia Sans Extra Condensed + Golos Text
*Condensed headlines (cyrillic).* Suits: streetwear, sport, media. Cyrillic: yes.

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sofia+Sans+Extra+Condensed:ital,wght@0,1..1000;1,1..1000&family=Golos+Text:wght@400..900&display=swap">
```
```css
:root { --display: "Sofia Sans Extra Condensed", system-ui, sans-serif; --text: "Golos Text", system-ui, sans-serif; --mono: "Golos Text", system-ui, sans-serif; --display-weight: 800; --track-display: 0.005em; --lead-display: 0.86; }
h1, h2, .display { text-transform: uppercase; }
```
The Cyrillic answer to a poster gothic. Capitals, very large, tight leading.

## More families that passed the same check

All on Google Fonts, all requested successfully on the same day. Use them to build a pairing of your own.

- **Display serifs**: Young Serif, EB Garamond (Cyrillic).
- **Sans**: Instrument Sans (width axis), Geologica (Cyrillic, with sharpness and cursive axes), Zalando Sans Expanded (wide), Syne.
- **Mono**: JetBrains Mono (Cyrillic), Geist Mono (Cyrillic), Martian Mono (Cyrillic, width axis), DM Mono.
- **Accents, used once**: Pinyon Script (a formal script for a signature or a single word), Doto (dot-matrix, for a counter or a label).

## Loading

- Two `preconnect` hints, then one stylesheet link for the whole pairing, as in each block above. `display=swap` is already in the link.
- For the fastest first screen, self-host: download the WOFF2 files, declare them with `@font-face`, and preload only the one file the headline needs. The open licence allows subsetting to the characters the site uses.
- Stop the page jumping when the font arrives: give the fallback in the stack similar metrics with `size-adjust` and `ascent-override` in an `@font-face` for a local font, or at least choose a fallback of similar width (Georgia for serifs, Arial or the system sans for grotesques, Impact or a condensed system face for poster gothics).
- A variable file pays off when the design uses several weights or an axis; for one weight of one family a static file is smaller.

## Licences

- The families in this file are open-licensed, as distributed by Google Fonts. Each family's page states its licence; read it before self-hosting.
- **Fontshare** (Satoshi, General Sans, Switzer, Cabinet Grotesk, Clash Display, Zodiak, Boska and others) offers excellent typefaces free of charge under its own licence. As read on 6 December 2026, that licence lets a brand self-host them on its own site but does not let a tool or template offer them to others, and does not allow subsetting or converting the files. So they are not in this library. A user may choose one themselves; they then add it under that licence.
- **Not free**, however often they appear on admired sites: Neue Montreal, Editorial New and Editorial Old (free to try, not for commercial use), GT America, GT Walsheim, Söhne, Founders Grotesk, Signifier, Tiempos, ABC Diatype, Canela, Graphik, Styrene, Apercu, Suisse Int'l, Neue Haas Grotesk, Circular, Ogg. Never link or embed these unless the user holds the licence and supplies the files. Closest open stand-ins: Hanken Grotesk for Apercu, Archivo or Mona Sans for GT America, Host Grotesk for Neue Montreal, Fraunces or Newsreader for Canela, Gloock for Ogg, Bricolage Grotesque for Styrene.

## Sources

Typewolf's lists of the most used typefaces and its site listings (which are almost all commercial families, hence the stand-ins); Butterick's Practical Typography for body size, line length and letterspacing; Utopia for fluid scales; MDN for `text-wrap` and `hanging-punctuation`; web.dev on font loading; Google Fonts metadata for axes and scripts; the Fontshare licence page. The headline line-height and tracking figures, and the pairings other than Fraunces with a clean sans and Bricolage Grotesque alone, are this skill's own judgement, checked by eye on the specimen page.

@@@ END @@@

@@@ FILE: references/wow-library.md @@@
# The motion library

Thirty effects in `assets/wow/` (`wow.js`, `wow.css`), built from the patterns that keep appearing on award-listed sites. Open `assets/wow/demo.html` to see every one wired. They are dependency-free, switched on with `data-wow="…"`, styled only by the site's tokens, and they adapt on their own:

- **Mouse or touch.** Hover effects run only for a fine pointer; on touch each has a stated replacement.
- **Narrow screens.** Pinned horizontal sections become native swipe rows, sequences load every second frame, two-column scenes stack.
- **Reduced motion.** Everything settles into its final state; nothing pins, drifts or wipes.

A 360 view and a quiz are things every store has. What makes a site memorable is one scene the visitor has not seen done with this product, and continuity between the things they do. Choose with that in mind.

## How to choose

1. **One signature** from tier A, built around the hero product or the brand's signature shape. This is what people describe to a friend.
2. **Two or three supports** from tier B, for continuity: how sections change, how a card opens, how the bag answers.
3. **Tier C is seasoning.** These no longer impress by themselves; use one or two if they suit the brand, never as the main idea.
4. Then stop. Six effects on one page read as a demo reel, and juries mark such sites down on usability and accessibility.

Match the signature to what is being sold:

| Selling | Strong signatures |
|---|---|
| One object worth looking at | 1 sequence, 24 explode, 5 zoom, 23 wipe |
| A collection of pieces | 27 gather, 2 horizontal section, 17 deck, 14 peek list |
| A change or result | 23 wipe, 15 spotlight, 7 steps |
| A story or process | 7 steps, 4 words, 3 stack, 6 theme |
| A mood | 5 zoom, 30 trail, 25 pixel, 6 theme |

## Tier A: signature scenes

| # | Name | `data-wow` | What the visitor sees | On a phone | Pictures it needs |
|---|---|---|---|---|---|
| 1 | Sequence | `sequence` on a `.wow-pin` | The product turns, opens or assembles as they scroll; the page is pinned while it plays | same, half the frames | 40 to 90 frames from a turntable or a short generated clip |
| 5 | Zoom-through | `zoom` on a `.wow-pin` | A framed picture grows until it fills the screen and becomes the next scene | same, shorter frame | one wide picture or video |
| 23 | Wipe | `wipe` (+ `data-shape="circle"`) | The next scene opens over the pinned one: closed and open, day and night, before and after | same | two pictures with identical framing |
| 24 | Explode | `explode`, layers with `data-depth` | The product's layers drift apart and labels appear | same, smaller spread | the product cut into layers on transparency |
| 27 | Gather | `gather` with a `.wow-grid` | A pile of pictures flies out into a tidy grid, or the reverse | same, fewer tiles | 6 to 12 pictures |
| 2 | Horizontal section | `hscroll` with a `.wow-track` | Scrolling down moves a row sideways | a native swipe row with snap | any cards |
| 7 | Steps | `steps` | A pinned picture changes as text steps pass | picture sticks to the top, text scrolls under | one picture per step |
| 17 | Deck | `deck` | A stack of cards; flick the top one away | made for touch | 4 to 8 cards |

## Tier B: continuity

| # | Name | How | What it does | On a phone |
|---|---|---|---|---|
| 18 | Morph | links with `data-vt`, or `Wow.swap(fn)` | The clicked card's picture becomes the product page's hero; changes inside a page cross-fade as one object | works where the browser supports it, plain navigation elsewhere |
| 21 | Fly to bag | automatic on `[data-add]` | The product picture travels to the bag button | same |
| 28 | Buy bar | `buybar` + `data-watch` | A compact buy bar appears once the main button has left the screen | its best use |
| 26 | Swap | `swap` | A second picture on hover | a swipe inside the card |
| 16 | Drag strip | `drag` | Grab and throw a row | native swipe |
| 14 | Peek list | `peek`, rows with `data-peek` | A picture follows the pointer over a text list | thumbnails inside the rows |
| 15 | Spotlight | `spotlight` | A second picture shows through a circle under the pointer | follows the finger |
| 4 | Words | `words` | A sentence lights up word by word | same |
| 3 | Stack | `stack` | Cards pin and pile on each other | same |
| 6 | Theme | `data-paper`, `data-ink` on sections | The whole page takes the colours of the section in view | same |
| 25 | Pixel | `pixel` | A picture resolves out of large blocks | same |
| 29 | Menu | `.wow-menu` + `data-menu-toggle` | A full-screen menu, links rising one after another | natural fit |

## Tier C: seasoning

8 curtain reveal (`curtain`), 9 parallax (`parallax`, `--depth`), 10 marquee that speeds up with the scroll (`marquee`), 11 magnetic button (`magnetic`), 12 cursor label (`data-cursor="Drag"`), 13 tilt (`tilt`), 19 loader with a counter (`<html data-wow-loader>`), 20 footer revealed under the page (`.wow-over` on main, `.wow-under` on the footer), 22 scramble (`scramble`), 30 image trail (`trail` + `data-images`). Pointer effects (11, 12, 13, 30) do nothing on touch by design.

## Wiring

```html
<link rel="stylesheet" href="css/wow.css">
<script src="js/wow.js"></script>
```

A pinned scene is a tall section with a sticky stage; `--len` is how long the scroll lasts:

```html
<section class="wow-pin" data-wow="sequence" data-src="assets/seq/{i}.webp" data-frames="60" style="--len:300vh">
  <div class="wow-stage"><img src="assets/seq/00.webp" alt="…"></div>
</section>

<section class="wow-pin" data-wow="wipe" data-shape="circle" style="--len:220vh">
  <div class="wow-stage"><img src="closed.webp" alt="…"><img src="open.webp" alt="…"></div>
</section>

<section class="wow-pin" data-wow="explode" style="--len:240vh; --spread:16vh">
  <div class="wow-stage">
    <img data-depth="-1" src="lid.webp" alt=""><img data-depth="0" src="body.webp" alt=""><img data-depth="1" src="base.webp" alt="">
    <p data-part>Label that fades in as it opens</p>
  </div>
</section>

<section class="wow-pin" data-wow="hscroll"><div class="wow-stage"><div class="wow-track">…cards…</div></div></section>

<section data-wow="steps">
  <div class="wow-media"><img …><img …><img …></div>
  <div><article data-step>…</article><article data-step>…</article><article data-step>…</article></div>
</section>

<a href="product.html?id=hoodie" data-vt="hero"><img src="hoodie.webp" alt="…"></a>
<!-- on the product page: <img style="view-transition-name: hero" …> -->

<div data-wow="buybar" data-watch="#buy"><strong>Heavy Hoodie · $118</strong><button data-add='…'>Add to bag</button></div>
```

Every effect writes or reads `--p`, a number from 0 to 1 for how far the element has travelled. To build a scene the library does not have, track any element and style it with `--p`:

```js
Wow.track(el, "pin");   // or "view": 0 as it enters the screen, 1 as it leaves
```

```css
.my-scene .label { opacity: calc(var(--p) * 2); transform: translateX(calc((1 - var(--p)) * 40vw)); }
```

`Wow.init(root)` wires content added later. `Wow.swap(fn)` runs a DOM change as a morph. `Wow.fly(img, target)` sends any picture to any target.

## Making an effect belong to the brand

The library gives movement, not a look. Before using an effect, decide its form for this brand: what shape the wipe has (a circle, the logo's outline as a `clip-path`, a diagonal that matches the brand's slant), what the deck cards are, what the loader counts in, what the cursor says. Two sites with the same effect must not look alike. The signature scene is designed with the pictures: plan the generation in step 4 around it (the two matching frames for a wipe, the layers for an explode, the turntable clip for a sequence).

A sequence does not have to be a spin. From one generated clip it can be a jacket unzipping, a jar opening, cream spreading, a box unpacking, steam rising. That is where this skill can do what most stores cannot.

## Limits you must keep

- **The wheel scrolls the page.** Pinning is fine; changing scroll direction or speed, or trapping the visitor, is not. Keep pinned scenes below the first screen or make them the first screen and nothing else, keep text out of them, keep navigation visible. Usability testing found scroll-hijacked pages disorienting, more so on phones.
- **Short and once.** Entrance effects last 100 to 400 ms and play once.
- **The first screen loads as a picture.** A loader must never hide content for longer than it takes to load; this one caps at 1.6 seconds and is skipped under reduced motion. Prefer none.
- **Weight.** A sequence is the heaviest thing on the page: 40 to 90 frames, each under about 60 KB, at most 1,000 px on the long side, loaded only when the scene is near. One sequence per page.
- **Only transform, opacity and clip-path move.** Do not animate size or position properties; pinned scenes reserve their height so nothing jumps.
- **Morph** needs the same picture on both pages and a unique name per page; browsers without cross-page transitions simply navigate.
- **Motion that runs by itself for more than five seconds** (marquee) needs to stop on hover or have a pause control when it carries information.
- Navigation stays visible on desktop. A full-screen menu is for phones and for brands with four links.

## Where this comes from

Patterns and their frequency: award listings and technique write-ups looked at in December 2026 (Awwwards site and element pages for recent e-commerce winners; CSS-Tricks on scroll-scrubbed product sequences). Which patterns are now ordinary is a judgement from those listings. Limits: Nielsen Norman Group on scrolljacking, scroll fades and hidden navigation; web.dev on motion accessibility, animation performance and Core Web Vitals; WCAG 2.2 on animation from interactions and on pause, stop, hide. Browser support was checked the same month: view transitions inside a page work in current Chrome, Edge, Safari and Firefox; across pages in Chrome, Edge and Safari; so the library treats both as progressive. Scroll position is read in script rather than with CSS scroll timelines so that older Safari and Firefox behave the same.

Checked in a browser at 1440 and 375 wide: all thirty effects run without script errors; touch and reduced-motion fallbacks apply. Not measured: frame rate on a low-end phone.

@@@ END @@@

@@@ FILE: assets/components/components.css @@@
/* Structure only. Every colour, radius and font comes from the brand tokens you define on :root:
   --ink, --paper, --accent, --accent-ink, --line, --radius, --font. Give each site its own look on top of this. */

.spin { position: relative; aspect-ratio: 1; cursor: grab; touch-action: pan-y; user-select: none; outline-offset: 4px; }
.spin.is-dragging { cursor: grabbing; }
.spin img { width: 100%; height: 100%; object-fit: contain; display: block; pointer-events: none; }

[data-compare] { position: relative; overflow: hidden; }
[data-compare] img { display: block; width: 100%; height: 100%; object-fit: cover; }
[data-compare] img + img { position: absolute; inset: 0; }
[data-compare] input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: ew-resize; }
[data-compare]::after { content: ""; position: absolute; top: 0; bottom: 0; left: var(--at, 50%); width: 2px; background: var(--paper, #fff); pointer-events: none; }
[data-compare]:focus-within { outline: 2px solid var(--accent, #000); outline-offset: 2px; }

[data-mixer] [data-pick][aria-pressed="true"] { outline: 2px solid var(--ink, #000); outline-offset: 2px; }

[data-hotspots] { position: relative; margin: 0; }
[data-hotspots] > img { display: block; width: 100%; }
[data-spot] { position: absolute; transform: translate(-50%, -50%); width: 32px; height: 32px; border-radius: 50%; border: 0;
  background: var(--accent, #000); color: var(--accent-ink, #fff); font: inherit; cursor: pointer; }
[data-spot] + * { position: absolute; transform: translate(-50%, 24px); max-width: 240px; margin: 0; padding: 10px 12px; z-index: 2;
  background: var(--paper, #fff); color: var(--ink, #000); border: 1px solid var(--line, #0002); border-radius: var(--radius, 8px); }

.has-reveal [data-reveal] { opacity: 0; transform: translateY(16px); transition: opacity .5s ease, transform .5s ease; }
.has-reveal [data-reveal].is-in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .has-reveal [data-reveal] { opacity: 1; transform: none; transition: none; } }

[data-bag] { position: fixed; top: 0; right: 0; bottom: 0; width: min(420px, 100vw); overflow: auto; z-index: 50; padding: 20px;
  background: var(--paper, #fff); color: var(--ink, #000); border-left: 1px solid var(--line, #0002); }
.bag-head, .bag-line, .bag-item { display: flex; justify-content: space-between; gap: 12px; align-items: center; }
.bag-item { align-items: flex-start; justify-content: flex-start; padding: 12px 0; border-bottom: 1px solid var(--line, #0002); }
.bag-item img { width: 72px; height: 90px; object-fit: contain; }
.bag-info { display: grid; gap: 4px; }
.bag-qty { display: flex; gap: 10px; align-items: center; }
.bag-sum { padding: 16px 0; display: grid; gap: 6px; }
.bag-code { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; padding-bottom: 16px; }
.bag-code input { flex: 1 1 140px; min-width: 0; padding: 10px; font: inherit; }
.bag-code-msg { flex-basis: 100%; font-size: .9em; }
.bag-total { font-weight: 700; }
.bag-go { width: 100%; }

dialog[data-offer] { border: 0; padding: 0; max-width: min(520px, 92vw); border-radius: var(--radius, 8px); background: var(--paper, #fff); color: var(--ink, #000); }
dialog[data-offer]::backdrop { background: #0008; }

.quiz-options { display: grid; gap: 8px; }

@@@ END @@@

@@@ FILE: assets/components/interact.js @@@
/* Small interactions, each switched on by a data attribute. No dependencies.

   Before / after:   <div data-compare><img src="after.webp" alt="After"><img src="before.webp" alt="Before"></div>
   Mixer (build a set, an outfit, a routine, a bundle):
     <section data-mixer>
       <div data-slot="Top"><button data-pick='{"id":"tee","name":"Tee","price":48,"img":"p/tee.webp"}'>Tee</button> ...</div>
       <div data-slot="Bottom"> ... <button data-pick="none">Skip</button></div>   (data-pick="none" leaves a slot empty)
       <output data-mixer-total></output> <button data-mixer-remix>Remix</button> <button data-mixer-add>Add all to bag</button>
     </section>
   Quiz:             Interact.quiz(el, { questions: [{ q, options: [{ label, tags: ["dry"] }] }], results: [{ tags: ["dry"], title, text, url }] })
   Hotspots:         <figure data-hotspots><img ...><button data-spot data-x="40" data-y="30" aria-expanded="false">+</button><p hidden>Text</p> ...</figure>
                     (data-x / data-y are percentages; an inline style="left:40%;top:30%" works too where the page allows inline styles)
   Sizes in a mixer: buttons with data-size="M" inside a slot set the size of that slot's item.
   Reveal on scroll: any element with data-reveal gets the class "is-in" when it enters the screen. */
(function () {
  "use strict";
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function parse(s) { try { return JSON.parse(s); } catch (e) { return null; } }

  function compare(box) {
    var imgs = box.querySelectorAll("img");
    if (imgs.length < 2 || box.querySelector("input")) return;
    var top = imgs[1], range = document.createElement("input");
    range.type = "range"; range.min = "0"; range.max = "100"; range.value = "50";
    range.setAttribute("aria-label", "Show more of before or after");
    function set() { top.style.clipPath = "inset(0 " + (100 - range.value) + "% 0 0)"; box.style.setProperty("--at", range.value + "%"); }
    range.addEventListener("input", set);
    box.appendChild(range); set();
  }

  function mixer(root) {
    var slots = $$("[data-slot]", root), chosen = {};
    var out = root.querySelector("[data-mixer-total]");
    function pick(slot, btn) {
      var raw = btn.getAttribute("data-pick"), item = raw === "none" ? null : parse(raw);
      if (!item && raw !== "none") return;
      $$("[data-pick]", slot).forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      if (item && slot.getAttribute("data-chosen-size")) item.variant = slot.getAttribute("data-chosen-size");
      if (item) chosen[slot.getAttribute("data-slot")] = item; else delete chosen[slot.getAttribute("data-slot")];
      var stage = slot.querySelector("[data-slot-img]");
      if (stage) { stage.hidden = !item || !item.img; if (item && item.img) { stage.src = item.img; stage.alt = item.name || ""; } }
      total();
    }
    function total() {
      var sum = 0, k;
      for (k in chosen) sum += Number(chosen[k].price) || 0;
      if (out) out.textContent = (root.getAttribute("data-currency") || "$") + sum.toFixed(2);
      root.dispatchEvent(new CustomEvent("mixer:change", { detail: { items: chosen, total: sum } }));
    }
    slots.forEach(function (slot) {
      slot.addEventListener("click", function (e) {
        var b = e.target.closest("[data-pick]"), sz = e.target.closest("[data-size]"), name = slot.getAttribute("data-slot");
        if (b) pick(slot, b);
        else if (sz) {
          $$("[data-size]", slot).forEach(function (x) { x.setAttribute("aria-pressed", x === sz ? "true" : "false"); });
          slot.setAttribute("data-chosen-size", sz.getAttribute("data-size"));
          if (chosen[name]) { chosen[name].variant = sz.getAttribute("data-size"); total(); }
        }
      });
      var first = slot.querySelector('[data-pick][aria-pressed="true"]') || slot.querySelector("[data-pick]");
      if (first) pick(slot, first);
    });
    var remix = root.querySelector("[data-mixer-remix]");
    if (remix) remix.addEventListener("click", function () {
      slots.forEach(function (slot) {
        var opts = $$("[data-pick]", slot);
        if (opts.length) pick(slot, opts[Math.floor(Math.random() * opts.length)]);
      });
    });
    var add = root.querySelector("[data-mixer-add]");
    if (add) add.addEventListener("click", function () {
      if (!window.Store) return;
      for (var k in chosen) window.Store.add(chosen[k]);
      window.Store.openBag();
    });
    return { chosen: function () { return chosen; } };
  }

  function quiz(root, data) {
    var step = 0, score = {};
    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
    function done() {
      var best = null, bestN = -1;
      data.results.forEach(function (r) {
        var n = (r.tags || []).reduce(function (a, t) { return a + (score[t] || 0); }, 0);
        if (n > bestN) { bestN = n; best = r; }
      });
      root.textContent = "";
      root.appendChild(el("h3", "quiz-title", best.title));
      root.appendChild(el("p", "quiz-text", best.text));
      if (best.url) { var a = el("a", "btn", best.cta || "See it"); a.href = best.url; root.appendChild(a); }
      var again = el("button", "quiz-again", "Start again"); again.type = "button";
      again.addEventListener("click", function () { step = 0; score = {}; draw(); });
      root.appendChild(again);
      root.dispatchEvent(new CustomEvent("quiz:done", { detail: best }));
    }
    function draw() {
      var q = data.questions[step];
      root.textContent = "";
      root.appendChild(el("p", "quiz-step", (step + 1) + " / " + data.questions.length));
      root.appendChild(el("h3", "quiz-q", q.q));
      var list = el("div", "quiz-options");
      q.options.forEach(function (o) {
        var b = el("button", "quiz-option", o.label); b.type = "button";
        b.addEventListener("click", function () {
          (o.tags || []).forEach(function (t) { score[t] = (score[t] || 0) + 1; });
          step += 1;
          if (step < data.questions.length) draw(); else done();
        });
        list.appendChild(b);
      });
      root.appendChild(list);
    }
    draw();
  }

  function hotspots(fig) {
    $$("[data-spot]", fig).forEach(function (btn) {
      if (btn.dataset.x) btn.style.left = btn.dataset.x + "%";
      if (btn.dataset.y) btn.style.top = btn.dataset.y + "%";
      var note = btn.nextElementSibling;
      btn.addEventListener("click", function () {
        var open = btn.getAttribute("aria-expanded") === "true";
        $$("[data-spot]", fig).forEach(function (b) {
          b.setAttribute("aria-expanded", "false");
          if (b.nextElementSibling) b.nextElementSibling.hidden = true;
        });
        if (!open && note) {
          btn.setAttribute("aria-expanded", "true");
          note.hidden = false;
          note.style.left = btn.style.left; note.style.top = btn.style.top;
        }
      });
    });
  }

  function reveal() {
    var els = $$("[data-reveal]:not(.is-in)");
    if (reduced || !("IntersectionObserver" in window)) return els.forEach(function (e) { e.classList.add("is-in"); });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -10% 0px" });
    els.forEach(function (e) { io.observe(e); });
  }

  function init(root) {
    $$("[data-compare]", root).forEach(compare);
    $$("[data-mixer]", root).forEach(function (m) { if (!m.mixerOn) { m.mixerOn = true; (window.Interact.mixers = window.Interact.mixers || []).push(mixer(m)); } });
    $$("[data-hotspots]", root).forEach(function (h) { if (!h.spotsOn) { h.spotsOn = true; hotspots(h); } });
    reveal();
  }
  document.documentElement.classList.add("has-reveal");
  window.Interact = { compare: compare, mixer: mixer, quiz: quiz, hotspots: hotspots, reveal: reveal, init: init };
  document.addEventListener("DOMContentLoaded", function () { init(document); });
})();

@@@ END @@@

@@@ FILE: assets/components/spin360.js @@@
/* Drag-to-rotate 360 viewer. No dependencies.
   <div class="spin" data-spin="assets/spin/hoodie/{i}.webp" data-frames="60" data-pad="2" aria-label="Hoodie, 360 view">
     <img src="assets/spin/hoodie/00.webp" alt="">
   </div>
   Frames are numbered from 0. It moves only when the visitor moves it. */
(function () {
  "use strict";
  function pad(n, w) { n = String(n); while (n.length < w) n = "0" + n; return n; }

  function Spin(el) {
    var n = parseInt(el.dataset.frames, 10) || 0;
    var pattern = el.dataset.spin || "";
    var w = parseInt(el.dataset.pad, 10) || 2;
    var img = el.querySelector("img");
    if (!n || !pattern || !img) return null;

    var frames = new Array(n), ready = new Array(n), cur = 0, pos = 0, vel = 0, raf = 0, drag = null;
    var pxPerTurn = function () { return Math.max(240, el.clientWidth * 1.4); };
    ready[0] = true; frames[0] = img.src;

    function url(i) { return pattern.replace("{i}", pad(i, w)); }
    function nearest(i) {
      for (var d = 0; d < n; d++) {
        var a = (i + d) % n, b = (i - d + n * 2) % n;
        if (ready[a]) return a;
        if (ready[b]) return b;
      }
      return 0;
    }
    function show() {
      var i = nearest(((Math.round(pos) % n) + n) % n);
      if (i !== cur) { cur = i; img.src = frames[i]; }
      el.setAttribute("aria-valuenow", String(Math.round((cur / n) * 360)));
    }
    function load(step) {
      for (var i = 0; i < n; i += step) {
        if (frames[i]) continue;
        (function (k) {
          var im = new Image();
          im.decoding = "async";
          im.onload = function () { ready[k] = true; el.classList.add("is-ready"); };
          frames[k] = url(k);
          im.src = frames[k];
        })(i);
      }
    }
    function start() { [8, 4, 2, 1].forEach(function (s, k) { setTimeout(function () { load(s); }, k * 250); }); }

    function tick() {
      raf = 0;
      if (drag) return;
      pos += vel; vel *= 0.93;
      show();
      if (Math.abs(vel) > 0.02) raf = requestAnimationFrame(tick);
    }
    el.addEventListener("pointerdown", function (e) {
      drag = { x: e.clientX, pos: pos, last: e.clientX, t: performance.now() };
      vel = 0;
      try { el.setPointerCapture(e.pointerId); } catch (err) {}
      el.classList.add("is-dragging");
    });
    el.addEventListener("pointermove", function (e) {
      if (!drag) return;
      var now = performance.now(), per = n / pxPerTurn();
      pos = drag.pos - (e.clientX - drag.x) * per;
      vel = -(e.clientX - drag.last) * per * Math.min(1, 16 / Math.max(1, now - drag.t));
      drag.last = e.clientX; drag.t = now;
      show();
    });
    function end() {
      if (!drag) return;
      drag = null;
      el.classList.remove("is-dragging");
      if (!raf) raf = requestAnimationFrame(tick);
    }
    el.addEventListener("pointerup", end);
    el.addEventListener("pointercancel", end);
    el.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { pos -= 1; show(); e.preventDefault(); }
      if (e.key === "ArrowRight") { pos += 1; show(); e.preventDefault(); }
    });

    el.tabIndex = 0;
    el.setAttribute("role", "slider");
    el.setAttribute("aria-valuemin", "0");
    el.setAttribute("aria-valuemax", "360");
    el.setAttribute("aria-valuenow", "0");
    img.draggable = false;

    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (en) {
        if (en[0].isIntersecting) { io.disconnect(); start(); }
      }, { rootMargin: "400px" });
      io.observe(el);
    } else start();

    return {
      el: el,
      go: function (i) { pos = i; show(); },
      frame: function () { return cur; },
      loaded: function () { return ready.filter(Boolean).length; }
    };
  }

  window.Spin360 = {
    mount: Spin,
    all: function (root) {
      return Array.prototype.map.call((root || document).querySelectorAll("[data-spin]"), Spin).filter(Boolean);
    }
  };
  document.addEventListener("DOMContentLoaded", function () { window.Spin360.instances = window.Spin360.all(); });
})();

@@@ END @@@

@@@ FILE: assets/components/store.js @@@
/* Bag, one discount code, totals and an offer popup. No dependencies, no network.
   Store.init({ key: "brand", currency: "$", taxRate: 0, shipping: 0,
                promo: { code: "WELCOME10", rate: 0.10 },
                mode: "demo",            // "demo": nothing is charged or sent.  "handoff": onCheckout gets the bag.
                onEmail: null,           // function (email) -> true when YOUR service accepted it
                onCheckout: null });     // function (bag, totals) for mode "handoff"
   Markup hooks:
     <button data-add='{"id":"tee-black","name":"Tee","price":48,"variant":"M","img":"p/tee.webp"}'>Add to bag</button>
     <button data-bag-open>Bag <i data-bag-count>0</i></button>
     <aside data-bag hidden></aside>      (the bag redraws itself on every change and has its own discount code field;
                                          add your own content around it, not inside it)
     <dialog data-offer> ... <form data-offer-form><input type="email" name="email" required> ... </form></dialog>
   All sums come from Store.totals(), so the bag and any checkout view can never disagree. */
(function () {
  "use strict";
  var cfg = { key: "store", currency: "$", taxRate: 0, shipping: 0, promo: null, mode: "demo", onEmail: null, onCheckout: null, offerDelay: 1300,
    note: "",   // a line that always shows at the bottom of the bag, e.g. "Demo store: nothing is charged, nothing ships."
    labels: {} };
  var L = { bag: "Bag", close: "Close", empty: "Your bag is empty.", remove: "Remove", subtotal: "Subtotal", discount: "Discount", shipping: "Shipping",
    taxes: "Taxes", total: "Total", checkout: "Checkout", code: "Discount code", apply: "Apply", applied: "applied", badCode: "Code not recognised.",
    noCode: "Enter a code.", more: "One more", fewer: "One fewer", demo: "This is a demo store. Nothing is charged and nothing ships.",
    badEmail: "Check the address and try again.", codeOn: "Code {code} is on. ", listed: "You are on the list.", notStored: "Demo: your address was not sent or stored." };
  function t(k) { return (cfg.labels && cfg.labels[k]) || L[k]; }
  var items = [], promoOn = false, subs = [];

  function get(k, tab) { try { return (tab ? sessionStorage : localStorage).getItem(cfg.key + "." + k); } catch (e) { return null; } }
  function set(k, v, tab) { try { (tab ? sessionStorage : localStorage).setItem(cfg.key + "." + k, v); } catch (e) {} }
  function money(n) { return cfg.currency + (Math.round(n * 100) / 100).toFixed(2); }
  function keyOf(it) { return it.id + "|" + (it.variant || ""); }
  function clean(it) {
    if (!it || typeof it.id !== "string" || typeof it.price !== "number" || !(it.price >= 0)) return null;
    return {
      id: it.id.slice(0, 80), name: String(it.name || it.id).slice(0, 120), price: it.price,
      variant: String(it.variant || "").slice(0, 40), img: String(it.img || "").slice(0, 300),
      qty: Math.max(1, Math.min(9, Math.floor(it.qty || 1)))
    };
  }
  function load() {
    try {
      var raw = JSON.parse(get("bag") || "[]");
      items = Array.isArray(raw) ? raw.map(clean).filter(Boolean) : [];
    } catch (e) { items = []; }
    promoOn = !!cfg.promo && get("promo") === cfg.promo.code;
  }
  function emit(why) { set("bag", JSON.stringify(items)); render(); subs.forEach(function (fn) { fn(why); }); }

  var Store = (window.Store = {
    init: function (o) { for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) cfg[k] = o[k]; load(); wire(); render(); return Store; },
    on: function (fn) { subs.push(fn); },
    items: function () { return items.slice(); },
    count: function () { return items.reduce(function (a, x) { return a + x.qty; }, 0); },
    add: function (it) {
      it = clean(it); if (!it) return;
      var ex = items.filter(function (x) { return keyOf(x) === keyOf(it); })[0];
      if (ex) ex.qty = Math.min(9, ex.qty + it.qty); else items.push(it);
      emit("add");
    },
    setQty: function (key, q) { items.forEach(function (x) { if (keyOf(x) === key) x.qty = Math.max(1, Math.min(9, q)); }); emit("qty"); },
    remove: function (key) { items = items.filter(function (x) { return keyOf(x) !== key; }); emit("remove"); },
    clear: function () { items = []; emit("clear"); },
    applyCode: function (code) {
      if (!cfg.promo || String(code).trim().toUpperCase() !== cfg.promo.code) return false;
      promoOn = true; set("promo", cfg.promo.code); emit("promo"); return true;
    },
    dropCode: function () { promoOn = false; set("promo", ""); emit("promo"); },
    promoOn: function () { return promoOn; },
    totals: function () {
      var sub = items.reduce(function (a, x) { return a + x.price * x.qty; }, 0);
      var cut = promoOn ? Math.round(sub * cfg.promo.rate * 100) / 100 : 0;
      var ship = items.length ? cfg.shipping : 0;
      var tax = Math.round((sub - cut) * cfg.taxRate * 100) / 100;
      return { sub: sub, cut: cut, ship: ship, tax: tax, total: Math.round((sub - cut + ship + tax) * 100) / 100 };
    },
    money: money,
    openBag: function () { var b = document.querySelector("[data-bag]"); if (b) { b.hidden = false; b.classList.add("is-open"); } },
    closeBag: function () { var b = document.querySelector("[data-bag]"); if (b) { b.classList.remove("is-open"); b.hidden = true; } },
    openOffer: function () { var d = document.querySelector("[data-offer]"); if (d && d.showModal && !d.open) d.showModal(); }
  });

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function row(label, value) { var r = el("div", "bag-line"); r.appendChild(el("span", "", label)); r.appendChild(el("span", "", value)); return r; }

  function render() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-bag-count]"), function (n) { n.textContent = String(Store.count()); });
    var bag = document.querySelector("[data-bag]");
    if (!bag) return;
    bag.textContent = "";
    var head = el("div", "bag-head");
    head.appendChild(el("h3", "", t("bag")));
    var x = el("button", "bag-x", t("close")); x.type = "button"; x.setAttribute("data-bag-close", ""); head.appendChild(x);
    bag.appendChild(head);
    if (!items.length) { bag.appendChild(el("p", "bag-empty", t("empty"))); if (cfg.note) bag.appendChild(el("p", "bag-fixed-note", cfg.note)); return; }
    items.forEach(function (it) {
      var li = el("div", "bag-item");
      if (it.img) { var im = el("img"); im.src = it.img; im.alt = ""; im.loading = "lazy"; li.appendChild(im); }
      var info = el("div", "bag-info");
      info.appendChild(el("strong", "", it.name));
      if (it.variant) info.appendChild(el("span", "", it.variant));
      info.appendChild(el("span", "", money(it.price)));
      var q = el("div", "bag-qty");
      [["−", -1], ["+", 1]].forEach(function (b, i) {
        var btn = el("button", "", b[0]); btn.type = "button"; btn.setAttribute("aria-label", i ? t("more") : t("fewer"));
        btn.addEventListener("click", function () { Store.setQty(keyOf(it), it.qty + b[1]); });
        if (i) q.appendChild(el("i", "", String(it.qty)));
        q.appendChild(btn);
      });
      var rm = el("button", "bag-rm", t("remove")); rm.type = "button";
      rm.addEventListener("click", function () { Store.remove(keyOf(it)); });
      info.appendChild(q); info.appendChild(rm); li.appendChild(info); bag.appendChild(li);
    });
    var tt = Store.totals(), sum = el("div", "bag-sum");
    sum.appendChild(row(t("subtotal"), money(tt.sub)));
    if (tt.cut) sum.appendChild(row(t("discount") + " · " + cfg.promo.code, "−" + money(tt.cut)));
    if (cfg.shipping) sum.appendChild(row(t("shipping"), money(tt.ship)));
    if (cfg.taxRate) sum.appendChild(row(t("taxes"), money(tt.tax)));
    var total = row(t("total"), money(tt.total)); total.className += " bag-total"; sum.appendChild(total);
    bag.appendChild(sum);
    if (cfg.promo) {
      var codeRow = el("form", "bag-code");
      if (promoOn) {
        codeRow.appendChild(el("span", "", cfg.promo.code + " " + t("applied")));
        var off = el("button", "bag-rm", t("remove")); off.type = "button";
        off.addEventListener("click", function () { Store.dropCode(); });
        codeRow.appendChild(off);
      } else {
        var inp = el("input"); inp.name = "code"; inp.placeholder = t("code"); inp.setAttribute("aria-label", t("code"));
        inp.autocomplete = "off"; inp.maxLength = 24;
        var ap = el("button", "", t("apply")); ap.type = "submit";
        var cm = el("span", "bag-code-msg"); cm.setAttribute("role", "status");
        codeRow.appendChild(inp); codeRow.appendChild(ap); codeRow.appendChild(cm);
        codeRow.addEventListener("submit", function (e) {
          e.preventDefault();
          if (!Store.applyCode(inp.value)) cm.textContent = inp.value.trim() ? t("badCode") : t("noCode");
        });
      }
      bag.appendChild(codeRow);
    }
    var go = el("button", "btn bag-go", t("checkout")); go.type = "button";
    go.addEventListener("click", function () {
      if (cfg.mode === "handoff" && typeof cfg.onCheckout === "function") return cfg.onCheckout(Store.items(), Store.totals());
      var note = bag.querySelector(".bag-note") || bag.appendChild(el("p", "bag-note"));
      note.textContent = t("demo");
    });
    bag.appendChild(go);
    if (cfg.note) bag.appendChild(el("p", "bag-fixed-note", cfg.note));
  }

  var wired = false;
  function wire() {
    if (wired) return; wired = true;
    document.addEventListener("click", function (e) {
      var t = e.target.closest ? e.target.closest("[data-add],[data-bag-open],[data-bag-close],[data-offer-open],[data-offer-close]") : null;
      if (!t) return;
      if (t.hasAttribute("data-add")) {
        try { Store.add(JSON.parse(t.getAttribute("data-add"))); Store.openBag(); } catch (err) {}
      } else if (t.hasAttribute("data-bag-open")) Store.openBag();
      else if (t.hasAttribute("data-bag-close")) Store.closeBag();
      else if (t.hasAttribute("data-offer-open")) Store.openOffer();
      else if (t.hasAttribute("data-offer-close")) { var d = t.closest("dialog"); if (d) d.close(); set("offer", "1", true); }
    });
    document.addEventListener("submit", function (e) {
      var f = e.target;
      if (!f.matches || !f.matches("[data-offer-form]")) return;
      e.preventDefault();
      var input = f.querySelector('input[type="email"]'), v = input ? input.value.trim() : "";
      var msg = f.querySelector("[data-offer-msg]") || f.appendChild(el("p", "offer-msg"));
      msg.setAttribute("data-offer-msg", "");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { msg.textContent = t("badEmail"); return; }
      var kept = typeof cfg.onEmail === "function" ? cfg.onEmail(v) === true : false;
      if (cfg.promo) Store.applyCode(cfg.promo.code);
      msg.textContent = (cfg.promo ? t("codeOn").replace("{code}", cfg.promo.code) : "") + (kept ? t("listed") : t("notStored"));
      set("offer", "1", true);
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") Store.closeBag(); });
    var d = document.querySelector("[data-offer][data-auto]");
    if (d && !get("offer", true) && !promoOn) setTimeout(function () { if (!document.querySelector("dialog[open]")) Store.openOffer(); }, cfg.offerDelay);
  }
})();

@@@ END @@@

@@@ FILE: assets/type/type.css @@@
/* Type system. Fluid sizes between a 360 px and a 1440 px screen, no breakpoints.
   Text steps grow gently (ratio 1.2 to 1.25); display steps grow hard (1.2 to 1.4), because a
   headline that is only twice the body size is what makes a page look timid.
   Set the families in your own tokens: --display, --text, --mono. Nothing here names a font. */

:root {
  --t-m2: clamp(0.6944rem, 0.6859rem + 0.0379vw, 0.7200rem);
  --t-m1: clamp(0.8333rem, 0.8111rem + 0.0988vw, 0.9000rem);
  --t0: clamp(1.0000rem, 0.9583rem + 0.1852vw, 1.1250rem);
  --t1: clamp(1.2000rem, 1.1312rem + 0.3056vw, 1.4062rem);
  --t2: clamp(1.4400rem, 1.3341rem + 0.4708vw, 1.7578rem);
  --d1: clamp(1.7280rem, 1.2750rem + 2.0133vw, 3.0870rem);  /* 28 to 49 px */
  --d2: clamp(2.0736rem, 1.3242rem + 3.3307vw, 4.3218rem);  /* 33 to 69 px */
  --d3: clamp(2.4883rem, 1.3009rem + 5.2773vw, 6.0505rem);  /* 40 to 97 px */
  --d4: clamp(2.9860rem, 1.1577rem + 8.1255vw, 8.4707rem);  /* 48 to 136 px */
  --d5: clamp(3.5832rem, 0.8246rem + 12.2605vw, 11.8590rem);  /* 57 to 190 px */
  --measure: 62ch;
  --lead-text: 1.5;       /* body line height; 1.4 for a large x-height sans, 1.6 for a small serif */
  --lead-display: 0.96;   /* display line height; 0.86 to 0.92 for all-caps or condensed */
  --track-display: -0.035em;  /* tighten large type; -0.02em for serifs, up to -0.06em for heavy grotesques */
  --track-caps: 0.08em;       /* open up small capitals and labels */
}

html { font-size: 100%; -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { font-family: var(--text, serif); font-size: var(--t0); line-height: var(--lead-text); font-kerning: normal;
  font-optical-sizing: auto; text-rendering: optimizeLegibility; -webkit-font-smoothing: antialiased; hanging-punctuation: first; }

h1, h2, h3, .display { font-family: var(--display, var(--text, serif)); line-height: var(--lead-display); letter-spacing: var(--track-display);
  font-weight: var(--display-weight, 500); text-wrap: balance; margin: 0; }
.d5 { font-size: var(--d5); }  h1, .d4 { font-size: var(--d4); }  h2, .d3 { font-size: var(--d3); }
h3, .d2 { font-size: var(--d2); line-height: 1.05; }  .d1 { font-size: var(--d1); line-height: 1.1; letter-spacing: -0.02em; }

p, li, dd { max-width: var(--measure); text-wrap: pretty; }
.lede { font-size: var(--t2); line-height: 1.35; max-width: 34ch; }
.small { font-size: var(--t-m1); }
.label { font-family: var(--mono, var(--text)); font-size: var(--t-m2); line-height: 1.2; letter-spacing: var(--track-caps); text-transform: uppercase; }
.price, .num, td { font-variant-numeric: tabular-nums lining-nums; }
.caps { text-transform: uppercase; letter-spacing: var(--track-caps); }
em, .italic { font-style: italic; }

/* A headline that is part of the picture: sized by the screen, not by the scale. */
.poster { font-size: clamp(3.5rem, 17vw, 20rem); line-height: 0.82; letter-spacing: -0.05em; text-wrap: nowrap; }

:where(a) { text-decoration-thickness: 0.06em; text-underline-offset: 0.18em; }
::selection { background: var(--ink, #000); color: var(--paper, #fff); }

@@@ END @@@

@@@ FILE: assets/wow/demo.html @@@
<!DOCTYPE html>
<html lang="en" data-wow-loader>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Motion library demo</title>
<link rel="stylesheet" href="wow.css">
<style>
  :root { --paper: #f3efe6; --ink: #151515; --accent: #e4572e; --accent-ink: #fff; --line: #15151522; --radius: 14px; --gap: 24px; --font: system-ui, sans-serif; }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: var(--font); }
  main > section, main > header { padding: 12vh var(--gap); }
  h1, h2 { font-size: clamp(36px, 7vw, 110px); line-height: .95; margin: 0 0 .3em; letter-spacing: -.03em; }
  .note { font-size: 13px; opacity: .6; max-width: 46ch; }
  .card { width: min(70vw, 340px); aspect-ratio: 4 / 5; border-radius: var(--radius); overflow: hidden; background: #0001; }
  .card img, .fill { width: 100%; height: 100%; object-fit: cover; display: block; }
  .big { font-size: clamp(26px, 4.4vw, 64px); line-height: 1.1; max-width: 22ch; }
  .btn { display: inline-block; padding: 16px 26px; border-radius: 99px; background: var(--ink); color: var(--paper); border: 0; font: inherit; cursor: pointer; }
  .rows > a { display: block; padding: 18px 0; border-top: 1px solid var(--line); font-size: clamp(22px, 3.4vw, 48px); color: inherit; text-decoration: none; }
  .panel { padding: 8vh 6vw; border-radius: var(--radius); min-height: 62vh; color: #fff; }
  footer { background: var(--ink); color: var(--paper); padding: 14vh var(--gap); min-height: 60vh; }
  [data-wow="steps"] [data-step] { padding: 0 4vw; }
</style>
</head>
<body>
<p class="note" style="position:fixed;right:12px;top:8px;z-index:60;margin:0">Placeholders. Shows wiring only; never ship this look. <button class="btn" data-bag-open style="padding:6px 12px">Bag</button></p>

<main class="wow-over">
  <header>
    <h1 data-wow="scramble">MOTION LIBRARY</h1>
    <p class="note">22 scramble · 19 loader (the counter you just saw) · 12 cursor label over the cards below</p>
    <a class="btn" data-wow="magnetic" href="#zoom">11 magnetic button</a>
  </header>

  <section class="wow-pin" data-wow="zoom" id="zoom" style="--len:220vh;padding:0">
    <div class="wow-stage"><img src="../components/demo/c.webp" alt=""><h2 class="wow-fade" style="position:relative;color:#fff">5 zoom-through</h2></div>
  </section>

  <section>
    <p class="big" data-wow="words">4 These words light up one by one as the paragraph crosses the screen, so a single sentence can hold a whole screen.</p>
  </section>

  <section class="wow-pin" data-wow="hscroll" style="padding:0">
    <div class="wow-stage"><div class="wow-track">
      <div class="card" data-cursor="Drag"><img src="../components/demo/a.webp" alt=""></div>
      <div class="card" data-cursor="Drag"><img src="../components/demo/b.webp" alt=""></div>
      <div class="card" data-cursor="Drag"><img src="../components/demo/c.webp" alt=""></div>
      <div class="card" data-cursor="Drag"><img src="../components/demo/d.webp" alt=""></div>
      <div class="card" data-cursor="Drag"><img src="../components/demo/a.webp" alt=""></div>
      <div class="card" data-cursor="Drag"><img src="../components/demo/b.webp" alt=""></div>
    </div></div>
  </section>

  <section data-paper="#151515" data-ink="#f3efe6">
    <h2>6 theme change</h2>
    <p class="note">The page takes this section's colours while it is in the middle of the screen.</p>
    <div data-wow="marquee" style="font-size:clamp(40px,9vw,140px);font-weight:700"><span>10 marquee follows the scroll</span><span>·</span></div>
  </section>

  <section data-paper="#f3efe6" data-ink="#151515" data-wow="steps">
    <div class="wow-media"><img src="../components/demo/a.webp" alt=""><img src="../components/demo/b.webp" alt=""><img src="../components/demo/d.webp" alt=""></div>
    <div><article data-step><h2>7 steps</h2><p>First step.</p></article><article data-step><h2>Second</h2><p>The picture changes.</p></article><article data-step><h2>Third</h2><p>And again.</p></article></div>
  </section>

  <section>
    <h2>3 stacking cards</h2>
    <div data-wow="stack">
      <div class="panel" style="background:#c8553d">One</div><div class="panel" style="background:#588b8b">Two</div><div class="panel" style="background:#28536b">Three</div>
    </div>
  </section>

  <section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:var(--gap)">
    <div><h2 style="font-size:28px">8 curtain</h2><div class="card" data-wow="curtain"><img src="../components/demo/b.webp" alt=""></div></div>
    <div><h2 style="font-size:28px">9 parallax</h2><div class="card" data-wow="parallax" style="--depth:-120px"><img src="../components/demo/c.webp" alt=""></div></div>
    <div><h2 style="font-size:28px">13 tilt</h2><div class="card" data-wow="tilt"><img src="../components/demo/d.webp" alt=""></div></div>
    <div><h2 style="font-size:28px">15 spotlight</h2><div class="card" data-wow="spotlight"><img class="fill" src="../components/demo/before.webp" alt=""><img class="wow-top" src="../components/demo/after.webp" alt=""></div></div>
  </section>

  <section>
    <h2>14 peek list</h2>
    <div class="rows" data-wow="peek">
      <a href="#" data-peek="../components/demo/a.webp">First row</a><a href="#" data-peek="../components/demo/b.webp">Second row</a><a href="#" data-peek="../components/demo/c.webp">Third row</a>
    </div>
  </section>

  <section>
    <h2>16 drag strip</h2>
    <div data-wow="drag">
      <div class="card"><img src="../components/demo/a.webp" alt=""></div><div class="card"><img src="../components/demo/b.webp" alt=""></div><div class="card"><img src="../components/demo/c.webp" alt=""></div>
      <div class="card"><img src="../components/demo/d.webp" alt=""></div><div class="card"><img src="../components/demo/a.webp" alt=""></div><div class="card"><img src="../components/demo/b.webp" alt=""></div>
    </div>
  </section>

  <section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:var(--gap);align-items:center">
    <div><h2 style="font-size:28px">17 deck</h2>
      <div data-wow="deck" style="max-width:300px">
        <div class="card" style="width:100%"><img src="../components/demo/a.webp" alt="" draggable="false"></div><div class="card" style="width:100%"><img src="../components/demo/b.webp" alt="" draggable="false"></div>
        <div class="card" style="width:100%"><img src="../components/demo/c.webp" alt="" draggable="false"></div><div class="card" style="width:100%"><img src="../components/demo/d.webp" alt="" draggable="false"></div>
      </div></div>
    <div data-product><h2 style="font-size:28px">21 fly to bag · 18 morph</h2>
      <div class="card" id="morph"><img data-fly-img src="../components/demo/d.webp" alt=""></div>
      <p><button class="btn" data-add='{"id":"x","name":"X","price":10}'>Add to bag</button> <button class="btn" id="swap">Swap with a morph</button></p></div>
  </section>

  <section class="wow-pin" data-wow="wipe" data-shape="circle" style="--len:220vh;padding:0">
    <div class="wow-stage"><img src="../components/demo/a.webp" alt=""><img src="../components/demo/c.webp" alt=""><h2 style="height:auto;inset:auto auto 8vh var(--gap);color:#fff">23 wipe</h2></div>
  </section>

  <section class="wow-pin" data-wow="explode" style="--len:240vh;padding:0">
    <div class="wow-stage">
      <h2 style="position:absolute;left:var(--gap);top:12vh">24 explode</h2>
      <div data-depth="-1" class="panel" style="min-height:0;width:220px;height:70px;background:#c8553d">lid</div>
      <div data-depth="0" class="panel" style="min-height:0;width:220px;height:70px;background:#588b8b">body</div>
      <div data-depth="1" class="panel" style="min-height:0;width:220px;height:70px;background:#28536b">base</div>
    </div>
  </section>

  <section class="wow-pin" data-wow="gather" style="--len:220vh;padding:0">
    <div class="wow-stage"><div class="wow-grid" style="display:grid;grid-template-columns:repeat(3,min(26vw,200px));gap:12px">
      <img class="fill" src="../components/demo/a.webp" alt=""><img class="fill" src="../components/demo/b.webp" alt=""><img class="fill" src="../components/demo/c.webp" alt="">
      <img class="fill" src="../components/demo/d.webp" alt=""><img class="fill" src="../components/demo/a.webp" alt=""><img class="fill" src="../components/demo/b.webp" alt="">
    </div><h2 style="position:absolute;left:var(--gap);top:10vh;font-size:28px">27 gather</h2></div>
  </section>

  <section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:var(--gap)" data-wow="trail" data-images="../components/demo/a.webp,../components/demo/b.webp,../components/demo/c.webp">
    <div><h2 style="font-size:28px">25 pixel</h2><div class="card" data-wow="pixel"><img src="../components/demo/c.webp" alt=""></div></div>
    <div><h2 style="font-size:28px">26 swap</h2><div class="card" data-wow="swap"><img src="../components/demo/a.webp" alt=""><img src="../components/demo/b.webp" alt=""></div></div>
    <div><h2 style="font-size:28px">30 trail · 28 buy bar · 29 menu</h2><p class="note">Move the pointer across this row. Scroll past the button for the bar.</p>
      <button class="btn" data-buy>Buy</button> <button class="btn" data-menu-toggle aria-controls="menu">Menu</button></div>
  </section>

  <section class="wow-pin" data-wow="sequence" data-src="../components/demo/spin/{i}.webp" data-frames="24" style="--len:260vh;padding:0">
    <div class="wow-stage"><img src="../components/demo/spin/00.webp" alt="" style="max-width:520px"><h2 style="position:absolute;left:var(--gap);top:12vh">1 sequence</h2></div>
  </section>
</main>

<footer class="wow-under"><h2>20 footer under the page</h2><p class="note">The page lifts away and the footer is already there.</p></footer>

<div data-wow="buybar" data-watch="[data-buy]"><strong>Placeholder product · $48</strong><button class="btn">Buy</button></div>
<nav class="wow-menu" id="menu" aria-label="Menu"><a href="#zoom">Shop</a><a href="#zoom">Lookbook</a><a href="#zoom">About</a><button class="btn" data-menu-toggle style="justify-self:start;margin-top:4vh;background:var(--paper);color:var(--ink)">Close</button></nav>
<script src="wow.js"></script>
<script>
  document.getElementById("swap").addEventListener("click", function () {
    var img = document.querySelector("#morph img");
    img.style.viewTransitionName = "demo-pic";
    Wow.swap(function () { img.src = img.src.indexOf("d.webp") > -1 ? "../components/demo/a.webp" : "../components/demo/d.webp"; });
  });
</script>
</body>
</html>

@@@ END @@@

@@@ FILE: assets/wow/wow.css @@@
/* Structure for the motion library. Colours, type and radii come from the site's own tokens
   (--paper, --ink, --accent, --line, --radius). Every effect reads --p, a number from 0 to 1 that wow.js
   writes on the element as it crosses the screen. Under reduced motion --p is fixed at 1: the final state. */

@view-transition { navigation: auto; }

.wow-pin { position: relative; height: var(--len, 300vh); }
.wow-stage { position: sticky; top: 0; height: 100vh; height: 100svh; overflow: hidden; display: grid; place-items: center; }
.wow-still .wow-pin { height: auto; }
.wow-still .wow-stage { position: relative; height: auto; min-height: 60vh; }

/* 1 sequence */
[data-wow="sequence"] .wow-stage img { width: 100%; height: 100%; object-fit: contain; }

/* 2 horizontal section */
[data-wow="hscroll"] .wow-stage { place-items: center start; }
.wow-track { display: flex; gap: var(--gap, 24px); padding-inline: var(--gap, 24px); will-change: transform; }
.wow-track > * { flex: 0 0 auto; }
[data-wow="hscroll"].is-native { height: auto; }
[data-wow="hscroll"].is-native .wow-stage { position: relative; height: auto; min-height: 0; overflow: hidden; display: block; place-items: normal; }
[data-wow="hscroll"].is-native .wow-track { width: 100%; max-width: 100%; box-sizing: border-box; overflow-x: auto; scroll-snap-type: x mandatory; transform: none !important; padding-block: 8px; scrollbar-width: none; }
[data-wow="hscroll"].is-native .wow-track > * { scroll-snap-align: center; }

/* 3 stacking cards */
.wow-stack > * { position: sticky; top: calc(var(--stack-top, 12vh) + var(--i, 0) * var(--stack-step, 14px)); }
.wow-still .wow-stack > * { position: relative; top: auto; }

/* 4 words that light up */
[data-wow="words"] .w { opacity: clamp(0.16, calc((var(--p, 1) - 0.15) * 2 * var(--n) - var(--i)), 1); }

/* 5 zoom-through hero */
[data-wow="zoom"] .wow-stage > img, [data-wow="zoom"] .wow-stage > video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;
  clip-path: inset(calc((1 - var(--p, 1)) * 24%) calc((1 - var(--p, 1)) * 30%) round calc((1 - var(--p, 1)) * 32px));
  transform: scale(calc(1.2 - var(--p, 1) * 0.2)); }
[data-wow="zoom"] .wow-fade { opacity: calc(1 - var(--p, 1) * 3); }
@media (max-width: 700px) {
  [data-wow="zoom"] .wow-stage > img, [data-wow="zoom"] .wow-stage > video {
    clip-path: inset(calc((1 - var(--p, 1)) * 26%) calc((1 - var(--p, 1)) * 10%) round calc((1 - var(--p, 1)) * 24px)); }
}

/* 6 theme change between sections */
.wow-theme { transition: background-color .6s ease, color .6s ease; background: var(--paper); color: var(--ink); }

/* 7 pinned picture, scrolling steps */
[data-wow="steps"] { display: grid; grid-template-columns: 1fr 1fr; gap: var(--gap, 24px); align-items: start; }
[data-wow="steps"] .wow-media { position: sticky; top: 10vh; height: 80vh; }
[data-wow="steps"] .wow-media > * { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .5s ease; }
[data-wow="steps"] .wow-media > .is-on { opacity: 1; }
[data-wow="steps"] [data-step] { min-height: 80vh; display: grid; align-content: center; opacity: .35; transition: opacity .4s ease; }
[data-wow="steps"] [data-step].is-on { opacity: 1; }
@media (max-width: 760px) {
  [data-wow="steps"] { grid-template-columns: 1fr; }
  [data-wow="steps"] .wow-media { top: 0; height: 46vh; z-index: 1; }
  [data-wow="steps"] [data-step] { min-height: 60vh; }
}

/* 8 curtain reveal */
[data-wow="curtain"] { clip-path: inset(0 0 100% 0); transition: clip-path 1s cubic-bezier(.2, .8, .2, 1); }
[data-wow="curtain"][data-from="left"] { clip-path: inset(0 100% 0 0); }
[data-wow="curtain"] > img, [data-wow="curtain"] > video { transform: scale(1.18); transition: transform 1.4s cubic-bezier(.2, .8, .2, 1); display: block; width: 100%; }
[data-wow="curtain"].is-in { clip-path: inset(0); }
[data-wow="curtain"].is-in > img, [data-wow="curtain"].is-in > video { transform: none; }

/* 9 parallax */
[data-wow="parallax"] { transform: translate3d(0, calc((var(--p, 0.5) - 0.5) * var(--depth, -90px)), 0); will-change: transform; }

/* 10 marquee */
[data-wow="marquee"] { overflow: hidden; white-space: nowrap; }
[data-wow="marquee"] .wow-run { display: inline-flex; gap: var(--marquee-gap, 2em); padding-right: var(--marquee-gap, 2em); will-change: transform; }

/* 11 magnetic, 13 tilt */
[data-wow="magnetic"] { transition: transform .35s cubic-bezier(.2, .8, .2, 1); }
[data-wow="magnetic"].is-near { transition: transform .08s linear; }
[data-wow="tilt"] { transform: perspective(900px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)); transition: transform .4s ease; transform-style: preserve-3d; }
[data-wow="tilt"].is-near { transition: transform .06s linear; }

/* 12 cursor label */
.wow-cursor { position: fixed; left: 0; top: 0; z-index: 90; pointer-events: none; display: grid; place-items: center; width: 12px; height: 12px; margin: -6px 0 0 -6px;
  border-radius: 50%; background: var(--accent, #000); color: var(--accent-ink, #fff); font-size: 0; opacity: 0;
  transition: width .25s ease, height .25s ease, margin .25s ease, opacity .2s ease, font-size .2s ease; }
.wow-cursor.is-on { opacity: 1; }
.wow-cursor.has-label { width: 84px; height: 84px; margin: -42px 0 0 -42px; font-size: 13px; }

/* 14 list with a picture that follows the pointer */
.wow-peek-img { position: fixed; left: 0; top: 0; z-index: 80; width: min(26vw, 320px); aspect-ratio: 4 / 5; object-fit: cover; pointer-events: none; opacity: 0;
  transition: opacity .25s ease; border-radius: var(--radius, 0); }
.wow-peek-img.is-on { opacity: 1; }
.wow-peek-thumb { width: 64px; height: 80px; object-fit: cover; margin-right: 12px; vertical-align: middle; border-radius: var(--radius, 0); }

/* 15 spotlight */
[data-wow="spotlight"] { position: relative; touch-action: pan-y; }
[data-wow="spotlight"] > .wow-top { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;
  -webkit-mask-image: radial-gradient(circle var(--r, 22vmin) at var(--x, 50%) var(--y, 50%), #000 60%, transparent 100%);
          mask-image: radial-gradient(circle var(--r, 22vmin) at var(--x, 50%) var(--y, 50%), #000 60%, transparent 100%); }

/* 16 drag strip */
[data-wow="drag"] { display: flex; gap: var(--gap, 24px); overflow-x: auto; scroll-snap-type: x proximity; scrollbar-width: none; cursor: grab; }
[data-wow="drag"]::-webkit-scrollbar, .wow-track::-webkit-scrollbar { display: none; }
[data-wow="drag"] > * { flex: 0 0 auto; scroll-snap-align: start; }
[data-wow="drag"].is-dragging { cursor: grabbing; scroll-snap-type: none; }
[data-wow="drag"].is-dragging * { pointer-events: none; }

/* 17 deck */
[data-wow="deck"] { position: relative; aspect-ratio: 4 / 5; touch-action: pan-y; }
[data-wow="deck"] > * { position: absolute; inset: 0; transition: transform .45s cubic-bezier(.2, .8, .2, 1), opacity .3s ease; cursor: grab; user-select: none;
  transform: translate3d(0, calc(var(--d, 0) * 10px), 0) scale(calc(1 - var(--d, 0) * 0.05)) rotate(calc(var(--d, 0) * var(--fan, 1.5deg))); }
[data-wow="deck"] > .is-held { transition: none; cursor: grabbing; }

/* 19 loader */
.wow-loader { position: fixed; inset: 0; z-index: 100; display: grid; place-items: end start; padding: 4vw; background: var(--ink, #000); color: var(--paper, #fff);
  font: 700 clamp(64px, 18vw, 260px) / 1 var(--display, var(--font, sans-serif)); transition: clip-path .9s cubic-bezier(.7, 0, .2, 1); clip-path: inset(0); }
.wow-loader.is-done { clip-path: inset(0 0 100% 0); }

/* 20 footer revealed from under the page */
.wow-over { position: relative; z-index: 1; background: var(--paper, #fff); }
.wow-under { position: sticky; bottom: 0; z-index: 0; }
.wow-under.is-tall { position: relative; }

/* 21 fly to bag */
.wow-fly { position: fixed; z-index: 95; pointer-events: none; object-fit: contain; margin: 0; }

/* 23 wipe: the next scene opens over a pinned one */
[data-wow="wipe"] .wow-stage > * { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
[data-wow="wipe"] .wow-stage > :nth-child(2) { clip-path: inset(calc((1 - var(--p, 1)) * 100%) 0 0 0); }
[data-wow="wipe"][data-shape="circle"] .wow-stage > :nth-child(2) { clip-path: circle(calc(var(--p, 1) * 75%) at 50% 50%); }
.wow-still [data-wow="wipe"] .wow-stage > * { position: relative; }

/* 24 explode: layers of one object drift apart */
[data-wow="explode"] .wow-stage > [data-depth] { position: absolute; transform: translate3d(0, calc(var(--p, 0) * var(--d, 0) * var(--spread, 14vh)), 0); will-change: transform; }
[data-wow="explode"] [data-part] { opacity: clamp(0, calc(var(--p, 1) * 3 - 1), 1); }

/* 25 pixel: a picture resolves out of blocks */
[data-wow="pixel"] { position: relative; }
[data-wow="pixel"] canvas { position: absolute; inset: 0; width: 100%; height: 100%; image-rendering: pixelated; }

/* 26 swap: a second picture on hover; a swipe inside the card on touch */
[data-wow="swap"] { position: relative; overflow: hidden; }
.wow-fine [data-wow="swap"] > img + img { position: absolute; inset: 0; opacity: 0; transition: opacity .35s ease; }
.wow-fine [data-wow="swap"]:hover > img + img, .wow-fine [data-wow="swap"]:focus-within > img + img { opacity: 1; }
.wow-touch [data-wow="swap"] { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
.wow-touch [data-wow="swap"] > img { flex: 0 0 100%; scroll-snap-align: start; }

/* 27 gather: tiles fly from a pile into their grid */
[data-wow="gather"] .wow-stage > .wow-grid > * { transform: translate3d(calc(var(--dx, 0px) * (1 - var(--p, 1))), calc(var(--dy, 0px) * (1 - var(--p, 1))), 0)
  rotate(calc(var(--rot, 0deg) * (1 - var(--p, 1)))) scale(calc(0.7 + var(--p, 1) * 0.3)); will-change: transform; }

/* 28 buy bar that appears when the buy button leaves the screen */
.wow-buybar { position: fixed; left: 0; right: 0; bottom: 0; z-index: 70; transform: translateY(110%); transition: transform .4s cubic-bezier(.2, .8, .2, 1);
  padding: 12px var(--gap, 16px) calc(12px + env(safe-area-inset-bottom)); background: var(--paper, #fff); color: var(--ink, #000); border-top: 1px solid var(--line, #0002);
  display: flex; gap: 12px; align-items: center; justify-content: space-between; }
.wow-buybar.is-on { transform: none; }

/* 29 full-screen menu, links rise one after another */
.wow-menu { position: fixed; inset: 0; z-index: 85; display: grid; align-content: center; padding: 8vw; background: var(--ink, #000); color: var(--paper, #fff);
  clip-path: inset(0 0 100% 0); transition: clip-path .7s cubic-bezier(.7, 0, .2, 1); visibility: hidden; }
.wow-menu.is-open { clip-path: inset(0); visibility: visible; }
.wow-menu a { display: block; overflow: hidden; color: inherit; text-decoration: none; font-size: clamp(36px, 9vw, 120px); line-height: 1.05; }
.wow-menu a > span { display: block; transform: translateY(105%); transition: transform .7s cubic-bezier(.2, .8, .2, 1); transition-delay: calc(var(--i, 0) * 60ms + 150ms); }
.wow-menu.is-open a > span { transform: none; }

/* 30 trail: pictures left behind the pointer */
.wow-trail-img { position: fixed; left: 0; top: 0; z-index: 40; width: min(18vw, 220px); aspect-ratio: 4 / 5; object-fit: cover; pointer-events: none; border-radius: var(--radius, 0); }

@media (prefers-reduced-motion: reduce) {
  .wow-menu, .wow-menu a > span, .wow-buybar { transition: none; }
}

@media (prefers-reduced-motion: reduce) {
  [data-wow="curtain"] { clip-path: none; transition: none; }
  [data-wow="curtain"] > img, [data-wow="curtain"] > video { transform: none; transition: none; }
  [data-wow="parallax"], [data-wow="tilt"], [data-wow="magnetic"] { transform: none; }
  .wow-loader { display: none; }
  @view-transition { navigation: none; }
}

@@@ END @@@

@@@ FILE: assets/wow/wow.js @@@
/* Motion library. No dependencies. Everything is switched on by data-wow="…" and adapts by itself:
   fine pointer or touch, wide or narrow screen, reduced motion. See references/wow-library.md. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var mq = function (q) { return !!(window.matchMedia && window.matchMedia(q).matches); };
  var force = /[?&]wow=(touch|still)/.exec(location.search);
  var still = mq("(prefers-reduced-motion: reduce)") || (force && force[1] === "still");
  var fine = mq("(hover: hover) and (pointer: fine)") && !(force && force[1] === "touch");
  var narrow = function () { return window.innerWidth < 760; };
  if (still) root.classList.add("wow-still");
  root.classList.add(fine ? "wow-fine" : "wow-touch");

  /* progress engine: writes --p (0..1) on tracked elements */
  var items = [], queued = false, lastY = window.scrollY, vel = 0;
  function measure() {
    queued = false;
    var vh = window.innerHeight, y = window.scrollY;
    vel = y - lastY; lastY = y;
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      if (!it.on) continue;
      var r = it.el.getBoundingClientRect(), p;
      if (it.mode === "pin") p = r.height - vh > 1 ? clamp(-r.top / (r.height - vh), 0, 1) : (r.top <= 0 ? 1 : 0);
      else p = clamp((vh - r.top) / (vh + r.height), 0, 1);
      if (Math.abs(p - it.p) > 0.0004) { it.p = p; it.el.style.setProperty("--p", p.toFixed(4)); if (it.fn) it.fn(p, it.el); }
    }
  }
  function queue() { if (!queued) { queued = true; requestAnimationFrame(measure); } }
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { items.forEach(function (it) { if (it.el === e.target) it.on = e.isIntersecting; }); });
    queue();
  }, { rootMargin: "25% 0px 25% 0px" }) : null;
  function track(el, mode, fn) {
    if (still) { el.style.setProperty("--p", "1"); if (fn) fn(1, el); return; }
    var it = { el: el, mode: mode || "view", fn: fn, p: -1, on: !io };
    items.push(it);
    if (io) io.observe(el);
  }
  function seen(el, fn, margin) {
    if (!("IntersectionObserver" in window)) return fn(el);
    var o = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { o.disconnect(); fn(el); } }, { rootMargin: margin || "0px 0px -12% 0px" });
    o.observe(el);
  }
  var fx = {};

  /* 1 sequence: pictures scrubbed by the scroll */
  fx.sequence = function (el) {
    var n = parseInt(el.dataset.frames, 10) || 0, pat = el.dataset.src || "", img = el.querySelector("img");
    if (!n || !pat || !img) return;
    var step = narrow() ? 2 : 1, ok = {}, cur = -1, w = parseInt(el.dataset.pad, 10) || 2;
    function url(i) { var s = String(i); while (s.length < w) s = "0" + s; return pat.replace("{i}", s); }
    function load() { for (var i = 0; i < n; i += step) (function (k) { var im = new Image(); im.onload = function () { ok[k] = 1; }; im.src = url(k); })(i); }
    seen(el, load, "100% 0px 100% 0px");
    track(el, "pin", function (p) {
      var i = Math.round(p * (n - 1)); i -= i % step;
      while (i > 0 && !ok[i]) i -= step;
      if (i !== cur && (ok[i] || i === 0)) { cur = i; img.src = url(i); }
    });
  };

  /* 2 horizontal section: vertical scroll moves a row sideways; a native swipe row on phones */
  fx.hscroll = function (el) {
    var tr = el.querySelector(".wow-track");
    if (!tr) return;
    function fit() {
      var nat = still || !fine || narrow();
      el.classList.toggle("is-native", nat);
      if (nat) { el.style.height = ""; tr.style.transform = ""; return 0; }
      var dist = Math.max(0, tr.scrollWidth - window.innerWidth);
      el.style.height = (dist + window.innerHeight) + "px";
      return dist;
    }
    var dist = fit();
    window.addEventListener("resize", function () { dist = fit(); queue(); });
    track(el, "pin", function (p) { if (!el.classList.contains("is-native")) tr.style.transform = "translate3d(" + (-p * dist).toFixed(1) + "px,0,0)"; });
  };

  /* 3 stacking cards */
  fx.stack = function (el) { el.classList.add("wow-stack"); $$(":scope > *", el).forEach(function (c, i) { c.style.setProperty("--i", i); }); };

  /* 4 words that light up as you scroll */
  fx.words = function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute("aria-label", words.join(" "));
    el.textContent = "";
    words.forEach(function (w, i) {
      var s = doc.createElement("span"); s.className = "w"; s.textContent = w; s.style.setProperty("--i", i); s.setAttribute("aria-hidden", "true");
      el.appendChild(s); el.appendChild(doc.createTextNode(" "));
    });
    el.style.setProperty("--n", words.length);
    track(el, "view");
  };

  fx.zoom = function (el) { track(el, "pin"); };
  fx.parallax = function (el) { track(el, "view"); };

  /* 6 theme: the page takes the colours of the section in the middle of the screen */
  function themes() {
    var secs = $$("[data-paper],[data-ink]");
    if (!secs.length || !("IntersectionObserver" in window)) return;
    doc.body.classList.add("wow-theme");
    var o = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        ["paper", "ink", "accent"].forEach(function (k) { if (e.target.dataset[k]) root.style.setProperty("--" + k, e.target.dataset[k]); });
      });
    }, { rootMargin: "-50% 0px -50% 0px" });
    secs.forEach(function (s) { o.observe(s); });
  }

  /* 7 steps: a pinned picture changes as the text steps pass */
  fx.steps = function (el) {
    var media = $$(".wow-media > *", el), steps = $$("[data-step]", el);
    function on(i) { media.forEach(function (m, k) { m.classList.toggle("is-on", k === i); }); steps.forEach(function (s, k) { s.classList.toggle("is-on", k === i); }); }
    on(0);
    if (!("IntersectionObserver" in window)) return;
    var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) on(steps.indexOf(e.target)); }); }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach(function (s) { o.observe(s); });
  };

  fx.curtain = function (el) { if (still) return el.classList.add("is-in"); seen(el, function () { el.classList.add("is-in"); }); };

  /* 10 marquee that speeds up with the scroll */
  fx.marquee = function (el) {
    var run = doc.createElement("span"); run.className = "wow-run";
    while (el.firstChild) run.appendChild(el.firstChild);
    el.appendChild(run);
    if (still) return;
    var copy = run.cloneNode(true); copy.setAttribute("aria-hidden", "true"); el.appendChild(copy);
    var x = 0, base = parseFloat(el.dataset.speed) || 0.6, dir = el.dataset.dir === "right" ? 1 : -1, boost = 0, visible = true;
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(el);
    (function loop() {
      if (visible) {
        boost += (Math.min(40, Math.abs(vel)) * 0.12 - boost) * 0.1;
        var wdt = run.offsetWidth || 1;
        x += dir * (base + boost);
        if (x <= -wdt) x += wdt; if (x > 0) x -= wdt;
        run.style.transform = copy.style.transform = "translate3d(" + x.toFixed(1) + "px,0,0)";
      }
      vel *= 0.9;
      requestAnimationFrame(loop);
    })();
  };

  /* 11 magnetic, 13 tilt: fine pointers only */
  function near(el, onMove, onLeave) {
    if (!fine || still) return;
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      el.classList.add("is-near");
      onMove((e.clientX - r.left) / r.width - 0.5, (e.clientY - r.top) / r.height - 0.5, r);
    });
    el.addEventListener("pointerleave", function () { el.classList.remove("is-near"); onLeave(); });
  }
  fx.magnetic = function (el) {
    var k = parseFloat(el.dataset.pull) || 0.35;
    near(el, function (x, y, r) { el.style.transform = "translate3d(" + (x * r.width * k).toFixed(1) + "px," + (y * r.height * k).toFixed(1) + "px,0)"; },
      function () { el.style.transform = ""; });
  };
  fx.tilt = function (el) {
    var max = parseFloat(el.dataset.max) || 8;
    near(el, function (x, y) { el.style.setProperty("--ry", (x * max * 2).toFixed(2) + "deg"); el.style.setProperty("--rx", (-y * max * 2).toFixed(2) + "deg"); },
      function () { el.style.setProperty("--ry", "0deg"); el.style.setProperty("--rx", "0deg"); });
  };

  /* 12 cursor with a label over [data-cursor] */
  function cursor() {
    if (!fine || still || !doc.querySelector("[data-cursor]")) return;
    var c = doc.createElement("div"); c.className = "wow-cursor"; c.setAttribute("aria-hidden", "true"); doc.body.appendChild(c);
    var x = 0, y = 0, tx = 0, ty = 0, running = false;
    function loop() { x += (tx - x) * 0.22; y += (ty - y) * 0.22; c.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)";
      if (Math.abs(tx - x) + Math.abs(ty - y) > 0.3) requestAnimationFrame(loop); else running = false; }
    doc.addEventListener("pointermove", function (e) {
      if (e.pointerType && e.pointerType !== "mouse") return;
      tx = e.clientX; ty = e.clientY; c.classList.add("is-on");
      var t = e.target.closest ? e.target.closest("[data-cursor]") : null;
      c.classList.toggle("has-label", !!t); c.textContent = t ? t.getAttribute("data-cursor") : "";
      if (!running) { running = true; requestAnimationFrame(loop); }
    });
    doc.addEventListener("pointerleave", function () { c.classList.remove("is-on"); });
  }

  /* 14 peek: a picture follows the pointer over a list; thumbnails on touch */
  fx.peek = function (el) {
    var rows = $$("[data-peek]", el);
    if (!fine || still) {
      return rows.forEach(function (r) { var t = doc.createElement("img"); t.className = "wow-peek-thumb"; t.alt = ""; t.loading = "lazy"; t.src = r.dataset.peek; r.insertBefore(t, r.firstChild); });
    }
    var img = doc.createElement("img"); img.className = "wow-peek-img"; img.alt = ""; doc.body.appendChild(img);
    var x = 0, y = 0, tx = 0, ty = 0, on = false;
    (function loop() { if (on) { x += (tx - x) * 0.16; y += (ty - y) * 0.16; img.style.transform = "translate3d(" + (x + 24).toFixed(1) + "px," + (y - 120).toFixed(1) + "px,0) rotate(" + ((tx - x) * 0.04).toFixed(2) + "deg)"; } requestAnimationFrame(loop); })();
    rows.forEach(function (r) {
      r.addEventListener("pointerenter", function () { img.src = r.dataset.peek; img.classList.add("is-on"); on = true; });
      r.addEventListener("pointermove", function (e) { tx = e.clientX; ty = e.clientY; });
    });
    el.addEventListener("pointerleave", function () { img.classList.remove("is-on"); on = false; });
  };

  /* 15 spotlight: a second picture shows through a circle under the pointer or finger */
  fx.spotlight = function (el) {
    function at(e) { var r = el.getBoundingClientRect(); el.style.setProperty("--x", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%"); el.style.setProperty("--y", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%"); }
    el.addEventListener("pointermove", at); el.addEventListener("pointerdown", at);
  };

  /* 16 drag strip: native swipe on touch, grab-and-throw with a mouse */
  fx.drag = function (el) {
    var d = null, v = 0, raf = 0, moved = 0;
    function glide() { el.scrollLeft -= v; v *= 0.94; if (Math.abs(v) > 0.4) raf = requestAnimationFrame(glide); else el.classList.remove("is-dragging"); }
    el.addEventListener("pointerdown", function (e) { if (e.pointerType !== "mouse") return; cancelAnimationFrame(raf); d = { x: e.clientX, left: el.scrollLeft, last: e.clientX }; moved = 0; v = 0; });
    window.addEventListener("pointermove", function (e) {
      if (!d) return;
      moved += Math.abs(e.clientX - d.last);
      if (moved > 4) el.classList.add("is-dragging");
      v = e.clientX - d.last; d.last = e.clientX;
      el.scrollLeft = d.left - (e.clientX - d.x);
    });
    window.addEventListener("pointerup", function () { if (!d) return; d = null; if (still) return el.classList.remove("is-dragging"); raf = requestAnimationFrame(glide); });
    el.addEventListener("click", function (e) { if (moved > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
  };

  /* 17 deck: flick the top card away to see the next */
  fx.deck = function (el) {
    var cards = $$(":scope > *", el), h = null;
    function lay() { cards.forEach(function (c, i) { c.style.setProperty("--d", i); c.style.zIndex = String(cards.length - i); c.style.opacity = i > 3 ? "0" : "1"; c.style.transform = ""; }); }
    function next() {
      var top = cards.shift(); cards.push(top); lay();
      el.dispatchEvent(new CustomEvent("deck:change", { detail: { top: cards[0] } }));
    }
    lay();
    el.addEventListener("pointerdown", function (e) { if (e.target.closest("a,button")) return; h = { x: e.clientX, y: e.clientY, c: cards[0], dx: 0 }; h.c.classList.add("is-held"); try { el.setPointerCapture(e.pointerId); } catch (err) {} });
    el.addEventListener("pointermove", function (e) {
      if (!h) return;
      h.dx = e.clientX - h.x;
      h.c.style.transform = "translate3d(" + h.dx + "px," + ((e.clientY - h.y) * 0.3).toFixed(1) + "px,0) rotate(" + (h.dx * 0.05).toFixed(2) + "deg)";
    });
    function up() {
      if (!h) return;
      var c = h.c, dx = h.dx; h = null; c.classList.remove("is-held");
      if (Math.abs(dx) > el.clientWidth * 0.28) { c.style.transform = "translate3d(" + (dx > 0 ? 130 : -130) + "%,0,0) rotate(" + (dx > 0 ? 18 : -18) + "deg)"; setTimeout(next, still ? 0 : 220); }
      else c.style.transform = "";
    }
    el.addEventListener("pointerup", up); el.addEventListener("pointercancel", up);
    el.tabIndex = 0;
    el.addEventListener("keydown", function (e) { if (e.key === "ArrowRight" || e.key === "ArrowLeft") { next(); e.preventDefault(); } });
    el.wowNext = next;
  };

  /* 18 morph: view transitions. Wow.swap(fn) for changes inside a page; links with data-vt carry their picture to the next page */
  function swap(fn) { if (still || !doc.startViewTransition) { fn(); return null; } return doc.startViewTransition(fn); }
  function vtLinks() {
    doc.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[data-vt]") : null;
      if (!a) return;
      $$("[style*='view-transition-name']").forEach(function (n) { if (n.dataset.vtAuto) n.style.viewTransitionName = ""; });
      var pic = a.querySelector("img,video") || a;
      pic.dataset.vtAuto = "1"; pic.style.viewTransitionName = a.dataset.vt || "wow-hero";
    }, true);
  }

  /* 19 loader: only when <html data-wow-loader>. Never longer than 1.6 s. */
  function loader() {
    if (still || !root.hasAttribute("data-wow-loader")) return;
    var l = doc.createElement("div"); l.className = "wow-loader"; l.setAttribute("aria-hidden", "true"); l.textContent = "0";
    doc.body.appendChild(l);
    var t0 = performance.now(), loaded = doc.readyState === "complete", done = false;
    window.addEventListener("load", function () { loaded = true; });
    (function tick(now) {
      var t = now - t0, n = Math.min(100, Math.round(t / (loaded ? 6 : 16)));
      if (t > 1600) n = 100;
      l.textContent = String(n);
      if (n < 100) return requestAnimationFrame(tick);
      if (done) return; done = true;
      l.classList.add("is-done"); root.classList.add("wow-ready");
      setTimeout(function () { l.remove(); }, 1000);
    })(t0);
  }

  /* 20 footer under the page */
  function under() {
    $$(".wow-under").forEach(function (f) {
      function fit() { f.classList.toggle("is-tall", f.offsetHeight > window.innerHeight * 0.9); }
      fit(); window.addEventListener("resize", fit);
    });
  }

  /* 21 fly: the picture travels to the bag */
  function fly(img, target) {
    if (still || !img || !target || !img.animate) return;
    var a = img.getBoundingClientRect(), b = target.getBoundingClientRect(), c = img.cloneNode(true);
    c.className = "wow-fly"; c.removeAttribute("id");
    c.style.cssText = "left:" + a.left + "px;top:" + a.top + "px;width:" + a.width + "px;height:" + a.height + "px";
    doc.body.appendChild(c);
    var dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
    c.animate([{ transform: "none", opacity: 1 }, { transform: "translate(" + dx * 0.5 + "px," + (dy * 0.5 - 60) + "px) scale(.5)", opacity: 1, offset: 0.55 },
      { transform: "translate(" + dx + "px," + dy + "px) scale(.08)", opacity: 0.2 }], { duration: 700, easing: "cubic-bezier(.4,0,.2,1)" }).onfinish = function () { c.remove(); };
  }
  function flyAuto() {
    doc.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-add]") : null;
      if (!b) return;
      var scope = b.closest("[data-product]") || b.parentElement;
      fly(scope && (scope.querySelector("[data-fly-img]") || scope.querySelector("img")), doc.querySelector("[data-bag-open]"));
    });
  }

  /* 22 scramble: letters settle into the text */
  fx.scramble = function (el) {
    var text = el.textContent, pool = "ABCDEFGHJKLMNPRSTUVXYZ0123456789", busy = false;
    el.setAttribute("aria-label", text);
    function play() {
      if (still || busy) return; busy = true;
      var f = 0, total = text.length + 12;
      (function tick() {
        var out = "";
        for (var i = 0; i < text.length; i++) out += text[i] === " " || i < f - 6 ? text[i] : pool[(Math.random() * pool.length) | 0];
        el.textContent = out;
        if (++f <= total) setTimeout(tick, 28); else { el.textContent = text; busy = false; }
      })();
    }
    seen(el, play);
    if (fine) el.addEventListener("pointerenter", play);
  };

  /* 23 wipe, 24 explode */
  fx.wipe = function (el) { track(el, "pin"); };
  fx.explode = function (el) {
    $$("[data-depth]", el).forEach(function (l) { l.style.setProperty("--d", l.dataset.depth); });
    track(el, "pin");
  };

  /* 25 pixel: the picture resolves out of large blocks when it enters the screen */
  fx.pixel = function (el) {
    var img = el.querySelector("img");
    if (!img || still) return;
    var c = doc.createElement("canvas"), ctx = c.getContext("2d");
    function draw(size) {
      var w = Math.max(1, Math.round(c.width / size)), h = Math.max(1, Math.round(c.height / size));
      ctx.imageSmoothingEnabled = false;
      ctx.drawImage(img, 0, 0, w, h); ctx.drawImage(c, 0, 0, w, h, 0, 0, c.width, c.height);
    }
    function ready() {
      c.width = Math.min(640, img.naturalWidth || 640); c.height = Math.round(c.width * ((img.naturalHeight || 1) / (img.naturalWidth || 1)));
      try { draw(48); } catch (e) { return; }
      el.appendChild(c);
      seen(el, function () {
        var steps = [48, 32, 20, 12, 7, 4, 2], i = 0;
        (function next() { if (i >= steps.length) return c.remove(); draw(steps[i++]); setTimeout(next, 90); })();
      });
    }
    if (img.complete && img.naturalWidth) ready(); else img.addEventListener("load", ready);
  };

  /* 27 gather: tiles start piled in the middle and travel to their places */
  fx.gather = function (el) {
    var grid = el.querySelector(".wow-grid");
    if (!grid) return;
    function fit() {
      var g = grid.getBoundingClientRect(), cx = g.left + g.width / 2, cy = g.top + g.height / 2;
      $$(":scope > *", grid).forEach(function (t, i) {
        var old = t.style.transform; t.style.transform = "none";
        var r = t.getBoundingClientRect(); t.style.transform = old;
        t.style.setProperty("--dx", (cx - (r.left + r.width / 2)).toFixed(1) + "px");
        t.style.setProperty("--dy", (cy - (r.top + r.height / 2)).toFixed(1) + "px");
        t.style.setProperty("--rot", ((i % 5) - 2) * 4 + "deg");
      });
    }
    fit(); window.addEventListener("resize", fit);
    track(el, "pin");
  };

  /* 28 buy bar: shows a compact bar once the element named in data-watch has left the screen */
  fx.buybar = function (el) {
    var target = doc.querySelector(el.dataset.watch || "[data-buy]");
    el.classList.add("wow-buybar");
    if (!target || !("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (es) { el.classList.toggle("is-on", !es[0].isIntersecting && es[0].boundingClientRect.top < 0); }).observe(target);
  };

  /* 29 menu */
  function menus() {
    $$(".wow-menu").forEach(function (m) {
      $$("a", m).forEach(function (a, i) {
        if (!a.querySelector("span")) { var s = doc.createElement("span"); while (a.firstChild) s.appendChild(a.firstChild); a.appendChild(s); }
        a.style.setProperty("--i", i);
      });
      function set(open) {
        m.classList.toggle("is-open", open); m.setAttribute("aria-hidden", open ? "false" : "true");
        $$("[data-menu-toggle]").forEach(function (b) { b.setAttribute("aria-expanded", open ? "true" : "false"); });
        doc.body.style.overflow = open ? "hidden" : "";
        if (open) { var f = m.querySelector("a,button"); if (f) f.focus({ preventScroll: true }); }
      }
      set(false);
      doc.addEventListener("click", function (e) {
        if (e.target.closest && e.target.closest("[data-menu-toggle]")) set(!m.classList.contains("is-open"));
        else if (e.target.closest && e.target.closest(".wow-menu a")) set(false);
      });
      doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && m.classList.contains("is-open")) set(false); });
    });
  }

  /* 30 trail: fine pointers only; data-images="a.webp,b.webp,…" */
  fx.trail = function (el) {
    var list = (el.dataset.images || "").split(",").map(function (s) { return s.trim(); }).filter(Boolean);
    if (!fine || still || !list.length) return;
    var lx = 0, ly = 0, k = 0;
    el.addEventListener("pointermove", function (e) {
      if (Math.abs(e.clientX - lx) + Math.abs(e.clientY - ly) < 90) return;
      lx = e.clientX; ly = e.clientY;
      var im = doc.createElement("img"); im.className = "wow-trail-img"; im.alt = ""; im.src = list[k++ % list.length];
      im.style.transform = "translate3d(" + (lx - 100) + "px," + (ly - 130) + "px,0)";
      doc.body.appendChild(im);
      if (im.animate) im.animate([{ opacity: 1, scale: 1 }, { opacity: 1, scale: 1, offset: 0.6 }, { opacity: 0, scale: 0.6 }], { duration: 900, easing: "ease-in" }).onfinish = function () { im.remove(); };
      else setTimeout(function () { im.remove(); }, 900);
    });
  };

  function init(scope) {
    $$("[data-wow]", scope).forEach(function (el) {
      if (el.wowOn) return; el.wowOn = true;
      el.getAttribute("data-wow").split(/\s+/).forEach(function (name) { if (fx[name]) fx[name](el); });
    });
    queue();
  }
  window.Wow = { init: init, track: track, swap: swap, fly: fly, fx: fx, fine: fine, still: still, refresh: queue,
    measure: function () { items.forEach(function (it) { it.on = true; }); measure(); } };
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", queue);
  doc.addEventListener("DOMContentLoaded", function () { loader(); themes(); cursor(); under(); vtLinks(); flyAuto(); menus(); init(doc); });
})();

@@@ END @@@

@@@ FILE: scripts/build_spin.py @@@
import os,sys,glob,json,numpy as np
from PIL import Image, ImageFilter
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S)
from imgcore import stats,block,components,upsample
src,out=sys.argv[1],sys.argv[2]
n=int(sys.argv[3]) if len(sys.argv)>3 else 60
size=int(sys.argv[4]) if len(sys.argv)>4 else 800
os.makedirs(out,exist_ok=True)
fs=sorted(glob.glob(os.path.join(src,"f_*.jpg")))
T=len(fs)
def small(f,s=96): return np.asarray(Image.open(f).convert("L").resize((s,s),Image.BILINEAR)).astype(np.float32)
ref=small(fs[0])
best=(1e9,T-1)
for i in range(int(T*0.72),T):
    d=float(np.abs(small(fs[i])-ref).mean())
    if d<best[0]: best=(d,i)
loop=best[1]
idx=[int(round(k*loop/n))%T for k in range(n)]

def band_profile(band):
    med=np.median(band,axis=1)
    sd=band.mean(2).std(axis=1)
    ch=med.max(1)-med.min(1)
    lum=med.mean(1)
    ok=(sd<5.0)&(ch<14)&(lum>150)
    return med,ok

def fill(med,ok,other=None,other_ok=None):
    H=med.shape[0]; y=np.arange(H)
    out=med.copy()
    if ok.sum()>=8:
        for c in range(3): out[:,c]=np.interp(y,y[ok],med[ok,c])
    elif other is not None:
        out=other.copy()
    return out

def norm(a):
    H,W=a.shape[:2]
    b=max(4,int(W*0.05))
    ml,okl=band_profile(a[:,:b]); mr,okr=band_profile(a[:,W-b:])
    bl=fill(ml,okl); br=fill(mr,okr)
    if okl.sum()<8: bl=br.copy()
    if okr.sum()<8: br=bl.copy()
    both_bad=(~okl)&(~okr)
    k=4
    def sm(v):
        p=np.pad(v,((k,k),(0,0)),mode="edge")
        return np.stack([np.median(p[i:i+2*k+1],axis=0) for i in range(v.shape[0])])
    bl=sm(bl); br=sm(br)
    t=(np.arange(W,dtype=np.float32)/(W-1))[None,:,None]
    B=bl[:,None,:]*(1-t)+br[:,None,:]*t
    return np.clip(a/np.maximum(B,1)*255.0*1.02,0,255)

def objmask(N):
    Nb=np.asarray(Image.fromarray(N.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)
    mn,ch,L=stats(Nb)
    sat=ch/np.maximum(Nb.max(2),1.0)
    seeds=(ch>=30)|(L<=110)
    loose=((sat>=0.07)&(ch>=8))|(L<=140)
    s=4
    ll=block(loose.astype(np.uint8),s,"max")>0
    sl=block(seeds.astype(np.float32),s)>0.5
    lab,sizes=components(ll)
    if not sizes: return np.zeros(N.shape[:2],bool)
    ls=lab[sl]; ids,cnt=np.unique(ls[ls>0],return_counts=True)
    if len(ids)==0: return np.zeros(N.shape[:2],bool)
    big=cnt.max(); keep=[int(i) for i,c in zip(ids,cnt) if c>=0.05*big]
    return loose&upsample(np.isin(lab,keep),N.shape[:2],s)

def load(i,maxw=None):
    im=Image.open(fs[i]).convert("RGB")
    if maxw and im.size[0]>maxw:
        im=im.resize((maxw,int(round(im.size[1]*maxw/im.size[0]))),Image.BILINEAR)
    return np.asarray(im).astype(np.float32)

PW=576
ub=None; smalls=[]
for i in idx:
    a=load(i,PW)
    N=norm(a); M=objmask(N)
    ys=np.where(M.any(1))[0]; xs=np.where(M.any(0))[0]
    if len(ys) and len(xs):
        bb=[xs[0],ys[0],xs[-1]+1,ys[-1]+1]
        ub=bb if ub is None else [min(ub[0],bb[0]),min(ub[1],bb[1]),max(ub[2],bb[2]),max(ub[3],bb[3])]
    smalls.append(N)
W,H=Image.open(fs[idx[0]]).size
k=W/float(smalls[0].shape[1])
ub=[v*k for v in ub]
cx=(ub[0]+ub[2])/2; cy=(ub[1]+ub[3])/2
side=max(ub[2]-ub[0],ub[3]-ub[1])*1.14
side=min(side,max(W,H)*1.08)
x0=int(round(cx-side/2)); y0=int(round(cy-side/2)); sd=int(round(side))
def crop(N):
    c=np.full((sd,sd,3),255,np.float32)
    sx0=max(0,x0); sy0=max(0,y0); sx1=min(W,x0+sd); sy1=min(H,y0+sd)
    c[sy0-y0:sy1-y0,sx0-x0:sx1-x0]=N[sy0:sy1,sx0:sx1]
    return Image.fromarray(c.astype(np.uint8)).resize((size,size),Image.LANCZOS)
def final(i):
    a=load(i)
    N=norm(a); M=objmask(N)
    r=max(6,int(W*0.045))
    near=np.asarray(Image.fromarray((M*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255.0
    wk=np.clip(near*12.0,0,1)[...,None]
    return crop(255.0-(255.0-N)*wk)

def shift(a,b):
    h,w=a.shape
    ya,yb,xa,xb=int(h*.25),int(h*.8),int(w*.34),int(w*.66)
    A=a[ya:yb,xa:xb]; A=A-A.mean()
    bestd=(-1e18,0)
    for dx in range(-40,41):
        Bc=b[ya:yb,xa+dx:xb+dx]; Bc=Bc-Bc.mean()
        d=float((A*Bc).sum())
        if d>bestd[0]: bestd=(d,dx)
    return bestd[1]
g=lambda N:np.asarray(Image.fromarray(N.astype(np.uint8)).convert("L").resize((480,480),Image.BILINEAR)).astype(np.float32)
sh=[shift(g(smalls[k_]),g(smalls[k_+1])) for k_ in (0,1,2,3)]
direction=float(np.mean(sh))
order=list(range(n))
flipped=False
force=os.environ.get("SPIN_FLIP")
if (force=="1") or (force is None and direction<0):
    order=[0]+list(range(n-1,0,-1)); flipped=True
q=int(os.environ.get("SPIN_Q","84"))
for j,k_ in enumerate(order):
    final(idx[k_]).save(os.path.join(out,"%02d.webp"%j),"WEBP",quality=q,method=6)
json.dump({"ub":[int(v) for v in ub],"n":n,"size":size,"loop":loop,"total":T,"loopdiff":round(best[0],2),"shift":sh,"flipped":flipped,"src":[W,H]},open(os.path.join(out,"meta.json"),"w"))
print(os.path.basename(out),"loop",loop,"/",T,"diff %.2f"%best[0],"shift",sh,"flipped",flipped,"crop side",sd,"of",W)

@@@ END @@@

@@@ FILE: scripts/claims_check.py @@@
#!/usr/bin/env python3
"""List every promise and proof claim in a site's text, so each is confirmed by the owner or removed.

    python3 scripts/claims_check.py <site-dir> [--allow "free shipping over $75"] [--allow ...]

Exit code 0: nothing left to confirm. 1: lines to confirm or remove.
"""
import os
import re
import sys

RULES = [
    (r"free (?:worldwide )?shipping|shipping is free|ships? (?:in|within) \d|delivery (?:in|within) \d|next[- ]day", "shipping promise"),
    (r"returns? within|\d+[- ]day returns?|money[- ]back|guarantee", "returns or guarantee"),
    (r"\b\d{1,2}\s?% off|\b(?:five|ten|fifteen|twenty|twenty[- ]five|thirty|forty|fifty) percent off|save \d|half price", "discount (must match the code's rate)"),
    (r"only \d+ left|selling fast|last chance|limited (?:edition|stock|time)|never restocked|ends (?:tonight|today|soon)|hurry", "scarcity or urgency"),
    (r"\b\d[\d,.]*\+?\s?(?:k\s)?(?:reviews|customers|students|clients|sold|orders|members|subscribers)|\brated \d|\d(?:\.\d)? ?(?:/ ?5|stars?)|★", "proof number or rating"),
    (r"as seen (?:in|on)|featured in|trusted by|award[- ]winning|best[- ]sell|(?<![\w#&])#1(?![0-9a-fA-F])|number one|world'?s (?:best|first)|the only", "press, ranking or superlative"),
    (r"clinically proven|dermatologist|doctor recommended|cures?\b|treats?\b|heals?\b|anti[- ]aging|boosts? collagen|detox|lose weight|burns? fat", "health or results claim"),
    (r"earn \$|make \$|\$\d[\d,]* (?:a|per) (?:day|week|month)|passive income|guaranteed results", "earnings claim"),
    (r"on its way|we(?:'|’)ll email|check your inbox|you(?:'|’)re on the list|sent to your", "says an email was sent"),
    (r"in stock|out of stock|ships today", "stock or dispatch status"),
]
TEXT = (".html", ".js", ".json", ".md", ".txt", ".svg", ".css")
SKIP = {"node_modules", ".git", "tools", "components", "work"}
LIB = {"spin360.js", "store.js", "interact.js"}


def main():
    args = sys.argv[1:]
    allow = []
    while "--allow" in args:
        k = args.index("--allow")
        if k + 1 >= len(args):
            print(__doc__)
            return 2
        allow.append(args[k + 1].lower())
        del args[k:k + 2]
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__)
        return 2
    site, rows = args[0], []
    for root, dirs, files in os.walk(site):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in files:
            if not name.endswith(TEXT) or name in LIB:
                continue
            path = os.path.join(root, name)
            try:
                with open(path, encoding="utf-8", errors="replace") as f:
                    lines = f.read().splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines, 1):
                for pat, label in RULES:
                    for m in re.finditer(pat, line, re.I):
                        snippet = line[max(0, m.start() - 50):m.end() + 50].strip()
                        if any(a in snippet.lower() for a in allow):
                            continue
                        rows.append((os.path.relpath(path, site), i, label, snippet[:130]))
    print(f"Claims to confirm with the owner or remove: {len(rows)}")
    for rel, i, label, snippet in rows[:300]:
        print(f"  {rel}:{i}  [{label}]  {snippet}")
    if rows:
        print('\nConfirmed ones: run again with --allow "<the confirmed wording>" for each.')
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())

@@@ END @@@

@@@ FILE: scripts/compare_wording.py @@@
import difflib
import glob
import io
import json
import os
import re
import sys

if len(sys.argv) < 3:
    print("usage: compare_wording.py <site-dir> <reference.txt> [<reference.txt> ...]")
    sys.exit(2)
SITE = sys.argv[1]
REF = sys.argv[2:]

STOP = set("""a an and the of in on at to for with from by is are be it its this that as or not no all new your you we our us i my me
one two three four five six seven every each any more most less than then so if but out up down off over under into""".split())
SKIP_KEYS = ("id", "key", "sku", "tint", "field", "reel", "sub", "cat", "pack")


def strip_tags(s):
    s = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", s)
    s = re.sub(r"^[^<>]*>", "\n", s)
    s = re.sub(r"<[^>]*>", "\n", s)
    s = re.sub(r"<[^>]*$", "\n", s)
    return s


def lines_of(s):
    out = []
    for l in s.split("\n"):
        l = re.sub(r"\s+", " ", l).strip(" \t+")
        if l:
            out.append(l)
    return out


def norm(s):
    s = s.lower().replace("’", "'").replace("“", '"').replace("”", '"')
    return re.findall(r"[a-z0-9°']+", s)


def texty(l):
    if re.search(r"[={};()\[\]]|function|\bvar\b|^#|^\.|px|%$", l):
        return False
    return bool(re.search(r"[A-Za-z]{3,}", l))


site = []
html = io.open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
html = re.sub(r'<svg class="sprite"[\s\S]*?</svg>', " ", html)
body = html.split("<body", 1)[1] if "<body" in html else html
site += [("html", l) for l in lines_of(strip_tags(body))]
for attr in re.findall(r'(?:placeholder|aria-label|content|title)="([^"]+)"', html):
    site.append(("html-attr", attr))
scripts = sorted(glob.glob(os.path.join(SITE, "js", "*.js"))) or sorted(glob.glob(os.path.join(SITE, "*.js")))
data_path = None
for path in scripts:
    name = os.path.basename(path)
    if name == "data.js":
        data_path = path
        continue
    js = io.open(path, encoding="utf-8").read()
    for m in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"", js):
        lit = m.group(1) if m.group(1) is not None else m.group(2)
        for l in lines_of(strip_tags(lit)):
            if texty(l):
                site.append((name, l))

data = {}
if data_path:
    raw = io.open(data_path, encoding="utf-8").read()
    data = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])


def walk(o, key=""):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, k)
    elif isinstance(o, list):
        for v in o:
            walk(v, key)
    elif isinstance(o, str):
        if key in SKIP_KEYS:
            return
        if re.fullmatch(r"[a-z0-9-]+", o) or o.startswith("#"):
            return
        site.append(("data:" + key, o))


walk(data)

seen = set()
frags = []
for src, l in site:
    k = " ".join(norm(l))
    if k and k not in seen:
        seen.add(k)
        frags.append((src, l, norm(l)))

ref = []
for path in REF:
    for l in io.open(path, encoding="utf-8").read().split("\n"):
        l = l.strip()
        if l:
            ref.append((os.path.basename(path), l, norm(l)))

print("site fragments:", len(frags), "| reference lines:", len(ref))
if data.get("products"):
    print("product names:", sorted(set(p["name"] for p in data["products"])))
    print("colours:", sorted(set(p["color"] for p in data["products"])))

print("\n== exact line matches ==")
idx = {}
for src, l, t in frags:
    idx.setdefault(" ".join(t), (src, l))
for src, l, t in ref:
    k = " ".join(t)
    if k in idx:
        print("  ref[%s] %r  ==  site[%s] %r" % (src, l, idx[k][0], idx[k][1]))


def grams(items, n):
    g = {}
    for src, l, t in items:
        for i in range(len(t) - n + 1):
            gr = tuple(t[i:i + n])
            if all(w in STOP for w in gr):
                continue
            g.setdefault(gr, (src, l))
    return g


for n in (4, 3, 2):
    a, b = grams(ref, n), grams(frags, n)
    both = sorted(set(a) & set(b))
    print("\n== shared %d-grams: %d ==" % (n, len(both)))
    for gr in both:
        print("  %-34s ref: %r | site[%s]: %r" % (" ".join(gr), a[gr][1][:60], b[gr][0], b[gr][1][:70]))

rv, sv = {}, {}
for src, l, t in ref:
    for w in t:
        rv.setdefault(w, l)
for src, l, t in frags:
    for w in t:
        sv.setdefault(w, (src, l))
words = sorted(w for w in set(rv) & set(sv) if w not in STOP and len(w) > 2 and not w.isdigit())
print("\n== shared words: %d ==" % len(words))
print("  " + ", ".join(words))

print("\n== closest site fragment for each reference line of 3+ words ==")
for src, l, t in ref:
    if len(t) < 3:
        continue
    a = " ".join(t)
    best, bl = 0, None
    for s2, l2, t2 in frags:
        if len(t2) < 2:
            continue
        sm = difflib.SequenceMatcher(None, a, " ".join(t2))
        if sm.real_quick_ratio() < 0.5 or sm.quick_ratio() < 0.5:
            continue
        r = sm.ratio()
        if r > best:
            best, bl = r, (s2, l2)
    if best >= 0.55:
        print("  %.2f  ref: %r\n        site[%s]: %r" % (best, l, bl[0], bl[1]))

@@@ END @@@

@@@ FILE: scripts/frames.swift @@@
import AVFoundation
import AppKit

let args = CommandLine.arguments
guard args.count >= 3 else { print("usage: frames <video> <outdir> [maxDim]"); exit(1) }
let url = URL(fileURLWithPath: args[1])
let outDir = URL(fileURLWithPath: args[2])
let maxDim: CGFloat = args.count > 3 ? CGFloat(Double(args[3]) ?? 0) : 0
try? FileManager.default.createDirectory(at: outDir, withIntermediateDirectories: true)
let asset = AVURLAsset(url: url)
guard let track = asset.tracks(withMediaType: .video).first else { print("no video track"); exit(2) }
let dur = CMTimeGetSeconds(asset.duration)
let fps = Double(track.nominalFrameRate)
let total = Int((dur * fps).rounded())
let size = track.naturalSize
print("duration \(dur) fps \(fps) frames \(total) size \(Int(size.width))x\(Int(size.height))")
let gen = AVAssetImageGenerator(asset: asset)
gen.requestedTimeToleranceBefore = .zero
gen.requestedTimeToleranceAfter = .zero
gen.appliesPreferredTrackTransform = true
if maxDim > 0 { gen.maximumSize = CGSize(width: maxDim, height: maxDim) }
var written = 0
for i in 0..<total {
    let t = CMTime(seconds: (Double(i) + 0.5) / fps, preferredTimescale: 60000)
    guard let cg = try? gen.copyCGImage(at: t, actualTime: nil) else { continue }
    let rep = NSBitmapImageRep(cgImage: cg)
    guard let data = rep.representation(using: .jpeg, properties: [.compressionFactor: 0.94]) else { continue }
    let name = String(format: "f_%04d.jpg", i)
    try? data.write(to: outDir.appendingPathComponent(name))
    written += 1
}
print("written \(written)")

@@@ END @@@

@@@ FILE: scripts/imgcore.py @@@
import warnings

import numpy as np
from PIL import Image, ImageFilter

warnings.filterwarnings("ignore", category=RuntimeWarning)

CW, CH = 1200, 1500
FILL = 0.84


def poly_terms(x, y, deg=3):
    t = []
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            t.append((x ** i) * (y ** j))
    return np.stack(t, -1)


def fit_bg(a, s=8):
    H, W = a.shape[:2]
    h8, w8 = H // s, W // s
    small = a[:h8 * s, :w8 * s].reshape(h8, s, w8, s, 3).mean((1, 3))
    L = small.mean(2)
    yy, xx = np.mgrid[0:h8, 0:w8]
    x = (xx / max(1, w8 - 1)) * 2 - 1
    y = (yy / max(1, h8 - 1)) * 2 - 1
    A = poly_terms(x.ravel(), y.ravel())
    Lr = L.ravel()
    inl = Lr >= np.percentile(Lr, 55)
    band = np.zeros((h8, w8), bool)
    b = max(2, int(min(h8, w8) * 0.04))
    band[:b] = band[-b:] = True
    band[:, :b] = band[:, -b:] = True
    inl |= band.ravel() & (Lr >= np.percentile(Lr, 30))
    for _ in range(10):
        coef, *_ = np.linalg.lstsq(A[inl], Lr[inl], rcond=None)
        r = Lr - A @ coef
        new = (r > -3.0) & (r < 14)
        if new.sum() < 300 or (new == inl).all():
            break
        inl = new
    Bs = np.zeros((h8, w8, 3), np.float32)
    for c in range(3):
        v = small[..., c].ravel()
        coef, *_ = np.linalg.lstsq(A[inl], v[inl], rcond=None)
        Bs[..., c] = (A @ coef).reshape(h8, w8)
    Bs = np.clip(Bs, 170, 255)
    return np.stack([np.asarray(Image.fromarray(Bs[..., c], mode="F").resize((W, H), Image.BICUBIC)) for c in range(3)], -1)


def normalize(a_u8, gain=1.02):
    a = a_u8.astype(np.float32)
    return np.clip(a / fit_bg(a) * 255.0 * gain, 0, 255)


def stats(N):
    mn = N.min(2)
    mx = N.max(2)
    return mn, mx - mn, N.mean(2)


def block(m, s, how="mean"):
    H, W = m.shape
    h, w = H // s, W // s
    r = m[:h * s, :w * s].reshape(h, s, w, s)
    if how == "mean":
        return r.mean((1, 3))
    if how == "max":
        return r.max((1, 3))
    return r.min((1, 3))


def components(binm):
    h, w = binm.shape
    cur = 0
    sizes = {}
    bm = binm.tolist()
    labl = [[0] * w for _ in range(h)]
    for y in range(h):
        row = bm[y]
        for x in range(w):
            if row[x] and labl[y][x] == 0:
                cur += 1
                labl[y][x] = cur
                st = [(y, x)]
                n = 0
                while st:
                    py, px = st.pop()
                    n += 1
                    for qy in (py - 1, py, py + 1):
                        if qy < 0 or qy >= h:
                            continue
                        rq = bm[qy]
                        lq = labl[qy]
                        for qx in (px - 1, px, px + 1):
                            if 0 <= qx < w and rq[qx] and lq[qx] == 0:
                                lq[qx] = cur
                                st.append((qy, qx))
                sizes[cur] = n
    return np.array(labl, np.int32), sizes


def upsample(m_small, shape, s):
    H, W = shape
    up = np.repeat(np.repeat(m_small, s, 0), s, 1)
    out = np.zeros((H, W), m_small.dtype)
    h = min(H, up.shape[0])
    w = min(W, up.shape[1])
    out[:h, :w] = up[:h, :w]
    return out


def _dil(g):
    p = np.pad(g, 1)
    o = np.zeros_like(g)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            o |= p[dy:dy + g.shape[0], dx:dx + g.shape[1]]
    return o


def garment_bbox(N):
    mn, ch, _ = stats(N)
    fg = (mn < 225) | (ch > 18)
    s = 8
    keep = block(fg.astype(np.float32), s) > 0.25
    lab, sizes = components(keep)
    if not sizes:
        return None
    big = max(sizes.values())
    g = np.isin(lab, [c for c, n in sizes.items() if n >= 0.03 * big])
    ys, xs = np.where(g)
    x0, y0, x1, y1 = xs.min() * s, ys.min() * s, (xs.max() + 1) * s, (ys.max() + 1) * s
    H, W = fg.shape
    e = 12
    cx0 = max(0, x0 - e)
    cy0 = max(0, y0 - e)
    cx1 = min(W, x1 + e)
    cy1 = min(H, y1 + e)
    sub = fg[cy0:cy1, cx0:cx1] & upsample(_dil(g), fg.shape, s)[cy0:cy1, cx0:cx1]
    rows = np.where(sub.sum(1) >= 4)[0]
    cols = np.where(sub.sum(0) >= 4)[0]
    if len(rows) and len(cols):
        x0, x1 = cx0 + cols[0], cx0 + cols[-1] + 1
        y0, y1 = cy0 + rows[0], cy0 + rows[-1] + 1
    return [int(x0), int(y0), int(x1), int(y1)]


def seam_x(a, expect):
    d = np.abs(a[:, 1:, :].astype(np.int16) - a[:, :-1, :].astype(np.int16)).sum(2)
    lo, hi = expect - 40, expect + 40
    frac = (d[:, lo:hi] > 30).mean(0)
    if frac.max() > 0.35:
        xs = np.where(frac > 0.35)[0]
        return lo + int(xs[0]) + 1, lo + int(xs[-1]) + 1
    return expect, expect


def panels(a, layout):
    W = a.shape[1]
    if layout == "single":
        return {"front": (0, W)}, None
    if layout == "two":
        s0, s1 = seam_x(a, 1920)
        return {"front": (0, s0 - 6)}, s1
    s0, s1 = seam_x(a, 2560)
    return {"front": (0, 1280), "back": (1280, s0 - 6)}, s1


def card_from(N, bbox, fill=FILL):
    H, W = N.shape[:2]
    x0, y0, x1, y1 = bbox
    K = np.zeros((H, W), np.uint8)
    K[y0:y1, x0:x1] = 255
    near = np.asarray(Image.fromarray(K).filter(ImageFilter.GaussianBlur(55))).astype(np.float32) / 255.0
    N = 255.0 - (255.0 - N) * np.clip(near * 12.0, 0, 1)[..., None]
    cw = max((x1 - x0) / fill, ((y1 - y0) / fill) * CW / CH)
    ch = cw * CH / CW
    ox = int(round((x0 + x1) / 2 - cw / 2))
    oy = int(round((y0 + y1) / 2 - ch / 2))
    cwi, chi = int(round(cw)), int(round(ch))
    canvas = np.full((chi, cwi, 3), 255, np.float32)
    sx0 = max(0, ox)
    sy0 = max(0, oy)
    sx1 = min(W, ox + cwi)
    sy1 = min(H, oy + chi)
    canvas[sy0 - oy:sy1 - oy, sx0 - ox:sx1 - ox] = N[sy0:sy1, sx0:sx1]
    return Image.fromarray(canvas.astype(np.uint8)).resize((CW, CH), Image.LANCZOS)


def morph(m, k, grow):
    im = Image.fromarray(m.astype(np.uint8) * 255)
    return np.asarray(im.filter(ImageFilter.MaxFilter(k) if grow else ImageFilter.MinFilter(k))) > 127


def spread(rgb, known, iters):
    rgb = rgb.copy()
    known = known.copy()
    for _ in range(iters):
        if known.all():
            break
        kf = known.astype(np.float32)
        src = rgb * kf[..., None]
        acc = np.zeros_like(rgb)
        cnt = np.zeros(known.shape, np.float32)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if dy or dx:
                    acc += np.roll(src, (dy, dx), (0, 1))
                    cnt += np.roll(kf, (dy, dx), (0, 1))
        new = (~known) & (cnt > 0)
        rgb[new] = acc[new] / cnt[new][:, None]
        known |= new
    return rgb, known


def lv(a, lo, hi):
    return np.clip((a - lo) / (hi - lo), 0, 1)


def refine(C, a0, soft):
    core = a0 > 0.5
    s = 4
    lab, sizes = components(block(core.astype(np.float32), s, "max") > 0)
    if not sizes:
        return None
    big = max(sizes.values())
    keep_ids = [i for i, n in sizes.items() if n >= 0.002 * big]
    kept = core & upsample(np.isin(lab, keep_ids), core.shape, s)
    dropped = int((core & ~kept).sum())
    near = morph(kept, 7, True)
    ghost = int(((a0 > 0.06) & ~near).sum())
    a0 = a0 * near
    solid = a0 > 0.97
    known = solid if soft else morph(solid, 3, False)
    P, reached = spread(C, known, 12)
    if soft:
        a = lv(a0, 0.31, 0.69)
    else:
        w = np.clip((((P - 255.0) ** 2).sum(2) - 2500.0) / 6500.0, 0, 1)
        a = w * lv(a0, 0.10, 0.90) + (1 - w) * lv(a0, 0.28, 0.72)
    a = np.where(reached, a, 0)
    rgb = np.where(known[..., None], C, P)
    out = np.dstack([np.clip(rgb, 0, 255), a * 255.0]).astype(np.uint8)
    return out, {"kept": kept, "dropped_px": dropped, "ghost_px": ghost}


def resize_rgba(rgba_u8, size):
    a = rgba_u8.astype(np.float32)
    al = a[..., 3:4] / 255.0
    pm = np.dstack([a[..., :3] * al, a[..., 3:4]])
    chans = [Image.fromarray(pm[..., i], mode="F").resize(size, Image.LANCZOS) for i in range(4)]
    r = np.stack([np.asarray(c) for c in chans], -1)
    A = np.clip(r[..., 3:4], 0, 255)
    rgb = np.where(A > 0.5, r[..., :3] / np.maximum(A / 255.0, 1e-3), 0)
    return np.dstack([np.clip(rgb, 0, 255), A]).astype(np.uint8)


def alpha_bbox(rgba, thr=6):
    a = rgba[..., 3] > thr
    ys = np.where(a.any(1))[0]
    xs = np.where(a.any(0))[0]
    if len(ys) == 0:
        return None
    return [int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1]


def bleed(rgba_u8, iters=16):
    known = rgba_u8[..., 3] >= 24
    if not known.any():
        return rgba_u8
    rgb, reached = spread(rgba_u8[..., :3].astype(np.float32), known, iters)
    rgb[~reached] = rgb[known].mean(0)
    return np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), rgba_u8[..., 3]])


def save_cut(rgba_u8, path, long_side, q):
    h, w = rgba_u8.shape[:2]
    sc = min(1.0, long_side / max(w, h))
    size = (max(1, int(round(w * sc))), max(1, int(round(h * sc))))
    out = rgba_u8 if sc == 1.0 else resize_rgba(rgba_u8, size)
    Image.fromarray(bleed(out)).save(path, "WEBP", quality=q, method=6, alpha_quality=100, exact=True)
    return [size[0], size[1]]

@@@ END @@@

@@@ FILE: scripts/preflight.py @@@
#!/usr/bin/env python3
"""Say what this machine can do for the site build. Installs and changes nothing.

    python3 scripts/preflight.py
"""
import importlib.util
import platform
import shutil
import sys


def main():
    py_ok = sys.version_info >= (3, 9)
    pil = importlib.util.find_spec("PIL") is not None
    npy = importlib.util.find_spec("numpy") is not None
    mac = platform.system() == "Darwin"
    swift = bool(shutil.which("swiftc"))
    ffmpeg = bool(shutil.which("ffmpeg"))
    rows = [
        ("Python 3.9+", py_ok, "the check scripts"),
        ("Pillow", pil, "resizing pictures, building 360 frames"),
        ("NumPy", npy, "building 360 frames"),
        ("swiftc on macOS", mac and swift, "video to frames (frames.swift)"),
        ("ffmpeg", ffmpeg, "video to frames, the other way"),
    ]
    width = max(len(r[0]) for r in rows)
    for name, ok, used in rows:
        print(("ok       " if ok else "missing  ") + name.ljust(width) + "  used for: " + used)
    print()
    print("Site pages, bag, popup, builder, quiz, slider, hotspots: need nothing from this list.")
    if pil and npy and ((mac and swift) or ffmpeg):
        print("360 spins: possible here.")
    else:
        need = []
        if not (pil and npy):
            need.append("Pillow and NumPy")
        if not ((mac and swift) or ffmpeg):
            need.append("a frame extractor (swiftc on macOS, or ffmpeg)")
        print("360 spins: not possible here until " + " and ".join(need) + " are available.")
        print("Ask the user before installing anything, or build without spins and say so.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

@@@ END @@@

@@@ FILE: scripts/tells_check.py @@@
#!/usr/bin/env python3
"""Look for the habits that make a site read as generated or as a template.

    python3 scripts/tells_check.py <site-dir>

It reads the site's HTML, CSS and JS and prints what it found, strongest first.
It is a prompt for a second look, not a verdict: every finding is either a decision
you can defend for this brand, or something to redesign. Exit code 1 when three or
more strong tells are present.
"""
import collections
import os
import re
import sys

DEFAULT_FONTS = ["inter", "poppins", "montserrat", "roboto", "open sans", "lato", "space grotesk", "playfair display",
                 "nunito", "raleway", "dm sans", "plus jakarta sans", "outfit", "sora", "bebas neue", "oswald",
                 "geist", "instrument serif"]
GENERIC = {"system-ui", "sans-serif", "serif", "monospace", "ui-sans-serif", "ui-serif", "ui-monospace", "inherit",
           "-apple-system", "blinkmacsystemfont", "segoe ui", "arial", "helvetica", "helvetica neue", "georgia", "times new roman",
           "var", "initial", "unset"}
COPY = [r"\bwelcome to\b", r"\belevate your\b", r"\bunleash\b", r"\bseamless(?:ly)?\b", r"\bdiscover the\b", r"\bexperience the\b",
        r"\btransform your\b", r"\bto the next level\b", r"\bcutting[- ]edge\b", r"\brevolution(?:ary|ize)\b", r"\bgame[- ]chang",
        r"\bredefin(?:e|ing)\b", r"\bunlock(?: the| your)\b", r"\bcrafted with (?:love|care|passion)\b", r"\bwhere \w+ meets \w+\b",
        r"\bmore than (?:just )?a\b", r"\bit'?s not just\b", r"\bnot just (?:a|an)\b", r"\btimeless\b", r"\bcurated\b", r"\bjourney\b",
        r"\blorem ipsum\b", r"\byour (?:one[- ]stop|go[- ]to)\b", r"\bsay goodbye to\b", r"\bin today'?s\b"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆✅✨]")
PURPLE = re.compile(r"#(?:6366f1|4f46e5|4338ca|8b5cf6|7c3aed|6d28d9|a855f7|9333ea|3b82f6|2563eb|06b6d4|ec4899)\b|\b(?:indigo|violet|purple)\b", re.I)


def read(site):
    css, html, js = [], [], []
    for root, dirs, files in os.walk(site):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "tools", "work", "originals"}]
        for n in files:
            p = os.path.join(root, n)
            if n in {"wow.css", "wow.js", "components.css", "spin360.js", "store.js", "interact.js"}:
                continue
            try:
                t = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            if n.endswith(".css"):
                css.append(t)
            elif n.endswith((".html", ".htm")):
                html.append(t)
                css.extend(re.findall(r"<style[^>]*>(.*?)</style>", t, re.S | re.I))
            elif n.endswith(".js") and n != "data.js":
                js.append(t)
    return "\n".join(css), "\n".join(html), "\n".join(js)


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print(__doc__)
        return 2
    css, html, js = read(sys.argv[1])
    strong, soft = [], []

    fams = collections.Counter()
    for decl in re.findall(r"font-family\s*:\s*([^;}]+)", css) + re.findall(r"--(?:font|display|text|serif|sans|mono)[\w-]*\s*:\s*([^;}]+)", css):
        first = decl.split(",")[0].strip().strip("\"'").lower()
        if first and first not in GENERIC and not first.startswith("var("):
            fams[first] += 1
    linked = [f.replace("+", " ").lower() for f in re.findall(r"family=([A-Za-z0-9+ ]+)", html + css)]
    used = set(fams) | set(linked)
    if not used:
        strong.append("No typeface was chosen: the site runs on the system font. Pick a display and a text face (references/type-library.md).")
    else:
        tired = sorted(f for f in used if f in DEFAULT_FONTS)
        if tired and len(tired) == len(used):
            strong.append("Every typeface is a default of generated sites: " + ", ".join(tired) + ". Choose from references/type-library.md.")
        elif tired:
            soft.append("Common default typeface in use: " + ", ".join(tired) + ".")
        if len(used) > 3:
            soft.append(f"{len(used)} type families ({', '.join(sorted(used))}). Two is normal, three with a mono.")

    grads = re.findall(r"(?:linear|radial|conic)-gradient\([^;]+", css)
    if any(PURPLE.search(g) for g in grads):
        strong.append("A purple, indigo or blue gradient: the most recognisable generated-site colour.")
    elif len(grads) > 3:
        soft.append(f"{len(grads)} gradients. Flat colour or a photograph usually carries a brand better.")
    if re.search(r"background-clip\s*:\s*text", css):
        strong.append("Gradient text (background-clip: text).")
    if re.search(r"<h[12][^>]*>[^<]{3,80}<(?:em|i)\b", html) or re.search(r"h[12]\s+(?:em|i)\s*{[^}]*font-family", css):
        soft.append("One italic accent word inside a headline: a current favourite of generated sites.")
    if re.search(r"transition\s*:\s*all\b", css):
        soft.append("transition: all. Name the properties that move.")
    if len(re.findall(r"text-transform\s*:\s*uppercase", css)) >= 6:
        soft.append("Capitals on many different elements. Keep them for one short kind of label.")
    if re.search(r"backdrop-filter\s*:\s*blur", css):
        soft.append("Frosted-glass panels (backdrop-filter: blur).")
    if re.search(r"filter\s*:\s*blur\(\s*(?:[4-9]\d|\d{3,})px", css):
        soft.append("Large blurred shapes: floating colour blobs behind content.")

    shadows = collections.Counter(s.strip() for s in re.findall(r"box-shadow\s*:\s*([^;}]+)", css) if "none" not in s)
    radii = collections.Counter(r.strip() for r in re.findall(r"border-radius\s*:\s*([^;}]+)", css))
    if shadows and shadows.most_common(1)[0][1] >= 5:
        strong.append(f"The same soft shadow on {shadows.most_common(1)[0][1]} rules: everything is a floating card.")
    elif sum(shadows.values()) >= 8:
        soft.append(f"{sum(shadows.values())} box-shadows. Rules, colour fields and spacing separate things without them.")
    big = [r for r in radii if re.search(r"\b(1[2-9]|2\d)px|\b(0\.75|1|1\.5)rem", r)]
    if big and sum(radii[r] for r in big) >= 8:
        soft.append("Medium rounded corners on almost everything. Pick the brand's corner (sharp, pill or one radius) and use it on purpose.")

    rules = max(1, len(re.findall(r"{", css)))
    centred = len(re.findall(r"text-align\s*:\s*center", css))
    if centred >= 8 and centred / rules > 0.06:
        strong.append(f"text-align: center on {centred} rules. Centred everything is the template look; set text on a left edge and a grid.")
    if len(re.findall(r"repeat\(\s*3\s*,\s*(?:minmax\([^)]*\)|1fr)\s*\)", css)) >= 2:
        soft.append("Several three-equal-column grids: the row of three identical cards. Vary column widths or use a list.")
    pads = collections.Counter(re.findall(r"padding(?:-block)?\s*:\s*((?:\d+(?:px|rem|vh)\s*){1,2})(?=[;}])", css))
    if pads and pads.most_common(1)[0][1] >= 6:
        soft.append(f"The same section padding ({pads.most_common(1)[0][0].strip()}) on {pads.most_common(1)[0][1]} rules. Give sections different weights.")
    if len(re.findall(r":hover[^{]*{[^}]*scale\(1\.0[2-9]", css)) >= 3:
        soft.append("Cards that grow on hover, several times over.")
    if re.search(r"class=\"[^\"]*(?:rounded-(?:xl|2xl|3xl)[^\"]*shadow-(?:lg|xl)|bg-gradient-to-|max-w-7xl)", html):
        strong.append("Utility-framework defaults (rounded-2xl with shadow-lg, bg-gradient-to-*, max-w-7xl).")
    if re.search(r"<(?:span|div|p)[^>]*(?:badge|pill|eyebrow|chip)[^>]*>\s*(?:✨|🚀|new|introducing)", html, re.I):
        soft.append("A pill badge above the headline.")

    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text) + " " + " ".join(re.findall(r"[\"']([^\"'<>{}]{20,200})[\"']", js))
    em = EMOJI.findall(text)
    if em:
        strong.append(f"Emoji used as icons or decoration ({len(em)}): {''.join(sorted(set(em)))[:12]}")
    hits = collections.Counter()
    for pat in COPY:
        for m in re.finditer(pat, text, re.I):
            hits[m.group(0).lower()] += 1
    if sum(hits.values()) >= 3:
        strong.append("Stock phrases: " + ", ".join(f"{k} ×{v}" for k, v in hits.most_common(8)))
    elif hits:
        soft.append("Stock phrase: " + ", ".join(hits))
    words = max(1, len(text.split()))
    dashes = text.count("—")
    if dashes >= 6 and dashes / words > 0.004:
        soft.append(f"{dashes} em dashes in {words} words of copy.")
    if re.search(r"\b(?:fast|simple|easy|smart|secure|reliable|powerful|beautiful|modern|clean),\s+\w+,?\s+and\s+\w+\b", text, re.I):
        soft.append("A three-adjective list in the copy (\"fast, simple and secure\").")

    print(f"Strong tells: {len(strong)}")
    for s in strong:
        print("  ! " + s)
    print(f"Worth a second look: {len(soft)}")
    for s in soft:
        print("  - " + s)
    if not strong and not soft:
        print("Nothing mechanical found. That is not a design review: do the pass in references/craft.md by eye.")
    return 1 if len(strong) >= 3 else 0


if __name__ == "__main__":
    sys.exit(main())

@@@ END @@@
