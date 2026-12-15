"""Build the offline study desk from the repository's Markdown (standard library only)."""

from __future__ import annotations

import hashlib
import html
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Freeze the original daily IDs: editing lesson text/links must not erase saved progress.
DAILY_TASK_IDS = json.loads((ROOT / "scripts/daily_task_ids.json").read_text(encoding="utf-8"))
PAGES = [
    ("STUDY_CALENDAR.md", "calendar", "My study calendar", "Today, to do & completed"),
    ("README.md", "start", "Start here", "Program overview"),
    *[(f"Week_{i}_Schedule.md", f"week-{i}", f"Week {i}", title) for i, title in enumerate([
        "Concepts & governance", "A · Architecture Vision", "B · Business Architecture",
        "C · Data, applications & requirements", "D · Technology, risk & security",
        "E · Work packages & transitions", "F · Migration & Foundation review",
        "G / H · Governance, change & exams",
    ], 1)],
    ("RESOURCE_LIBRARY.md", "library", "Resource library", "PDFs, BoK & templates"),
    ("RESOURCE_FILES.md", "files", "All resource files", "Direct PDF & template links"),
    ("COVERAGE_MATRIX.md", "coverage", "Coverage map", "Foundation + Practitioner"),
    ("BOSCH_COMPARISON.md", "bosch", "Bosch comparisons", "Evidence & applied examples"),
    ("EXAM_READINESS.md", "exams", "Exam readiness", "Separate gates for both tracks"),
    ("EXAM_STRATEGY.md", "strategy", "Exam focus & tips", "Official weights & research"),
    ("STUDY_WORKBOOK.md", "workbook", "Study workbook", "Case, errors & results"),
    ("VALIDATION.md", "validation", "Validation record", "Sources & maintenance"),
    ("PUBLISHING.md", "publishing", "Publishing guide", "GitHub Pages & local preview"),
]
ROUTES = {name: route for name, route, _, _ in PAGES}


def escape(text: str) -> str:
    return html.escape(text, quote=True)


def inline(text: str) -> str:
    tokens: list[str] = []

    def store(value: str) -> str:
        tokens.append(value)
        return f"\x00{len(tokens) - 1}\x00"

    text = re.sub(r"`([^`]+)`", lambda m: store(f"<code>{escape(m[1])}</code>"), text)

    def link(match: re.Match[str]) -> str:
        image, label, url = match.groups()
        if image:
            return store(f'<img src="{escape(url)}" alt="{escape(label)}" loading="lazy">')
        href = f"#{ROUTES[url]}" if url in ROUTES else url
        return store(f'<a href="{escape(href)}">{inline(label)}</a>')

    text = re.sub(r"(!?)\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    for i, token in enumerate(tokens):
        text = text.replace(f"\x00{i}\x00", token)
    return text


def render(source: str, route: str) -> str:
    lines = source.splitlines()
    out: list[str] = []
    i = 0
    tasks: dict[str, int] = {}
    legacy = False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line == "<!-- legacy-notes -->":
            out.append('<details class="legacy"><summary>Supplementary notes & existing scenario practice</summary>')
            legacy = True
            i += 1
            continue
        if line.startswith("<!--"):
            if line == "<!-- study-calendar -->":
                out.append(calendar_interface())
            i += 1
            continue
        if line.startswith("```"):
            code: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            out.append("<pre><code>" + escape("\n".join(code)) + "</code></pre>")
            i += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)", line)
        if heading:
            level = len(heading[1])
            out.append(f"<h{level}>{inline(heading[2])}</h{level}>")
            i += 1
            continue
        if line == "---":
            out.append("<hr>")
            i += 1
            continue
        if line.startswith("|"):
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            out.append('<div class="table-scroll" tabindex="0" role="region" aria-label="Study reference table"><table>')
            for n, row in enumerate(rows):
                tag = "th" if n == 0 else "td"
                if n == 0:
                    out.append("<thead>")
                elif n == 1:
                    out.append("<tbody>")
                scope = ' scope="col"' if n == 0 else ""
                out.append("<tr>" + "".join(f"<{tag}{scope}>{inline(c)}</{tag}>" for c in row) + "</tr>")
                if n == 0:
                    out.append("</thead>")
            if len(rows) > 1:
                out.append("</tbody>")
            out.append("</table></div>")
            continue
        task = re.match(r"^- \[([ xX])\] (.+)", line)
        if task:
            day = re.match(r"\*\*Day ([1-7])", task[2]) if not legacy and route.startswith("week-") else None
            digest = DAILY_TASK_IDS[route][int(day[1]) - 1] if day else hashlib.sha256(task[2].encode()).hexdigest()[:12]
            tasks[digest] = tasks.get(digest, 0) + 1
            task_id = f"{route}-{digest}-{tasks[digest]}"
            checked = " checked" if task[1].lower() == "x" else ""
            schedule = f' data-study-day="{day[1]}"' if day else ""
            description, _, references = task[2].partition(" **Open:** ")
            if references:
                # Links belong in the resource strip, not inside the checkbox label.
                description = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", description)
            reference_html = f'<span class="task-references"><strong>Open:</strong> {inline(references)}</span>' if references else ""
            out.append(f'<div class="task"><input type="checkbox" id="{task_id}" data-task="{task_id}"{schedule}{checked}><div class="task-content"><label class="task-description" for="{task_id}">{inline(description)}</label>{reference_html}</div></div>')
            i += 1
            continue
        bullet = re.match(r"^(?:[-*]|\d+\.)\s+(.+)", line)
        if bullet:
            ordered = bool(re.match(r"\d+\.", line))
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>")
            pattern = r"^\d+\.\s+(.+)" if ordered else r"^[-*]\s+(?!\[[ xX]\])(.+)"
            while i < len(lines):
                match = re.match(pattern, lines[i].strip())
                if not match:
                    break
                out.append(f"<li>{inline(match[1])}</li>")
                i += 1
            out.append(f"</{tag}>")
            continue
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(?:#|\||```|---|<!--|[-*] |\d+\. )", lines[i].strip()):
            paragraph.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(paragraph)) + "</p>")
    if legacy:
        out.append("</details>")
    return "\n".join(out)


def calendar_interface() -> str:
    return '''<section class="calendar-desk" aria-label="Personal study planner">
<form id="schedule-form" class="schedule-form">
<label for="start-date">Program start date<input id="start-date" type="date" min="2000-01-01" max="2099-11-06" required></label>
<button type="submit">Save start date</button><button type="button" id="start-today">Start today</button>
</form>
<p id="schedule-status" role="status">Choose a start date to assign dates to all eight weeks.</p>
<div class="calendar-counts" aria-label="Daily session summary">
<div><strong id="count-done">0</strong><span>Completed</span></div>
<div><strong id="count-todo">56</strong><span>To do</span></div>
<div><strong id="count-overdue">0</strong><span>Overdue</span></div>
<div><strong id="count-today">0</strong><span>Due today</span></div>
</div>
<p id="next-session" class="next-session"></p>
<h2>Your eight-week calendar</h2>
<p class="calendar-key">Each row is a study week, starting on your chosen weekday. Select a day to see its task. Day 7 is rest/catch-up; check it after resting or reviewing your backlog. A moved task stays in its original study-week position and shows its new due date.</p>
<div id="calendar-grid" class="calendar-grid" aria-label="Study weeks and daily sessions"></div>
<h2>Daily task list</h2>
<div class="task-filters">
<label for="task-filter">Show<select id="task-filter"><option value="todo">To do</option><option value="today">Due today</option><option value="overdue">Overdue</option><option value="done">Completed</option><option value="all">All sessions</option></select></label>
<label for="week-filter">Study week<select id="week-filter"><option value="all">All eight weeks</option>''' + ''.join(f'<option value="{i}">Week {i}</option>' for i in range(1, 9)) + '''</select></label>
<button id="clear-task-filters" type="button">Show all sessions</button>
</div>
<p id="task-list-status" class="task-list-status" role="status"></p>
<div id="daily-task-list"></div>
</section>'''


def build() -> str:
    nav: list[str] = []
    articles: list[str] = []
    for name, route, label, subtitle in PAGES:
        content = render((ROOT / name).read_text(), route)
        week = route.startswith("week-")
        icon = route.split("-")[-1].zfill(2) if week else "↗"
        nav.append(f'<a class="nav-link" href="#{route}" data-route="{route}"><span class="nav-number">{icon}</span><span>{escape(label)}<small>{escape(subtitle)}</small></span><span class="nav-state" aria-hidden="true"></span></a>')
        hidden = "" if route == "calendar" else " hidden"
        week_attribute = f' data-week="{route}"' if week else ""
        articles.append(f'<article id="{route}" class="document"{week_attribute}{hidden} aria-label="{escape(label)}"><div class="source-line">STUDY HANDBOOK / {escape(label.upper())}<a href="{name}">Open Markdown source ↗</a></div>{content}</article>')
    fingerprint = hashlib.sha256("".join((ROOT / p[0]).read_text() for p in PAGES).encode()).hexdigest()
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="An eight-week TOGAF Enterprise Architecture study desk: Foundation, Practitioner, local resources, and sourced Bosch EAM comparisons.">
  <meta name="source-fingerprint" content="{fingerprint}">
  <title>TOGAF · Eight-week study desk</title>
  <link rel="stylesheet" href="guide.css">
  <script src="guide.js" defer></script>
</head>
<body>
<a class="skip-link" href="#content">Skip to study content</a>
<header class="topbar"><a class="brand" href="#start"><span class="brand-symbol" aria-hidden="true">EA</span><span>Architecture study desk<small>TOGAF STANDARD, 10TH EDITION</small></span></a><span class="edition">8 weeks · 2 certification tracks</span></header>
<div class="workspace">
  <aside class="sidebar" aria-label="Program navigation">
    <div class="sidebar-heading">YOUR LEARNING ROUTE</div>
    <label class="search-label" for="nav-search">Find a week or section</label>
    <input id="nav-search" type="search" placeholder="Try requirements, exams…" autocomplete="off">
    <nav id="navigation">{''.join(nav)}</nav>
    <p id="no-results" hidden>No matching sections. Try a phase letter or “library”.</p>
    <div class="sidebar-footer"><strong>Learn → apply → retrieve</strong><span>Requirements, security and governance run through every week.</span></div>
  </aside>
  <main id="content" tabindex="-1">
    <section class="route-map" aria-label="Eight-week ADM learning route">
      <div class="route-caption"><span>THE ADM AS A LEARNING ROUTE</span><a href="#coverage">See syllabus coverage ↗</a></div>
      <div class="phase-track">{''.join(f'<a href="#week-{i}"><small>W{i}</small><strong>{phase}</strong></a>' for i, phase in enumerate(['Prelim.', 'A', 'B', 'C', 'D', 'E', 'F', 'G + H'], 1))}</div>
      <div class="requirements-thread"><span>↔</span> REQUIREMENTS MANAGEMENT · CONTINUOUS, ITERATIVE, CROSS-DOMAIN <span>↔</span></div>
    </section>
    <div class="study-toolbar"><div><a href="#calendar">My calendar</a><label for="program-progress">Daily sessions</label><progress id="program-progress" max="100" value="0"></progress><span id="progress-label">0 completed</span></div><div class="toolbar-actions"><button id="export-progress" type="button">Export progress</button><label class="file-button" for="import-progress">Import progress<input id="import-progress" type="file" accept="application/json,.json"></label><button id="print-page" type="button">Print this page</button></div></div>
    <p id="storage-status" class="storage-status" role="status">Progress stays in this browser when storage is available. Export a backup. Completion is not an exam score.</p>
    <noscript><p class="notice">JavaScript is disabled. Read the Markdown <a href="README.md">program home</a> and weekly files, or enable JavaScript for section navigation and saved progress.</p></noscript>
    {''.join(articles)}
    <footer class="page-footer">Independent personal study guide · TOGAF is a registered trademark of The Open Group.<br>Source review: 15 December 2026 · Bosch examples are comparisons; see evidence status.</footer>
  </main>
</div>
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "index.html").write_text(build())
    print(f"Built index.html from {len(PAGES)} Markdown pages.")
