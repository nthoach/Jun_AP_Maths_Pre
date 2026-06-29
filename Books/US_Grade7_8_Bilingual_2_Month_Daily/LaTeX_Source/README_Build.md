# LaTeX Build Guide

Đây là thư mục nguồn LaTeX cuối cùng cho bộ tài liệu toán 60 ngày.

## Cấu trúc

- `Daily/`: 60 file `.tex` độc lập, mỗi file là một ngày học.
- `Book/US_Grade7_8_Bilingual_60_Day_Book.tex`: file LaTeX gộp thành một cuốn sách 60 ngày.
- `../Final_PDF/`: PDF cuối cùng cho từng ngày và PDF gộp.
- `../LaTeX_Build/`: file phụ trợ khi chạy `latexmk`.
- Tác giả: Nguyễn Thế Hoạch (nthoach@gmail.com).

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
