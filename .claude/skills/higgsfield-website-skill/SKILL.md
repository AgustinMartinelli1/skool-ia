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
