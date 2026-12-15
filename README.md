# TOGAF Enterprise Architecture · Eight-week study program

**Goal: earn TOGAF® Enterprise Architecture Foundation and Practitioner, based on the TOGAF Standard, 10th Edition.** Learn the concepts, apply them to a running case, compare them with sourced Bosch EAM examples, and demonstrate readiness for each exam separately.

## Start here

**Daily tracking:** open [My study calendar](STUDY_CALENDAR.md) in the browser guide. Choose a start date to schedule all 56 daily sessions, filter **Due today / Overdue / To do / Completed**, and check off work either in the calendar or its weekly guide. Move individual due dates as needed. Your calendar is saved in this browser; export a weekly backup for restore or manual transfer to another device.

Each daily task has an **Open:** strip with its own slide, handout, BoK, exercise, and review links. The same links appear in the calendar task cards. You do not need to look up module filenames in a separate library first.

**GitHub Pages:** the publishing workflow is configured for **https://oel8ca.github.io/togaf-learning/**. Follow [Publishing with GitHub Pages](PUBLISHING.md) to enable the repository setting and deploy. Pull requests run validation; pushes to `main` build and deploy the site.

**Browser interface:** open [index.html](index.html) directly in a browser. It includes the weekly routes, resource library, coverage map, Bosch comparisons, exam guidance, and workbook. Checkboxes save on this browser/device when browser storage is available; use **Export progress** for a backup. Reading completion is separate from exam readiness. The Markdown files remain the editable source of truth.

**VS Code / GitHub:** follow the table below. Start with [Week 1](Week_1_Schedule.md), keep [the workbook](STUDY_WORKBOOK.md) open, and use [the library](RESOURCE_LIBRARY.md) to access the actual local PDFs.

| Week | Focus | Foundation knowledge | Practitioner evidence | Time |
| --- | --- | --- | --- | --- |
| [1](Week_1_Schedule.md) | Concepts, Preliminary, governance | Definitions, domains, abstraction, repository, principles | Capability charter and decision rights | 9 h |
| [2](Week_2_Schedule.md) | A: Architecture Vision | Scope, stakeholders, views/viewpoints, business scenarios | Vision, stakeholder matrix, Statement of Architecture Work | 9 h |
| [3](Week_3_Schedule.md) | B: Business Architecture | Capabilities, value streams, common B/C/D steps, gaps | Business-change and cost/value analysis | 9 h |
| [4](Week_4_Schedule.md) | C: Data and Application; Requirements Management | ABB/SBB, metamodel, taxonomy, requirements | Interaction view and impact/traceability assessment | 9 h |
| [5](Week_5_Schedule.md) | D: Technology; risk and security | Platforms, interoperability, readiness, risk terms | Technology options, risks, justified exception | 9 h |
| [6](Week_6_Schedule.md) | E: Opportunities and Solutions; applying the ADM | Iteration, levels, partitioning, agility, digital context | Work packages, transitions, draft roadmap | 9 h |
| [7](Week_7_Schedule.md) | F: Migration Planning; Foundation diagnostic | Complete Foundation review, including G/H preview | Coordinated migration plan and Foundation result | 10 h |
| [8](Week_8_Schedule.md) | G/H: Governance and Change; final preparation | Consolidation of all Foundation units | Contracts, compliance, change, Part 2 rehearsal | 11 h |

**Total planned effort: 75 hours**, plus remediation and exam appointments. Times are planning assumptions, not certification requirements. Six study days and one rest/catch-up day per week. If you have less time, extend the calendar rather than removing retrieval or practice.

## How to study each topic

1. **Understand:** explain the concept in plain language before using a template. Foundation asks what a concept means and why it matters.
2. **Apply:** make a decision in the fictional multi-plant case. Practitioner asks how to use TOGAF in the specific situation.
3. **Compare:** connect to a Bosch example and state both the similarity and the limit of the comparison. Bosch terminology and workflows are not universal TOGAF exam rules.
4. **Retrieve:** close the source and recall the idea, diagram, or distinction. Review again roughly 1, 3, 7, and 14 days later.
5. **Validate:** check your answer against the BoK/courseware, log mistakes with a precise reference, and retest after a delay.

Each week adds a small piece to one architecture case. **The ADM is iterative**: the study order is a teaching sequence, not a rule that real projects must execute every phase once in a strict waterfall. Requirements, security, stakeholder engagement, and governance apply throughout.

## Your study desk

- [Resource library](RESOURCE_LIBRARY.md): exact filenames, PDF entry points, templates, and Learning Studies.
- [My study calendar](STUDY_CALENDAR.md): dated route, daily to-do/done lists, completion history, rescheduling, and backup instructions.
- [All resource files](RESOURCE_FILES.md): individual download links for every PDF and Word template, including downloaded internet references.
- [Coverage matrix](COVERAGE_MATRIX.md): every supplied Foundation and Practitioner teaching unit mapped into the eight weeks.
- [Bosch comparison register](BOSCH_COMPARISON.md): retrieved EAM evidence, version dates, and explicitly unverified claims.
- [Exam readiness](EXAM_READINESS.md): practice formats, score targets, scenario technique, and separate readiness gates.
- [Exam focus and research](EXAM_STRATEGY.md): official Foundation weighting, sourced forum/trainer advice, and targeted review for each week. ADM, Concepts, and Techniques together account for **70% of the published Foundation plan**; Practitioner topic percentages are not published in the retrieved plan.
- [Study workbook](STUDY_WORKBOOK.md): running case, reusable tables, error log, and results.
- [Validation record](VALIDATION.md): what was checked, corrections made, and remaining validation limits.

## Two exam tracks, one learning program

**Foundation:** knowledge and comprehension. Build definition cards and use cumulative closed-book recall every week. Take the full supplied Part 1 paper in Week 7 after reviewing all Foundation units.

**Practitioner:** application and analysis. Work scenario decisions and the Learning Studies throughout. In Week 8, rehearse the eight-question Part 2 paper using the permitted BoK approach. The original schedules already contain all eight local scenarios and rationales, so those cannot be counted as unseen mock evidence.

**Readiness targets:** 32/40 on each track under appropriate timed conditions, plus demonstrated understanding of errors and coverage of weak topics. These are program targets, **not official pass thresholds or a guarantee of passing**. Confirm readiness with fresh authorized material where possible. See [exam readiness](EXAM_READINESS.md) for the distinction between local practice instructions and current live-exam rules.

## Maintain the guide

Edit the Markdown pages, then rebuild the browser interface:

```bash
python3 scripts/build_resource_catalog.py
python3 scripts/build_guide.py
python3 scripts/check_guide.py
node --check guide.js
```

The build uses Python's standard library and local assets; no install or web service is needed. It renders the supported Markdown subset used by this handbook, not arbitrary Markdown. The browser's **Print this page** action prints the selected section. Version 2 progress exports include dates, checkmarks, and completion timestamps; version 1 checkbox exports can still be imported. Exported progress is a browser backup, not a replacement for the editable workbook. The interface contains no account or automatic cross-device sync.

For a complete hosted artifact including resource-folder indexes, run `python3 scripts/build_pages.py` and `python3 scripts/check_pages.py`. The [publishing guide](PUBLISHING.md) covers setup, preview, deployment, and refreshing internet PDFs. Existing resources are included in the deployed artifact, with their original licensing/use conditions retained.

After each weekly review, update your workbook with results and adjust the next week's remediation. For content changes, record the source and section in [VALIDATION.md](VALIDATION.md), re-check coverage, and rebuild. Verify current Docupedia versions when applying a Bosch example at work. Courseware, PDFs, and diagrams retain their existing copyright and use conditions; the guide links to the supplied learning materials.
