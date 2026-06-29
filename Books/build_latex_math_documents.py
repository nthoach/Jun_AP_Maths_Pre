from pathlib import Path
import argparse
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
DAILY_DIR = ROOT / "US_Grade7_8_Bilingual_2_Month_Daily"
LATEX_SOURCE_DIR = DAILY_DIR / "LaTeX_Source"
DAILY_TEX_DIR = LATEX_SOURCE_DIR / "Daily"
BOOK_TEX_DIR = LATEX_SOURCE_DIR / "Book"
BUILD_DIR = DAILY_DIR / "LaTeX_Build"
DAILY_BUILD_DIR = BUILD_DIR / "Daily"
BOOK_BUILD_DIR = BUILD_DIR / "Book"
FINAL_PDF_DIR = DAILY_DIR / "Final_PDF"

BOOK_STEM = "US_Grade7_8_Bilingual_60_Day_Book"
BOOK_TITLE = "US Grade 7-8 Advanced Math: 60-Day Bilingual Self-Study Book"
BOOK_SUBTITLE = "Toán nâng cao lớp 7-8 theo chương trình Mỹ - song ngữ Anh-Việt"
AUTHOR_DISPLAY = "Nguyễn Thế Hoạch (nthoach@gmail.com)"
BUILD_GUIDE = LATEX_SOURCE_DIR / "README_Build.md"


PANDOC_BASE = [
    "--standalone",
    "--from",
    "markdown+tex_math_dollars+raw_tex",
    "--metadata",
    "lang=vi-VN",
    "-V",
    "mainfont=DejaVu Serif",
    "-V",
    "sansfont=DejaVu Sans",
    "-V",
    "monofont=DejaVu Sans Mono",
    "-V",
    "geometry:margin=0.75in",
    "-V",
    "papersize=a4",
    "-V",
    "colorlinks=true",
    "-V",
    "linkcolor=blue",
    "-V",
    "urlcolor=blue",
]


def run(cmd: list[str], cwd: Path = ROOT) -> subprocess.CompletedProcess:
    completed = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if completed.returncode != 0:
        sys.stderr.write("\nCommand failed:\n")
        sys.stderr.write(" ".join(cmd) + "\n\n")
        sys.stderr.write(completed.stdout)
        sys.stderr.write(completed.stderr)
        raise SystemExit(completed.returncode)
    return completed


def daily_markdown_files() -> list[Path]:
    files = sorted(DAILY_DIR.glob("Day_*.md"))
    if len(files) != 60:
        raise SystemExit(f"Expected 60 daily Markdown files, found {len(files)} in {DAILY_DIR}")
    return files


def ensure_dirs() -> None:
    for path in [DAILY_TEX_DIR, BOOK_TEX_DIR, DAILY_BUILD_DIR, BOOK_BUILD_DIR, FINAL_PDF_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def pandoc_to_tex(inputs: list[Path], output: Path, *, book: bool) -> None:
    cmd = ["pandoc", *[str(path) for path in inputs], "-o", str(output), *PANDOC_BASE]
    if book:
        cmd.extend([
            "--toc",
            "--toc-depth=1",
            "--top-level-division=chapter",
            "--metadata",
            f"title={BOOK_TITLE}",
            "--metadata",
            f"subtitle={BOOK_SUBTITLE}",
            "--metadata",
            f"author={AUTHOR_DISPLAY}",
            "--metadata",
            "date=2026-06-29",
            "-V",
            "documentclass=book",
            "-V",
            "fontsize=10pt",
        ])
    else:
        cmd.extend(["-V", "fontsize=10.5pt"])
    run(cmd)


def generate_daily_tex(files: list[Path]) -> list[Path]:
    tex_files: list[Path] = []
    for index, md in enumerate(files, start=1):
        tex = DAILY_TEX_DIR / f"{md.stem}.tex"
        pandoc_to_tex([md], tex, book=False)
        tex_files.append(tex)
        print(f"[source daily {index:02d}/60] {tex.name}", flush=True)
    return tex_files


def generate_book_tex(files: list[Path]) -> Path:
    book_tex = BOOK_TEX_DIR / f"{BOOK_STEM}.tex"
    pandoc_to_tex(files, book_tex, book=True)
    print(f"[source book] {book_tex.name}", flush=True)
    return book_tex


def compile_tex(tex: Path, build_dir: Path, final_pdf: Path) -> None:
    build_dir.mkdir(parents=True, exist_ok=True)
    final_pdf.parent.mkdir(parents=True, exist_ok=True)
    run([
        "latexmk",
        "-xelatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-outdir={build_dir}",
        str(tex),
    ])
    built_pdf = build_dir / f"{tex.stem}.pdf"
    if not built_pdf.exists() or built_pdf.stat().st_size == 0:
        raise SystemExit(f"Expected built PDF not found: {built_pdf}")
    shutil.copy2(built_pdf, final_pdf)


def compile_daily_tex(tex_files: list[Path]) -> None:
    for index, tex in enumerate(tex_files, start=1):
        final_pdf = FINAL_PDF_DIR / f"{tex.stem}.pdf"
        compile_tex(tex, DAILY_BUILD_DIR / tex.stem, final_pdf)
        print(f"[pdf daily {index:02d}/60] {final_pdf.name}", flush=True)


def compile_book_tex(book_tex: Path) -> Path:
    final_pdf = FINAL_PDF_DIR / f"{BOOK_STEM}.pdf"
    compile_tex(book_tex, BOOK_BUILD_DIR, final_pdf)
    print(f"[pdf book] {final_pdf.name}", flush=True)
    return final_pdf


def write_build_guide() -> None:
    guide = f"""# LaTeX Build Guide

Đây là thư mục nguồn LaTeX cuối cùng cho bộ tài liệu toán 60 ngày.

## Cấu trúc

- `Daily/`: 60 file `.tex` độc lập, mỗi file là một ngày học.
- `Book/{BOOK_STEM}.tex`: file LaTeX gộp thành một cuốn sách 60 ngày.
- `../Final_PDF/`: PDF cuối cùng cho từng ngày và PDF gộp.
- `../LaTeX_Build/`: file phụ trợ khi chạy `latexmk`.
- Tác giả: {AUTHOR_DISPLAY}.

## Lệnh biên dịch

Chạy từ thư mục dự án:

```bash
python3 Books/build_latex_math_documents.py --daily
python3 Books/build_latex_math_documents.py --book
python3 Books/build_latex_math_documents.py --all
```

## Ghi chú

- PDF được biên dịch từ file `.tex` bằng `latexmk -xelatex`.
- Nội dung dùng font DejaVu để hỗ trợ tiếng Việt.
- Nếu chỉnh nội dung trong LaTeX source, chạy lại lệnh `--daily` hoặc `--book` tương ứng.
"""
    BUILD_GUIDE.write_text(guide, encoding="utf-8")


def write_latex_index(files: list[Path], book_pdf: Path | None = None) -> None:
    rows = [
        "| Day | LaTeX source | Daily PDF |",
        "|---|---|---|",
    ]
    for md in files:
        day = md.stem.split("_", 2)[1]
        tex = DAILY_TEX_DIR / f"{md.stem}.tex"
        pdf = FINAL_PDF_DIR / f"{md.stem}.pdf"
        rows.append(f"| {day} | [Daily/{tex.name}](Daily/{tex.name}) | [../Final_PDF/{pdf.name}](../Final_PDF/{pdf.name}) |")

    book_pdf = book_pdf or FINAL_PDF_DIR / f"{BOOK_STEM}.pdf"
    index = "\n".join([
        "# LaTeX Source Index",
        "",
        "Mục lục nguồn LaTeX và PDF cuối cùng.",
        "",
        f"- Book LaTeX: [Book/{BOOK_STEM}.tex](Book/{BOOK_STEM}.tex)",
        f"- Book PDF: [../Final_PDF/{BOOK_STEM}.pdf](../Final_PDF/{BOOK_STEM}.pdf)",
        "",
        *rows,
        "",
    ])
    (LATEX_SOURCE_DIR / "00_LaTeX_Source_Index.md").write_text(index, encoding="utf-8")


def write_final_document_index(files: list[Path]) -> None:
    rows = [
        "| Day | LaTeX source | Final daily PDF |",
        "|---|---|---|",
    ]
    for md in files:
        day = md.stem.split("_", 2)[1]
        tex = LATEX_SOURCE_DIR / "Daily" / f"{md.stem}.tex"
        pdf = FINAL_PDF_DIR / f"{md.stem}.pdf"
        rows.append(
            f"| {day} | [LaTeX_Source/Daily/{tex.name}](LaTeX_Source/Daily/{tex.name}) | "
            f"[Final_PDF/{pdf.name}](Final_PDF/{pdf.name}) |"
        )

    index = "\n".join([
        "# Final PDF and LaTeX Index (Mục lục PDF cuối và nguồn LaTeX)",
        "",
        "Nguồn chính của bộ tài liệu là các file LaTeX trong `LaTeX_Source`. PDF cuối cùng nằm trong `Final_PDF`.",
        "",
        "## Combined Book (Sách gộp 60 ngày)",
        "",
        f"- LaTeX source: [LaTeX_Source/Book/{BOOK_STEM}.tex](LaTeX_Source/Book/{BOOK_STEM}.tex)",
        f"- Final PDF: [Final_PDF/{BOOK_STEM}.pdf](Final_PDF/{BOOK_STEM}.pdf)",
        "",
        "## Build Options (Tùy chọn biên dịch)",
        "",
        "```bash",
        "python3 Books/build_latex_math_documents.py --daily",
        "python3 Books/build_latex_math_documents.py --book",
        "python3 Books/build_latex_math_documents.py --all",
        "```",
        "",
        "## Daily Files (Từng ngày)",
        "",
        *rows,
        "",
    ])
    (DAILY_DIR / "00_Final_Document_Index.md").write_text(index, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate LaTeX sources and compile final PDFs.")
    parser.add_argument("--daily", action="store_true", help="Generate LaTeX source and compile 60 daily PDFs.")
    parser.add_argument("--book", action="store_true", help="Generate LaTeX source and compile one combined 60-day book PDF.")
    parser.add_argument("--all", action="store_true", help="Generate all LaTeX sources and compile daily + book PDFs.")
    parser.add_argument("--source-only", action="store_true", help="Generate LaTeX sources without compiling PDFs.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not any([args.daily, args.book, args.all, args.source_only]):
        args.all = True

    ensure_dirs()
    files = daily_markdown_files()
    want_daily = args.daily or args.all
    want_book = args.book or args.all
    want_sources_only = args.source_only

    daily_tex: list[Path] = []
    book_tex: Path | None = None
    book_pdf: Path | None = None

    if want_daily or want_sources_only:
        daily_tex = generate_daily_tex(files)
    if want_book or want_sources_only:
        book_tex = generate_book_tex(files)

    write_build_guide()

    if not want_sources_only:
        if want_daily:
            if not daily_tex:
                daily_tex = sorted(DAILY_TEX_DIR.glob("Day_*.tex"))
            compile_daily_tex(daily_tex)
        if want_book:
            if book_tex is None:
                book_tex = BOOK_TEX_DIR / f"{BOOK_STEM}.tex"
            book_pdf = compile_book_tex(book_tex)

    write_latex_index(files, book_pdf)
    write_final_document_index(files)
    print(f"LaTeX source: {LATEX_SOURCE_DIR}", flush=True)
    print(f"Final PDFs: {FINAL_PDF_DIR}", flush=True)


if __name__ == "__main__":
    main()
