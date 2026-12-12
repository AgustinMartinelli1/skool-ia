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
