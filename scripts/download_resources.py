"""Download explicit public PDF references and record provenance (no dependencies)."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "resources"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify stored copies without network access")
    args = parser.parse_args()
    manifest_path = RESOURCES / "internet-sources.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for item in manifest["files"]:
        target = (RESOURCES / item["path"]).resolve()
        if not target.is_relative_to(RESOURCES.resolve()) or target.suffix != ".pdf":
            raise SystemExit(f"Invalid resource path: {item['path']}")
        if args.check:
            data = target.read_bytes()
            if not data.startswith(b"%PDF-") or hashlib.sha256(data).hexdigest() != item.get("sha256"):
                raise SystemExit(f"Resource is missing provenance or has changed: {target}")
        else:
            request = Request(item["url"], headers={"User-Agent": "TOGAF-study-guide/1.0"})
            with urlopen(request, timeout=60) as response:
                data = response.read()
                final_url = response.url
            if not data.startswith(b"%PDF-"):
                raise SystemExit(f"Expected a PDF, received another format: {item['url']}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            item.update({"resolved_url": final_url, "downloaded_at": datetime.now(timezone.utc).isoformat(),
                         "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"{'Verified' if args.check else 'Downloaded'}: {item['path']} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
