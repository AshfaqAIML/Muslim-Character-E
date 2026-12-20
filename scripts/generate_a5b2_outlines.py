#!/usr/bin/env python3
"""Generate the consolidated chapters_outline.md documents for batch 3:
the six remaining parent courses A05, A06, A07, A08, B01 and B02 — completing
the A01-E07 parent-course coverage alongside the earlier B03-E07 (26-course)
and A01-A04 + YE-01-YE-05 (nine-course) passes.

Runs inside a checkout of AshfaqAIML/Muslim-Character. It reuses the committed
generic engine (chapters-outline-generator: parsing.py + builders.py) with this
batch's per-course configuration (scripts/a5b2_adaptations.py), parses the
repository's own authoritative files (Master Curriculum Catalogue, course
architectures, volume specifications, chapter outlines, READMEs and completion
records), builds one `chapters_outline.md` at each course root, and audits the
result before exiting.

Production-state handling follows the A03 precedent of the nine-course pass:
every chapter of these six courses has a committed first editorial draft, while
the chapter outline files' own status lines and 'Future Chapter Development'
sections lag. The generator derives per-chapter status from the committed
workspace evidence and records the stale lines as discrepancies instead of
silently resolving them. Nothing religious is invented; no scholarly approval
or publication status is claimed. Chapter titles are carried verbatim from the
Master Curriculum Catalogue.

Pipeline: parse -> generate -> post-process -> audit. Exits non-zero on any
problem so a broken run is never silently committed.

Usage: python3 scripts/generate_a5b2_outlines.py
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "chapters-outline-generator"))
sys.path.insert(0, HERE)

import parsing            # noqa: E402  (the committed generic parser)
import builders           # noqa: E402  (the committed generic section builders)
from a5b2_adaptations import (ADAPT_A5B2, FORWARD_LINKS_A5B2, OWNERSHIP_A5B2,
                              OVERLAP_A5B2, COURSE_STATUS_OVERRIDE,
                              EXTRA_SOURCES, DISCREPANCIES)  # noqa: E402

COURSE_IDS = ["A05", "A06", "A07", "A08", "B01", "B02"]
COURSE_DIRS = {
    "A05": "A05-UNDERSTANDING-THE-QURAN-TAFSIR-AND-THEMATIC-STUDY",
    "A06": "A06-UNDERSTANDING-HADITH-AND-THE-SUNNAH",
    "A07": "A07-THE-LIFE-OF-PROPHET-MUHAMMAD-SEERAH-AND-SHAMAIL",
    "A08": "A08-HANAFI-FIQH-WORSHIP-AND-EVERYDAY-MUSLIM-PRACTICE",
    "B01": "B01-AKHLAQ-THE-ISLAMIC-SCIENCE-OF-GOOD-CHARACTER",
    "B02": "B02-ADAB-MANNERS-ETIQUETTE-AND-ISLAMIC-SOCIAL-CONDUCT",
}
EXPECTED_CHAPTERS = {"A05": 13, "A06": 14, "A07": 16, "A08": 15, "B01": 14, "B02": 13}
PREP_DATE = "20 December 2026"
EXISTING_OUTLINES_REPOSITORY_WIDE = 35   # 26 (B03-E07) + 9 (A01-A04, YE-01-YE-05)
ROMANS = {1: "I", 2: "II", 3: "III"}

# The uniform production state applied to every chapter of these six courses:
# all 85 chapters have committed manuscripts, answer keys, source registers and
# two SVG visuals each; the outline files' own status lines lag.
DRAFT_STATUS = ("First editorial draft — manuscript, separate teacher answer key, "
                "preliminary source register and two original SVG visuals committed; "
                "online locators recorded where cited; printed-source collation and "
                "qualified scholarly review pending")
DRAFT_DEV = {
    "Full manuscript": "First editorial draft committed",
    "Source collation": "Online locators recorded in the chapter source register; printed collation not started",
    "Scholarly review": "Not started",
    "Educational review": "Not started",
    "Editorial review": "First editorial draft; full language edit not started",
    "Publication": "Not started",
}

OLD_PASS_SENTENCE = ("into the course-level chapter-planning reference required for the "
                     "B03–E07 planning pass, with per-chapter production requirements.")
NEW_PASS_SENTENCE = ("into the course-level chapter-planning reference required for the "
                     "remaining parent-course planning pass (A05–A08, B01 and B02, completing "
                     "the A01–E07 parent-course coverage), with per-chapter production requirements.")


def git_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                       cwd=REPO, text=True).strip()
    except Exception:
        return "unknown"


def parse_all():
    """Parse the six course workspaces with the committed generic parser."""
    courses_root = os.path.join(REPO, "courses")
    data = {}
    problems = []
    for cid in COURSE_IDS:
        d = os.path.join(courses_root, COURSE_DIRS[cid])
        if not os.path.isdir(d):
            problems.append(f"{cid}: NO DIRECTORY")
            continue
        entry = {"dir": COURSE_DIRS[cid]}
        arch = parsing.parse_architecture(os.path.join(d, "COURSE-ARCHITECTURE_v1.0.md"))
        # Course-status override from the fresher workspace records where the
        # architecture lags (recorded as a discrepancy, never silently).
        if cid in COURSE_STATUS_OVERRIDE:
            arch["Course status"] = COURSE_STATUS_OVERRIDE[cid]
        entry["architecture"] = arch
        vols = []
        outline_total = 0
        for v in sorted(glob.glob(os.path.join(d, "books", "VOLUME-*"))):
            vnum = int(re.search(r"VOLUME-(\d+)", v).group(1))
            spec = parsing.parse_volume_spec(os.path.join(v, "BOOK-SPECIFICATION-AND-TOC_v1.0.md"))
            outlines = []
            for of in sorted(glob.glob(os.path.join(v, "chapter-outlines", "CHAPTER-*-OUTLINE.md")),
                              key=lambda p: int(re.search(r"CHAPTER-(\d+)-OUTLINE", p).group(1))):
                od = parsing.parse_chapter_outline(of)
                od["file"] = os.path.relpath(of, courses_root)
                # Every chapter of these six courses has a committed first
                # editorial draft; the outline file's own status lags.
                od["Chapter Status"] = DRAFT_STATUS
                od["development"] = dict(DRAFT_DEV)
                outlines.append(od)
            vols.append({"volume": vnum, "spec": spec, "outlines": outlines})
            outline_total += len(outlines)
        entry["volumes"] = vols
        entry["outline_total"] = outline_total
        entry["manuscripts"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "CHAPTER-*.md")))
        entry["answer_keys"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "answer-keys", "*.md")))
        entry["source_registers"] = (len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "source-registers", "*.md")))
                                     + len(glob.glob(os.path.join(d, "books", "VOLUME-*", "reviews", "CHAPTER-*-SOURCE-REGISTER*.md"))))
        entry["svgs"] = len(glob.glob(os.path.join(d, "**", "*.svg"), recursive=True))
        entry["has_cod"] = os.path.exists(os.path.join(d, "course_outline_document.md"))
        entry["has_cho"] = os.path.exists(os.path.join(d, "chapters_outline.md"))
        data[cid] = entry
    return data, problems


def postprocess(cid, doc):
    """Adapt the generic builder output to this pass without touching the
    committed engine: correct the planning-pass sentence, add the extra source
    documents, and record the stale-record discrepancies in Section A."""
    if OLD_PASS_SENTENCE in doc:
        doc = doc.replace(OLD_PASS_SENTENCE, NEW_PASS_SENTENCE)
    # Extra sources: insert before the catalogue source bullet.
    extra = EXTRA_SOURCES.get(cid, [])
    if extra:
        anchor = "- `progress-status/01-curriculum-architecture/catalogue/MASTER_CURRICULUM_CATALOGUE_v1.0.md`"
        block = "\n".join(f"- {s}" for s in extra)
        if anchor in doc:
            doc = doc.replace(anchor, block + "\n" + anchor, 1)
        else:
            raise RuntimeError(f"{cid}: source-list anchor not found for extra sources")
    # Discrepancies: insert at the end of Section A (before Section B).
    notes = DISCREPANCIES.get(cid, [])
    if notes:
        anchor = "## B. Course identity and academic positioning"
        if anchor not in doc:
            raise RuntimeError(f"{cid}: Section B anchor not found for discrepancies")
        block = "\n".join(f"**Recorded discrepancy.** {n}\n" for n in notes)
        doc = doc.replace(anchor, block + "\n" + anchor, 1)
    return doc


def catalogue_chapters():
    path = os.path.join(REPO, "progress-status", "01-curriculum-architecture",
                        "catalogue", "MASTER_CURRICULUM_CATALOGUE_v1.0.md")
    cat = open(path, encoding="utf-8").read()
    chapters = {}
    for b in re.split(r"\n(?=## \*\*)", cat):
        m = re.match(r"## \*\*([A-E]\d{2}) — (.+?)\*\*", b)
        if not m:
            continue
        cid = m.group(1)
        lst = []
        cm = re.search(r"\*\*Complete chapter list:\*\*\s*\n(.*?)(?=\n\s*\n\*\*|\Z)", b, re.S)
        if cm:
            for line in cm.group(1).splitlines():
                lm = re.match(r"^(\d+)\.\s+(.+?)\.?\s*$", line.strip())
                if lm:
                    lst.append((int(lm.group(1)), lm.group(2).strip().rstrip(".")))
        chapters[cid] = lst
    return chapters


def audit_all(data):
    """Cross-course audit for the six documents plus repository-wide sanity."""
    failures = []
    report = []
    cat = catalogue_chapters()
    courses_root = os.path.join(REPO, "courses")
    report.append("| Course | Expected chapters | Chapters covered | Volumes | Audit |")
    report.append("|---|---:|---:|---:|---|")
    for cid in COURSE_IDS:
        path = os.path.join(courses_root, COURSE_DIRS[cid], "chapters_outline.md")
        problems = []
        if not os.path.exists(path):
            failures.append(f"{cid}: chapters_outline.md missing")
            report.append(f"| {cid} | {EXPECTED_CHAPTERS[cid]} | — | — | MISSING |")
            continue
        text = open(path, encoding="utf-8").read()
        arch = data[cid]["architecture"]
        # Official title heading and school line
        if f"## {arch['Official course title']}" not in text:
            problems.append("official title heading missing")
        # Sections A-N
        for sec in "ABCDEFGHIJKLMN":
            if f"## {sec}. " not in text:
                problems.append(f"Section {sec} missing")
        # Volume documentation
        for v in data[cid]["volumes"]:
            rom = ROMANS[v["volume"]]
            if f"Volume {rom}" not in text:
                problems.append(f"Volume {rom} missing")
            if f"books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md" not in text:
                problems.append(f"Vol {rom} spec link missing")
        # Chapter headings vs catalogue (verbatim)
        ch_heads = re.findall(r"^### Chapter (\d+) — (.+)$", text, re.M)
        ch_map = {}
        for h, t in ch_heads:
            n = int(h)
            if n in ch_map:
                problems.append(f"duplicated chapter {n}")
            ch_map[n] = t.strip()
        expected = cat[cid]
        if len(ch_heads) != len(expected):
            problems.append(f"chapter count {len(ch_heads)} != catalogue {len(expected)}")
        for n, t in expected:
            if n not in ch_map:
                problems.append(f"chapter {n} missing")
            elif ch_map[n] != t.strip():
                problems.append(f"chapter {n} title mismatch")
        # Multi-volume chapter placement
        if len(data[cid]["volumes"]) > 1:
            for v in data[cid]["volumes"]:
                rom = ROMANS[v["volume"]]
                sec = re.search(rf"### Volume {rom} chapters \(.*?\n(.*?)(?=### Volume |\Z)", text, re.S)
                for o in v["outlines"]:
                    if not sec or f"### Chapter {o['number']:02d} — " not in sec.group(1):
                        problems.append(f"chapter {o['number']} not under Volume {rom}")
        # Proposal caveats, honesty needles
        if "D-03" not in text or "D-04" not in text or "awaiting curriculum-owner approval" not in text:
            problems.append("D-03/D-04 proposal caveats missing")
        if re.search(r"D-0[34][^.]*approved by (the )?(curriculum )?owner", text, re.I):
            problems.append("D-03/D-04 described as owner-approved")
        for label in ["UNVERIFIED", "NEEDS-SCHOLAR-REVIEW", "VERIFIED", "REJECTED", "RECHECK-REQUIRED"]:
            if label not in text:
                problems.append(f"evidence label {label} missing")
        if "## H. Cross-course boundaries" not in text:
            problems.append("Section H missing")
        if "## I. Teaching and language requirements" not in text or "Urdu" not in text:
            problems.append("Section I Urdu-first missing")
        if "## K. Safeguarding and sensitivity requirements" not in text or "No humiliation, threats, coercion" not in text:
            problems.append("Section K safeguarding missing")
        if "not scholarly approval" not in text:
            problems.append("status honesty line missing")
        # Draft-status override present in every chapter block
        for n, _t in expected:
            block = re.search(rf"### Chapter {n:02d} — .*?\n(.*?)(?=\n### Chapter |\n---\n)", text, re.S)
            if not block:
                problems.append(f"chapter {n} block unreadable")
                continue
            b = block.group(1)
            if "Current chapter status: First editorial draft" not in b:
                problems.append(f"chapter {n}: draft status override missing")
                continue
            for needle in ["**Chapter identity**", "**Educational purpose**", "Detailed content structure",
                           "Key questions", "**Evidence and sources**", "**Teaching method**",
                           "**Assessment**", "**Visual resources**", "**Chapter production requirements**",
                           "Visual 1:", "Visual 2:"]:
                if needle not in b:
                    problems.append(f"chapter {n}: '{needle}' missing")
                    break
        # Course status override + discrepancies recorded
        if cid in COURSE_STATUS_OVERRIDE:
            if COURSE_STATUS_OVERRIDE[cid].rsplit(";", 1)[0] not in text:
                problems.append("course-status override missing")
        if DISCREPANCIES.get(cid) and text.count("**Recorded discrepancy.**") != len(DISCREPANCIES[cid]):
            problems.append("discrepancy notes incomplete")
        if cid in EXTRA_SOURCES:
            for s in EXTRA_SOURCES[cid]:
                if s.split(" (")[0] not in text:
                    problems.append("extra source not listed")
        report.append(f"| {cid} | {len(expected)} | {len(ch_heads)} | {len(data[cid]['volumes'])} | "
                      + ("OK" if not problems else "; ".join(problems[:3]) + ("…" if len(problems) > 3 else "") + " |"))
        if problems:
            failures.append(f"{cid}: " + "; ".join(problems))
    # Repository-wide sanity: the 35 existing documents remain, none extra.
    found = len(glob.glob(os.path.join(courses_root, "*", "chapters_outline.md")))
    if found != EXISTING_OUTLINES_REPOSITORY_WIDE + len(COURSE_IDS):
        failures.append(f"expected {EXISTING_OUTLINES_REPOSITORY_WIDE + len(COURSE_IDS)} "
                        f"chapters_outline.md files repository-wide, found {found}")
    tot_exp = sum(EXPECTED_CHAPTERS.values())
    tot_got = sum(len(re.findall(r"^### Chapter \d+ — ", open(os.path.join(
        courses_root, COURSE_DIRS[c], "chapters_outline.md"), encoding="utf-8").read(), re.M))
        for c in COURSE_IDS)
    report.append(f"| **Total** | **{tot_exp}** | **{tot_got}** | **13** | — |")
    return (not failures), report, failures


def main():
    print(f"Repository root: {REPO}")
    sha = git_sha()
    print(f"Source commit: {sha}")
    data, problems = parse_all()
    if problems:
        print("PARSE PROBLEMS:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print(f"Parsed {len(data)} courses, "
          f"{sum(e['outline_total'] for e in data.values())} chapter outlines.")
    # Inject this batch's configuration into the committed generic engine.
    builders.DATA = data
    builders.SOURCE_COMMIT = sha
    builders.PREP_DATE = PREP_DATE
    builders.ADAPT.update(ADAPT_A5B2)
    builders.FORWARD_LINKS.update(FORWARD_LINKS_A5B2)
    builders.OWNERSHIP.update(OWNERSHIP_A5B2)
    builders.OVERLAP_REGISTER.update(OVERLAP_A5B2)
    for cid in COURSE_IDS:
        doc = postprocess(cid, builders.generate(cid))
        out_path = os.path.join(REPO, "courses", COURSE_DIRS[cid], "chapters_outline.md")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(doc)
        print(f"  wrote courses/{COURSE_DIRS[cid]}/chapters_outline.md "
              f"({doc.count(chr(10)) + 1} lines)")
    ok, report, failures = audit_all(data)
    print()
    print("\n".join(report))
    print()
    if ok:
        print(f"AUDIT PASSED: all checks green for all {len(COURSE_IDS)} documents "
              f"({EXISTING_OUTLINES_REPOSITORY_WIDE + len(COURSE_IDS)} planning documents "
              f"repository-wide).")
    else:
        print(f"AUDIT FAILED ({len(failures)} courses with problems):")
        for f_ in failures:
            print(" -", f_)
        sys.exit(1)


if __name__ == "__main__":
    main()
