#!/usr/bin/env python3
"""Generate chapters_outline.md for the 26 courses B03-E07.

Reads scripts/courses_data.json (parsed course architectures, volume specs and
chapter outlines) and scripts/adaptations.py (per-course discipline guidance),
and writes one consolidated chapters_outline.md at each course root with the
required sections A-N.

Chapter titles, purposes, objectives, topics, key questions, practical
applications and visual-resource names are carried verbatim from the existing
chapter outline files. Nothing religious is invented.
"""
import json
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adaptations import ADAPT, FORWARD_LINKS

DATA_PATH = "/home/z/my-project/scripts/courses_data.json"
OUT_ROOT = "/home/z/my-project/courses"
SOURCE_COMMIT = "320ef87"
PREP_DATE = "19 December 2026"

COURSE_IDS = ["B03", "B04", "B05", "B06",
              "C01", "C02", "C03", "C04", "C05", "C06", "C07",
              "D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08",
              "E01", "E02", "E03", "E04", "E05", "E06", "E07"]

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}

# Part IX ownership rows (Master Curriculum Catalogue) relevant per course ID.
OWNERSHIP = {
    "B03": ("Tazkiyah", "B03", "B04, C", "B owns spiritual purification"),
    "B04": ("Islamic spirituality", "B03, B04", "—", "B03 owns purification of the heart; B04 owns devotional practice"),
    "B05": ("Youth education", "B05, B06, C05", "—", "B05 owns youth identity and development"),
    "B06": ("Youth education", "B05, B06, C05", "—", "B06 owns emotional maturity within youth education"),
    "C01": ("Marriage", "C01, C02", "B, D", "C owns marital Fiqh and relationships"),
    "C02": ("Marriage", "C01, C02", "B, D", "C owns marital Fiqh and relationships"),
    "C03": ("Parenting", "C03–C05", "B, E", "C owns detailed family education"),
    "C04": ("Parenting", "C03–C05", "B, E", "C owns detailed family education"),
    "C05": ("Parenting", "C03–C05", "B, E", "C owns detailed family education"),
    "C06": ("Women's education", "C06", "E05", "C covers personal education and rights; E05 covers scholarly history"),
    "C07": ("Men's responsibilities", "C07", "B, E", "C owns gender-specific educational material"),
    "D01": ("Tawheed (applications)", "A01, A02", "D01, D04", "Core theology belongs to A; contemporary applications belong to D"),
    "D02": ("Science", "D02", "E04", "D teaches scientific methods; E studies historical development"),
    "D03": ("Philosophy", "D03", "D01, D04", "D03 owns formal philosophical reasoning"),
    "D04": ("Contemporary challenges", "D04, D05, D06, D07, D08", "—", "D04 owns faith questions and doubt resolution"),
    "D05": ("Digital ethics", "D05", "B, C", "D05 owns technology and digital responsibilities"),
    "D06": ("Contemporary challenges", "D04, D05, D06, D07, D08", "—", "D06 owns applied ethics of technology, environment and human life"),
    "D07": ("Economics", "D07", "C, E", "D owns commercial and economic ethics"),
    "D08": ("Comparative religion", "D08", "—", "D08 owns comparative religion and interfaith methodology"),
    "E01": ("History", "E01–E03", "A07", "A07 focuses on Prophetic biography; E owns broader historical development"),
    "E02": ("History / Islamic civilisation", "E01–E03; E02, E04", "A07", "E02 owns dynastic and societal history; E04 owns civilisation survey"),
    "E03": ("History", "E01–E03", "A07", "E owns broader historical development"),
    "E04": ("Islamic civilisation", "E02, E04", "—", "E04 owns the civilisation-achievements survey"),
    "E05": ("Muslim intellectual history", "E05", "—", "E05 owns scholarly biographies and intellectual heritage"),
    "E06": ("Leadership", "E06", "B, C, E07", "E06 owns governance and leadership theory"),
    "E07": ("Service and future development", "E07", "—", "E07 owns forward-looking application; E06 owns institutions"),
}

# Master architecture cross-course overlap register rows mentioning each course.
OVERLAP_REGISTER = {
    "B04": ("A03 | B04", "A03 maps the dimensions of religion; B04 deepens khushu' and devotion", "B04 owns the spiritual interior of worship; A03 summarises with cross-reference"),
    "B03": ("B03 | B04", "B03 purifies the heart; B04 disciplines worship", "B03 owns diseases of the heart; B04 owns devotional practice; each links to the other"),
    "C05": ("B01 | C05", "B01 educates the learner's own character; C05 trains parents to tarbiyah", "C05 owns the parenting application; B01 links to it"),
    "C01": ("C01 | C02", "C01 prepares for marriage; C02 builds married life", "C01 owns selection, contract and preparation; C02 owns the ongoing partnership"),
    "C02": ("C01 | C02", "C01 prepares for marriage; C02 builds married life", "C01 owns selection, contract and preparation; C02 owns the ongoing partnership"),
    "C03": ("C03 | C04", "C03 is the parenting journey of the child; C04 is motherhood and fatherhood as vocations", "C03 owns development stages; C04 owns the parental roles; shared sources centrally registered"),
    "C04": ("C03 | C04", "C03 is the parenting journey of the child; C04 is motherhood and fatherhood as vocations", "C03 owns development stages; C04 owns the parental roles; shared sources centrally registered"),
    "D02": ("D02 | E04", "D02 discusses epistemology and method; E04 surveys civilisation's achievements", "E04 owns the historical survey; D02 owns the worldview and method discussion; D02 links to E04"),
    "E04": ("D02 | E04", "D02 discusses epistemology and method; E04 surveys civilisation's achievements", "E04 owns the historical survey; D02 owns the worldview and method discussion; D02 links to E04"),
    "D05": ("D05 | D06", "D05 guides personal digital conduct; D06 analyses broader ethical questions", "D05 owns the believer's online life; D06 owns AI, environment and bioethics analysis"),
    "D06": ("D05 | D06", "D05 guides personal digital conduct; D06 analyses broader ethical questions", "D05 owns the believer's online life; D06 owns AI, environment and bioethics analysis"),
    "D03": ("D04 | D03", "D04 answers doubts pastorally; D03 teaches reasoning and philosophy", "D03 owns logic and philosophers; D04 owns doubt-resolution pathways; cross-reference on ideologies"),
    "D04": ("D04 | D03", "D04 answers doubts pastorally; D03 teaches reasoning and philosophy", "D03 owns logic and philosophers; D04 owns doubt-resolution pathways; cross-reference on ideologies"),
    "E01": ("A07 | E01", "A07 is Prophetic biography and character; E01 is the community and caliphate history", "A07 owns the Makkan/Madinan life; E01 starts from the community perspective and links to A07"),
    "E03": ("E03 | E05", "E03 narrates the history; E05 profiles the scholars", "E05 vol. III owns the biographies; E03 owns the social history; mutual links"),
    "E05": ("E03 | E05", "E03 narrates the history; E05 profiles the scholars", "E05 vol. III owns the biographies; E03 owns the social history; mutual links"),
    "E06": ("E06 | E07", "E06 treats governance and justice; E07 builds future service", "E06 owns institutions; E07 owns forward-looking application"),
    "E07": ("E06 | E07", "E06 treats governance and justice; E07 builds future service", "E06 owns institutions; E07 owns forward-looking application"),
}


def parse_range(rng):
    """'1–4' or '1-4' or '13–17' -> (1, 4); '5' -> (5, 5)."""
    rng = rng.strip().replace("–", "-")
    m = re.match(r"^(\d+)\s*-\s*(\d+)$", rng)
    if m:
        return (int(m.group(1)), int(m.group(2)))
    m = re.match(r"^(\d+)$", rng)
    if m:
        return (int(m.group(1)), int(m.group(1)))
    return None


def part_for_chapter(parts, n):
    for p in parts:
        r = parse_range(p["chapters"])
        if r and r[0] <= n <= r[1]:
            return p
    return None


def vol_for_chapter(volumes, n):
    for v in volumes:
        # volume spec planned chapters: "12 (chapters 1–12 of the course outline)"
        pc = v["spec"].get("planned_chapters") or ""
        r = parse_range(pc.split("(")[-1].replace("of the course outline)", "").strip())
        if r and r[0] <= n <= r[1]:
            return v
    # fallback: use chapter outline's own Volume field
    return None


def clean(s):
    if s is None:
        return ""
    s = s.strip()
    # The parsed architecture fields sometimes carry trailing periods/duplication from
    # catalogue joins (e.g. "task., task.."); normalise the double-period artefacts.
    s = re.sub(r"\.\.(\s|$)", r".\1", s)
    s = re.sub(r"\.,", ",", s)
    return s


def end_sentence(s):
    """Return s guaranteed to end with exactly one sentence period."""
    s = clean(s)
    if not s:
        return s
    while s.endswith(".."):
        s = s[:-1]
    if s.endswith((".", "?", "!", ":", ";")):
        return s
    return s + "."


def italic(s):
    """Italicise unless the string already carries emphasis markers."""
    s = clean(s)
    if "*" in s:
        return s
    return "*" + s + "*"


def end_sentence(s):
    """Return s guaranteed to end with exactly one sentence period."""
    s = clean(s)
    if not s:
        return s
    while s.endswith(".."):
        s = s[:-1]
    if s.endswith((".", "?", "!", ":", ";")):
        return s
    return s + "."


def italic(s):
    """Italicise unless the string already carries emphasis markers."""
    s = clean(s)
    if "*" in s:
        return s
    return "*" + s + "*"


def theme_display(theme, roman):
    """Strip a redundant 'Volume X: ' prefix from a volume theme for display."""
    t = clean(theme)
    pref = f"Volume {roman}: "
    if t.lower().startswith(pref.lower()):
        t = t[len(pref):].strip()
    return t


def split_assignments(s):
    """'A02, B01 and C01 recommended' -> 'A02, B01, C01 (recommended)' kept as-is; just return cleaned."""
    return clean(s)


def chapter_status_line(o):
    st = o.get("Chapter Status") or "Planned — Outline Only"
    return clean(st)


def fmt_assignments(s):
    """Normalise the 'task., task., task..' artefact from parsed practical assignments."""
    s = clean(s)
    parts = [p.strip().rstrip(".") for p in s.split(".,") if p.strip()]
    if len(parts) > 1:
        return "; ".join(p[0].upper() + p[1:] + "." if p else p for p in parts)
    return s


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def section_a(cid, e):
    a = e["architecture"]
    book = clean(a["Planned core textbook"])
    lines = []
    lines.append("## A. Document control\n")
    lines.append("| Field | Value |")
    lines.append("|---|---|")
    lines.append(f"| Permanent course ID | {cid} |")
    lines.append(f"| Official course title | {clean(a['Official course title'])} |")
    lines.append(f"| School | {clean(a['School'])} |")
    lines.append(f"| Planned core textbook | {book} |")
    lines.append("| Document name | `chapters_outline.md` (consolidated chapters outline) |")
    lines.append("| Document version | 1.0 |")
    lines.append(f"| Preparation date | {PREP_DATE} |")
    lines.append("| Document status | Consolidated planning document. It is not a manuscript, not scholarly approval, and not a publication release. |")
    lines.append("| Repository branch / source state | `main` @ `" + SOURCE_COMMIT + "` (repository state inspected for this document) |")
    lines.append("")
    lines.append("**Exact source documents consulted for this consolidation**\n")
    lines.append(f"- `courses/{e['dir']}/COURSE-ARCHITECTURE_v1.0.md`")
    lines.append(f"- `courses/{e['dir']}/README.md`")
    for v in e["volumes"]:
        lines.append(f"- `courses/{e['dir']}/books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md`")
        lines.append(f"- `courses/{e['dir']}/books/VOLUME-{v['volume']:02d}/chapter-outlines/CHAPTER-01-OUTLINE.md` through `CHAPTER-{len(v['outlines']):02d}-OUTLINE.md` ({len(v['outlines'])} outline files)")
    if e["has_cod"]:
        lines.append(f"- `courses/{e['dir']}/course_outline_document.md` (existing consolidated course outline document in this workspace)")
    lines.append("- `progress-status/01-curriculum-architecture/catalogue/MASTER_CURRICULUM_CATALOGUE_v1.0.md` (controlling course identity, chapter titles, source mapping, assessment design, Parts VII, IX and XII)")
    lines.append("- `progress-status/01-curriculum-architecture/MASTER-COURSE-AND-BOOK-ARCHITECTURE_v1.0.md` (principal architecture index, overlap register, decisions D-01…D-06)")
    lines.append("- `progress-status/01-curriculum-architecture/COURSE-AND-BOOK-ARCHITECTURE-INSPECTION_v1.0.md` (decision register and authority rules)")
    lines.append("- `progress-status/01-curriculum-architecture/LEARNER_PATHWAYS.md`")
    lines.append("- `progress-status/01-curriculum-architecture/catalogue/dependency-map.md` and `catalogue/learning-outcomes.md`")
    lines.append("- `progress-status/02-books-and-learning-content/books/README.md` (Books & Manuscript Catalogue: volume breakdowns, gates)")
    lines.append("- `progress-status/03-scholarly-research-and-references/ISLAMIC_SOURCE_AND_SCHOLARLY_REFERENCE_FRAMEWORK_v1.0.md` and `SOURCE_VERIFICATION_POLICY.md`")
    lines.append("- `progress-status/04-teaching-and-generation-toolkit/EDITORIAL_STYLE_GUIDE.md`")
    lines.append("- `progress-status/05-assessment-and-quality-assurance/ASSESSMENT_FRAMEWORK.md`")
    lines.append("- `progress-status/06-publishing-and-production/PRODUCTION_WORKFLOW.md`")
    lines.append("- `progress-status/07-governance-and-safeguarding/SAFEGUARDING.md`")
    lines.append("- `progress-status/09-progress-tracking/PENDING-WORK.md`, `course-status.md` and `ARCHITECTURE-TRACKER.md` (production state)")
    if e["manuscripts"]:
        lines.append(f"- Chapter manuscripts, teacher answer keys, preliminary source registers and visual assets already present in this workspace (see the chapter production status below)")
    lines.append("")
    if e["has_cod"]:
        lines.append("**Relationship to the existing `course_outline_document.md`.** This workspace already has a consolidated course outline document, which remains the workspace's governing commissioning brief. This `chapters_outline.md` re-consolidates the same authoritative sources into the course-level chapter-planning reference required for the B03–E07 planning pass, with per-chapter production requirements. Where any wording differs, the Master Curriculum Catalogue and the individual chapter outline files remain controlling; record any discrepancy rather than silently resolving it.")
        lines.append("")
    return "\n".join(lines)


def section_b(cid, e, adapt):
    a = e["architecture"]
    lines = []
    lines.append("## B. Course identity and academic positioning\n")
    lines.append("| Field | Specification |")
    lines.append("|---|---|")
    lines.append(f"| Permanent course ID | {cid} |")
    lines.append(f"| Official course title | {clean(a['Official course title'])} |")
    lines.append(f"| School | {clean(a['School'])} |")
    lines.append(f"| Planned core textbook | {italic(a['Planned core textbook'])} |")
    planned_vols = len(e["volumes"])
    lines.append(f"| Planned volumes | {planned_vols} ({'; '.join(ROMAN[v['volume']] + ': ' + theme_display(v['spec']['volume_theme'], ROMAN[v['volume']]) for v in e['volumes'])}) |")
    total_ch = sum(len(v["outlines"]) for v in e["volumes"])
    lines.append(f"| Total planned chapters | {total_ch} (numbering fixed by the Master Curriculum Catalogue) |")
    lines.append(f"| Academic level | {clean(a['Academic level'])} |")
    lines.append(f"| Target age | {clean(a['Target age'])} |")
    lines.append(f"| Prerequisites | {split_assignments(a['Prerequisites'])} |")
    lines.append(f"| Primary discipline | {clean(a['Primary discipline'])} |")
    lines.append(f"| Primary explanatory language | Urdu (Arabic for verified revealed texts; English supplementary) |")
    lines.append(f"| Current production state | {clean(a['Course status'])} |")
    lines.append("")
    lines.append("### Course description (Master Curriculum Catalogue, verbatim)\n")
    lines.append(end_sentence(a["description"]))
    lines.append("")
    lines.append("### Educational positioning\n")
    lines.append(adapt["discipline_note"])
    lines.append("")
    # Pathway editions
    if a["pathways"]:
        lines.append("### Pathway editions mapped to this course\n")
        lines.append("| Pathway edition | Title (pathway) |")
        lines.append("|---|---|")
        for p in a["pathways"]:
            lines.append(f"| {p['id']} | {clean(p['title'])} |")
        lines.append("")
        lines.append("Pathway editions are separate age-specific books in the pathway programme; they are not additional chapters of this parent course. Their specifications live in `progress-status/02-books-and-learning-content/pathway-editions/`.")
        lines.append("")
    return "\n".join(lines)


def section_c(cid, e):
    a = e["architecture"]
    lines = []
    lines.append("## C. Course objectives and learning outcomes\n")
    lines.append("### Educational objectives (Master Curriculum Catalogue, verbatim)\n")
    lines.append(end_sentence(a["objectives"]))
    lines.append("")
    lines.append("### Learning outcomes (Master Curriculum Catalogue, verbatim)\n")
    lines.append(end_sentence(a["outcomes"]))
    lines.append("")
    lines.append("These outcomes are reproduced without addition. Assessable outcomes measure knowledge, explanation, source literacy and applied understanding; they never measure a learner's sincerity, piety or standing before Allah.")
    lines.append("")
    return "\n".join(lines)


def section_d(cid, e):
    a = e["architecture"]
    lines = []
    lines.append("## D. Textbook and volume architecture\n")
    planned_vols = len(e["volumes"])
    if planned_vols == 1:
        v = e["volumes"][0]
        lines.append(f"**{cid} has one planned core volume.** The Master Curriculum Catalogue's central index records {planned_vols} planned volume for this course, and the volume specification implements that plan.\n")
    else:
        lines.append(f"**{cid} has {planned_vols} planned core volumes.** The volume themes are quoted from the Books & Manuscript Catalogue §2 (named multi-volume breakdown); the chapter-to-volume allocation below is the architecture proposal recorded in the volume specifications.\n")
    lines.append("| # | Volume | Theme / working title | Chapters | Chapter range | Specification file | Allocation status |")
    lines.append("|---:|---|---|---:|---|---|---|")
    for v in e["volumes"]:
        pc = clean(v["spec"].get("planned_chapters") or "")
        m = re.match(r"(\d+)\s*\((.+)\)", pc)
        count = m.group(1) if m else str(len(v["outlines"]))
        rng = m.group(2).replace("of the course outline", "").strip() if m else ""
        lines.append(f"| {v['volume']} | {ROMAN[v['volume']]} | {theme_display(v['spec']['volume_theme'], ROMAN[v['volume']])} | {count} | {rng} | `books/VOLUME-{v['volume']:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md` | Proposal — decision D-03 open |")
    lines.append("")
    for v in e["volumes"]:
        vol = v["volume"]
        outlines = v["outlines"]
        rng = f"chapters {outlines[0]['number']}–{outlines[-1]['number']}" if len(outlines) > 1 else f"chapter {outlines[0]['number']}"
        lines.append(f"### Volume {ROMAN[vol]} — {theme_display(v['spec']['volume_theme'], ROMAN[vol])}\n")
        lines.append(f"- **Volume number:** {ROMAN[vol]} of {ROMAN[planned_vols]}.")
        lines.append(f"- **Exact textbook title:** {italic(v['spec']['book_title'])}")
        lines.append(f"- **Chapter allocation:** {len(outlines)} chapters ({rng}).")
        purpose_map = {
            "B03": "Implements the single-volume B03 plan: the complete Tazkiyah journey from the definition of purification to a lifelong programme.",
        }
        lines.append(f"- **Educational purpose and thematic scope:** {theme_display(v['spec']['volume_theme'], ROMAN[vol])} — as named in the Books & Manuscript Catalogue §2 volume breakdown and implemented by the volume specification.")
        lines.append(f"- **Specification file:** `books/VOLUME-{vol:02d}/BOOK-SPECIFICATION-AND-TOC_v1.0.md`.")
        lines.append("- **Approval status:** volume themes are quoted from the catalogue; the chapter-to-volume allocation is a **new editorial proposal (decision D-03)** awaiting curriculum-owner approval. Do not represent it as approved.")
        lines.append("")
    return "\n".join(lines)


def section_e(cid, e):
    a = e["architecture"]
    parts = a["parts"]
    lines = []
    lines.append("## E. Complete course structure\n")
    lines.append("The course architecture groups the official chapter sequence into proposed parts:\n")
    lines.append("| Part | Title | Purpose | Chapters |")
    lines.append("|---:|---|---|---|")
    for p in parts:
        lines.append(f"| {p['part']} | {clean(p['title'])} | {clean(p['purpose'])} | {p['chapters']} |")
    lines.append("")
    # parts ↔ volumes correspondence
    planned_vols = len(e["volumes"])
    if planned_vols > 1 and len(parts) == planned_vols:
        lines.append("In the current architecture the parts correspond one-to-one with the planned volumes (Part 1 ↔ Volume I, and so on); both layers remain proposals (decisions D-03 and D-04 respectively) and must not be represented as approved.")
    else:
        lines.append("For this single-volume course, the parts organise the one planned volume's chapters into teaching stages; the grouping is a **new editorial proposal (decision D-04)** awaiting curriculum-owner approval.")
    lines.append("")
    lines.append("The official chapter numbering is fixed by the Master Curriculum Catalogue and is not changed by the parts proposal. No chapter may be added, removed, renumbered or retitled without a documented curriculum-owner decision.")
    lines.append("")
    # chapter→part mapping table
    lines.append("### Chapter-to-part and volume map\n")
    lines.append("| Chapter | Official title | Part (proposed, D-04) | Volume (proposed, D-03) |")
    lines.append("|---:|---|---|---|")
    for v in e["volumes"]:
        for o in v["outlines"]:
            p = part_for_chapter(parts, o["number"])
            pt = f"Part {p['part']} — {clean(p['title'])}" if p else "—"
            lines.append(f"| {o['number']} | {o['title']} | {pt} | Volume {ROMAN[v['volume']]} |")
    lines.append("")
    return "\n".join(lines)


def chapter_block(cid, e, o, v, parts, all_outlines, adapt):
    n = o["number"]
    p = part_for_chapter(parts, n)
    nxt = all_outlines[n] if n < len(all_outlines) else None  # outlines sorted by number
    prv = all_outlines[n - 2] if n >= 2 else None
    lines = []
    lines.append(f"### Chapter {n:02d} — {o['title']}\n")
    lines.append("**Chapter identity**\n")
    lines.append(f"- Permanent chapter number: {n}.")
    lines.append(f"- Official chapter title: \"{o['title']}\" (verbatim from the Master Curriculum Catalogue; the trailing period in catalogue list style is not part of the title).")
    lines.append(f"- Volume assignment: Volume {ROMAN[v['volume']]} — {theme_display(v['spec']['volume_theme'], ROMAN[v['volume']])} (chapter-to-volume allocation is a proposal, decision D-03 open).")
    if p:
        r = parse_range(p["chapters"])
        pos = ""
        if r:
            if n == r[0] and n == r[1]:
                pos = "sole chapter"
            elif n == r[0]:
                pos = "opening chapter"
            elif n == r[1]:
                pos = "closing chapter"
            else:
                pos = "mid-part chapter"
        lines.append(f"- Part assignment: Part {p['part']} — {clean(p['title'])} ({pos}; proposed grouping, decision D-04 open).")
    lines.append(f"- Target learner: {clean(o.get('Target Learner'))}.")
    lines.append(f"- Current chapter status: {chapter_status_line(o)}.")
    lines.append("")
    lines.append("**Educational purpose**\n")
    purpose = clean(o.get("purpose"))
    lines.append(end_sentence(purpose))
    seq = []
    if n == 1:
        seq.append(f"Opens the course" + (f" and Part {p['part']} — {clean(p['title'])}" if p else ""))
        if nxt:
            seq.append(f"it establishes the ground on which Chapter {n+1} (\"{nxt['title']}\") builds")
    else:
        if prv:
            seq.append(f"Follows Chapter {n-1} (\"{prv['title']}\")")
        r = parse_range(p["chapters"]) if p else None
        if r and n == r[1] and n != len(all_outlines):
            np_ = None
            for pp in parts:
                rr = parse_range(pp["chapters"])
                if rr and rr[0] == n + 1:
                    np_ = pp
                    break
            if nxt:
                if np_:
                    seq.append(f"closes Part {p['part']} — {clean(p['title'])}; Part {np_['part']} — {clean(np_['title'])} then opens with Chapter {n+1} (\"{nxt['title']}\")")
                else:
                    seq.append(f"prepares for Chapter {n+1} (\"{nxt['title']}\")")
        elif nxt:
            seq.append(f"prepares the ground for Chapter {n+1} (\"{nxt['title']}\")")
    if n == len(all_outlines):
        fwd = FORWARD_LINKS.get(cid)
        seq.append(f"closes the course" + (f" and Part {p['part']} — {clean(p['title'])}" if p else ""))
        if fwd:
            seq.append(f"as the course's final chapter it points forward to {fwd}")
    seq = [s for s in seq if s]
    if seq:
        first = seq[0][0].upper() + seq[0][1:]
        rest = []
        for s in seq[1:]:
            w = s.split(" ", 1)[0]
            if w in ("Part", "Chapter", "Volume", "As", "It", "The"):
                rest.append(s)
            else:
                rest.append(s[0].lower() + s[1:])
        lines.append("; ".join([first] + rest).rstrip(".;") + ".")
    if p:
        lines.append(f"Why it belongs here: the chapter carries its part's purpose — {clean(p['purpose']).rstrip('.').lower()} — within the course's discipline ({clean(e['architecture']['Primary discipline'])}).")
    else:
        lines.append(f"Why it belongs here: the chapter serves the course's discipline ({clean(e['architecture']['Primary discipline'])}).")
    lines.append("")
    # Content structure
    lines.append("**Detailed content structure (topics and subtopics, verbatim from the chapter outline)**\n")
    for t in o["topics"]:
        lines.append(f"*Topic {t['n']:02d} — {t['title']}*")
        for s in t["subtopics"]:
            lines.append(f"- {s}")
        lines.append("")
    concept_terms = [t["title"] for t in o["topics"]]
    lines.append("**Key concepts and required definitions.** The central concepts of this chapter are: " + "; ".join(f"\"{c}\"" for c in concept_terms) + ". Each religious or technical term named in the topics and subtopics above must be defined in standard readable Urdu at first use, with consistent Arabic transliteration and, where needed, a brief English gloss explained on first use.")
    lines.append("")
    lines.append("**Key questions the chapter must address (verbatim from the outline)**\n")
    for q in o["key_questions"]:
        lines.append(f"- {q}")
    lines.append("")
    pa = clean(o.get("practical_application"))
    if pa:
        lines.append(f"**Practical application (verbatim from the outline).** {end_sentence(pa)}")
        lines.append("")
    # Evidence
    lines.append("**Evidence and sources**\n")
    lines.append(f"- Qur'anic anchor areas (course-level leads, not verified chapter citations): {end_sentence(o.get('quran_refs'))}")
    lines.append(f"- Hadith source areas (course-level leads): {end_sentence(o.get('hadith_refs'))}")
    lines.append(f"- Classical and academic leads: {end_sentence(o.get('classical_refs')).replace('.;', ';')}")
    lines.append("- These are **source leads, not verified citations**. Before any quotation: select the exact passage, verify against the chosen printed Mushaf and Urdu translation (for the Qur'an), record collection, book/chapter, number, wording and grading (for Hadith), and register the item in the chapter's preliminary source register with an honest evidence-status label. No quotation, hadith number, grading, edition or page reference may be supplied from memory or invented.")
    lines.append("")
    # Teaching method
    lines.append("**Teaching method**\n")
    lines.append("- Teach through the topic sequence above: introduce the key questions, define terms, explain with verified evidence and context, apply, clarify misunderstandings, summarise and assess.")
    lines.append(f"- Examples must suit the target learner ({clean(o.get('Target Learner'))}); use realistic school, home, work or community scenarios and label any fictional scenario as a composite.")
    lines.append("- Age-appropriate learning activity: the practical application above is the chapter's applied activity; where it involves personal reflection it remains optional and private.")
    lines.append("- Reflection prompts: reuse the key questions above for private reflection or guided discussion; questions must invite thought, never shame.")
    lines.append("")
    # Assessment
    lines.append("**Assessment**\n")
    lines.append("- Knowledge questions based on the chapter's key terms and facts.")
    lines.append("- Understanding questions based on the key questions above.")
    lines.append("- Application questions based on the practical application above.")
    lines.append("- One optional reflection prompt connecting the chapter to the learner's life (private; never graded for sincerity).")
    lines.append("- A source-check activity where suitable (identify what a reference says and what it does not establish).")
    lines.append("- Weightings follow the Master Curriculum Catalogue Part XII recommended distribution; do not invent new weightings.")
    lines.append("")
    # Visuals
    lines.append("**Visual resources**\n")
    topic_titles = [t["title"] for t in o["topics"]]
    for i, vis in enumerate(o["visuals"][:2], 1):
        lines.append(f"- Visual {i}: **{vis}** — an original, non-depictive educational visual. It should communicate the chapter's core content ({'; '.join(topic_titles)}) in an accessible diagrammatic form, with Urdu labels and descriptive alt-text.")
    lines.append("- All visuals must be non-depictive of Allah, the Prophets, angels or the unseen; original or properly licensed; accessibility-checked (alt-text, contrast, no meaning carried by colour alone).")
    lines.append("")
    # Production requirements
    lines.append("**Chapter production requirements**\n")
    lines.append("- Urdu-first chapter manuscript following the chapter template and this outline; Arabic only for verified revealed texts, with Urdu translation underneath; English sparingly and explained at first use.")
    lines.append("- Separate teacher answer key with model answers, acceptable alternatives and marking guidance.")
    lines.append("- Chapter-specific preliminary source register (repository reference-record template); every lead marked `UNVERIFIED` until checked.")
    lines.append(f"- Two original non-depicting SVG visuals as specified above (the existing production standard; {e['svgs']} committed for this course so far).")
    xrefs = []
    for c in e["architecture"]["cross_course"]:
        other = c["a"] if c["a"] != cid else c["b"]
        xrefs.append(f"{other} ({clean(c['topic'])})")
    fwd = FORWARD_LINKS.get(cid)
    xref_note = ("; ".join(xrefs) if xrefs else "none recorded in this course's architecture")
    if n == len(all_outlines) and fwd:
        xref_note += f"; forward link to {fwd.split(' (')[0]}"
    lines.append(f"- Cross-references to preserve: {xref_note}.")
    dev = o.get("development") or {}
    ms_state = dev.get("Full manuscript", "Not started")
    lines.append(f"- Current production state: manuscript — {ms_state}; source collation — {dev.get('Source collation', 'Not started')}; scholarly review — {dev.get('Scholarly review', 'Not started')}; educational review — {dev.get('Educational review', 'Not started')}; editorial review — {dev.get('Editorial review', 'Not started')}; publication — {dev.get('Publication', 'Not started')}.")
    lines.append("")
    return "\n".join(lines)


def section_f(cid, e, adapt):
    a = e["architecture"]
    parts = a["parts"]
    all_outlines = sorted([o for v in e["volumes"] for o in v["outlines"]], key=lambda o: o["number"])
    lines = []
    lines.append("## F. Complete chapter-by-chapter outline\n")
    lines.append(f"This section consolidates all {len(all_outlines)} planned chapters in their official order. Chapter titles, purposes, learning objectives, topics, subtopics, key questions, practical applications and visual-resource names are carried verbatim from the individual chapter outline files; the production guidance around them is consolidated from the repository's policies. The individual outline files remain the controlling chapter-level source; do not use this consolidation to override them.")
    lines.append("")
    for v in e["volumes"]:
        lines.append(f"### Volume {ROMAN[v['volume']]} chapters ({theme_display(v['spec']['volume_theme'], ROMAN[v['volume']])})\n")
        for o in v["outlines"]:
            lines.append(chapter_block(cid, e, o, v, parts, all_outlines, adapt))
            lines.append("---\n")
    return "\n".join(lines)


def section_g(cid, e, adapt):
    a = e["architecture"]
    lines = []
    lines.append("## G. Source and scholarly framework\n")
    lines.append("### Course-level source areas (leads, not verified citations)\n")
    lines.append(f"- **Qur'anic anchor passages:** {end_sentence(a['quran_anchors'])}")
    lines.append(f"- **Hadith source areas:** {end_sentence(a['hadith_areas'])}")
    lines.append(f"- **Relevant scholars:** {end_sentence(a['scholars'])}")
    lines.append(f"- **Supplementary reading:** {end_sentence(a['supplementary'])}")
    lines.append("")
    lines.append("### Verification requirements before any manuscript use\n")
    lines.append("- Qur'anic record: surah name/number, ayah, verified Arabic text, translation with translator and edition, tafsir references, context note, reviewer and status.")
    lines.append("- Hadith record: collection, book/chapter, hadith number with numbering edition, narrator, verified Arabic where checked, translation and translator, grading with grading authority, commentary, reviewer and status.")
    lines.append("- Scholarly work record: author, original title, editor/translator, publisher, edition, year, volume, page or section, language, school/tradition and verification status; record limitations rather than guessing page data.")
    lines.append("- Evidence-status labels: `UNVERIFIED`, `NEEDS-SCHOLAR-REVIEW`, `VERIFIED`, `REJECTED`, `RECHECK-REQUIRED`. An AI-generated locator, online snippet or copied citation is not verification.")
    lines.append("")
    lines.append("### Specialist review requirements\n")
    for r in adapt["specialist_reviews"]:
        lines.append(f"- {r}")
    lines.append("- Scholarly approval and educational approval are separate gates; a reviewer approves only within their competence; no agent may self-certify religious approval.")
    lines.append("")
    lines.append("### Warnings — pending verification\n")
    for w in adapt["source_warnings"]:
        lines.append(f"- {w}")
    lines.append("- Exact printed editions of the Mushaf, Urdu translation and Hadith collections for this course's quotations have not yet been locked in the workspace; nothing may be quoted until they are.")
    lines.append("")
    return "\n".join(lines)


def section_h(cid, e):
    a = e["architecture"]
    adapt = ADAPT[cid]
    lines = []
    lines.append("## H. Cross-course boundaries\n")
    lines.append("### Relationships recorded in this course's architecture\n")
    if a["cross_course"]:
        lines.append("| This course | Other course | Shared topic | Difference in purpose | Recommended treatment |")
        lines.append("|---|---|---|---|---|")
        for c in a["cross_course"]:
            lines.append(f"| {c['a']} | {c['b']} | {clean(c['topic'])} | {clean(c['purpose'])} | {clean(c['treatment'])} |")
    else:
        lines.append("No course-specific overlap row is recorded in this course's architecture; the curriculum-wide ownership rules below still apply.")
    lines.append("")
    # Master overlap register
    if cid in OVERLAP_REGISTER:
        pair, purpose, treatment = OVERLAP_REGISTER[cid]
        lines.append("### Master architecture overlap register\n")
        lines.append(f"- Pair **{pair}**: {purpose}. Treatment: {treatment}.")
        lines.append("")
    # Part IX ownership
    if cid in OWNERSHIP:
        subject, home, secondary, boundary = OWNERSHIP[cid]
        lines.append("### Subject ownership (Master Curriculum Catalogue Part IX)\n")
        sec = "none recorded" if secondary in ("—", "") else secondary
        lines.append(f"- Subject **{subject}**: primary home — {home}; secondary application — {sec}; boundary — {boundary}.")
        lines.append("")
    lines.append("### Dependency relationships (catalogue Part VII)\n")
    lines.append(f"- Prerequisites: {split_assignments(a['Prerequisites'])}.")
    fwd = FORWARD_LINKS.get(cid)
    if fwd:
        lines.append(f"- Successor link: {fwd}.")
    else:
        lines.append("- No successor course is drawn for this course in the catalogue's dependency map.")
    lines.append("")
    lines.append("### Editorial rule against duplication\n")
    lines.append("1. A shared source's approved reference record remains central. 2. The complete scholarly explanation belongs to the primary course. 3. Other courses summarise the relevant principle. 4. Different interpretations must not be silently introduced. 5. Cross-references must identify the primary course and chapter. When writing any chapter of this course, summarise material owned elsewhere and link to it rather than duplicating its full treatment.")
    lines.append("")
    return "\n".join(lines)


def section_i():
    lines = []
    lines.append("## I. Teaching and language requirements\n")
    lines.append("The project's Urdu-first editorial standard applies to every chapter of this course:\n")
    lines.append("- Main explanation in readable, standard Urdu: short, coherent paragraphs, natural contemporary phrasing, descriptive headings.")
    lines.append("- Arabic for religious texts, with properly verified text, correct orthography, and the Urdu translation underneath the Arabic when included.")
    lines.append("- English used sparingly, only for essential technical terms, and explained in Urdu at first use; a consistent English glossary supports the terminology.")
    lines.append("- Consistent Arabic transliteration across the whole book.")
    lines.append("- Predictable teaching sequence: introduce the question, define terms, explain the concept, present verified evidence and context, explain relevant scholarship, apply, clarify common misunderstandings, summarise, assess.")
    lines.append("- Distinguish Qur'anic text, Hadith text, translation, paraphrase, commentary, juristic inference, recognised disagreement and personal reflection; quotation marks only for verified exact wording.")
    lines.append("- Respectful, non-shaming teaching language; questions invite reflection rather than humiliation; examples suit the learner's age and circumstances without assumptions about family structure, income, health or ability.")
    lines.append("- Accessible formatting: short tables, readable font sizes, alt text for informative images, high contrast, and right-to-left layout tested for Urdu and Arabic in final document formats; never rely on colour alone.")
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
    lines.append("- Present disputed interpretations as universally agreed; record recognised scholarly differences where they exist.")
    lines.append("- Claim scholarly approval without recorded human evidence.")
    lines.append("")
    lines.append("Use the project's evidence-status labels — `UNVERIFIED`, `NEEDS-SCHOLAR-REVIEW`, `VERIFIED`, `REJECTED`, `RECHECK-REQUIRED` — in every source record. Mark research gaps honestly; never fill a bibliographic gap by assumption.")
    lines.append("")
    return "\n".join(lines)


def section_k(cid, e, adapt):
    lines = []
    lines.append("## K. Safeguarding and sensitivity requirements\n")
    lines.append("The repository's safeguarding policy applies to the whole course. Core safeguards:\n")
    lines.append("- No humiliation, threats, coercion or public shaming as teaching methods.")
    lines.append("- No normalisation of domestic abuse, child abuse, forced marriage, exploitation or neglect.")
    lines.append("- Do not instruct a child to keep unsafe secrets from trusted adults.")
    lines.append("- Do not ask learners to disclose personal trauma or family conflict in group settings.")
    lines.append("- Age-appropriate language and clear signposting of trusted-adult support.")
    lines.append("- Privacy: collect the minimum personal data in any future digital product; reflection records are private and optional.")
    lines.append("- Islamic educational content is not a substitute for medical, psychological, legal or emergency assistance, and must say so where relevant.")
    lines.append("")
    lines.append("### Chapters and topics requiring particular care in this course\n")
    for title, note in adapt["sensitive"]:
        lines.append(f"- **{title}** — {note}")
    lines.append("")
    lines.append("Sensitive subjects (marriage, family disputes, puberty, gender, mental health, abuse, conflict where present in this course) must be scoped by developmental stage and reviewed by qualified scholars together with safeguarding and education professionals before publication.")
    lines.append("")
    return "\n".join(lines)


def section_l(cid, e):
    a = e["architecture"]
    lines = []
    lines.append("## L. Assessment and final evaluation\n")
    lines.append("### Chapter-level (formative) assessment\n")
    lines.append("- Each chapter offers 3–5 review questions with one task per question: short knowledge and comprehension checks, a source-identification or source-context activity where relevant, a realistic application task, and at least one optional reflection prompt.")
    lines.append("- Marking criteria are explained; acceptable alternative phrasings are provided for open answers; factual errors are distinguished from recognised differences of opinion.")
    lines.append("- Assessment measures knowledge, comprehension, source literacy, reasoning and practical understanding — never sincerity, piety or the learner's relationship with Allah; no compulsory disclosure of private practice, health or family circumstances.")
    lines.append("")
    lines.append("### Course-level assessment components (Master Curriculum Catalogue, verbatim)\n")
    lines.append(f"- **Practical assignments:** {fmt_assignments(a['practical_assignments'])}")
    lines.append(f"- **Final assessment:** {end_sentence(a['final_assessment'])}")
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
    lines.append("These are the catalogue's suggested weightings, to be adjusted for subject and learner age by the educational reviewer; do not invent arbitrary alternatives. A learner's level of personal Iman or spiritual sincerity must never be assessed numerically.")
    lines.append("")
    lines.append("### Suggested portfolio components\n")
    lines.append("A learner portfolio for this course can assemble the chapter reflection entries (private, selected by the learner), the practical assignment outputs listed above, and the final assessment components. Portfolio evidence must never require exposing private religious practice or personal circumstances.")
    lines.append("")
    return "\n".join(lines)


def section_m(cid, e):
    lines = []
    lines.append("## M. Production checklist (reusable, for every chapter of this course)\n")
    lines.append("Work through this checklist before, during and after drafting each chapter:\n")
    lines.append("1. **Read the exact individual chapter outline** (`books/VOLUME-XX/chapter-outlines/CHAPTER-XX-OUTLINE.md`) together with this consolidation, the course architecture, the volume specification, the source framework and the pending-work records.")
    lines.append("2. **Confirm the official chapter title and number** against the Master Curriculum Catalogue; do not retitle, renumber or reorder.")
    lines.append("3. **Identify every religious claim needing evidence**; open or create the chapter's preliminary source register and record all leads with provisional status (`UNVERIFIED`).")
    lines.append("4. **Confirm editions**: the exact printed Mushaf, Urdu translation and Hadith numbering editions for this chapter's quotations; never fill missing bibliographic data by assumption.")
    lines.append("5. **Draft the Urdu-first manuscript** per the chapter template and editorial style guide; keep unverified items out of direct quotation; label research gaps.")
    lines.append("6. **Prepare the separate teacher answer key** with model answers, acceptable alternatives and marking guidance.")
    lines.append("7. **Produce two original non-depictive SVG visuals** matching the chapter's visual-resource plan, with Urdu labels and alt-text guidance.")
    lines.append("8. **Run the review sequence**: source collation, language proofreading (Urdu and Arabic, RTL layout), educational review, accessibility review, safeguarding review, specialist scholarly review.")
    lines.append("9. **Update status records**: chapter outline status, volume chapter index, course README, progress dashboard and pending-work tracker — without implying scholarly approval or publication.")
    lines.append("10. **Commit to `main`**, read the committed files back, and confirm the commit.")
    lines.append("")
    lines.append("### Chapter acceptance checklist\n")
    lines.append("- [ ] Exact chapter title and number match the catalogue and outline.")
    lines.append("- [ ] Purpose, objectives, topics, key questions and practical task are preserved.")
    lines.append("- [ ] Cross-course boundaries respected; owned material summarised with cross-references.")
    lines.append("- [ ] Urdu primary; Arabic and English use controlled; transliteration consistent.")
    lines.append("- [ ] No invented Qur'anic text, Hadith, translation, narrator, grading, attribution, page or edition.")
    lines.append("- [ ] Every source lead carries an honest verification state.")
    lines.append("- [ ] Disputed and specialist questions flagged for qualified review.")
    lines.append("- [ ] Optional practices not converted into obligations.")
    lines.append("- [ ] Assessment measures learning, not spirituality; reflection private and non-coercive.")
    lines.append("- [ ] Separate answer key complete and traceable.")
    lines.append("- [ ] Two original non-depictive SVGs delivered with accessibility support.")
    lines.append("- [ ] Safeguarding requirements of Section K applied.")
    lines.append("- [ ] Status and review claims accurate; all files read back after commit.")
    lines.append("")
    return "\n".join(lines)


def section_n(cid, e, adapt):
    a = e["architecture"]
    planned_vols = len(e["volumes"])
    lines = []
    lines.append("## N. Pending decisions and unresolved matters\n")
    lines.append("The following remain open. None of them is settled by the existence of this planning document:\n")
    lines.append("| Item | Current state | Required action |")
    lines.append("|---|---|---|")
    if planned_vols > 1:
        lines.append(f"| D-03 — chapter-to-volume allocation ({planned_vols} volumes) | Open; the allocation in the volume specifications is an editorial proposal | Curriculum owner to approve, revise or reject the allocation. |")
    else:
        lines.append("| D-03 — chapter-to-volume allocation | Open; the single-volume allocation in the volume specification is an editorial proposal | Curriculum owner to approve, revise or reject the allocation. |")
    lines.append(f"| D-04 — parts/units grouping ({len(a['parts'])} parts) | Open; the parts grouping is an editorial proposal | Curriculum owner to approve, revise or reject the grouping. |")
    lines.append("| D-06 — scholarly review of blueprint content before manuscript writing | Open; no scholarly review recorded for this course's subject matter | Obtain the specialist reviews listed in Section G before any manuscript is treated as reviewed. |")
    lines.append("| Exact printed Mushaf and Urdu translation edition | Not locked in this workspace | Record the selected edition, publisher and printing before any quotation. |")
    lines.append("| Hadith printed editions and numbering systems | Not locked in this workspace | Record the exact editions and numbering used by the reference register. |")
    lines.append("| Assigned scholarly reviewers | Not assigned | Confirm the approved scholarly orientation and named reviewers for this course. |")
    for item in adapt["pending"]:
        if item.startswith("Decisions D-03"):
            continue
        if item.startswith("Printed Mushaf and Urdu translation editions"):
            continue
        # split "X" pending items into table rows
        lines.append(f"| {item} | Open | Resolve through the owner, reviewers or production workflow as appropriate. |")
    lines.append("")
    lines.append("Current production state of this course: " + end_sentence(a["Course status"]) + " Architecture and outlines are planning only; no scholarly approval or publication status may be claimed for any part of this course from the existence of the documents alone.")
    lines.append("")
    return "\n".join(lines)


def generate(cid):
    e = DATA[cid]
    adapt = ADAPT[cid]
    a = e["architecture"]
    total_ch = sum(len(v["outlines"]) for v in e["volumes"])
    parts = []
    parts.append(f"# {cid} — Consolidated Chapters Outline\n")
    parts.append(f"## {clean(a['Official course title'])}\n")
    parts.append(f"**School:** {clean(a['School'])} · **Planned core textbook:** {italic(a['Planned core textbook'])} · **Planned chapters:** {total_ch} across {len(e['volumes'])} volume(s)\n")
    parts.append(f"> **Status:** consolidated planning document — not a manuscript, not scholarly approval, not a publication release. Chapter titles are quoted verbatim from the Master Curriculum Catalogue v1.0 and are unchanged by this document. This is the course-level planning reference that a future writing agent must consult, together with the course architecture, the volume specification, the exact individual chapter outline, the source framework and the pending-work records, before drafting any chapter.\n")
    parts.append("---\n")
    parts.append(section_a(cid, e))
    parts.append(section_b(cid, e, adapt))
    parts.append(section_c(cid, e))
    parts.append(section_d(cid, e))
    parts.append(section_e(cid, e))
    parts.append(section_f(cid, e, adapt))
    parts.append(section_g(cid, e, adapt))
    parts.append(section_h(cid, e))
    parts.append(section_i())
    parts.append(section_j())
    parts.append(section_k(cid, e, adapt))
    parts.append(section_l(cid, e))
    parts.append(section_m(cid, e))
    parts.append(section_n(cid, e, adapt))
    parts.append("---\n")
    parts.append(f"**End of {cid} Consolidated Chapters Outline — Version 1.0 ({PREP_DATE}).**\n")
    return "\n".join(parts)


def main():
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    for cid in COURSE_IDS:
        if only and cid not in only:
            continue
        doc = generate(cid)
        out_dir = os.path.join(OUT_ROOT, DATA[cid]["dir"])
        out_path = os.path.join(out_dir, "chapters_outline.md")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(doc)
        n_lines = doc.count("\n") + 1
        print(f"{cid}: wrote {out_path} ({n_lines} lines, {len(doc)} chars)")


if __name__ == "__main__":
    with open(DATA_PATH, encoding="utf-8") as f:
        DATA = json.load(f)
    main()
