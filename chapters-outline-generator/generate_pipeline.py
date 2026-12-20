#!/usr/bin/env python3
"""Generate the 26 consolidated chapters_outline.md documents (B03-E07).

Runs inside a checkout of AshfaqAIML/Muslim-Character. It parses the
repository's own authoritative files (Master Curriculum Catalogue, course
architectures, volume specifications and chapter outlines), builds one
`chapters_outline.md` at each course root, and audits the result against the
catalogue before exiting.

Pipeline: parse -> generate -> audit. Exits non-zero on any problem so the
calling workflow fails loudly instead of committing broken output.

Usage: python3 chapters-outline-generator/generate.py
"""
import glob
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parsing  # parse_courses.py (verbatim copy)
import builders  # generate_outlines.py (verbatim copy, DATA injected)
from adaptations import ADAPT, FORWARD_LINKS  # noqa: F401 (re-exported for builders)


def repo_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git_sha(root):
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=root, text=True
        ).strip()
    except Exception:
        return "unknown"


def parse_all(root):
    """Parse all 26 course workspaces; mirror of parsing.main() with root-relative paths."""
    courses_root = os.path.join(root, "courses")
    result = {}
    problems = []
    for cid in parsing.COURSE_IDS:
        dirs = glob.glob(os.path.join(courses_root, cid + "-*"))
        if not dirs:
            problems.append(f"{cid}: NO DIRECTORY")
            continue
        d = dirs[0]
        entry = {"dir": os.path.basename(d)}
        entry["architecture"] = parsing.parse_architecture(
            os.path.join(d, "COURSE-ARCHITECTURE_v1.0.md"))
        vols = sorted(glob.glob(os.path.join(d, "books", "VOLUME-*")))
        entry["volumes"] = []
        outline_total = 0
        for v in vols:
            vnum = int(re.search(r"VOLUME-(\d+)", v).group(1))
            spec = parsing.parse_volume_spec(
                os.path.join(v, "BOOK-SPECIFICATION-AND-TOC_v1.0.md"))
            outlines = []
            for of in sorted(glob.glob(os.path.join(v, "chapter-outlines", "CHAPTER-*-OUTLINE.md")),
                              key=lambda p: int(re.search(r"CHAPTER-(\d+)-OUTLINE", p).group(1))):
                od = parsing.parse_chapter_outline(of)
                od["file"] = os.path.relpath(of, courses_root)
                outlines.append(od)
            outline_total += len(outlines)
            entry["volumes"].append({"volume": vnum, "spec": spec, "outlines": outlines})
        entry["outline_total"] = outline_total
        entry["manuscripts"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "CHAPTER-*.md")))
        entry["answer_keys"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "answer-keys", "*.md")))
        entry["source_registers"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "source-registers", "*.md")))
        entry["svgs"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "visuals", "*.svg")))
        entry["has_cod"] = os.path.exists(os.path.join(d, "course_outline_document.md"))
        entry["has_cho"] = os.path.exists(os.path.join(d, "chapters_outline.md"))
        result[cid] = entry
    return result, problems


def catalogue_chapters(root):
    path = os.path.join(root, "progress-status", "01-curriculum-architecture",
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


def audit_all(root, data):
    """14-check cross-course audit (Phase 5). Returns (ok, report_lines)."""
    failures = []
    lines = []
    courses_root = os.path.join(root, "courses")
    found = sorted(glob.glob(os.path.join(courses_root, "*", "chapters_outline.md")))
    if len(found) != 26:
        failures.append(f"expected 26 chapters_outline.md files, found {len(found)}")
    by_cid = {}
    for f in found:
        by_cid[os.path.basename(os.path.dirname(f)).split("-")[0]] = f
    missing = [c for c in parsing.COURSE_IDS if c not in by_cid]
    extra = [c for c in by_cid if c not in parsing.COURSE_IDS]
    if missing or extra:
        failures.append(f"missing={missing} extra={extra}")
    cat = catalogue_chapters(root)
    lines.append("| Course | Expected chapters | Chapters covered | Volumes | Audit |")
    lines.append("|---|---:|---:|---:|---|")
    for cid in parsing.COURSE_IDS:
        path = by_cid.get(cid)
        if not path:
            failures.append(f"{cid}: no document")
            continue
        text = open(path, encoding="utf-8").read()
        arch = data[cid]["architecture"]
        problems = []
        if f"## {arch['Official course title']}" not in text:
            problems.append("official title heading missing")
        for v in data[cid]["volumes"]:
            rom = ["I", "II", "III"][v["volume"] - 1]
            if f"Volume {rom}" not in text:
                problems.append(f"Volume {rom} missing")
            if f"books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md" not in text:
                problems.append(f"Vol {rom} spec link missing")
        ch_heads = re.findall(r"^### Chapter (\d+) — (.+)$", text, re.M)
        ch_map = {int(n): t for n, t in ch_heads}
        dupes = [n for n in ch_map if len([1 for x, _ in ch_heads if int(x) == n]) > 1]
        if dupes:
            problems.append(f"duplicated chapters: {dupes}")
        expected = cat[cid]
        if len(ch_heads) != len(expected):
            problems.append(f"chapter count {len(ch_heads)} != catalogue {len(expected)}")
        for n, t in expected:
            if n not in ch_map:
                problems.append(f"chapter {n} missing")
            elif ch_map[n].strip() != t.strip():
                problems.append(f"chapter {n} title mismatch")
        if len(data[cid]["volumes"]) > 1:
            for v in data[cid]["volumes"]:
                rom = ["I", "II", "III"][v["volume"] - 1]
                sec = re.search(rf"### Volume {rom} chapters \(.*?\n(.*?)(?=### Volume |\Z)", text, re.S)
                for o in v["outlines"]:
                    if not sec or f"### Chapter {o['number']:02d} — " not in sec.group(1):
                        problems.append(f"chapter {o['number']} not under Volume {rom}")
        if "D-03" not in text or "D-04" not in text or "awaiting curriculum-owner approval" not in text:
            problems.append("D-03/D-04 proposal caveats missing")
        if re.search(r"D-0[34][^.]*approved by (the )?(curriculum )?owner", text, re.I):
            problems.append("D-03/D-04 described as owner-approved")
        if "## H. Cross-course boundaries" not in text:
            problems.append("Section H missing")
        for label in ["UNVERIFIED", "NEEDS-SCHOLAR-REVIEW", "VERIFIED", "REJECTED", "RECHECK-REQUIRED"]:
            if label not in text:
                problems.append(f"evidence label {label} missing")
        if "## K. Safeguarding and sensitivity requirements" not in text or "No humiliation, threats, coercion" not in text:
            problems.append("Section K safeguarding missing")
        if "## I. Teaching and language requirements" not in text or "Urdu" not in text:
            problems.append("Section I Urdu-first missing")
        for sec in "ABCDEFGHIJKLMN":
            if f"## {sec}. " not in text:
                problems.append(f"Section {sec} missing")
        for n, t in expected:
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
        lines.append(f"| {cid} | {len(expected)} | {len(ch_heads)} | {len(data[cid]['volumes'])} | "
                     + ("OK" if not problems else "; ".join(problems[:3]) + ("…" if len(problems) > 3 else "") + " |"))
        if problems:
            failures.append(f"{cid}: " + "; ".join(problems))
    tot_exp = sum(len(cat[c]) for c in parsing.COURSE_IDS)
    tot_got = sum(len(re.findall(r"^### Chapter \d+ — ", open(by_cid[c], encoding="utf-8").read(), re.M))
                  for c in parsing.COURSE_IDS if c in by_cid)
    lines.append(f"| **Total** | **{tot_exp}** | **{tot_got}** | **40** | — |")
    return (not failures), lines, failures


def main():
    root = repo_root()
    print(f"Repository root: {root}")
    builders.SOURCE_COMMIT = git_sha(root)
    print(f"Source commit: {builders.SOURCE_COMMIT}")
    data, problems = parse_all(root)
    if problems:
        print("PARSE PROBLEMS:")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print(f"Parsed {len(data)} courses, "
          f"{sum(e['outline_total'] for e in data.values())} chapter outlines.")
    builders.DATA = data
    for cid in parsing.COURSE_IDS:
        doc = builders.generate(cid)
        out_path = os.path.join(root, "courses", data[cid]["dir"], "chapters_outline.md")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(doc)
        print(f"  wrote courses/{data[cid]['dir']}/chapters_outline.md")
    ok, report, failures = audit_all(root, data)
    print()
    print("\n".join(report))
    print()
    if ok:
        print("AUDIT PASSED: all checks green for all 26 documents.")
    else:
        print(f"AUDIT FAILED ({len(failures)} courses with problems):")
        for f_ in failures:
            print(" -", f_)
        sys.exit(1)


if __name__ == "__main__":
    main()
