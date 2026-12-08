#!/usr/bin/env python3
"""Build .src/index.html for the ARGOS Gemma 4 report PDF.

Reads the verified Markdown draft, converts it to HTML, embeds the VCA
images as data URIs, and splits the content into one .page div per printed
page (new page at each h2, plus extra breaks given on the command line as
h3 heading texts).
"""
import base64
import json
import mimetypes
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent  # (carpeta privada del informe original)
MD = ROOT / "INFORME-ARGOS-GEMMA-4.md"
SRC = ROOT / ".src"
OUT = SRC / "index.html"

# h3 heading texts (exact, without the number prefix match) that force a
# page break, passed as a JSON list in argv[1]. Used to fix overflow.
EXTRA_BREAKS = set(json.loads(sys.argv[1])) if len(sys.argv) > 1 else set()

# h2 headings that do NOT start a new page (the cover subtitle).
NO_BREAK_H2 = {
    "Informe de participación en la Kaggle Gemma 4 Developer Agent Competition"
}


def data_uri(path: Path) -> str:
    raw = path.read_bytes()
    if raw[:8] == b"\x89PNG\r\n\x1a\n":
        mime = "image/png"
    elif raw[:3] == b"\xff\xd8\xff":
        mime = "image/jpeg"
    else:
        mime = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
    return f"data:{mime};base64," + base64.b64encode(raw).decode("ascii")


def main() -> None:
    md_text = MD.read_text(encoding="utf-8")
    html = markdown.markdown(
        md_text, extensions=["tables", "sane_lists", "smarty"]
    )
    # Embed images as data URIs.
    def img_sub(m: re.Match) -> str:
        src = m.group(1)
        p = ROOT / src
        return f'src="{data_uri(p)}"'

    html = re.sub(r'src="(assets/[^"]+)"', img_sub, html)

    # Give the two images their layout classes.
    html = html.replace(
        '<img alt="The Van Cartier Authority — banner institucional"',
        '<img class="cover-banner" alt="The Van Cartier Authority — banner institucional"',
    )
    html = html.replace(
        '<img alt="VCA AUTHORITY"',
        '<img class="section-icon" alt="VCA AUTHORITY"',
    )

    # Split into top-level blocks at h2 and (optionally) h3 boundaries.
    parts = re.split(r"(?=<h[23]\b)", html)
    pages: list[list[str]] = []
    current: list[str] = []

    def flush() -> None:
        nonlocal current
        if current:
            pages.append(current)
            current = []

    for part in parts:
        if not part.strip():
            continue
        m = re.match(r"<h([23])[^>]*>(.*?)</h[23]>", part, re.S)
        if m:
            level = int(m.group(1))
            title = re.sub(r"<[^>]+>", "", m.group(2)).strip()
            if level == 2 and title not in NO_BREAK_H2:
                flush()
            elif title in EXTRA_BREAKS:
                flush()
        current.append(part)
    flush()

    total = len(pages)
    page_divs = []
    for i, blocks in enumerate(pages, start=1):
        body = "".join(blocks)
        page_divs.append(
            f'<div class="page">\n{body}\n'
            f'<div class="footer">ARGOS &middot; Informe de participaci&oacute;n &mdash; '
            f"Gemma 4 Developer Agent Competition &middot; 4 de diciembre de 2026 "
            f"&middot; P&aacute;gina {i} de {total}</div>\n</div>"
        )

    doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARGOS — Informe de participación en la Kaggle Gemma 4 Developer Agent Competition</title>
<style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }}
body {{ margin: 0; font-family: 'Liberation Sans', 'Noto Sans', sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1a1a1a; }}
.page {{ position: relative; min-height: 297mm; padding: 2cm 2cm 2.4cm 2cm; }}
.footer {{ position: absolute; left: 2cm; right: 2cm; bottom: 1cm; font-size: 8pt; color: #666; border-top: 0.5pt solid #ccc; padding-top: 4pt; }}
h1 {{ font-size: 22pt; line-height: 1.2; margin: 0 0 4pt 0; color: #111; }}
h2 {{ font-size: 14pt; margin: 0 0 8pt 0; padding-bottom: 4pt; border-bottom: 1.5pt solid #a6192e; color: #111; }}
h3 {{ font-size: 12pt; margin: 14pt 0 6pt 0; color: #111; }}
p {{ margin: 0 0 8pt 0; }}
ul, ol {{ margin: 0 0 8pt 0; padding-left: 18pt; }}
li {{ margin-bottom: 3pt; }}
hr {{ border: none; border-top: 0.5pt solid #ccc; margin: 12pt 0; }}
table {{ width: 100%; border-collapse: collapse; margin: 0 0 10pt 0; font-size: 9.5pt; break-inside: avoid; page-break-inside: avoid; }}
th {{ background: #1a1a1a; color: #fff; text-align: left; padding: 5pt 6pt; font-weight: 700; }}
td {{ border-bottom: 0.5pt solid #ccc; padding: 5pt 6pt; vertical-align: top; }}
tr:last-child td {{ border-bottom: 0.5pt solid #999; }}
code {{ font-family: 'Liberation Mono', monospace; font-size: 9pt; word-break: break-all; }}
a {{ color: #1a1a1a; text-decoration: underline; word-break: break-all; }}
img {{ display: block; width: 100%; max-width: 100%; height: auto; object-fit: contain; }}
.cover-banner {{ max-height: 4.2cm; margin: 0 0 14pt 0; }}
.section-icon {{ max-width: 3.2cm; max-height: 3.2cm; margin: 0 0 8pt 0; }}
em {{ color: #333; }}
strong {{ color: #111; }}
section, figure, table, h2, h3 {{ break-inside: avoid; page-break-inside: avoid; }}
h2, h3 {{ break-after: avoid; page-break-after: avoid; }}
</style>
</head>
<body>
{''.join(page_divs)}
</body>
</html>
"""
    SRC.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc, encoding="utf-8")
    print(f"pages={total} bytes={len(doc)}")
    for i, blocks in enumerate(pages, start=1):
        first = re.sub(r"<[^>]+>", "", blocks[0])[:70].strip()
        print(f"page {i}: {first}")


if __name__ == "__main__":
    main()
