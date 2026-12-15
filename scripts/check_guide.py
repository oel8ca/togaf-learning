"""Check meaningful content invariants, local links, and the generated offline guide."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from build_guide import DAILY_TASK_IDS, PAGES, ROOT, build


class GuideParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.links: list[str] = []
        self.tasks: list[str] = []
        self.daily_tasks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        for attribute in ("href", "src"):
            if values.get(attribute):
                self.links.append(values[attribute])
        if values.get("data-task"):
            self.tasks.append(values["data-task"])
        if values.get("data-study-day"):
            self.daily_tasks.append(values["data-task"])


def check() -> None:
    errors: list[str] = []
    text = (ROOT / "index.html").read_text()
    parser = GuideParser()
    parser.feed(text)
    if text != build():
        errors.append("index.html is stale; run python3 scripts/build_guide.py")
    if len(parser.ids) != len(set(parser.ids)):
        errors.append("Duplicate HTML IDs")
    if len(parser.tasks) != len(set(parser.tasks)):
        errors.append("Duplicate task IDs")
    links: list[tuple[str, str]] = [("index.html", url) for url in parser.links]
    for name, route, _, _ in PAGES:
        source = (ROOT / name).read_text()
        links.extend((name, match[1]) for match in re.finditer(r"\]\(([^)]+)\)", source))
        if route.startswith("week-"):
            for required in ("Daily sessions", "Foundation checkpoint", "Practitioner checkpoint", "Foundation retrieval prompts", "<!-- legacy-notes -->"):
                if required not in source:
                    errors.append(f"{name}: missing {required}")
            daily = source.split("### Daily sessions", 1)[1].split("<!-- legacy-notes -->", 1)[0]
            for day in range(1, 8):
                if f"Day {day}" not in daily:
                    errors.append(f"{name}: missing Day {day}")
            for lesson in re.findall(r"^- \[[ xX]\] \*\*Day .+$", source, re.MULTILINE):
                if " **Open:** " not in lesson or "](" not in lesson.partition(" **Open:** ")[2]:
                    errors.append(f"{name}: daily task is missing direct references")
    # Page counts were inspected from the supplied PDFs during the source review.
    page_limits = {
        "TOGAF-EA-BoK-Set-Distr1.pdf": 550,
        "TOGAF-EA-BoK-Set-Distr2.pdf": 502,
        "LS-2025-SB.pdf": 102,
    }
    for origin, url in links:
        parts = urlsplit(url)
        if parts.scheme or parts.netloc:
            continue
        if parts.path:
            target = ROOT / unquote(parts.path)
            if not target.exists():
                errors.append(f"{origin}: missing local link {url}")
            if parts.fragment.startswith("page=") and target.name in page_limits:
                page = int(parts.fragment.split("=", 1)[1])
                if not 1 <= page <= page_limits[target.name]:
                    errors.append(f"{origin}: out-of-bounds PDF page {url}")
        elif origin == "index.html" and parts.fragment not in parser.ids:
            errors.append(f"Broken interface route: {url}")
    coverage = (ROOT / "COVERAGE_MATRIX.md").read_text()
    for unit in [*(f"F{i}" for i in range(1, 8)), *(f"P{i}" for i in range(1, 9))]:
        if unit not in coverage:
            errors.append(f"Coverage matrix missing {unit}")
    if len(parser.tasks) < 100:
        errors.append("Unexpectedly few rendered study checkboxes")
    if len(parser.daily_tasks) != 56 or len(set(parser.daily_tasks)) != 56:
        errors.append("Calendar must contain exactly 56 unique daily sessions")
    expected_daily_ids = {f"{week}-{digest}-1" for week, digests in DAILY_TASK_IDS.items() for digest in digests}
    if set(parser.daily_tasks) != expected_daily_ids:
        errors.append("Daily task IDs changed; existing browser progress would be lost")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(PAGES)} source pages, {len(links)} local/external references inspected, "
          f"{len(parser.tasks)} task IDs, eight daily routes, coverage markers, PDF bounds, and fresh generated HTML.")


if __name__ == "__main__":
    check()
