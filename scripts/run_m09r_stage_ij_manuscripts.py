"""M09-R Stages I & J: Bilingual v1.1 DOCX Manuscripts & Supplementary Report.

Generates:
  - manuscript/final/v1.1/krkCMd_paper_en_v1.1.docx
  - manuscript/final/v1.1/krkCMd_paper_id_v1.1.docx
  - manuscript/final/v1.1/supplementary/M09R_SUPPLEMENTARY_SCIENTIFIC_REPORT.md
  - manuscript/final/v1.1/manuscript_text_en_v1.1.json
  - manuscript/final/v1.1/manuscript_text_id_v1.1.json
"""
from __future__ import annotations

import csv
import json
import math
import shutil
from pathlib import Path
from typing import Any

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = REPO_ROOT / "manuscript" / "templates" / "Template_2Kolom_Elsevier.docx"
V11_DIR = REPO_ROOT / "manuscript" / "final" / "v1.1"
TAB_DIR = V11_DIR / "tables"
FIG_DIR = V11_DIR / "figures"
REF_DIR = V11_DIR / "references"
SUPP_DIR = V11_DIR / "supplementary"
RUN_DIR = REPO_ROOT / (REPO_ROOT / "reports" / "runs" / "LATEST_M09R_RUN.txt").read_text(encoding="utf-8").strip()
RUN34_DIR = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _to_md(rows: list[dict[str, str]]) -> str:
    if not rows:
        return ""
    cols = list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for r in rows:
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(lines)


def _fmt(x: Any, d: int = 2) -> str:
    if x is None or str(x).strip() in {"", "nan", "NaN", "NA"}:
        return "NA"
    v = float(x)
    return "NA" if math.isnan(v) else f"{v:.{d}f}"


def _set_para(
    para: Any, text: str, *, font_name: str = "Times New Roman", size_pt: float = 9.0,
    bold: bool = False, italic: bool = False, align: Any = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0, space_after: float = 3, keep_with_next: bool = False,
) -> Any:
    para.text = ""
    para.alignment = align
    pf = para.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.08
    pf.keep_with_next = keep_with_next
    run = para.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    return para


def _insert_para_before(anchor_el: Any, doc: Any, text: str, **kw: Any) -> Any:
    style = kw.pop("style", None)
    use_style = style if (style is None or (isinstance(style, str) and style in doc.styles) or not isinstance(style, str)) else None
    p = doc.add_paragraph(style=use_style)
    _set_para(p, text, **kw)
    p._p.getparent().remove(p._p)
    anchor_el.addprevious(p._p)
    return p


def _insert_continuous_sect_break_before(anchor_el: Any, doc: Any, *, num_cols: int) -> None:
    """Insert a paragraph carrying a continuous sectPr to switch between 1-col and 2-col."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    pPr = p._p.get_or_add_pPr()
    if num_cols == 1:
        sect_xml = (
            f'<w:sectPr {nsdecls("w")}>'
            '<w:type w:val="continuous"/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="709" w:footer="709" w:gutter="0"/>'
            '<w:cols w:num="1" w:space="454"/>'
            '</w:sectPr>'
        )
    else:
        sect_xml = (
            f'<w:sectPr {nsdecls("w")}>'
            '<w:type w:val="continuous"/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="709" w:footer="709" w:gutter="0"/>'
            '<w:cols w:num="2" w:equalWidth="1" w:space="454"/>'
            '</w:sectPr>'
        )
    pPr.append(parse_xml(sect_xml))
    p._p.getparent().remove(p._p)
    anchor_el.addprevious(p._p)


def _insert_figure_before(anchor_el: Any, doc: Any, img_path: Path, caption: str, width_in: float = 3.12, full_width: bool = False) -> None:
    if full_width:
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=2)
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img_path), width=Inches(width_in))
    p_img._p.getparent().remove(p_img._p)
    anchor_el.addprevious(p_img._p)
    _insert_para_before(anchor_el, doc, caption, size_pt=7.8, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=5)
    if full_width:
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=1)


def _insert_table_before(anchor_el: Any, doc: Any, caption: str, rows: list[list[str]], col_weights: list[float], full_width: bool = False) -> None:
    if full_width:
        # Close preceding 2-column section before wide table
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=2)
    _insert_para_before(anchor_el, doc, caption, size_pt=8.2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2, keep_with_next=True)
    tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.autofit = False
    n_cols = len(rows[0])
    total_w = 6.60 if full_width else 3.12
    s = sum(col_weights)
    col_widths = [Inches(total_w * w / s) for w in col_weights]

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

    font_sz = 7.6 if full_width else (6.9 if n_cols >= 5 else 7.3)
    for r_idx, row_data in enumerate(rows):
        tr = tbl.rows[r_idx]._tr
        trPr = tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if r_idx == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            if r_idx == 0:
                cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="E2E8F0"/>'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            run.font.name = "Times New Roman"
            run.font.size = Pt(font_sz)
            run.bold = (r_idx == 0)

    tbl._tbl.getparent().remove(tbl._tbl)
    anchor_el.addprevious(tbl._tbl)
    _insert_para_before(anchor_el, doc, "", size_pt=3.5, space_before=0, space_after=2)
    if full_width:
        # Close 1-column full-width section and resume 2-column layout
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=1)


def _build_word_tables(lang: str) -> dict[str, tuple[str, list[list[str]], list[float], bool]]:
    t1 = _read_csv(TAB_DIR / "T1_dataset_summary.csv")
    t2 = _read_csv(TAB_DIR / "T2_32model_participation.csv")
    t3 = _read_csv(TAB_DIR / "T3_primary_22_pipeline_results.csv")
    t4 = _read_csv(TAB_DIR / "T4_rep_aug_and_hy03_configs.csv")
    t5 = _read_csv(TAB_DIR / "T5_five_fold_and_loso.csv")
    t6 = _read_csv(TAB_DIR / "T6_historical_references.csv")
    t7 = _read_csv(TAB_DIR / "T7_statistical_7endpoints.csv")
    t8 = _read_csv(TAB_DIR / "T8_raw_vs_nonneg_and_zw_pw.csv")

    tables: dict[str, tuple[str, list[list[str]], list[float], bool]] = {}

    cap1 = "Table 1. krkCMd dataset structure across four concrete series (N = 19,098 profiles, x1–x501)." if lang == "en" else "Tabel 1. Struktur dataset krkCMd pada empat seri beton (N = 19.098 profil, x1–x501)."
    r1 = [["Series", "N", "Images", "Gridlines", "ZW", "PW", "Mean / Max (µm)"]]
    for r in t1:
        r1.append([r["Series"], str(int(float(r["n_obs"]))), str(int(float(r["n_images"]))), str(int(float(r["n_gridlines"]))), str(int(float(r["n_zw"]))), str(int(float(r["n_pw"]))), f"{_fmt(r['man_mean_um'],1)} / {_fmt(r['man_max_um'],1)}"])
    tables["T1"] = (cap1, r1, [1.6, 0.65, 0.55, 0.7, 0.6, 0.65, 1.3], True)

    cap2 = "Table 2. Permanent 32-model registry categories and participation across outer evaluation tracks." if lang == "en" else "Tabel 2. Kategori registri permanen 32 model dan partisipasi pada jalur evaluasi luar."
    r2 = [["Category (IDs)", "Reg.", "3-Fold", "5-Fold", "LOSO", "Ref."]]
    cats: dict[str, list[dict[str, str]]] = {}
    for r in t2:
        cats.setdefault(r["category"], []).append(r)
    cat_labels = {
        "classical_boosting": "Classical ML (ML01–07)",
        "tabular_deep_learning": "Tabular DL (DL01–05)",
        "tabular_foundation": "Foundation (FM01–04)",
        "spatial_signal": "Spatial Signal (SG01–06)",
        "hybrid_custom": "Hybrid/Custom (HY01–05)",
        "reference_comparators": "Ref/Basic (RF01–05)",
    }
    for ck, g in cats.items():
        r2.append([cat_labels.get(ck, ck), str(len(g)), str(sum(x["in_primary_3fold"].lower() == "true" for x in g)), str(sum(x["in_5fold_sensitivity"].lower() == "true" for x in g)), str(sum(x["in_loso"].lower() == "true" for x in g)), str(sum(x["reference_track"].lower() == "true" for x in g))])
    r2.append(["Total (32 permanent IDs)", "32", "14", "6", "5", "3"])
    tables["T2"] = (cap2, r2, [1.8, 0.5, 0.55, 0.55, 0.55, 0.5], False)

    cap3 = "Table 3. Complete primary 3-fold Protocol B benchmark across all 22 unique pipelines (N = 19,098; raw predictions; µm). * = 2D Pareto frontier (raw CLEAN MAE vs raw Mean Corrupted MAE)." if lang == "en" else "Tabel 3. Tolok ukur lengkap Protocol B 3-fold untuk seluruh 22 pipeline unik (N = 19.098; prediksi mentah; µm). * = batas Pareto 2D (MAE CLEAN mentah vs MAE terkorupsi rata-rata mentah)."
    r3 = [["Pipeline", "CLEAN MAE", "RMSE", "CCC", "MeanCorr MAE", "Worst MAE (Cond)", "2D Pareto"]]
    for r in t3:
        star = "Yes*" if str(r["is_pareto_c_integrated"]).lower() == "true" else "No"
        r3.append([r["readable_name"], _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_clean_rmse_um"], 2), _fmt(r["raw_clean_ccc"], 4), _fmt(r["raw_mean_corrupted_mae_um"], 3), f"{_fmt(r['raw_worst_condition_mae_um'], 2)} ({r['raw_worst_condition_id'].split('_')[0]})", star])
    tables["T3"] = (cap3, r3, [2.1, 0.75, 0.6, 0.65, 0.85, 1.05, 0.6], True)

    cap4 = "Table 4. Canonical representation (RP00–RP05), training-only augmentation (AU00–AU04), and HY03 v1.1 configurations." if lang == "en" else "Tabel 4. Definisi kanonik representasi (RP00–RP05), augmentasi khusus pelatihan (AU00–AU04), dan konfigurasi HY03 v1.1."
    r4 = [["Code", "Category", "Dim/Params", "Frozen Canonical Definition"]]
    for r in t4:
        r4.append([r["code"], r["category"], r["dim"], r["definition"]])
    tables["T4"] = (cap4, r4, [0.65, 0.95, 0.9, 4.1], True)

    cap5 = "Table 5. Five-fold sensitivity (10 full + partial FM03 4/5 folds; no accepted E06) and 4-Series LOSO (8 full pipelines) MAE (µm)." if lang == "en" else "Tabel 5. Sensitivitas 5-fold (10 penuh + FM03 parsial 4/5 fold; tanpa E06) dan LOSO 4-Seri (8 pipeline penuh) MAE (µm)."
    r5 = [["Track", "Pipeline", "Folds", "N", "CLEAN MAE", "MeanCorr MAE", "Worst MAE"]]
    for r in t5:
        r5.append(["5-Fold" if "5Fold" in r["track"] else "LOSO", r["readable_name"], str(int(float(r["n_folds"]))), str(int(float(r["n_obs"]))), _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_mean_corrupted_mae_um"], 3), _fmt(r["raw_worst_condition_mae_um"], 2)])
    tables["T5"] = (cap5, r5, [0.65, 2.15, 0.5, 0.65, 0.85, 0.9, 0.8], True)

    cap6 = "Table 6. Qualified historical Reference Track stored outputs (N = 19,098; RF03 AED reproduction failed; RF05 prospective primary blocked)." if lang == "en" else "Tabel 6. Keluaran tersimpan Reference Track historis berkualifikasi (N = 19.098; reproduksi RF03 AED gagal; RF05 prospektif diblokir)."
    r6 = [["Reference", "N", "CLEAN MAE", "RMSE", "CCC", "ZW / PW MAE", "Provenance Qualification"]]
    for r in t6:
        nm = "RF03 Stored AEDwidth" if "RF03" in r["reference_id"] else "RF04 Stored DLMwidth"
        prov = "Prospective V2 repro failed (295 mismatches)" if "RF03" in r["reference_id"] else "Historical stored column only; no corruption eval"
        r6.append([nm, "19,098", _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_clean_rmse_um"], 2), _fmt(r["raw_clean_ccc"], 4), f"{_fmt(r['raw_zw_clean_mae_um'],2)} / {_fmt(r['raw_pw_clean_mae_um'],2)}", prov])
    tables["T6"] = (cap6, r6, [1.25, 0.6, 0.75, 0.6, 0.65, 1.0, 1.75], True)

    cap7 = "Table 7. Exact seven statistical endpoints (D-031H; M08C 10,000 Series-stratified image-cluster draws, observation-pooled; raw µm)." if lang == "en" else "Tabel 7. Tujuh titik akhir statistik eksak (D-031H; M08C 10.000 penarikan klaster-citra terstratifikasi-Seri, pooled observasi; µm mentah)."
    r7 = [["ID", "Model A - Model B (Objective)", "Obs Δ (µm)", "95% Marginal CI", "99.29% Bonferroni CI", "Disposition"]]
    ep_desc = {
        "C1a": "E06 - E01 (CLEAN MAE)",
        "C1b": "E06 - E01 (MeanCorr MAE)",
        "C2": "E06 - E07 (MeanCorr MAE)",
        "C3": "E05 - E01 (MeanCorr MAE)",
        "C4": "E10 - E07 (Worst-Cond MAE)",
        "C5": "E09 - E01 (MeanCorr ZW MAE)",
        "C6": "B09 - E01 (CLEAN MAE)",
    }
    for r in t7:
        if r["scheme"] != "STRATIFIED_SERIES_IMAGE_CLUSTER" or r["estimand"] != "OBSERVATION_POOLED":
            continue
        disp = "Entirely > 0" if r["bonf_dir"] == "ENTIRELY_ABOVE_ZERO" else ("Entirely < 0" if r["bonf_dir"] == "ENTIRELY_BELOW_ZERO" else "Includes 0")
        r7.append([r["endpoint_id"], ep_desc[r["endpoint_id"]], _fmt(r["observed_delta_um"], 4), f"[{_fmt(r['marg_lo'],4)}, {_fmt(r['marg_hi'],4)}]", f"[{_fmt(r['bonf_lo'],4)}, {_fmt(r['bonf_hi'],4)}]", disp])
    tables["T7"] = (cap7, r7, [0.4, 1.95, 0.8, 1.3, 1.35, 0.8], True)

    cap8 = "Table 8. Raw vs nonnegative postprocessing (max(0, y_raw)) and zero-width vs positive-width MAE (µm) for key pipelines." if lang == "en" else "Tabel 8. Perbandingan metrik mentah vs pasca-pemrosesan non-negatif (max(0, y_raw)) dan MAE lebar-nol vs lebar-positif (µm)."
    keep8 = {"ML01__RP00__AU00", "ML01__RP05__AU02", "HY03_SINGLE_RAW__RP00__AU04_UM01", "HY03_DUAL_CONCAT__RP05__AU04", "FM03__RP00__AU00", "DL03__RP05__AU03", "SG06__RP00__AU00"}
    r8 = [["Pipeline", "Neg%", "Raw/NN CLEAN", "Raw/NN MeanCorr", "ZW (Cl/Cr)", "PW (Cl/Cr)"]]
    for r in t8:
        if r["pipeline_id"] not in keep8:
            continue
        r8.append([r["readable_name"], f"{float(r['clean_neg_rate'])*100:.2f}%", f"{_fmt(r['raw_clean_mae_um'],3)} / {_fmt(r['nonneg_clean_mae_um'],3)}", f"{_fmt(r['raw_mean_corrupted_mae_um'],3)} / {_fmt(r['nonneg_mean_corrupted_mae_um'],3)}", f"{_fmt(r['raw_zw_clean_mae_um'],2)} / {_fmt(r['raw_zw_mean_corrupted_mae_um'],2)}", f"{_fmt(r['raw_pw_clean_mae_um'],2)} / {_fmt(r['raw_pw_mean_corrupted_mae_um'],2)}"])
    tables["T8"] = (cap8, r8, [1.85, 0.6, 1.1, 1.15, 0.95, 0.95], True)

    return tables


def _build_content(lang: str) -> dict[str, Any]:
    bib_rows = _read_csv(REF_DIR / "M09R_CITATION_VERIFICATION.csv")
    refs = []
    for r in bib_rows:
        doi = "" if not str(r.get("doi_or_url", "")).strip() else f" {r['doi_or_url']}"
        refs.append(f"{r['new_ref_id']} {r['authors']} ({int(float(r['year']))}). {r['title']}. {r['venue']}.{doi}")

    if lang == "en":
        meta = {
            "title": "Accuracy–Robustness Trade-offs in Concrete Crack-Width Estimation: A Multi-Paradigm AI Benchmark with Controlled Photometric Augmentation and Grouped Evaluation",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Master of Informatics Engineering, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Corresponding author: [Researcher Confirmation Required — email & ORCID pending researcher confirmation]",
            "highlights_heading": "H I G H L I G H T S",
            "highlights": [
                "• Grouped 3-fold, 5-fold, and 4-Series LOSO evaluation across 22 unique pipelines on 19,098 krkCMd brightness profiles.",
                "• Raw Extra Trees (E01: 14.799 µm) and TabICLv2 (B09: 14.959 µm) lead clean MAE but exceed 127 µm under P10 0.6x contrast.",
                "• Raw+SNV concatenation + contrast augmentation (E05) and HY03 Single Raw (E06) reduce mean corrupted MAE by 38.32% and 37.38%.",
                "• Paired image-cluster bootstrap (10,000 draws) bounds E05/E06 robustness gains away from zero under 99.29% Bonferroni intervals.",
            ],
            "keywords": "Concrete crack width; Photometric robustness; Tabular machine learning; TabICLv2; 1D convolutional neural network; Grouped cross-validation; Cluster bootstrap",
            "article_history": "M09-R Corrected Researcher-Review Manuscript v1.1 | Target Journal: [Researcher Confirmation Required]",
            "abstract": (
                "Automated concrete crack-width estimation models are routinely selected on unperturbed benchmark accuracy, leaving their sensitivity to photometric shifts poorly characterized. "
                "Using the krkCMd dataset (19,098 spatial brightness profiles x1–x501 across 36 images and four concrete Series, MANwidth reference 0.00–813.59 µm), we conduct a Series+Image grouped evaluation of 22 unique pipelines spanning 14 participating model IDs from a 32-ID registry, supplemented by 5-fold sensitivity, 4-Series Leave-One-Series-Out (LOSO) generalization, qualified historical Reference Track audits, and conditional paired image-cluster bootstrap uncertainty across seven pre-specified endpoints (C1a–C6; 10,000 Series-stratified draws). "
                "Under clean conditions, Extra Trees on raw profiles (E01) achieves 14.799 µm MAE (CCC = 0.9737) and TabICLv2 (B09) reaches 14.959 µm, outperforming the custom HY03 single-stream 1D-CNN (E06, fixed 50 epochs, 63,169 parameters, 18.941 µm) by +4.141 µm (99.29% Bonferroni interval [+2.717, +5.673] µm). "
                "However, across 16 synthetic profile perturbations (P01–P16), unenhanced E01 degrades to 39.046 µm mean corrupted MAE and 132.782 µm under 0.6x contrast reduction (P10). "
                "Training-only contrast augmentation paired with raw+SNV concatenation (1,002 features, E05) reduces mean corrupted MAE by 38.32% to 24.084 µm (C3 = -14.962 µm, 99.29% CI [-20.568, -9.772] µm), while HY03 E06 reaches 24.451 µm (-37.38%, C1b = -14.595 µm, 99.29% CI [-20.475, -9.258] µm). "
                "SNV normalization with mixed augmentation (E10) achieves the lowest worst-condition MAE (29.770 µm) at a clean-MAE cost of 25.571 µm. "
                "Across protocols, E06 versus E07 mean corrupted MAE (C2 = +0.295 µm, 99.29% CI [-0.740, +1.129] µm) reverses direction in LOSO (-0.639 µm observation-pooled), while stored historical DLMwidth (13.855 µm) and AEDwidth (34.054 µm) remain descriptive comparators due to non-equivalent provenance."
            ),
        }
        fig_caps = {
            1: "Figure 1. Representative zero-width and positive-width spatial brightness profiles (x1–x501, 0–255) from the krkCMd dataset (N = 19,098).",
            2: "Figure 2. Grouped evaluation and conditional cluster-bootstrap framework (Protocol A historical exploratory, Protocol B 3-fold primary, 5-fold sensitivity, and 4-Series LOSO).",
            3: "Figure 3. Canonical spatial representation definitions (RP00 raw, RP02 per-profile SNV, RP05 raw+SNV concatenation) and training-only augmentation vs held-out synthetic corruptions.",
            4: "Figure 4. HY03 v1.1 multiscale 1D-CNN architecture using standard non-dilated parallel convolutions (k = 3, 7, 15; d = 1), fixed adaptive-equivalent pooling [250, 8], single-stream E06 (63,169 params), and dual-gated E11 (132,481 params).",
            5: "Figure 5. Primary Protocol B 3-fold benchmark (raw CLEAN MAE vs raw Mean Corrupted MAE across 20 non-trivial pipelines; RF01 and RF02 omitted for scale).",
            6: "Figure 6. Two-dimensional accuracy–robustness Pareto frontier (raw CLEAN MAE vs raw Mean Corrupted MAE) with worst-condition MAE (W) annotated separately.",
            7: "Figure 7. Cross-protocol sensitivity of endpoints C1a–C6 across 3-fold, 5-fold (C1a/C1b/C2 unavailable due to absent E06), and LOSO.",
            8: "Figure 8. M08C conditional uncertainty intervals (95% marginal and 99.29% Bonferroni percentile intervals from 10,000 Series-stratified image-cluster draws).",
        }
        sections = [
            ("1. Introduction", [
                "Quantitative measurement of surface crack width in concrete structures is critical for durability assessment, serviceability monitoring, and self-healing evaluation [1–4]. Automated vision-based workflows reduce manual inspection effort and enable dense spatial profiling across structural elements [5–9]. The open krkCMd dataset [6] provides 19,098 one-dimensional spatial brightness profiles extracted across concrete specimens undergoing healing, paired with manual reference measurements (MANwidth) and historical automated outputs [5, 6].",
                "Despite strong clean-condition regression accuracy [10–14], machine learning models trained on unperturbed profiles can fail severely when brightness, contrast, gamma, noise, or blur conditions shift [15, 31]. Standard random row-wise splitting further masks fragility by leaking adjacent gridlines from the same image between training and test folds [34], while single aggregate error metrics obscure zero-width versus positive-width behavior and image-clustered uncertainty [35, 37].",
                "This study addresses the need for systematic comparison of diverse AI paradigms under shared grouped evaluation and controlled synthetic profile perturbations. Specifically, we evaluate conventional tree ensembles [15–19], tabular deep learning [20–23], tabular foundation models including TabICLv2 [24–26], adapted spatial signal regressors [27–30], and a custom multiscale 1D-CNN family (HY03) across six research questions: (RQ1) clean estimation performance, (RQ2) synthetic corruption robustness, (RQ3) representation and training-only augmentation trade-offs, (RQ4) HY03 vs enhanced tabular models, (RQ5) sensitivity to 5-fold and Leave-One-Series-Out (LOSO) splits, and (RQ6) conditional image-cluster uncertainty and qualified historical reference comparisons.",
            ]),
            ("2. Materials and Methods", [
                "2.1 Dataset and Hierarchical Structure. We use the raw krkCMd corpus [6] (SHA-256 verified, 19,098 rows, 510 columns). Each observation contains 501 spatial brightness features x1–x501 (0–255 intensity), manual reference MANwidth (0.00–813.59 µm; 4,900 exact zero-width and 14,198 positive-width rows), and historical reference columns AEDwidth and DLMwidth (excluded from model inputs) (Table 1, Figure 1). Observations are hierarchically grouped into four concrete Series, 36 Series+Image groups, 3,183 Gridlines, and six Stages (1–6) per Gridline. MANwidth is treated as a manual measurement reference subject to human measurement uncertainty.",
                "2.2 Permanent 32-Model Registry and Primary 22-Pipeline Roster. Thirty-two model IDs were pre-registered across classical ML (ML01–ML07), tabular deep learning (DL01–DL05), tabular foundation models (FM01–FM04, where FM03 is TabICLv2 [25] and FM01/FM02 are separate TabPFN candidates [24] blocked by licensing), spatial signal regressors (SG01–SG06, where SG06 is MultiROCKET-HYDRA Regression [28, 29], not a CNN), hybrid/custom models (HY01–HY05), and reference/basic comparators (RF01–RF05) (Table 2). After screening and hyperparameter optimization (95 configuration slots: 92 completed, 3 reused/duplicate), 22 unique pipelines spanning 14 distinct model IDs entered the primary Protocol B evaluation (Track I baselines B01–B13 and Track II enhancements E01–E11, with aliases E01=B01 and E02=B04).",
                "2.3 Grouped Evaluation Protocols and Synthetic Corruptions. Unlike historical exploratory Protocol A (12,216/3,060/3,822 with image overlap), Protocol B primary uses 3-fold Series+Image grouped cross-validation (held-out folds: 6,246 / 6,444 / 6,408 rows; 66 outer slots) [34]. Sensitivity is evaluated via 5-fold grouped CV (10 complete pipelines + partial 4/5-fold FM03; no accepted E06 predictions) and 4-Series LOSO (Protocol C, 8 complete pipelines) (Figure 2). Held-out test profiles are evaluated under CLEAN plus 16 deterministic synthetic perturbations (P01–P16) [31]: brightness shifts (P01 -20, P02 +20, P08 -40, P09 +40), contrast scaling (P03 0.8x, P04 1.2x, P10 0.6x), Gaussian noise (P05 sigma=5, P06 sigma=10), Gaussian smoothing (P07 sigma=1), gamma (P11 0.7, P12 1.5), illumination gradient (P13 +/-20), salt-and-pepper impulse noise (P14 p=0.02), 4x downsampling (P15), and combined contrast+brightness+noise (P16), assuming label preservation.",
                "2.4 Representations, Training-Only Augmentation, and HY03 Architecture. Six frozen representations are defined (Table 4, Figure 3): RP00 raw (501), RP01 mean-centered (501), RP02 per-profile Standard Normal Variate SNV(x) = (x - mean(x)) / max(std(x, ddof=0), 1e-8) [38] (501), RP03 first spatial derivative (501), RP04 Gaussian-smoothed derivative (501), and RP05 concatenation [RP00(x), RP02(x)] (1,002 features, retaining raw brightness/contrast alongside SNV; no L2 normalization or derivatives). Training-only augmentations (PCG64, 2x fitting rows = original + 1 augmented copy; no blur) comprise AU00 (none), AU01 (brightness U[-40, 40]), AU02 (contrast U[0.6, 1.4] around profile mean), AU03 (Gaussian noise sigma U[0, 10]), and AU04 (contrast -> brightness -> noise -> single [0, 255] clip). The HY03 v1.1 branch (61,056 params) applies three parallel standard convolutions (k=3, 7, 15; 1->16 channels; dilation=1; GELU), concatenation (48ch), Conv1d(48->64, k=5), MaxPool1d(2), Conv1d(64->64, k=3), a fixed non-trainable [250, 8] adaptive-average-equivalent pooling buffer (256 entries of 1/32), Flatten(512), and Linear(512->64) (Figure 4). E06 uses single-stream Raw + AU04_UM01 (fixed 50 epochs, 63,169 params); E11 uses V06 Dual Gated fusion g = sigmoid(FC128->64([h_raw, h_snv])) + AU04 (fixed 100 epochs, 132,481 params; retained historical display alias DUAL_CONCAT).",
                "2.5 Metrics, Reference Track, and Conditional Cluster Bootstrap. Primary rankings use raw predictions (MAE, RMSE, Lin's CCC [36]), with post-hoc nonnegative clipping y_nn = max(0, y_raw) reported separately. Historical stored columns AEDwidth (RF03) and DLMwidth (RF04) are audited descriptively; prospective RF03 V2 reproduction failed (analytical method, 295 mismatches, max 234.156 µm) and RF05 was blocked before fitting due to unresolved LR schedule identity. Conditional uncertainty (M08C) evaluates seven pre-specified endpoints (C1a–C6, signed A - B in µm, Table 7) via 10,000 Series-stratified paired Series+Image cluster bootstrap draws (plus 10,000 unstratified sensitivity draws) [35, 37], reporting marginal 95% and Bonferroni-adjusted 99.29% (1 - 0.05/7) percentile intervals without formal p-values or equivalence testing.",
            ]),
            ("3. Results", [
                "3.1 Primary Clean Accuracy and Synthetic Corruption Robustness. Across all 22 primary Protocol B pipelines (Table 3, Figure 5), Extra Trees Raw (E01/B01) achieves the lowest raw CLEAN MAE at 14.799 µm (RMSE 32.088 µm, CCC 0.9737), followed by Random Forest Raw (B02, 14.948 µm) and TabICLv2 Raw (B09, 14.959 µm), whereas HY03 E06 reaches 18.941 µm. Under P01–P16 corruptions, unenhanced E01 degrades to 39.046 µm mean corrupted MAE (132.782 µm under P10 0.6x contrast) and TabICLv2 B09 degrades to 41.685 µm (127.979 µm worst).",
                "3.2 Representations, Augmentation, HY03, and 2D Pareto Frontier. Training-only contrast augmentation with raw+SNV (E05) reduces mean corrupted MAE by 38.32% to 24.084 µm (worst 34.218 µm), and HY03 E06 reaches 24.451 µm (-37.38%, worst 34.725 µm). Pure SNV with mixed augmentation (E10) achieves the lowest worst-condition MAE (29.770 µm) at a CLEAN MAE cost of 25.571 µm, while Dual Gated HY03 E11 records 20.287 µm CLEAN / 26.021 µm mean corrupted. Six pipelines form the accepted two-dimensional Pareto frontier (raw CLEAN MAE vs raw Mean Corrupted MAE): E01/B01, B02, E03, E04, E06, and E05 (Figure 6).",
                "3.3 Raw vs Nonnegative Postprocessing and Zero-Width Regimes. Table 8 decomposes zero-width (ZW) and positive-width (PW) errors alongside nonnegative clipping. Contrary to raw-only assumptions, HY03 E06 produces 9.195% negative predictions on CLEAN (clipping shifts CLEAN MAE from 18.941 to 18.531 µm and mean corrupted from 24.451 to 24.005 µm), E11 produces 8.833% (20.287 -> 19.934 µm), B09 TabICLv2 produces 4.288% (14.959 -> 14.954 µm), and B11 MultiROCKET-HYDRA produces 11.111% (mean corrupted 50.594 -> 48.667 µm), whereas E01 and E05 maintain 0.00% negative predictions. E09 (RealMLP Raw+SNV Noise) achieves 8.609 µm CLEAN ZW MAE.",
                "3.4 Five-Fold Sensitivity, LOSO Heterogeneity, and Historical References. In 5-fold sensitivity (Table 5, Figure 7), E05 reduces mean corrupted MAE from 39.131 µm (E01) to 23.901 µm. FM03 TabICLv2 failed Fold 0 under G08 (0.1241 > 0.10 µm), leaving 4/5 folds (15,264 rows; 4,073 ZW): on matched 15,264-row common support, TabICLv2 minus Extra Trees CLEAN MAE is +0.4396 µm (15.5969 vs 15.1573 µm) compared with +0.3560 µm in restricted 3-fold (15.5172 vs 15.1613 µm) and +0.1596 µm in full 3-fold (N=19,098). HY03 E06 had five original 5-fold loader failures and failed bounded recovery. In 4-Series LOSO, C2 (E06 - E07 MeanCorr) reverses direction from +0.2946 µm (3-fold) to -0.6388 µm (LOSO obs-pooled) and -0.2231 µm (LOSO Series-balanced), while C5 Series-balanced is -3.5240 µm. Stored historical references (Table 6) record DLMwidth at 13.855 µm and AEDwidth at 34.054 µm CLEAN MAE.",
                "3.5 Conditional Statistical Uncertainty (C1a–C6). Under M08C paired image-cluster bootstrap (Table 7, Figure 8), four 99.29% Bonferroni intervals lie entirely on one side of zero: C1a (+4.141 [+2.717, +5.673] µm, E06 > E01 CLEAN), C1b (-14.595 [-20.475, -9.258] µm, E06 < E01 MeanCorr), C3 (-14.962 [-20.568, -9.772] µm, E05 < E01 MeanCorr), and C5 (-2.911 [-4.413, -1.763] µm, E09 < E01 MeanCorr ZW). Three adjusted intervals include zero—C2 (+0.295 [-0.740, +1.129] µm, E06 - E07 MeanCorr), C4 (-1.003 [-2.884, +1.315] µm, E10 - E07 Worst), and C6 (+0.160 [-0.396, +0.710] µm, B09 - E01 CLEAN)—indicating that the available evidence does not establish a clear direction of difference for those pairs.",
            ]),
            ("4. Discussion", [
                "Our findings demonstrate that conventional tree ensembles (E01, B02) and TabICLv2 (B09) are highly competitive on clean krkCMd profiles, challenging assumptions that custom 1D deep networks automatically dominate clean tabular profile regression [20, 25]. However, clean accuracy fails to predict robustness under synthetic contrast, brightness, and noise perturbations: E01 and B09 suffer >127 µm worst-case errors under 0.6x contrast (P10). Combining raw+SNV features with training-only contrast augmentation (E05) or training single-stream HY03 with mixed augmentation (E06) substantially improves robustness without sacrificing practical usefulness.",
                "Mechanistically, RP05 preserves raw intensity alongside per-profile SNV rather than removing all brightness and contrast information, while AU01–AU04 double the fitting sample count—meaning augmentation diversity and increased training exposure co-occur and cannot be fully isolated without dedicated update-matched controls. Similarly, E11 (Dual Gated, 100 epochs) differed from E06 (Single Raw, 50 epochs) in both architecture and training schedule, so E11's higher MAE does not prove dual-stream processing is unnecessary. Context-dependent ordering (e.g., C2 reversing in LOSO) and unequal provenance of stored DLM/AED references underscore the need for grouped multi-protocol evaluation.",
            ]),
            ("5. Limitations", [
                "Key limitations bound all interpretations: (1–5) single public dataset (N=19,098), only 4 Series and 36 image clusters with repeated Gridline/Stage observations and possible residual cross-image dependence; (6–10) manual reference MANwidth uncertainty, dataset-level candidate-selection dependence, historical Protocol A image overlap, prior exploratory test access, and overlapping CV training folds; (11–13) synthetic 1D profile perturbations (unknown real-world severity representativeness) assuming label preservation rather than physical re-imaging; (14–17) fixed-prediction bootstrap omitting model-refitting variability, post-descriptive endpoint specification, approximate percentile coverage, and finite tail resolution (no formal p-values or equivalence margins); (18–21) foundation-model pretraining overlap uncertainty, incomplete FM03 5-fold (Fold 0 G08 failure), absent HY03 5-fold coverage, and provisional infrastructure qualifications; (22–27) failed prospective RF03 AED reproduction, uncertain RF04 DLM provenance, blocked RF05 primary fitting, no external validation, no engineering safety certification, and incomplete historical dependency packaging.",
            ]),
            ("6. Conclusion", [
                "On krkCMd spatial brightness profiles, Extra Trees (E01) and TabICLv2 (B09) achieve competitive clean crack-width accuracy but degrade sharply under synthetic photometric corruptions. Training-only augmentation paired with raw+SNV representation (E05) or deterministic multiscale HY03 (E06) substantially improves mean corrupted MAE, with 99.29% Bonferroni conditional cluster-bootstrap intervals bounded away from zero for C1b, C3, and C5. Different error objectives favor different pipelines, alternative grouped splits reveal context-dependent ordering, and independent external datasets with measured physical acquisition perturbations remain essential future work.",
            ]),
        ]
        declarations = [
            ("CRediT Authorship Contribution Statement", "[Researcher Confirmation Required — confirm CRediT roles before submission]"),
            ("Declaration of Competing Interest", "[Researcher Confirmation Required — confirm competing-interest statement]"),
            ("Funding", "[Researcher Confirmation Required — specify funding/grant or confirm none]"),
            ("AI-Assisted Writing Disclosure", "[Researcher Confirmation Required — specify AI-assisted editorial tool disclosure]"),
            ("Data and Code Availability", "[Researcher Confirmation Required — confirm public release scope; krkCMd source dataset is available via [6]]"),
        ]
    else:
        meta = {
            "title": "Trade-off Akurasi dan Ketahanan dalam Estimasi Lebar Retak Beton: Benchmark AI Multiparadigma dengan Augmentasi Fotometrik Terkontrol dan Evaluasi Berkelompok",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Magister Teknik Informatika, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Penulis korespondensi: [Researcher Confirmation Required — email & ORCID menunggu konfirmasi peneliti]",
            "highlights_heading": "P O I N   U T A M A",
            "highlights": [
                "• Evaluasi berkelompok 3-fold, 5-fold, dan LOSO 4-Seri pada 22 pipeline unik dan 19.098 profil intensitas krkCMd.",
                "• Extra Trees mentah (E01: 14,799 µm) dan TabICLv2 (B09: 14,959 µm) unggul pada kondisi bersih namun >127 µm saat kontras 0,6x (P10).",
                "• Konkatenasi raw+SNV + augmentasi kontras (E05) dan HY03 Single Raw (E06) menurunkan MAE gangguan rata-rata sebesar 38,32% dan 37,38%.",
                "• Bootstrap klaster-citra berpasangan (10.000 penarikan) menjaga IK Bonferroni 99,29% untuk C1b, C3, dan C5 di bawah nol.",
            ],
            "keywords": "Lebar retak beton; Ketahanan fotometrik; Pembelajaran mesin tabular; TabICLv2; Jaringan saraf konvolusional 1D; Validasi silang berkelompok; Bootstrap klaster",
            "article_history": "Manuskrip Tinjauan Peneliti Terkoreksi M09-R v1.1 | Jurnal Target: [Researcher Confirmation Required]",
            "abstract": (
                "Model estimasi lebar retak beton otomatis umumnya dipilih berdasarkan akurasi kondisi tanpa gangguan, sehingga sensitivitasnya terhadap pergeseran fotometrik kurang terkarakterisasi. "
                "Menggunakan dataset krkCMd (19.098 profil intensitas spasial x1–x501 dari 36 citra dan empat Seri beton, acuan MANwidth 0,00–813,59 µm), kami mengevaluasi 22 pipeline unik (14 ID model berpartisipasi dari registri 32 ID) di bawah validasi silang berkelompok Series+Image, dilengkapi sensitivitas 5-fold, generalisasi Leave-One-Series-Out (LOSO), audit Reference Track historis berkualifikasi, serta ketidakpastian bersyarat bootstrap klaster-citra berpasangan pada tujuh titik akhir (C1a–C6; 10.000 penarikan terstratifikasi-Seri). "
                "Pada kondisi tanpa gangguan, Extra Trees profil mentah (E01) mencapai MAE 14,799 µm (CCC = 0,9737) dan TabICLv2 (B09) mencapai 14,959 µm, mengungguli CNN 1D multiskala HY03 aliran-tunggal (E06, 50 epoch tetap, 63.169 parameter, 18,941 µm) sebesar +4,141 µm (IK Bonferroni 99,29% [+2,717; +5,673] µm). "
                "Namun pada 16 perturbasi sintetis (P01–P16), E01 tanpa peningkatan memburuk menjadi MAE gangguan rata-rata 39,046 µm dan 132,782 µm pada kontras 0,6x (P10). "
                "Augmentasi kontras khusus data pelatihan dengan konkatenasi raw+SNV (1.002 fitur, E05) memangkas MAE gangguan rata-rata sebesar 38,32% menjadi 24,084 µm (C3 = -14,962 µm, IK 99,29% [-20,568; -9,772] µm), sementara HY03 E06 mencapai 24,451 µm (-37,38%, C1b = -14,595 µm, IK 99,29% [-20,475; -9,258] µm). "
                "Normalisasi SNV dengan augmentasi campuran (E10) meraih MAE kondisi terburuk terendah (29,770 µm) dengan biaya MAE bersih 25,571 µm. "
                "Lintas protokol, selisih MAE gangguan rata-rata E06 terhadap E07 (C2 = +0,295 µm, IK 99,29% [-0,740; +1,129] µm) berbalik arah pada LOSO (-0,639 µm pooled observasi), sedangkan DLMwidth (13,855 µm) dan AEDwidth (34,054 µm) historis tersimpan tetap bersifat pembanding deskriptif."
            ),
        }
        fig_caps = {
            1: "Gambar 1. Contoh representatif profil intensitas kecerahan spasial lebar-nol dan lebar-positif (x1–x501, 0–255) dari dataset krkCMd (N = 19.098).",
            2: "Gambar 2. Kerangka evaluasi berkelompok dan bootstrap klaster bersyarat (Protocol A historis, Protocol B 3-fold utama, sensitivitas 5-fold, dan LOSO 4-Seri).",
            3: "Gambar 3. Definisi kanonik representasi spasial (RP00 mentah, RP02 SNV per-profil, RP05 konkatenasi raw+SNV) serta skema augmentasi khusus pelatihan vs gangguan sintetis.",
            4: "Gambar 4. Arsitektur CNN 1D multiskala HY03 v1.1 dengan konvolusi paralel standar (k = 3, 7, 15; d = 1), pooling ekuivalen tetap [250, 8], aliran-tunggal E06 (63.169 parameter), dan dual-gated E11 (132.481 parameter).",
            5: "Gambar 5. Tolok ukur utama Protocol B 3-fold (MAE kondisi tanpa gangguan vs MAE kondisi gangguan rata-rata pada 20 pipeline non-trivial; RF01 dan RF02 dikecualikan demi keterbacaan skala).",
            6: "Gambar 6. Batas Pareto dua dimensi akurasi–ketahanan (MAE bersih mentah vs MAE gangguan rata-rata mentah) dengan anotasi terpisah MAE kondisi terburuk (W).",
            7: "Gambar 7. Sensitivitas lintas-protokol titik akhir C1a–C6 pada 3-fold, 5-fold (C1a/C1b/C2 tidak tersedia karena ketiadaan E06), dan LOSO.",
            8: "Gambar 8. Interval ketidakpastian bersyarat M08C (interval persentil marginal 95% dan Bonferroni 99,29% dari 10.000 penarikan klaster-citra terstratifikasi-Seri).",
        }
        sections = [
            ("1. Pendahuluan", [
                "Pengukuran kuantitatif lebar retak permukaan beton sangat penting untuk evaluasi durabilitas, kelayakan layan, dan pemantauan penyembuhan mandiri struktur [1–4]. Alur kerja berbasis visi otomatis mengurangi beban inspeksi manual dan memungkinkan pemrofilan spasial rapat [5–9]. Dataset terbuka krkCMd [6] menyediakan 19.098 profil intensitas kecerahan spasial satu dimensi beserta pengukuran acuan manual (MANwidth) dan keluaran metode terdahulu [5, 6].",
                "Meskipun akurasi regresi pada kondisi tanpa gangguan sangat tinggi [10–14], model pembelajaran mesin dapat mengalami degradasi tajam saat kondisi kecerahan, kontras, gamma, derau, atau kekaburan berubah [15, 31]. Pemisahan acak tingkat baris membocorkan garis kisi berdekatan dari citra yang sama [34], sedangkan metrik agregat tunggal menutupi perilaku lebar-nol dan ketidakpastian struktur klaster citra [35, 37].",
                "Studi ini menjawab kebutuhan perbandingan sistematis lintas paradigma AI di bawah evaluasi berkelompok bersama dan perturbasi profil sintetis terkontrol. Kami mengevaluasi ansambel pohon konvensional [15–19], pembelajaran dalam tabular [20–23], model fondasi tabular termasuk TabICLv2 [24–26], regresor sinyal spasial teradaptasi [27–30], dan keluarga CNN 1D multiskala kustom (HY03) pada enam pertanyaan penelitian (RQ1–RQ6).",
            ]),
            ("2. Bahan dan Metode", [
                "2.1 Dataset dan Struktur Hierarkis. Kami menggunakan korpus mentah krkCMd [6] (SHA-256 terverifikasi, 19.098 baris, 510 kolom) dengan 501 fitur intensitas spasial x1–x501 (0–255), acuan manual MANwidth (0,00–813,59 µm; 4.900 observasi lebar-nol dan 14.198 lebar-positif), serta kolom acuan historis AEDwidth dan DLMwidth yang tidak dimasukkan sebagai input (Tabel 1, Gambar 1). Data terkelompok dalam 4 Seri, 36 kelompok Series+Image, 3.183 Gridline, dan 6 Stage (1–6). MANwidth diposisikan sebagai pengukuran acuan manual dengan potensi ketidakpastian pengukuran.",
                "2.2 Registri Permanen 32 Model dan Daftar 22 Pipeline. Sebanyak 32 ID model didaftarkan pada kategori ML klasik (ML01–ML07), DL tabular (DL01–DL05), model fondasi tabular (FM01–FM04, dengan FM03 = TabICLv2 [25] dan FM01/FM02 kandidat TabPFN terpisah yang terhalang lisensi [24]), sinyal spasial (SG01–SG06, dengan SG06 = MultiROCKET-HYDRA Regression [28, 29], bukan CNN), hibrida/kustom (HY01–HY05), dan pembanding acuan (RF01–RF05) (Tabel 2). Sebanyak 22 pipeline unik (14 ID model berpartisipasi) masuk ke evaluasi utama Protocol B (B01–B13 dan E01–E11; alias E01=B01, E02=B04).",
                "2.3 Protokol Evaluasi Berkelompok dan Gangguan Sintetis. Berbeda dari Protocol A historis (12.216/3.060/3.822 dengan tumpang-tindih citra), Protocol B utama memakai CV berkelompok 3-fold berbasis Series+Image (6.246 / 6.444 / 6.408 baris; 66 slot) [34], dilengkapi sensitivitas 5-fold (10 pipeline penuh + FM03 parsial 4/5 fold; tanpa E06) dan LOSO 4-Seri (Protocol C, 8 pipeline penuh) (Gambar 2). Data uji dievaluasi pada CLEAN serta 16 gangguan sintetis deterministik (P01–P16) [31]: pergeseran kecerahan (P01 -20, P02 +20, P08 -40, P09 +40), penskalaan kontras (P03 0,8x, P04 1,2x, P10 0,6x), derau Gaussian (P05 sigma=5, P06 sigma=10), penghalusan Gaussian (P07 sigma=1), gamma (P11 0,7, P12 1,5), gradien iluminasi (P13 +/-20), derau impuls (P14 p=0,02), downsampling 4x (P15), dan kombinasi (P16), dengan asumsi label tetap.",
                "2.4 Representasi, Augmentasi Khusus Pelatihan, dan Arsitektur HY03. Enam representasi beku didefinisikan (Tabel 4, Gambar 3): RP00 mentah (501), RP01 pemusatan rata-rata (501), RP02 Standard Normal Variate per-profil SNV(x) = (x - mean(x)) / max(std(x, ddof=0), 1e-8) [38] (501), RP03 turunan spasial pertama (501), RP04 turunan berpenghalus Gaussian (501), dan RP05 konkatenasi [RP00(x), RP02(x)] (1.002 fitur yang mempertahankan informasi mentah bersama SNV; tanpa normalisasi L2 atau turunan). Augmentasi khusus pelatihan (PCG64, ekspansi 2x baris latih; tanpa blur) meliputi AU00 (tanpa augmentasi), AU01 (kecerahan U[-40, 40]), AU02 (kontras U[0,6, 1,4]), AU03 (derau Gaussian sigma U[0, 10]), dan AU04 (kontras -> kecerahan -> derau -> kliping [0, 255]). Cabang HY03 v1.1 (61.056 parameter) memakai tiga konvolusi paralel standar (k=3, 7, 15; 1->16; dilation=1; GELU), konkatenasi (48 kanal), Conv1d(48->64, k=5), MaxPool1d(2), Conv1d(64->64, k=3), buffer pooling ekuivalen tetap [250, 8] (256 entri 1/32, non-trainable), Flatten(512), dan Linear(512->64) (Gambar 4). E06 memakai aliran-tunggal Raw + AU04_UM01 (50 epoch tetap, 63.169 parameter); E11 memakai fusi V06 Dual Gated (100 epoch tetap, 132.481 parameter; alias tampilan historis DUAL_CONCAT).",
                "2.5 Metrik, Reference Track, dan Bootstrap Klaster Bersyarat. Peringkat utama memakai prediksi mentah (MAE, RMSE, CCC Lin [36]), sedangkan pasca-pemrosesan non-negatif y_nn = max(0, y_raw) dilaporkan terpisah. Kolom historis tersimpan AEDwidth (RF03) dan DLMwidth (RF04) diaudit secara deskriptif; reproduksi prospektif RF03 V2 gagal (metode analitik, 295 ketidakcocokan, maks 234,156 µm) dan RF05 terblokir sebelum pelatihan karena konflik jadwal LR. Ketidakpastian bersyarat (M08C) mengevaluasi tujuh titik akhir (C1a–C6, selisih bertanda A - B dalam µm, Tabel 7) melalui 10.000 penarikan bootstrap klaster Series+Image berpasangan terstratifikasi-Seri (plus 10.000 tak terstratifikasi) [35, 37] dengan interval persentil marginal 95% dan Bonferroni 99,29% tanpa uji hipotesis formal.",
            ]),
            ("3. Hasil", [
                "3.1 Akurasi Bersih Utama dan Ketahanan Gangguan Sintetis. Pada seluruh 22 pipeline Protocol B (Tabel 3, Gambar 5), Extra Trees mentah (E01/B01) meraih MAE kondisi tanpa gangguan terendah 14,799 µm (RMSE 32,088 µm, CCC 0,9737), diikuti Random Forest (B02, 14,948 µm) dan TabICLv2 (B09, 14,959 µm), sedangkan HY03 E06 mencapai 18,941 µm. Pada P01–P16, E01 memburuk ke MAE gangguan rata-rata 39,046 µm (132,782 µm pada P10 kontras 0,6x) dan TabICLv2 B09 memburuk ke 41,685 µm (127,979 µm terburuk).",
                "3.2 Representasi, Augmentasi, HY03, dan Batas Pareto 2D. Augmentasi kontras khusus pelatihan dengan raw+SNV (E05) memangkas MAE gangguan rata-rata sebesar 38,32% menjadi 24,084 µm (terburuk 34,218 µm), dan HY03 E06 mencapai 24,451 µm (-37,38%, terburuk 34,725 µm). SNV murni dengan augmentasi campuran (E10) meraih MAE kondisi terburuk terendah (29,770 µm) dengan biaya MAE bersih 25,571 µm, sementara HY03 Dual Gated E11 mencatat 20,287 µm bersih / 26,021 µm gangguan rata-rata. Enam pipeline membentuk batas Pareto dua dimensi (MAE bersih mentah vs MAE gangguan rata-rata mentah): E01/B01, B02, E03, E04, E06, dan E05 (Gambar 6).",
                "3.3 Metrik Mentah vs Pasca-Pemrosesan Non-Negatif dan Rezim Lebar-Nol. Tabel 8 merinci galat lebar-nol (ZW) vs lebar-positif (PW) dan kliping non-negatif. HY03 E06 menghasilkan 9,195% prediksi negatif pada CLEAN (kliping menggeser MAE bersih 18,941 -> 18,531 µm dan gangguan rata-rata 24,451 -> 24,005 µm), E11 menghasilkan 8,833% (20,287 -> 19,934 µm), B09 TabICLv2 4,288% (14,959 -> 14,954 µm), dan B11 MultiROCKET-HYDRA 11,111% (gangguan rata-rata 50,594 -> 48,667 µm), sedangkan E01 dan E05 mempertahankan 0,00% prediksi negatif. E09 meraih MAE CLEAN ZW 8,609 µm.",
                "3.4 Sensitivitas 5-Fold, Heterogenitas LOSO, dan Referensi Historis. Pada sensitivitas 5-fold (Tabel 5, Gambar 7), E05 menurunkan MAE gangguan rata-rata dari 39,131 µm (E01) menjadi 23,901 µm. FM03 TabICLv2 gagal pada Fold 0 di bawah gerbang G08 (0,1241 > 0,10 µm), menyisakan 4/5 fold (15.264 baris; 4.073 ZW): pada dukungan bersama 15.264 baris, selisih TabICLv2 minus Extra Trees adalah +0,4396 µm (15,5969 vs 15,1573 µm) dibanding +0,3560 µm pada 3-fold terbatas (15,5172 vs 15,1613 µm) dan +0,1596 µm pada 3-fold penuh (N=19.098). HY03 E06 mengalami lima kegagalan loader pada 5-fold. Pada LOSO 4-Seri, C2 (E06 - E07 MeanCorr) berbalik arah dari +0,2946 µm (3-fold) menjadi -0,6388 µm (LOSO pooled) dan -0,2231 µm (LOSO seimbang-Seri), sedangkan C5 seimbang-Seri adalah -3,5240 µm. Referensi historis tersimpan (Tabel 6) mencatat DLMwidth 13,855 µm dan AEDwidth 34,054 µm.",
                "3.5 Ketidakpastian Statistik Bersyarat (C1a–C6). Pada bootstrap klaster-citra M08C (Tabel 7, Gambar 8), empat interval Bonferroni 99,29% berada sepenuhnya di satu sisi nol: C1a (+4,141 [+2,717; +5,673] µm), C1b (-14,595 [-20,475; -9,258] µm), C3 (-14,962 [-20,568; -9,772] µm), dan C5 (-2,911 [-4,413; -1,763] µm). Tiga interval mencakup nol—C2 (+0,295 [-0,740; +1,129] µm), C4 (-1,003 [-2,884; +1,315] µm), dan C6 (+0,160 [-0,396; +0,710] µm)—yang berarti bukti tersedia belum menetapkan arah perbedaan yang tegas untuk pasangan tersebut.",
            ]),
            ("4. Pembahasan", [
                "Temuan kami menunjukkan bahwa ansambel pohon konvensional (E01, B02) dan TabICLv2 (B09) sangat kompetitif pada profil krkCMd tanpa gangguan [20, 25]. Namun akurasi bersih gagal memprediksi ketahanan terhadap gangguan fotometrik sintetis karena E01 dan B09 mengalami galat terburuk >127 µm pada kontras 0,6x (P10). Penggabungan fitur raw+SNV dengan augmentasi kontras khusus pelatihan (E05) atau pelatihan HY03 aliran-tunggal dengan augmentasi campuran (E06) meningkatkan ketahanan secara substansial.",
                "Secara mekanistik, RP05 mempertahankan intensitas mentah bersama SNV per-profil, sementara AU01–AU04 menggandakan jumlah baris pelatihan sehingga keragaman augmentasi dan paparan pelatihan terjadi bersamaan. Demikian pula, E11 (Dual Gated, 100 epoch) berbeda dari E06 (Single Raw, 50 epoch) dalam arsitektur maupun jadwal pelatihan sehingga selisihnya tidak membuktikan pemrosesan dua aliran tidak diperlukan. Pembalikan arah C2 pada LOSO dan keterbatasan provenans DLM/AED tersimpan menegaskan pentingnya evaluasi multiprotokol berkelompok.",
            ]),
            ("5. Keterbatasan", [
                "Seluruh interpretasi dibatasi oleh keterbatasan berikut: (1–5) satu dataset publik (N=19.098), hanya 4 Seri dan 36 klaster citra dengan pengulangan Gridline/Stage serta potensi dependensi antar-citra; (6–10) ketidakpastian pengukuran acuan manual MANwidth, dependensi pemilihan kandidat tingkat dataset, tumpang-tindih citra pada Protocol A historis, akses uji eksploratori terdahulu, dan tumpang-tindih set latih CV; (11–13) gangguan sintetis tingkat profil 1D (representativitas lapangan belum terukur) dengan asumsi pelestarian label; (14–17) bootstrap prediksi-tetap tanpa variabilitas pelatihan ulang, penetapan titik akhir pasca-akses deskriptif, cakupan persentil aproksimatif, dan resolusi ekor terbatas (tanpa uji signifikansi formal atau margin ekuivalensi); (18–21) ketidakpastian tumpang-tindih pra-pelatihan model fondasi, cakupan 5-fold FM03 tidak lengkap (kegagalan G08 Fold 0), ketiadaan cakupan 5-fold HY03, dan kualifikasi infrastruktur sementara; (22–27) gagalnya reproduksi RF03 AED, ketidakpastian provenans pelatihan RF04 DLM, terblokirnya RF05, ketiadaan validasi eksternal independen, ketiadaan sertifikasi keselamatan rekayasa, serta kelengkapan pengemasan dependensi historis.",
            ]),
            ("6. Kesimpulan", [
                "Pada profil intensitas spasial krkCMd, Extra Trees (E01) dan TabICLv2 (B09) memberikan estimasi kondisi bersih yang kompetitif tetapi merosot tajam di bawah gangguan fotometrik sintetis. Augmentasi khusus pelatihan dengan representasi raw+SNV (E05) atau HY03 multiskala deterministik (E06) memperbaiki MAE gangguan rata-rata secara substansial dengan interval Bonferroni 99,29% jauh dari nol pada C1b, C3, dan C5. Perbedaan objektif menghasilkan peringkat berbeda, evaluasi berkelompok alternatif menunjukkan urutan bergantung konteks, dan dataset eksternal independen dengan gangguan akuisisi fisik terukur tetap dibutuhkan pada penelitian lanjutan.",
            ]),
        ]
        declarations = [
            ("Pernyataan Kontribusi Penulis (CRediT)", "[Researcher Confirmation Required — konfirmasi peran CRediT sebelum pengajuan]"),
            ("Pernyataan Konflik Kepentingan", "[Researcher Confirmation Required — konfirmasi pernyataan konflik kepentingan]"),
            ("Pendanaan", "[Researcher Confirmation Required — cantumkan sumber pendanaan atau nyatakan tidak ada]"),
            ("Pengungkapan Penulisan Berbantuan AI", "[Researcher Confirmation Required — cantumkan pengungkapan alat bantu penulisan AI]"),
            ("Ketersediaan Data dan Kode", "[Researcher Confirmation Required — konfirmasi ruang lingkup rilis publik; dataset sumber krkCMd tersedia melalui [6]]"),
        ]
    return {"meta": meta, "fig_caps": fig_caps, "sections": sections, "declarations": declarations, "refs": refs, "tables": _build_word_tables(lang)}


def build_docx(lang: str, out_path: Path) -> dict[str, Any]:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(TEMPLATE_PATH, out_path)
    doc = docx.Document(str(out_path))
    body = doc._body._body
    content = _build_content(lang)
    meta = content["meta"]
    tabs = content["tables"]
    fcaps = content["fig_caps"]

    paras = doc.paragraphs
    _set_para(paras[1], meta["title"], size_pt=14.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=5)
    _set_para(paras[3], meta["authors"], size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=2)
    _set_para(paras[4], meta["affiliation"], size_pt=9.0, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=2)
    _set_para(paras[6], meta["corresponding"], size_pt=8.3, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=5)
    _set_para(paras[7], meta["highlights_heading"], size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2)
    for i in range(3):
        _set_para(paras[9 + i], meta["highlights"][i], size_pt=8.3, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=1)
    if len(meta["highlights"]) > 3:
        _insert_para_before(paras[12]._p, doc, meta["highlights"][3], style=paras[9].style, size_pt=8.3, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4)

    t0 = doc.tables[0]
    c_info = t0.cell(0, 0)
    c_info.text = ""
    _set_para(c_info.paragraphs[0], "A R T I C L E   I N F O", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    for lbl, val in [("Keywords:" if lang == "en" else "Kata kunci:", meta["keywords"]), ("Status:", meta["article_history"])]:
        _set_para(c_info.add_paragraph(), lbl, size_pt=8.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=1)
        _set_para(c_info.add_paragraph(), val, size_pt=7.7, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=3)

    c_abs = t0.cell(0, 1)
    c_abs.text = ""
    _set_para(c_abs.paragraphs[0], "A B S T R A C T", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    _set_para(c_abs.add_paragraph(), meta["abstract"], size_pt=8.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2)

    for rm_idx in [8, 5, 2, 0]:
        el = paras[rm_idx]._p
        el.getparent().remove(el)

    children = list(body)
    sect_idx = next(i for i, el in enumerate(children) if el.tag.endswith("}p") and el.find(f".//{qn('w:sectPr')}") is not None)
    final_sect = children[-1]
    assert final_sect.tag.endswith("}sectPr")
    for el in children[sect_idx + 1 : -1]:
        body.remove(el)

    fig_files = {
        1: FIG_DIR / "F1_dataset_spatial_profiles.png",
        2: FIG_DIR / "F2_grouped_evaluation_framework.png",
        3: FIG_DIR / "F3_representation_and_augmentation_schema.png",
        4: FIG_DIR / "F4_hy03_architecture.png",
        5: FIG_DIR / "F5_primary_clean_vs_corrupted.png",
        6: FIG_DIR / "F6_two_dimensional_pareto_frontier.png",
        7: FIG_DIR / "F7_cross_protocol_sensitivity.png",
        8: FIG_DIR / "F8_statistical_forest_plot.png",
    }

    for sec_idx, (sec_title, sec_paras) in enumerate(content["sections"], 1):
        _insert_para_before(final_sect, doc, sec_title, size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=7, space_after=3, keep_with_next=True)
        for p_idx, ptxt in enumerate(sec_paras, 1):
            _insert_para_before(final_sect, doc, ptxt, size_pt=9.0, space_after=3.5)
            if sec_idx == 2 and p_idx == 1:
                _insert_table_before(final_sect, doc, *tabs["T1"])
                _insert_figure_before(final_sect, doc, fig_files[1], fcaps[1], width_in=3.12, full_width=False)
            elif sec_idx == 2 and p_idx == 2:
                _insert_table_before(final_sect, doc, *tabs["T2"])
            elif sec_idx == 2 and p_idx == 3:
                _insert_figure_before(final_sect, doc, fig_files[2], fcaps[2], width_in=6.20, full_width=True)
            elif sec_idx == 2 and p_idx == 4:
                _insert_table_before(final_sect, doc, *tabs["T4"])
                _insert_figure_before(final_sect, doc, fig_files[3], fcaps[3], width_in=6.20, full_width=True)
                _insert_figure_before(final_sect, doc, fig_files[4], fcaps[4], width_in=6.20, full_width=True)
            elif sec_idx == 2 and p_idx == 5:
                _insert_table_before(final_sect, doc, *tabs["T7"])
            elif sec_idx == 3 and p_idx == 1:
                _insert_table_before(final_sect, doc, *tabs["T3"])
                _insert_figure_before(final_sect, doc, fig_files[5], fcaps[5], width_in=6.20, full_width=True)
            elif sec_idx == 3 and p_idx == 2:
                _insert_figure_before(final_sect, doc, fig_files[6], fcaps[6], width_in=3.12, full_width=False)
            elif sec_idx == 3 and p_idx == 3:
                _insert_table_before(final_sect, doc, *tabs["T8"])
            elif sec_idx == 3 and p_idx == 4:
                _insert_table_before(final_sect, doc, *tabs["T5"])
                _insert_table_before(final_sect, doc, *tabs["T6"])
                _insert_figure_before(final_sect, doc, fig_files[7], fcaps[7], width_in=3.12, full_width=False)
            elif sec_idx == 3 and p_idx == 5:
                _insert_figure_before(final_sect, doc, fig_files[8], fcaps[8], width_in=6.20, full_width=True)

    for decl_title, decl_body in content["declarations"]:
        _insert_para_before(final_sect, doc, decl_title, size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=5, space_after=2, keep_with_next=True)
        _insert_para_before(final_sect, doc, decl_body, size_pt=8.5, space_after=2.5)

    ref_heading = "References" if lang == "en" else "Daftar Pustaka"
    _insert_para_before(final_sect, doc, ref_heading, size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=2, keep_with_next=True)
    for rtxt in content["refs"]:
        _insert_para_before(final_sect, doc, rtxt, size_pt=7.8, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=1.5)

    doc.save(str(out_path))
    (V11_DIR / f"manuscript_text_{lang}_v1.1.json").write_text(json.dumps({"meta": meta, "sections": content["sections"], "declarations": content["declarations"]}, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"path": str(out_path.relative_to(REPO_ROOT)), "size_bytes": out_path.stat().st_size, "n_paragraphs": len(doc.paragraphs), "n_tables": len(doc.tables), "n_refs": len(content["refs"])}


def write_supplementary() -> str:
    SUPP_DIR.mkdir(parents=True, exist_ok=True)
    out = SUPP_DIR / "M09R_SUPPLEMENTARY_SCIENTIFIC_REPORT.md"
    t3 = _to_md(_read_csv(TAB_DIR / "T3_primary_22_pipeline_results.csv"))
    t5 = _to_md(_read_csv(TAB_DIR / "T5_five_fold_and_loso.csv"))
    t7 = _to_md(_read_csv(TAB_DIR / "T7_statistical_7endpoints.csv"))
    loso_ser = _to_md(_read_csv(RUN34_DIR / "final_sensitivity" / "M09_LOSO_ALL_ENDPOINTS_PER_SERIES.csv"))
    md = f"""# M09-R Supplementary Scientific Report (v1.1)

**Run ID:** `{RUN_DIR.name}`

## S1. Complete Primary 3-Fold Protocol B Results (22 Unique Pipelines)
{t3}

## S2. Five-Fold Sensitivity & LOSO Results
{t5}

## S3. LOSO Per-Series Breakdown (C1a–C6, Including C4 and C5)
{loso_ser}

## S4. M08C Cluster-Aware Bootstrap (All Schemes & Estimands)
{t7}

## S5. Supplementary Figures
- `SF1_raw_vs_nonnegative.png` / `.svg`
- `SF2_zw_pw_decomposition.png` / `.svg`
- `SF3_loso_per_series_c4_c5.png` / `.svg`
"""
    out.write_text(md, encoding="utf-8")
    return str(out.relative_to(REPO_ROOT))


def main() -> None:
    en_info = build_docx("en", V11_DIR / "krkCMd_paper_en_v1.1.docx")
    id_info = build_docx("id", V11_DIR / "krkCMd_paper_id_v1.1.docx")
    supp = write_supplementary()
    print(json.dumps({"en": en_info, "id": id_info, "supplementary": supp}, indent=2))


if __name__ == "__main__":
    main()
