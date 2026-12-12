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
