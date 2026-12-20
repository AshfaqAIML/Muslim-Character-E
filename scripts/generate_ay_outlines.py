#!/usr/bin/env python3
"""Generate the consolidated chapters_outline.md documents for batch 2:
A01-A04 (School A) and the Young Explorers pathway editions YE-01..YE-05.

Runs inside a checkout of AshfaqAIML/Muslim-Character. It parses the repository's
own authoritative files (Master Curriculum Catalogue, course architectures, book
specifications, chapter outlines, completion records and current manuscripts),
builds one `chapters_outline.md` at each course root with the required sections
A-N, and audits the result before exiting.

Pipeline: parse -> generate -> audit. Exits non-zero on any problem so a broken
run is never silently committed.

Course-level guidance lives in scripts/ay_adaptations.py; per-course chapter
statuses are derived from the workspace completion records (the fresher source),
with stale records recorded as discrepancies rather than silently resolved.
Nothing religious is invented; no scholarly approval or publication status is
claimed. Chapter titles are carried verbatim from the controlling source named
for each course.

Usage: python3 scripts/generate_ay_outlines.py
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

from parsing import parse_architecture, parse_volume_spec, parse_chapter_outline, field  # noqa: E402
from ay_adaptations import CFG, ADAPT_AY, FORWARD_AY, OWNERSHIP_AY, OVERLAP_AY  # noqa: E402

COURSE_IDS = ["A01", "A02", "A03", "A04", "YE-01", "YE-02", "YE-03", "YE-04", "YE-05"]
PREP_DATE = "19 December 2026"
ROMAN = {1: "I", 2: "II", 3: "III"}

EXPECTED_CHAPTERS = {"A01": 10, "A02": 12, "A03": 12, "A04": 13,
                     "YE-01": 12, "YE-02": 0, "YE-03": 12, "YE-04": 12, "YE-05": 12}

ORDINALS = {"اوّل": 1, "اول": 1, "دوم": 2, "سوم": 3, "چہارم": 4, "چهارم": 4,
            "پنجم": 5, "ششم": 6, "ہفتم": 7, "هفتم": 7, "ہشتم": 8, "هشتم": 8,
            "نہم": 9, "نهم": 9, "دہم": 10, "دهم": 10, "یازدہم": 11, "یازدهم": 11,
            "دوازدہم": 12, "دوازدهم": 12}

CATALOGUE = os.path.join(REPO, "progress-status", "01-curriculum-architecture",
                         "catalogue", "MASTER_CURRICULUM_CATALOGUE_v1.0.md")


def repo_sha():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                       cwd=REPO, text=True).strip()
    except Exception:
        return "unknown"


SOURCE_COMMIT = repo_sha()


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

def catalogue_a_blocks():
    """Parse the A01-A08 blocks of the Master Curriculum Catalogue."""
    text = open(CATALOGUE, encoding="utf-8").read()
    blocks = {}
    for b in re.split(r"\n(?=## \*\*)", text):
        m = re.match(r"## \*\*(A\d{2}) — (.+?)\*\*", b)
        if not m:
            continue
        cid, title = m.group(1), m.group(2)

        def grab(label):
            mm = re.search(r"\*\*" + re.escape(label) + r":\*\* (.+)", b)
            return mm.group(1).strip() if mm else None

        chapters = []
        cm = re.search(r"\*\*Complete chapter list:\*\*\s*\n(.*?)(?=\n\s*\n\*\*|\Z)", b, re.S)
        if cm:
            for line in cm.group(1).splitlines():
                lm = re.match(r"^(\d+)\.\s+(.+?)\.?\s*$", line.strip())
                if lm:
                    chapters.append((int(lm.group(1)), lm.group(2).strip()))
        practical = []
        pm = re.search(r"\*\*Practical assignments:\*\*\s*\n(.*?)(?=\n\s*\n\*\*|\Z)", b, re.S)
        if pm:
            for line in pm.group(1).splitlines():
                if line.strip().startswith("- "):
                    practical.append(line.strip()[2:].rstrip("."))
        blocks[cid] = {
            "title": title,
            "description": grab("Course description"),
            "objectives": grab("Educational objectives"),
            "outcomes": grab("Learning outcomes"),
            "chapters": chapters,
            "quran": grab("Primary Qur'anic references"),
            "hadith": grab("Primary Hadith references"),
            "scholars": grab("Relevant scholars"),
            "supplementary": grab("Supplementary reading"),
            "practical": practical,
            "final": grab("Final assessment"),
        }
    return blocks


def ye_spec_table(path, numeric):
    """Parse a proposed chapter table from a YE book specification.

    numeric=True handles '| 01 | Urdu title | English main subject |' (YE-04/05);
    numeric=False handles Urdu ordinal rows '| اوّل | Urdu title | بنیادی توجہ |'
    (YE-01/03).
    """
    rows = []
    if not os.path.exists(path):
        return rows
    text = open(path, encoding="utf-8").read()
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[\s\-|]+\|$", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) != 3:
            continue
        if numeric:
            m = re.match(r"^(\d{1,2})$", cells[0])
            if not m:
                continue
            n = int(m.group(1))
        else:
            if cells[0] not in ORDINALS:
                continue
            n = ORDINALS[cells[0]]
        rows.append({"n": n, "title": cells[1], "focus": cells[2]})
    rows.sort(key=lambda r: r["n"])
    return rows


def parse_manuscript(path):
    """Parse an Urdu-first chapter manuscript: title, status, main subject,
    learning objectives, section headings and reference lines."""
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    d = {"file": os.path.basename(path)}
    m = re.match(r"^#\s+(.+?)\s*$", lines[0]) if lines else None
    title = m.group(1) if m else ""
    if " — " in title:
        title = title.split(" — ", 1)[1]
    m = re.match(r"^باب\s+[^:]+:\s*(.+)$", title)
    if m:
        title = m.group(1)
    d["title_ur"] = title.strip() or None

    def grab(label):
        mm = re.search(r"\*\*" + re.escape(label) + r":\*\*\s*(.+)", text)
        return mm.group(1).strip() if mm else None

    d["en_title"] = grab("انگریزی عنوان")
    st = grab("حیثیت") or grab("Chapter status")
    d["status"] = st
    d["main_subject"] = grab("بنیادی موضوع")

    objectives = []
    in_obj = False
    for line in lines:
        s = line.strip()
        if s.startswith("## "):
            in_obj = bool(re.match(r"^## اس.{0,30}باب میں", s))
            continue
        if in_obj and s.startswith("- "):
            objectives.append(s[2:].strip())
    d["objectives"] = objectives

    sections = []
    for line in lines:
        s = line.strip()
        if s.startswith("## ") and not re.match(r"^## اس.{0,30}باب میں", s):
            sections.append(s[3:].strip())
    d["sections"] = sections

    refs = [l.strip().replace("**حوالہ:**", "").strip()
            for l in lines if l.strip().startswith("**حوالہ:**")]
    d["refs"] = refs[:8]
    return d


def count_pattern(paths, pat):
    n = 0
    for p in paths:
        if re.search(pat, os.path.basename(p)):
            n += 1
    return n


def chapter_asset_map(dirpath):
    """Map chapter number -> asset svg filename within a course assets dir."""
    out = {}
    for p in sorted(glob.glob(os.path.join(dirpath, "*.svg"))):
        m = re.search(r"CH(?:APTER-)?(\d+)", os.path.basename(p))
        if m:
            out[int(m.group(1))] = os.path.basename(p)
    return out


def a03_overrides(n):
    """A03 chapters 1-10 are drafted; the outline files' own status/dev lines lag."""
    if n <= 10:
        return ("First editorial draft — manuscript, answer key and original visual committed; "
                "online locators recorded in the scope/source plan; printed-source collation "
                "and qualified scholarly review pending",
                {"Full manuscript": "First editorial draft committed",
                 "Source collation": "Online locators recorded (scope/source plan); printed collation not started",
                 "Scholarly review": "Not started",
                 "Educational review": "Not started",
                 "Editorial review": "First editorial draft; copy-edit not started",
                 "Publication": "Not started"})
    return None, None


def gather(root):
    """Assemble DATA for the nine courses."""
    cat = catalogue_a_blocks()
    data = {}
    for cid in COURSE_IDS:
        d = os.path.join(root, "courses", CFG[cid]["dir"])
        e = {"dir": CFG[cid]["dir"], "cat": cat.get(cid) if cid.startswith("A") else None}

        if cid in ("A01", "A03", "A04"):
            arch = parse_architecture(os.path.join(d, "COURSE-ARCHITECTURE_v1.0.md"))
            if cid == "A03":
                arch["description"] = cat["A03"]["description"]
                arch["objectives"] = cat["A03"]["objectives"]
                arch["outcomes"] = cat["A03"]["outcomes"]
            e["architecture"] = arch
            vols = []
            for v in sorted(glob.glob(os.path.join(d, "books", "VOLUME-*"))):
                vnum = int(re.search(r"VOLUME-(\d+)", v).group(1))
                spec = parse_volume_spec(os.path.join(v, "BOOK-SPECIFICATION-AND-TOC_v1.0.md"))
                outlines = []
                for of in sorted(glob.glob(os.path.join(v, "chapter-outlines", "CHAPTER-*-OUTLINE.md")),
                                 key=lambda p: int(re.search(r"CHAPTER-(\d+)-OUTLINE", p).group(1))):
                    od = parse_chapter_outline(of)
                    od["file"] = os.path.relpath(of, os.path.join(root, "courses"))
                    if cid == "A03":
                        st, dev = a03_overrides(od["number"])
                        if st:
                            od["Chapter Status"] = st
                            od["development"] = dev
                    outlines.append(od)
                vols.append({"volume": vnum, "spec": spec, "outlines": outlines})
            e["volumes"] = vols
            e["manuscripts"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "CHAPTER-*.md")))
            e["answer_keys"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "answer-keys", "*.md")))
            e["source_registers"] = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "source-registers", "*.md")))
            e["svgs"] = len(glob.glob(os.path.join(d, "assets", "*.svg")))
            if cid == "A03":
                e["manuscripts"] = len(glob.glob(os.path.join(d, "chapters", "CHAPTER-*.md")))
                e["answer_keys"] = len(glob.glob(os.path.join(d, "chapters", "answer-keys", "*.md")))
            data[cid] = e
            continue

        if cid == "A02":
            arch = parse_architecture(os.path.join(d, "COURSE-ARCHITECTURE_v1.0.md"))
            arch["description"] = cat["A02"]["description"]
            arch["objectives"] = cat["A02"]["objectives"]
            arch["outcomes"] = cat["A02"]["outcomes"]
            e["architecture"] = arch
            spec = parse_volume_spec(os.path.join(d, "books", "VOLUME-01", "BOOK-SPECIFICATION-AND-TOC_v1.0.md"))
            outlines = []
            ms_files = sorted(glob.glob(os.path.join(d, "chapters", "CHAPTER-*.md")),
                              key=lambda p: int(re.search(r"CHAPTER-(\d+)", os.path.basename(p)).group(1)))
            for n, title in cat["A02"]["chapters"]:
                ms = next((f for f in ms_files if int(re.search(r"CHAPTER-(\d+)", os.path.basename(f)).group(1)) == n), None)
                msd = parse_manuscript(ms) if ms else None
                outlines.append({
                    "number": n, "title": title, "title_ur": msd["title_ur"] if msd else None,
                    "focus": msd["main_subject"] if msd else None, "en_title": title,
                    "Target Learner": CFG["A02"]["age"], "objectives": msd["objectives"] if msd else [],
                    "sections": msd["sections"] if msd else [], "refs": msd["refs"] if msd else [],
                    "ms_file": os.path.relpath(ms, os.path.join(root, "courses")) if ms else None,
                    "key_file": f"assessments/CHAPTER-{n:02d}-ANSWER-KEY.md",
                    "visual": None,
                    "status": ("First editorial draft — manuscript, chapter-end references and separate answer key present; "
                               "online locator checks complete (Batches 01–03); printed-source collation and qualified "
                               "scholarly review pending"),
                })
            e["volumes"] = [{"volume": 1, "spec": spec, "outlines": outlines}]
            e["manuscripts"] = len(ms_files)
            e["answer_keys"] = len(glob.glob(os.path.join(d, "assessments", "CHAPTER-*-ANSWER-KEY.md")))
            e["source_registers"] = 0
            e["svgs"] = 0
            data[cid] = e
            continue

        if cid.startswith("YE"):
            numeric = cid in ("YE-04", "YE-05")
            table = []
            if cid != "YE-02":
                table = ye_spec_table(
                    os.path.join(d, "BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md"), numeric)
            if cid == "YE-01":
                ms_dir = os.path.join(d, "edition-drafts")
                key_dir = os.path.join(d, "edition-drafts", "answer-keys")
                key_fmt = "edition-drafts/answer-keys/CHAPTER-{n:02d}-ANSWER-KEY.md"
                ms_pat = os.path.join(ms_dir, "CHAPTER-*.md")
                status = ("First editorial draft (in `edition-drafts/`) with separate answer key; "
                          "first whole-book consistency pass recorded; full proofread, printed-source "
                          "collation, translation collation, age-suitability review and qualified "
                          "scholarly review pending")
            elif cid == "YE-03":
                ms_dir = os.path.join(d, "chapters")
                key_dir = os.path.join(d, "chapters", "answer-keys")
                key_fmt = "chapters/answer-keys/CHAPTER-{n:02d}-ANSWER-KEY.md"
                ms_pat = os.path.join(ms_dir, "CHAPTER-*.md")
                status = ("First editorial draft (12/12 committed; reader seed CI-verified); initial Urdu "
                          "line edit 12/12 with detailed proofread 4/12; production paused at 2026-12-17 "
                          "(see the handover note); printed-source collation, qualified Seerah/Hadith "
                          "review, child pedagogy and safeguarding review pending")
            elif cid == "YE-04":
                ms_dir = os.path.join(d, "chapters")
                key_dir = os.path.join(d, "chapters", "answer-keys")
                key_fmt = "chapters/answer-keys/CHAPTER-{n:02d}-ANSWER-KEY.md"
                ms_pat = os.path.join(ms_dir, "CHAPTER-*.md")
                status = ("First editorial draft with separate answer key and original SVG; initial "
                          "editorial consistency review phase 1 complete; source edition selection "
                          "BLOCKED (editions not identified); qualified scholarly review not started")
            elif cid == "YE-05":
                ms_dir = os.path.join(d, "chapters")
                key_dir = os.path.join(d, "chapters", "answer-keys")
                key_fmt = "chapters/answer-keys/CHAPTER-{n:02d}-ANSWER-KEY.md"
                ms_pat = os.path.join(ms_dir, "CHAPTER-*.md")
                status = ("First editorial draft with separate answer key and original SVG; "
                          "printed-source selection not started; qualified scholarly review not started")
            else:  # YE-02
                ms_dir = key_dir = None
                key_fmt = ms_pat = None
                status = None

            assets = chapter_asset_map(os.path.join(d, "assets")) if os.path.isdir(os.path.join(d, "assets")) else {}
            ms_files = (sorted([p for p in glob.glob(ms_pat)
                                if re.match(r"CHAPTER-\d+", os.path.basename(p))],
                               key=lambda p: int(re.search(r"CHAPTER-(\d+)", os.path.basename(p)).group(1)))
                        if ms_pat else [])
            drafts = {int(re.search(r"CHAPTER-(\d+)", os.path.basename(p)).group(1)): p for p in ms_files}
            outlines = []
            for row in table:
                n = row["n"]
                ms = drafts.get(n)
                msd = parse_manuscript(ms) if ms else None
                planned = (cid == "YE-05" and n >= 6)
                st = ("Planned — no manuscript yet (see the proposed chapter sequence in the book "
                      "specification)") if (not ms and (planned or cid != "YE-05")) else status
                if cid == "YE-05" and not ms and not planned:
                    st = "Planned — no manuscript yet (see the proposed chapter sequence in the book specification)"
                outlines.append({
                    "number": n, "title": row["title"], "title_ur": row["title"],
                    "focus": row["focus"], "en_title": (msd["en_title"] if msd and msd.get("en_title") else None),
                    "Target Learner": CFG[cid]["age"],
                    "objectives": msd["objectives"] if msd else [],
                    "sections": msd["sections"] if msd else [],
                    "refs": msd["refs"] if msd else [],
                    "ms_file": os.path.relpath(ms, os.path.join(root, "courses")) if ms else None,
                    "key_file": key_fmt.format(n=n) if key_fmt else None,
                    "visual": assets.get(n),
                    "status": st,
                })
            spec = {"book_title": CFG[cid]["book_title"],
                    "volume_theme": "Complete single-book pathway edition",
                    "planned_chapters": (f"{len(table)} (the working chapter sequence in the book "
                                          "specification's proposed table)" if table else "0 (no chapter list exists)"),
                    "toc": []}
            e["volumes"] = [{"volume": 1, "spec": spec, "outlines": outlines}]
            e["manuscripts"] = len(ms_files)
            e["answer_keys"] = (len(glob.glob(os.path.join(key_dir, "CHAPTER-*-ANSWER-KEY.md")))
                                if key_dir else 0)
            e["source_registers"] = 0
            e["svgs"] = len(assets)
            data[cid] = e
            continue

    return data


# ---------------------------------------------------------------------------
# Shared formatting helpers (mirrors chapters-outline-generator/builders.py)
# ---------------------------------------------------------------------------

def clean(s):
    if s is None:
        return ""
    s = str(s).strip()
    s = re.sub(r"\.\.(\s|$)", r".\1", s)
    s = re.sub(r"\.,", ",", s)
    return s


def end_sentence(s):
    s = clean(s)
    if not s:
        return s
    while s.endswith(".."):
        s = s[:-1]
    if s.endswith((".", "?", "!", ":", ";")):
        return s
    return s + "."


def italic(s):
    s = clean(s)
    if "*" in s:
        return s
    return "*" + s + "*"


def fmt_assignments(items):
    if not items:
        return "Not recorded."
    return ". ".join(end_sentence(i).rstrip(".") for i in items) + "."


REPO_SOURCES = [
    "`progress-status/01-curriculum-architecture/catalogue/MASTER_CURRICULUM_CATALOGUE_v1.0.md` (controlling course identity, chapter titles, source mapping, assessment design, Parts VII, IX and XII)",
    "`progress-status/01-curriculum-architecture/MASTER-COURSE-AND-BOOK-ARCHITECTURE_v1.0.md` (principal architecture index, overlap register, pathway editions, decisions D-01…D-06)",
    "`progress-status/01-curriculum-architecture/COURSE-AND-BOOK-ARCHITECTURE-INSPECTION_v1.0.md` (decision register and authority rules)",
    "`progress-status/01-curriculum-architecture/LEARNER_PATHWAYS.md` and `pathways/AGE_BASED_ISLAMIC_LEARNING_PATHWAYS_v1.0.md` (pathway placements)",
    "`progress-status/01-curriculum-architecture/catalogue/dependency-map.md` and `catalogue/learning-outcomes.md`",
    "`progress-status/02-books-and-learning-content/books/README.md` (Books & Manuscript Catalogue: volume breakdowns, gates)",
    "`progress-status/03-scholarly-research-and-references/ISLAMIC_SOURCE_AND_SCHOLARLY_REFERENCE_FRAMEWORK_v1.0.md` and `SOURCE_VERIFICATION_POLICY.md`",
    "`progress-status/04-teaching-and-generation-toolkit/EDITORIAL_STYLE_GUIDE.md`",
    "`progress-status/05-assessment-and-quality-assurance/ASSESSMENT_FRAMEWORK.md`",
    "`progress-status/06-publishing-and-production/PRODUCTION_WORKFLOW.md`",
    "`progress-status/07-governance-and-safeguarding/SAFEGUARDING.md`",
    "`progress-status/09-progress-tracking/PENDING-WORK.md`, `course-status.md` and `ARCHITECTURE-TRACKER.md` (production state)",
]


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def section_a(cid, e):
    c = CFG[cid]
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## A. Document control\n")
    lines.append("| Field | Value |")
    lines.append("|---|---|")
    lines.append(f"| Permanent course ID | {cid} |")
    lines.append(f"| Official course title | {c['book_title']} |" if not is_ye else
                 f"| Working book title | {c['book_title']} |")
    lines.append(f"| {'Pathway' if is_ye else 'School'} | {c['school']} |")
    lines.append(f"| {'Working edition textbook' if is_ye else 'Planned core textbook'} | {italic(c['book_title'])} |")
    lines.append("| Document name | `chapters_outline.md` (consolidated chapters outline) |")
    lines.append("| Document version | 1.0 |")
    lines.append(f"| Preparation date | {PREP_DATE} |")
    lines.append("| Document status | Consolidated planning document. It is not a manuscript, not scholarly approval, and not a publication release. |")
    lines.append(f"| Repository branch / source state | `main` @ `{SOURCE_COMMIT}` (repository state inspected for this document) |")
    lines.append("")
    lines.append("**Exact source documents consulted for this consolidation**\n")
    if cid in ("A01", "A03", "A04"):
        lines.append(f"- `courses/{e['dir']}/COURSE-ARCHITECTURE_v1.0.md`")
        if os.path.exists(os.path.join(REPO, "courses", e["dir"], "README.md")):
            lines.append(f"- `courses/{e['dir']}/README.md`")
        for v in e["volumes"]:
            lines.append(f"- `courses/{e['dir']}/books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md`")
            lines.append(f"- `courses/{e['dir']}/books/VOLUME-{v['volume']:02d}/chapter-outlines/CHAPTER-01-OUTLINE.md` through "
                         f"`CHAPTER-{len(v['outlines']):02d}-OUTLINE.md` ({len(v['outlines'])} outline files)")
    elif cid == "A02":
        lines.append(f"- `courses/{e['dir']}/COURSE-ARCHITECTURE_v1.0.md` (reconciliation architecture)")
        lines.append(f"- `courses/{e['dir']}/README.md`")
        lines.append(f"- `courses/{e['dir']}/books/VOLUME-01/BOOK-SPECIFICATION-AND-TOC_v1.0.md` (reconciliation specification)")
    elif cid == "YE-02":
        lines.append("- No workspace documents exist for this edition beyond the records listed below; this planning document creates no content claims.")
    else:
        if os.path.exists(os.path.join(REPO, "courses", e["dir"], "README.md")):
            lines.append(f"- `courses/{e['dir']}/README.md`")
        lines.append(f"- `courses/{e['dir']}/BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md` (controlling chapter table for this edition)")
        lines.append(f"- `courses/{e['dir']}/YE-{cid.split('-')[1]}-COMPLETION-STATUS_v1.0.md` (current production state)")
        if os.path.exists(os.path.join(REPO, "courses", e["dir"], "chapters", "README.md")):
            lines.append(f"- `courses/{e['dir']}/chapters/README.md` (chapter index)")
        if cid == "YE-01":
            lines.append(f"- `courses/{e['dir']}/edition-drafts/README.md` (edition draft index)")
    for src in c.get("extra_sources", []):
        lines.append(f"- {src}")
    for src in REPO_SOURCES:
        lines.append(f"- {src}")
    if c.get("ms_note"):
        lines.append(f"- {c['ms_note']}")
    lines.append("")
    for note in c.get("discrepancies", []):
        lines.append(f"**Recorded discrepancy.** {note}")
        lines.append("")
    return "\n".join(lines)


def section_b(cid, e):
    c = CFG[cid]
    is_ye = cid.startswith("YE")
    adapt = ADAPT_AY[cid]
    lines = []
    lines.append("## B. Course identity and academic positioning\n")
    lines.append("| Field | Specification |")
    lines.append("|---|---|")
    lines.append(f"| Permanent course ID | {cid} |")
    lines.append(f"| {'Working book title' if is_ye else 'Official course title'} | {c['book_title']} |")
    lines.append(f"| {'Pathway' if is_ye else 'School'} | {c['school']} |")
    if is_ye:
        lines.append(f"| Parent-course alignment | {c['parent']} |")
        lines.append(f"| Placement | {c['level']} |")
        lines.append(f"| Working edition | {italic(c['book_title'])} (single-book pathway edition) |")
        n_ch = sum(len(v["outlines"]) for v in e["volumes"])
        lines.append(f"| Working chapters | {n_ch if n_ch else 'No chapter list exists'} "
                     "(the sequence in the book specification's proposed table is an editorial proposal, "
                     "not curriculum-owner approved)" if n_ch else
                     "| Working chapters | No chapter list exists (none may be invented) |")
    else:
        n_ch = sum(len(v["outlines"]) for v in e["volumes"])
        lines.append(f"| Planned core textbook | {italic(c['book_title'])} (1 planned volume) |")
        lines.append(f"| Total planned chapters | {n_ch} (numbering fixed by the Master Curriculum Catalogue) |")
    lines.append(f"| Academic level | {c['level']} |")
    lines.append(f"| Target age | {c['age']} |")
    lines.append(f"| Prerequisites | {c['prereq']} |")
    lines.append(f"| Primary discipline | {c['discipline']} |")
    lines.append("| Primary explanatory language | Urdu (Arabic for verified revealed texts; English supplementary) |")
    lines.append(f"| Current production state | {c['status']} |")
    lines.append("")
    lines.append("### Course description (verbatim)\n")
    desc = None
    if cid in ("A01", "A04"):
        desc = e["architecture"]["description"]
    elif cid in ("A02", "A03"):
        desc = e["cat"]["description"]
    elif cid == "YE-02":
        desc = ("The age-based pathways document records the purpose of this edition as "
                "'Prophetic stories and lessons' for Young Explorers (7–10), Year One, Term Two. "
                "No further description exists; none may be invented here.")
    elif cid == "YE-01":
        desc = ("یہ کتاب 7–10 سال کے بچوں کو اللہ تعالیٰ کی معرفت، توحید، ربوبیت، منتخب اسماء و صفات، "
                "تخلیق میں نشانیوں، دعا، محبت، امید، توکل، عبادت اور اچھے اعمال کا بنیادی فہم آسان اردو "
                "میں فراہم کرنے کے لیے مرتب کی جا رہی ہے۔ (کتاب کا مقصد — کتاب کی تفصیل اور مجوزہ فہرستِ "
                "ابواب، v1.0)")
    elif cid == "YE-03":
        desc = ("YE-03 بچوں کو رسول اللہ حضرت محمد ﷺ کی مبارک زندگی، آپ ﷺ کی دعوت، اہم واقعات، رحمت، "
                "سچائی، امانت، عبادت، خاندانی برتاؤ اور بہترین اخلاق سے عمر کے مطابق واقف کرانے کے لیے "
                "مرتب کی جا رہی ہے۔ (کتاب کا تعارف — کتاب کی تفصیل اور مجوزہ فہرستِ ابواب، v1.0)")
    elif cid == "YE-04":
        desc = ("This book introduces children to the basic beliefs of Islam in a carefully "
                "sequenced, age-appropriate way. It explains the difference between Islam and Iman "
                "through the Hadith of Jibril, introduces the Five Pillars of Islam and the Six "
                "Articles of Iman, and gives each belief a short, understandable chapter. (Purpose — "
                "book specification v1.0, verbatim)")
    elif cid == "YE-05":
        desc = ("This book introduces children to good character and everyday Islamic manners. It "
                "helps them recognise how values such as honesty, mercy, patience, fairness and "
                "responsibility appear in their actions, words and relationships. (Purpose — book "
                "specification v1.0, verbatim)")
    lines.append(end_sentence(desc))
    lines.append("")
    lines.append("### Educational positioning\n")
    lines.append(adapt["discipline_note"])
    lines.append("")
    if not is_ye:
        arch = e.get("architecture", {})
        pathways = arch.get("pathways") or []
        if pathways:
            lines.append("### Pathway editions mapped to this course\n")
            lines.append("| Pathway edition | Title (pathway) |")
            lines.append("|---|---|")
            for p in pathways:
                lines.append(f"| {p['id']} | {clean(p['title'])} |")
            lines.append("")
            lines.append("Pathway editions are separate age-specific books in the pathway programme; they are not additional chapters of this parent course. Their specifications live in `progress-status/02-books-and-learning-content/pathway-editions/` or in their own manuscript workspaces.")
            lines.append("")
    return "\n".join(lines)


def section_c(cid, e):
    lines = []
    lines.append("## C. Course objectives and learning outcomes\n")
    obj = out = None
    if cid in ("A01", "A04"):
        obj, out = e["architecture"]["objectives"], e["architecture"]["outcomes"]
    elif cid in ("A02", "A03"):
        obj, out = e["cat"]["objectives"], e["cat"]["outcomes"]
    elif cid == "YE-03":
        obj = ("کتاب مکمل کرنے کے بعد بچہ: مکہ مکرمہ اور مدینہ منورہ کو رسول اللہ ﷺ کی زندگی کے اہم مقامات "
               "کے طور پر پہچان سکے گا؛ آپ ﷺ کی زندگی کے بڑے ادوار کو ایک سادہ زمانی ترتیب میں بیان کر سکے گا؛ "
               "پہلی وحی، مکی دعوت، ہجرت اور مدنی زندگی کا بنیادی مفہوم سمجھ سکے گا؛ چند مستند اور منتخب "
               "واقعات سے آپ ﷺ کی سچائی، امانت، رحمت، صبر اور معافی کی مثالیں بیان کر سکے گا؛ سمجھ سکے گا کہ "
               "مسلمان عبادت صرف اللہ تعالیٰ کی کرتے ہیں اور رسول اللہ ﷺ کی اطاعت و محبت اللہ کے حکم کے مطابق "
               "کرتے ہیں؛ قرآن کی آیت، حدیث اور تاریخی بیان میں بنیادی فرق پہچان سکے گا؛ اور روزمرہ زندگی میں "
               "سچ بولنے، وعدہ پورا کرنے، دوسروں پر رحم کرنے اور ادب سے بات کرنے کی کوشش کرے گا۔ "
               "(سیکھنے کے متوقع نتائج — کتاب کی تفصیل، v1.0)")
        out = None
    elif cid == "YE-04":
        obj = ("By the end of the book, learners should be able to: explain in simple words what Islam "
               "and Iman mean in the context of the Hadith of Jibril; recognise the Five Pillars of Islam; "
               "name the Six Articles of Iman; explain at an introductory level belief in Allah, angels, "
               "revealed books, Prophets, the Last Day and Divine Decree; recognise that Prophet Muhammad ﷺ "
               "is the final Prophet and Messenger; understand that belief and good actions belong together "
               "in a Muslim's life; describe the relationship between faith, worship, responsibility and "
               "kindness; and ask basic questions about beliefs respectfully. (Learning outcomes — book "
               "specification v1.0, condensed verbatim list)")
    elif cid == "YE-05":
        obj = ("By the end of the book, learners should be able to: explain in simple words what Akhlaq "
               "and Adab mean; recognise the Prophet Muhammad ﷺ as the model of excellent character, using "
               "verified sources; give everyday examples of truthfulness, keeping promises and "
               "trustworthiness; practise respectful conduct with parents, family members, teachers and "
               "classmates; use kind words, listen carefully and avoid mockery, hurtful speech and gossip; "
               "show fairness, mercy and respect towards people, animals and shared spaces; describe simple "
               "ways to practise patience, gratitude, humility and forgiveness; recognise how anger can hurt "
               "others and identify safe ways to calm down and seek help; use basic manners in meals, visits, "
               "hospitality, public places and online communication; and make a realistic personal plan for "
               "practising one good habit at a time. (Learning outcomes — book specification v1.0)")
    lines.append("### Educational objectives (verbatim from the controlling source)\n")
    if obj:
        lines.append(end_sentence(obj))
    elif cid == "YE-02":
        lines.append("Not recorded in the workspace sources for this edition; none may be invented "
                     "here. No specification exists; see the commissioning path in Section N.")
    else:
        lines.append("Not recorded in the workspace sources for this course; none may be invented here. "
                     "The governing purpose is quoted in Section B, and the chapter-level objectives "
                     "recorded in the current drafts are listed in Section F.")
    lines.append("")
    lines.append("### Learning outcomes (verbatim from the controlling source)\n")
    if out:
        lines.append(end_sentence(out))
    elif cid == "YE-02":
        lines.append("Not separately recorded in the workspace sources for this edition; none may be "
                     "invented here. No specification exists; see the commissioning path in Section N.")
    else:
        lines.append("Not separately recorded in the workspace sources for this course; none may be "
                     "invented here. The chapter-level learning objectives in the current drafts "
                     "(Section F) and the parent course's catalogue outcomes govern.")
    lines.append("")
    lines.append("These statements are reproduced without addition where they exist. Assessable outcomes "
                 "measure knowledge, explanation, source literacy and applied understanding; they never "
                 "measure a learner's sincerity, piety or standing before Allah.")
    lines.append("")
    return "\n".join(lines)


def section_d(cid, e):
    c = CFG[cid]
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## D. Textbook and volume architecture\n")
    n_ch = sum(len(v["outlines"]) for v in e["volumes"])
    if cid == "YE-02":
        lines.append("**No book architecture exists for this edition.** No specification, manuscript, "
                     "chapter list or answer key exists; the age-based pathways document supplies only the "
                     "title, focus and placement. Nothing in this section may be invented; a qualified "
                     "specification must be commissioned first (see Section N).")
        lines.append("")
        return "\n".join(lines)
    if is_ye:
        lines.append(f"**{cid} is a single-book pathway edition.** The book is one complete edition; "
                     "no multi-volume split is proposed or exists, so no chapter-to-volume allocation "
                     "proposal (decision D-03) arises. The working chapter sequence is the specification's "
                     f"editorial proposal ({n_ch} chapters); it is not curriculum-owner approved and must "
                     "not be represented as approved.")
    elif cid == "A02":
        lines.append(f"**A02 has one planned core volume, implemented as the existing single-volume book.** "
                     "The reconciliation architecture maps the Master Curriculum Catalogue's twelve-chapter "
                     "list one-to-one onto the existing manuscripts: no chapter is added, removed or "
                     "retitled. The volume specification links the planned volume to the existing drafts.")
    else:
        lines.append(f"**{cid} has one planned core volume.** The Master Curriculum Catalogue's central "
                     "index records 1 planned volume for this course, and the volume specification "
                     "implements that plan.")
    lines.append("")
    lines.append("| # | Volume/Edition | Theme / working title | Chapters | Chapter range | Specification file | Allocation status |")
    lines.append("|---:|---|---|---:|---|---|---|")
    for v in e["volumes"]:
        theme = clean(v["spec"]["volume_theme"])
        if cid == "A02":
            theme = "Complete single-volume core textbook (implemented by the existing manuscripts)"
            rng = "chapters 1–12 (existing manuscripts)"
            specfile = "`books/VOLUME-01/BOOK-SPECIFICATION-AND-TOC_v1.0.md`"
            count = len(v["outlines"])
        elif is_ye:
            theme = "Complete single-book pathway edition"
            rng = (f"chapters 1–{len(v['outlines'])} (working sequence)" if v["outlines"] else "—")
            specfile = "`BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md`"
            count = len(v["outlines"])
        else:
            theme = v["spec"]["volume_theme"]
            pc = clean(v["spec"].get("planned_chapters") or "")
            m = re.match(r"(\d+)\s*\((.+)\)", pc)
            count = m.group(1) if m else str(len(v["outlines"]))
            rng = m.group(2).replace("of the course outline", "").strip() if m else ""
            specfile = "`books/VOLUME-01/BOOK-SPECIFICATION-AND-TOC_v1.0.md`"
        if is_ye:
            status = "Working editorial proposal — not curriculum-owner approved"
        elif cid == "A02":
            status = "Reconciliation — maps one-to-one to the catalogue (no new allocation proposed)"
        else:
            status = "Proposal — decision D-03 open"
        lines.append(f"| {v['volume']} | {ROMAN[v['volume']]} | {theme} | {count} | {rng} | {specfile} | {status} |")
    lines.append("")
    for v in e["volumes"]:
        lines.append(f"### Volume {ROMAN[v['volume']]} — {clean(v['spec']['volume_theme'])}\n")
        if is_ye:
            lines.append(f"- **Edition:** single-book pathway edition — {italic(CFG[cid]['book_title'])}.")
            lines.append(f"- **Working chapter allocation:** {len(v['outlines'])} chapters "
                         f"(chapters 1–{len(v['outlines'])} of the specification's proposed table).")
            lines.append("- **Approval status:** the chapter sequence is the specification's editorial "
                         "proposal awaiting curriculum-owner confirmation; do not represent it as approved. "
                         "No chapter may be added, removed, renumbered or retitled without a documented "
                         "curriculum-owner decision.")
        elif cid == "A02":
            lines.append(f"- **Exact textbook title:** {italic(v['spec']['book_title'])}")
            lines.append("- **Chapter allocation:** 12 chapters, mapped one-to-one onto the Master "
                         "Curriculum Catalogue's A02 chapter list (reconciliation; nothing added, removed "
                         "or retitled).")
            lines.append("- **Specification file:** `books/VOLUME-01/BOOK-SPECIFICATION-AND-TOC_v1.0.md` "
                         "(reconciliation specification linking the planned volume to the existing drafts).")
            lines.append("- **Approval status:** the reconciliation records an existing state; it does not "
                         "claim scholarly approval or publication readiness for any draft.")
        else:
            lines.append(f"- **Volume number:** {ROMAN[v['volume']]} of {ROMAN[v['volume']]}.")
            lines.append(f"- **Exact textbook title:** {italic(v['spec']['book_title'])}")
            lines.append(f"- **Chapter allocation:** {len(v['outlines'])} chapters (chapters 1–{len(v['outlines'])}).")
            lines.append(f"- **Educational purpose and thematic scope:** {clean(v['spec']['volume_theme'])} — "
                         "as named in the Books & Manuscript Catalogue §2 volume breakdown and implemented "
                         "by the volume specification.")
            lines.append("- **Specification file:** `books/VOLUME-01/BOOK-SPECIFICATION-AND-TOC_v1.0.md`.")
            lines.append("- **Approval status:** volume themes are quoted from the catalogue; the "
                         "chapter-to-volume allocation is a **new editorial proposal (decision D-03)** "
                         "awaiting curriculum-owner approval. Do not represent it as approved.")
        lines.append("")
    return "\n".join(lines)


def section_e(cid, e):
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## E. Complete course structure\n")
    if cid == "YE-02":
        lines.append("No course structure exists for this edition. No specification, manuscript, chapter "
                     "list or answer key exists; the pathways document records only the title, focus and "
                     "placement. No structure may be invented here (see Section N).")
        lines.append("")
        return "\n".join(lines)
    parts = []
    if not is_ye and cid != "A02":
        parts = e["architecture"].get("parts") or []
    if parts:
        lines.append("The course architecture groups the official chapter sequence into proposed parts:\n")
        lines.append("| Part | Title | Purpose | Chapters |")
        lines.append("|---:|---|---|---|")
        for p in parts:
            lines.append(f"| {p['part']} | {clean(p['title'])} | {clean(p['purpose'])} | {p['chapters']} |")
        lines.append("")
        if len(e["volumes"]) == 1:
            lines.append("For this single-volume course, the parts organise the one planned volume's "
                         "chapters into teaching stages; the grouping is a **new editorial proposal "
                         "(decision D-04)** awaiting curriculum-owner approval.")
        lines.append("")
        lines.append("The official chapter numbering is fixed by the Master Curriculum Catalogue and is "
                     "not changed by the parts proposal. No chapter may be added, removed, renumbered or "
                     "retitled without a documented curriculum-owner decision.")
        lines.append("")
    else:
        lines.append("No parts/units grouping has been proposed for this course in the workspace sources. "
                     "The chapters form one continuous sequence. Any future grouping would be a new "
                     "editorial proposal (decision D-04) awaiting curriculum-owner approval; none exists "
                     "to record here, and none may be invented.")
        lines.append("")
        if is_ye:
            lines.append("The working chapter numbering follows the book specification's proposed table; "
                         "it is an editorial proposal, not curriculum-owner approved, and no chapter may be "
                         "added, removed, renumbered or retitled without a documented curriculum-owner decision.")
        elif cid == "A02":
            lines.append("The chapter numbering is fixed by the Master Curriculum Catalogue's A02 chapter "
                         "list; the reconciliation architecture maps the existing manuscripts one-to-one "
                         "onto it without adding, removing or retitling any chapter.")
        lines.append("")
    lines.append("### Chapter-to-structure map\n")
    if is_ye:
        lines.append("| Chapter | Working title (verbatim from the specification) | Current status |")
        lines.append("|---:|---|---|")
    else:
        lines.append("| Chapter | Official title (catalogue, verbatim) | Part (proposed, D-04) | Volume (proposed, D-03) |")
        lines.append("|---:|---|---|---|")
    for v in e["volumes"]:
        for o in v["outlines"]:
            if is_ye:
                lines.append(f"| {o['number']:02d} | {o['title']} | {clean(o.get('status'))} |")
            elif cid == "A02":
                lines.append(f"| {o['number']:02d} | {o['title']} | — (no parts proposal exists) | Volume I (existing single-volume book) |")
            else:
                p = part_for(parts, o["number"])
                pt = f"Part {p['part']} — {clean(p['title'])}" if p else "—"
                lines.append(f"| {o['number']:02d} | {o['title']} | {pt} | Volume {ROMAN[v['volume']]} |")
    lines.append("")
    return "\n".join(lines)


def part_for(parts, n):
    for p in parts:
        rng = p["chapters"].replace("–", "-")
        m = re.match(r"^(\d+)\s*-\s*(\d+)$", rng) or re.match(r"^(\d+)$", rng)
        if m:
            lo, hi = (int(m.group(1)), int(m.group(2))) if m.lastindex == 2 else (int(m.group(1)), int(m.group(1)))
            if lo <= n <= hi:
                return p
    return None


# --- mode 1 chapter block (A01, A03, A04): mirrors builders.chapter_block ---

def chapter_block_m1(cid, e, o, v, parts, all_outlines):
    n = o["number"]
    p = part_for(parts, n)
    nxt = all_outlines[n] if n < len(all_outlines) else None
    prv = all_outlines[n - 2] if n >= 2 else None
    lines = []
    lines.append(f"### Chapter {n:02d} — {o['title']}\n")
    lines.append("**Chapter identity**\n")
    lines.append(f"- Permanent chapter number: {n}.")
    lines.append(f"- Official chapter title: \"{o['title']}\" (verbatim from the Master Curriculum Catalogue; "
                 "the trailing period in catalogue list style is not part of the title).")
    lines.append(f"- Volume assignment: Volume {ROMAN[v['volume']]} — {clean(v['spec']['volume_theme'])} "
                 "(chapter-to-volume allocation is a proposal, decision D-03 open).")
    if p:
        lines.append(f"- Part assignment: Part {p['part']} — {clean(p['title'])} (proposed grouping, "
                     "decision D-04 open).")
    lines.append(f"- Target learner: {clean(o.get('Target Learner'))}.")
    lines.append(f"- Current chapter status: {clean(o.get('Chapter Status') or 'Planned — Outline Only')}.")
    lines.append(f"- Chapter outline file: `courses/{e['dir']}/books/VOLUME-{v['volume']:02d}/chapter-outlines/"
                 f"CHAPTER-{n:02d}-OUTLINE.md`.")
    lines.append("")
    lines.append("**Educational purpose**\n")
    lines.append(end_sentence(o.get("purpose")))
    seq = []
    if n == 1:
        seq.append(f"Opens the course" + (f" and Part {p['part']} — {clean(p['title'])}" if p else ""))
        if nxt:
            seq.append(f"it establishes the ground on which Chapter {n+1} (\"{nxt['title']}\") builds")
    else:
        if prv:
            seq.append(f"Follows Chapter {n-1} (\"{prv['title']}\")")
        if nxt:
            seq.append(f"prepares the ground for Chapter {n+1} (\"{nxt['title']}\")")
    if n == len(all_outlines):
        fwd = FORWARD_AY.get(cid)
        seq.append(f"closes the course" + (f" and Part {p['part']} — {clean(p['title'])}" if p else ""))
        if fwd:
            seq.append(f"as the course's final chapter it points forward to {fwd}")
    if seq:
        first = seq[0][0].upper() + seq[0][1:]
        rest = [s if s.split(" ", 1)[0] in ("Part", "Chapter", "Volume", "As", "It", "The")
                else s[0].lower() + s[1:] for s in seq[1:]]
        lines.append("; ".join([first] + rest).rstrip(".;") + ".")
    if p:
        lines.append(f"Why it belongs here: the chapter carries its part's purpose — "
                     f"{clean(p['purpose']).rstrip('.').lower()} — within the course's discipline "
                     f"({clean(e['architecture'].get('Primary discipline'))}).")
    else:
        lines.append(f"Why it belongs here: the chapter serves the course's discipline "
                     f"({clean(e['architecture'].get('Primary discipline'))}).")
    lines.append("")
    lines.append("**Detailed content structure (topics and subtopics, verbatim from the chapter outline)**\n")
    for t in o["topics"]:
        lines.append(f"*Topic {t['n']:02d} — {t['title']}*")
        for s in t["subtopics"]:
            lines.append(f"- {s}")
        lines.append("")
    concept_terms = [t["title"] for t in o["topics"]]
    lines.append("**Key concepts and required definitions.** The central concepts of this chapter are: "
                 + "; ".join(f"\"{c}\"" for c in concept_terms)
                 + ". Each religious or technical term named in the topics and subtopics above must be "
                   "defined in standard readable Urdu at first use, with consistent Arabic transliteration "
                   "and, where needed, a brief English gloss explained on first use.")
    lines.append("")
    lines.append("**Key questions the chapter must address (verbatim from the outline)**\n")
    for q in o["key_questions"]:
        lines.append(f"- {q}")
    lines.append("")
    pa = clean(o.get("practical_application"))
    if pa:
        lines.append(f"**Practical application (verbatim from the outline).** {end_sentence(pa)}")
        lines.append("")
    lines.append("**Evidence and sources**\n")
    lines.append(f"- Qur'anic anchor areas (course-level leads, not verified chapter citations): "
                 f"{end_sentence(o.get('quran_refs'))}")
    lines.append(f"- Hadith source areas (course-level leads): {end_sentence(o.get('hadith_refs'))}")
    lines.append(f"- Classical and academic leads: {end_sentence(o.get('classical_refs')).replace('.;', ';')}")
    lines.append("- These are **source leads, not verified citations**. Before any quotation: select the "
                 "exact passage, verify against the chosen printed Mushaf and Urdu translation (for the "
                 "Qur'an), record collection, book/chapter, number, wording and grading (for Hadith), and "
                 "register the item in the chapter's preliminary source register with an honest "
                 "evidence-status label. No quotation, hadith number, grading, edition or page reference "
                 "may be supplied from memory or invented.")
    lines.append("")
    lines.append("**Teaching method**\n")
    lines.append("- Teach through the topic sequence above: introduce the key questions, define terms, "
                 "explain with verified evidence and context, apply, clarify misunderstandings, summarise "
                 "and assess.")
    lines.append(f"- Examples must suit the target learner ({clean(o.get('Target Learner'))}); use realistic "
                 "school, home, work or community scenarios and label any fictional scenario as a composite.")
    lines.append("- Age-appropriate learning activity: the practical application above is the chapter's "
                 "applied activity; where it involves personal reflection it remains optional and private.")
    lines.append("- Reflection prompts: reuse the key questions above for private reflection or guided "
                 "discussion; questions must invite thought, never shame.")
    lines.append("")
    lines.append("**Assessment**\n")
    lines.append("- Knowledge questions based on the chapter's key terms and facts.")
    lines.append("- Understanding questions based on the key questions above.")
    lines.append("- Application questions based on the practical application above.")
    lines.append("- One optional reflection prompt connecting the chapter to the learner's life (private; "
                 "never graded for sincerity).")
    lines.append("- A source-check activity where suitable (identify what a reference says and what it "
                 "does not establish).")
    lines.append("- Weightings follow the Master Curriculum Catalogue Part XII recommended distribution; "
                 "do not invent new weightings.")
    lines.append("")
    lines.append("**Visual resources**\n")
    for i, vis in enumerate(o["visuals"][:2], 1):
        lines.append(f"- Visual {i}: **{vis}** — an original, non-depictive educational visual. It should "
                     f"communicate the chapter's core content ({'; '.join(t['title'] for t in o['topics'])}) "
                     "in an accessible diagrammatic form, with Urdu labels and descriptive alt-text.")
    lines.append("- All visuals must be non-depictive of Allah, the Prophets, angels or the unseen; "
                 "original or properly licensed; accessibility-checked (alt-text, contrast, no meaning "
                 "carried by colour alone).")
    lines.append("")
    lines.append("**Chapter production requirements**\n")
    lines.append("- Urdu-first chapter manuscript following the chapter template and this outline; Arabic "
                 "only for verified revealed texts, with Urdu translation underneath; English sparingly "
                 "and explained at first use.")
    lines.append("- Separate teacher answer key with model answers, acceptable alternatives and marking "
                 "guidance.")
    lines.append("- Chapter-specific preliminary source register (repository reference-record template); "
                 "every lead marked `UNVERIFIED` until checked.")
    lines.append(f"- Two original non-depicting SVG visuals as specified above (the existing production "
                 f"standard; {e['svgs']} committed for this course so far).")
    xrefs = []
    for c_ in e["architecture"].get("cross_course", []):
        other = c_["a"] if c_["a"] != cid else c_["b"]
        xrefs.append(f"{other} ({clean(c_['topic'])})")
    fwd = FORWARD_AY.get(cid)
    xref_note = ("; ".join(xrefs) if xrefs else "none recorded in this course's architecture")
    if n == len(all_outlines) and fwd:
        xref_note += f"; forward link to {fwd.split(' (')[0]}"
    lines.append(f"- Cross-references to preserve: {xref_note}.")
    dev = o.get("development") or {}
    lines.append(f"- Current production state: manuscript — {dev.get('Full manuscript', 'Not started')}; "
                 f"source collation — {dev.get('Source collation', 'Not started')}; scholarly review — "
                 f"{dev.get('Scholarly review', 'Not started')}; educational review — "
                 f"{dev.get('Educational review', 'Not started')}; editorial review — "
                 f"{dev.get('Editorial review', 'Not started')}; publication — "
                 f"{dev.get('Publication', 'Not started')}.")
    lines.append("")
    return "\n".join(lines)


# --- mode 2 chapter block (A02, YE-01, YE-03, YE-04, YE-05) ---

def chapter_block_m2(cid, e, o, all_outlines):
    n = o["number"]
    is_ye = cid.startswith("YE")
    is_a02 = cid == "A02"
    nxt = all_outlines[n] if n < len(all_outlines) else None
    prv = all_outlines[n - 2] if n >= 2 else None
    lines = []
    display = o["title"] if is_ye else o["title"]
    lines.append(f"### Chapter {n:02d} — {display}\n")
    lines.append("**Chapter identity**\n")
    if is_a02:
        lines.append(f"- Permanent chapter number: {n} (fixed by the Master Curriculum Catalogue's A02 "
                     "chapter list; the reconciliation architecture maps the existing manuscript onto it "
                     "one-to-one, adding, removing and retitling nothing).")
        lines.append(f"- Official chapter title: \"{o['title']}\" (verbatim from the Master Curriculum "
                     "Catalogue; the trailing period in catalogue list style is not part of the title).")
        if o.get("title_ur"):
            lines.append(f"- Manuscript chapter heading (as implemented): \"{o['title_ur']}\" "
                         f"(`courses/{o['ms_file']}`).")
    else:
        lines.append(f"- Working chapter number: {n} (the sequence is the book specification's editorial "
                     "proposal, not curriculum-owner approved).")
        lines.append(f"- Working chapter title: \"{o['title']}\" (verbatim from the specification's "
                     "proposed chapter table).")
        if o.get("en_title"):
            lines.append(f"- English title (as implemented in the current draft): \"{o['en_title']}\".")
        if o.get("ms_file"):
            lines.append(f"- Current draft: `courses/{o['ms_file']}`.")
            if o.get("key_file"):
                lines.append(f"- Separate answer key: `courses/{e['dir']}/{o['key_file']}`.")
        else:
            lines.append("- Current draft: none yet (planned; see the status line below).")
            lines.append("- Separate answer key: none yet (produced with the manuscript).")
    lines.append(f"- Edition assignment: single-book edition — {italic(CFG[cid]['book_title'])}.")
    lines.append(f"- Target learner: {clean(o.get('Target Learner'))}.")
    lines.append(f"- Current chapter status: {clean(o.get('status'))}.")
    lines.append("")
    lines.append("**Educational purpose**\n")
    if o.get("focus"):
        if is_a02:
            lines.append(f"{end_sentence(o['focus'])} (the manuscript's own main-subject line, "
                         "«بنیادی موضوع», verbatim).")
        else:
            lines.append(f"{end_sentence(o['focus'])} (verbatim from the specification's proposed "
                         "chapter table).")
    else:
        lines.append("No purpose statement is recorded for this chapter in the workspace sources; "
                     "none may be invented here.")
    seq = []
    unit = "book" if is_ye else "course"
    if n == 1:
        seq.append(f"Opens the {unit}")
        if nxt:
            seq.append(f"it establishes the ground on which Chapter {n+1} (\"{nxt['title']}\") builds")
    else:
        if prv:
            seq.append(f"Follows Chapter {n-1} (\"{prv['title']}\")")
        if nxt:
            seq.append(f"prepares the ground for Chapter {n+1} (\"{nxt['title']}\")")
    if n == len(all_outlines):
        fwd = FORWARD_AY.get(cid)
        seq.append(f"closes the working chapter sequence of the {unit}")
        if fwd:
            seq.append(f"as the final chapter it points forward to {fwd}")
    if seq:
        first = seq[0][0].upper() + seq[0][1:]
        rest = [s if s.split(" ", 1)[0] in ("Part", "Chapter", "Volume", "As", "It", "The")
                else s[0].lower() + s[1:] for s in seq[1:]]
        lines.append("; ".join([first] + rest).rstrip(".;") + ".")
    lines.append(f"Why it belongs here: the chapter carries the {unit}'s purpose at its own level within "
                 f"the parent discipline ({CFG[cid]['parent'] if is_ye else CFG[cid]['discipline']}).")
    lines.append("")
    # Learning objectives
    if o.get("objectives"):
        lines.append("**Learning objectives (verbatim from the current draft)**\n")
        for ob in o["objectives"]:
            lines.append(f"- {ob}")
        lines.append("")
    else:
        lines.append("**Learning objectives**\n")
        lines.append("No learning objectives are recorded yet for this chapter in the workspace sources; "
                     "the specification's standard chapter structure requires them when the chapter is "
                     "drafted. None may be invented here.")
        lines.append("")
    # Content structure
    if o.get("sections"):
        lines.append("**Content structure (as implemented in the current draft; verbatim section "
                     "headings)**\n")
        for s in o["sections"]:
            lines.append(f"- {s}")
        lines.append("")
        lines.append("These headings are the current first draft's own structure. They remain subject to "
                     "editorial, educational and scholarly review; this consolidation records them rather "
                     "than approving them.")
        lines.append("")
    else:
        lines.append("**Content structure**\n")
        lines.append("No chapter content structure exists yet for this chapter; it must be developed "
                     "under the specification's standard chapter structure when the chapter is drafted. "
                     "Nothing may be invented here.")
        lines.append("")
    # Key questions
    lines.append("**Key questions**\n")
    lines.append("No separate planning-level key-question list is recorded for this chapter in the "
                 "workspace sources. The current draft's own comprehension questions (with the separate "
                 "teacher answer key) govern assessment; new key questions may be developed only when the "
                 "chapter is formally commissioned or reviewed — they may not be invented here.")
    lines.append("")
    # Evidence
    lines.append("**Evidence and sources**\n")
    sa = CFG[cid]["source_areas"]
    lines.append(f"- Qur'anic anchors (course-level leads, not verified chapter citations): {end_sentence(sa['quran'])}")
    lines.append(f"- Hadith source areas (course-level leads): {end_sentence(sa['hadith'])}")
    lines.append(f"- Classical and academic leads: {end_sentence(sa['scholars'])}")
    if o.get("refs"):
        lines.append("- Chapter-level references currently carried in the draft (verbatim locator lines): "
                     + " | ".join(f"«{r}»" for r in o["refs"][:6])
                     + (" | …" if len(o["refs"]) > 6 else "") + ".")
    lines.append("- These are **source leads, not verified citations**. Before any quotation: select the "
                 "exact passage, verify against the chosen printed Mushaf and Urdu translation (for the "
                 "Qur'an), record collection, book/chapter, number, wording and grading (for Hadith), and "
                 "register the item with an honest evidence-status label. No quotation, hadith number, "
                 "grading, edition or page reference may be supplied from memory or invented.")
    lines.append("")
    # Teaching method
    lines.append("**Teaching method**\n")
    lines.append("- Teach through the current draft's own sequence: introduce the question, define terms "
                 "in simple Urdu, explain with the recorded evidence and context, apply through everyday "
                 "examples, clarify misunderstandings, summarise and assess.")
    lines.append(f"- Examples must suit the target learner ({clean(o.get('Target Learner'))}); use "
                 "realistic home, school and community scenarios and label any fictional scenario as a "
                 "composite teaching example.")
    lines.append("- The chapter's own activity (in the draft) is the applied activity; where it involves "
                 "personal reflection it remains optional and private.")
    lines.append("- Reflection prompts must invite thought, never shame.")
    lines.append("")
    # Assessment
    lines.append("**Assessment**\n")
    lines.append("- Knowledge, understanding and application questions come from the current draft's own "
                 "comprehension questions and the separate teacher answer key; acceptable alternatives "
                 "are recorded there.")
    lines.append("- One optional reflection prompt connecting the chapter to the learner's life (private; "
                 "never graded for sincerity).")
    lines.append("- Weightings follow the Master Curriculum Catalogue Part XII recommended model, adjusted "
                 "for the learner's age by the educational reviewer; do not invent new weightings. "
                 "A learner's sincerity or spiritual worth is never assessed numerically.")
    lines.append("")
    # Visuals
    lines.append("**Visual resources**\n")
    if o.get("visual"):
        lines.append(f"- Original visual present for this chapter: `assets/{o['visual']}` (original "
                     "non-depictive SVG; accessibility-checked). A further original visual may be added "
                     "where it improves understanding; all visuals follow the non-depictive standard.")
    else:
        lines.append("- No visual exists yet for this chapter. Original non-depictive visuals remain to be "
                     "commissioned per the standard (non-depictive of Allah, the Prophets, angels or the "
                     "unseen; original or properly licensed; accessibility-checked with Urdu labels and "
                     "alt-text).")
    lines.append("")
    # Production requirements
    lines.append("**Chapter production requirements**\n")
    lines.append("- Urdu-first chapter manuscript (Arabic only for verified revealed texts, with the "
                 "Urdu translation underneath; English sparingly and explained at first use).")
    lines.append("- Separate teacher answer key with model answers, acceptable alternatives and marking "
                 "guidance.")
    lines.append("- Chapter references registered with honest evidence-status labels "
                 "(`UNVERIFIED` until checked); printed-source collation before any quotation.")
    if is_ye:
        fwd = FORWARD_AY.get(cid)
        lines.append(f"- Cross-references to preserve: parent-course alignment ({CFG[cid]['parent']}); "
                     "Young Explorers neighbours per the specification's relationship table"
                     + (f"; forward link to {fwd}" if n == len(all_outlines) and fwd else "") + ".")
    lines.append(f"- Current production state: {clean(o.get('status'))}.")
    lines.append("")
    return "\n".join(lines)


def section_f(cid, e):
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## F. Complete chapter-by-chapter outline\n")
    if cid == "YE-02":
        lines.append("**No chapter list exists for this edition, and none may be invented.** The edition "
                     "specification records that no specification, manuscript, chapter list or answer key "
                     "exists; the pathways document supplies only the title, focus and placement. A future "
                     "chapter list must be produced through the commissioning requirements recorded in "
                     "Section N, never by invention in a planning document.")
        lines.append("")
        return "\n".join(lines)
    all_outlines = sorted([o for v in e["volumes"] for o in v["outlines"]], key=lambda o: o["number"])
    if cid in ("A01", "A03", "A04"):
        lines.append(f"This section consolidates all {len(all_outlines)} planned chapters in their official "
                     "order. Chapter titles, purposes, learning objectives, topics, subtopics, key "
                     "questions, practical applications and visual-resource names are carried verbatim "
                     "from the individual chapter outline files; the production guidance around them is "
                     "consolidated from the repository's policies. The individual outline files remain the "
                     "controlling chapter-level source; do not use this consolidation to override them.")
    elif cid == "A02":
        lines.append(f"This section consolidates all {len(all_outlines)} chapters in their catalogue order. "
                     "Official titles are carried verbatim from the Master Curriculum Catalogue; the "
                     "manuscripts' own Urdu headings, main-subject lines, learning objectives and section "
                     "structures are carried verbatim from the current first drafts. The catalogue list and "
                     "the manuscripts remain the controlling sources; do not use this consolidation to "
                     "override them.")
    else:
        lines.append(f"This section consolidates the {len(all_outlines)} chapters of the working chapter "
                     "sequence recorded in the book specification. Working titles and per-chapter focus "
                     "lines are carried verbatim from the specification's proposed chapter table; learning "
                     "objectives and content structure are carried verbatim from the current first-draft "
                     "manuscripts where drafts exist. The specification remains the controlling source; do "
                     "not use this consolidation to override it.")
    lines.append("")
    parts = e["architecture"].get("parts") if not is_ye and cid != "A02" else None
    for v in e["volumes"]:
        lines.append(f"### Volume {ROMAN[v['volume']]} chapters ({clean(v['spec']['volume_theme'])})\n")
        for o in v["outlines"]:
            if cid in ("A01", "A03", "A04"):
                lines.append(chapter_block_m1(cid, e, o, v, parts or [], all_outlines))
            else:
                lines.append(chapter_block_m2(cid, e, o, all_outlines))
            lines.append("---\n")
    return "\n".join(lines)


def section_g(cid, e):
    c = CFG[cid]
    adapt = ADAPT_AY[cid]
    sa = c["source_areas"]
    lines = []
    lines.append("## G. Source and scholarly framework\n")
    lines.append("### Course-level source areas (leads, not verified citations)\n")
    lines.append(f"- **Qur'anic anchor passages:** {end_sentence(sa['quran'])}")
    lines.append(f"- **Hadith source areas:** {end_sentence(sa['hadith'])}")
    lines.append(f"- **Relevant scholars:** {end_sentence(sa['scholars'])}")
    lines.append(f"- **Supplementary reading:** {end_sentence(sa['supplementary'])}")
    lines.append("")
    lines.append("### Verification requirements before any manuscript use\n")
    lines.append("- Qur'anic record: surah name/number, ayah, verified Arabic text, translation with "
                 "translator and edition, tafsir references, context note, reviewer and status.")
    lines.append("- Hadith record: collection, book/chapter, hadith number with numbering edition, "
                 "narrator, verified Arabic where checked, translation and translator, grading with "
                 "grading authority, commentary, reviewer and status.")
    lines.append("- Scholarly work record: author, original title, editor/translator, publisher, edition, "
                 "year, volume, page or section, language, school/tradition and verification status; "
                 "record limitations rather than guessing page data.")
    lines.append("- Evidence-status labels: `UNVERIFIED`, `NEEDS-SCHOLAR-REVIEW`, `VERIFIED`, `REJECTED`, "
                 "`RECHECK-REQUIRED`. An AI-generated locator, online snippet or copied citation is not "
                 "verification.")
    lines.append("")
    lines.append("### Specialist review requirements\n")
    for r in adapt["specialist_reviews"]:
        lines.append(f"- {r}")
    lines.append("- Scholarly approval and educational approval are separate gates; a reviewer approves "
                 "only within their competence; no agent may self-certify religious approval.")
    lines.append("")
    lines.append("### Warnings — pending verification\n")
    for w in adapt["source_warnings"]:
        lines.append(f"- {w}")
    lines.append("- Exact printed editions of the Mushaf, Urdu translation and Hadith collections for this "
                 "course's quotations have not been locked in the workspace; nothing may be quoted until "
                 "they are.")
    lines.append("")
    return "\n".join(lines)


def section_h(cid, e):
    c = CFG[cid]
    lines = []
    lines.append("## H. Cross-course boundaries\n")
    lines.append("### Relationships recorded in this course's architecture / specification\n")
    rows = []
    if cid == "A01":
        rows = [("A01", "A02", "Allah, Tawheed and belief",
                 "A01 develops love and knowledge of Allah; A02 systematises the six articles of Iman",
                 "A01 owns the Creator's names/attributes devotional treatment; A02 owns the creedal "
                 "structure; cross-reference between them")]
    elif cid == "A02":
        rows = [("A02", "A01", "Tawheed and belief",
                 "A01 develops love and knowledge of Allah; A02 systematises the six articles",
                 "A01 owns the devotional treatment; A02 owns the creedal structure"),
                ("A02", "A03", "Islam/Iman/Ihsan",
                 "A02 deepens the articles of Iman; A03 maps the whole religion",
                 "A03 summarises the articles and links forward to A02")]
    elif cid == "A03":
        rows = [("A03", "A01", "Tawheed and belief",
                 "A01 develops love and knowledge of Allah; A03 maps the whole religion",
                 "A01 owns the devotional treatment; A03 summarises with cross-reference"),
                ("A03", "A02", "Islam/Iman/Ihsan",
                 "A02 deepens the articles of Iman; A03 maps the whole religion",
                 "A03 summarises the articles and links forward to A02"),
                ("A03", "A08", "Five pillars and worship",
                 "A03 explains the conceptual map of Islam; A08 teaches Hanafi legal practice",
                 "A03 keeps the overview chapter; A08 owns all rulings; A03 links forward to A08"),
                ("A03", "B04", "Worship and its meaning",
                 "A03 maps the dimensions of religion; B04 deepens khushu' and devotion",
                 "B04 owns the spiritual interior of worship")]
    elif cid == "A04":
        rows = [("A04", "A05", "The Qur'an",
                 "A04 covers revelation and sciences; A05 teaches thematic Tafsir",
                 "A04 owns preservation, structure and recitation; A05 owns meaning and themes")]
    elif cid == "YE-04":
        for other, resp, bound in [
            ("YE-01", "Introduction to Allah, creation, gratitude, names and attributes at child level",
             "YE-04 briefly recalls belief in Allah and cross-references YE-01; it does not repeat the "
             "full creation and names/attributes course."),
            ("YE-02", "Age-appropriate stories of selected Prophets",
             "YE-04 explains why Muslims believe in Prophets and names the principle of Prophethood; it "
             "does not retell their full stories."),
            ("YE-03", "Introductory Seerah and Shama'il",
             "YE-04 briefly introduces the finality of Prophethood and the Prophet ﷺ as Messenger; it "
             "cross-references YE-03 for the biography."),
            ("YE-05", "Akhlaq and Adab",
             "YE-04 uses short examples of honesty, kindness and responsibility but leaves detailed "
             "character education to YE-05."),
            ("YE-06", "Prayer, purification and worship practice",
             "YE-04 identifies the Five Pillars, but detailed Salah, Taharah and practice belong to YE-06."),
        ]:
            rows.append(("YE-04", other, "Pathway sequence", resp, bound))
    elif cid == "YE-05":
        for a, resp, bound in [
            ("YE-01", "Knowing Allah, creation and gratitude",
             "YE-05 may mention gratitude but does not repeat the Tawheed/creation course."),
            ("YE-02", "Selected Prophetic stories",
             "YE-05 uses short, verified moral lessons only; it does not retell full stories."),
            ("YE-03", "Seerah and Shama'il",
             "YE-05 draws on the Prophet's character with source references and cross-links to YE-03; "
             "no full Seerah retelling or depiction."),
            ("YE-04", "Basic Islamic beliefs",
             "YE-05 assumes introductory belief knowledge and does not repeat the Five Pillars or six "
             "articles of Iman."),
            ("YE-06", "Prayer, purification and worship practice",
             "YE-05 covers respectful habits around daily life but leaves worship rules and Taharah "
             "detail to YE-06."),
            ("YE-07", "Family relationships and responsibilities",
             "YE-05 introduces respect in the home but does not replace the more detailed family book."),
            ("YE-08", "Good deeds and community responsibility",
             "YE-05 introduces kindness and shared responsibility; larger service projects belong to "
             "YE-08."),
        ]:
            rows.append(("YE-05", a, "Pathway sequence", resp, bound))
    elif cid == "YE-01":
        rows = [("YE-01", "A01", "Child edition of the parent course",
                 "A01 owns the parent-course treatment of knowing Allah; the child edition teaches the "
                 "same themes at child level",
                 "The twelve-chapter child map remains a working editorial plan against A01's ten "
                 "learning themes; it does not add to or alter the parent course")]
    elif cid == "YE-03":
        rows = [("YE-03", "YE-01 / YE-02", "Pathway sequence",
                 "YE-01 taught knowing Allah and gratitude; YE-02 carries the Prophetic stories; YE-03 "
                 "focuses specifically on the life and Shama'il of the Prophet ﷺ",
                 "Concepts taught in the earlier books are recalled briefly, never re-argued in full"),
                ("YE-03", "A07 / A05", "Parent-course crosswalk",
                 "The parent Seerah course is A07 in the Master Curriculum Catalogue and A05 in the "
                 "legacy Book Catalogue",
                 "The crosswalk is unresolved (decision D-05); neither contradictory code is treated "
                 "as final here")]
    elif cid == "YE-02":
        rows = [("YE-02", "A07 / A05", "Parent-course crosswalk (Prophetic stories)",
                 "The parent Seerah/Prophetic-studies course is A07 in the Master Curriculum Catalogue "
                 "and A05 in the legacy Book Catalogue",
                 "No parent-course code has been confirmed for this edition; nothing may be asserted "
                 "until the crosswalk is resolved")]
    if rows:
        lines.append("| This course | Other course | Shared topic | Difference in purpose | Recommended treatment |")
        lines.append("|---|---|---|---|---|")
        for a, b, topic, purpose, treat in rows:
            lines.append(f"| {a} | {b} | {clean(topic)} | {clean(purpose)} | {clean(treat)} |")
    else:
        lines.append("No course-specific overlap row is recorded in this course's sources; the "
                     "curriculum-wide ownership rules below still apply.")
    lines.append("")
    if cid in OVERLAP_AY:
        pair, purpose, treat = OVERLAP_AY[cid]
        lines.append("### Master architecture overlap register\n")
        lines.append(f"- Pair **{pair}**: {purpose}. Treatment: {treat}.")
        lines.append("")
    if cid in OWNERSHIP_AY:
        subject, home, secondary, boundary = OWNERSHIP_AY[cid]
        lines.append("### Subject ownership (Master Curriculum Catalogue Part IX)\n")
        sec = "none recorded" if secondary in ("—", "") else secondary
        lines.append(f"- Subject **{subject}**: primary home — {home}; secondary application — {sec}; "
                     f"boundary — {boundary}.")
        lines.append("")
    lines.append("### Dependency relationships (catalogue Part VII)\n")
    lines.append(f"- Prerequisites: {c['prereq']}.")
    fwd = FORWARD_AY.get(cid)
    if fwd:
        lines.append(f"- Successor link: {fwd}.")
    else:
        lines.append("- No successor course is drawn for this course in the catalogue's dependency map.")
    lines.append("")
    lines.append("### Editorial rule against duplication\n")
    lines.append("1. A shared source's approved reference record remains central. 2. The complete scholarly "
                 "explanation belongs to the primary course. 3. Other courses summarise the relevant "
                 "principle. 4. Different interpretations must not be silently introduced. 5. Cross-references "
                 "must identify the primary course and chapter. When writing any chapter of this course, "
                 "summarise material owned elsewhere and link to it rather than duplicating its full "
                 "treatment.")
    lines.append("")
    return "\n".join(lines)


def section_i():
    lines = []
    lines.append("## I. Teaching and language requirements\n")
    lines.append("The project's Urdu-first editorial standard applies to every chapter of this course:\n")
    lines.append("- Main explanation in readable, standard Urdu: short, coherent paragraphs, natural "
                 "contemporary phrasing, descriptive headings.")
    lines.append("- Arabic for religious texts, with properly verified text, correct orthography, and the "
                 "Urdu translation underneath the Arabic when included.")
    lines.append("- English used sparingly, only for essential technical terms, and explained in Urdu at "
                 "first use; a consistent English glossary supports the terminology.")
    lines.append("- Consistent Arabic transliteration across the whole book.")
    lines.append("- Predictable teaching sequence: introduce the question, define terms, explain the "
                 "concept, present verified evidence and context, explain relevant scholarship, apply, "
                 "clarify common misunderstandings, summarise, assess.")
    lines.append("- Distinguish Qur'anic text, Hadith text, translation, paraphrase, commentary, juristic "
                 "inference, recognised disagreement and personal reflection; quotation marks only for "
                 "verified exact wording.")
    lines.append("- Respectful, non-shaming teaching language; questions invite reflection rather than "
                 "humiliation; examples suit the learner's age and circumstances without assumptions about "
                 "family structure, income, health or ability.")
    lines.append("- Accessible formatting: short tables, readable font sizes, alt text for informative "
                 "images, high contrast, and right-to-left layout tested for Urdu and Arabic in final "
                 "document formats; never rely on colour alone.")
    lines.append("")
    return "\n".join(lines)


def section_j():
    lines = []
    lines.append("## J. Religious and factual accuracy requirements\n")
    lines.append("Follow the repository's Source Verification Policy without exception. Never:\n")
    lines.append("- Fabricate Qur'anic or Hadith quotations.")
    lines.append("- Invent references, hadith numbers, gradings, editions or page numbers.")
    lines.append("- Treat unverified narrations as established.")
    lines.append("- Attribute invented dialogue or stories to Prophets, Companions or scholars.")
    lines.append("- Present cultural customs as religious obligations without evidence.")
    lines.append("- Present disputed interpretations as universally agreed; record recognised scholarly "
                 "differences where they exist.")
    lines.append("- Claim scholarly approval without recorded human evidence.")
    lines.append("")
    lines.append("Use the project's evidence-status labels — `UNVERIFIED`, `NEEDS-SCHOLAR-REVIEW`, "
                 "`VERIFIED`, `REJECTED`, `RECHECK-REQUIRED` — in every source record. Mark research gaps "
                 "honestly; never fill a bibliographic gap by assumption.")
    lines.append("")
    return "\n".join(lines)


def section_k(cid, e):
    adapt = ADAPT_AY[cid]
    lines = []
    lines.append("## K. Safeguarding and sensitivity requirements\n")
    lines.append("The repository's safeguarding policy applies to the whole course. Core safeguards:\n")
    lines.append("- No humiliation, threats, coercion or public shaming as teaching methods.")
    lines.append("- No normalisation of domestic abuse, child abuse, forced marriage, exploitation or "
                 "neglect.")
    lines.append("- Do not instruct a child to keep unsafe secrets from trusted adults.")
    lines.append("- Do not ask learners to disclose personal trauma or family conflict in group settings.")
    lines.append("- Age-appropriate language and clear signposting of trusted-adult support.")
    lines.append("- Privacy: collect the minimum personal data in any future digital product; reflection "
                 "records are private and optional.")
    lines.append("- Islamic educational content is not a substitute for medical, psychological, legal or "
                 "emergency assistance, and must say so where relevant.")
    lines.append("")
    lines.append("### Chapters and topics requiring particular care in this course\n")
    for title, note in adapt["sensitive"]:
        lines.append(f"- **{title}** — {note}")
    lines.append("")
    lines.append("Sensitive subjects (where present in this course) must be scoped by developmental stage "
                 "and reviewed by qualified scholars together with safeguarding and education professionals "
                 "before publication.")
    lines.append("")
    return "\n".join(lines)


def section_l(cid, e):
    c = CFG[cid]
    lines = []
    lines.append("## L. Assessment and final evaluation\n")
    lines.append("### Chapter-level (formative) assessment\n")
    lines.append("- Each chapter offers review questions with one task per question: short knowledge and "
                 "comprehension checks, a source-identification or source-context activity where relevant, "
                 "a realistic application task, and at least one optional reflection prompt.")
    lines.append("- Marking criteria are explained; acceptable alternative phrasings are provided for open "
                 "answers; factual errors are distinguished from recognised differences of opinion.")
    lines.append("- Assessment measures knowledge, comprehension, source literacy, reasoning and practical "
                 "understanding — never sincerity, piety or the learner's relationship with Allah; no "
                 "compulsory disclosure of private practice, health or family circumstances.")
    lines.append("")
    lines.append("### Course-level assessment components (verbatim from the controlling source)\n")
    if cid in ("A01", "A04"):
        pa = e["architecture"].get("practical_assignments")
        fa = e["architecture"].get("final_assessment")
    elif cid in ("A02", "A03"):
        pa = ". ".join(end_sentence(p).rstrip(".") for p in (e["cat"]["practical"] or [])) + "."
        fa = e["cat"]["final"]
    else:
        pa, fa = c["practical"], c["final"]
    lines.append(f"- **Practical assignments:** {end_sentence(pa) if pa and not pa.endswith('..') else clean(pa)}")
    lines.append(f"- **Final assessment:** {end_sentence(fa)}")
    lines.append("")
    lines.append("### Recommended weightings (Master Curriculum Catalogue Part XII — proposed model)\n")
    lines.append("| Assessment component | Suggested weighting |")
    lines.append("|---|---:|")
    lines.append("| Understanding and written examination | 25% |")
    lines.append("| Source and reference exercises | 20% |")
    lines.append("| Practical assignments | 20% |")
    lines.append("| Reflection and learning portfolio | 15% |")
    lines.append("| Research, presentation or project | 20% |")
    lines.append("")
    lines.append("These are the catalogue's suggested weightings, to be adjusted for subject and learner "
                 "age by the educational reviewer; do not invent arbitrary alternatives. A learner's level "
                 "of personal Iman or spiritual sincerity must never be assessed numerically.")
    lines.append("")
    lines.append("### Suggested portfolio components\n")
    lines.append("A learner portfolio for this course can assemble the chapter reflection entries (private, "
                 "selected by the learner), the practical assignment outputs listed above, and the final "
                 "assessment components. Portfolio evidence must never require exposing private religious "
                 "practice or personal circumstances.")
    lines.append("")
    return "\n".join(lines)


def section_m(cid, e):
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## M. Production checklist (reusable, for every chapter of this course)\n")
    if cid == "YE-02":
        lines.append("No production is possible yet. The commissioning path recorded in the edition "
                     "specification is:\n")
        lines.append("1. **Commission a qualified specification** defining audience, outcomes and scope, "
                     "derived from the parent course's architecture (Prophetic stories and lessons).")
        lines.append("2. **Produce an original chapter outline** appropriate to the pathway age band — "
                     "pathway editions are new books, not shortened adult manuscripts (pathway editorial "
                     "rule).")
        lines.append("3. **Pass the full publication gates** of the Books & Manuscript Catalogue §8 "
                     "without exception.")
        lines.append("4. **Replace the placeholder edition specification** with the manuscript workspace's "
                     "own documents when commissioned; this planning document must then be regenerated.")
        lines.append("")
        lines.append("Until then, nothing may be written into this workspace that claims content, sources, "
                     "review or approval that does not exist.")
        lines.append("")
        return "\n".join(lines)
    lines.append("Work through this checklist before, during and after drafting each chapter:\n")
    if cid in ("A01", "A03", "A04"):
        lines.append("1. **Read the exact individual chapter outline** "
                     f"(`courses/{e['dir']}/books/VOLUME-01/chapter-outlines/CHAPTER-XX-OUTLINE.md`) "
                     "together with this consolidation, the course architecture, the volume specification, "
                     "the source framework and the pending-work records.")
    elif cid == "A02":
        lines.append("1. **Read the current chapter manuscript and its outline context** "
                     f"(`courses/{e['dir']}/chapters/CHAPTER-XX-*.md` with its answer key in `assessments/`) "
                     "together with this consolidation, the reconciliation architecture, the catalogue "
                     "block and the central pending-work tracker.")
    else:
        lines.append("1. **Read the book specification's chapter table and the current draft** "
                     f"(`courses/{e['dir']}/BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md` and "
                     "`courses/{e['dir']}/chapters/CHAPTER-XX-*.md`) together with this consolidation, the "
                     "completion record and the central pending-work tracker.")
    if is_ye:
        lines.append("2. **Confirm the working chapter title and number** against the specification's "
                     "proposed table; do not retitle, renumber or reorder without a documented "
                     "curriculum-owner decision.")
    else:
        lines.append("2. **Confirm the official chapter title and number** against the Master Curriculum "
                     "Catalogue; do not retitle, renumber or reorder.")
    lines.append("3. **Identify every religious claim needing evidence**; open or create the chapter's "
                 "preliminary source register and record all leads with provisional status "
                 "(`UNVERIFIED`).")
    lines.append("4. **Confirm editions**: the exact printed Mushaf, Urdu translation and Hadith numbering "
                 "editions for this chapter's quotations; never fill missing bibliographic data by "
                 "assumption.")
    lines.append("5. **Maintain the Urdu-first manuscript** per the chapter template and editorial style "
                 "guide; keep unverified items out of direct quotation; label research gaps.")
    lines.append("6. **Maintain the separate teacher answer key** with model answers, acceptable "
                 "alternatives and marking guidance.")
    lines.append("7. **Produce original non-depictive SVG visuals** matching the chapter's visual needs, "
                 "with Urdu labels and alt-text guidance.")
    lines.append("8. **Run the review sequence**: source collation, language proofreading (Urdu and "
                 "Arabic, RTL layout), educational review, accessibility review, safeguarding review, "
                 "specialist scholarly review.")
    lines.append("9. **Update status records**: chapter status, chapter index, course README, progress "
                 "dashboard and pending-work tracker — without implying scholarly approval or publication.")
    lines.append("10. **Commit to `main`**, read the committed files back, and confirm the commit.")
    lines.append("")
    lines.append("### Chapter acceptance checklist\n")
    lines.append("- [ ] Exact chapter title and number match the controlling source.")
    lines.append("- [ ] Purpose, objectives and content structure preserved (or the change documented).")
    lines.append("- [ ] Cross-course boundaries respected; owned material summarised with cross-references.")
    lines.append("- [ ] Urdu primary; Arabic and English use controlled; transliteration consistent.")
    lines.append("- [ ] No invented Qur'anic text, Hadith, translation, narrator, grading, attribution, "
                 "page or edition.")
    lines.append("- [ ] Every source lead carries an honest verification state.")
    lines.append("- [ ] Disputed and specialist questions flagged for qualified review.")
    lines.append("- [ ] Optional practices not converted into obligations.")
    lines.append("- [ ] Assessment measures learning, not spirituality; reflection private and non-coercive.")
    lines.append("- [ ] Separate answer key complete and traceable.")
    lines.append("- [ ] Original non-depictive SVGs delivered with accessibility support.")
    lines.append("- [ ] Safeguarding requirements of Section K applied.")
    lines.append("- [ ] Status and review claims accurate; all files read back after commit.")
    lines.append("")
    return "\n".join(lines)


def section_n(cid, e):
    c = CFG[cid]
    adapt = ADAPT_AY[cid]
    is_ye = cid.startswith("YE")
    lines = []
    lines.append("## N. Pending decisions and unresolved matters\n")
    lines.append("The following remain open. None of them is settled by the existence of this planning "
                 "document:\n")
    lines.append("| Item | Current state | Required action |")
    lines.append("|---|---|---|")
    if cid in ("A01", "A04"):
        lines.append("| D-03 — chapter-to-volume allocation | Open; the single-volume allocation in the "
                     "volume specification is an editorial proposal | Curriculum owner to approve, revise "
                     "or reject the allocation. |")
        lines.append(f"| D-04 — parts/units grouping ({len(e['architecture'].get('parts') or [])} parts) | "
                     "Open; the parts grouping is an editorial proposal | Curriculum owner to approve, "
                     "revise or reject the grouping. |")
    elif cid == "A02":
        lines.append("| D-03 — chapter-to-volume allocation | No allocation proposal exists: the course is "
                     "a single-volume book implemented by the existing manuscripts | None required unless "
                     "a multi-volume split is ever proposed (a new owner decision). |")
        lines.append("| D-04 — parts/units grouping | No parts proposal exists; the chapters form one "
                     "continuous sequence | Any future grouping is a new owner decision. |")
    elif cid == "A03":
        lines.append("| D-03 — chapter-to-volume allocation | No allocation proposal exists: the course is "
                     "a single-volume book | Any future split is a new owner decision. |")
        lines.append("| D-04 — parts/units grouping | No parts proposal exists; the chapters form one "
                     "continuous sequence | Any future grouping is a new owner decision. |")
    else:
        lines.append("| D-03 — chapter-to-volume allocation | Not applicable: single-book pathway edition; "
                     "no multi-volume split is proposed | None required unless a split is ever proposed "
                     "(a new owner decision). |")
        lines.append("| D-04 — parts/units grouping | No parts proposal exists; the chapters form one "
                     "continuous working sequence | Any future grouping is a new owner decision. |")
    if cid in ("YE-02", "YE-03", "YE-04"):
        lines.append("| D-05 — parent-course crosswalk | Open (A07 in the Master Curriculum Catalogue vs "
                     "A05 in the legacy Book Catalogue); no contradictory code is treated as final | "
                     "Curriculum owner to resolve or formally record the crosswalk. |")
    lines.append("| D-06 — scholarly review of content before manuscript treatment as reviewed | Open; no "
                 "scholarly review recorded for this course's subject matter | Obtain the specialist "
                 "reviews listed in Section G before any chapter is treated as reviewed. |")
    lines.append("| Exact printed Mushaf and Urdu translation edition | Not locked in this workspace | "
                 "Record the selected edition, publisher and printing before any quotation. |")
    lines.append("| Hadith printed editions and numbering systems | Not locked in this workspace | Record "
                 "the exact editions and numbering used by the reference register. |")
    lines.append("| Assigned scholarly reviewers | Not assigned | Confirm the approved scholarly "
                 "orientation and named reviewers for this course. |")
    for item in adapt["pending"]:
        lines.append(f"| {item} | Open | Resolve through the owner, reviewers or production workflow as "
                     "appropriate. |")
    lines.append("")
    lines.append("Current production state of this course: " + end_sentence(c["status"])
                 + " Architecture, specifications and outlines are planning only; existing manuscripts are "
                 "first editorial drafts. No scholarly approval or publication status may be claimed for "
                 "any part of this course from the existence of the documents alone.")
    lines.append("")
    return "\n".join(lines)


def generate(cid, e):
    c = CFG[cid]
    is_ye = cid.startswith("YE")
    n_ch = sum(len(v["outlines"]) for v in e["volumes"])
    parts = []
    parts.append(f"# {cid} — Consolidated Chapters Outline\n")
    parts.append(f"## {c['book_title']}\n")
    if cid == "YE-02":
        ch_line = "**Working chapters:** none — no chapter list exists (none may be invented)"
    elif is_ye:
        ch_line = f"**Working chapters:** {n_ch} across 1 edition (specification proposal — not curriculum-owner approved)"
    else:
        ch_line = f"**Planned core textbook:** {italic(c['book_title'])} (1 planned volume) · **Planned chapters:** {n_ch} across 1 volume(s)"
    parts.append(f"**{'Pathway' if is_ye else 'School'}:** {c['school']} · {ch_line}\n")
    if cid == "YE-02":
        ctrl_sentence = ("No chapter list exists for this edition, and none may be invented. ")
        tail = ("This is the course-level planning reference for this edition; until a qualified "
                "specification is commissioned (see Section N), no drafting may begin.\n")
    else:
        ctrl = ("the Master Curriculum Catalogue v1.0" if not is_ye else
                "the book specification's proposed chapter table (itself an editorial proposal, not "
                "curriculum-owner approved)")
        ctrl_sentence = (f"Chapter titles are quoted verbatim from {ctrl} "
                         "and are unchanged by this document. ")
        tail = ("This is the course-level planning reference that a future writing agent must "
                "consult, together with the course architecture, the book specification, the "
                "individual chapter outline or current draft, the source framework and the "
                "pending-work records, before drafting any chapter.\n")
    parts.append("> **Status:** consolidated planning document — not a manuscript, not scholarly "
                 "approval, not a publication release. " + ctrl_sentence + tail)
    parts.append("---\n")
    parts.append(section_a(cid, e))
    parts.append(section_b(cid, e))
    parts.append(section_c(cid, e))
    parts.append(section_d(cid, e))
    parts.append(section_e(cid, e))
    parts.append(section_f(cid, e))
    parts.append(section_g(cid, e))
    parts.append(section_h(cid, e))
    parts.append(section_i())
    parts.append(section_j())
    parts.append(section_k(cid, e))
    parts.append(section_l(cid, e))
    parts.append(section_m(cid, e))
    parts.append(section_n(cid, e))
    parts.append("---\n")
    parts.append(f"**End of {cid} Consolidated Chapters Outline — Version 1.0 ({PREP_DATE}).**\n")
    return "\n".join(parts)


YE02_README = """# YE-02 — The Beautiful Stories of the Prophets (planned)

**Status: Planned — no manuscript and no chapter outline exists.**

This workspace holds the course-level planning reference for the Young Explorers
Year One, Term Two edition (Prophetic stories and lessons, ages 7–10). The only
existing records for this edition are the pathways-document entry and the
placeholder edition specification:

- [Edition specification](../../progress-status/02-books-and-learning-content/pathway-editions/YE-02-EDITION-SPECIFICATION_v1.0.md)
- [Age-Based Learning Pathways](../../progress-status/01-curriculum-architecture/pathways/AGE_BASED_ISLAMIC_LEARNING_PATHWAYS_v1.0.md)
- [Consolidated chapters outline](./chapters_outline.md)

No chapter list, specification, manuscript or answer key exists yet; nothing may
be invented until a qualified specification is commissioned. This README claims
nothing further.
"""


# ---------------------------------------------------------------------------
# Audit
# ---------------------------------------------------------------------------

def audit_all(root, data):
    failures = []
    report = []
    report.append("| Course | Expected chapters | Chapters covered | Files | Audit |")
    report.append("|---|---:|---:|---:|---|")
    cat = catalogue_a_blocks()
    for cid in COURSE_IDS:
        path = os.path.join(root, "courses", CFG[cid]["dir"], "chapters_outline.md")
        problems = []
        if not os.path.exists(path):
            failures.append(f"{cid}: chapters_outline.md missing")
            report.append(f"| {cid} | {EXPECTED_CHAPTERS[cid]} | — | 0 | MISSING |")
            continue
        text = open(path, encoding="utf-8").read()
        # sections
        for sec in "ABCDEFGHIJKLMN":
            if f"## {sec}. " not in text:
                problems.append(f"Section {sec} missing")
        # honesty needles
        for label in ["UNVERIFIED", "NEEDS-SCHOLAR-REVIEW", "VERIFIED", "REJECTED", "RECHECK-REQUIRED"]:
            if label not in text:
                problems.append(f"evidence label {label} missing")
        if "not scholarly approval" not in text:
            problems.append("status honesty line missing")
        if "curriculum-owner" not in text and "curriculum owner" not in text.lower():
            problems.append("owner-decision language missing")
        if re.search(r"D-0[34][^.]*approved by (the )?(curriculum )?owner", text, re.I):
            problems.append("D-03/D-04 described as owner-approved")
        if "## H. Cross-course boundaries" not in text:
            problems.append("Section H missing")
        if "## I. Teaching and language requirements" not in text or "Urdu" not in text:
            problems.append("Section I Urdu-first missing")
        if "## K. Safeguarding and sensitivity requirements" not in text or \
                "No humiliation, threats, coercion" not in text:
            problems.append("Section K safeguarding missing")
        if "none may be invented" not in text.lower() and cid == "YE-02":
            problems.append("invention guardrail missing")
        # chapters
        heads = re.findall(r"^### Chapter (\d+) — (.+)$", text, re.M)
        ch_map = {}
        for h, t in heads:
            n = int(h)
            if n in ch_map:
                problems.append(f"duplicated chapter {n}")
            ch_map[n] = t.strip()
        # expected titles
        if cid in ("A01", "A02", "A03", "A04"):
            expected = cat[cid]["chapters"]
        elif cid == "YE-02":
            expected = []
        else:
            d = os.path.join(root, "courses", CFG[cid]["dir"])
            table = ye_spec_table(os.path.join(d, "BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md"),
                                  cid in ("YE-04", "YE-05"))
            expected = [(r["n"], r["title"]) for r in table]
        if len(heads) != len(expected):
            problems.append(f"chapter count {len(heads)} != expected {len(expected)}")
        for n, t in expected:
            if n not in ch_map:
                problems.append(f"chapter {n} missing")
            elif ch_map[n].strip() != t.strip():
                problems.append(f"chapter {n} title mismatch: {ch_map[n]!r} != {t!r}")
        # per-chapter needles
        if cid in ("A01", "A03", "A04"):
            needles = ["**Chapter identity**", "**Educational purpose**",
                       "Detailed content structure", "Key questions", "**Evidence and sources**",
                       "**Teaching method**", "**Assessment**", "**Visual resources**",
                       "**Chapter production requirements**", "Visual 1:", "Visual 2:"]
        elif cid == "YE-02":
            needles = []
        else:
            needles = ["**Chapter identity**", "**Educational purpose**",
                        "Current chapter status", "Learning objectives", "**Evidence and sources**",
                        "**Teaching method**", "**Assessment**", "**Visual resources**",
                        "**Chapter production requirements**"]
        for n, _t in expected:
            block = re.search(rf"### Chapter {n:02d} — .*?\n(.*?)(?=\n### Chapter |\n---\n|\Z)",
                              text, re.S)
            if not block:
                problems.append(f"chapter {n} block unreadable")
                continue
            b = block.group(1)
            for needle in needles:
                if needle not in b:
                    problems.append(f"chapter {n}: '{needle}' missing")
                    break
        if cid == "YE-02":
            if heads:
                problems.append("YE-02 must contain no chapter blocks")
            if "No chapter list exists" not in text:
                problems.append("YE-02 no-chapter-list statement missing")
            if "Planned — no manuscript and no chapter outline exists" not in text:
                problems.append("YE-02 planned status missing")
        report.append(f"| {cid} | {len(expected)} | {len(heads)} | 1 | "
                      + ("OK" if not problems else "; ".join(problems[:3])
                         + ("…" if len(problems) > 3 else "") + " |"))
        if problems:
            failures.append(f"{cid}: " + "; ".join(problems))
    # global sanity: the 26 existing outlines must remain untouched
    found26 = len(glob.glob(os.path.join(root, "courses", "*", "chapters_outline.md")))
    if found26 != 26 + len(COURSE_IDS):
        failures.append(f"expected {26 + len(COURSE_IDS)} chapters_outline.md files, found {found26}")
    tot_exp = sum(EXPECTED_CHAPTERS[c] for c in COURSE_IDS)
    tot_got = sum(len(re.findall(r"^### Chapter \d+ — ", open(os.path.join(
        root, "courses", CFG[c]["dir"], "chapters_outline.md"), encoding="utf-8").read(), re.M))
        for c in COURSE_IDS)
    report.append(f"| **Total** | **{tot_exp}** | **{tot_got}** | **{len(COURSE_IDS)}** | — |")
    return (not failures), report, failures


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print(f"Repository root: {REPO}")
    print(f"Source commit: {SOURCE_COMMIT}")
    data = gather(REPO)
    for cid in COURSE_IDS:
        out_dir = os.path.join(REPO, "courses", CFG[cid]["dir"])
        if not os.path.isdir(out_dir):
            os.makedirs(out_dir)
            print(f"  created workspace courses/{CFG[cid]['dir']}")
        doc = generate(cid, data[cid])
        out_path = os.path.join(out_dir, "chapters_outline.md")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(doc)
        print(f"  wrote courses/{CFG[cid]['dir']}/chapters_outline.md "
              f"({doc.count(chr(10)) + 1} lines)")
        if cid == "YE-02":
            with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
                f.write(YE02_README)
            print(f"  wrote courses/{CFG[cid]['dir']}/README.md")
    ok, report, failures = audit_all(REPO, data)
    print()
    print("\n".join(report))
    print()
    if ok:
        print(f"AUDIT PASSED: all checks green for all {len(COURSE_IDS)} documents.")
    else:
        print(f"AUDIT FAILED ({len(failures)} courses with problems):")
        for f_ in failures:
            print(" -", f_)
        sys.exit(1)


if __name__ == "__main__":
    main()
