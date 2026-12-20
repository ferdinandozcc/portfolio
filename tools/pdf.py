"""Rebuilds both PDFs from the pages with tools/print.css. Needs WeasyPrint.

  python tools/pdf.py
"""
from pathlib import Path

from weasyprint import CSS, HTML

ROOT = Path(__file__).resolve().parent.parent
PRINT = CSS(filename=str(ROOT / "tools" / "print.css"))

for page, out in [("index.html", "Portfolio_Ferdinando_Zanardi.pdf"), ("es/index.html", "es/Portfolio_Ferdinando_Zanardi_ES.pdf")]:
    HTML(filename=str(ROOT / page)).write_pdf(str(ROOT / out), stylesheets=[PRINT])
    print("wrote", out)
