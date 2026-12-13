#!/usr/bin/env python3
"""Bootstrap a KAU academic/lab report directory with cropped logos and LaTeX template."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path
import shutil

UNI_LOGOS_DIR = Path("/Users/fsociety/Desktop/Uni/UniLogos")
SKILL_ROOT = Path(__file__).resolve().parent.parent
BUNDLED_ASSETS_DIR = SKILL_ROOT / "assets"
TEMPLATE_PATH = SKILL_ROOT / "references" / "kau-report-template.tex"

LOGO_SPECS = [
    ("KAU_transparent.png", "KAU_cropped.png"),
    ("NucyLogo_transparent.png", "NucyLogo_cropped.png"),
]


def prepare_logo(src_raw: Path, fallback_cropped: Path, dest: Path) -> str:
    """Alpha-crop src_raw from UniLogos if accessible; otherwise copy bundled cropped asset."""
    try:
        if src_raw.is_file():
            from PIL import Image

            im = Image.open(src_raw).convert("RGBA")
            bbox = im.getbbox()
            if bbox:
                im = im.crop(bbox)
            im.save(dest)
            return f"cropped from {src_raw} ({im.size[0]}x{im.size[1]})"
    except (PermissionError, OSError, ImportError):
        pass

    if fallback_cropped.is_file():
        shutil.copy2(fallback_cropped, dest)
        return f"copied bundled cropped logo from {fallback_cropped.name}"

    raise FileNotFoundError(
        f"Could not access {src_raw} or fallback {fallback_cropped}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialize a KAU report workspace with cropped logos and LaTeX template."
    )
    parser.add_argument("--dir", default=".", help="Target report workspace directory")
    parser.add_argument("--slug", default="report", help="Base filename for <slug>.tex")
    parser.add_argument("--logos-only", action="store_true", help="Only create figures/ and cropped logos")
    parser.add_argument("--overwrite-tex", action="store_true", help="Overwrite <slug>.tex if it already exists")
    parser.add_argument("--university", default="King Abdulaziz University")
    parser.add_argument("--faculty", default="Faculty of Engineering")
    parser.add_argument("--department", default="Department of Nuclear Engineering")
    parser.add_argument("--course", default="Course Name (NE-XXX)")
    parser.add_argument("--title", default="Report Title")
    parser.add_argument("--pdf-title", default=None, help="Plain-text PDF metadata title (defaults to --title stripped of LaTeX)")
    parser.add_argument("--instructor", default="Instructor Name")
    parser.add_argument("--student", default="Omar Fatani")
    parser.add_argument("--student-id", default="2338450")
    parser.add_argument("--date", default=date.today().strftime("%-d %B %Y"))
    parser.add_argument("--with-hwlst", action="store_true", help="Also copy hwlst.sty for code listings")
    args = parser.parse_args()

    target_dir = Path(args.dir).resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "figures").mkdir(exist_ok=True)

    for raw_name, cropped_name in LOGO_SPECS:
        status = prepare_logo(
            UNI_LOGOS_DIR / raw_name,
            BUNDLED_ASSETS_DIR / cropped_name,
            target_dir / cropped_name,
        )
        print(f"[logo] {cropped_name}: {status}")

    if args.with_hwlst:
        hwlst_src = SKILL_ROOT / "references" / "hwlst.sty"
        shutil.copy2(hwlst_src, target_dir / "hwlst.sty")
        print(f"[style] copied hwlst.sty -> {target_dir / 'hwlst.sty'}")

    if args.logos_only:
        print(f"[ok] Prepared logos and figures/ in {target_dir}")
        return

    tex_path = target_dir / f"{args.slug}.tex"
    if tex_path.exists() and not args.overwrite_tex:
        print(f"[skip] {tex_path} already exists (pass --overwrite-tex to replace)")
        return

    pdf_title = args.pdf_title or args.title.replace("\\\\", " ").replace("\n", " ")
    content = TEMPLATE_PATH.read_text(encoding="utf-8")
    replacements = {
        "__SLUG__": args.slug,
        "__UNIVERSITY__": args.university,
        "__FACULTY__": args.faculty,
        "__DEPARTMENT__": args.department,
        "__COURSE__": args.course,
        "__TITLE__": args.title,
        "__PDF_TITLE__": pdf_title,
        "__INSTRUCTOR__": args.instructor,
        "__STUDENT__": args.student,
        "__STUDENT_ID__": args.student_id,
        "__DATE__": args.date,
    }
    for key, val in replacements.items():
        content = content.replace(key, val)

    tex_path.write_text(content, encoding="utf-8")
    print(f"[tex] Created {tex_path}")


if __name__ == "__main__":
    main()
