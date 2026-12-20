#!/usr/bin/env python3
"""Per-course adaptation data for the chapters_outline.md generator (Phase 4).

Every entry is grounded in the repository's own documents: the Master Curriculum
Catalogue (course descriptions, chapter lists, source notes, Part XII specialist
review list), the course architecture, the B03/B04 consolidated course outline
documents, the Source Verification Policy, the Editorial Style Guide, the
Assessment Framework, the Safeguarding policy and the production workflow.
"""

# Successor courses within the catalogue's dependency map (Part VII diagrams).
FORWARD_LINKS = {
    "B03": "B04 — Worship and Spiritual Discipline (character and spiritual development pathway)",
    "B04": "B06 — Emotional Maturity, Resilience and Relationships (character pathway successor)",
    "B05": "B04 — Worship and Spiritual Discipline (character pathway)",
    "B06": None,
    "C01": "C02 — Married Life: Rights, Responsibilities and Mutual Respect (family education pathway)",
    "C02": "C03 — Parenting in Islam and C04 — Mothers, Fathers and Their Responsibilities (family pathway branches)",
    "C03": "C05 — Children, Adolescents and Family Tarbiyah (family pathway successor)",
    "C04": None,
    "C05": None,
    "C06": None,
    "C07": None,
    "D01": "D02 — Islam and Science, D03 — Islamic Philosophy and Logic, D04 — Questions of Faith and D08 — Comparative Religion (modern intellectual pathway branches)",
    "D02": "D05 — The Digital Muslim and D06 — Contemporary Ethical Questions (modern pathway branches)",
    "D03": None,
    "D04": None,
    "D05": "D07 — Work, Wealth, Economics and Social Justice in Islam (modern pathway successor)",
    "D06": None,
    "D07": None,
    "D08": None,
    "E01": "E02 — Islamic History: Dynasties, Regions and the Development of Muslim Societies (civilisation pathway successor)",
    "E02": "E03 — South Asian Islamic History and E04 — Islamic Civilisation (civilisation pathway branches)",
    "E03": "E05 — Muslim Scholars and Intellectual Heritage (civilisation pathway successor)",
    "E04": "E05 — Muslim Scholars and Intellectual Heritage (civilisation pathway successor)",
    "E05": "E06 — Islamic Leadership, Governance, Justice and Public Responsibility (civilisation pathway successor)",
    "E06": "E07 — Building the Future: Service, Innovation and Responsibility (programme capstone)",
    "E07": None,
}

ADAPT = {
    "B03": {
        "discipline_note": (
            "B03 is the curriculum's home of Tazkiyah and Tasawwuf: the purification of the heart, "
            "the diagnosis and cure of spiritual diseases, and the cultivation of virtue under scholarly "
            "supervision. Its distinctive academic demand is interior analysis grounded in the Qur'an, "
            "Sunnah and the classical spiritual tradition (Imam al-Ghazali, Imam al-Qushayri, Shah "
            "Waliullah, Ahmad Sirhindi, Imam Ahmad Raza Khan), taught at Intermediate–Specialist level "
            "for learners aged 14+ with the maturity and prerequisites the catalogue requires."
        ),
        "sensitive": [
            ("Chapter 12 — The Relationship Between Shariah and Tasawwuf", "the chapter must present Tasawwuf as operating within the Shariah, in line with the responsible Sunni Hanafi, South Asian Ahl-e-Sunnat orientation, without disparaging other lawful approaches or declaring contested positions settled."),
            ("Chapter 13 — Spiritual Teachers and Scholarly Supervision", "spiritual guidance must never be presented as unquestioning obedience to a personality, isolation from family, surrender of autonomy, or secret practices; the chapter must teach legitimate scholarly supervision while naming manipulative or abusive patterns as unacceptable."),
            ("Chapters 05–07 — Riyah, pride, envy, greed and attachment", "self-examination must be taught as constructive accountability, never as intrusive scrupulosity (waswas), public confession, or shaming of learners."),
            ("Whole course", "reflection journals and self-assessment are private and optional; the course must not create spiritual scorecards, prescribed unverified litanies, or claims about a learner's inner state."),
        ],
        "specialist_reviews": [
            "Qualified Sunni Hanafi / South Asian Ahl-e-Sunnat specialist in Tasawwuf and Tazkiyah (explicitly required by Master Curriculum Catalogue Part XII).",
            "Hadith specialist for every narration concerning the heart, sincerity, repentance and dhikr.",
            "Tafsir review for every Qur'anic passage quoted.",
            "Educational review for age suitability (14+) and emotional safety of interior self-examination.",
        ],
        "source_warnings": [
            "Classifications of the states of the nafs and the diseases of the heart differ across classical works; the manuscript must attribute each scheme to its source rather than presenting one scheme as universal.",
            "Litanies (adhkar), counts and virtues recorded in Sufi compendia must be verified narration-by-narration; devotional compilations are leads, not evidence.",
            "Anecdotes about spiritual masters must not be treated as historically established events without source criticism.",
        ],
        "pending": [
            "Exact printed Mushaf and Urdu translation edition for B03 quotations are not yet locked in the workspace.",
            "Hadith numbering editions (Bukhari/Muslim numbering systems, Riyad al-Salihin edition) are not yet selected.",
            "The scholarly reviewer panel for Tasawwuf content is not yet assigned (D-06).",
            "Decisions D-03 (single-volume chapter allocation) and D-04 (three-part grouping) remain open owner decisions.",
        ],
    },
    "B04": {
        "discipline_note": (
            "B04 develops the inward dimension of worship — khushu, du'a, dhikr, Qur'anic devotion, "
            "night prayer, gratitude and sustainable routine — as the spiritual complement to the legal "
            "instruction of A03 and A08. It teaches learners aged 11–25 to distinguish outward validity "
            "from inward quality without treating either as dispensable."
        ),
        "sensitive": [
            ("Chapter 04 — The Spiritual Meaning of Fasting", "voluntary fasting must remain age- and health-sensitive; minors and learners with health concerns must never be pressured; legal exemptions belong to A08 and qualified guidance."),
            ("Chapter 08 — Night Worship and Personal Devotion", "voluntary night worship must not displace sleep, health, education, work or caregiving, and must not be used to shame learners."),
            ("Chapter 10 — Worship During Difficult Times", "difficulty, illness, disability, grief or menstruation must never be framed as weak faith; the chapter must signpost support without claiming worship guarantees outcomes."),
            ("Chapter 11 — Balancing Worship, Family and Work", "family responsibilities must be presented reciprocally; worship must not be used to excuse neglect or coercion."),
        ],
        "specialist_reviews": [
            "Qualified Hanafi jurist for any legal or procedural statement (Witr, Sunnah prayers, Salat al-Hajah and Salat al-Tawbah, voluntary fasts).",
            "Hadith specialist for every report on khushu, fasting, du'a, dhikr, recitation and night worship.",
            "Aqidah review for unseen-related reports (for example the last-third narration) to avoid anthropomorphic readings.",
            "Tafsir review for every Qur'anic passage quoted.",
        ],
        "source_warnings": [
            "The B04 consolidated course outline document already records a high-priority source-risk register (sahun and Qur'an 107; the sacred report on fasting; explanations of unanswered du'a; daily adhkar wording; the reciter's rank; the night-descent narration; Hanafi Witr; the regular-deeds report and the 'pecking bird' comparison; the report of three people seeking extreme devotion). Every one of these items must be resolved in the chapter source register before use.",
            "Fada'il al-A'mal may be used only subject to narration-by-narration verification, as the Master Curriculum Catalogue itself requires.",
        ],
        "pending": [
            "Exact printed Mushaf and Urdu translation edition are not yet locked in the B04 workspace.",
            "Hadith printed editions and numbering systems are not yet selected.",
            "The scholarly orientation and assigned reviewers await formal owner confirmation (D-06).",
            "Decisions D-03 (single-volume allocation) and D-04 (three-part grouping) remain open.",
        ],
    },
    "B05": {
        "discipline_note": (
            "B05 is the curriculum's youth-Tarbiyah course: Muslim identity, purpose, belonging, "
            "peer relationships, aspirations, discipline, failure, independence and responsible "
            "adulthood for learners aged 11–25, taught with Islamic ethical foundations and "
            "age-appropriate developmental understanding."
        ),
        "sensitive": [
            ("Chapter 05 — Friendship and Peer Pressure", "scenarios must not require disclosure of private friendships or family conflict; exclusion and bullying must be handled without shaming."),
            ("Chapter 09 — Failure, Patience and Growth", "failure must never be framed as divine punishment or personal worthlessness; self-worth language must stay within Islamic dignity of the human person."),
            ("Chapter 11 — Digital Identity and Social Pressure", "digital-pressure discussion must respect privacy and avoid fear-based compliance tactics."),
            ("Chapter 12 — Preparing for Responsible Adulthood", "adult responsibility must be taught without imposing one family structure or gender stereotype."),
        ],
        "specialist_reviews": [
            "Educational review for age suitability across the broad 11–25 range.",
            "Review by qualified contemporary Muslim educators for developmental claims (the catalogue names contemporary qualified Muslim educators).",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Contemporary adolescent-development research must come from independently reviewed sources; internet pop-psychology does not qualify.",
            "Statistics about young Muslims must not be invented; any figure requires a traceable, reviewed source or must be omitted.",
        ],
        "pending": [
            "The contemporary research base for the youth-development chapters is not yet collected or verified.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "B06": {
        "discipline_note": (
            "B06 studies emotional awareness, anger, fear, grief, empathy, communication, resilience "
            "and healthy relationships, joining Islamic ethics with appropriately qualified contemporary "
            "psychology. Its boundary discipline is emotional literacy — never diagnosis, therapy, or a "
            "substitute for professional care."
        ),
        "sensitive": [
            ("Chapter 05 — Grief, Loss and Patience", "grief must not be pathologised or spiritualised into 'weak faith'; bereavement examples must be gentle and non-graphic."),
            ("Chapter 09 — Forgiveness Without Accepting Abuse", "the chapter must teach that forgiving does not require remaining in an abusive situation, and must never pressurise victims."),
            ("Chapter 10 — Resilience and Seeking Support", "learners must be helped to distinguish ordinary emotional difficulty from situations needing professional help."),
            ("Chapter 11 — Mental Health Literacy and Professional Help", "the course must not diagnose, treat or replace mental-health care; it must reduce stigma and signpost qualified support, including emergency routes."),
            ("Whole course", "no learner may be asked to disclose trauma, family conflict or private emotional experience in group settings; reflection remains private and optional."),
        ],
        "specialist_reviews": [
            "Review by qualified Muslim mental-health or educational professionals for every psychological claim (the catalogue names contemporary qualified Muslim psychological and educational researchers).",
            "Trauma-informed education review of the grief, abuse and mental-health chapters.",
            "Hadith and Tafsir review for every religious quotation.",
            "Safeguarding review with particular attention to Chapters 05, 09, 10 and 11.",
        ],
        "source_warnings": [
            "Psychological terminology must be used precisely and with Urdu explanation at first use; borrowed English terms must not replace accurate Islamic concepts or vice versa.",
            "Materials on emotional development, trauma-informed education and wellbeing must be independently reviewed, as the supplementary-reading note in the catalogue itself requires.",
        ],
        "pending": [
            "The independently reviewed psychological literature base for the course is not yet assembled.",
            "Professional signposting resources (region-appropriate helplines and services) are not yet selected.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "C01": {
        "discipline_note": (
            "C01 introduces marriage as a religious, ethical, social and personal responsibility: "
            "purpose, readiness, compatibility, consent, mahr, expectations and the foundations of a "
            "healthy household, for learners aged 16+ within Family Fiqh and Islamic ethics."
        ),
        "sensitive": [
            ("Chapter 05 — Consent and the Marriage Contract", "free consent must be taught as a binding requirement; forced marriage must be named as unacceptable and unlawful."),
            ("Chapter 08 — Family Involvement and Cultural Practices", "cultural customs must be distinguished from religious obligations, and never presented as binding religious requirements."),
            ("Chapter 12 — Recognising and Preventing Abuse", "warning signs of abuse and coercive control must be taught responsibly with support signposting; the chapter must not normalise abuse."),
            ("Whole course", "the audience includes unmarried learners aged 16+; intimate detail belongs to C02's married-life context and to qualified premarital guidance, not this course."),
        ],
        "specialist_reviews": [
            "Qualified Hanafi family-law jurist (marriage contract conditions, mahr, consent) — marriage and family law is on the Master Curriculum Catalogue Part XII specialist-review list.",
            "Safeguarding review of Chapters 05, 08 and 12.",
            "Review of the relevant Indian legal requirements where applicable, as the School C purpose statement itself requires.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Fiqh positions on marriage conditions differ within and beyond the school; the manuscript must record recognised differences rather than silently choosing one.",
            "Contemporary Islamic family research must be used only from recognised, reviewed sources.",
        ],
        "pending": [
            "The applicable-family-law jurisdiction (Indian legal requirements) for the marriage-contract chapters is not yet confirmed with the owner.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "C02": {
        "discipline_note": (
            "C02 examines the ongoing marriage: mutual rights, financial and domestic obligations, "
            "wellbeing, intimacy within dignified limits, communication, conflict, mediation, abuse "
            "protection and the religious and legal dimensions of separation, for adult learners (18+), "
            "with paired learning pathways for men and women on a common foundation of mutual dignity."
        ),
        "sensitive": [
            ("Qur'anic anchor 4:34", "the Master Curriculum Catalogue itself requires detailed contextual and juristic review of 4:34; the manuscript must never present disputed interpretations as settled."),
            ("Chapter 08 — Intimacy, Privacy and Respect", "intimacy must be treated with dignified, restrained language appropriate for an adult educational textbook, without explicit content."),
            ("Chapter 11 — Abuse, Neglect and Protection", "abuse must never be normalised, minimised or religiously justified; protection and exit routes must be signposted."),
            ("Chapter 12 — Divorce, Khula and Legal Separation", "legal processes must be presented accurately, with jurisdiction-appropriate guidance and referral to qualified scholars and legal professionals."),
            ("Whole course", "case studies must be fictional composites clearly labelled as such, never disguised accounts of real families."),
        ],
        "specialist_reviews": [
            "Qualified Hanafi family-law jurist for every legal statement (marriage and family law is on the Part XII specialist-review list).",
            "Safeguarding and domestic-abuse specialist review of Chapters 07, 09, 10, 11 and 13.",
            "Hadith and Tafsir review for every religious quotation.",
            "Legal review of separation-related content for the applicable jurisdiction.",
        ],
        "source_warnings": [
            "Reports on marital rights and conduct must be verified in full context; several widely circulated narrations on this subject are weak or fabricated.",
            "The tafsir of 4:34 spans recognised scholarly differences; the chapter must present the issue as requiring specialist review, per the catalogue's own annotation.",
        ],
        "pending": [
            "The jurisdiction and legal framework for divorce/khula chapters are not yet confirmed.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "C03": {
        "discipline_note": (
            "C03 is the curriculum's comprehensive parenting course: Tarbiyah from pregnancy through "
            "independent adulthood across three volumes, joining Prophetic guidance with reviewed "
            "child-development knowledge for prospective and current parents."
        ),
        "sensitive": [
            ("Chapter 10 — Discipline Without Humiliation", "the chapter must reject humiliating, fearful and violent discipline while teaching constructive boundaries, consistent with the safeguarding policy's core safeguards."),
            ("Chapter 12 — Physical Safety and Digital Protection", "child-safety guidance including online protection must follow current safeguarding standards and never instruct keeping unsafe secrets."),
            ("Chapter 14 — Special Educational Needs and Individual Differences", "disability must be treated with dignity; developmental or medical support must be signposted without diagnosis by the textbook."),
            ("Chapter 16 — Partnership Between Parents", "separated-family contexts must be handled without presumption of one household form."),
            ("Supplementary reading", "Tuhfat al-Mawdud must be used with explicit recognition of its author's scholarly tradition, as the catalogue itself requires."),
        ],
        "specialist_reviews": [
            "Developmental-psychology and child-development specialist review (the catalogue names contemporary Islamic and developmental education specialists).",
            "Safeguarding review of Chapters 10, 12 and 13.",
            "Qualified Hanafi jurist for any legal statement about children's religious obligations.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Developmental milestones and parenting-research claims must come from independently reviewed literature, as the catalogue's supplementary-reading note requires.",
            "Narrations about children and parenting in popular collections vary in grading; each must be individually verified.",
        ],
        "pending": [
            "The independently reviewed developmental-psychology reading list is not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (three-volume chapter allocation) and D-04 (three-part grouping) remain open.",
        ],
    },
    "C04": {
        "discipline_note": (
            "C04 studies motherhood and fatherhood as vocations: the distinctive and shared "
            "responsibilities of both parents, rejecting reductions of mothers to domestic function or "
            "fathers to finance alone, for adult learners (18+)."
        ),
        "sensitive": [
            ("Chapter 05 — Fatherhood, Presence and Emotional Support", "absent-father stereotypes must be avoided; the chapter teaches presence without gender caricature."),
            ("Chapter 09 — Supporting Children Through Difficulties", "children's difficulties (including illness and disability) must be treated with dignity and professional signposting."),
            ("Chapter 10 — Parenting During Family Separation", "separation content must protect children's welfare first and avoid instructing learners to remain in unsafe situations."),
            ("Chapter 11 — Care for Elderly Parents", "elder care must not become a guilt instrument; realistic, shared and supported care options must be taught."),
        ],
        "specialist_reviews": [
            "Qualified family scholars (the catalogue names qualified contemporary family scholars).",
            "Safeguarding review of Chapters 09 and 10.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Narrations on the status of mothers and fathers must be verified individually; famous popular versions often carry weak wording.",
            "Reviewed literature on fatherhood and maternal health must be independently checked, per the catalogue's supplementary-reading note.",
        ],
        "pending": [
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "C05": {
        "discipline_note": (
            "C05 addresses the changing developmental, spiritual, emotional and social needs of children "
            "and adolescents — puberty, identity, peer pressure, privacy and digital safety — for a dual "
            "audience: a learner edition (13–25) and a parent edition (18+), each age-appropriate."
        ),
        "sensitive": [
            ("Chapter 04 — Puberty and Religious Accountability", "puberty education must be developmentally staged: factual, dignified and non-explicit, with parent-edition guidance for delivery."),
            ("Chapter 05 — Personal Hygiene and Taharah", "purity teaching must use restrained, practical language and cross-reference A08 for rulings."),
            ("Chapter 06 — Modesty, Privacy and Boundaries", "modesty must be taught as dignity, never shame; body safety and boundaries must include protection from abuse."),
            ("Chapter 09 — Digital Media and Online Risks", "online-risk education must cover grooming and exploitative contact in age-appropriate protective language without graphic detail."),
            ("Chapter 12 — Safeguarding and Responding to Abuse", "the chapter must teach recognition and safe reporting, never require disclosure of abuse in group settings, and always signpost trusted adults and authorities."),
        ],
        "specialist_reviews": [
            "Child-development and safeguarding specialist review (the catalogue names contemporary child-development specialists).",
            "Qualified Hanafi jurist for the religious-obligation dimension of puberty (salah, fasting onset).",
            "Educational review of the dual learner/parent edition structure.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "The dual-audience design (learner 13–25 and parent 18+) means every chapter must be checked for both audiences separately.",
            "Online-safety guidance dates quickly; sources must be current and reviewed.",
        ],
        "pending": [
            "The parent-edition companion structure is not yet designed in the workspace.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "C06": {
        "discipline_note": (
            "C06 provides a comprehensive education in Muslim women's relationship with Islamic "
            "knowledge, worship, scholarship, family life, professional development and social "
            "participation across two volumes, on the principle that women are educated as complete "
            "individuals."
        ),
        "sensitive": [
            ("Chapter 12 — Modesty, Dignity and Personal Boundaries", "modesty must be taught as dignity and faith, never as a tool of shaming or victim-blaming."),
            ("Chapter 14 — Contemporary Questions Facing Muslim Women", "contested cultural debates must be handled with evidence, recognised scholarly differences and without polemics."),
            ("Whole course", "the course must avoid both cultural apologetics and polemical over-correction; historical claims require the academic caution the catalogue's own supplementary-reading note (Asma Sayeed) demands."),
        ],
        "specialist_reviews": [
            "Specialist review of women's Hadith-transmission history (the catalogue's supplementary reading — Asma Sayeed; Muhammad Akram Nadwi — is academic and must be used precisely).",
            "Qualified Hanafi jurist for the fiqh chapters (worship, purification, family).",
            "Educational review for the 13+ audience range.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Claims about women's historical participation must follow Sayeed's documented period-by-period analysis rather than assuming one uniform historical experience, as the catalogue itself instructs.",
            "Biographical data on women scholars must come from the classical biographical dictionaries named in the catalogue, verified edition by edition.",
        ],
        "pending": [
            "The academic biographical sources for women scholars are not yet collected and verified.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "C07": {
        "discipline_note": (
            "C07 develops Muslim men's responsibilities towards Allah, family and society — spiritual "
            "development, financial responsibility, ethical conduct, emotional maturity and public "
            "service — while rejecting harmful stereotypes of masculinity, for learners aged 13+."
        ),
        "sensitive": [
            ("Chapter 09 — Anger, Abuse and Self-Control", "the chapter must teach self-control as responsibility and must never excuse or minimise abuse."),
            ("Chapter 10 — Respect for Women and Human Dignity", "respect must be taught as a religious and ethical obligation, avoiding both condescension and gender caricature."),
            ("Chapter 05 — The Responsibilities of Husbandhood", "marital responsibility must be taught reciprocally, cross-referencing C02's mutual-rights foundation."),
        ],
        "specialist_reviews": [
            "Family-ethics and safeguarding review of Chapters 05, 08, 09 and 10.",
            "Qualified Hanafi jurist for commercial and family jurisprudence references.",
            "Educational review for the 13+ audience.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Popular narrations about male responsibility circulate widely in weak forms; each must be individually verified.",
            "The course must not construct a single cultural model of manhood as the religious standard.",
        ],
        "pending": [
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "D01": {
        "discipline_note": (
            "D01 builds the integrated Islamic worldview — reality, the human person, knowledge, "
            "freedom, society and civilisation — and compares it with modern philosophical and social "
            "assumptions without misrepresenting those perspectives, for learners aged 14–25."
        ),
        "sensitive": [
            ("Chapters 09–11 — Religion, culture, civilisation, modernity and the Ummah", "other worldviews and modernity itself must be described accurately and fairly, never caricatured."),
            ("Chapter 08 — Islam and the Meaning of Freedom", "freedom must be treated philosophically, without partisan political framing."),
        ],
        "specialist_reviews": [
            "Review by specialists in Islamic theology (Maturidi tradition) and contemporary Muslim thought.",
            "Educational review for the 14–25 range.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Secondary summaries of philosophical positions are not evidence; primary or academically reviewed sources are required.",
            "The course must maintain the School D distinction: revelation guides religion; empirical and historical claims are investigated by their own methods.",
        ],
        "pending": [
            "The selected modern intellectual sources (for example the recommended Maqasid literature and contemporary worldview research) are not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "D02": {
        "discipline_note": (
            "D02 investigates the Islamic emphasis on knowledge and the historical and philosophical "
            "relationship between Islamic intellectual traditions and the natural sciences, teaching "
            "scientific literacy without forcing Qur'anic interpretations to match every new claim."
        ),
        "sensitive": [
            ("Chapter 14 — Scientific Misconceptions and Weak Arguments", "the chapter must honestly identify weak 'miracle' arguments; intellectual honesty is a religious duty here, not a concession."),
            ("Chapters 06–09 — Muslim scientific history", "contributions must be documented, not inflated; the catalogue's own reference note warns against reducing the tradition to a list of inventions."),
        ],
        "specialist_reviews": [
            "History and philosophy of science review (the catalogue names the Oxford and Cambridge reference works as the appropriate scholarly base).",
            "Hadith verification for every selected report — the catalogue itself requires individual verification of every knowledge-related narration.",
            "Tafsir review for any Qur'anic passage used in a science context.",
        ],
        "source_warnings": [
            "Scientific claims must reflect established findings, with hypotheses labelled as hypotheses.",
            "Qur'anic verses must not be stretched into scientific predictions; the tafsir tradition governs meaning.",
            "Historical attributions of discoveries require historical evidence, not nationalist or apologetic folklore.",
        ],
        "pending": [
            "The recommended academic reference works (Oxford Encyclopedia; Cambridge History of Science) are not yet procured or verified.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "D03": {
        "discipline_note": (
            "D03 introduces Islamic philosophy, logic and intellectual history at Advanced–Specialist "
            "level (17+): reasoning, epistemology, metaphysics, the great Muslim philosophical debates "
            "and contemporary thought, taught without caricature of any classical position."
        ),
        "sensitive": [
            ("Chapters 12–13 — Al-Ghazali's criticism and Ibn Rushd's defence", "the Tahafut debate must be presented from the primary texts, without declaring one side the victor of Islamic orthodoxy."),
            ("Chapter 15 — Ibn Arabi and Philosophical Mysticism", "interpretations of Ibn Arabi are deeply contested; the chapter must present the scholarly disagreement and defer to specialist review."),
            ("Chapter 14 — Kalam", "the Maturidi and Ash'ari schools must be presented accurately within the project's responsible Sunni orientation."),
        ],
        "specialist_reviews": [
            "Islamic philosophy and kalam specialists (philosophy and theological questions are on the Part XII specialist-review list).",
            "Review of translations of classical philosophical texts for accuracy.",
            "Hadith and Tafsir review for any religious quotation.",
        ],
        "source_warnings": [
            "Philosophical terminology must be precisely defined in Urdu at first use; false cognates between Arabic philosophical terms and modern usage must be flagged.",
            "Selections from Tahafut al-Falasifa, Tahafut al-Tahafut and Sharh al-Aqa'id al-Nasafiyya must use reliable editions or translations.",
        ],
        "pending": [
            "The reliable editions/translations of the classical philosophical works named in the catalogue are not yet selected.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "D04": {
        "discipline_note": (
            "D04 addresses the difficult questions of faith — existence, suffering, revelation, "
            "religious diversity, atheism, secularism and modern ideologies — creating a respectful "
            "environment in which doubts can be examined intellectually and pastorally, for learners "
            "aged 14–25 at Intermediate–Specialist level."
        ),
        "sensitive": [
            ("Chapter 02 — How to Approach Doubt and Uncertainty", "the catalogue itself requires that intrusive thoughts and involuntary doubts must never be confused with deliberate rejection of faith; the pastoral distinction is mandatory."),
            ("Chapters 05–06 — Evil, suffering and divine mercy", "suffering must be treated with theological care and human compassion; no glib explanations of a specific person's hardship are permitted."),
            ("Chapters 11–14 — Atheism, secularism and ideologies", "positions must be presented accurately through their own best exponents, never through straw men."),
            ("Whole course", "a learner's questions are never evidence of weak faith; humiliation and emotional manipulation are prohibited teaching methods."),
        ],
        "specialist_reviews": [
            "Aqidah and philosophy of religion specialists (Part XII lists philosophy and theological questions).",
            "Pastoral-care review for the doubt-handling chapters.",
            "Educational review for the 14–25 range.",
            "Hadith review in full context for every selected report, as the catalogue requires.",
        ],
        "source_warnings": [
            "Narrations concerning doubt must be selected in their full context, per the catalogue's own Hadith note.",
            "Contemporary atheist and secular arguments must be represented from primary or academically reviewed sources.",
        ],
        "pending": [
            "The contemporary academic works on atheism, secularism and philosophy of religion named in the catalogue are not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "D05": {
        "discipline_note": (
            "D05 forms the believer's digital life: identity, attention, speech, privacy, gaming, AI, "
            "content honesty, misinformation and online commerce, for learners aged 11–25 — the "
            "curriculum's home of digital ethics and contemporary Fiqh applied to technology."
        ),
        "sensitive": [
            ("Chapter 07 — Cyberbullying and Digital Harm", "harm scenarios must teach protection and reporting without graphic detail; victims must never be blamed."),
            ("Chapter 08 — Online Friendships and Relationships", "age-appropriate treatment of online-contact risks, including exploitative contact, in protective language."),
            ("Chapter 13 — Misinformation, Deepfakes and Verification", "verification skills must be taught without training learners to spread counter-propaganda."),
            ("Whole course", "digital-wellbeing guidance must respect privacy and avoid surveillance-normalising advice for families."),
        ],
        "specialist_reviews": [
            "Contemporary Fiqh and digital-ethics review (the catalogue names selected contemporary scholars of Fiqh, technology and digital ethics).",
            "Online-safety specialist review of Chapters 07, 08 and 13.",
            "Educational review for the 11–25 range.",
            "Hadith review for every religious quotation.",
        ],
        "source_warnings": [
            "Technology references date quickly; platform examples must be framed as examples, not permanent facts.",
            "Contemporary AI-ethics research must come from reviewed sources.",
        ],
        "pending": [
            "The contemporary AI-ethics, privacy and media-literacy research base is not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "D06": {
        "discipline_note": (
            "D06 develops an Islamic framework for the ethical questions of the twenty-first century — "
            "biomedicine, environment, emerging technology, public health and human dignity — through "
            "Maqasid al-Shariah and qualified reasoning, at Advanced–Specialist level (17+)."
        ),
        "sensitive": [
            ("Chapter 08 — Reproductive Technologies and Family Ethics", "the chapter must present the recognised juristic discussion with dignity and without graphic clinical detail."),
            ("Chapter 09 — Organ Donation and Transplantation", "positions differ across jurists and jurisdictions; the chapter must record differences and defer to qualified contemporary fatwa bodies."),
            ("Chapter 10 — Genetics and Emerging Biotechnology", "developing questions must be marked as developing, never settled."),
            ("Whole course", "the course must distinguish scientific description from normative judgement, as its learning outcomes require; medical content must never substitute for medical advice."),
        ],
        "specialist_reviews": [
            "Qualified contemporary Hanafi jurists and medical ethicists (contemporary ethical and jurisprudential issues are on the Part XII specialist-review list).",
            "Medical-ethics review of Chapters 07–10.",
            "Environmental-science review of Chapters 04–06 for factual accuracy.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Evolving scholarly opinions (for example on organ donation) must be cited to named jurists or fatwa bodies with dates; the manuscript may not launder a contested view as consensus.",
            "Scientific descriptions of climate, medicine and genetics must be sourced to reviewed science.",
        ],
        "pending": [
            "The named contemporary bioethical and environmental sources are not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "D07": {
        "discipline_note": (
            "D07 teaches wealth, work, contracts, trade, Riba, Zakat, charity, inheritance and economic "
            "justice — Islamic commercial ethics and social responsibility for learners aged 15–25 and "
            "an adult edition."
        ),
        "sensitive": [
            ("Chapter 05 — Riba and Its Jurisprudential Understanding", "riba must be taught precisely within the Hanafi tradition; contemporary applications require qualified review."),
            ("Chapter 12 — Modern Banking and Financial Products", "specific products must not be declared halal or haram by the textbook; the chapter must teach evaluative principles and refer to qualified scholars."),
            ("Chapter 14 — Poverty, Inequality and Social Justice", "poverty analysis must be evidence-based and must not shame the poor or romanticise wealth."),
        ],
        "specialist_reviews": [
            "Islamic economics and finance specialists (Part XII lists Islamic economics and finance).",
            "Qualified Hanafi jurist for commercial jurisprudence.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Zakat calculation scenarios are educational exercises; real obligations require qualified guidance.",
            "Modern finance rulings change with instruments and institutions; sources must be current and attributed.",
        ],
        "pending": [
            "The modern academic research on Islamic economics and finance named in the catalogue is not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "D08": {
        "discipline_note": (
            "D08 introduces the academic study of religious diversity and the Islamic principles of "
            "dialogue, justice and coexistence, teaching accurate description of the major traditions "
            "and respectful disagreement, at Advanced level (16–25)."
        ),
        "sensitive": [
            ("Chapters 04–08 — Judaism, Christianity, Hindu traditions, Buddhism and other traditions", "each tradition must be described through its own authoritative sources and recognised scholarship, never through polemical caricature."),
            ("Chapter 14 — Responding to Misrepresentations of Islam", "responses must model the respectful dialogue the course teaches; ridicule is prohibited."),
            ("Whole course", "the course must maintain the catalogue's distinction between academic comparative studies and Islamic devotional sources."),
        ],
        "specialist_reviews": [
            "Comparative religion and interfaith specialists.",
            "Review by informed members or scholars of the traditions described, where obtainable, for fair representation.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Descriptions of other faiths must follow the recognised academic references the catalogue names (including Reynolds for Qur'an-and-Bible studies), not apologetic summaries.",
            "The academic study of religion is a distinct discipline from Islamic theology; the manuscript must not confuse the two methods.",
        ],
        "pending": [
            "The academic comparative-religion references are not yet assembled.",
            "No pathway edition is currently mapped to this course in its architecture.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "E01": {
        "discipline_note": (
            "E01 studies the formation of the first Muslim community and the Rashidun Caliphate — the "
            "Prophetic mission, Madinah's constitution, the first caliphs and early institutions — with "
            "source criticism as a stated learning outcome, for learners aged 11–25."
        ),
        "sensitive": [
            ("Chapter 11 — Ali ibn Abi Talib and the Challenges of Early Governance", "the first civil conflicts must be narrated with scholarly restraint, honouring all Companions, consistent with Sunni adab and the project's orientation."),
            ("Chapter 13 — The Ahl al-Bayt and the Sahabah", "the chapter must present their status within the Sunni tradition without importing later sectarian framings."),
            ("Chapter 14 — Historical Sources and the Study of Early Islam", "early reports must be evaluated individually, as the catalogue requires; students must learn that chronicle material is not Hadith."),
        ],
        "specialist_reviews": [
            "Early Islamic history specialists, including review of the early-conflict chapters (historical disputes and Islamic history are on the Part XII specialist-review list).",
            "Hadith source-criticism review for reports from Fada'il Ashab al-Nabi and Maghazi.",
            "Educational review for the 11–25 range.",
        ],
        "source_warnings": [
            "Early historical reports must be evaluated individually, per the catalogue's own Hadith note.",
            "Chronologies differ between sources; the manuscript must attribute dates rather than flattening them.",
        ],
        "pending": [
            "The classical sources (Ibn Ishaq/Ibn Hisham, Ibn Sa'd, al-Tabari) are named as leads; editions are not yet selected.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "E02": {
        "discipline_note": (
            "E02 surveys the political, cultural and intellectual development of Muslim societies after "
            "the Rashidun — Umayyads, Abbasids, regional dynasties, al-Andalus, the Mamluks, Seljuks, "
            "Ottomans, Safavids and Mughals — presenting both achievements and difficulties without "
            "declinism or triumphalism."
        ),
        "sensitive": [
            ("Chapter 07 — The Fatimid and Ayyubid Periods", "the Fatimid caliphate's Shia identity and the Sunni-Shia dynamic must be described accurately and without sectarian polemic."),
            ("Chapter 14 — Political Change, Conflict and Historical Interpretation", "conflicting historical interpretations must be presented as interpretation, with evidence."),
            ("Chapter 15 — The Transformation of Muslim Empires in the Modern Era", "colonial and modern transformation must be handled without nostalgia caricature or blame narratives."),
        ],
        "specialist_reviews": [
            "Islamic history specialists (historical disputes and Islamic history are on the Part XII list).",
            "Regional-history review for the dynastic chapters.",
            "Educational review for the 14–25 range.",
        ],
        "source_warnings": [
            "Chronicle-based history must be distinguished from Hadith, as the catalogue itself requires for this course.",
            "Regional histories differ in quality; the recommended academic regional histories must be used for contested claims.",
        ],
        "pending": [
            "The academic regional histories and classical chronicle editions are not yet selected.",
            "No pathway edition is currently mapped to this course in its architecture.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (three-volume allocation) and D-04 (three-part grouping) remain open.",
        ],
    },
    "E03": {
        "discipline_note": (
            "E03 studies Muslim South Asia — arrival, Sultanate and Mughal periods, scholarly "
            "institutions, Sufi traditions, Hanafi scholarship, Shah Waliullah's renewal, colonial "
            "transformation, the Deobandi and Ahl-e-Sunnat traditions and modern South Asian Muslim "
            "life — with the project's own Ahl-e-Sunnat orientation handled with documented fairness."
        ),
        "sensitive": [
            ("Chapter 10 — The Development of Deobandi and Ahl-e-Sunnat/Barelvi Traditions", "both traditions must be described accurately from their own sources; the project's adopted Ahl-e-Sunnat orientation must not become misrepresentation of others."),
            ("Chapter 09 — The Colonial Period and Changing Institutions", "colonial history must be evidence-based, avoiding both grievance caricature and apologetics."),
            ("Chapter 14 — Historical Memory, Identity and Contemporary Debates", "modern political claims must be distinguished from historical evidence, as the course objectives require."),
        ],
        "specialist_reviews": [
            "South Asian Islamic history specialists (Part XII lists historical disputes and Islamic history).",
            "Review by scholars of the Deobandi and Ahl-e-Sunnat traditions for fair representation of both.",
            "Educational review for the 14–25 range.",
        ],
        "source_warnings": [
            "Hadith collections are for Prophetic guidance only, never evidence for later South Asian political events, as the catalogue itself instructs.",
            "Biographical and hagiographical South Asian literature must be source-criticised before historical use.",
        ],
        "pending": [
            "The modern academic research on South Asian Islamic history named in the catalogue is not yet assembled.",
            "No pathway edition is currently mapped to this course in its architecture.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (two-volume allocation) and D-04 (two-part grouping) remain open.",
        ],
    },
    "E04": {
        "discipline_note": (
            "E04 surveys the breadth of Islamic civilisation — translation movement, libraries, "
            "mathematics, astronomy, medicine, optics, chemistry, geography, engineering, architecture, "
            "art, literature, commerce and education — documenting achievements while distinguishing "
            "them from exaggerated claims."
        ),
        "sensitive": [
            ("Fatima al-Fihri", "the catalogue itself requires historically careful treatment of her biography, since the sources are thin; the chapter must state what is and is not documented."),
            ("Chapter 18 — The Legacy of Islamic Civilisation", "the closing assessment must avoid both golden-age inflation and civilisational self-abasement."),
            ("Chapters 12–14 — Architecture, calligraphy, art and literature", "art-history content must respect the project's non-depictive visual standards in any illustrations."),
        ],
        "specialist_reviews": [
            "History of science and civilisation specialists.",
            "Review of the Sezgin bibliographical tradition and the Oxford/Cambridge reference base named in the catalogue.",
            "Educational review for the 13–25 range.",
        ],
        "source_warnings": [
            "Historical contributions require historical rather than Hadith evidence, as the catalogue itself states.",
            "Attribution disputes (who invented what) must be presented with their documentation.",
        ],
        "pending": [
            "The recommended Oxford Encyclopedia, Cambridge History of Science and Sezgin references are not yet procured.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (three-volume allocation) and D-04 (three-part grouping) remain open.",
        ],
    },
    "E05": {
        "discipline_note": (
            "E05 is the curriculum's biographical spine of Islamic scholarship: the transmission of "
            "knowledge, the four imams, foundational Hanafi scholars, Tafsir, Hadith, theology, law, "
            "philosophy and Tasawwuf, with women scholars integrated throughout rather than isolated."
        ),
        "sensitive": [
            ("Chapters 11–13 — Women Companions, women Hadith scholars, women jurists and educators", "women's biographical data must come from the verified classical dictionaries and the named modern studies; romanticised retellings do not qualify."),
            ("Chapter 16 — Imam Ahmad Raza Khan and the South Asian Ahl-e-Sunnat Tradition", "treatment must remain historically accurate and fair, consistent with the project's orientation without hagiographic inflation."),
            ("Chapters 10, 15 — Sufi scholars and the Mujaddidi tradition", "spiritual biographies must distinguish documented history from hagiography."),
            ("Chapter 18 — Scholarship, Disagreement and Intellectual Humility", "school disagreements must be presented with adab, modelling the humility the chapter teaches."),
        ],
        "specialist_reviews": [
            "Islamic intellectual-history and biographical-source specialists.",
            "Hadith specialists for isnad-related content.",
            "Review of the women-scholarship chapters against Sayeed and Nadwi, as the catalogue requires.",
            "Educational review for the 13–25 range.",
        ],
        "source_warnings": [
            "Attributed works must have their attribution checked — the course's own practical assignments include identifying the scholarly reception and limitations of an attributed work.",
            "Biographical dictionaries differ in reliability; each claim must be traced to its source work.",
        ],
        "pending": [
            "The classical biographical sources (Siyar A'lam al-Nubala, Al-Isabah, Al-Daw al-Lami, Al-Jawahir al-Mudiyya) are named as leads; editions are not yet selected.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 (three-volume allocation) and D-04 (three-part grouping) remain open.",
        ],
    },
    "E06": {
        "discipline_note": (
            "E06 examines leadership through Islamic ethical and historical principles — amanah, "
            "justice, shura, accountability, public welfare and service — from the Prophetic model "
            "through the Rashidun and classical institutions to modern organisations, at "
            "Advanced–Specialist level (17+)."
        ),
        "sensitive": [
            ("Chapter 12 — Women and Leadership in Islamic History", "recognised scholarly differences must be presented fairly, without declaring contested positions settled."),
            ("Chapters 13–15 — Modern institutions, community leadership and the ethics of authority", "the course must avoid partisan politics and present governance ethics, not political endorsement."),
            ("Historical evaluation chapters", "historical governors and decisions must be evaluated by evidence and ethical criteria, not by sectarian or nationalist sympathy."),
        ],
        "specialist_reviews": [
            "Islamic governance and political-ethics specialists (Islamic governance is on the Part XII specialist-review list).",
            "Historical review of the caliphal and institutional chapters.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Governance narrations in popular circulation include weak material; each must be individually verified.",
            "Contemporary governance research must come from reviewed academic sources.",
        ],
        "pending": [
            "The classical governance sources (Kitab al-Kharaj, Al-Ahkam al-Sultaniyya) are named as leads; editions are not yet selected.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
    "E07": {
        "discipline_note": (
            "E07 is the programme capstone: it turns the curriculum towards constructive contribution — "
            "research, innovation, education, social entrepreneurship, welfare, environment and "
            "evaluated impact — for learners aged 16–30, combining learning from all five schools."
        ),
        "sensitive": [
            ("Chapter 08 — Poverty Reduction and Social Welfare", "poverty engagement must respect the dignity of those served; no poverty tourism or extractive 'charity' narratives."),
            ("Chapters 05, 14 — Community needs and sustainable projects", "community projects involving minors must require trusted-adult supervision and safeguarding review."),
            ("Chapter 15 — Evaluating Social Impact", "impact claims must be evidence-based; the course itself teaches against inflated impact reporting."),
            ("Whole course", "the capstone must not become political activism training; service is taught through ethical, evidence-based contribution."),
        ],
        "specialist_reviews": [
            "Education and development practitioners for the project chapters.",
            "Islamic ethics review for the service and innovation framework.",
            "Hadith and Tafsir review for every religious quotation.",
        ],
        "source_warnings": [
            "Development and social-research methods must come from reviewed sources; the capstone teaches evidence-based practice, so its own evidence must be exemplary.",
            "Contemporary examples of Muslim innovators must be documented, not promotional.",
        ],
        "pending": [
            "The contemporary development-studies and ethical-entrepreneurship reading named in the catalogue is not yet assembled.",
            "Printed Mushaf and Urdu translation editions are not yet locked in.",
            "Decisions D-03 and D-04 remain open.",
        ],
    },
}
