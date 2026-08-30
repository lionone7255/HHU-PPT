#!/usr/bin/env python3
"""Generate a manifest of extracted image assets for the design-system preview.

Scans the repository ``assets/`` directory and writes ``preview/assets-manifest.json``.
The preview page reads this manifest to render its asset gallery. The manifest is a
generated artifact (git-ignored); regenerate it any time the asset set changes.
"""
from __future__ import annotations

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
OUTPUT = REPO_ROOT / "preview" / "assets-manifest.json"

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}


def collect_assets() -> list[dict]:
    if not ASSETS_DIR.is_dir():
        return []
    items: list[dict] = []
    for path in sorted(ASSETS_DIR.iterdir()):
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES:
            items.append(
                {
                    "file": path.name,
                    "size_kb": round(path.stat().st_size / 1024, 1),
                }
            )
    return items


def main() -> None:
    assets = collect_assets()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    payload = {"count": len(assets), "assets": assets}
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(REPO_ROOT)} with {len(assets)} assets.")


if __name__ == "__main__":
    main()
