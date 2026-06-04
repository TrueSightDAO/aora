#!/usr/bin/env python3
"""Generate distribution PDFs from the canonical module Markdown.

Usage:  python3 scripts/build_pdfs.py
Deps:   pip install markdown weasyprint

Translation stubs (files whose body still contains "Translation stub.") are
skipped so we never ship a placeholder PDF.
"""

from pathlib import Path

import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pdfs"

# (source md, output pdf basename)
SOURCES = [
    ("modules/agroforestry/index.md", "aora-module-agroforestry.en.pdf"),
    ("modules/agroforestry/index.zh-CN.md", "aora-module-agroforestry.zh-CN.pdf"),
    ("modules/supply_chain/index.md", "aora-module-supply-chain.en.pdf"),
    ("modules/supply_chain/index.zh-CN.md", "aora-module-supply-chain.zh-CN.pdf"),
]

CSS = """
@page {
    size: A4;
    margin: 2.2cm 2cm;
    @bottom-center {
        content: "Aora · Agroverse / TrueSight DAO · page " counter(page) " of " counter(pages);
        font-size: 8pt;
        color: #8a7b6b;
    }
}
body {
    font-family: "Helvetica Neue", "PingFang SC", "Hiragino Sans GB", Helvetica, Arial, sans-serif;
    font-size: 10.5pt;
    line-height: 1.5;
    color: #2c2419;
}
h1 { font-size: 19pt; color: #4a2f1b; border-bottom: 3px solid #c8801a; padding-bottom: 6pt; }
h2 { font-size: 14pt; color: #4a2f1b; border-bottom: 1px solid #e0d3c2; padding-bottom: 3pt; margin-top: 18pt; }
h3 { font-size: 11.5pt; color: #7a4f12; margin-top: 14pt; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 9.5pt; }
th, td { border: 1px solid #d8c9b5; padding: 4pt 6pt; text-align: left; }
th { background: #f3eadd; color: #4a2f1b; }
blockquote { border-left: 3px solid #c8801a; margin-left: 0; padding: 2pt 0 2pt 10pt; color: #5d4a33; background: #faf5ec; }
code { font-family: Menlo, monospace; font-size: 9pt; background: #f3eadd; padding: 0 2pt; }
li { margin: 2pt 0; }
hr { border: none; border-top: 1px solid #e0d3c2; }
a { color: #8a5310; }
"""


def build(src_rel: str, out_name: str) -> bool:
    src = ROOT / src_rel
    text = src.read_text(encoding="utf-8")
    if "Translation stub." in text:
        print(f"skip (stub): {src_rel}")
        return False
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "smarty"])
    html = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'
    OUT.mkdir(exist_ok=True)
    HTML(string=html, base_url=str(src.parent)).write_pdf(OUT / out_name)
    print(f"built: pdfs/{out_name}")
    return True


if __name__ == "__main__":
    for src_rel, out_name in SOURCES:
        build(src_rel, out_name)
