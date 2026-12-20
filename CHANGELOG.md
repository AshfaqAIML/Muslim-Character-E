# Changelog — Muslim Character (English Edition)

Dated record of every delivery to this repository. The Urdu-first
[master repository](https://github.com/AshfaqAIML/Muslim-Character) keeps its own
changelog; this file records the English edition only.

## 20 December 2026 — English edition founded: 41-course outline baseline and project structure

- **Transferred the complete consolidated chapter-outline baseline from the Urdu-first
  master repository: 41 `chapters_outline.md` planning documents — one per course
  (A01–A08, B01–B06, C01–C07, D01–D08, E01–E07 and YE-01–YE-05), no sharing between
  courses.** Course and chapter titles are verbatim from the master's approved sources
  (Master Curriculum Catalogue and architecture documents); every document carries the
  standard honesty guardrails — a planning document, not a manuscript, not scholarly
  approval, not a publication release.
- **Synced the B06 and C01 outline documents to the master's latest state**
  (commit `3d668ed0`), which records the Urdu workspaces' per-chapter production
  progress through 20 December 2026 (B06 12/12 initial packages; C01 12/12). The other
  39 documents match the master at the same snapshot.
- **Added the project structure, mirroring the master repository's conventions:**
  this changelog; a root README (identity, architecture, honesty principle, repository
  map, progress, documentation index); the edition charter under
  `progress-status/00-project-foundation/`; the progress dashboard and per-course
  status ledger under `progress-status/`; contributing standards; licence status;
  agent working rules; and GitHub pull-request and issue templates.
- **Mirrored the master's outline-generation tooling for provenance:** the
  `chapters-outline-generator/` one-shot pipeline (parse → generate → audit) that
  produced the consolidated B03–E07 outline documents, and the `scripts/` workspace
  (catalogue data, generator and audit scripts) behind the A-series, B01–B02 and
  later outline deliveries. Both folders are carried verbatim from the master (state
  `ba420875`, unchanged since the founding snapshot `3d668ed0`); their paths follow the
  master's `courses/` layout, so they operate inside the master checkout and serve here
  as the provenance record of the baseline.
- **Honest scope, stated plainly:** this repository contains no English manuscript, no
  review record and no web platform. Every English production workstream is
  **Not started**. The Urdu master snapshot (18 workspaces, 215 of 232 initial chapter
  packages) is recorded in the course status ledger as source material for future
  English work — not as English progress.
