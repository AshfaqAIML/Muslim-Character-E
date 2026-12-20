#!/usr/bin/env python3
"""Repair the two files corrupted by the progress-update script (stray prepended
table row, lost titles, dict-serialized links, literal \\n join) and refresh all
stale production-status rows to the repository's actual current state.

Files touched:
  1. courses/README.md          (title, links, rows A04/A07/A08/B03/B04, tail)
  2. progress-status/README.md  (title, School A/B rows, books table, B04 row)
  3. README.md                  (glance table, schools table, workstreams table)

Every replacement asserts exactly the expected number of hits, so the script
fails loudly instead of silently mis-editing.
"""
import os
import re
import sys

ROOT = "/home/z/my-project"
failures = []


def edit(path, old, new, count=1, label=""):
    full = os.path.join(ROOT, path)
    text = open(full, encoding="utf-8").read()
    hits = text.count(old)
    if hits != count:
        failures.append(f"{path} [{label}]: expected {count} hit(s), found {hits} for: {old[:80]!r}")
        return
    open(full, "w", encoding="utf-8").write(text.replace(old, new, count if count > 0 else -1))
    print(f"OK {path} [{label}]")


# ---------------------------------------------------------------- 1. courses/README.md
CR = "courses/README.md"

# 1a. Remove the stray prepended B03 row; restore the original title.
edit(
    CR,
    "| B03 | Tazkiyah: Purification of the Heart and Soul | 1 | Chapters 01–14 Urdu first-draft packages (manuscripts, separate teacher keys, preliminary source registers and twenty-eight original SVGs); 14/14 (100%). Review pending. Review pending. | [B03](B03-TAZKIYAH-PURIFICATION-OF-THE-HEART-AND-SOUL/README.md) |\n\nThis is the main learner-facing",
    "# Course Directory — The Muslim Generation\n\nThis is the main learner-facing",
    1, "restore title / drop stray B03 row",
)

# 1b. Fix the 25 dict-corrupted links using the real course directory names.
text = open(os.path.join(ROOT, CR), encoding="utf-8").read()
id2dir = {}
for d in os.listdir(os.path.join(ROOT, "courses")):
    m = re.match(r"^([A-E]\d{2}|YE-\d{2})-", d)
    if m:
        id2dir.setdefault(m.group(1), d)
pat = re.compile(r"\[([A-E]\d{2})\]\(\{.*?\}/README\.md\)")
hits = pat.findall(text)
fixed, n = pat.subn(lambda m: f"[{m.group(1)}]({id2dir[m.group(1)]}/README.md)", text)
if n != 25:
    failures.append(f"{CR} [dict-links]: expected 25 corrupted links, found {n}")
else:
    open(os.path.join(ROOT, CR), "w", encoding="utf-8").write(fixed)
    print(f"OK {CR} [dict-links]: {n} links repaired")

# 1c. Fix the literal \n joining the YE-05 and YE-02 rows.
edit(
    CR,
    "active production |\\n| YE-02, YE-06–08 |",
    "active production |\n| YE-02, YE-06–08 |",
    1, "literal \\n join",
)

# 1d. A04 row: 13 outlines, 0/13.
edit(
    CR,
    "Planning brief consolidated; architecture and 12 outlines ready; 0/12 chapter manuscripts",
    "Planning brief consolidated; architecture and 13 outlines ready; 0/13 chapter manuscripts",
    1, "A04 row",
)

# 1e. A07 row: parent-course first-draft set complete (16/16).
edit(
    CR,
    "Parent course: 0/16 manuscripts; 16 outlines and consolidated course outline document available. Volume allocation and Parts grouping remain pending owner approval.",
    "Parent course: Chapters 01–16 first Urdu editorial drafts, separate teacher answer keys, preliminary source registers and 32 original SVGs committed; 16/16. Volume allocation and Parts grouping remain pending owner approval.",
    1, "A07 row",
)

# 1f. A08 row: first-draft set complete across three volumes (15/15).
edit(
    CR,
    "Chapter 01 initial editorial package drafted; 1/12; source and review gates open",
    "First Urdu editorial manuscripts across Volume I (Chapters 01–08), Volume II (Chapters 09–11) and Volume III (Chapters 12–15) with separate teacher answer keys, preliminary source registers and 30 original SVGs; 15/15; source collation and review gates open",
    1, "A08 row",
)

# 1g. B03 row: complete first-draft set (14/14).
edit(
    CR,
    "Chapters 01–06 initial Urdu editorial packages (manuscripts, separate teacher keys, preliminary source registers and twelve original SVGs); 6/14 (42.9%). Source collation and review pending.",
    "Chapters 01–14 Urdu first-draft packages (manuscripts, separate teacher keys, preliminary source registers and twenty-eight original SVGs); 14/14 (100%). Source collation and review pending.",
    1, "B03 row",
)

# 1h. B04 row: Chapters 01–07 (7/12), next Chapter 08.
edit(
    CR,
    "Chapters 01–05 initial Urdu editorial packages: manuscripts, separate teacher keys, preliminary source registers and ten original SVG visuals; 5/12. Source collation and review gates open. Next: Chapter 06.",
    "Chapters 01–07 initial Urdu editorial packages: manuscripts, separate teacher keys, preliminary source registers and fourteen original SVG visuals; 7/12. Source collation and review gates open. Next: Chapter 08.",
    1, "B04 row",
)

# 1i. B05–E07 rows: the consolidated chapter-outline documents now exist.
text = open(os.path.join(ROOT, CR), encoding="utf-8").read()
n = text.count("Planned; architecture workspace ready, no manuscript")
if n != 20:
    failures.append(f"{CR} [planned rows]: expected 20 'Planned; architecture workspace ready' rows, found {n}")
else:
    open(os.path.join(ROOT, CR), "w", encoding="utf-8").write(
        text.replace(
            "Planned; architecture workspace ready, no manuscript",
            "Planned; architecture workspace and consolidated chapter-outline document ready, no manuscript",
        )
    )
    print(f"OK {CR} [planned rows]: {n} rows updated with consolidated-outline note")

# 1j. Architecture workspaces note: mention the 26 consolidated documents.
edit(
    CR,
    "**Architecture workspaces (18 December 2026):** every parent course now has an architecture workspace containing its course architecture, volume specifications and chapter outlines — planning documents only, with no manuscripts.",
    "**Architecture workspaces (19 December 2026):** every parent course now has an architecture workspace containing its course architecture, volume specifications and chapter outlines — planning documents only, with no manuscripts. Courses B03–E07 additionally carry one consolidated `chapters_outline.md` planning document at the course root.",
    1, "architecture note",
)

# 1k. Tail workstream paragraph: B04 7/12, next Chapter 08, complete sets.
edit(
    CR,
    "Chapters 01–05 have initial Urdu manuscripts, separate teacher keys, preliminary source registers and ten original SVG visuals; progress is **5/12**.",
    "Chapters 01–07 have initial Urdu manuscripts, separate teacher keys, preliminary source registers and fourteen original SVG visuals; progress is **7/12**.",
    1, "tail B04 progress",
)
edit(
    CR,
    "Chapter 06 — *Dhikr and Remembrance.* — is next.",
    "Chapter 08 — *Night Worship and Personal Devotion* — is next.",
    1, "tail next chapter",
)
edit(
    CR,
    "A06 has no further core chapter planned and remains in printed-edition collation and specialist review.",
    "A06 has no further core chapter planned and remains in printed-edition collation and specialist review. A07 (16/16), A08 (15/15), B01 (14/14), B02 (13/13) and B03 (14/14) hold complete initial first-draft sets; their source collation and review gates remain open.",
    1, "tail complete sets",
)

# ------------------------------------------------- 2. progress-status/README.md
PR = "progress-status/README.md"

# 2a. Remove the stray prepended B03 row; restore the original title.
edit(
    PR,
    "| B03 — Tazkiyah: Purification of the Heart and Soul | Chapters 01–14 Urdu manuscripts, separate teacher answer keys, preliminary source registers and twenty-eight original SVG visuals; 14/14 (100%). [Course workspace](../courses/B03-TAZKIYAH-PURIFICATION-OF-THE-HEART-AND-SOUL/README.md) | **Initial editorial packages drafted — 14/14 (100%)** | Printed-source collation, exact translation/tafsir editions, specialist Tazkiyah/Tasawwuf review, Urdu proofreading, educational and safeguarding review; D-03/D-04 remain owner decisions. |\n\n**Last reconciled:**",
    "# Progress and Status Dashboard\n\n**Last reconciled:**",
    1, "restore title / drop stray B03 row",
)

# 2b. School A row: complete first-draft sets in A05–A08.
edit(
    PR,
    "A02 has a complete first-draft chapter set and assessment draft; YE-01 has child-edition drafts; A03 has Chapters 1–10 in first-draft form, each with a separate key and an original visual. A01/A02 mapping remains unresolved.",
    "A02 has a complete first-draft chapter set and assessment draft; YE-01 has child-edition drafts; A03 has Chapters 1–10 in first-draft form (paused by owner at 10/12); A05 (13/13), A06 (14/14), A07 (16/16) and A08 (15/15) hold complete first-draft sets with separate keys and original SVGs, awaiting source collation and review. A01/A02 mapping remains unresolved.",
    1, "School A row",
)

# 2c. School B row: B04 at 7/12.
edit(
    PR,
    "B04 Chapters 01–05 initial Urdu editorial packages drafted (5/12).",
    "B04 Chapters 01–07 initial Urdu editorial packages drafted (7/12).",
    1, "School B row",
)

# 2d. Books table: insert A06, A07, A08, B01, B02, B03 rows after the A05 row.
A05_ROW = "| A05 — Understanding the Qur'an: Tafsir and Thematic Study | Three-volume, thirteen-chapter workspace; all chapters across Volume I (01–04), Volume II (05–08) and Volume III (09–13) have first Urdu drafts, separate answer keys, chapter-specific source registers and twenty-six original SVG diagrams. [Completion record](../courses/A05-UNDERSTANDING-THE-QURAN-TAFSIR-AND-THEMATIC-STUDY/A05-COMPLETION-STATUS_v1.0.md) | **First-draft set complete — 13/13** | Printed-source collation, exact Tafsir editions, specialist review, Urdu proofreading and educational review remain. Volume allocation remains a proposal pending curriculum-owner ratification. |"
NEW_ROWS = "\n".join([
    "| A06 — Understanding Hadith and the Sunnah | Two-volume, fourteen-chapter workspace; Volume I (Chapters 01–06) and Volume II (Chapters 07–14) first-draft sets complete with separate answer keys and 28 original SVGs. [Course README](../courses/A06-UNDERSTANDING-HADITH-AND-THE-SUNNAH/README.md) | **First-draft set complete — 14/14** | Printed-source collation, Hadith edition selection, specialist Hadith review, Urdu proofreading and educational review remain. |",
    "| A07 — The Life of Prophet Muhammad ﷺ: Seerah and Shama'il | Three-volume parent-course workspace; Chapters 01–16 first Urdu editorial drafts with separate answer keys, preliminary source registers and 32 original SVGs; the YE-03 child edition is tracked separately below. [Course README](../courses/A07-THE-LIFE-OF-PROPHET-MUHAMMAD-SEERAH-AND-SHAMAIL/README.md) | **First-draft set complete — 16/16** | Printed-source collation, specialist Seerah review, Urdu proofreading, educational and safeguarding review; volume allocation and Parts grouping remain proposals (D-03/D-04). |",
    "| A08 — Hanafi Fiqh: Worship and Everyday Muslim Practice | Three-volume workspace; Volume I (Chapters 01–08), Volume II (Chapters 09–11) and Volume III (Chapters 12–15) first Urdu editorial drafts with separate answer keys, preliminary source registers and 30 original SVGs. [Course README](../courses/A08-HANAFI-FIQH-WORSHIP-AND-EVERYDAY-MUSLIM-PRACTICE/README.md) | **First-draft set complete — 15/15** | Printed-source collation, qualified Hanafi fiqh review, Urdu proofreading, educational and safeguarding review. |",
    "| B01 — Akhlaq: The Islamic Science of Good Character | Single-volume workspace; 14 first Urdu editorial packages with separate teacher answer keys, preliminary source registers and 28 original SVG visuals. [Course README](../courses/B01-AKHLAQ-THE-ISLAMIC-SCIENCE-OF-GOOD-CHARACTER/README.md) | **First-draft set complete — 14/14** | Printed-source collation, specialist Akhlaq review, Urdu proofreading, educational and safeguarding review. |",
    "| B02 — Adab: Manners, Etiquette and Islamic Social Conduct | Single-volume workspace; 13 first Urdu editorial packages with separate teacher answer keys, preliminary source registers and 26 original SVG visuals. [Course README](../courses/B02-ADAB-MANNERS-ETIQUETTE-AND-ISLAMIC-SOCIAL-CONDUCT/README.md) | **First-draft set complete — 13/13** | Printed-source collation, specialist Adab review, Urdu proofreading, educational and safeguarding review. |",
    "| B03 — Tazkiyah: Purification of the Heart and Soul | Single-volume workspace; Chapters 01–14 Urdu first-draft packages with separate teacher answer keys, preliminary source registers and 28 original SVG visuals. [Course README](../courses/B03-TAZKIYAH-PURIFICATION-OF-THE-HEART-AND-SOUL/README.md) | **First-draft set complete — 14/14** | Printed-source collation, specialist Tazkiyah/Tasawwuf review, Urdu proofreading, educational and safeguarding review; D-03/D-04 remain owner decisions. |",
])
edit(PR, A05_ROW, A05_ROW + "\n" + NEW_ROWS, 1, "insert A06/A07/A08/B01/B02/B03 rows")

# 2e. B04 row: 7/12, fourteen SVG visuals.
edit(
    PR,
    "Chapters 01–05 Urdu manuscripts, separate teacher answer keys, preliminary source registers and ten original SVG visuals. [Course workspace](../courses/B04-WORSHIP-AND-SPIRITUAL-DISCIPLINE/README.md) | **In progress — 5/12 initial editorial packages**",
    "Chapters 01–07 Urdu manuscripts, separate teacher answer keys, preliminary source registers and fourteen original SVG visuals. [Course workspace](../courses/B04-WORSHIP-AND-SPIRITUAL-DISCIPLINE/README.md) | **In progress — 7/12 initial editorial packages**",
    1, "B04 row",
)

# ------------------------------------------------------------- 3. README.md (root)
RR = "README.md"

# 3a. Glance table: architecture blueprints and manuscript drafting lines.
edit(
    RR,
    "| Architecture blueprints | 493 chapter outlines · 57 book specifications · 56 pathway-edition specs |",
    "| Architecture blueprints | 493 chapter outlines · 57 book specifications · 56 pathway-edition specs · 26 consolidated chapter-outline documents (B03–E07) |",
    1, "glance blueprints",
)
edit(
    RR,
    "| Manuscript drafting | 83 of 99 planned chapters drafted across 8 active workspaces |",
    "| Manuscript drafting | 169 of 183 planned chapters drafted across 14 active workspaces |",
    1, "glance drafting",
)

# 3b. Schools table: School A and School B rows.
edit(
    RR,
    "| **A** | Foundations of Islam and Muslim Identity | 8 | In progress — workspaces under A01, A02, A03, A05, A06 and A07 |",
    "| **A** | Foundations of Islam and Muslim Identity | 8 | In progress — complete first-draft sets in A02, A05, A06, A07 and A08; A03 paused at 10/12; A04 planned |",
    1, "schools A row",
)
edit(
    RR,
    "| **B** | Character, Spirituality and Personal Development | 6 | In progress — YE-05 pathway edition; parent courses planned |",
    "| **B** | Character, Spirituality and Personal Development | 6 | In progress — parent-course first-draft sets complete in B01, B02 and B03; B04 at 7/12; YE-05 pathway edition |",
    1, "schools B row",
)

# 3c. Workstreams header and A06 row; add the six new workstream rows.
edit(
    RR,
    "### Manuscript workstreams — 83 of 99 first-draft chapters `████████▍░ 84%`",
    "### Manuscript workstreams — 169 of 183 first-draft chapters `█████████▎ 92%`",
    1, "workstreams header",
)
edit(
    RR,
    "| Understanding Hadith and the Sunnah | A06 | 7 / 14 | `█████░░░░░ 50%` | Planned placeholder |",
    "| Understanding Hadith and the Sunnah | A06 | 14 / 14 | `██████████ 100%` | Planned placeholder |\n"
    "| Muhammad ﷺ: The Messenger, His Life, His Character and His Mission | A07 | 16 / 16 | `██████████ 100%` | Planned placeholder |\n"
    "| Living by Islamic Law: A Practical Introduction to Hanafi Fiqh | A08 | 15 / 15 | `██████████ 100%` | Planned placeholder |\n"
    "| Beautiful Character: Building the Muslim Personality Through Akhlaq | B01 | 14 / 14 | `██████████ 100%` | Planned placeholder |\n"
    "| The Art of Adab: How a Muslim Lives, Learns and Interacts | B02 | 13 / 13 | `██████████ 100%` | Planned placeholder |\n"
    "| Purifying the Heart: Tazkiyah, Self-Discipline and Spiritual Growth | B03 | 14 / 14 | `██████████ 100%` | Planned placeholder |\n"
    "| Beyond Routine: Developing Khushu, Dhikr, Dua and a Meaningful Relationship With Allah | B04 | 7 / 12 | `█████▊░░░░ 58%` | Planned placeholder |",
    1, "workstreams A06 + new rows",
)

# 3d. About section: mention the consolidated outline documents.
edit(
    RR,
    "specified down to 493 curated chapter outlines and 57 book\n  specifications.",
    "specified down to 493 curated chapter outlines, 57 book\n  specifications and 26 consolidated chapter-outline planning documents (B03–E07).",
    1, "about section",
)

# 3e. Repository map: courses/ annotation.
edit(
    RR,
    "├─ courses/                          # 40 course workspaces (36 parent courses + 4 YE editions)\n│  └─ <COURSE>/                      # Manuscripts · answer keys · SVG assets · source registers · reviews",
    "├─ courses/                          # 40 course workspaces (36 parent courses + 4 YE editions)\n│  └─ <COURSE>/                      # Manuscripts · answer keys · SVG assets · source registers · reviews · consolidated chapters_outline.md (B03–E07)",
    1, "repository map courses",
)

# 3f. Documentation index: consolidated chapter outlines row.
edit(
    RR,
    "| [Course directory](./courses/README.md) | Active manuscript workspaces |",
    "| [Course directory](./courses/README.md) | Active manuscript workspaces and per-course status |\n"
    "| Consolidated chapter outlines | 26 `chapters_outline.md` planning documents, one per course B03–E07, at each course root under [`courses/`](./courses/README.md) |",
    1, "documentation index",
)

# ---------------------------------------------------------------------- report
print()
if failures:
    print(f"{len(failures)} FAILURES — files NOT fully repaired:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("All repairs applied cleanly.")
