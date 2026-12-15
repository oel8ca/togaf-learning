"""Validate the deployment artifact, including relative links under a project subpath."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from build_guide import ROOT
from build_resource_catalog import build as build_catalog


class Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.urls: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attributes: list[tuple[str, str | None]]) -> None:
        attrs = dict(attributes)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        self.urls.extend(attrs[key] for key in ("href", "src") if attrs.get(key))


def main() -> None:
    site = ROOT / "_site"
    errors = []
    count = 0
    if not (site / ".nojekyll").is_file():
        errors.append("Missing .nojekyll marker")
    if (ROOT / "RESOURCE_FILES.md").read_text(encoding="utf-8") != build_catalog():
        errors.append("Resource catalog is stale")
    for document in site.rglob("*.html"):
        links = Links()
        links.feed(document.read_text(encoding="utf-8"))
        for url in links.urls:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                continue
            count += 1
            if parts.path.startswith("/"):
                errors.append(f"{document}: root-relative URL breaks project Pages: {url}")
            target = (document.parent / unquote(parts.path)).resolve() if parts.path else document
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file() or not target.is_relative_to(site.resolve()):
                errors.append(f"{document.relative_to(site)}: missing/outside artifact link {url}")
            if not parts.path and parts.fragment and parts.fragment not in links.ids:
                errors.append(f"{document}: missing fragment {url}")
    for source in (ROOT / "resources").rglob("*"):
        if source.is_file() and source.suffix.lower() in {".pdf", ".docx", ".json"}:
            deployed = site / source.relative_to(ROOT)
            if not deployed.is_file() or source.read_bytes() != deployed.read_bytes():
                errors.append(f"Resource missing or different: {source.relative_to(ROOT)}")
    unexpected = [path for path in site.rglob("*") if path.is_symlink() or path.name in {".git", ".github", "scripts", ".DS_Store"}]
    if unexpected:
        errors.append(f"Unexpected deployment paths: {unexpected}")
    if not list(site.rglob("*.html")):
        errors.append("No built HTML pages found")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: Pages artifact, {count} local HTML links, project-relative paths, resource copies, and generated catalog.")


if __name__ == "__main__":
    main()
