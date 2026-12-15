# My study calendar

**One place to see what is done and what comes next.** Set your start date, follow the daily task list, and mark each session complete here or inside its weekly guide. Both views use the same progress.

<!-- study-calendar -->

## How to keep up each day

1. **Set your start date once.** Any weekday works. The program schedules 56 consecutive days: six study sessions and one rest/catch-up day in each week.
2. **Open this page and check “Due today”.** Use “Overdue” to find missed work. “To do” includes all unfinished sessions, including future and undated work; “Completed” is your done list.
3. **Open the weekly guide for resources and exercises.** Mark the daily checkbox only after doing the session. A session is the full day's bundle, not automatic completion of every optional checklist or proof of exam readiness.

Every daily session also has an **Open:** reference strip in both calendar and weekly views. Open the linked slides, PDF page, handout, Learning Studies situation, or practice paper directly from there. Answer Books are labeled for use after attempting the questions. Page numbers are PDF page counts; BoK links labeled “contents entry point” open that publication's contents so you can locate the named section without guessing combined-volume page offsets. Selecting a resource link does not check off its session.
4. **Reschedule when needed.** Change a session's due date in the task list and select “Save date”. Only that session moves. “Use planned date” removes the override. Changing the program start date shifts the underlying 56-day plan but keeps individually moved dates and completed work.
5. **Use Day 7 for a weekly review.** Review unfinished sessions and your workbook evidence; move work to realistic dates rather than checking it just to clear the list. Day 7 can also be a deliberate rest day.
6. **Export progress after each week.** Keep the JSON backup somewhere you control. Import it on another device or after browser storage is cleared.

## What is saved on GitHub Pages?

GitHub Pages serves the guide as a static website. Your **start date, individual due dates, checkbox values, and completion timestamps are saved in this browser's local storage**. Checking a task does not edit the repository or require a commit. Reloading the same site in the same browser keeps your saved progress when storage is available. The status message above reports save errors; if storage is blocked, export before closing the session.

The calendar tracks **56 daily sessions**, including eight rest/catch-up days. Extra topic checklists and workbook checkboxes remain available in their original pages and are included in backups, but do not inflate the daily-session completion count. Weekly navigation shows completed daily sessions out of seven. Completion dates are shown for newly checked tasks; older imported checkmarks can be complete without a recorded timestamp. Unchecking a session removes its completion timestamp.

**There is no automatic cloud or cross-device synchronization, shared-account tracking, or background reminder service.** Other people visiting the same site get their own browser-local progress. Tabs on the same origin pick up saved progress changes from one another. GitHub Issues/Projects are not updated by this calendar.

## Backup, restore, and moving devices

- **Export progress** downloads a version 2 JSON file containing the calendar settings and every known checkbox. It does not contain your separately edited Markdown workbook notes or your chosen list filters.
- **Import progress** validates a backup and asks before replacing current progress. Older version 1 checkbox exports still work; choose a start date after importing them. Unknown task IDs are ignored so a backup can survive guide updates.
- Import **replaces**, rather than merges, the saved state. Export the current device first if it has changes you want to keep. To move from laptop to phone, export the latest laptop backup, transfer it, and import on the phone; repeat in the other direction when needed.
- The local file guide, localhost preview, and live Pages site have separate storage. Export/import when moving between them. Browser private mode, clearing site data, changing domain, or changing browsers can also start a separate progress history.

## Calendar rules

Dates use your device's local calendar date, not UTC. “Overdue” means an unfinished session whose due date is before today. Completed sessions never count as overdue; future start dates show upcoming work. Rescheduling can place more than one session on the same date, and moving every date manually is not required just because you missed a day. There are no automatic reminders or guessed exam dates. Check [exam readiness](EXAM_READINESS.md) before scheduling either certification.

Use the [study workbook](STUDY_WORKBOOK.md) for scores, mistakes, artifact evidence, and substantive notes; use this calendar for daily execution. [Program overview](README.md) · [Exam focus and tips](EXAM_STRATEGY.md) · [Publishing details](PUBLISHING.md)
