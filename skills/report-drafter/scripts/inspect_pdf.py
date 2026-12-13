#!/usr/bin/env python3
"""Audit a compiled LaTeX report (.log + .pdf) and render page PNGs for visual inspection."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import subprocess
import sys


def audit_log(log_path: Path) -> list[str]:
    issues: list[str] = []
    if not log_path.is_file():
        return [f"WARN: Log file not found at {log_path}"]

    text = log_path.read_text(encoding="utf-8", errors="replace")
    for line in text.splitlines():
        if line.startswith("! "):
            issues.append(f"ERROR: {line}")
        elif "LaTeX Warning: Reference" in line and "undefined" in line:
            issues.append(f"UNDEFINED_REF: {line.strip()}")
        elif "LaTeX Warning: Citation" in line and "undefined" in line:
            issues.append(f"UNDEFINED_CITE: {line.strip()}")
        elif "multiply-defined labels" in line:
            issues.append(f"DUPLICATE_LABEL: {line.strip()}")
        elif line.startswith("Overfull \\hbox") or line.startswith("Overfull \\vbox"):
            m = re.search(r"\(([0-9.]+)pt too (?:wide|high)\)", line)
            if not m or float(m.group(1)) >= 2.0:
                issues.append(f"OVERFULL: {line.strip()}")
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit LaTeX compilation log and render PDF pages to PNGs."
    )
    parser.add_argument("pdf", help="Path to compiled .pdf (or .tex)")
    parser.add_argument("--out-dir", default="/tmp/report-preview", help="Directory to write rendered page PNGs")
    parser.add_argument("--dpi", type=int, default=150, help="Render DPI for pdftoppm (default: 150)")
    args = parser.parse_args()

    target = Path(args.pdf).resolve()
    pdf_path = target.with_suffix(".pdf")
    log_path = target.with_suffix(".log")

    if not pdf_path.is_file():
        print(f"ERROR: Compiled PDF not found at {pdf_path}", file=sys.stderr)
        sys.exit(1)

    print(f"=== PDF Info: {pdf_path.name} ===")
    info = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True)
    if info.returncode == 0:
        for line in info.stdout.splitlines():
            if line.startswith(("Title:", "Pages:", "Page size:")):
                print(f"  {line}")

    print(f"\n=== LaTeX Log Audit: {log_path.name} ===")
    issues = audit_log(log_path)
    if not issues:
        print("  CLEAN: 0 errors, 0 undefined refs/citations, 0 overfull boxes >= 2pt")
    else:
        for item in issues:
            print(f"  {item}")

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    for old_png in out_dir.glob("page-*.png"):
        old_png.unlink()

    prefix = out_dir / "page"
    render = subprocess.run(
        ["pdftoppm", "-png", "-r", str(args.dpi), str(pdf_path), str(prefix)],
        capture_output=True,
        text=True,
    )
    if render.returncode != 0:
        print(f"ERROR running pdftoppm: {render.stderr}", file=sys.stderr)
        sys.exit(1)

    pages = sorted(out_dir.glob("page-*.png"))
    print(f"\n=== Rendered {len(pages)} Page PNG(s) in {out_dir} ===")
    for p in pages:
        print(f"  {p}")

    if any(i.startswith(("ERROR:", "UNDEFINED_REF:", "UNDEFINED_CITE:", "DUPLICATE_LABEL:")) for i in issues):
        sys.exit(2)


if __name__ == "__main__":
    main()
