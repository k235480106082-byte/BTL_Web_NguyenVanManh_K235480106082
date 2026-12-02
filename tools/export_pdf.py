#!/usr/bin/env python3
"""
Công cụ xuất báo cáo Bài tập lớn từ README.md + thư mục images/ sang PDF chuẩn in ấn.
- Không cần cài đặt thư viện Python bên ngoài.
- Tự động tạo Trang bìa (BÀI TẬP LỚN), Trang 1 (Thông tin cá nhân sinh viên) và nội dung báo cáo.
- Sử dụng Microsoft Edge hoặc Google Chrome chế độ headless để xuất PDF sắc nét.

Cách chạy:
    python tools/export_pdf.py
"""

from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

ROOT_DIR = Path(__file__).resolve().parent.parent
README_PATH = ROOT_DIR / "README.md"
OUTPUT_PDF = ROOT_DIR / "BaoCao_BTL_LTW_NguyenVanManh_K235480106082.pdf"
TEMP_HTML = ROOT_DIR / "tools" / "_report_print_preview.html"


def find_browser() -> str | None:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        shutil.which("msedge"),
        shutil.which("chrome"),
        shutil.which("chromium"),
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def inline_format(text: str) -> str:
    # Escape HTML first
    escaped = html.escape(text, quote=False)

    # Inline code `...`
    code_tokens: list[str] = []

    def _save_code(match: re.Match[str]) -> str:
        code_tokens.append(f"<code>{match.group(1)}</code>")
        return f"\x00CODE{len(code_tokens) - 1}\x00"

    escaped = re.sub(r"`([^`]+)`", _save_code, escaped)

    # Links [text](url)
    escaped = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>',
        escaped,
    )

    # Bold **text**
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    # Italic *text*
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)

    # Restore inline code
    for idx, token in enumerate(code_tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", token)
    return escaped


def render_image(alt: str, src: str) -> str:
    img_path = (ROOT_DIR / src).resolve()
    if img_path.is_file():
        file_uri = "file:///" + quote(img_path.as_posix(), safe="/:")
        return (
            '<figure class="report-figure">'
            f'<img src="{file_uri}" alt="{html.escape(alt, quote=True)}" />'
            "</figure>"
        )
    return (
        '<div class="missing-image">'
        f'<strong>[CHƯA CÓ ẢNH MINH CHỨNG: {html.escape(src)}]</strong><br/>'
        f'<span>Mô tả: {html.escape(alt)} — Vui lòng chụp toàn màn hình (URL + Taskbar + Ngày giờ) và lưu vào <code>{html.escape(src)}</code> rồi chạy lại <code>python tools/export_pdf.py</code>.</span>'
        "</div>"
    )


def markdown_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Skip empty lines
        if not stripped:
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            out.append("<hr />")
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # consume closing ```
            lang_cls = f' class="lang-{html.escape(lang, quote=True)}"' if lang else ""
            out.append(f"<pre><code{lang_cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Headings
        h_match = re.match(r"^(#{1,4})\s+(.*)$", line)
        if h_match:
            level = len(h_match.group(1))
            title = h_match.group(2).strip()
            cls = ""
            if level == 2 and (title.startswith("2. Bài tập 1") or title.startswith("3. Bài tập 2")):
                cls = ' class="section-break"'
            out.append(f"<h{level}{cls}>{inline_format(title)}</h{level}>")
            i += 1
            continue

        # Standalone image ![alt](src)
        img_match = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", stripped)
        if img_match:
            alt, src = img_match.group(1), img_match.group(2)
            out.append(render_image(alt, src))
            # Check if next line is an italic caption
            if i + 1 < n and re.match(r"^\*[^*].*\*$", lines[i + 1].strip()):
                caption = lines[i + 1].strip().strip("*")
                out.append(f'<p class="fig-caption">{inline_format(caption)}</p>')
                i += 2
            else:
                i += 1
            continue

        # Markdown Table
        if "|" in line and i + 1 < n and re.match(r"^\s*\|?[\s:\-|]+\|[\s:\-|]*$", lines[i + 1]):
            def _split_row(row_str: str) -> list[str]:
                inner = row_str.strip()
                if inner.startswith("|"):
                    inner = inner[1:]
                if inner.endswith("|") and not inner.endswith(r"\|"):
                    inner = inner[:-1]
                return [c.replace(r"\|", "|").strip() for c in re.split(r"(?<!\\)\|", inner)]

            headers = _split_row(line)
            i += 2  # skip header + separator
            rows: list[list[str]] = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(_split_row(lines[i]))
                i += 1
            table_html = ["<table><thead><tr>"]
            for h in headers:
                table_html.append(f"<th>{inline_format(h)}</th>")
            table_html.append("</tr></thead><tbody>")
            for row in rows:
                table_html.append("<tr>")
                for cell in row:
                    table_html.append(f"<td>{inline_format(cell)}</td>")
                table_html.append("</tr>")
            table_html.append("</tbody></table>")
            out.append("".join(table_html))
            continue

        # Unordered list
        if re.match(r"^\s*[-*]\s+", line):
            out.append("<ul>")
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                item_text = re.sub(r"^\s*[-*]\s+", "", lines[i])
                out.append(f"<li>{inline_format(item_text)}</li>")
                i += 1
            out.append("</ul>")
            continue

        # Ordered list (with proper nested <ul> for indented sub-items)
        if re.match(r"^\s*\d+\.\s+", line):
            out.append("<ol>")
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                m_num = re.match(r"^\s*(\d+)\.\s+(.*)$", lines[i])
                item_num = m_num.group(1)
                item_text = m_num.group(2)
                i += 1
                sub_items: list[str] = []
                while i < n and re.match(r"^\s{2,}[-*]\s+", lines[i]):
                    sub_items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]))
                    i += 1
                if sub_items:
                    nested = "".join(f"<li>{inline_format(s)}</li>" for s in sub_items)
                    out.append(f'<li value="{item_num}">{inline_format(item_text)}<ul>{nested}</ul></li>')
                else:
                    out.append(f'<li value="{item_num}">{inline_format(item_text)}</li>')
            out.append("</ol>")
            continue

        # Paragraph
        para_lines = [stripped]
        i += 1
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("#", "```", "![", "|", "- ", "* "))
            and not re.match(r"^\d+\.\s+", lines[i].strip())
            and not re.match(r"^-{3,}$", lines[i].strip())
        ):
            para_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline_format(' '.join(para_lines))}</p>")

    return "\n".join(out)


def build_html_document(body_html: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<title>BÀI TẬP LỚN - Lập trình Web - Nguyễn Văn Mạnh (K235480106082)</title>
<style>
  @page {{
    size: A4;
    margin: 20mm 18mm 20mm 22mm;
  }}
  @page :first {{
    margin: 15mm;
  }}
  * {{
    box-sizing: border-box;
  }}
  body {{
    font-family: "Times New Roman", "Segoe UI", serif;
    font-size: 12pt;
    line-height: 1.55;
    color: #111827;
    margin: 0;
    padding: 0;
  }}

  /* ===== TRANG BÌA (COVER PAGE) ===== */
  .cover-page {{
    height: 264mm;
    border: 3px double #1e3a8a;
    padding: 20mm 16mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    text-align: center;
    page-break-after: always;
  }}
  .cover-top {{
    font-size: 13pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #1e3a8a;
  }}
  .cover-divider {{
    width: 140px;
    height: 2px;
    background: #1e3a8a;
    margin: 12px auto 0;
  }}
  .cover-center {{
    margin: auto 0;
  }}
  .cover-title {{
    font-size: 32pt;
    font-weight: 900;
    color: #1e3a8a;
    letter-spacing: 2px;
    margin: 0 0 14px;
  }}
  .cover-course {{
    font-size: 16pt;
    font-weight: bold;
    color: #0f172a;
    margin: 0 0 24px;
    text-transform: uppercase;
  }}
  .cover-topic {{
    font-size: 13.5pt;
    line-height: 1.6;
    color: #1f2937;
    max-width: 500px;
    margin: 0 auto;
    padding: 14px 18px;
    border-top: 1px solid #93c5fd;
    border-bottom: 1px solid #93c5fd;
    background: #f8fafc;
  }}
  .cover-info {{
    width: 88%;
    margin: 0 auto 24px;
    text-align: left;
    font-size: 13pt;
    border-collapse: collapse;
  }}
  .cover-info td {{
    padding: 6px 8px;
    border: none;
    vertical-align: top;
  }}
  .cover-info td.lbl {{
    width: 42%;
    white-space: nowrap;
    font-weight: bold;
    color: #1e3a8a;
  }}
  .cover-year {{
    font-size: 12.5pt;
    font-weight: bold;
    color: #374151;
    letter-spacing: 1px;
  }}

  /* ===== NỘI DUNG BÁO CÁO ===== */
  .report-body {{
    font-family: "Segoe UI", "Times New Roman", Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.55;
  }}
  h1 {{
    font-size: 17pt;
    color: #1e3a8a;
    text-align: center;
    border-bottom: 2px solid #1e3a8a;
    padding-bottom: 6px;
    margin: 0 0 14px;
  }}
  h2 {{
    font-size: 13.5pt;
    color: #1e3a8a;
    border-left: 4px solid #2563eb;
    padding-left: 10px;
    margin: 20px 0 10px;
    page-break-after: avoid;
  }}
  h2.section-break {{
    page-break-before: always;
  }}
  h3 {{
    font-size: 11.5pt;
    color: #0f172a;
    margin: 14px 0 6px;
    page-break-after: avoid;
  }}
  h4 {{
    font-size: 10.5pt;
    color: #1d4ed8;
    margin: 10px 0 4px;
    page-break-after: avoid;
  }}
  p {{
    margin: 6px 0 8px;
    text-align: justify;
  }}
  hr {{
    border: none;
    border-top: 1px solid #cbd5e1;
    margin: 14px 0;
  }}
  ul, ol {{
    margin: 6px 0 10px 20px;
    padding: 0;
  }}
  li {{
    margin-bottom: 4px;
  }}
  li.sub-item {{
    list-style-type: disc;
    margin-left: 20px;
  }}
  a {{
    color: #1d4ed8;
    text-decoration: none;
    word-break: break-all;
  }}
  code {{
    font-family: Consolas, "Cascadia Code", "Courier New", monospace;
    font-size: 9pt;
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    color: #0f172a;
  }}
  pre {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-left: 3px solid #2563eb;
    border-radius: 4px;
    padding: 9px 11px;
    overflow-x: hidden;
    white-space: pre-wrap;
    word-break: break-word;
    margin: 8px 0 12px;
    page-break-inside: auto;
  }}
  pre code {{
    background: transparent;
    padding: 0;
    font-size: 8.5pt;
    line-height: 1.42;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 14px;
    font-size: 9.5pt;
    page-break-inside: auto;
  }}
  tr {{
    page-break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 6px 8px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: #eff6ff;
    color: #1e3a8a;
    font-weight: 700;
  }}
  .report-figure {{
    margin: 12px 0 4px;
    text-align: center;
    page-break-inside: avoid;
  }}
  .report-figure img {{
    max-width: 100%;
    max-height: 125mm;
    border: 1px solid #94a3b8;
    border-radius: 4px;
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
  }}
  .fig-caption {{
    text-align: center;
    font-style: italic;
    font-size: 9.5pt;
    color: #475569;
    margin: 2px 0 14px;
    page-break-before: avoid;
  }}
  .missing-image {{
    margin: 10px 0 4px;
    padding: 14px 16px;
    border: 1.5px dashed #d97706;
    background: #fffbeb;
    color: #92400e;
    border-radius: 6px;
    font-size: 9.5pt;
    text-align: center;
    page-break-inside: avoid;
  }}
</style>
</head>
<body>

  <!-- TRANG BÌA (đóng bìa xanh không bóng kính, tiêu đề BÀI TẬP LỚN) -->
  <section class="cover-page">
    <div class="cover-top">
      <div>BÁO CÁO KẾT THÚC HỌC PHẦN</div>
      <div class="cover-divider"></div>
    </div>

    <div class="cover-center">
      <div class="cover-title">BÀI TẬP LỚN</div>
      <div class="cover-course">Học phần: Lập trình Web</div>
      <div class="cover-topic">
        <strong>Đề tài:</strong><br/>
        Xây dựng hạ tầng máy chủ đa tên miền với Docker Compose, Nginx, Cloudflare Tunnel
        và phát triển dịch vụ RESTful API bằng Node-RED tích hợp Frontend JavaScript
      </div>
    </div>

    <div>
      <table class="cover-info">
        <tr><td class="lbl">Sinh viên thực hiện:</td><td>Nguyễn Văn Mạnh</td></tr>
        <tr><td class="lbl">Mã sinh viên:</td><td>K235480106082</td></tr>
        <tr><td class="lbl">Lớp:</td><td>59KMT</td></tr>
        <tr><td class="lbl">Giảng viên hướng dẫn:</td><td>Đỗ Duy Cốp</td></tr>
        <tr><td class="lbl">Tên dự án:</td><td>BTL_Web_NguyenVanManh_K235480106082</td></tr>
      </table>
      <div class="cover-year">NĂM HỌC 2026</div>
    </div>
  </section>

  <!-- TRANG 1 TRỞ ĐI: THÔNG TIN CÁ NHÂN & NỘI DUNG BÁO CÁO -->
  <main class="report-body">
    {body_html}
  </main>

</body>
</html>
"""


def main() -> int:
    if not README_PATH.is_file():
        print(f"Lỗi: Không tìm thấy {README_PATH}", file=sys.stderr)
        return 1

    md_text = README_PATH.read_text(encoding="utf-8")
    body_html = markdown_to_html(md_text)
    full_html = build_html_document(body_html)

    TEMP_HTML.parent.mkdir(parents=True, exist_ok=True)
    TEMP_HTML.write_text(full_html, encoding="utf-8")

    browser = find_browser()
    if not browser:
        print(
            f"Không tìm thấy Edge/Chrome. Đã xuất bản xem trước HTML tại: {TEMP_HTML}\n"
            "Vui lòng mở file HTML bằng trình duyệt và chọn Print -> Save as PDF (A4).",
            file=sys.stderr,
        )
        return 2

    file_uri = "file:///" + quote(TEMP_HTML.resolve().as_posix(), safe="/:")
    profile_dir = tempfile.mkdtemp(prefix="pdf_export_profile_")
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-extensions",
        "--disable-crash-reporter",
        "--disable-software-rasterizer",
        "--no-first-run",
        f"--user-data-dir={profile_dir}",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT_PDF}",
        file_uri,
    ]
    print(f"Đang xuất PDF bằng {Path(browser).name}...")
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    except subprocess.TimeoutExpired:
        print(
            f"Trình duyệt headless hết thời gian chờ. Bản HTML chuẩn in ấn đã được tạo tại: {TEMP_HTML}\n"
            "Bạn có thể mở trực tiếp file HTML trên bằng Edge/Chrome rồi nhấn Ctrl+P -> Save as PDF (A4, bật Background graphics).",
            file=sys.stderr,
        )
        return 1
    finally:
        shutil.rmtree(profile_dir, ignore_errors=True)

    if res.returncode != 0 or not OUTPUT_PDF.is_file():
        print("Lỗi khi xuất PDF:", res.stderr, file=sys.stderr)
        return res.returncode or 1

    # Remove temporary HTML unless --keep-html is requested
    if "--keep-html" not in sys.argv and TEMP_HTML.is_file():
        TEMP_HTML.unlink()

    print(f"XUẤT PDF THÀNH CÔNG: {OUTPUT_PDF} ({OUTPUT_PDF.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
