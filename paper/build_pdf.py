"""
Build paper PDF from Markdown files using WeasyPrint.

Inputs:
  paper/00_abstract.md ... paper/08_future_work.md
  figures/*.png (linked in 04_results.md)

Output:
  paper/LLMPolyPQC_v1.0.pdf
"""
import markdown
import pathlib
import re
from weasyprint import HTML, CSS

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
FIGURES = ROOT / "figures"

# Ordered sections
SECTIONS = [
    "00_abstract.md",
    "01_introduction.md",
    "02_related_work.md",
    "03_methodology.md",
    "04_results.md",
    "05_discussion.md",
    "06_threats_to_validity.md",
    "07_conclusion.md",
    "08_future_work.md",
]

# Build combined Markdown
parts = []
for i, sec in enumerate(SECTIONS):
    p = PAPER / sec
    if not p.exists():
        print(f"WARN: missing {sec}")
        continue
    md_text = p.read_text(encoding="utf-8")

    # Remove top-level # heading (we add page break)
    # Keep it as section title
    parts.append(md_text)

    # Page break between sections (except last)
    if i < len(SECTIONS) - 1:
        parts.append("\n\n<div style='page-break-after: always;'></div>\n\n")

combined_md = "\n\n".join(parts)

# Convert Markdown → HTML
html_body = markdown.markdown(
    combined_md,
    extensions=[
        "extra",          # tables, fenced code, footnotes
        "tables",
        "fenced_code",
        "codehilite",
        "toc",
        "sane_lists",
    ],
)

# Fix image paths — from paper/figures/ to ../figures/
# In 04_results.md, images are referenced as figures/fig1_pipeline.png
# WeasyPrint will resolve from base_url
html_body = html_body.replace('src="figures/', f'src="file://{FIGURES}/')

# CSS for print
css = CSS(string="""
    @page {
        size: A4;
        margin: 2cm 1.5cm;
        @top-center {
            content: "LLMPolyPQC v1.0";
            font-size: 9pt;
            color: #666;
        }
        @bottom-center {
            content: counter(page) " / " counter(pages);
            font-size: 9pt;
            color: #666;
        }
    }
    body {
        font-family: "DejaVu Serif", Georgia, serif;
        font-size: 11pt;
        line-height: 1.5;
        color: #222;
    }
    h1 {
        font-size: 18pt;
        color: #0a3d62;
        border-bottom: 2px solid #0a3d62;
        padding-bottom: 5px;
        margin-top: 20px;
    }
    h2 {
        font-size: 14pt;
        color: #1e3799;
        margin-top: 16px;
    }
    h3 {
        font-size: 12pt;
        color: #1e3799;
    }
    code {
        font-family: "DejaVu Sans Mono", monospace;
        font-size: 9pt;
        background: #f4f4f4;
        padding: 2px 4px;
        border-radius: 3px;
    }
    pre {
        background: #f4f4f4;
        padding: 10px;
        border-radius: 5px;
        overflow-x: auto;
        font-size: 8.5pt;
        line-height: 1.3;
    }
    pre code {
        background: none;
        padding: 0;
    }
    table {
        border-collapse: collapse;
        width: 100%;
        margin: 10px 0;
        font-size: 10pt;
    }
    th, td {
        border: 1px solid #ccc;
        padding: 6px 8px;
        text-align: left;
    }
    th {
        background: #e8ecf1;
        font-weight: bold;
    }
    tr:nth-child(even) {
        background: #f8f9fa;
    }
    img {
        max-width: 100%;
        height: auto;
        display: block;
        margin: 10px auto;
        border: 1px solid #ddd;
        border-radius: 4px;
    }
    em {
        color: #555;
        font-size: 10pt;
    }
    blockquote {
        border-left: 4px solid #1e3799;
        padding-left: 10px;
        margin-left: 0;
        color: #555;
    }
    a {
        color: #1e3799;
        text-decoration: none;
    }
    /* Cover page */
    .cover {
        text-align: center;
        page-break-after: always;
        margin-top: 15%;
    }
    .cover h1 {
        font-size: 26pt;
        border: none;
        color: #0a3d62;
        margin: 0;
    }
    .cover p {
        font-size: 12pt;
        color: #555;
    }
    .cover .meta {
        margin-top: 40px;
        font-size: 10pt;
    }
""")

# Cover page
cover_html = """
<div class="cover">
    <h1>LLMPolyPQC</h1>
    <p><strong>A Measurement Framework for Evaluating<br/>
    LLM-Generated Post-Quantum Cryptography Migration Artifacts</strong></p>
    <div class="meta">
        <p>Version 1.0</p>
        <p>Date: 2026-12-16</p>
        <p>Model: Gemini 3.5 Flash-Lite</p>
        <p>Corpus: 160 ok / 180 generated</p>
        <p>Pass rate: 160/160 (100%)</p>
    </div>
</div>
"""

# Full HTML
full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>LLMPolyPQC v1.0</title>
</head>
<body>
    {cover_html}
    {html_body}
</body>
</html>
"""

# Save HTML (for debugging)
html_path = PAPER / "LLMPolyPQC_v1.0.html"
html_path.write_text(full_html, encoding="utf-8")
print(f"HTML saved: {html_path}")

# Render PDF
pdf_path = PAPER / "LLMPolyPQC_v1.0.pdf"
HTML(string=full_html, base_url=str(ROOT)).write_pdf(
    str(pdf_path),
    stylesheets=[css],
)
print(f"PDF saved: {pdf_path}")
print(f"Size: {pdf_path.stat().st_size / 1024:.1f} KB")
