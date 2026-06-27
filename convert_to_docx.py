"""
Convert FINAL_PROJECT_REPORT.md to FINAL_PROJECT_REPORT.docx
Professional university formatting: Times New Roman, 12pt, 1.5 spacing, justified.
"""
import re
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT

doc = Document()

# ── Page setup ──
for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.space_after = Pt(6)
style.paragraph_format.line_spacing = 1.5

# ── Read markdown ──
with open('FINAL_PROJECT_REPORT.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

def add_title_page():
    """Add cover page."""
    for _ in range(6):
        doc.add_paragraph('')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Urban Second-hand Housing Data Scraping,\nPrice Factor Analysis & Listing Classification System')
    run.bold = True
    run.font.size = Pt(22)
    run.font.name = 'Times New Roman'

    doc.add_paragraph('')

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Chongqing Housing Intelligence Platform')
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
    run.font.name = 'Times New Roman'

    for _ in range(4):
        doc.add_paragraph('')

    info_lines = [
        'FINAL PROJECT REPORT',
        '',
        'Author: Jubair Tanvir Mahamud (柯文)',
        'Student ID: 2362720029',
        'Major: Computer Science',
        '',
        'June 2026',
    ]
    for line in info_lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(line)
        run.font.size = Pt(14) if line == 'FINAL PROJECT REPORT' else Pt(12)
        run.bold = (line == 'FINAL PROJECT REPORT')
        run.font.name = 'Times New Roman'

    doc.add_page_break()

def add_paragraph(text, bold=False, size=12, alignment=None, color=None, italic=False):
    """Add a formatted paragraph."""
    p = doc.add_paragraph()
    if alignment is not None:
        p.alignment = alignment
    # Remove markdown bold markers
    text = text.replace('**', '')
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = 'Times New Roman'
    run.italic = italic
    if color:
        run.font.color.rgb = color
    return p

def process_content():
    """Process markdown content into formatted DOCX."""
    in_code_block = False
    in_table = False
    in_abstract = False

    for line in lines:
        stripped = line.strip()

        # Skip cover page content in report body (already on title page)
        if stripped.startswith('# Urban Second-hand') or stripped.startswith('## FINAL PROJECT'):
            continue
        if stripped.startswith('**Author:**') or stripped.startswith('**Student ID:') or stripped.startswith('**Major:') or stripped.startswith('**Date:'):
            continue
        if stripped == '**Chongqing Housing Intelligence Platform**':
            continue
        if stripped.startswith('---'):
            continue

        # Code blocks
        if stripped.startswith('```'):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            p = doc.add_paragraph()
            run = p.add_run(stripped)
            run.font.name = 'Courier New'
            run.font.size = Pt(9)
            continue

        # Skip empty
        if not stripped:
            if not in_table:
                doc.add_paragraph('')
            continue

        # Headings
        if stripped.startswith('# Abstract'):
            add_paragraph('Abstract', bold=True, size=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            in_abstract = True
            continue
        elif stripped.startswith('# '):
            # Skip the main title (it's on cover page)
            if 'Urban Second-hand' in stripped or 'Chongqing Housing' in stripped:
                continue
            add_paragraph(stripped[2:], bold=True, size=18, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            continue
        elif stripped.startswith('## '):
            add_paragraph(stripped[3:], bold=True, size=15)
            continue
        elif stripped.startswith('### '):
            add_paragraph(stripped[4:], bold=True, size=13)
            continue
        elif stripped.startswith('#### '):
            add_paragraph(stripped[5:], bold=True, size=12)
            continue

        # Keywords
        if stripped.startswith('**Keywords:'):
            text = stripped.replace('**Keywords:**', '').replace('**', '')
            add_paragraph(f'Keywords: {text}', italic=True, size=11)
            in_abstract = False
            continue

        # Dollar sign formulas
        if stripped.startswith('$$') and stripped.endswith('$$'):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(stripped[2:-2])
            run.italic = True
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            continue

        # Tables
        if stripped.startswith('|') and stripped.endswith('|'):
            if not in_table:
                in_table = True
                table_rows = []

            # Skip separator rows like |---|---|
            if re.match(r'^\|[\s\-:|]+\|$', stripped):
                continue

            cells = [c.strip() for c in stripped.split('|')[1:-1]]
            table_rows.append(cells)
            continue
        elif in_table and stripped == '':
            # End of table
            if table_rows:
                num_cols = max(len(r) for r in table_rows)
                table = doc.add_table(rows=len(table_rows), cols=num_cols)
                table.style = 'Light Grid Accent 1'
                for i, row in enumerate(table_rows):
                    for j, cell in enumerate(row):
                        if j < num_cols:
                            table.rows[i].cells[j].text = cell
                            for paragraph in table.rows[i].cells[j].paragraphs:
                                for run in paragraph.runs:
                                    run.font.size = Pt(9)
                                    run.font.name = 'Times New Roman'
                                    if i == 0:
                                        run.bold = True
                doc.add_paragraph('')
            in_table = False
            table_rows = []
            continue

        # Regular text
        # Remove inline bold markers for simplicity
        clean = stripped.replace('**', '').replace('*', '')
        add_paragraph(clean, size=12)

# ── Build document ──
add_title_page()

# Process abstract first
abstract_started = False
abstract_lines = []
for line in lines:
    s = line.strip()
    if s == '# Abstract':
        abstract_started = True
        continue
    if abstract_started:
        if s.startswith('# ') and 'Abstract' not in s:
            break
        if s and not s.startswith('---'):
            abstract_lines.append(s)

abstract_text = ' '.join(abstract_lines)
# Remove markdown
abstract_text = abstract_text.replace('**', '')
add_paragraph('Abstract', bold=True, size=16, alignment=WD_ALIGN_PARAGRAPH.CENTER)
add_paragraph(abstract_text, size=12)
add_paragraph('Keywords: housing price analysis, web scraping, hedonic regression, principal component analysis, KMeans clustering, machine learning, Flask web application, data visualization, bilingual internationalization, real estate intelligence', italic=True, size=11)
doc.add_page_break()

# Process rest of content
process_content()

# ── Save ──
doc.save('FINAL_PROJECT_REPORT.docx')
print("[SUCCESS] FINAL_PROJECT_REPORT.docx saved")
print(f"[INFO] Sections: {len(doc.sections)}, Paragraphs: {len(doc.paragraphs)}")
