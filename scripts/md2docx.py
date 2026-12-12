"""Convert the simple CV markdown (#, ##, -, **bold**) to a one-column ATS-friendly docx.

Usage: python md2docx.py cv.md CV.docx   (requires: pip install python-docx)
"""
import re, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

src, out = sys.argv[1], sys.argv[2]
doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Cm(1.0)
    s.left_margin = s.right_margin = Cm(1.5)
normal = doc.styles["Normal"]
normal.font.name, normal.font.size = "Calibri", Pt(9.5)
normal.paragraph_format.space_after = Pt(2)


def runs(p, text):
    # **bold** segments; everything else plain
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            p.add_run(part).bold = i % 2 == 1


first_lines = 0
for line in open(src, encoding="utf-8-sig").read().splitlines():
    if not line.strip():
        continue
    if line.startswith("# "):
        p = doc.add_paragraph()
        r = p.add_run(line[2:]); r.bold = True; r.font.size = Pt(18)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        first_lines = 2  # subtitle + contact centered
    elif line.startswith("## "):
        h = doc.add_heading(line[3:].upper(), level=2)
        h.paragraph_format.space_before = Pt(6)
        h.paragraph_format.space_after = Pt(1)
        for r in h.runs:
            r.font.size = Pt(11)
    elif line.startswith("- "):
        runs(doc.add_paragraph(style="List Bullet"), line[2:])
    else:
        p = doc.add_paragraph()
        runs(p, line)
        if first_lines:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            first_lines -= 1
doc.save(out)
print("ok", out)
