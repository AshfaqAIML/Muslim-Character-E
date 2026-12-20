#!/usr/bin/env python3
"""Phase 5 quality-control audit of the 26 chapters_outline.md documents.

Checks:
 1. Exactly 26 chapters_outline.md files exist (and no extras elsewhere).
 2. All 26 permanent course IDs are represented.
 3. Every official course title is correct.
 4. Every planned volume is documented.
 5. Every existing chapter outline is accounted for (each chapter entry present).
 6. No chapter omitted or duplicated.
 7. Chapter numbers and titles unchanged vs the Master Curriculum Catalogue.
 8. Multi-volume boundaries preserved (volume chapter ranges match specs).
 9. D-03/D-04 represented as proposals, never as approved.
10. Cross-course ownership present (Section H content).
11. Source-verification requirements present (evidence-status labels).
12. Safeguarding rules present (Section K content).
13. Urdu-first requirements present (Section I content).
14. Sufficient direction: sections A-N all present; per-chapter blocks contain
    identity, purpose, topics, questions, sources, assessment, visuals, production.
"""
import glob
import json
import os
import re
import sys

ROOT = "/home/z/my-project"
COURSES = os.path.join(ROOT, "courses")
DATA = json.load(open("/home/z/my-project/scripts/courses_data.json"))

COURSE_IDS = ["B03", "B04", "B05", "B06",
              "C01", "C02", "C03", "C04", "C05", "C06", "C07",
              "D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08",
              "E01", "E02", "E03", "E04", "E05", "E06", "E07"]

CATALOGUE = open(os.path.join(ROOT, "progress-status/01-curriculum-architecture/catalogue/MASTER_CURRICULUM_CATALOGUE_v1.0.md"), encoding="utf-8").read()

# Official chapter lists from the catalogue
catalogue_chapters = {}
blocks = re.split(r"\n(?=## \*\*)", CATALOGUE)
for b in blocks:
    m = re.match(r"## \*\*([A-E]\d{2}) — (.+?)\*\*", b)
    if not m:
        continue
    cid = m.group(1)
    chapters = []
    cm = re.search(r"\*\*Complete chapter list:\*\*\s*\n(.*?)(?=\n\s*\n\*\*|\Z)", b, re.S)
    if cm:
        for line in cm.group(1).splitlines():
            lm = re.match(r"^(\d+)\.\s+(.+?)\.?\s*$", line.strip())
            if lm:
                chapters.append((int(lm.group(1)), lm.group(2).strip().rstrip(".")))
    catalogue_chapters[cid] = chapters

failures = []
notes = []

# --- Check 1: exactly 26 files ------------------------------------------------
found = sorted(glob.glob(os.path.join(COURSES, "*", "chapters_outline.md")))
if len(found) != 26:
    failures.append(f"Check 1: expected 26 chapters_outline.md files, found {len(found)}")
else:
    notes.append("Check 1 PASS: exactly 26 chapters_outline.md files exist")

by_cid = {}
for f in found:
    d = os.path.basename(os.path.dirname(f))
    cid = d.split("-")[0]
    by_cid[cid] = f

# --- Check 2: all 26 IDs -------------------------------------------------------
missing = [c for c in COURSE_IDS if c not in by_cid]
extra = [c for c in by_cid if c not in COURSE_IDS]
if missing or extra:
    failures.append(f"Check 2: missing={missing} extra={extra}")
else:
    notes.append("Check 2 PASS: all 26 permanent course IDs represented, no extras")

# --- Per-file checks -----------------------------------------------------------
expected_vols = {c: len(DATA[c]["volumes"]) for c in COURSE_IDS}
expected_ch = {c: sum(len(v["outlines"]) for v in DATA[c]["volumes"]) for c in COURSE_IDS}

audit_rows = []
for cid in COURSE_IDS:
    path = by_cid[cid]
    text = open(path, encoding="utf-8").read()
    arch = DATA[cid]["architecture"]
    problems = []

    # Check 3: official title
    title = re.sub(r"\.", "", arch["Official course title"])
    if f"## {arch['Official course title']}" not in text:
        problems.append("official title heading missing")
    # Check 4: volumes documented
    for v in DATA[cid]["volumes"]:
        rom = ["I", "II", "III"][v["volume"] - 1]
        if f"Volume {rom}" not in text:
            problems.append(f"Volume {rom} missing")
        if f"books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md" not in text:
            problems.append(f"Vol {rom} spec link missing")
    # Check 5/6/7: every chapter present exactly once, numbers/titles correct
    ch_heads = re.findall(r"^### Chapter (\d+) — (.+)$", text, re.M)
    ch_map = {int(n): t for n, t in ch_heads}
    dupes = [n for n in ch_map if len([1 for x, _ in ch_heads if int(x) == n]) > 1]
    if dupes:
        problems.append(f"duplicated chapter headings: {dupes}")
    cat = catalogue_chapters[cid]
    if len(ch_heads) != len(cat):
        problems.append(f"chapter count {len(ch_heads)} != catalogue {len(cat)}")
    for n, t in cat:
        if n not in ch_map:
            problems.append(f"chapter {n} missing")
        elif ch_map[n].strip() != t.strip():
            problems.append(f"chapter {n} title mismatch: '{ch_map[n]}' vs '{t}'")
    # Check 8: multi-volume boundaries
    if expected_vols[cid] > 1:
        for v in DATA[cid]["volumes"]:
            rom = ["I", "II", "III"][v["volume"] - 1]
            nums = [o["number"] for o in v["outlines"]]
            for n in nums:
                # the chapter must appear under the correct volume section
                sec = re.search(rf"### Volume {rom} chapters \(.*?\n(.*?)(?=### Volume |\Z)", text, re.S)
                if not sec or f"### Chapter {n:02d} — " not in sec.group(1):
                    problems.append(f"chapter {n} not under Volume {rom} section")
    # Check 9: decisions as proposals
    if "decision D-03 open" not in text and "Decision D-03" not in text and "D-03" not in text:
        problems.append("D-03 not mentioned")
    if "D-04" not in text:
        problems.append("D-04 not mentioned")
    if re.search(r"D-0[34][^.]*approved by (the )?(curriculum )?owner", text, re.I):
        problems.append("D-03/D-04 described as owner-approved")
    if "awaiting curriculum-owner approval" not in text:
        problems.append("proposal caveat missing")
    # Check 10: cross-course ownership
    if "## H. Cross-course boundaries" not in text:
        problems.append("Section H missing")
    # Check 11: source verification
    for label in ["UNVERIFIED", "NEEDS-SCHOLAR-REVIEW", "VERIFIED", "REJECTED", "RECHECK-REQUIRED"]:
        if label not in text:
            problems.append(f"evidence label {label} missing")
    # Check 12: safeguarding
    if "## K. Safeguarding and sensitivity requirements" not in text or "No humiliation, threats, coercion" not in text:
        problems.append("Section K safeguarding content missing")
    # Check 13: Urdu-first
    if "## I. Teaching and language requirements" not in text or "Urdu" not in text:
        problems.append("Section I Urdu-first missing")
    # Check 14: sections and per-chapter completeness
    for sec in "ABCDEFGHIJKLMN":
        if f"## {sec}. " not in text:
            problems.append(f"Section {sec} missing")
    # per-chapter block completeness (sample all chapters)
    for n, t in cat:
        block = re.search(rf"### Chapter {n:02d} — .*?\n(.*?)(?=\n### Chapter |\n---\n)", text, re.S)
        if not block:
            problems.append(f"chapter {n} block unreadable")
            continue
        b = block.group(1)
        for needle in ["**Chapter identity**", "**Educational purpose**", "Detailed content structure",
                       "Key questions", "**Evidence and sources**", "**Teaching method**",
                       "**Assessment**", "**Visual resources**", "**Chapter production requirements**",
                       "Visual 1:", "Visual 2:"]:
            if needle not in b:
                problems.append(f"chapter {n}: '{needle}' missing")
                break
    audit_rows.append((cid, len(cat), len(ch_heads), expected_vols[cid], "OK" if not problems else "; ".join(problems[:4])))
    if problems:
        failures.append(f"{cid}: " + "; ".join(problems))

print("=== AUDIT TABLE ===")
print(f"| Course | Expected chapters | Chapters covered | Volumes | Audit |")
print(f"|---|---:|---:|---:|---|")
for cid, exp, got, vols, status in audit_rows:
    print(f"| {cid} | {exp} | {got} | {vols} | {status} |")
tot_exp = sum(r[1] for r in audit_rows)
tot_got = sum(r[2] for r in audit_rows)
print(f"| **Total** | **{tot_exp}** | **{tot_got}** | **{sum(r[3] for r in audit_rows)}** | — |")

print()
for n in notes:
    print(n)
print()
# Check 1 extra: no stray chapters_outline.md outside the 26 course dirs
strays = [f for f in glob.glob(os.path.join(ROOT, "**", "chapters_outline.md"), recursive=True)
          if not f.startswith(COURSES)]
if strays:
    failures.append(f"stray chapters_outline.md files: {strays}")
else:
    print("No stray chapters_outline.md files outside the 26 course workspaces.")

if failures:
    print(f"\n{len(failures)} FAILURES:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("\nALL 14 AUDIT CHECKS PASSED for all 26 documents.")
