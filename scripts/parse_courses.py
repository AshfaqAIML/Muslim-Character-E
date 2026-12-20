#!/usr/bin/env python3
"""Parse all 26 course workspaces (B03-E07) into structured JSON.

Extracts: course architecture fields, volume specs, and every chapter outline.
Output: /home/z/my-project/scripts/courses_data.json
"""
import json
import os
import re
import glob

COURSES_ROOT = "/home/z/my-project/courses"
COURSE_IDS = ["B03", "B04", "B05", "B06",
              "C01", "C02", "C03", "C04", "C05", "C06", "C07",
              "D01", "D02", "D03", "D04", "D05", "D06", "D07", "D08",
              "E01", "E02", "E03", "E04", "E05", "E06", "E07"]


def field(text, label):
    m = re.search(r"-\s*\*\*" + re.escape(label) + r":?\*\*\s*(.+)", text)
    return m.group(1).strip() if m else None


def parse_architecture(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    data = {}
    for label in ["Permanent course ID", "Official course title", "School",
                  "Planned core textbook", "Academic level", "Target age",
                  "Prerequisites", "Primary discipline", "Course status"]:
        data[label] = field(text, label)
    m = re.search(r"## Course Description\s*\n\s*\n(.+?)(?=\n\s*\n##|\Z)", text, re.S)
    data["description"] = m.group(1).strip() if m else None
    m = re.search(r"## Educational Objectives\s*\n\s*\n(.+?)(?=\n\s*\n##|\Z)", text, re.S)
    data["objectives"] = m.group(1).strip() if m else None
    m = re.search(r"## Learning Outcomes\s*\n\s*\n(.+?)(?=\n\s*\n##|\Z)", text, re.S)
    data["outcomes"] = m.group(1).strip() if m else None
    parts = []
    m = re.search(r"## Course Structure — Parts and Units\s*\n(.*?)(?=\n## )", text, re.S)
    if m:
        for row in re.finditer(r"^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*([\d–\-\s,]+)\s*\|", m.group(1), re.M):
            parts.append({"part": int(row.group(1)), "title": row.group(2),
                          "purpose": row.group(3), "chapters": row.group(4).strip()})
    data["parts"] = parts
    vols = []
    m = re.search(r"## Volume Architecture\s*\n(.*?)(?=\n## )", text, re.S)
    if m:
        for row in re.finditer(r"^\|\s*\d+\s*\|\s*([IVX]+)\s*\|\s*(.+?)\s*\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*\[?([^|\]]*)", m.group(1), re.M):
            vols.append({"roman": row.group(1), "theme": row.group(2),
                         "chapters_count": int(row.group(3)),
                         "chapter_range": row.group(4).strip(),
                         "spec": row.group(5).strip()})
    data["volumes"] = vols
    data["quran_anchors"] = field(text, "Qur'anic anchors")
    data["hadith_areas"] = field(text, "Hadith source areas")
    data["scholars"] = field(text, "Relevant scholars")
    data["supplementary"] = field(text, "Supplementary reading")
    data["practical_assignments"] = field(text, "Practical assignments")
    data["final_assessment"] = field(text, "Final assessment")
    pathways = []
    m = re.search(r"## Pathway Editions Mapped to This Course\s*\n\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if m:
        for row in re.finditer(r"-\s*\*\*([A-Z]{2}-\d+)\*\*\s*—\s*(.+)", m.group(1)):
            pathways.append({"id": row.group(1), "title": row.group(2).strip()})
    data["pathways"] = pathways
    cross = []
    m = re.search(r"## Cross-Course Relationships\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if m:
        for row in re.finditer(r"^\|\s*([A-Z]\d{2})\s*\|\s*([A-Z]\d{2})\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", m.group(1), re.M):
            cross.append({"a": row.group(1), "b": row.group(2), "topic": row.group(3),
                          "purpose": row.group(4), "treatment": row.group(5)})
    data["cross_course"] = cross
    return data


def parse_volume_spec(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    data = {}
    m = re.search(r"^#\s+(.+?)\s*—\s*(.+?)\s*$", text, re.M)
    data["book_title"] = m.group(1).strip() if m else None
    data["volume_theme"] = m.group(2).strip() if m else None
    data["planned_chapters"] = field(text, "Planned chapters")
    toc = []
    for row in re.finditer(r"^(\d+)\.\s+\[(.+?)\]\(chapter-outlines/CHAPTER-(\d+)-OUTLINE\.md\)", text, re.M):
        toc.append({"n": int(row.group(1)), "title": row.group(2).strip()})
    data["toc"] = toc
    return data


def parse_chapter_outline(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    data = {}
    m = re.match(r"#\s*Chapter\s+(\d+)\s*—\s*(.+?)\s*$", text, re.M)
    data["number"] = int(m.group(1)) if m else None
    data["title"] = m.group(2).strip().rstrip(".") if m else None
    for label in ["Course ID", "Course Title", "School", "Book Title", "Volume",
                  "Chapter Number", "Target Learner", "Chapter Status"]:
        data[label] = field(text, label)
    m = re.search(r"## Chapter Purpose\s*\n\s*\n(.+?)(?=\n\s*\n##|\Z)", text, re.S)
    data["purpose"] = m.group(1).strip() if m else None
    m = re.search(r"## Learning Objectives\s*\n\s*\nBy the end of this chapter.*?\n\s*\n(.*?)(?=\n\s*\n##|\Z)", text, re.S)
    if m:
        data["objectives"] = [l.lstrip("- ").strip() for l in m.group(1).strip().splitlines() if l.strip()]
    else:
        data["objectives"] = []
    topics = []
    m = re.search(r"## Topics and Subtopics\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if m:
        for t in re.finditer(r"###\s*Topic\s*(\d+)\s*—\s*(.+?)\s*\n(.*?)(?=###\s*Topic|\Z)", m.group(1), re.S):
            subs = [re.sub(r"^\d+\.\s*", "", l.strip()) for l in t.group(3).splitlines() if re.match(r"^\s*\d+\.", l)]
            topics.append({"n": int(t.group(1)), "title": t.group(2).strip(), "subtopics": subs})
    data["topics"] = topics
    m = re.search(r"## Key Questions\s*\n\s*\n(.*?)(?=\n\s*\n##|\Z)", text, re.S)
    data["key_questions"] = [l.lstrip("- ").strip() for l in (m.group(1).strip().splitlines() if m else []) if l.strip()]
    m = re.search(r"## Practical Application\s*\n\s*\n(.*?)(?=\n\s*\n##|\Z)", text, re.S)
    data["practical_application"] = m.group(1).strip() if m else None
    m = re.search(r"## Qur'anic References\s*\n\s*\nCourse-level.*?:\s*(.+?)\.\s*\n", text)
    data["quran_refs"] = m.group(1).strip() if m else None
    m = re.search(r"## Hadith References\s*\n\s*\nCourse-level.*?:\s*(.+?)\.\s*\n", text)
    data["hadith_refs"] = m.group(1).strip() if m else None
    m = re.search(r"## Classical and Academic Sources\s*\n\s*\nCourse-level.*?:\s*(.+?)\.\.\n", text)
    data["classical_refs"] = m.group(1).strip() if m else None
    m = re.search(r"## Visual Resources\s*\n\s*\n(.*?)(?=\n\s*\n)", text, re.S)
    data["visuals"] = [l.lstrip("- ").strip() for l in (m.group(1).strip().splitlines() if m else []) if l.strip().startswith("-")]
    dev = {}
    m = re.search(r"## Future Chapter Development\s*\n(.*?)(?=\n## |\Z)", text, re.S)
    if m:
        for row in re.finditer(r"-\s*(.+?):\s*(.+)", m.group(1)):
            dev[row.group(1).strip()] = row.group(2).strip()
    data["development"] = dev
    return data


def main():
    result = {}
    problems = []
    for cid in COURSE_IDS:
        dirs = glob.glob(os.path.join(COURSES_ROOT, cid + "-*"))
        if not dirs:
            problems.append(f"{cid}: NO DIRECTORY")
            continue
        d = dirs[0]
        entry = {"dir": os.path.basename(d)}
        entry["architecture"] = parse_architecture(os.path.join(d, "COURSE-ARCHITECTURE_v1.0.md"))
        vols = sorted(glob.glob(os.path.join(d, "books", "VOLUME-*")))
        entry["volumes"] = []
        outline_total = 0
        for v in vols:
            vnum = int(re.search(r"VOLUME-(\d+)", v).group(1))
            spec = parse_volume_spec(os.path.join(v, "BOOK-SPECIFICATION-AND-TOC_v1.0.md"))
            outlines = []
            for of in sorted(glob.glob(os.path.join(v, "chapter-outlines", "CHAPTER-*-OUTLINE.md")),
                              key=lambda p: int(re.search(r"CHAPTER-(\d+)-OUTLINE", p).group(1))):
                od = parse_chapter_outline(of)
                od["file"] = os.path.relpath(of, COURSES_ROOT)
                outlines.append(od)
            outline_total += len(outlines)
            entry["volumes"].append({"volume": vnum, "spec": spec, "outlines": outlines})
        entry["outline_total"] = outline_total
        ms = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "CHAPTER-*.md")))
        keys = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "answer-keys", "*.md")))
        sregs = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "source-registers", "*.md")))
        svgs = len(glob.glob(os.path.join(d, "books", "VOLUME-*", "chapters", "visuals", "*.svg")))
        entry["manuscripts"] = ms
        entry["answer_keys"] = keys
        entry["source_registers"] = sregs
        entry["svgs"] = svgs
        entry["has_cod"] = os.path.exists(os.path.join(d, "course_outline_document.md"))
        entry["has_cho"] = os.path.exists(os.path.join(d, "chapters_outline.md"))
        result[cid] = entry

    with open("/home/z/my-project/scripts/courses_data.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)

    expected = {"B03": 14, "B04": 12, "B05": 12, "B06": 12, "C01": 12, "C02": 13,
                "C03": 17, "C04": 12, "C05": 12, "C06": 14, "C07": 13, "D01": 12,
                "D02": 15, "D03": 17, "D04": 16, "D05": 15, "D06": 15, "D07": 14,
                "D08": 14, "E01": 14, "E02": 15, "E03": 14, "E04": 18, "E05": 19,
                "E06": 16, "E07": 16}
    total = 0
    for cid in COURSE_IDS:
        e = result.get(cid)
        if not e:
            continue
        total += e["outline_total"]
        status = "OK" if e["outline_total"] == expected[cid] else f"MISMATCH exp={expected[cid]}"
        arch = e["architecture"]
        print(f"{cid}: outlines={e['outline_total']} ({status}) vols={len(e['volumes'])} "
              f"ms={e['manuscripts']} keys={e['answer_keys']} cod={e['has_cod']} cho={e['has_cho']} "
              f"| status='{arch.get('Course status')}'")
        all_out = [o for v in e["volumes"] for o in v["outlines"]]
        nums = [o["number"] for o in all_out]
        if nums != list(range(1, len(nums) + 1)):
            problems.append(f"{cid}: outline numbering not sequential: {nums}")
        bad_ids = {o["Course ID"] for o in all_out if o["Course ID"] != cid}
        if bad_ids:
            problems.append(f"{cid}: outlines carry wrong course ID {bad_ids}")
    print(f"\nTOTAL outlines: {total}")
    print("\nPROBLEMS:" if problems else "\nNo problems found.")
    for p in problems:
        print(" -", p)


if __name__ == "__main__":
    main()
