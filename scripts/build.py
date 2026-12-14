"""把本仓主题目录打成 .oix 主题包。"""

from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def pack(source: Path, output: Path) -> Path:
    manifest = json.loads((source / "theme.json").read_text(encoding="utf-8"))
    name = str(manifest.get("name") or source.name)
    version = str(manifest.get("version") or "1.0.0")
    output.mkdir(parents=True, exist_ok=True)
    target = output / f"{name}.obox.{version}.oix"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.write(source / "theme.json", "theme.json")
        archive.write(source / "styles.qss", "styles.qss")
    return target


def main() -> int:
    target = pack(ROOT, DIST)
    print(f"[build] {target.name}（{target.stat().st_size} 字节）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
