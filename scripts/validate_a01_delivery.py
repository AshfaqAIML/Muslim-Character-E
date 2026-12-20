#!/usr/bin/env python3
"""Validation for the A01 English delivery in a Muslim-Character-E clone.

Usage:
    python3 scripts/validate_a01_delivery.py [repo-root]

Defaults to the repository root that contains this script, so it can run
inside any clone of AshfaqAIML/Muslim-Character-E.
"""
import re, subprocess, sys, xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
CH = ROOT / "A01-KNOWING-ALLAH/books/VOLUME-01/chapters"
ok, problems = [], []

# 1. Expected files exist and are non-empty
expected = [
    "CHAPTER-01-WHO-IS-ALLAH-UNDERSTANDING-OUR-CREATOR.md",
    "CHAPTER-02-WHY-DOES-THE-UNIVERSE-EXIST.md",
    "CHAPTER-03-THE-ONENESS-OF-ALLAH-UNDERSTANDING-TAWHEED.md",
    "answer-keys/CHAPTER-01-ANSWER-KEY.md",
    "answer-keys/CHAPTER-02-ANSWER-KEY.md",
    "answer-keys/CHAPTER-03-ANSWER-KEY.md",
    "source-registers/CHAPTER-01-SOURCE-REGISTER.md",
    "source-registers/CHAPTER-02-SOURCE-REGISTER.md",
    "source-registers/CHAPTER-03-SOURCE-REGISTER.md",
    "visuals/CHAPTER-01-CREATOR-AND-CREATION-DIAGRAM.svg",
    "visuals/CHAPTER-01-SIGNS-IN-NATURE.svg",
    "visuals/CHAPTER-02-STARFIELD-TO-ATOM-SCALE.svg",
    "visuals/CHAPTER-02-CREATION-SIGNS-TABLE.svg",
    "visuals/CHAPTER-03-TAWHEED-THREE-DIMENSIONS-DIAGRAM.svg",
    "visuals/CHAPTER-03-SHAHADAH-CARD.svg",
    "README.md",
]
for rel in expected:
    p = CH / rel
    if not p.exists() or p.stat().st_size < 500:
        problems.append(f"MISSING or too small: {rel}")
    else:
        ok.append(f"exists ({p.stat().st_size:,} bytes): {rel}")

# 2. SVGs: well-formed XML, has title+desc, non-blank body
for rel in [r for r in expected if r.endswith(".svg")]:
    p = CH / rel
    try:
        tree = ET.parse(p)
        svg = tree.getroot()
        ns = "{http://www.w3.org/2000/svg}"
        title = svg.find(f"{ns}title"); desc = svg.find(f"{ns}desc")
        texts = [t.text or "" for t in svg.iter(f"{ns}text")]
        if title is None or desc is None: problems.append(f"SVG missing title/desc: {rel}")
        if not any(len(t.strip()) > 3 for t in texts): problems.append(f"SVG has no visible text: {rel}")
        rects = list(svg.iter(f"{ns}rect")) + list(svg.iter(f"{ns}path"))
        if len(rects) < 3: problems.append(f"SVG looks too sparse: {rel}")
    except ET.ParseError as e:
        problems.append(f"SVG XML PARSE ERROR in {rel}: {e}")

# 3. Manuscripts: required sections present
must_sections = {
    "Learning objectives", "Key terms", "Common misunderstandings", "Summary",
    "Reflection", "Practical activity", "Review questions",
    "Sources and reference guide", "Current verification state of this chapter",
}
for rel in expected[:3]:
    text = (CH / rel).read_text(encoding="utf-8")
    for sec in must_sections:
        if sec not in text: problems.append(f"{rel}: missing section '{sec}'")
    for pat in ["TODO", "XXX", "TBD", "FIXME", "\u3010", "Lorem", "placeholder text"]:
        if pat.lower() in text.lower(): problems.append(f"{rel}: leftover placeholder '{pat}'")
    # Arabic block check (no unverified Arabic script may appear)
    if re.search(r"[\u0600-\u06FF]", text): problems.append(f"{rel}: contains Arabic script (not permitted until editions locked)")
    # review question numbering 1..10 within the Review questions section
    rsec = text.split("## Review questions", 1)[-1]
    rsec = rsec.split("## Sources", 1)[0]
    qs = re.findall(r"^(\d+)\.\s", rsec, re.M)
    if qs != [str(i) for i in range(1, 11)]: problems.append(f"{rel}: review question numbering {qs}")
    words = len(text.split())
    ok.append(f"{rel}: {words} words")

# 4. Answer keys: numbering + boundary line
for rel in expected[3:6]:
    text = (CH / rel).read_text(encoding="utf-8")
    if "Assessment boundary" not in text: problems.append(f"{rel}: missing assessment boundary")
    if re.search(r"[\u0600-\u06FF]", text): problems.append(f"{rel}: Arabic script present")
    ok.append(f"{rel}: {len(text.split())} words")

# 5. Registers: UNVERIFIED labels + no Arabic
for rel in expected[6:9]:
    text = (CH / rel).read_text(encoding="utf-8")
    if "UNVERIFIED" not in text: problems.append(f"{rel}: missing UNVERIFIED labels")
    if re.search(r"[\u0600-\u06FF]", text): problems.append(f"{rel}: Arabic script present")
    ok.append(f"{rel}: {len(text.split())} words")

# 6. Verify chapter titles verbatim from the controlling outline
outline_path = ROOT / "A01-KNOWING-ALLAH/chapters_outline.md"
if not outline_path.exists():
    problems.append("controlling outline missing: A01-KNOWING-ALLAH/chapters_outline.md")
else:
    outline = outline_path.read_text(encoding="utf-8")
    for n, rel in [(1, expected[0]), (2, expected[1]), (3, expected[2])]:
        m = re.search(rf"### Chapter 0{n} \u2014 (.+)", outline)
        if not m:
            problems.append(f"outline: '### Chapter 0{n} \u2014 ...' heading not found")
            continue
        title = m.group(1).strip()
        if title not in (CH / rel).read_text(encoding="utf-8"):
            problems.append(f"{rel}: official chapter title '{title}' not verbatim in manuscript")
        else:
            ok.append(f"{rel}: official title verbatim -> '{title}'")

# 7. Git state
if (ROOT / ".git").exists():
    st = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True).stdout
    ok.append("git changes:\n" + st)

print("=== OK ===")
for line in ok: print(" -", line)
print("\n=== PROBLEMS ===" if problems else "\n=== NO PROBLEMS ===")
for p in problems: print(" !", p)
sys.exit(1 if problems else 0)
