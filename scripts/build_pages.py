"""Build a self-contained GitHub Pages artifact, with working resource folder indexes."""

from __future__ import annotations

import argparse
import html
from pathlib import Path
import shutil
from urllib.parse import quote

from build_guide import PAGES, ROOT, build
from build_resource_catalog import build as build_catalog


def resource_index(directory: Path, output: Path) -> str:
    heading = "Resources / " + directory.relative_to(output / "resources").as_posix()
    entries = []
    for child in sorted(directory.iterdir(), key=lambda path: (path.is_file(), path.name.lower())):
        href = quote(child.name) + ("/" if child.is_dir() else "")
        if child.name != "index.html":
            entries.append(f'<li><a href="{href}">{html.escape(child.name)}{"/" if child.is_dir() else ""}</a></li>')
    depth = len(directory.relative_to(output).parts)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(heading)}</title><link rel="stylesheet" href="{'../' * depth}guide.css"></head>
<body><main><article class="document"><h1>{html.escape(heading)}</h1>
<p><a href="{'../' * depth}index.html#files">All resource files</a> · <a href="../">Parent folder</a></p>
<ul>{''.join(entries)}</ul></article></main></body></html>'''


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    output = args.output.resolve()
    # Never recursively replace arbitrary user directories.
    if output != ROOT / "_site":
        raise SystemExit("The deployment output must be the project's _site directory.")
    if output.is_symlink():
        raise SystemExit("Refusing a symlinked output directory.")
    if output.exists():
        shutil.rmtree(output)
    output.mkdir()
    (ROOT / "RESOURCE_FILES.md").write_text(build_catalog(), encoding="utf-8")
    site = build()
    (ROOT / "index.html").write_text(site, encoding="utf-8")
    (output / "index.html").write_text(site, encoding="utf-8")
    for name in ["guide.css", "guide.js", *[page[0] for page in PAGES]]:
        shutil.copy2(ROOT / name, output / name)
    for image in ROOT.glob("*.png"):
        shutil.copy2(image, output / image.name)
    shutil.copytree(ROOT / "resources", output / "resources", ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"))
    directories = [output / "resources", *[path for path in (output / "resources").rglob("*") if path.is_dir()]]
    for directory in directories:
        (directory / "index.html").write_text(resource_index(directory, output), encoding="utf-8")
    (output / ".nojekyll").touch()
    print(f"Built {output.relative_to(ROOT)}: guide, sources, images, resources and {len(directories)} resource-folder indexes.")


if __name__ == "__main__":
    main()
