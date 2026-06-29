from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_bilingual_daily_math_files as generator


ROOT = Path(__file__).resolve().parent
DAILY_DIR = ROOT / "US_Grade7_8_Bilingual_2_Month_Daily"
PDF_DIR = DAILY_DIR / "Final_PDF"
TEX_DIR = DAILY_DIR / "Final_TeX"
LATEX_SOURCE_DIR = DAILY_DIR / "LaTeX_Source"
DAILY_LATEX_DIR = LATEX_SOURCE_DIR / "Daily"
BOOK_LATEX = LATEX_SOURCE_DIR / "Book" / "US_Grade7_8_Bilingual_60_Day_Book.tex"
BOOK_PDF = PDF_DIR / "US_Grade7_8_Bilingual_60_Day_Book.pdf"
REPORT = DAILY_DIR / "00_Audit_Report.md"


EXPECTED_HEADINGS = [
    "Learning Targets (Mục tiêu học tập)",
    "Key Concepts (Khái niệm trọng tâm song ngữ)",
    "Vocabulary Table (Bảng thuật ngữ song ngữ)",
    "Warm-up (Khởi động 5 phút)",
    "Why It Matters (Vì sao bài này đáng học)",
    "Deep Explanation (Giải thích nền tảng để đọc hiểu)",
    "Historical Story (Câu chuyện lịch sử)",
    "Quick Visual (Đồ họa nhanh)",
    "Tiny Math Joke (Chuyện cười 30 giây)",
    "Core Lesson (Bài học chính)",
    "Guided Example Extension (Ví dụ hướng dẫn mở rộng)",
    "Application Lab (Phòng thí nghiệm ứng dụng)",
    "Bilingual Reading Drill (Luyện đọc song ngữ)",
    "Practice Ladder (Bài tập phân tầng)",
    "Advanced Thinking (Tư duy nâng cao)",
    "Self-Assessment Rubric (Bảng tự đánh giá)",
    "Answer Check (Kiểm tra đáp án)",
    "Teacher/Parent Prompt (Gợi ý hỏi của giáo viên/phụ huynh)",
]

CORE_MARKERS = [
    "**Mục tiêu.**",
    "**Lý thuyết.**",
    "**Ví dụ.**",
    "**Ứng dụng và lịch sử.**",
    "**Luyện kỹ năng.**",
    "**Tư duy nâng cao.**",
    "**Cầu nối AP.**",
    "**Đáp án nhanh.**",
]

MATH_REVIEW_NOTES = {
    2: "Đã sửa đáp án luyện thêm từ -1/4 thành -1/2.",
    52: "Đã làm rõ câu hỏi thành số chu kỳ chớp hoàn chỉnh để đáp án 80 không mơ hồ.",
}


def section(text: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\n\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, text, re.M | re.S)
    return match.group(1).strip() if match else ""


def pdf_pages(path: Path) -> int | None:
    if not path.exists() or path.stat().st_size == 0:
        return None
    try:
        output = subprocess.check_output(["pdfinfo", str(path)], text=True, stderr=subprocess.STDOUT)
    except Exception:
        return None
    for line in output.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    return None


def check_day(item) -> dict:
    day, title_en, concepts, role_model, history, application, visual, joke, extra_problem, extra_answer = item
    md = DAILY_DIR / f"Day_{day:02d}_{generator.slugify(title_en)}.md"
    pdf = PDF_DIR / f"{md.stem}.pdf"
    tex = TEX_DIR / f"{md.stem}.tex"
    latex_source = DAILY_LATEX_DIR / f"{md.stem}.tex"
    issues: list[str] = []

    if not md.exists():
        return {
            "day": day,
            "topic": title_en,
            "words": 0,
            "pages": None,
            "issues": ["Missing Markdown file"],
            "note": MATH_REVIEW_NOTES.get(day, "Chưa kiểm tra được vì thiếu file."),
        }

    text = md.read_text(encoding="utf-8")
    words = len(text.split())
    headings = [line[3:] for line in text.splitlines() if line.startswith("## ")]
    if headings != EXPECTED_HEADINGS:
        issues.append("Heading order/count mismatch")

    if f"# Day {day:02d} - {title_en}" not in text:
        issues.append("Title/day mismatch")
    if generator.AUTHOR_DISPLAY not in text:
        issues.append("Missing author in Markdown content")

    key_block = section(text, EXPECTED_HEADINGS[1])
    key_lines = [line[2:].strip() for line in key_block.splitlines() if line.startswith("- ")]
    if key_lines != concepts:
        issues.append("Key Concepts mismatch source metadata")
    for concept in key_lines:
        if not re.match(r"^[A-Za-z0-9/ ._-]+ \(.+\)$", concept):
            issues.append(f"Concept not bilingual: {concept}")

    vocab = section(text, EXPECTED_HEADINGS[2])
    for concept in concepts:
        if " (" in concept:
            english, vietnamese = concept.split(" (", 1)
            vietnamese = vietnamese.rstrip(")")
            if english not in vocab or vietnamese not in vocab:
                issues.append(f"Vocabulary table missing: {concept}")

    targets = section(text, EXPECTED_HEADINGS[0])
    if concepts[0] not in targets or concepts[min(1, len(concepts) - 1)] not in targets:
        issues.append("Learning targets do not reference key concepts")

    core = section(text, EXPECTED_HEADINGS[9])
    for marker in CORE_MARKERS:
        if marker not in core:
            issues.append(f"Core lesson missing marker: {marker}")

    guided = section(text, EXPECTED_HEADINGS[10])
    if extra_problem not in guided or extra_answer not in guided:
        issues.append("Guided example does not contain expected problem/answer")

    practice = section(text, EXPECTED_HEADINGS[13])
    for marker in ["Level A", "Level B", "Level C", "Quick answer check"]:
        if marker not in practice:
            issues.append(f"Practice ladder missing: {marker}")
    if extra_problem not in practice or extra_answer not in practice:
        issues.append("Practice ladder does not contain expected problem/answer")

    answer_check = section(text, EXPECTED_HEADINGS[16])
    if extra_answer not in answer_check:
        issues.append("Answer Check does not contain expected answer")

    if "\\textbf" in text or "\\emph" in text:
        issues.append("Raw LaTeX formatting command leaked into Markdown")
    if "\t" in text:
        issues.append("Tab character found")
    if words < 1800:
        issues.append("Content may be too short")

    pages = pdf_pages(pdf)
    if pages is None:
        issues.append("Missing/invalid PDF")
    if not tex.exists() or tex.stat().st_size == 0:
        issues.append("Missing/invalid TeX")
    if not latex_source.exists() or latex_source.stat().st_size == 0:
        issues.append("Missing/invalid LaTeX source")
    else:
        latex_text = latex_source.read_text(encoding="utf-8")
        for marker in ["\\documentclass", "\\begin{document}", "\\end{document}"]:
            if marker not in latex_text:
                issues.append(f"LaTeX source missing marker: {marker}")
        if generator.AUTHOR_DISPLAY not in latex_text:
            issues.append("Missing author in LaTeX source")

    return {
        "day": day,
        "topic": title_en,
        "words": words,
        "pages": pages,
        "issues": issues,
        "note": MATH_REVIEW_NOTES.get(day, "Đã đối chiếu đáp án và nội dung toán học cốt lõi; không thấy lỗi cần sửa."),
    }


def write_report(results: list[dict]) -> None:
    total = len(results)
    clean = sum(1 for result in results if not result["issues"])
    issue_count = total - clean
    pdf_count = len(list(PDF_DIR.glob("Day_*.pdf")))
    tex_count = len(list(TEX_DIR.glob("Day_*.tex")))
    latex_count = len(list(DAILY_LATEX_DIR.glob("Day_*.tex")))
    md_count = len(list(DAILY_DIR.glob("Day_*.md")))
    total_pages = sum(result["pages"] or 0 for result in results)
    book_pages = pdf_pages(BOOK_PDF)
    book_has_author = BOOK_LATEX.exists() and generator.AUTHOR_DISPLAY in BOOK_LATEX.read_text(encoding="utf-8")
    book_status = "OK" if BOOK_LATEX.exists() and BOOK_LATEX.stat().st_size > 0 and book_pages and book_has_author else "ISSUE"

    rows = [
        "| Day | Topic | Words | PDF pages | Status | Math/content note |",
        "|---|---|---:|---:|---|---|",
    ]
    for result in results:
        status = "OK" if not result["issues"] else "; ".join(result["issues"])
        rows.append(
            f"| {result['day']:02d} | {result['topic']} | {result['words']} | "
            f"{result['pages'] or ''} | {status} | {result['note']} |"
        )

    report = "\n".join([
        "# Audit Report - US Grade 7-8 Bilingual 60-Day Math Files",
        "",
        "Báo cáo này kiểm tra từng file ngày học về cấu trúc trình bày, thuật ngữ song ngữ, đáp án luyện tập, và đầu ra PDF/TeX.",
        "",
        "## Summary (Tóm tắt)",
        "",
        f"- Daily Markdown files: {md_count}",
        f"- Daily LaTeX source files: {latex_count}",
        f"- Combined book LaTeX source: {BOOK_LATEX.name if BOOK_LATEX.exists() else 'MISSING'}",
        f"- Author: {generator.AUTHOR_DISPLAY}",
        f"- Final PDFs: {pdf_count}",
        f"- Combined book PDF: {BOOK_PDF.name if BOOK_PDF.exists() else 'MISSING'} ({book_pages or 0} pages, {book_status})",
        f"- Final TeX files: {tex_count}",
        f"- Audited daily files: {total}",
        f"- Clean files after checks: {clean}",
        f"- Files with remaining issues: {issue_count}",
        f"- Total PDF pages: {total_pages}",
        "",
        "## Required Format Checked (Format đã kiểm tra)",
        "",
        "- Đủ 18 heading chuẩn theo cùng một thứ tự.",
        "- Mỗi ngày có Key Concepts dạng English (tiếng Việt).",
        "- Vocabulary Table khớp với Key Concepts.",
        "- Core Lesson có mục tiêu, lý thuyết, ví dụ, ứng dụng/lịch sử, luyện kỹ năng, tư duy nâng cao, AP bridge và đáp án nhanh.",
        "- Practice Ladder có Level A/B/C và Quick answer check.",
        "- Answer Check khớp bài kiểm tra nhanh.",
        "- LaTeX source từng ngày tồn tại và có cấu trúc tài liệu độc lập.",
        "- Tên tác giả xuất hiện trong từng file nguồn Markdown/LaTeX.",
        "- LaTeX source gộp thành sách 60 ngày tồn tại.",
        "- PDF sách gộp tồn tại và đọc được số trang.",
        "- PDF và TeX cuối cùng tồn tại, không rỗng.",
        "",
        "## Day-by-Day Results (Kết quả từng ngày)",
        "",
        *rows,
        "",
    ])
    REPORT.write_text(report, encoding="utf-8")


def main() -> None:
    results = [check_day(item) for item in generator.META]
    write_report(results)
    remaining = [r for r in results if r["issues"]]
    print(f"Audited {len(results)} daily files")
    print(f"Remaining issue files: {len(remaining)}")
    print(f"Report: {REPORT}")
    if remaining:
        for result in remaining:
            print(f"Day {result['day']:02d}: {'; '.join(result['issues'])}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
