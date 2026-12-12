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
