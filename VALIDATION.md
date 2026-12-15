# Validation and maintenance record

[Program home](README.md) · [Resource library](RESOURCE_LIBRARY.md) · [Bosch evidence](BOSCH_COMPARISON.md)

## Review basis · 2026-12-15

The original repository contained eight phase-led weekly schedules, ADM/phase images, and local learning resources. Review included:

- The eight original schedules, including their selected scenarios and answer rationales.
- PDF text inspection of the supplied Foundation and Practitioner module headings, topic numbers, selected concepts, and objectives.
- Both course-handout contents and their definitions, requirements, governance, and deliverable entry points.
- The tables of contents and relevant sections of both combined BoK PDFs, including G186, G184, G20F, G217, G152, and G176.
- Learning Studies version, instructions, situation list, and case-study structure.
- Both practice-paper instructions, publication versions, and the existing weekly-scenario mapping.
- The template inventory and its actual folder/filename packaging.
- Two fully retrieved Bosch EAM pages, B1 and B2, with page versions; further located pages are marked unverified.

This is targeted content/coverage validation, not a claim that every page of the 1,052-page BoK was read or that every internal recommendation is current. Initial certification datasheet URLs failed; the subsequent Pages publishing update located and downloaded working publisher PDFs, as recorded below. Confirm personal booking conditions when scheduling.

## Changes made and why

| Finding | Program update | Validation source |
| --- | --- | --- |
| One ADM phase focus per week omitted Foundation breadth | Added concepts, definitions, abstraction, continuum/repository, levels, partitioning, digital/agile context, techniques, and conformance | F1–F7 objectives and topic headings |
| Requirements Management had no dedicated study route | Added Week 4 P7 and traceability/impact work continuing through Week 8 | P7; PH §1.6; G186 §6.1.1 |
| Practice consisted mainly of one exposed Practitioner scenario per week | Added weekly recall, cumulative reviews, LS activities, Part 1 diagnostic, Part 2 rehearsal, separate readiness gates | Practice instructions; LS instructions; teaching-unit coverage |
| G186 was incorrectly treated as one chapter per phase | Replaced references with real sections: §6.3 common B/C/D, chapter 13 roadmaps, 14 H, 15 governance | Set 2 contents, PDF pp. 3–6 |
| Incorrect G184/G176/G20F/G217 section descriptions | Corrected library entry points and weekly references | Combined BoK contents |
| Migration planning pointed primarily to P7 | Made P5 §§5.6–5.10 the primary Phase F route; retained P7 for requirements | P5/P7 module headings |
| File references ended in `.pptx` | Linked actual `.pptx.pdf` exports | Local resource inventory |
| Week 1 scenario was actually Phase G; Week 5 was Phase E | Labeled cross-topic use and added appropriate phase exercises | Local Part 2 Answer Book topics |
| Week 8 scenario was broader governance, not a direct G/H exercise | Added contracts, compliance and change exercises, and Week 1 scenario revisit | P5/P6; G186 chapters 14–15 |
| Bosch application metadata was described as Docupedia inventory | Corrected repository/publishing distinction; removed unsupported mandatory workflows from teaching claims | B1 v16; B2 v21 |
| Stakeholder definition collapsed general terminology into approval authority | Distinguished Foundation definition from G186 practical emphasis | FH §2.1; P2 practical perspective |
| Security wording implied artifacts could simply be omitted; risk appetite conflated with assessment | Added evidence-based tailoring, risk owner acceptance, and distinct risk terms | P1/P4/P5; G152 |
| Incremental change described as merely queueing/roadmap updates | Corrected three change categories and impact-based governance response | ADM H and P6 |
| Existing notes already expose the whole Part 2 set | Marked full local Part 2 attempt as rehearsal; requested fresh authorized practice evidence | Weekly scenarios matched to local Q1–Q8 |

## Content maintenance procedure

After each week, update learner results and errors in the workbook. Change the program itself when there is a specific evidence-based reason: a corrected concept, missing objective, changed source, or workload problem. Record the change with the source title, version/date, section, affected week, and reason. Re-check the coverage matrix and rebuild the interface.

| Date | Change / reason | Evidence | Affected files |
| --- | --- | --- | --- |
| 2026-12-15 | Initial resource-validated eight-week handbook and study interface | Sources and corrections above | All eight schedules and handbook pages |

### Pages publishing and reference-file update

- Added a GitHub Actions build/validation/deployment workflow, a dedicated `_site/` artifact builder, `.nojekyll`, and resource-folder HTML indexes.
- Added a generated catalog with direct links to every PDF and Word template; all resource files are copied into the Pages artifact byte-for-byte.
- Retrieved the publisher's certification portfolio page, followed its actual PDF links, and downloaded the Foundation datasheet, Practitioner datasheet, and examinations summary into `resources/internet/`.
- Read the downloaded PDF text for the EA examination sections. Confirmed OGEA-101/102 question counts, 60/90-minute durations, 24/40 thresholds, and Part 2 built-in BoK/5-3-1-0 scoring. Updated exam-readiness guidance; retained the separate 32/40 study target.
- Added source URL, resolved URL, retrieval time, size, and SHA-256 provenance, plus an offline checksum verification command used by CI. Authenticated Docupedia web pages remain source links, not downloaded public documents.
- Pages verification passed: 17 source sections, 540 reference occurrences inspected by the guide checker, 393 deployed local HTML links, and byte-identical resource copies. The generated artifact includes 16 resource-folder indexes.
- GitHub Actions workflow passed `actionlint` validation. JavaScript passed `node --check guide.js`; all three downloaded PDFs passed manifest checksum checks.
- Hosted Chromium verification under `/togaf-learning/` passed all 17 sections, direct local PDF/Word resource responses and binary signatures, folder-index navigation, persisted progress, and narrow-screen layout without JavaScript errors. A narrow-screen overflow from long generated resource-group headings was fixed with heading wrapping.

## Automated checks

### Daily lesson reference-link update

- Added an inline **Open:** reference strip to every daily task across all eight weeks (56 sessions), including slides with PDF page entry points, handouts, BoK contents, individual Learning Studies situations, practice Question/Answer Books, Bosch source pages, templates, and workbook/review guidance as appropriate.
- Separated checkbox labels from resource links in generated weekly HTML, so resource navigation does not toggle the task. Calendar cards clone the generated reference strip rather than discarding links as plain text.
- Froze the 56 original daily task IDs in `scripts/daily_task_ids.json`, preserving checkmarks, due-date overrides, completion timestamps, and old backups when lesson wording or links change. The guide checker now requires a reference strip for every daily lesson and verifies those IDs against the preserved mapping.
- Verification passed: 56 linked daily reference strips in the calendar and weekly lessons; unchanged saved task IDs; 1,214 source/generated reference occurrences checked; 700 deployed local HTML links; JavaScript syntax; full calendar browser regression including reference navigation without toggling checkmarks, persistence, older-backup import, rescheduling, and mobile/print layouts.

### Dated study calendar update

- Added a default calendar route with start-date scheduling, 56 daily-session positions, to-do/today/overdue/completed filters, week filters, next-unfinished link, completion timestamps, and per-session rescheduling/reset.
- Preserved existing source task IDs. Daily-session metadata connects the calendar to the original weekly checkboxes, while extra checklists remain separate from the 56-session progress denominator.
- Kept the original browser storage key and added validated version 2 progress backups with backward-compatible version 1 import. Same-origin tabs refresh saved state; local dates avoid UTC date shifts across time zones.
- Documented static Pages behavior, browser-only persistence, storage failure fallback, manual cross-device export/import, completion-versus-readiness distinction, and the absence of automatic reminders/cloud sync.
- Browser verification passed for all 56 sessions, start/today scheduling, calendar-to-guide and guide-to-calendar updates, completion timestamps, overdue/status/week filters, per-task rescheduling/reset, DST/leap-day date arithmetic, reload persistence, v1 migration, v2 backup round-trip, invalid-backup rejection, same-origin tab refresh, and blocked-storage operation. Desktop/mobile screenshots were inspected; 320/390 px layouts and print visibility passed without JavaScript errors.

### Internet preparation research update · 2026-12-15

- Retrieved the Open Group portfolio FAQ's actual OGEA-101 exam plan: Concepts 8, ADM 14, Techniques 6, Applying 4, Governance 3, Content 5 (40 total). Added explicit official percentages and weighted review distributions; no subphase frequencies were inferred.
- Retrieved the OGEA-102 topic-area list from the same FAQ. It lists eight areas and permits cross-area questions, without per-topic weights. The program retains all P1–P8 areas.
- Read Conexiam's trainer exam-preparation article and two legacy CertForums discussions. Kept evidence levels, dates, commercial context, and limits explicit. Reddit requests were blocked/challenged and no unread pass reports were used as evidence. Current candidate consensus was not established.
- Added `EXAM_STRATEGY.md`, linked topic resources and eight week-specific exam-priority review blocks. Activities fit existing review time; the 75-hour schedule and original daily checkbox identities remain intact.
- Downloaded and text-inspected the public candidate advice PDF (v1.31, January 2024, 15 pages), recorded its provenance/checksum, and linked it in Weeks 7 and the library. X2202's listing was retrieved but its PDF requires login; no cached copy or full-syllabus review is claimed.
- Saved original research summaries with source URLs and access limits in `resources/research/exam-preparation-source-notes.md`. Live web pages remain source links; the publicly downloadable advice file is cached under `resources/internet/`.
- Verification passed: four cached PDF checksums; 18 generated source sections; 766 reference occurrences; 484 deployed local HTML links; unchanged 119 task IDs; JavaScript syntax; and hosted Chromium navigation, local PDF/Word responses, resource indexes, persisted progress, and narrow-screen layout. These replace the earlier build counts for the latest artifact.

Run `python3 scripts/build_guide.py` after Markdown edits, then `python3 scripts/check_guide.py` and `node --check guide.js`. The checker verifies local Markdown links and PDF page bounds recorded in the library, weekly route structure, generated interface freshness, key coverage markers, and unique interface IDs. It does not authenticate Bosch links or certify semantic completeness.

For browser verification: open `index.html`, navigate all eight weeks and handbook pages, toggle a task, reload, filter navigation, export/import a progress backup, and print a selected page. Browser storage may be disabled or cleared; the interface reports failures and provides export/import. Automated syntax/content checks do not replace a real browser interaction check.

### Verification completed for this update

- `python3 scripts/build_guide.py`: generated the offline interface from all 15 Markdown pages.
- `python3 scripts/check_guide.py`: passed local-target checks, generated-route/ID checks, 119 checkbox IDs, eight daily study routes, coverage markers, recorded PDF bounds, and generated-file freshness. The combined scan inspected 380 reference occurrences; remote authentication/content is outside this check.
- `node --check guide.js`: passed. The installed Node version rejected optional chaining during the first check; the script was adjusted to compatible syntax and rechecked.
- Headless Chromium using the actual `file://` interface: all 15 routes, checkbox persistence after reload, JSON export/import round-trip, navigation filtering, and supplementary-note image loading passed without JavaScript page errors.
- Chromium at **320 px and 390 px** widths: no page-level horizontal overflow; wide reference tables scroll within their container. Desktop and mobile screenshots were inspected.
- Print-media check: only the selected article remains visible and navigation is hidden. Storage-blocked browser check: navigation and session checkboxes remain usable and the export-before-closing message appears.

Browser tools were installed only in the temporary working area for this verification; the study guide itself has no runtime package dependencies.
