#!/usr/bin/env python3
"""Check that compiled examples really use the house style (needs pymupdf).

    python tools/check_style.py build/thesis-latex.pdf ...

A document can compile, and even be valid PDF/A, with its headings back to the
default font. This looks for a known heading and a known sentence in each PDF.
"""
import json
import sys
from pathlib import Path

import pymupdf

TOKENS = json.loads((Path(__file__).resolve().parent.parent / "brand/tokens.json").read_text(encoding="utf-8"))
RED = int(TOKENS["colors"]["red"]["hex"][1:], 16)
# file name prefix -> (main heading, words of body text)
KNOWN = {
    "thesis-": ("Introduzione", "Presenta il problema"),
    "notes-": ("Regressione lineare", "cerchiamo la retta"),
    "report-": ("Obiettivo", "Stimare"),
}


def near(a, b):
    return all(abs((a >> s & 255) - (b >> s & 255)) <= 3 for s in (16, 8, 0))


def check(path):
    known = next((v for k, v in KNOWN.items() if Path(path).name.startswith(k) and "discussion" not in path), None)
    if not known:
        return None
    heading, body = known
    # whole lines: some engines split a heading into several spans
    spans = []
    for page in pymupdf.open(path):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                main = max(line["spans"], key=lambda s: len(s["text"]))
                text = " ".join("".join(s["text"] for s in line["spans"]).split())
                spans.append({**main, "text": text})
    # the largest match is the heading itself, not its line in the contents
    found = max((s for s in spans if heading in s["text"]), key=lambda s: s["size"], default=None)
    text = next((s for s in spans if body in s["text"]), None)
    problems = []
    if not found or "Inter" not in found["font"] or not near(found["color"], RED):
        problems.append(f"heading: {found and (found['font'], hex(found['color']))}, expected Inter in red")
    if not text or "Libertinus" not in text["font"]:
        problems.append(f"body: {text and text['font']}, expected Libertinus")
    return problems


failed = False
for name in sys.argv[1:]:
    result = check(name)
    if result:
        failed = True
        print(f"::error title={name}::{'; '.join(result)}")
    elif result is not None:
        print("ok", name)
sys.exit(failed)
