"""Download explicit public PDF references and record provenance (no dependencies)."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "resources"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify stored copies without network access")
    mode.add_argument("--ensure", action="store_true", help="Download missing copies, verifying all copies against recorded checksums")
    args = parser.parse_args()
    manifest_path = RESOURCES / "internet-sources.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for item in manifest["files"]:
        target = (RESOURCES / item["path"]).resolve()
        if not target.is_relative_to(RESOURCES.resolve()) or target.suffix != ".pdf":
            raise SystemExit(f"Invalid resource path: {item['path']}")
        verify = args.check or args.ensure
        if verify and not item.get("sha256"):
            raise SystemExit(f"Missing SHA-256 provenance for {item['path']}. Run without flags to refresh the manifest deliberately.")
        if verify and target.is_file():
            data = target.read_bytes()
            if not data.startswith(b"%PDF-") or hashlib.sha256(data).hexdigest() != item.get("sha256"):
                raise SystemExit(f"Resource checksum/format mismatch: {item['path']}. Restore the recorded copy or refresh it deliberately.")
            action = "Verified"
        elif args.check:
            raise SystemExit(f"Missing resource: {item['path']}. Include the file in Git or run python3 scripts/download_resources.py --ensure to restore it.")
        else:
            request = Request(item["url"], headers={"User-Agent": "TOGAF-study-guide/1.0"})
            try:
                with urlopen(request, timeout=60) as response:
                    data = response.read()
                    final_url = response.url
            except (URLError, TimeoutError) as error:
                raise SystemExit(f"Could not download {item['path']} from {item['url']}: {error}") from error
            if not data.startswith(b"%PDF-"):
                raise SystemExit(f"Expected a PDF, received another format: {item['url']}")
            if args.ensure and hashlib.sha256(data).hexdigest() != item["sha256"]:
                raise SystemExit(f"Publisher copy has changed: {item['path']}. Download was not saved. Review and refresh the manifest deliberately.")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            action = "Restored" if args.ensure else "Downloaded"
            if not args.ensure:
                item.update({"resolved_url": final_url, "downloaded_at": datetime.now(timezone.utc).isoformat(),
                             "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
                manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"{action}: {item['path']} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
