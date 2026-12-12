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
