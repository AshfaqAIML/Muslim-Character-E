#!/usr/bin/env python3
"""Follow-up refresh: B04 advanced to Chapters 01-08 (owner's Chapter 08
package landed while the repair was being prepared). Update the repaired
status documents and CHANGELOG to the same state.
"""
import os
import sys

ROOT = "/home/z/my-project"
failures = []


def edit(path, old, new, count=1, label=""):
    full = os.path.join(ROOT, path)
    text = open(full, encoding="utf-8").read()
    hits = text.count(old)
    if hits != count:
        failures.append(f"{path} [{label}]: expected {count}, found {hits}: {old[:70]!r}")
        return
    open(full, "w", encoding="utf-8").write(text.replace(old, new))
    print(f"OK {path} [{label}]")


# courses/README.md -----------------------------------------------------------
CR = "courses/README.md"
edit(CR,
     "Chapters 01–07 initial Urdu editorial packages: manuscripts, separate teacher keys, preliminary source registers and fourteen original SVG visuals; 7/12. Source collation and review gates open. Next: Chapter 08.",
     "Chapters 01–08 initial Urdu editorial packages: manuscripts, separate teacher keys, preliminary source registers and sixteen original SVG visuals; 8/12. Source collation and review gates open. Next: Chapter 09.",
     1, "B04 row")
edit(CR,
     "Chapters 01–07 have initial Urdu manuscripts, separate teacher keys, preliminary source registers and fourteen original SVG visuals; progress is **7/12**.",
     "Chapters 01–08 have initial Urdu manuscripts, separate teacher keys, preliminary source registers and sixteen original SVG visuals; progress is **8/12**.",
     1, "tail progress")
edit(CR,
     "Chapter 08 — *Night Worship and Personal Devotion* — is next.",
     "Chapter 09 — *Gratitude and Consistency* — is next.",
     1, "tail next chapter")

# progress-status/README.md ---------------------------------------------------
PR = "progress-status/README.md"
edit(PR,
     "B04 Chapters 01–07 initial Urdu editorial packages drafted (7/12).",
     "B04 Chapters 01–08 initial Urdu editorial packages drafted (8/12).",
     1, "School B row")
edit(PR,
     "Chapters 01–07 Urdu manuscripts, separate teacher answer keys, preliminary source registers and fourteen original SVG visuals. [Course workspace](../courses/B04-WORSHIP-AND-SPIRITUAL-DISCIPLINE/README.md) | **In progress — 7/12 initial editorial packages**",
     "Chapters 01–08 Urdu manuscripts, separate teacher answer keys, preliminary source registers and sixteen original SVG visuals. [Course workspace](../courses/B04-WORSHIP-AND-SPIRITUAL-DISCIPLINE/README.md) | **In progress — 8/12 initial editorial packages**",
     1, "B04 row")

# README.md (root) ------------------------------------------------------------
RR = "README.md"
edit(RR,
     "| Manuscript drafting | 169 of 183 planned chapters drafted across 14 active workspaces |",
     "| Manuscript drafting | 170 of 183 planned chapters drafted across 14 active workspaces |",
     1, "glance drafting")
edit(RR,
     "### Manuscript workstreams — 169 of 183 first-draft chapters `█████████▎ 92%`",
     "### Manuscript workstreams — 170 of 183 first-draft chapters `█████████▎ 93%`",
     1, "workstreams header")
edit(RR,
     "| Beyond Routine: Developing Khushu, Dhikr, Dua and a Meaningful Relationship With Allah | B04 | 7 / 12 | `█████▊░░░░ 58%` | Planned placeholder |",
     "| Beyond Routine: Developing Khushu, Dhikr, Dua and a Meaningful Relationship With Allah | B04 | 8 / 12 | `██████▋░░░ 67%` | Planned placeholder |",
     1, "B04 workstream row")

# CHANGELOG.md ----------------------------------------------------------------
CH = "CHANGELOG.md"
edit(CH,
     "B04 (Chapters 01–07 of 12, fourteen SVGs, next Chapter 08 — was 5/12)",
     "B04 (Chapters 01–08 of 12, sixteen SVGs, next Chapter 09 — was 5/12)",
     1, "changelog B04 repair bullet")
edit(CH,
     "(A06 14/14, A07 16/16, A08 15/15, B01 14/14, B02 13/13, B03 14/14, B04 7/12): **169 of 183 first-draft chapters across 14 active workspaces (92%)**",
     "(A06 14/14, A07 16/16, A08 15/15, B01 14/14, B02 13/13, B03 14/14, B04 8/12): **170 of 183 first-draft chapters across 14 active workspaces (93%)**",
     1, "changelog workstreams bullet")
edit(CH,
     "**Delivery state (19 December 2026, pushed through `609ba22` + the repair commit):** all of the above is on GitHub `main` (26 documents verified in the remote tree; internal and independent audits green).",
     "**Delivery state (19 December 2026):** all of the above is on GitHub `main` (26 documents verified in the remote tree; internal and independent audits green). The owner's B04 Chapter 08 package landed concurrently with this delivery; every document above records B04 at Chapters 01–08 of 12.",
     1, "changelog delivery state")

print()
if failures:
    print(f"{len(failures)} FAILURES:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("All B04 8/12 updates applied.")
