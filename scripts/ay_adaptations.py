#!/usr/bin/env python3
"""Per-course configuration and adaptation data for the batch-2 chapters_outline.md
generator (A01-A04 and the Young Explorers editions YE-01..YE-05).

Every entry is grounded in the repository's own documents, read at the state
recorded in the generator: the Master Curriculum Catalogue (course blocks, Part VII
dependency diagrams, Part IX ownership table), the Master Course-and-Book
Architecture, each course's own architecture / book specification / completion
status / review records, the Age-Based Learning Pathways document, the Source
Verification Policy, the Editorial Style Guide, the Assessment Framework, the
Safeguarding policy and the production workflow.

Nothing here invents religious content, claims scholarly approval, or converts a
proposal into an approval. Chapter titles quoted in the entries are verbatim from
the controlling source named for each course.
"""

# Successor links. Parent courses follow the catalogue Part VII "Foundational
# learning pathway" diagram; pathway editions follow the Age-Based Learning
# Pathways Year One/Year Two sequence.
FORWARD_AY = {
    "A01": "A02 — The Foundations of Iman: What Muslims Believe (catalogue Part VII foundational learning pathway successor)",
    "A02": "A03 — Understanding Islam: Shariah, Fiqh, Iman and Ihsan (catalogue Part VII foundational learning pathway successor)",
    "A03": "A04 — The Qur'an and A08 — Hanafi Fiqh (catalogue Part VII foundational pathway branches)",
    "A04": "A05 — Understanding the Qur'an: Tafsir and Thematic Study (catalogue Part VII foundational pathway successor)",
    "YE-01": "YE-02 — The Beautiful Stories of the Prophets (Young Explorers Year One, Term Two; that book is still planned with no workspace)",
    "YE-02": "YE-03 — My Beloved Prophet Muhammad ﷺ (Young Explorers Year One, Term Three)",
    "YE-03": "YE-04 — Discovering Islam: My First Islamic Beliefs (Young Explorers Year One, Term Four)",
    "YE-04": "YE-05 — The Good Muslim: Manners and Beautiful Character (Young Explorers Year One, Term Four)",
    "YE-05": "No successor book within Year One; the pathway continues in Year Two with YE-06 — My First Salah and Worship Workbook (Age-Based Learning Pathways, Year Two Term One)",
}

# Part IX ownership rows (Master Curriculum Catalogue) relevant to each course.
# Pathway editions inherit their parent course's ownership row via the parent
# alignment recorded here.
OWNERSHIP_AY = {
    "A01": ("Tawheed", "A01, A02", "D01, D04", "Core theology belongs to A; contemporary applications belong to D"),
    "A02": ("Tawheed", "A01, A02", "D01, D04", "Core theology belongs to A; contemporary applications belong to D"),
    "A03": ("Tawheed", "A01, A02", "D01, D04", "Core theology belongs to A; contemporary applications belong to D (A03 maps the whole religion; A01/A02 own the creedal core)"),
    "A04": ("Qur'an", "A04, A05", "All schools", "A establishes interpretation; other schools apply relevant verses"),
    "YE-01": ("Tawheed (child edition)", "A01, A02", "D01, D04", "Inherited from parent course A01; the child edition teaches, it does not re-own"),
    "YE-02": ("Seerah/Prophetic stories (child edition)", "A07", "B, E", "Inherited from the Prophetic-studies parent material; parent-course code not yet confirmed"),
    "YE-03": ("Seerah (child edition)", "A07", "B, E", "A owns Prophetic biography; the child edition narrates selected age-appropriate events"),
    "YE-04": ("Tawheed (child edition)", "A01, A02", "D01, D04", "Inherited from parent course A02 (working crosswalk, decision D-05 open)"),
    "YE-05": ("Akhlaq / Adab (child edition)", "B01, B02", "A, C, D", "Inherited from parent courses B01/B02; B establishes the ethical framework"),
}

# Master architecture cross-course overlap register rows mentioning each course.
OVERLAP_AY = {
    "A01": ("A01 | A02", "A01 develops love and knowledge of Allah; A02 systematises the six articles of Iman", "A01 owns the Creator's names/attributes devotional treatment; A02 owns the creedal structure; cross-reference between them"),
    "A02": ("A01 | A02", "A01 develops love and knowledge of Allah; A02 systematises the six articles of Iman", "A01 owns the Creator's names/attributes devotional treatment; A02 owns the creedal structure; cross-reference between them"),
    "A03": ("A03 | A08", "A03 explains the conceptual map of Islam; A08 teaches Hanafi legal practice", "A03 keeps the overview chapter; A08 owns all rulings; A03 links forward to A08"),
    "A04": ("A04 | A05", "A04 covers revelation and sciences; A05 teaches thematic Tafsir", "A04 owns preservation, structure and recitation; A05 owns meaning and themes"),
    "YE-01": ("A01 | A02", "A01 develops love and knowledge of Allah; A02 systematises the six articles of Iman", "The child edition teaches the A01 themes at child level; it does not pre-empt A02's creedal structure"),
    "YE-02": ("A07 | E01", "A07 is Prophetic biography and character; E01 is the community and caliphate history", "The child edition tells selected Prophetic stories at child level; full biography belongs to the parent Seerah course"),
    "YE-03": ("A07 | E01", "A07 is Prophetic biography and character; E01 is the community and caliphate history", "The child edition narrates selected events of the Prophet's ﷺ life; broader history belongs elsewhere"),
    "YE-04": ("A01 | A02", "A01 develops love and knowledge of Allah; A02 systematises the six articles of Iman", "The child edition introduces the six articles at child level (working crosswalk to A02, decision D-05 open)"),
    "YE-05": ("B01 | B02", "B01 builds the inner science of character; B02 teaches outward conduct", "The child edition combines child-level Akhlaq and Adab; it is not a replacement for either parent textbook"),
}

# Course-level configuration. Values are verbatim quotes or faithful summaries of
# the named workspace document; the generator adds the live-parsed parts
# (chapter lists, manuscripts, outline files) at run time.
CFG = {
    "A01": {
        "dir": "A01-KNOWING-ALLAH",
        "book_title": "Knowing Allah: Discovering Our Creator, His Attributes, Mercy and Wisdom",
        "school": "School A — Foundations of Islam and Muslim Identity",
        "level": "Foundation I–II, with advanced supplementary edition",
        "age": "7–15; introductory adult edition",
        "prereq": "None",
        "discipline": "Aqeedah and introductory theology",
        "status": "Planned — architecture, volume specification and 10 chapter outline files exist; no parent-course manuscript. Its child edition YE-01 has 12/12 first editorial drafts.",
        "identity_src": "architecture",
        "desc_src": "architecture",
        "obj_src": "architecture",
        "source_areas": {
            "quran": "1:1–7; 2:21–22; 2:255; 3:190–191; 51:56; 59:22–24; 67:1–4; 112:1–4.",
            "hadith": "Sahih al-Bukhari and Sahih Muslim, Kitab al-Tawhid and narrations on Allah's mercy, remembrance and reliance; Jami al-Tirmidhi, chapters on supplication and Divine remembrance. Specific narrations require edition-level registration.",
            "scholars": "Imam al-Tahawi, Imam al-Maturidi, Imam Abu Mansur al-Maturidi, Imam al-Nasafi, Imam al-Ghazali, Imam Ahmad Raza Khan.",
            "supplementary": "Selected passages from *Al-Aqa'id al-Nasafiyya*, *Al-Fiqh al-Akbar* (with attribution and recension caution), *Ihya Ulum al-Din*, and *Asma Allah al-Husna* scholarship approved by the advisory board.",
        },
        "practical": "Prepare a reflective illustrated presentation on ten Divine names., Maintain a gratitude and reflection journal., Identify signs of creation through observation and research., Explain how belief in Allah should influence one everyday decision..",
        "final": "Conceptual assessment, Qur'anic reference exercise, reflective portfolio and an oral explanation of Tawheed.",
        "ms_note": None,
    },
    "A02": {
        "dir": "A02-FOUNDATIONS-OF-IMAN",
        "book_title": "The Foundations of Iman: Aqeedah, Prophethood, Angels, Revelation and the Hereafter",
        "school": "School A — Foundations of Islam and Muslim Identity",
        "level": "Foundation II–Intermediate",
        "age": "11–18",
        "prereq": "A01 recommended",
        "discipline": "Sunni Aqeedah",
        "status": "In progress — 12/12 first editorial drafts with answer keys, a cumulative assessment draft, source-verification Batches 01–03 and a consolidated reference register; printed-source collation, qualified scholarly review and publication approval remain outstanding.",
        "identity_src": "architecture+catalogue",
        "desc_src": "catalogue",
        "obj_src": "catalogue",
        "source_areas": {
            "quran": "2:177; 2:285; 4:136; 6:101–103; 21:25; 33:40; 54:49; 57:22–23.",
            "hadith": "Sahih Muslim, Kitab al-Iman, especially the Hadith of Jibril; Sahih al-Bukhari, Kitab al-Iman and Kitab al-Qadr; Jami al-Tirmidhi, chapters concerning Divine decree and belief.",
            "scholars": "Imam Abu Hanifa, Imam al-Maturidi, Imam al-Tahawi, Imam al-Nasafi, Imam al-Ash'ari, Imam al-Ghazali, Imam Ahmad Raza Khan.",
            "supplementary": "*Al-Aqa'id al-Nasafiyya*, *Sharh al-Aqa'id al-Nasafiyya*, *Al-Aqidah al-Tahawiyyah*, selected portions of *Al-Fiqh al-Akbar* and *Al-Dawlat al-Makkiyya*.",
        },
        "practical": "Construct a concept map of the six articles of Iman., Prepare a presentation explaining Prophethood., Examine the relationship between Divine knowledge and human accountability., Complete a guided comparison of foundational Sunni theological terminology..",
        "final": "Written examination, concept map, source-based assessment and a supervised oral explanation of foundational beliefs.",
        "ms_note": "Twelve chapter manuscripts live in `chapters/` (Urdu-first first drafts); twelve chapter answer keys, a cumulative assessment and its answer key live in `assessments/`; the consolidated reference register, edition-lock register and verification batches live in `reviews/`. No chapter-outline files and no visual assets exist for this course yet.",
        "extra_sources": [
            "courses/A02-FOUNDATIONS-OF-IMAN/A02-COMPLETION-STATUS_v1.0.md (current production state)",
            "courses/A02-FOUNDATIONS-OF-IMAN/A02-WHOLE-COURSE-EDITORIAL-AUDIT_v1.0.md",
            "courses/A02-FOUNDATIONS-OF-IMAN/COURSE_REFERENCE_POLICY_v1.0.md",
            "courses/A02-FOUNDATIONS-OF-IMAN/reviews/A02-CONSOLIDATED-REFERENCE-REGISTER_v1.0.md (editorial index of 105 Qur'anic and 30 Hadith chapter-level entries)",
            "courses/A02-FOUNDATIONS-OF-IMAN/reviews/A02-SOURCE-EDITION-LOCK-AND-COLLATION-REGISTER_v1.0.md",
            "courses/A02-FOUNDATIONS-OF-IMAN/reviews/A02-SOURCE-VERIFICATION-BATCH-01_v1.0.md through BATCH-03_v1.0.md",
            "Chapter manuscripts `chapters/CHAPTER-01-*.md` through `CHAPTER-12-*.md` and chapter answer keys `assessments/CHAPTER-01-ANSWER-KEY.md` through `CHAPTER-12-ANSWER-KEY.md` (see the chapter production status below)",
        ],
    },
    "A03": {
        "dir": "A03-UNDERSTANDING-ISLAM",
        "book_title": "Living Islam: The Foundations, Structure and Practice of the Muslim Faith",
        "school": "School A — Foundations of Islam and Muslim Identity",
        "level": "Foundation II–Intermediate",
        "age": "11–19",
        "prereq": "A01 and A02, or equivalent knowledge",
        "discipline": "Islamic studies and introductory Fiqh",
        "status": "In progress — chapters 1–10 of 12 exist as first editorial drafts with separate answer keys and original SVG visuals; chapters 11–12 remain planned (outline only); printed-source collation, qualified scholarly review and publication approval remain outstanding.",
        "identity_src": "architecture+catalogue",
        "desc_src": "catalogue",
        "obj_src": "catalogue",
        "source_areas": {
            "quran": "2:177; 2:208; 3:19; 5:3; 16:90; 49:13; 98:5.",
            "hadith": "Sahih Muslim, Kitab al-Iman and Hadith of Jibril; Sahih al-Bukhari, Kitab al-Iman and Kitab al-Ilm; Al-Muwatta, sections on worship and conduct.",
            "scholars": "Imam Abu Hanifa, Abu Yusuf, Muhammad al-Shaybani, Imam al-Shafi'i, Imam Malik, Imam Ahmad, Shah Waliullah Dehlawi, Imam al-Nawawi.",
            "supplementary": "*Al-Muwatta*, *Al-Risala* by Imam al-Shafi'i for comparative legal methodology, *Al-Insaf fi Bayan Sabab al-Ikhtilaf* by Shah Waliullah, and introductory Hanafi jurisprudence.",
        },
        "practical": "Create a diagram connecting Islam, Iman and Ihsan., Classify examples of beliefs, acts of worship and ethical obligations., Research the historical development of the four Sunni Madhhabs., Write an explanation of why scholarly disagreement is not necessarily a rejection of Islam..",
        "final": "Written examination, Islamic terminology assessment and a research presentation on the Hanafi school.",
        "ms_note": "Chapter manuscripts live in `chapters/` with separate answer keys in `chapters/answer-keys/` and original SVG visuals in `assets/`; the twelve chapter outline files live in `books/VOLUME-01/chapter-outlines/`.",
        "extra_sources": [
            "courses/A03-UNDERSTANDING-ISLAM/A03-COMPLETION-STATUS_v1.0.md (current production state)",
            "courses/A03-UNDERSTANDING-ISLAM/BOOK_SPECIFICATION_AND_PROPOSED_TOC_v1.0.md (workspace-level proposed TOC)",
            "courses/A03-UNDERSTANDING-ISLAM/reviews/A03-SCOPE-AND-SOURCE-PLAN_v1.0.md",
            "courses/A03-UNDERSTANDING-ISLAM/chapters/README.md and assets/README.md",
            "Chapter manuscripts `chapters/CHAPTER-01-*.md` through `CHAPTER-10-*.md`, their answer keys and original SVG visuals (see the chapter production status below)",
        ],
        "discrepancies": [
            "The master architecture's School A row for A03 records '3/12 first drafts', which lags the workspace completion record of 18 December 2026 (chapters 1–10 drafted). This document follows the workspace completion record as current; the master architecture row is recorded here as a discrepancy for its owner, not silently resolved.",
            "The individual chapter outline files' Chapter Status lines do not all reflect the current workspace state (for example CHAPTER-03-OUTLINE.md still reads 'Planned — Outline Only' while its manuscript, answer key and visual are committed). This document follows the workspace completion record as current; the stale outline status lines are recorded here as a discrepancy for the workspace owner, not silently resolved.",
        ],
    },
    "A04": {
        "dir": "A04-THE-QURAN-REVELATION-RECITATION-AND-SCIENCES",
        "book_title": "The Qur'an: Its Revelation, Preservation, Structure and Sciences",
        "school": "School A — Foundations of Islam and Muslim Identity",
        "level": "Foundation II–Intermediate",
        "age": "10–18",
        "prereq": "Ability to read or receive guided support in Arabic",
        "discipline": "Qur'anic studies and Ulum al-Qur'an",
        "status": "Planned — architecture, volume specification and 13 chapter outline files exist; no manuscript.",
        "identity_src": "architecture",
        "desc_src": "architecture",
        "obj_src": "architecture",
        "source_areas": {
            "quran": "2:2; 2:121; 15:9; 17:9; 17:106; 25:32; 96:1–5; 75:16–19.",
            "hadith": "Sahih al-Bukhari, Kitab Fada'il al-Qur'an and Kitab al-Ilm; Sahih Muslim, Kitab Salat al-Musafirin and narrations on Qur'anic recitation and excellence; Jami al-Tirmidhi, chapters on the virtues of the Qur'an.",
            "scholars": "Zarkashi, Suyuti, Ibn al-Jazari, Ibn Kathir, al-Tabari, al-Nasafi and Shah Waliullah Dehlawi.",
            "supplementary": "*Al-Burhan fi Ulum al-Qur'an*, *Al-Itqan fi Ulum al-Qur'an*, *Al-Nashr fi al-Qira'at al-Ashr* and *Al-Fawz al-Kabir fi Usul al-Tafsir*.",
        },
        "practical": "Prepare a timeline of Qur'anic revelation., Identify Makki and Madani surahs., Complete guided recitation and Tajwid practice., Prepare a comparison between translation, Tafsir and Tadabbur..",
        "final": "Oral recitation assessment, Qur'anic structure examination, reference-identification exercise and a research portfolio.",
        "ms_note": None,
    },
    "YE-01": {
        "dir": "YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH",
        "book_title": "میرا پہلا سفر: اللہ تعالیٰ کی معرفت (My First Journey to Knowing Allah)",
        "school": "Pathway edition — Young Explorers (7–10), The Muslim Generation programme",
        "level": "Young Explorers child edition (Year One, Term One)",
        "age": "7–10 years",
        "prereq": "None (first Young Explorers book)",
        "discipline": "Child-level Aqeedah: knowing Allah, Tawheed, gratitude, du'a and good conduct",
        "parent": "A01 — Knowing Allah (child edition; the A01 architecture records YE-01 as an existing manuscript edition)",
        "status": "In progress — chapters 1–12 of the working child edition exist as first editorial drafts with separate answer keys; a first whole-book consistency pass is recorded; full proofread, source-format restoration, translation collation, age-suitability review and qualified scholarly review remain outstanding.",
        "identity_src": "spec",
        "desc_src": "spec",
        "obj_src": "none",
        "source_areas": {
            "quran": "The book specification requires every Qur'anic quotation to be verified letter-by-letter against a selected printed Mushaf before use; the child-level explanatory meanings must be labelled separately and never presented as the Kanz-ul-Iman translation. No book-level anchor list is fixed in the specification; chapter-level references are recorded in the drafts and the reference review.",
            "hadith": "Every report requires collection, book/chapter, number (edition-specific), narrator, wording, variant and grading registered through the approved register; the Hadith reference-location audit has corrected edition-specific identifiers where the consulted record uses sub-references.",
            "scholars": "No book-level scholar list is defined for this child edition; scholarly orientation is the responsible Sunni Hanafi, South Asian Ahl-e-Sunnat (Barelvi) tradition, and every religious interpretation requires qualified review before publication.",
            "supplementary": "The original supplied DOCX (336 pages) recovered in `source/ORIGINAL_CHAPTERS_DOCX.md`; the 12-chapter alignment and transfer plan; the manuscript recovery and editorial audit; the Qur'an and Hadith reference review; the whole-book editorial review.",
        },
        "practical": "The specification's per-chapter editorial standard requires comprehension questions, a practical activity, personal reflection and a vocabulary treasury in every chapter; the current drafts implement these. No separate course-level practical-assignment list is fixed in the specification.",
        "final": "No final assessment is fixed in the specification; the completion gate requires standardised answer keys, learning-outcome coverage and a final book assessment before the edition is treated as complete.",
        "ms_note": "The current working edition lives in `edition-drafts/` (12 chapters plus separate answer keys). The `chapters/` directory holds the recovered source transcription of the supplied DOCX (source chapters 1–11 and 13–20 recovered; the source chapter 12 body was never supplied and is documented rather than invented; the source chapter 21 time-management preview is recorded as outline only). The book specification records that the edition's Chapter 12 is a new closing editorial draft, not a recovery of the missing source chapter.",
        "extra_sources": [
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/YE-01-COMPLETION-STATUS_v1.0.md (current production state, updated 17 December 2026)",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/YE-01-12-CHAPTER-ALIGNMENT-AND-TRANSFER-PLAN_v1.0.md",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/MANUSCRIPT_RECOVERY_AND_EDITORIAL_AUDIT_v1.1.md",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/QURAN_AND_HADITH_REFERENCE_REVIEW_v1.0.md",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/CURRICULUM_ALIGNMENT_AUDIT_v1.0.md",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/reviews/EDITORIAL-BATCH-01-CHAPTERS-01-02_v1.0.md and reviews/WHOLE-BOOK-EDITORIAL-REVIEW_v1.0.md",
            "courses/YE-01-MY-FIRST-JOURNEY-TO-KNOWING-ALLAH/source/ORIGINAL_CHAPTERS_DOCX.md",
            "Edition drafts `edition-drafts/CHAPTER-01-*.md` through `CHAPTER-12-*.md` with separate answer keys (see the chapter production status below)",
        ],
        "discrepancies": [
            "The A01 course architecture's Course status line reads 'Manuscript workspace exists — see below', while the master architecture's A01 row records the parent course as planned with the child edition drafted. This document follows the master architecture row for the parent course and the YE-01 completion record for the edition; the ambiguity is recorded here for the workspace owner, not silently resolved.",
        ],
    },
    "YE-02": {
        "dir": "YE-02-THE-BEAUTIFUL-STORIES-OF-THE-PROPHETS",
        "book_title": "The Beautiful Stories of the Prophets (pathways-document title; no Urdu working title exists yet)",
        "school": "Pathway edition — Young Explorers (7–10), The Muslim Generation programme",
        "level": "Young Explorers child edition (Year One, Term Two)",
        "age": "7–10 years",
        "prereq": "Follows YE-01 in the Young Explorers Year One sequence",
        "discipline": "Prophetic stories and lessons (child level)",
        "parent": "Prophetic stories and lessons (as recorded in the edition specification and the pathways document); no parent-course code has been confirmed for this edition",
        "status": "Planned — no manuscript and no chapter outline exists. Only the catalogue entry exists: the age-based pathways document supplies the title, focus and placement, and the edition specification records that no specification, manuscript, chapter list or answer key exists yet.",
        "identity_src": "edition-spec",
        "desc_src": "edition-spec",
        "obj_src": "none",
        "source_areas": {
            "quran": "None recorded. No specification exists; nothing may be invented here.",
            "hadith": "None recorded. No specification exists; nothing may be invented here.",
            "scholars": "None recorded. No specification exists; nothing may be invented here.",
            "supplementary": "None recorded. No specification exists; nothing may be invented here.",
        },
        "practical": "None recorded. The commissioning requirements in the edition specification are the only guidance that exists.",
        "final": "None recorded. The commissioning requirements in the edition specification are the only guidance that exists.",
        "ms_note": "No workspace existed before this document. This directory was created to hold the course-level planning reference requested for the Young Explorers series; it contains no content claims beyond the edition specification and the pathways entry.",
        "extra_sources": [
            "progress-status/02-books-and-learning-content/pathway-editions/YE-02-EDITION-SPECIFICATION_v1.0.md (the only existing record for this edition)",
            "progress-status/01-curriculum-architecture/pathways/AGE_BASED_ISLAMIC_LEARNING_PATHWAYS_v1.0.md (title, focus and placement)",
        ],
    },
    "YE-03": {
        "dir": "YE-03-MY-BELOVED-PROPHET-MUHAMMAD",
        "book_title": "میرے محبوب نبی حضرت محمد ﷺ (My Beloved Prophet Muhammad ﷺ)",
        "school": "Pathway edition — Young Explorers (7–10), The Muslim Generation programme",
        "level": "Young Explorers child edition (Year One, Term Three)",
        "age": "7–10 years",
        "prereq": "Follows YE-02 in the Young Explorers Year One sequence",
        "discipline": "Introductory Seerah and Shama'il (child level)",
        "parent": "A07 — The Life of Prophet Muhammad ﷺ in the Master Curriculum Catalogue; A05 in the separate legacy Book Catalogue — the crosswalk is unresolved (decision D-05); the working crosswalk is YE-03 → A07 (master architecture)",
        "status": "Paused (handover recorded 2026-12-17) — all twelve chapter manuscripts and separate answer keys are committed as first editorial drafts; the generated digital-reader seed has all twelve as DRAFT and passed CI; initial Urdu line edit 12/12 with detailed proofread 4/12; printed-source collation, qualified review, safeguarding, assessment and production deployment remain open.",
        "identity_src": "spec",
        "desc_src": "spec",
        "obj_src": "spec",
        "source_areas": {
            "quran": "The specification requires every Qur'anic quotation to be matched letter-by-letter against a selected printed Mushaf; the Qur'anic locator audit (first pass complete, 24 verse groups) checked online verse locators and contextual claim limits; Arabic Mushaf and Kanz-ul-Iman printed collation remain open.",
            "hadith": "The master Seerah/Hadith source register consolidates 78 online locators; the online Hadith locator audit (first pass complete, 33 distinct locators) checked collection/page matches; the early-Seerah historical-report locator audit corrected source links in Chapters 1, 2, 4, 7, 8 and 9. Printed edition selection is a candidate shortlist only — no physical copy identified or selected.",
            "scholars": "No book-level scholar list is defined for this child edition; the specification requires qualified Seerah/Hadith review, and every historical report's transmission status must be assessed individually rather than treated as established hadith.",
            "supplementary": "The printed-edition selection proposal (publisher/catalogue metadata, no copy evidence yet); the claim-level collation tracker (ready, editions not selected); the cross-chapter consistency review; the whole-book editorial audit.",
        },
        "practical": "The specification's per-chapter teaching structure applies where suitable (a clear question or interest-catching introduction, learning objectives, the main lesson, verified references, an everyday example, key terms, summary with comprehension questions and an age-appropriate activity, teacher/parent notes, and a separate answer key); not every element is forced into every chapter.",
        "final": "No final assessment is fixed in the specification; the next production sequence requires the whole-book Urdu copy-edit, qualified Seerah/Hadith review, child pedagogy and safeguarding review, and final assessment before the book is treated as complete.",
        "ms_note": "Chapter manuscripts live in `chapters/` with separate answer keys in `chapters/answer-keys/` and original SVG teaching diagrams in `assets/` (all twelve chapters); eleven review records live in `reviews/`. The exact pause point and resume sequence are recorded in the handover note.",
        "extra_sources": [
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/YE-03-COMPLETION-STATUS_v1.0.md (current production state)",
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/reviews/YE-03-HANDOVER-AND-PAUSE-POINT-2026-12-17.md (exact pause point and resume sequence)",
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/reviews/YE-03-MASTER-SOURCE-REGISTER_v1.0.md (78 online locators)",
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/reviews/YE-03-QURAN-LOCATOR-AUDIT_v1.0.md, reviews/YE-03-ONLINE-HADITH-LOCATOR-AUDIT_v1.0.md and reviews/YE-03-HISTORICAL-REPORT-LOCATOR-AUDIT_v1.0.md",
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/reviews/YE-03-CLAIM-LEVEL-COLLATION-TRACKER_v1.0.md and reviews/YE-03-PRINTED-EDITION-SELECTION-PROPOSAL_v1.0.md",
            "courses/YE-03-MY-BELOVED-PROPHET-MUHAMMAD/reviews/YE-03-URDU-LINE-EDIT-LOG_v1.0.md, reviews/YE-03-CROSS-CHAPTER-CONSISTENCY-REVIEW_v1.0.md and reviews/YE-03-WHOLE-BOOK-EDITORIAL-AUDIT_v1.0.md",
            "Chapter manuscripts `chapters/CHAPTER-01-*.md` through `CHAPTER-12-*.md`, their answer keys and original SVG visuals (see the chapter production status below)",
        ],
    },
    "YE-04": {
        "dir": "YE-04-DISCOVERING-ISLAM-MY-FIRST-ISLAMIC-BELIEFS",
        "book_title": "Discovering Islam: My First Islamic Beliefs (Urdu working title: اسلام کی پہچان: میرے پہلے اسلامی عقائد)",
        "school": "Pathway edition — Young Explorers (7–10), The Muslim Generation programme",
        "level": "Young Explorers child edition (Year One, Term Four)",
        "age": "7–10 years",
        "prereq": "Follows YE-03 in the Young Explorers Year One sequence",
        "discipline": "Basic Islamic beliefs and introductory religious literacy (child level)",
        "parent": "A02 — The Foundations of Iman (working crosswalk; decision D-05 open)",
        "status": "In progress — all twelve chapter first drafts, answer keys and original SVG visuals created; initial cross-chapter editorial consistency review phase 1 complete with follow-up open; source edition selection is BLOCKED (exact editions not identified); qualified scholarly review, Urdu line edit, child-suitability, assessment and safeguarding reviews not started.",
        "identity_src": "spec",
        "desc_src": "spec",
        "obj_src": "spec",
        "source_areas": {
            "quran": "Qur'an 2:285 (belief in Allah, His angels, His Books and His Messengers) is the specification's named anchor; exact Arabic, Urdu translation and interpretation must be checked against the printed editions chosen for the project.",
            "hadith": "The Hadith of Jibril in Sahih Muslim 8a (Islam, Iman, Ihsan and the six articles) and Sahih al-Bukhari 8 (the Five Pillars) are the specification's named anchors; exact context and wording require printed-edition collation.",
            "scholars": "No book-level scholar list is defined for this child edition; the specification requires curriculum-owner and qualified scholarly review of the A02 mapping and the final chapter scope.",
            "supplementary": "The scope and source plan; the source edition lock and collation register (editions not yet identified); the initial editorial consistency review.",
        },
        "practical": "The specification's chapter structure applies per chapter (learning objectives; a short accessible Urdu lesson; key terms with simple explanations; one relevant Qur'anic or Hadith source note where appropriate; a clearly labelled child-friendly explanation; a visual element where it improves understanding; comprehension questions, true/false questions and a practical reflection/activity; a short recap; a separate teacher-facing answer key).",
        "final": "End-of-book assessment should test recognition and understanding, not advanced theological argument (specification, Teaching and assessment).",
        "ms_note": "Chapter manuscripts live in `chapters/` with separate answer keys in `chapters/answer-keys/` and original SVG visuals in `assets/` (all twelve chapters). The digital reader integration is complete (all 12 chapters seeded as clearly labelled DRAFTs; routes `/library/ye-04` and `/read/ye-04/<chapter-slug>`).",
        "extra_sources": [
            "courses/YE-04-DISCOVERING-ISLAM-MY-FIRST-ISLAMIC-BELIEFS/YE-04-COMPLETION-STATUS_v1.0.md (current production state, updated 18 December 2026)",
            "courses/YE-04-DISCOVERING-ISLAM-MY-FIRST-ISLAMIC-BELIEFS/reviews/YE-04-SCOPE-AND-SOURCE-PLAN_v1.0.md",
            "courses/YE-04-DISCOVERING-ISLAM-MY-FIRST-ISLAMIC-BELIEFS/reviews/YE-04-SOURCE-EDITION-LOCK-AND-COLLATION-REGISTER_v1.0.md",
            "courses/YE-04-DISCOVERING-ISLAM-MY-FIRST-ISLAMIC-BELIEFS/reviews/YE-04-EDITORIAL-CONSISTENCY-REVIEW_v1.0.md",
            "Chapter manuscripts `chapters/CHAPTER-01-*.md` through `CHAPTER-12-*.md`, their answer keys and original SVG visuals (see the chapter production status below)",
        ],
    },
    "YE-05": {
        "dir": "YE-05-THE-GOOD-MUSLIM-MANNERS-AND-BEAUTIFUL-CHARACTER",
        "book_title": "The Good Muslim: Manners and Beautiful Character (Urdu working title: اچھا مسلمان: اخلاق اور بہترین آداب)",
        "school": "Pathway edition — Young Explorers (7–10), The Muslim Generation programme",
        "level": "Young Explorers child edition (Year One, Term Four)",
        "age": "7–10 years",
        "prereq": "Runs alongside YE-04 in the Young Explorers Year One, Term Four",
        "discipline": "Child-level Akhlaq and Adab",
        "parent": "B01 — Akhlaq; B02 — Adab (child-level pathway edition; the completion record requires the final parent-course crosswalk to be confirmed)",
        "status": "In progress — chapters 1–5 of the proposed twelve-chapter sequence exist as first editorial drafts with separate answer keys and original SVG visuals; chapters 6–12 remain planned; printed-source selection, qualified scholarly review, Urdu line edit, child-suitability, assessment and safeguarding reviews not started.",
        "identity_src": "spec",
        "desc_src": "spec",
        "obj_src": "spec",
        "source_areas": {
            "quran": "Primary Qur'anic references expected across the book (specification): Qur'an 16:90; 17:23–24; 24:27–28; 31:18–19; 33:21; 49:11–13; 68:4. Individual reports must be checked separately for wording, reference, context and grading where relevant.",
            "hadith": "Hadith selection will draw from established collections such as Sahih al-Bukhari, Sahih Muslim, Riyad al-Salihin and Al-Adab al-Mufrad (specification); individual reports must be checked separately for wording, reference, context and grading where relevant.",
            "scholars": "The initial course mapping draws on the Master Curriculum Catalogue's B01 and B02 outlines; no book-level scholar list is defined for this child edition. The child edition must not present itself as a completed or approved adult Akhlaq or Adab textbook.",
            "supplementary": "The scope and source plan (initial draft) and the visual asset register.",
        },
        "practical": "The specification's standard chapter structure applies per chapter (learning objectives in child-friendly language; a complete Urdu lesson with home, school and community examples; Qur'anic or Hadith references with source-status clearly stated; child-friendly explanatory meanings labelled as such; a visual diagram where it improves understanding; key vocabulary, comprehension questions, true/false and matching activities; a practical activity that does not shame, expose or compare children; a short summary and further-reading/source note; a separate teacher/parent answer key).",
        "final": "Possible final portfolio (specification): a seven-day kindness and responsibility journal, a personal Adab handbook, or a classroom/family manners project. No activity should require children to reveal private family conflict or personal wrongdoing.",
        "ms_note": "Chapter manuscripts live in `chapters/` with separate answer keys in `chapters/answer-keys/` and original SVG visuals in `assets/` (chapters 1–5); the scope and source plan and the visual asset register live in the workspace.",
        "extra_sources": [
            "courses/YE-05-THE-GOOD-MUSLIM-MANNERS-AND-BEAUTIFUL-CHARACTER/YE-05-COMPLETION-STATUS_v1.0.md (current production state, updated 18 December 2026)",
            "courses/YE-05-THE-GOOD-MUSLIM-MANNERS-AND-BEAUTIFUL-CHARACTER/reviews/YE-05-SCOPE-AND-SOURCE-PLAN_v1.0.md",
            "courses/YE-05-THE-GOOD-MUSLIM-MANNERS-AND-BEAUTIFUL-CHARACTER/chapters/README.md and assets/README.md",
            "Chapter manuscripts `chapters/CHAPTER-01-*.md` through `CHAPTER-05-*.md`, their answer keys and original SVG visuals (see the chapter production status below)",
        ],
    },
}

# Per-course adaptation guidance, in the pattern of chapters-outline-generator/adaptations.py.
ADAPT_AY = {
    "A01": {
        "discipline_note": (
            "A01 is the curriculum's home of introductory Aqeedah: knowing Allah, His Oneness, "
            "His beautiful Names and Attributes, creation, human purpose and the responsive life "
            "of gratitude, trust and awareness of Allah — for learners aged 7–15 with an "
            "introductory adult edition, taught within the responsible Sunni Hanafi, South Asian "
            "Ahl-e-Sunnat orientation and requiring specialist Aqeedah review before any manuscript."
        ),
        "sensitive": [
            ("Chapter 05 — Allah's Attributes: Knowledge, Power, Mercy and Wisdom", "Divine Attributes must be presented within the approved Maturidi framework; anthropomorphic readings are excluded, and the outline itself requires Aqeedah specialist review."),
            ("Chapter 03 — The Oneness of Allah: Understanding Tawheed", "Tawheed must be taught without polemical comparisons of other traditions; worship of Allah alone is taught positively."),
            ("Whole course", "the wide 7–15 age band requires age-differentiated examples; reflection remains private and optional; no learner's faith is graded."),
        ],
        "specialist_reviews": [
            "Qualified Sunni Hanafi / South Asian Ahl-e-Sunnat Aqeedah specialist (the course architecture itself requires specialist scholarly review for Aqeedah).",
            "Tafsir review for every Qur'anic passage quoted.",
            "Hadith specialist for every narration on Allah's names, mercy, remembrance and reliance.",
            "Educational review for the 7–15 age band and the introductory adult edition.",
        ],
        "source_warnings": [
            "Divine Names and Attributes language requires precise Maturidi terminology; devotional simplifications must not introduce anthropomorphic readings.",
            "*Al-Fiqh al-Akbar* is listed with attribution and recension caution in the catalogue itself; do not cite recensions without verification.",
        ],
        "pending": [
            "Exact printed Mushaf and Urdu translation editions are not yet locked in this workspace.",
            "Hadith printed editions and numbering systems are not yet selected.",
            "The scholarly reviewer panel for Aqeedah content is not yet assigned (D-06).",
            "Decisions D-03 (single-volume allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "A02": {
        "discipline_note": (
            "A02 systematises the six articles of Iman, Prophethood, revealed books, angels, the "
            "Last Day, Divine decree and the foundations of Sunni belief in the explicitly adopted "
            "Hanafi-Maturidi approach, for learners aged 11–18. Its workspace is a reconciliation "
            "workspace: twelve Urdu-first first drafts exist, and the review gates in the central "
            "pending-work tracker remain authoritative."
        ),
        "sensitive": [
            ("Chapter 09 — Death, Barzakh, Resurrection and Accountability", "unseen realities are taught only through established Qur'anic and Hadith evidence; no sensational or invented descriptions; no judgments about the fate of particular deceased persons."),
            ("Chapter 10 — Jannah and Jahannam", "warning is balanced with Allah's mercy, repentance and justice; the final fate of named individuals is never assigned."),
            ("Chapter 11 — Divine Decree and Human Responsibility", "Qadar is taught without fatalism and without using destiny as an excuse for sin or negligence; technical Hanafi-Maturidi discussions of human acts and kasb are reserved for qualified review."),
            ("Chapter 12 — Introduction to Sunni Aqeedah and the Hanafi-Maturidi Tradition", "keep Hanafi Fiqh, Maturidi Kalam and the South Asian Barelvi scholarly-historical tradition distinct; do not imply all Hanafis are Maturidi or all Sunnis are Barelvi; no sectarian hostility or careless takfir."),
        ],
        "specialist_reviews": [
            "Qualified Sunni Hanafi / South Asian Ahl-e-Sunnat Aqeedah specialist for every article of faith, the Qadar chapters and the Hanafi-Maturidi framing (D-06).",
            "Hadith specialist for every narration, including the Hadith of Jibril and the Khatm-e-Nubuwwat reports.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for the 11–18 age band and the cumulative assessment.",
        ],
        "source_warnings": [
            "The chosen Kanz-ul-Iman edition is not available in the current Library PDF inventory; every Urdu translation quotation remains uncollated until the exact publisher/printing/translator is identified.",
            "The consolidated reference register is an editorial index of online locator checks (105 Qur'anic and 30 Hadith chapter-level entries), not printed-edition verification or scholarly approval.",
            "When discussing previous scriptures, distinguish the original revelation from later textual history and avoid unsupported blanket claims (workspace editorial safeguard).",
        ],
        "pending": [
            "Exact printed Mushaf and Urdu translation (Kanz-ul-Iman) editions are not yet identified.",
            "Hadith printed editions and numbering systems are not yet selected.",
            "Hanafi-Maturidi framing requires qualified scholarly review and advisory-board ratification.",
            "No parts/units grouping has been proposed for this course; any future grouping is a new owner decision (the catalogue's chapter numbering remains controlling).",
        ],
    },
    "A03": {
        "discipline_note": (
            "A03 maps the comprehensive structure of Islam — Islam, Iman and Ihsan, the five "
            "pillars, Shariah, Fiqh, Madhhabs and the relationship between belief and everyday "
            "practice — for learners aged 11–19. Introductory Fiqh and Madhhab content requires "
            "Hanafi specialist scholarly review before publication."
        ),
        "sensitive": [
            ("Chapter 08 — Why Do Sunni Muslims Follow Madhhabs?", "the chapter must explain the institutional basis of following a recognised Madhhab without polemics against other lawful approaches."),
            ("Chapter 09 — Introduction to the Hanafi School", "historical presentation must stay within verified sources; no sectarian superiority claims."),
            ("Chapter 06 — Shariah: Divine Guidance for Human Life", "Shariah is presented as divine guidance; modern-legal comparisons belong to School D and are not litigated here."),
        ],
        "specialist_reviews": [
            "Qualified Hanafi jurist for Fiqh, Madhhab and legal-methodology explanations (the architecture requires Hanafi specialist review; D-06).",
            "Hadith and Tafsir review for every religious quotation (the Hadith of Jibril anchors the Islam/Iman/Ihsan map).",
            "Educational review for the 11–19 age band and the terminology assessment.",
        ],
        "source_warnings": [
            "The scope and source plan records chapter-level online locators for chapters 1–10; online locator checks are not printed-source collation.",
            "Disputed datings and attributions in Madhhab history must be presented with their sources rather than as settled fact.",
        ],
        "pending": [
            "Confirm the formal course crosswalk and prerequisite placement against A01 and A02 (completion-record review gate).",
            "Confirm the exact scope of the proposed Sunni/Hanafi and South Asian Ahl-e-Sunnat/Barelvi framing with the scholarly advisory board.",
            "Exact printed Mushaf and Kanz-ul-Iman editions are not yet selected; Hadith and classical Fiqh/Usul editions are not yet selected.",
            "No parts/units grouping has been proposed for this course; any future grouping is a new owner decision (the catalogue's chapter numbering remains controlling).",
        ],
    },
    "A04": {
        "discipline_note": (
            "A04 introduces the Qur'an as divine revelation: its structure, compilation, "
            "transmission, recitation, preservation, Makki and Madani classification and "
            "introductory Qur'anic sciences, for learners aged 10–18 who can read Arabic or "
            "receive guided support. It owns preservation, structure and recitation; meaning "
            "and themes belong to A05."
        ),
        "sensitive": [
            ("Chapter 08 — Introduction to Qira'at", "Qira'at are presented as authenticated transmission schools; no reading is dismissed and none is elevated beyond the documented tradition."),
            ("Chapter 09 — Tajwid and Correct Recitation", "practice expectations must respect the 10–18 age band and learners still learning to read Arabic; no shaming of recitation ability."),
            ("Chapter 13 — Respect, Adab and Everyday Relationship With the Qur'an", "respect is taught positively; never as fear-based compliance or public embarrassment."),
        ],
        "specialist_reviews": [
            "Qur'anic sciences specialist for Ulum al-Qur'an content (the architecture records specialist scholarly review as recommended for this subject matter; D-06).",
            "Hadith specialist for every report from Fada'il al-Qur'an chapters.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for the 10–18 age band and the oral recitation assessment.",
        ],
        "source_warnings": [
            "Qira'at and Tajwid rules must be stated from the classical sources (Zarkashi, Suyuti, Ibn al-Jazari) rather than from modern practice summaries.",
            "Compilation-history narratives must follow the verified classical accounts; no invented dialogue or dramatised scenes of the Companions.",
        ],
        "pending": [
            "Exact printed Mushaf and Urdu translation editions are not yet locked in this workspace.",
            "Hadith printed editions and numbering systems are not yet selected.",
            "The scholarly reviewer panel is not yet assigned (D-06).",
            "Decisions D-03 (single-volume allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "YE-01": {
        "discipline_note": (
            "YE-01 is the Young Explorers child edition of A01 — Knowing Allah: it distributes "
            "A01's ten learning themes across a working twelve-chapter child sequence in easy, "
            "flowing, standard Urdu for ages 7–10. The twelve-chapter map remains a working "
            "editorial plan against the ten A01 themes; it is not formally accepted curriculum."
        ),
        "sensitive": [
            ("Chapter 05 — اللہ تعالیٰ کے خوبصورت نام اور صفات", "nine selected Names are introduced with the explicit note that they are not an exhaustive list; Allah's perfect Attributes are distinguished from created qualities; anthropomorphic readings are excluded."),
            ("Whole book", "the specification forbids fear-, shame- or threat-based teaching; children's goodness, sincerity or spiritual worth is never graded; children are never pressed to disclose private matters, trauma or family conflict; respect is paid to play, rest, health, disability and differing home situations; a personal pledge is never turned into an oath, vow or new religious obligation."),
            ("Source chapter 21 (time management)", "recorded as outline only; it is source material for future editorial work and is not part of the current twelve-chapter edition."),
        ],
        "specialist_reviews": [
            "Qualified Aqeedah review of Tawhid, Names, Attributes, hearing, seeing, knowledge and mercy language (completion-record gate).",
            "Qualified Hadith review with full narrator, Arabic matn, chain/variant, edition and grading register.",
            "Qur'anic Arabic verification against the declared Mushaf and word-for-word comparison of Urdu translation with Kanz-ul-Iman; child-level explanatory meanings must be labelled separately and never presented as the Kanz-ul-Iman translation.",
            "Age-suitability and safeguarding review for ages 7–10.",
        ],
        "source_warnings": [
            "The source DOCX was a page-extracted transcription; semantic headings, dialogue, lists, Arabic quotations and tables still require structural restoration (completion record).",
            "The edition's Chapter 12 is a new closing editorial draft: the original source chapter 12 body was never supplied and is documented rather than invented (book specification).",
            "Qur'an 65:3 (Chapter 9) and 13:28 (Chapter 10) were added in the editorial pass and still require printed-edition collation (completion record).",
        ],
        "pending": [
            "The working twelve-chapter child sequence awaits formal acceptance (completion-record gate).",
            "Exact printed Mushaf and the chosen Kanz-ul-Iman edition are not yet locked; the current Library PDF inventory contained no identifiable selected edition.",
            "Hadith numbering editions are not yet selected; the full narrator, matn, chain/variant and grading register is outstanding.",
            "Standardised answer keys, learning-outcome coverage and the final book assessment remain to be checked.",
        ],
    },
    "YE-02": {
        "discipline_note": (
            "YE-02 is the planned Young Explorers child edition for Prophetic stories and "
            "lessons (Year One, Term Two). Only its catalogue entry exists: the age-based "
            "pathways document supplies the title, focus and placement, and the edition "
            "specification records that no specification, manuscript, chapter list or answer "
            "key exists yet. This planning document deliberately claims nothing further."
        ),
        "sensitive": [
            ("Whole book (when commissioned)", "prophetic narratives must follow the verified sources; no invented dialogue may be attributed to Prophets; the pathway editorial rule requires original age-appropriate books, not shortened adult manuscripts."),
        ],
        "specialist_reviews": [
            "None assignable yet: no specification exists. When commissioned, a qualified specification must be derived from the parent course's architecture, and the full publication gates of the Books & Manuscript Catalogue §8 apply (edition specification).",
        ],
        "source_warnings": [
            "Nothing exists to verify. No title beyond the pathways entry, no chapter list, no sources and no dates may be invented in any future specification; the library already carries this title as a placeholder with no readable chapters (edition specification).",
        ],
        "pending": [
            "D-05 — the parent-course crosswalk for the Prophetic-stories edition (A07 in the Master Curriculum Catalogue versus A05 in the legacy Book Catalogue) is unresolved for the Seerah family; no parent-course code has been confirmed for this edition.",
            "A qualified specification defining audience, outcomes and scope, derived from the parent course's architecture (edition-specification commissioning requirement 1).",
            "An original chapter outline appropriate to the pathway age band — pathway editions are new books, not shortened adult manuscripts (edition-specification commissioning requirement 2).",
            "The full publication gates of the Books & Manuscript Catalogue §8 (edition-specification commissioning requirement 3).",
        ],
    },
    "YE-03": {
        "discipline_note": (
            "YE-03 is the Young Explorers child edition for introductory Seerah and Shama'il "
            "(Year One, Term Three): the Prophet's ﷺ life, calling, key events, mercy, "
            "truthfulness, trustworthiness, worship, family conduct and best character, in "
            "easy Urdu for ages 7–10. It narrates selected verified events; it does not "
            "retell full histories, and wars and political events are taught without "
            "unnecessary detail or sensationalism."
        ),
        "sensitive": [
            ("Chapter 07 — مکہ میں آزمائشیں اور ہجرتِ حبشہ", "persecution and conflict are introduced non-graphically, with patience and steadfastness; children are never frightened or shamed."),
            ("Chapter 12 — فتح مکہ، حجۃ الوداع اور آپ ﷺ کی میراث", "the passing of the Prophet ﷺ is introduced gently and with dignity; the chapter ends on practical responsibility, not grief."),
            ("Shama'il content", "physical descriptions of the Prophet ﷺ are included only where the source is strong, the reference complete and it is age-necessary; the book's real focus is character, habits, worship and mercy (specification). No depiction of the Prophet ﷺ, the Prophets, or symbolic human representation is permitted."),
            ("Whole book", "questions are never mocked; children are not pressed to disclose private or family matters; love of the Prophet ﷺ is never measured by feelings or numbers; worship and character training proceed through love, understanding, gradualism and practical example."),
        ],
        "specialist_reviews": [
            "Qualified Seerah/Hadith review of every historical report; a report's place in a Seerah book does not by itself make it an authentic hadith — each narration's status, chain and scholarly assessment is examined separately (specification).",
            "Qur'anic locator and claim-fit audit followed by Arabic Mushaf and Kanz-ul-Iman printed collation (currently blocked: editions not locked).",
            "Child pedagogy and safeguarding review after the complete first draft.",
            "Historical chronology: where chronologies differ, cautious and clear wording is used rather than unnecessarily precise dates (specification).",
        ],
        "source_warnings": [
            "The printed-edition selection is a candidate shortlist prepared from publisher/catalogue metadata; no physical copy has been identified or selected (collation tracker).",
            "The initial outline is not formal curriculum-board approval; chapters 1–12 are editorial drafts, not source-verified final lessons; a reference locator alone does not establish the authenticity of a historical report or the accuracy of a quotation (completion record).",
            "The parent-course crosswalk (A07 in the Master Curriculum Catalogue; A05 in the legacy Book Catalogue) is unresolved; no contradictory code is treated as final here (specification).",
        ],
        "pending": [
            "D-05 — resolve or formally record the A05/A07 parent-course crosswalk (completion-record next-production step 1).",
            "Qur'an printed-source collation is BLOCKED: the selected Mushaf edition is not locked; the selected Kanz-ul-Iman edition is not identified (completion record).",
            "Qualified Seerah/Hadith review has not yet been provided; child pedagogy and safeguarding review is open.",
            "Whole-book Urdu copy-edit has not started; final assessment and publication package come after the review gates.",
        ],
    },
    "YE-04": {
        "discipline_note": (
            "YE-04 is the Young Explorers child edition of A02 — The Foundations of Iman "
            "(working crosswalk, Year One, Term Four): it explains the difference between "
            "Islam and Iman through the Hadith of Jibril, introduces the Five Pillars and the "
            "Six Articles of Iman, and gives each belief a short, understandable chapter — "
            "without turning a first introduction into advanced theology or a list of "
            "technical disputes."
        ),
        "sensitive": [
            ("Chapter 08 — آخرت اور قیامت پر ایمان", "the Last Day, resurrection and accountability are taught in a hopeful, age-appropriate way (specification)."),
            ("Chapter 09 — جنت، جہنم اور اللہ تعالیٰ کا انصاف", "hope, mercy, responsibility and the reality of the Hereafter without frightening detail (specification)."),
            ("Chapter 10 — تقدیر پر ایمان اور ہماری کوشش", "Allah's knowledge and decree, human choice and responsibility; no fatalistic simplification (specification)."),
            ("Whole book", "teaching uses short explanations, everyday examples, simple diagrams, gentle oral discussion, matching and sorting activities; a child's sincerity or spiritual worth is never graded; end-of-book assessment tests recognition and understanding, not advanced theological argument (specification)."),
        ],
        "specialist_reviews": [
            "Qualified scholarly review of the full course, including Aqeedah wording, Fiqh boundaries, references and teacher answer keys (completion-record next-production step 3).",
            "Exact Arabic, Hadith context, Urdu translation and interpretation must be checked against the printed editions chosen for the project (specification); source edition selection is currently BLOCKED.",
            "Urdu line edit and child-suitability review after the manuscript drafts.",
            "Assessment and safeguarding review before final release.",
        ],
        "source_warnings": [
            "The source edition lock and collation register records that actual publisher, printing and edition details plus inspectable source pages are still required; the first citation corrections from the consistency audit are committed, but printed collation has not begun.",
            "The proposed mapping to A02 and the final chapter scope require curriculum-owner and qualified scholarly review (specification).",
            "Chapter 12's SVG remains registered as a course asset but is not embedded in its manuscript (completion record) — the reader integration reflects the manuscript, not the asset register.",
        ],
        "pending": [
            "D-05 — confirm the YE-04 → A02 working crosswalk (master architecture outstanding decisions).",
            "Source edition selection is BLOCKED: exact Mushaf, Kanz-ul-Iman and Hadith editions not yet identified (edition-lock register).",
            "Qualified scholarly review, Urdu line edit, child-suitability, assessment and safeguarding reviews are not started.",
            "The dedicated YE-04 reader-sync CI workflow's full verification remains pending (re-run in progress at the time of the completion record).",
        ],
    },
    "YE-05": {
        "discipline_note": (
            "YE-05 is the Young Explorers child edition for Akhlaq and Adab (Year One, Term "
            "Four), combining the most relevant child-level learning from the parent "
            "disciplines B01 and B02. It is an age-specific pathway edition, not a complete "
            "replacement for either parent textbook. Akhlaq refers here to qualities of "
            "character and Adab to respectful conduct in particular situations — an age-level "
            "teaching aid, not an absolute scholarly definition (specification)."
        ),
        "sensitive": [
            ("Chapter 02 — رسول اللہ ﷺ کا بہترین کردار", "the Prophet ﷺ is presented as the model of excellent character using verified sources, with cross-links to YE-03; no full Seerah retelling or depiction."),
            ("Chapter 11 — غصہ، معافی اور غلطی کی اصلاح", "managing anger safely, apologising, forgiveness and repairing harm are taught without shaming; forgiveness is never used to excuse harm to the child."),
            ("Chapter 12 — روزمرہ آداب، آن لائن اخلاق اور میرا عملی منصوبہ", "digital manners are introduced respectfully; the personal character plan is never a public comparison of children."),
            ("Whole book", "the specification forbids activities that shame, expose or compare children; observation, scenario discussion, matching, oral explanations, short written responses, role-play and a personal habit portfolio are the assessment tools; a child may demonstrate understanding through different examples (specification)."),
        ],
        "specialist_reviews": [
            "Qualified scholarly review (the completion record's review gate); the child edition must not present itself as a completed or approved adult Akhlaq or Adab textbook (specification).",
            "Printed Qur'an and Hadith editions, Kanz-ul-Iman translation choices, Urdu wording and all religious interpretations require source collation and qualified review (specification).",
            "Urdu line edit and child-suitability review after the draft set.",
            "Assessment and safeguarding review before final release.",
        ],
        "source_warnings": [
            "Printed-source selection has NOT STARTED: exact Mushaf, Kanz-ul-Iman and Hadith editions are not selected (completion record).",
            "The proposed parent-course alignment to B01/B02 requires confirmation; the completion record's first review gate is to confirm the final parent-course crosswalk for the child-level B01/B02 edition.",
            "Chapters 6–12 have no manuscripts: no content, no objectives and no visuals exist for them yet; nothing may be invented for them in this planning document.",
        ],
        "pending": [
            "Confirm the final parent-course crosswalk for the child-level B01/B02 edition (completion-record review gate 1).",
            "Select and record exact Mushaf and Kanz-ul-Iman editions; select exact Hadith editions (review gates 2–3).",
            "Create a claim-to-source register for all chapters (review gate 4).",
            "Obtain qualified scholarly review; complete Urdu proofreading, child-suitability, answer-key, assessment and safeguarding checks; define and verify digital reader integration (review gates 5–8).",
        ],
    },
}
