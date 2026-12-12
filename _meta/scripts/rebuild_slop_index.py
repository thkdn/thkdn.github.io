#!/usr/bin/env python3
"""Scan slop/*.html (excluding index.html) and refresh the hyperlink list in slop/index.html."""

from __future__ import annotations

import html
import re
from pathlib import Path

DESCRIPTIONS = {
    "country-values-3d-cube.html": (
        "Interactive 3D cube of 92 countries and personal value placements across 6 EVS/WVS dimensions, "
        "2D-to-3D occlusion reveal, PCA, and luminosity-audited palette."
    ),
}

START_MARK = "<!-- SLOP_ITEMS_START -->"
END_MARK = "<!-- SLOP_ITEMS_END -->"


def extract_title(path: Path) -> str:
    head = path.read_text(encoding="utf-8", errors="replace")[:4096]
    m = re.search(r"<title>(.*?)</title>", head, re.IGNORECASE | re.DOTALL)
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()
    return path.stem.replace("-", " ").title()


def rebuild(slop_dir: Path) -> int:
    index_path = slop_dir / "index.html"
    content = index_path.read_text(encoding="utf-8")
    if START_MARK not in content or END_MARK not in content:
        raise RuntimeError(f"Missing markers in {index_path}")

    files = sorted(p for p in slop_dir.glob("*.html") if p.name != "index.html")
    items = ['      <ul class="item-list">']
    for f in files:
        title = html.escape(extract_title(f))
        fname = html.escape(f.name)
        desc = DESCRIPTIONS.get(f.name)
        size_kb = max(1, round(f.stat().st_size / 1024))
        desc_html = (
            f'            <div class="item-desc">{html.escape(desc)}</div>\n'
            if desc
            else f'            <div class="item-desc">{size_kb} KB standalone HTML</div>\n'
        )
        items.append(
            "        <li>\n"
            f'          <a class="item-link" href="./{fname}">\n'
            '            <div class="item-head">\n'
            f'              <span class="item-title">{title}</span>\n'
            f'              <span class="item-file">{fname}</span>\n'
            "            </div>\n"
            f"{desc_html}"
            "          </a>\n"
            "        </li>"
        )
    items.append("      </ul>")
    block = f"{START_MARK}\n" + "\n".join(items) + f"\n      {END_MARK}"

    updated = re.sub(
        re.escape(START_MARK) + r"[\s\S]*?" + re.escape(END_MARK),
        block,
        content,
        count=1,
    )
    index_path.write_text(updated, encoding="utf-8")
    return len(files)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    n = rebuild(root / "slop")
    print(f"Updated slop/index.html with {n} entries.")
