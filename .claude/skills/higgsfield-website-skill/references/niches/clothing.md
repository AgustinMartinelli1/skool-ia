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
