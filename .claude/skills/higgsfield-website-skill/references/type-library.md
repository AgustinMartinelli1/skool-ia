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
