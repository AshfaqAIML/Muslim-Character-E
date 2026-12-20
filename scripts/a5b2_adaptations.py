#!/usr/bin/env python3
"""Per-course configuration and adaptation data for the batch-3 chapters_outline.md
generator (A05-A08, B01 and B02 — the six remaining parent courses).

Every entry is grounded in the repository's own documents, read at the state
recorded in the generator: the Master Curriculum Catalogue (course blocks, Part
VII dependency diagrams, Part IX ownership table, Part XII specialist-review
list), the Master Course-and-Book Architecture (course index rows and overlap
register), each course's own architecture / volume specifications / chapter
outlines / README / completion records, the Source Verification Policy, the
Editorial Style Guide, the Assessment Framework, the Safeguarding policy and
the production workflow.

Nothing here invents religious content, claims scholarly approval, or converts
a proposal into an approval. Chapter titles quoted in the entries are verbatim
from the Master Curriculum Catalogue.
"""

# Successor courses within the catalogue's Part VII dependency diagrams.
FORWARD_LINKS_A5B2 = {
    "A05": "A06 — Understanding Hadith and the Sunnah (catalogue Part VII foundational pathway successor: A04 and A08 converge into A06)",
    "A06": "A07 — The Life of Prophet Muhammad ﷺ: Seerah and Shama'il (catalogue Part VII foundational pathway successor)",
    "A07": "E01 — Islamic History: The Prophetic Era and the Rashidun Caliphate (the catalogue's civilisation pathway continues from A07 Seerah into the advanced schools)",
    "A08": "A06 — Understanding Hadith and the Sunnah (catalogue Part VII foundational pathway: A04 and A08 converge into A06)",
    "B01": "B02 — Adab, B03 — Tazkiyah and B05 — Developing a Muslim Identity (catalogue Part VII character-pathway branches from B01)",
    "B02": "B04 — Worship and Spiritual Discipline (catalogue Part VII character-pathway successor after the B02/B03/B05 convergence)",
}

# Part IX ownership rows (Master Curriculum Catalogue) relevant to each course.
# A08 has no Part IX subject row (Fiqh is not a listed subject there); its
# A03|A08 overlap-register row carries the boundary instead.
OWNERSHIP_A5B2 = {
    "A05": ("Qur'an", "A04, A05", "All schools", "A establishes interpretation; other schools apply relevant verses"),
    "A06": ("Hadith", "A06", "All schools", "A owns source verification; subject courses use approved Hadith references"),
    "A07": ("Seerah", "A07", "B, E", "A owns Prophetic biography; others study selected examples"),
    "B01": ("Akhlaq", "B01", "C, D, E", "B establishes the ethical framework; other schools apply it"),
    "B02": ("Adab", "B02", "A, C, D", "B owns systematic manners and etiquette"),
}

# Master architecture cross-course overlap register rows mentioning each course.
OVERLAP_A5B2 = {
    "A05": ("A04 | A05", "A04 covers revelation and sciences; A05 teaches thematic Tafsir", "A04 owns preservation, structure and recitation; A05 owns meaning and themes"),
    "A07": ("A07 | E01", "A07 is Prophetic biography and character; E01 is the community and caliphate history", "A07 owns the Makkan/Madinan life; E01 starts from the community perspective and links to A07"),
    "A08": ("A03 | A08", "A03 explains the conceptual map of Islam; A08 teaches Hanafi legal practice", "A03 keeps the overview chapter; A08 owns all rulings; A03 links forward to A08"),
    "B01": ("B01 | B02", "B01 builds the inner science of character; B02 teaches outward conduct", "B01 owns virtues and their definition; B02 owns situations and etiquette; mutual cross-references"),
    "B02": ("B01 | B02", "B01 builds the inner science of character; B02 teaches outward conduct", "B01 owns virtues and their definition; B02 owns situations and etiquette; mutual cross-references"),
}

# Architecture "Course status" overrides. The architectures of A07, A08, B01 and
# B02 carry stale or vague status lines while their first-draft chapter sets are
# committed; the fresher workspace records (READMEs and the committed files
# themselves) are followed here, and the stale lines are recorded as
# discrepancies. A05 and A06 architectures are current and need no override.
COURSE_STATUS_OVERRIDE = {
    "A07": ("In progress — Chapters 01–16 first editorial drafts committed across Volumes I–III, "
            "each with a separate teacher answer key, a preliminary source register and original "
            "SVG visuals; review gates open"),
    "A08": ("In progress — Chapters 01–15 first editorial drafts committed across Volumes I–III, "
            "each with a separate teacher answer key, a preliminary source register and original "
            "SVG visuals; review gates open"),
    "B01": ("In progress — Chapters 01–14 first editorial drafts committed (single volume), each "
            "with a separate teacher answer key, a preliminary source register and original SVG "
            "visuals; review gates open"),
    "B02": ("In progress — Chapters 01–13 first editorial drafts committed (single volume), each "
            "with a separate teacher answer key, a preliminary source register and original SVG "
            "visuals; review gates open"),
}

# Extra source documents to list in Section A (beyond the standard set the
# builder emits: architecture, README, volume specifications, chapter outlines).
EXTRA_SOURCES = {
    "A05": [
        "courses/A05-UNDERSTANDING-THE-QURAN-TAFSIR-AND-THEMATIC-STUDY/A05-COMPLETION-STATUS_v1.0.md (current production state, updated 18 December 2026)",
    ],
}

# Per-course adaptation guidance, in the pattern of
# chapters-outline-generator/adaptations.py.
ADAPT_A5B2 = {
    "A05": {
        "discipline_note": (
            "A05 is the curriculum's home of applied Tafsir: how to approach interpretation "
            "responsibly, the foundational surahs (al-Fatihah, al-Ikhlas, al-Asr), the social and "
            "family surahs (al-Hujurat, Luqman, al-Isra, al-Rahman) and the thematic studies "
            "(prophets and human history, justice and human dignity, knowledge and reflection, the "
            "Hereafter, and building a Qur'an-centred life), taught through the recognised "
            "classical Tafsir tradition the catalogue names (al-Tabari, Ibn Kathir, al-Qurtubi, "
            "al-Nasafi, al-Baydawi, al-Suyuti, Naeemuddin Muradabadi, Muhammad Shafi) for learners "
            "aged 14–25 with an adult edition. The Master Curriculum Catalogue's Part XII names "
            "A05: Tafsir among the subjects requiring particularly careful specialist review."
        ),
        "sensitive": [
            ("Chapter 01 — How to Approach the Tafsir of the Qur'an", "the boundaries of interpretation must be taught through the classical criteria (transmitted tafsir, language, context, the sciences of the Qur'an) without declaring who today is or is not a qualified interpreter, and without polemics against any school or tradition."),
            ("Chapters 02–08 — the surah studies", "the current drafts deliberately avoid uncollated verbatim Qur'anic Arabic and published Urdu translation quotations; no verbatim Arabic or Kanz-ul-Iman wording may enter any chapter before the printed editions are selected and collated (workspace completion record)."),
            ("Chapter 10 — Justice, Mercy and Human Dignity and Chapter 12 — Accountability, Hope and the Hereafter", "justice and warning must be balanced with mercy and hope; the final fate of no individual or group may be assigned; contemporary political grievances must not be read into the verses."),
            ("Whole course", "the 14–25 band with an adult edition requires age-appropriate depth; learners' personal reflections stay private; the course must never present itself as authorising independent authoritative Tafsir — the catalogue's own practical assignment requires reflection 'without claiming an independent authoritative Tafsir'."),
        ],
        "specialist_reviews": [
            "Qualified Sunni Hanafi / South Asian Ahl-e-Sunnat Tafsir specialist (the Master Curriculum Catalogue Part XII names A05: Tafsir among the subjects requiring particularly careful specialist review).",
            "Hadith specialist for every supporting narration (for example the one-third-of-the-Qur'an report in Chapter 03 and the reports cited in Chapters 12–13).",
            "Aqidah review wherever the studied surahs touch the Divine names and attributes (for example al-Fatihah's and al-Rahman's names of Allah).",
            "Educational review for the 14–25 age band and the adult edition.",
        ],
        "source_warnings": [
            "Classical Tafsir descriptions in the drafts are introductory study summaries, not exhaustive methodological classifications; each characterisation of a Tafsir work must be attributed to its source (workspace completion record).",
            "Classical Tafsir edition control has not started: the online locators recorded for chapters 02–13 are navigation aids only; exact title, author, editor, publisher, printing, volume and page records do not exist yet.",
            "Khazain al-Irfan and Ma'ariful Qur'an quotations require the exact publisher and printing to be identified before any word is quoted; a source being named in a bibliography does not prove that a particular edition or page was consulted.",
            "Chapter 06 (Surah Luqman) shares family-education material with C03 — Parenting in Islam; C03's volumes are planned with no manuscripts, so A05 owns the Tafsir treatment and links forward without treating C03 as a completed source (workspace completion record).",
        ],
        "pending": [
            "Exact printed Mushaf and Kanz-ul-Iman translation editions are not yet selected; printed collation is BLOCKED until they are.",
            "Hadith printed editions and numbering systems are not yet selected.",
            "Specialist Tafsir review, Hanafi/Sunni framing review, Urdu proofreading, educational review and visual review have not started.",
            "Digital reader integration has not been developed for A05.",
            "Decisions D-03 (three-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "A06": {
        "discipline_note": (
            "A06 is the curriculum's home of Hadith and Sunnah studies: why the Sunnah matters, "
            "its relationship with the Qur'an, the Companions as transmitters, the early "
            "preservation of Hadith, the development of the collections, the sanad and matn, the "
            "science of narrators, the grading system, fabricated narrations and their detection, "
            "the six major Sunni collections, Hadith commentaries, Hanafi juristic reasoning and "
            "responsible citation — for learners aged 14–25 with an adult edition. The Master "
            "Curriculum Catalogue's Part XII names A06: Hadith among the subjects requiring "
            "particularly careful specialist review, and its learning outcomes insist that "
            "narration grading requires specialist knowledge."
        ),
        "sensitive": [
            ("Chapter 08 — Sahih, Hasan and Da'if and Chapter 09 — Fabricated Narrations and Their Detection", "grading is a specialist discipline: the course teaches how grading works and never trains learners to issue gradings themselves; fabricated-narration examples must come from the classical literature, and no living person or contemporary work may be branded a fabricator on the course's own authority."),
            ("Chapter 12 — Hadith and Hanafi Jurisprudential Reasoning", "recognised juristic differences between the schools must be presented with the adab of scholarly difference: the Hanafi method is taught positively, never polemically against other Sunni schools."),
            ("Chapter 14 — Applying the Sunnah Responsibly", "responsible application must not become accusation: no takfir or 'weak-faith' labelling of Muslims who err; learners are signposted to qualified scholars for real questions."),
            ("Whole course", "the 14–25 band with an adult edition; source-literacy exercises use published examples, never classmates' or community members' quotations."),
        ],
        "specialist_reviews": [
            "Hadith specialist (the Master Curriculum Catalogue Part XII names A06: Hadith) for every narration and every methodological claim.",
            "Qualified Hanafi jurist for Chapter 12's treatment of Hadith in Hanafi juristic reasoning.",
            "Tafsir review for the Qur'anic passages on obedience to the Messenger.",
            "Educational review for the 14–25 age band and the adult edition.",
        ],
        "source_warnings": [
            "Hadith terminology must follow the classical usul works the catalogue names (Muqaddimat Ibn al-Salah, Nuzhat al-Nazar, Tadrib al-Rawi); modern simplified definitions must not be presented as the classical criteria.",
            "Hadith numbering differs across editions; every number cited must carry its numbering system and none may be supplied from memory.",
            "The six collections' book and chapter structures differ between editions; structure descriptions require edition-level checking.",
            "The online locator checks recorded in the source registers are navigation aids, not verification.",
        ],
        "pending": [
            "Specialist review and Urdu proofreading have not started.",
            "Decisions D-03 (two-volume chapter allocation) and D-04 (two-part grouping) remain open owner decisions.",
        ],
    },
    "A07": {
        "discipline_note": (
            "A07 is the curriculum's home of Prophetic biography and Shama'il: Arabia before the "
            "mission, the Makkan years, migration, the Madinan community and Prophetic leadership, "
            "the final teachings, and the Prophet's ﷺ character, worship and mercy — for learners "
            "aged 10–25, with the child edition YE-03 drafted separately in its own workspace. "
            "Seerah reports differ in reliability, so the course's defining academic demand is "
            "distinguishing verified reports from questionable stories, exactly as its catalogue "
            "objectives require."
        ),
        "sensitive": [
            ("Chapter 08 — The Isra and Mi'raj", "taught only through the established Qur'anic and Hadith evidence; no sensational embellishment; disputed details must be presented as the sources present them, without inventing certainty."),
            ("Chapter 11 — The Battles and Major Challenges", "military history must be taught with its historical context and ethical framing (defence, treaty, restraint) without glorifying violence, age-appropriately for the 10+ band."),
            ("Chapter 15 — The Final Sermon and Prophetic Legacy", "the Farewell Sermon survives as multiple distinct narrations; composite sermon texts must be labelled as composites, not quoted as one continuous revealed text (the workspace source registers already make this distinction)."),
            ("Whole course", "love and respect for the Messenger ﷺ must remain within evidence-based bounds; no depiction of the Prophet ﷺ in any visual (all visuals non-depictive); weak or fabricated Seerah anecdotes must never be narrated as established events."),
        ],
        "specialist_reviews": [
            "Qualified Seerah/Hadith specialist for every event, report and transmission-status claim (the workspace's preliminary source registers record distinctions that require scholarly confirmation).",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for the 10–25 age band.",
            "Safeguarding review for the younger end of the band.",
        ],
        "source_warnings": [
            "Classical Seerah works (Ibn Ishaq/Ibn Hisham, Ibn Sa'd, al-Tabari) mix strong and weak material; each report's transmission status must be assessed individually and never treated as established hadith by default.",
            "A Seerah chronicle locator is not automatically an authenticated Hadith; online numbering and page references require comparison with selected printed editions.",
            "No physical printed Seerah edition has been selected or inspected yet; the child edition's printed-edition selection remains a candidate shortlist only, and the parent course has no edition lock either.",
            "Exact date claims differ across the reports and must not be asserted where the sources differ.",
        ],
        "pending": [
            "Specialist review, Urdu proofreading and educational review have not started.",
            "Decisions D-03 (three-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "A08": {
        "discipline_note": (
            "A08 is the curriculum's home of practical Hanafi Fiqh: the purpose and structure of "
            "Fiqh, the Hanafi school and its methodology, purification, wudu, ghusl, salah, daily "
            "and congregational prayer, Jumu'ah and Eid prayers, fasting, zakat, Hajj and Umrah, "
            "everyday halal and haram, cleanliness and Islamic adab, recognised juristic "
            "differences and finding reliable answers to practical questions — for learners aged "
            "11–25 with an adult edition, taught strictly within the approved Hanafi framework the "
            "catalogue names, with recognised differences presented respectfully."
        ),
        "sensitive": [
            ("Chapter 14 — Recognised Jurisprudential Differences", "differences between the Sunni schools must be presented with the adab of difference: the Hanafi position is taught as the course's framework, other valid Sunni positions are named respectfully, and no school or its followers may be disparaged."),
            ("Chapter 15 — Finding Reliable Answers to Practical Fiqh Questions", "the course teaches how to ask and where to verify; it must never train learners to issue rulings; real personal questions are routed to qualified scholars."),
            ("Chapters 09–11 — Fasting and Ramadan, Zakat and Financial Responsibility, Hajj and Umrah", "zakat calculations are educational examples, not personal financial advice; Hajj and Umrah practical guidance requires qualified supervision; exemptions (illness, pregnancy, travel) belong to qualified guidance."),
            ("Chapters 03–07 — purity and prayer", "precision must not become anxiety: the rules are taught clearly without inducing obsessive doubt (waswas) about purity or prayer validity."),
        ],
        "specialist_reviews": [
            "Qualified Hanafi jurist (the Master Curriculum Catalogue Part XII names A08: Hanafi Fiqh) for every ruling, condition and procedure.",
            "Hadith specialist for every evidential narration.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for the 11–25 age band and the adult edition.",
        ],
        "source_warnings": [
            "Every ruling must be attributable to the named Hanafi works (Mukhtasar al-Quduri, Nur al-Idah, Maraqi al-Falah, Al-Hidaya, Bada'i al-Sana'i, Radd al-Muhtar) with exact edition records; none may be cited from memory.",
            "The Hanafi positions on disputed points must be recorded as Hanafi positions, not as the only valid Sunni positions; recognised differences are recorded where they exist (the catalogue's Part XII requires this).",
            "Practical demonstrations and case studies are educational instruments; the course carries no fatwa function.",
            "The online locator checks recorded in the source registers are navigation aids, not verification.",
        ],
        "pending": [
            "Specialist review, Urdu proofreading and educational review have not started.",
            "Decisions D-03 (three-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "B01": {
        "discipline_note": (
            "B01 is the curriculum's home of Akhlaq — the Islamic science of good character: the "
            "Qur'anic foundation of good character, the character of Prophet Muhammad ﷺ as the "
            "educational model, the virtues (truthfulness and trustworthiness, patience and "
            "gratitude, humility, mercy, justice, forgiveness, generosity) and the vices to avoid "
            "(pride, jealousy, backbiting), character in public and private, ethical "
            "decision-making and daily practice. It serves the programme's widest age band (7–25) "
            "and, per the catalogue's Part IX ownership table, establishes the ethical framework "
            "that Schools C, D and E apply."
        ),
        "sensitive": [
            ("Chapter 09 — Forgiveness and Controlling Anger", "forgiveness must never be taught as tolerating abuse; anger management must not shame learners; safeguarding signposting accompanies any scenario involving harm."),
            ("Chapter 11 — Avoiding Pride, Jealousy and Backbiting", "self-examination is constructive accountability, never public confession, group shaming or intrusive scrupulinity; no learner is asked to disclose their own or others' faults."),
            ("Chapter 12 — Character in Public and Private", "private conduct is taught as Allah-consciousness, never policed by peer reporting; no surveillance or informant dynamics in activities."),
            ("Whole course", "the 7–25 band requires age-differentiated delivery (the same chapter taught differently at 7 and at 25); character assessment measures knowledge, reasoning and demonstrated practice, never a learner's inner sincerity."),
        ],
        "specialist_reviews": [
            "Hadith specialist for every narration drawn from Riyad al-Salihin, Al-Adab al-Mufrad and the Sahih collections.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review across the 7–25 band.",
            "Safeguarding review for the child and teen end of the band.",
        ],
        "source_warnings": [
            "Character-trait classifications differ across the classical works (Imam al-Ghazali, Ibn Miskawayh, Imam al-Qushayri); each scheme must be attributed to its source rather than presented as universal.",
            "Selected portions of Ihya Ulum al-Din require recension awareness; Bidayat al-Hidaya and Tahdhib al-Akhlaq citations must identify the exact edition.",
            "Devotional anecdotes about the righteous must not be treated as historically established without source criticism.",
        ],
        "pending": [
            "Specialist review, Urdu proofreading and educational review have not started.",
            "Decisions D-03 (single-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "B02": {
        "discipline_note": (
            "B02 is the curriculum's home of Adab — the manners of daily living and Islamic social "
            "conduct: manners with Allah and His Messenger ﷺ, respect for the Qur'an, manners with "
            "parents and elders, teachers and seeking knowledge, friends and classmates, speaking "
            "and listening, eating and cleanliness, visiting and hospitality, neighbourhood and "
            "community, public behaviour and shared spaces, online etiquette and respecting "
            "differences and human dignity. It serves learners aged 7–18 and, per the catalogue's "
            "Part IX ownership table, B owns systematic manners and etiquette with secondary "
            "application across Schools A, C and D."
        ),
        "sensitive": [
            ("Chapter 04 — Manners With Parents and Elders", "honouring parents is taught within Islam's limits: obedience to parents never overrides obedience to Allah, and abuse or neglect is never to be silently tolerated; trusted-adult signposting accompanies the chapter."),
            ("Chapter 12 — Online Etiquette and Digital Communication", "child online safety (privacy, contact from strangers, grooming awareness) must be handled age-appropriately with trusted-adult signposting, without fear-based compliance tactics."),
            ("Chapter 13 — Respecting Differences and Human Dignity", "respect across backgrounds and beliefs is taught without doctrinal relativism: other people's dignity is honoured while Islamic teachings are not diluted."),
            ("Whole course", "the 7–18 band requires age-differentiated examples; no activity may shame a child's family, its practice, income, home or circumstances."),
        ],
        "specialist_reviews": [
            "Hadith specialist for every narration drawn from Al-Adab al-Mufrad, Riyad al-Salihin and the Sahih collections.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for the 7–18 band.",
            "Safeguarding review for the child end of the band, especially the online-conduct chapter.",
        ],
        "source_warnings": [
            "Adab compilations include narrations of varying strength; every report must be verified individually before quotation (the catalogue's own Hadith material standard).",
            "Classical Adab literature reflects its historical settings; examples must be selected and framed by the educational reviewer rather than imported wholesale.",
            "Cultural customs must not be presented as religious obligations without evidence.",
        ],
        "pending": [
            "Specialist review, Urdu proofreading and educational review have not started.",
            "Decisions D-03 (single-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
}

# Discrepancies between stale records and the fresher workspace evidence,
# recorded (not silently resolved) in Section A of each generated document.
DISCREPANCIES = {
    "A05": [
        "The individual chapter outline files' Chapter Status lines do not all reflect the current workspace state: three still read 'Planned — Outline Only' and the updated ones vary in wording, while all thirteen chapters have committed manuscripts, answer keys and source registers. This document follows the workspace completion record (18 December 2026) as current; the stale and inconsistent outline status lines are recorded here for the workspace owner, not silently resolved.",
        "The 'Future Chapter Development' sections of all thirteen chapter outline files still read 'Not started' in every gate; the committed manuscripts, answer keys and registers are the fresher evidence and are followed here.",
        "The Volume I specification's status line still reads 'Planned — architecture and outline only. No manuscript exists for this book', lagging the committed Chapters 01–04 first editorial drafts; the Volume II and III specification lines are current.",
        "The master architecture's School A row records A05 as 'None — planned' (13 outline files), lagging the committed 13/13 first-draft set.",
    ],
    "A06": [
        "Ten of the fourteen chapter outline files' Chapter Status lines still read 'Planned — Outline Only' (the four updated ones vary in wording), while 14/14 chapters have committed manuscripts, answer keys and source registers. This document follows the workspace records as current; the stale outline status lines are recorded here for the workspace owner, not silently resolved.",
        "The 'Future Chapter Development' sections of all fourteen chapter outline files still read 'Not started' in every gate; the committed manuscripts, answer keys and registers are the fresher evidence and are followed here.",
    ],
    "A07": [
        "The course architecture's Course status line reads 'Manuscript workspace exists — see below', which is no longer an accurate summary: the workspace README records Chapters 01–16 first editorial drafts, and sixteen manuscripts, answer keys and source registers are committed. This document follows the README and the committed files as current; the architecture's vague status line is recorded here for the workspace owner, not silently resolved.",
        "All sixteen chapter outline files' Chapter Status lines still read 'Planned — Outline Only' while their manuscripts, answer keys and source registers are committed; likewise their 'Future Chapter Development' sections all read 'Not started'. The committed files are the fresher evidence and are followed here.",
        "The master architecture's A07 row records the parent course as 'None — planned' (with the YE-03 child edition 12/12 drafts paused), lagging the committed 16/16 parent first-draft set.",
        "The workspace README contains a historical chapter-progress line reading 'A07 parent-course drafting progress: 14/16 (87.5%)' from the Chapter 14 era; the committed files (sixteen manuscripts) are the controlling evidence.",
    ],
    "A08": [
        "The course architecture's Course status line reads 'Planned — no manuscript', which is stale: fifteen first editorial manuscripts, fifteen teacher answer keys and fifteen preliminary source registers are committed across the three volumes. This document follows the committed files and the central dashboard (A08 15/15) as current; the stale architecture line is recorded here for the workspace owner, not silently resolved.",
        "All fifteen chapter outline files' Chapter Status lines still read 'Planned — Outline Only' while their manuscripts, answer keys and source registers are committed; likewise their 'Future Chapter Development' sections all read 'Not started'. The committed files are the fresher evidence and are followed here.",
        "The Volume III specification's status line still reads 'First-draft production underway … Chapters 13–15 remain outlines', lagging the committed Chapters 12–15 manuscripts; the Volume I and II specification lines are current.",
        "The master architecture's A08 row records the course as 'None — planned', lagging the committed 15/15 first-draft set; the workspace README header ('First-draft production underway; review pending') also lags the committed state.",
    ],
    "B01": [
        "The course architecture's Course status line reads 'Planned — no manuscript', which is stale: fourteen first editorial manuscripts, fourteen teacher answer keys and fourteen preliminary source registers are committed in the single volume. This document follows the committed files and the workspace README (14/14) as current; the stale architecture line is recorded here for the workspace owner, not silently resolved.",
        "The Volume I specification's status line still reads 'Planned — architecture and outline only. No manuscript exists for this book', lagging the committed Chapters 01–14 first editorial drafts.",
        "All fourteen chapter outline files' Chapter Status lines still read 'Planned — Outline Only' while their manuscripts, answer keys and source registers are committed; likewise their 'Future Chapter Development' sections all read 'Not started'. The committed files are the fresher evidence and are followed here.",
        "The master architecture's B01 row records the course as 'None — planned', lagging the committed 14/14 first-draft set.",
    ],
    "B02": [
        "The course architecture's Course status line reads 'Planned — no manuscript', which is stale: thirteen first editorial manuscripts, thirteen teacher answer keys and thirteen preliminary source registers are committed in the single volume. This document follows the committed files as current; the stale architecture line is recorded here for the workspace owner, not silently resolved.",
        "The Volume I specification's status line still reads 'Planned — architecture and outline only. No manuscript exists for this book', lagging the committed Chapters 01–13 first editorial drafts.",
        "All thirteen chapter outline files' Chapter Status lines still read 'Planned — Outline Only' while their manuscripts, answer keys and source registers are committed; likewise their 'Future Chapter Development' sections all read 'Not started'. The committed files are the fresher evidence and are followed here.",
        "The master architecture's B02 row records the course as 'None — planned', lagging the committed 13/13 first-draft set; the workspace README header mixes 'Chapters 01–12 first editorial packages committed' with '13/13 complete' — the committed files are the controlling evidence.",
    ],
}
