# Resource library

[Program home](README.md) · [Coverage](COVERAGE_MATRIX.md) · [Validation](VALIDATION.md)

**Need the actual file?** Open [All resource files](RESOURCE_FILES.md) for a direct link to every PDF and every individual Word template. Template-folder links below also work on GitHub Pages through generated folder indexes.

## Downloaded internet references

These public publisher PDFs were downloaded into `resources/internet/`. The [download manifest](resources/internet-sources.json) records original/resolved URLs, retrieval timestamps, sizes, and SHA-256 checksums. Copies are included in the hosted site. Re-run `python3 scripts/download_resources.py` to refresh them deliberately. Deployment uses `--ensure` to reuse verified copies and restore missing files only if the publisher download matches the recorded checksum; `--check` verifies existing files offline.

| Reference | Local copy | Publisher original |
| --- | --- | --- |
| EA Foundation certification datasheet | [Download PDF](resources/internet/datasheet_togaf_ea_foundation.pdf) | [Publisher PDF](https://certification.opengroup.org/docs/datasheets/datasheet_togaf_ea_foundation.pdf) |
| EA Practitioner certification datasheet | [Download PDF](resources/internet/datasheet_togaf_ea_practitioner.pdf) | [Publisher PDF](https://certification.opengroup.org/docs/datasheets/datasheet_togaf_ea_practitioner.pdf) |
| TOGAF examinations summary | [Download PDF](resources/internet/togaf-exams.pdf) | [Publisher PDF](https://certification.opengroup.org/docs/datasheets/togaf-exams.pdf) |
| Candidate advice, v1.31 January 2024 | [Download PDF](resources/internet/Pearson_VUE_Advice_Sheet.pdf) | [Publisher PDF](https://certification.opengroup.org/docs/Pearson_VUE_Advice_Sheet.pdf) |

The certification portfolio page provided these direct download URLs. The examination summary's EA Part 1 and Part 2 sections confirm formats, timings, pass marks, and reference rules; see [exam readiness](EXAM_READINESS.md). These are downloaded snapshots, so confirm booking conditions with the publisher/provider when scheduling. Bosch Docupedia pages remain authenticated source links rather than public file copies.

## Exam emphasis and preparation research

Use [Exam focus and research](EXAM_STRATEGY.md) for a linked priority table, weekly focus drills, and evidence levels. The [official portfolio FAQ](https://www.opengroup.org/certifications/togaf-portfolio-faq) publishes Foundation question counts: **14 ADM, 8 Concepts, 6 Techniques, 5 Content, 4 Applying, 3 Governance**. It lists Practitioner areas without assigning percentages. [X2202](https://publications.opengroup.org/x2202) is the authoritative learning-outcome document; its PDF download requires a publisher login and was not downloaded in this review.

Additional reading: [Conexiam trainer preparation techniques](https://conexiam.com/how-to-pass-the-togaf-certification-test/), [legacy CertForums self-study discussion](https://www.certforums.com/threads/togaf-self-study.50955/), and [legacy CertForums material-density discussion](https://www.certforums.com/threads/togaf.35646/). These are web pages, not downloadable course files. Original summaries, dates, source limits, and adoption decisions are saved in [local research notes](resources/research/exam-preparation-source-notes.md). Older forum advice is not used to invent current exam weights or pass guarantees.

## Source order and reading conventions

For certification concepts, use the TOGAF Standard and the applicable certification syllabus/BoK. Use the supplied course slides and handouts to structure study, and the practice Answer Books to understand their specific questions. Use Bosch EAM pages as **comparisons**, not exam authority. The handbook's exercises and targets are study aids.

**F** = Foundation module, **P** = Practitioner module, **FH/PH** = course handouts, **LS** = Learning Studies. Modules here are **PDF exports named `.pptx.pdf`**, not PowerPoint files. A section such as “P5 §5.8” is a topic number within that module. A PDF page number counts from the beginning of that file; printed page numbers restart inside the combined BoK volumes. Browser PDF page anchors are convenient entry points; use the PDF viewer's page field if an anchor is ignored.

## Foundation — all teaching units

| ID | Local PDF | Main coverage | Weeks |
| --- | --- | --- | --- |
| F0 | [Orientation](resources/Course_Slides/TOGAF-EA-Foundation-M0.pptx.pdf) | Learning path and BoK; administrative unit | 1 |
| F1 | [Concepts](resources/Course_Slides/TOGAF-EA-Foundation-M1.pptx.pdf) | Enterprise, EA, domains, abstraction, continuum, repository, capability, content, risk, gaps | 1, review 4–7 |
| F2 | [Definitions](resources/Course_Slides/TOGAF-EA-Foundation-M2.pptx.pdf) | Refers to the handout for terminology | 1, recall every week |
| F3 | [Introduction to the ADM](resources/Course_Slides/TOGAF-EA-Foundation-M3.pptx.pdf) | Purposes, objectives, iteration, scope, all phases, Requirements Management, agile support | 1–8 |
| F4 | [ADM techniques](resources/Course_Slides/TOGAF-EA-Foundation-M4.pptx.pdf) | Principles, scenarios, gap analysis, interoperability, readiness, risk | 1–7 |
| F5 | [Applying the ADM](resources/Course_Slides/TOGAF-EA-Foundation-M5.pptx.pdf) | Iteration, levels, partitioning, four purposes, digital enterprise | 6, review 7–8 |
| F6 | [Architecture Governance](resources/Course_Slides/TOGAF-EA-Foundation-M6.pptx.pdf) | Board, contracts, compliance, governance benefits | 1, 7–8 |
| F7 | [Architecture Content](resources/Course_Slides/TOGAF-EA-Foundation-M7.pptx.pdf) | Stakeholders/views, building blocks, deliverables | 2, 4, review 7 |
| FH | [Foundation course handout](resources/TOGAF-EA-Foundation-Course-Handout-v1.0.pdf) | Definitions §2.1, pp. 7–10; governance §2.2, pp. 11–13; Preliminary §2.3, pp. 14–18; deliverables §2.4 and Appendix A, pp. 19–26 | Throughout |

## Practitioner — all teaching units

| ID | Local PDF | Main coverage | Weeks |
| --- | --- | --- | --- |
| P0 | [Orientation](resources/Course_Slides/TOGAF-EA-Practitioner-M0.pptx.pdf) | Learning path and use of materials | 1 |
| P1 | [Context for Enterprise Architecture](resources/Course_Slides/TOGAF-EA-Practitioner-M1.pptx.pdf) | Purpose, capability, governance, conformance, agile alignment, states, security/uncertainty, digital context | 1, 5–6, 8 |
| P2 | [Stakeholder Management](resources/Course_Slides/TOGAF-EA-Practitioner-M2.pptx.pdf) | Stakeholders, views, requirements, trade-offs | 2, reuse throughout |
| P3 | [Phase A, the starting point](resources/Course_Slides/TOGAF-EA-Practitioner-M3.pptx.pdf) | Scope, vision, security, outputs and approval | 2 |
| P4 | [Architecture Development](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf) | Common steps, B/C/D, security, relevant information and outputs | 3–5 |
| P5 | [Implementing the Architecture](resources/Course_Slides/TOGAF-EA-Practitioner-M5.pptx.pdf) | E §§5.1–5.5; F §§5.6–5.10; G §§5.11–5.14 | 6–8 |
| P6 | [Architecture Change Management](resources/Course_Slides/TOGAF-EA-Practitioner-M6.pptx.pdf) | H inputs, activities, outputs | 8 |
| P7 | [Requirements Management](resources/Course_Slides/TOGAF-EA-Practitioner-M7.pptx.pdf) | Inputs, steps, phase interaction, outputs | 4, revisit every week |
| P8 | [Supporting the ADM Work](resources/Course_Slides/TOGAF-EA-Practitioner-M8.pptx.pdf) | Techniques, repositories, levels, ABBs, business modeling, gaps, iteration, implementation factors, content/metamodel/taxonomy, risk | 1–8; see coverage matrix |
| PH | [Practitioner course handout](resources/TOGAF-EA-Practitioner-Course-Handout-v1.0.pdf) | Conformance pp. 6–9; stakeholders pp. 10–11; outputs pp. 12–15; G/H pp. 16–18; requirements pp. 19–21; repositories pp. 22–30; landscape/models pp. 31–32; capability pp. 33–36; taxonomy/metamodel pp. 37–72; risk pp. 73–74; typical deliverables pp. 75–82 | Throughout |

## Body of Knowledge — use headings, not guessed chapters

### BoK Set 1: the Fundamental Content

[Open Set 1](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf) — 550 PDF pages.

| Publication | Contents entry point | Use |
| --- | --- | --- |
| Introduction and Core Concepts | [PDF p. 3](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=3) | Core concepts chapter 3; definitions chapter 4 |
| Architecture Development Method | [PDF p. 91](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=91) | Actual ADM phase descriptions and Requirements Management |
| ADM Techniques | [PDF p. 245](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=245) | Principles, stakeholders, gaps, migration, interoperability, readiness, risk |
| Applying the ADM | [PDF p. 333](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=333) | Iteration, partitioning, architectural styles |
| Architecture Content | [PDF p. 369](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=369) | Work products, content framework, metamodel, deliverables, continuum/repository |
| EA Capability and Governance | [PDF p. 489](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=489) | Governance chapter 3; Board chapter 4; contracts chapter 5; compliance chapter 6 |

### BoK Set 2: Series Guides

[Open Set 2](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf) — 502 PDF pages.

| Guide | Contents entry point | Verified useful sections |
| --- | --- | --- |
| G186: A Practitioners' Approach to Developing EA Following the ADM | [PDF p. 3](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=3) | §3.3.1 stakeholders; chapter 4 business cycle; §5.1 repository; §5.2 iteration/Phase A; §5.5 ABBs; §6.1 requirements/trade-off; §6.3 common B/C/D; chapters 7–10 purpose-based walkthroughs; chapter 11 jumping to G; chapter 13 roadmaps; chapter 14 H; chapter 15 governance; Appendix B stakeholders; Appendix D contract |
| G184: Leader's Guide to Establishing and Evolving an EA Capability | [PDF p. 146](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=146) | Chapters 3–5 concepts, context, business objectives; chapter 6 governance; chapter 8 content/metamodel; chapter 9 EA team |
| G20F: Enabling Enterprise Agility | [PDF p. 275](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=275) | §4.1 detail; §4.2 transitions; §4.4 levels/iteration; §4.5 mapping to agile concepts |
| G217: Using the TOGAF Standard in the Digital Enterprise | [PDF p. 321](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=321) | Chapter 2 digital enterprise support; chapter 4, especially §§4.2–4.3 contexts and principles |
| G152: Integrating Risk and Security within a TOGAF EA | [PDF p. 410](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=410) | Chapter 3 risk/security concepts; chapter 4 cross-cutting; §§5.1–5.8 Preliminary through G |
| G176: Business Scenarios | [PDF p. 454](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=454) | Chapter 3 creating a scenario; chapter 4 contents; chapter 6 ADM relationship; chapter 7 development guidance |

These are publication-local sections. **G186 does not have a one-phase-per-chapter structure.** Its chapter 7 is about supporting strategy, not Phase C. For a phase definition use the ADM publication in Set 1.

## Learning Studies — application with feedback

**LS:** [LS-2025-SB.pdf](resources/LS-2025-SB.pdf), April 2025, version 3.0.1, 102 PDF pages. Read the instructions on **PDF p. 6** and both case-study parts. Situations begin at the page numbers below; use the situation heading and its own learning outcome/reference to confirm your location.

| Week | Assigned situation | PDF entry point | Topic |
| --- | --- | --- | --- |
| 1 | 1-1 | [12](resources/LS-2025-SB.pdf#page=12) | Context for EA |
| 2 | 2-1; 3-1 | [28](resources/LS-2025-SB.pdf#page=28); [34](resources/LS-2025-SB.pdf#page=34) | Stakeholders; Phase A |
| 3 | 5-1 | [54](resources/LS-2025-SB.pdf#page=54) | Architecture development |
| 4 | 5-2; 8-1 | [60](resources/LS-2025-SB.pdf#page=60); [98](resources/LS-2025-SB.pdf#page=98) | Architecture development; requirements |
| 5 | 5-3 | [66](resources/LS-2025-SB.pdf#page=66) | Architecture development |
| 6 | 4-1; 6-1 | [44](resources/LS-2025-SB.pdf#page=44); [72](resources/LS-2025-SB.pdf#page=72) | Supporting the ADM; implementation |
| 7 | 6-2 | [78](resources/LS-2025-SB.pdf#page=78) | Implementation |
| 8 | 7-1; 6-3 | [90](resources/LS-2025-SB.pdf#page=90); [84](resources/LS-2025-SB.pdf#page=84) | Change management; implementation |

This assigns **12 distinct situations spanning all eight teaching units**, with at least one per unit. The supplied instructions describe at least three hours overall, at least ten situations, and trainer feedback for the accredited course. Spread the work across the program; read unattempted situations to retain case continuity. These are learning activities, **not exam simulations**, and this self-study tracker does not establish accredited-course completion or a separate Applied Practitioner credential.

## Official local practice papers

| ID | Local file | Use |
| --- | --- | --- |
| Q1 | [Part 1 Question Book](resources/TOGAF_EA_Part_1_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%201%20-%20Question%20Book.pdf) | Week 7 closed-book diagnostic; 40 questions |
| A1 | [Part 1 Answer Book](resources/TOGAF_EA_Part_1_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%201%20-%20Answer%20Book.pdf) | Open after completing Q1 |
| Q2 | [Part 2 Question Book](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Question%20Book.pdf) | Week 8 open-book rehearsal; eight scenarios |
| A2 | [Part 2 Answer Book](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Answer%20Book.pdf) | Open after completing Q2; 5/3/1/0 scoring |

Version detail: Part 1 books are November 2023 v1.0.1. Part 2 Question Book is September 2022 v1.0; Answer Book is January 2023 v1.0.1 and records Q7 revisions. The containing folder name does not override the document's own version. Refer to the Answer Book revision note when reviewing Q7.

## Deliverable templates

The supplied [template collection](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/) has filenames with an existing encoding artifact (`TOGAF┬«`). They are retained as supplied. Open an exact template from the folder below; fill only what helps answer the week's learning objective.

| Week | Supplied folder | Templates to use |
| --- | --- | --- |
| 1 | [Preliminary](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Preliminary%20Phase/) | Organizational Model; Architecture Principles; Tailored Framework; Repository; Request for Architecture Work |
| 2 | [Phase A](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20A%20-%20Architecture%20Vision/) | Vision; Communications Plan; Statement of Architecture Work; Capability Assessment |
| 3 | [Phase B](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20B%20-%20Business%20Architecture/) | Requirements Specification; Roadmap; continue Phase A Architecture Definition |
| 4 | [Phase C](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20C%20-%20Information%20Systems%20Architecture/) | Architecture Deliverables Phases C and D; Requirements Impact Assessment from Phase H folder |
| 5 | [Phase D](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20D%20-%20Technology%20Architecture/) | Architecture Deliverables Phases C and D |
| 6 | [Phase E](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20E%20-%20Opportunities%20and%20Solutions/) | Implementation and Migration Plan; Roadmap from Phase B folder |
| 7 | [Phase F](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20F%20-%20Migration%20Planning/) | Governance Model; Building Blocks; Contract preparation; finalize Phase E plan |
| 8 | [Phase G](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20G%20-%20Implementation%20Governance/) and [Phase H](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20H%20-%20Architecture%20Change%20Management/) | Compliance Assessment; SBBs; Change Request; Requirements Impact Assessment; Contract from Phase F folder |

Folder placement is packaging, **not a rule that a deliverable can only be created or used in that phase**. For example, requirements and roadmap content evolve across phases, and contracts connect governance to implementation.
