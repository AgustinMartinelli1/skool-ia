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
