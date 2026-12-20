#!/usr/bin/env python3
"""Verify parsed chapter outline titles against the Master Curriculum Catalogue v1.0.

The catalogue controls official course titles and chapter lists. Any mismatch
between a course outline file and the catalogue must be surfaced, not silently
resolved.
"""
import json
import re

CATALOGUE = "/home/z/my-project/progress-status/01-curriculum-architecture/catalogue/MASTER_CURRICULUM_CATALOGUE_v1.0.md"
DATA = "/home/z/my-project/scripts/courses_data.json"

COURSE_IDS = ["B03", "B04", "B05", "B06",
              "C01", "C02", "C03", "C04", "C05", "C06", "C07",
              "D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08",
              "E01", "E02", "E03", "E04", "E05", "E06", "E07"]

with open(CATALOGUE, encoding="utf-8") as f:
    cat = f.read()

# Extract per-course blocks "## **B03 — ...**" up to next "## **" or "# **Part"
catalogue = {}
blocks = re.split(r"\n(?=## \*\*)", cat)
for b in blocks:
    m = re.match(r"## \*\*([A-E]\d{2}) — (.+?)\*\*", b)
    if not m:
        continue
    cid, title = m.group(1), m.group(2).strip()
    chapters = []
    cm = re.search(r"\*\*Complete chapter list:\*\*\s*\n(.*?)(?=\n\s*\n\*\*|\Z)", b, re.S)
    if cm:
        for line in cm.group(1).splitlines():
            lm = re.match(r"^(\d+)\.\s+(.+?)\.?\s*$", line.strip())
            if lm:
                chapters.append((int(lm.group(1)), lm.group(2).strip().rstrip(".")))
    # course meta
    book = re.search(r"\*\*Book title:\*\*\s*\*(.+?)\*", b)
    catalogue[cid] = {"title": title, "book": book.group(1).strip() if book else None,
                      "chapters": chapters}

with open(DATA, encoding="utf-8") as f:
    data = json.load(f)

problems = []
print(f"{'ID':4} {'cat_ch':>6} {'out_ch':>6}  title-match book-match")
for cid in COURSE_IDS:
    cat_e = catalogue.get(cid)
    d = data[cid]
    outlines = [o for v in d["volumes"] for o in v["outlines"]]
    cat_ch = cat_e["chapters"]
    n_match = len(cat_ch) == len(outlines)
    t_match = True
    if n_match:
        for (num, title), o in zip(cat_ch, outlines):
            if o["number"] != num or o["title"].strip() != title.strip():
                t_match = False
                problems.append(f"{cid} ch {num}: catalogue='{title}' vs outline='{o['title']}' (num={o['number']})")
    else:
        problems.append(f"{cid}: chapter count catalogue={len(cat_ch)} vs outlines={len(outlines)}")
    # Book title check (architecture planned textbook vs catalogue book title)
    arch_book = d["architecture"].get("Planned core textbook", "")
    book_ok = cat_e["book"] in arch_book
    if not book_ok:
        problems.append(f"{cid}: book title mismatch catalogue='{cat_e['book']}' vs arch='{arch_book}'")
    print(f"{cid:4} {len(cat_ch):>6} {len(outlines):>6}  {'OK' if (n_match and t_match) else 'MISMATCH'} {'OK' if book_ok else 'MISMATCH'}")

# Course official title check vs architecture
for cid in COURSE_IDS:
    cat_title = catalogue[cid]["title"]
    arch_title = data[cid]["architecture"].get("Official course title", "")
    if cat_title != arch_title:
        problems.append(f"{cid}: official title mismatch catalogue='{cat_title}' vs arch='{arch_title}'")

print()
if problems:
    print(f"{len(problems)} PROBLEMS:")
    for p in problems:
        print(" -", p)
else:
    print("All 26 courses: chapter numbers, chapter titles, official course titles and textbook titles match the Master Curriculum Catalogue.")
