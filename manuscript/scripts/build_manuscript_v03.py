"""
manuscript/scripts/build_manuscript_v03.py

Builds krkCMd_paper_en_v0.3.docx and krkCMd_paper_id_v0.3.docx
by cloning manuscript/templates/Template_2Kolom_Elsevier.docx and
preserving its 1-column front-matter + 2-column body XML structure.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path
from lxml import etree
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import manuscript_content_en_v03 as EN
import manuscript_content_id_v03 as ID

TEMPLATE_PATH = Path("manuscript/templates/Template_2Kolom_Elsevier.docx")
FIG_DIR = Path("manuscript/figures/v03")


def _set_para_text(p, text: str, *, font_name="Times New Roman", size_pt=9.5, bold=False, italic=False, color=None, align=None, space_before=None, space_after=None):
    p.text = ""
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color
    if align is not None:
        p.alignment = align
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def _insert_para_before(anchor_el, doc, text="", *, style=None, font_name="Times New Roman", size_pt=9.5, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=4, keep_with_next=False):
    p = doc.add_paragraph()
    if style:
        try:
            p.style = style
        except KeyError:
            pass
    if text:
        run = p.add_run(text)
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = keep_with_next
    p._p.getparent().remove(p._p)
    anchor_el.addprevious(p._p)
    return p


def _insert_figure_before(anchor_el, doc, img_path: Path, caption: str):
    p_img = _insert_para_before(anchor_el, doc, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, keep_with_next=True)
    run = p_img.add_run()
    run.add_picture(str(img_path), width=Inches(3.10))
    _insert_para_before(anchor_el, doc, caption, size_pt=8.0, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6)


def _insert_table_before(anchor_el, doc, caption: str, rows: list[list[str]]):
    _insert_para_before(anchor_el, doc, caption, size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=5, space_after=2, keep_with_next=True)
    tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.autofit = False
    n_cols = len(rows[0])
    total_w = Inches(3.10)
    if n_cols == 2:
        col_widths = [Inches(1.15), Inches(1.95)]
    else:
        col_widths = [Inches(0.85), Inches(0.80), Inches(1.45)]

    # Borders (top/bottom + header bottom)
    tbl_pr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="1B365D"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="1B365D"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    )
    tbl_pr.append(borders)

    for r_idx, row_data in enumerate(rows):
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            if r_idx == 0:
                shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E2E8F0"/>')
                cell._tc.get_or_add_tcPr().append(shading)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(val)
            run.font.name = "Times New Roman"
            run.font.size = Pt(7.5)
            run.bold = (r_idx == 0)

    tbl._tbl.getparent().remove(tbl._tbl)
    anchor_el.addprevious(tbl._tbl)
    _insert_para_before(anchor_el, doc, "", size_pt=4.0, space_before=0, space_after=2)


def build_one(lang: str, mod, out_path: Path):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(TEMPLATE_PATH, out_path)
    doc = docx.Document(str(out_path))
    body = doc._body._body

    # Identify front-matter section break (the paragraph containing w:sectPr)
    children = list(body)
    sect_idx = None
    for idx, el in enumerate(children):
        if el.tag.endswith("}p") and el.find(f".//{qn('w:sectPr')}") is not None:
            sect_idx = idx
            break
    assert sect_idx is not None, "Template front-matter sectPr not found"

    # Update front-matter paragraphs cleanly
    # 00: guide (remove), 01: Title, 02: guide (remove), 03: Authors, 04: Affil a, 05: Affil b (remove),
    # 06: Corr, 07: HIGHLIGHTS, 08: guide (remove), 09-11: bullets
    paras = doc.paragraphs
    _set_para_text(paras[1], mod.META["title"], size_pt=16.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=6)
    _set_para_text(paras[3], mod.META["authors"], size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=2)
    _set_para_text(paras[4], mod.META["affiliation"], size_pt=9.0, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=2)
    _set_para_text(paras[6], mod.META["corresponding"], size_pt=8.5, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6)
    _set_para_text(paras[7], mod.META["highlights_heading"], size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2)

    # Set first 3 highlight bullets and add 4th bullet right after paras[11]
    for i in range(3):
        _set_para_text(paras[9 + i], mod.META["highlights"][i], size_pt=8.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=1)
    if len(mod.META["highlights"]) > 3:
        p4 = _insert_para_before(paras[12]._p, doc, mod.META["highlights"][3], style=paras[9].style, size_pt=8.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4)

    # Update Table 0 (ARTICLE INFO + ABSTRACT)
    t0 = doc.tables[0]
    c_info = t0.cell(0, 0)
    c_info.text = ""
    p0 = c_info.paragraphs[0]
    _set_para_text(p0, "A R T I C L E   I N F O", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    for lbl, val in [
        ("Keywords:" if lang == "en" else "Kata kunci:", mod.META["keywords"]),
        ("Manuscript Status:" if lang == "en" else "Status Manuskrip:", mod.META["article_history"]),
    ]:
        pk = c_info.add_paragraph()
        _set_para_text(pk, lbl, size_pt=8.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=1)
        pv = c_info.add_paragraph()
        _set_para_text(pv, val, size_pt=7.8, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=3)

    c_abs = t0.cell(0, 1)
    c_abs.text = ""
    pa0 = c_abs.paragraphs[0]
    _set_para_text(pa0, "A B S T R A C T", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    pa1 = c_abs.add_paragraph()
    _set_para_text(pa1, mod.META["abstract"], size_pt=8.2, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2)

    # Remove unwanted front-matter guide/sample elements (00, 02, 05, 08)
    for rm_idx in [8, 5, 2, 0]:
        el = paras[rm_idx]._p
        el.getparent().remove(el)

    # Re-locate front-matter sectPr and final sectPr, remove all placeholder body elements between them
    children = list(body)
    sect_idx = next(i for i, el in enumerate(children) if el.tag.endswith("}p") and el.find(f".//{qn('w:sectPr')}") is not None)
    final_sect = children[-1]
    assert final_sect.tag.endswith("}sectPr"), "Expected final body sectPr"
    for el in children[sect_idx + 1 : -1]:
        body.remove(el)

    # Insert two-column body before final_sect
    h1_title = "1. Introduction" if lang == "en" else "1. Pendahuluan"
    _insert_para_before(final_sect, doc, h1_title, style="Heading 1", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=3, keep_with_next=True)
    for idx, ptxt in enumerate(mod.INTRO_PARAGRAPHS, 1):
        _insert_para_before(final_sect, doc, ptxt, size_pt=9.2, space_after=4)
        if idx == 3:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig1_scope_pipeline_{lang}.png", mod.CAPTIONS[1])
        elif idx == 11:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig3_research_framework_{lang}.png", mod.CAPTIONS[3])

    h2_title = "2. Materials and Methods" if lang == "en" else "2. Bahan dan Metode"
    _insert_para_before(final_sect, doc, h2_title, style="Heading 1", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=8, space_after=3, keep_with_next=True)
    for s_idx, (sub_title, sub_paras) in enumerate(mod.METHODS_SECTIONS, 1):
        _insert_para_before(final_sect, doc, sub_title, style="Heading 2", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=5, space_after=2, keep_with_next=True)
        for ptxt in sub_paras:
            _insert_para_before(final_sect, doc, ptxt, size_pt=9.2, space_after=4)
        if s_idx == 2:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig2_profile_formulation_{lang}.png", mod.CAPTIONS[2])
            _insert_table_before(final_sect, doc, mod.TABLES[0][0], mod.TABLES[0][1])
        elif s_idx == 3:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig4_grouped_robustness_{lang}.png", mod.CAPTIONS[4])
            _insert_table_before(final_sect, doc, mod.TABLES[2][0], mod.TABLES[2][1])
        elif s_idx == 4:
            _insert_table_before(final_sect, doc, mod.TABLES[1][0], mod.TABLES[1][1])
        elif s_idx == 6:
            _insert_table_before(final_sect, doc, mod.TABLES[3][0], mod.TABLES[3][1])
        elif s_idx == 7:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig5_enhancement_attribution_{lang}.png", mod.CAPTIONS[5])
        elif s_idx == 8:
            _insert_figure_before(final_sect, doc, FIG_DIR / f"fig6_hy03_architecture_{lang}.png", mod.CAPTIONS[6])

    for sec_title, sec_paras in mod.OTHER_SECTIONS:
        _insert_para_before(final_sect, doc, sec_title, style="Heading 1", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=8, space_after=3, keep_with_next=True)
        for ptxt in sec_paras:
            is_marker = ptxt.startswith("[")
            _insert_para_before(final_sect, doc, ptxt, size_pt=9.0, italic=is_marker, space_after=4)

    for decl_title, decl_body in mod.DECLARATIONS:
        _insert_para_before(final_sect, doc, decl_title, style="Heading 1", size_pt=10.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=2, keep_with_next=True)
        _insert_para_before(final_sect, doc, decl_body, size_pt=8.8, space_after=3)

    ref_heading = "References" if lang == "en" else "Daftar Pustaka"
    _insert_para_before(final_sect, doc, ref_heading, style="Heading 1", size_pt=10.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=3, keep_with_next=True)
    for rtxt in mod.REFERENCES:
        _insert_para_before(final_sect, doc, rtxt, size_pt=8.0, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=2)

    doc.save(str(out_path))
    print(f"Saved {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_one("en", EN, Path("manuscript/krkCMd_paper_en_v0.3.docx"))
    build_one("id", ID, Path("manuscript/krkCMd_paper_id_v0.3.docx"))
