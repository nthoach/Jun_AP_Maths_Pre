from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
DAILY_DIR = ROOT / "US_Grade7_8_Bilingual_2_Month_Daily"
PDF_DIR = DAILY_DIR / "Final_PDF"
TEX_DIR = DAILY_DIR / "Final_TeX"


PANDOC_COMMON = [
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
    "fontsize=10.5pt",
    "-V",
    "colorlinks=true",
    "-V",
    "linkcolor=blue",
    "-V",
    "urlcolor=blue",
]


def run(cmd: list[str]) -> None:
    completed = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    if completed.returncode != 0:
        sys.stderr.write("\nCommand failed:\n")
        sys.stderr.write(" ".join(cmd) + "\n\n")
        sys.stderr.write(completed.stdout)
        sys.stderr.write(completed.stderr)
        raise SystemExit(completed.returncode)


def compile_one(md: Path) -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEX_DIR.mkdir(parents=True, exist_ok=True)

    stem = md.stem
    tex_out = TEX_DIR / f"{stem}.tex"
    pdf_out = PDF_DIR / f"{stem}.pdf"

    run(["pandoc", str(md), "-o", str(tex_out), *PANDOC_COMMON])
    run([
        "pandoc",
        str(md),
        "-o",
        str(pdf_out),
        "--pdf-engine=xelatex",
        *PANDOC_COMMON,
    ])


def write_final_index(files: list[Path]) -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    TEX_DIR.mkdir(parents=True, exist_ok=True)

    rows = [
        "| Day | Source Markdown | Final PDF | TeX source |",
        "|---|---|---|---|",
    ]
    for md in files:
        label = md.stem.split("_", 2)[1]
        pdf = PDF_DIR / f"{md.stem}.pdf"
        tex = TEX_DIR / f"{md.stem}.tex"
        rows.append(
            f"| {label} | [{md.name}]({md.name}) | "
            f"[{pdf.name}](Final_PDF/{pdf.name}) | "
            f"[{tex.name}](Final_TeX/{tex.name}) |"
        )

    index = "\n".join([
        "# Final Daily Document Index (Mục lục tài liệu cuối cùng)",
        "",
        "Bảng này liên kết từng ngày học với bản Markdown nguồn, PDF cuối cùng để in/đọc, và TeX trung gian để chỉnh sửa nâng cao.",
        "",
        *rows,
        "",
    ])
    (DAILY_DIR / "00_Final_Document_Index.md").write_text(index, encoding="utf-8")


def main() -> None:
    files = sorted(DAILY_DIR.glob("Day_*.md"))
    if not files:
        raise SystemExit(f"No daily Markdown files found in {DAILY_DIR}")

    if "--index-only" in sys.argv:
        write_final_index(files)
        print(f"Wrote final document index to {DAILY_DIR / '00_Final_Document_Index.md'}", flush=True)
        return

    for index, md in enumerate(files, start=1):
        compile_one(md)
        print(f"[{index:02d}/{len(files):02d}] {md.name}", flush=True)

    write_final_index(files)
    print(f"Wrote {len(files)} PDFs to {PDF_DIR}", flush=True)
    print(f"Wrote {len(files)} TeX files to {TEX_DIR}", flush=True)


if __name__ == "__main__":
    main()
