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
