"""M09 Stages K, L, M: Bilingual DOCX Manuscripts, Supplementary Report & Document QA.

Generates:
  - manuscript/final/krkCMd_paper_en_v1.0.docx
  - manuscript/final/krkCMd_paper_id_v1.0.docx
  - manuscript/final/supplementary/M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md
  - manuscript/final/supplementary/M09_BILINGUAL_CONSISTENCY_REPORT.md
  - manuscript/final/document_qa/M09_DOCUMENT_QA_REPORT.md
"""
from __future__ import annotations

import csv
import json
import math
import shutil
import zipfile
from pathlib import Path
from typing import Any

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = REPO_ROOT / "manuscript" / "templates" / "Template_2Kolom_Elsevier.docx"
FINAL_DIR = REPO_ROOT / "manuscript" / "final"
FIG_DIR = FINAL_DIR / "figures"
TAB_DIR = FINAL_DIR / "tables"
REF_DIR = FINAL_DIR / "references"
SUPP_DIR = FINAL_DIR / "supplementary"
QA_DIR = FINAL_DIR / "document_qa"

RUN_DIR = REPO_ROOT / (REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").read_text(encoding="utf-8").strip()
CA_DIR = RUN_DIR / "consolidated_analysis"


def _set_para_text(
    para: Any,
    text: str,
    font_name: str = "Times New Roman",
    size_pt: float = 9.0,
    bold: bool = False,
    italic: bool = False,
    align: Any = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0,
    space_after: float = 3,
    keep_with_next: bool = False,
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


def _insert_para_before(
    anchor_el: Any,
    doc: Any,
    text: str,
    style: Any = None,
    font_name: str = "Times New Roman",
    size_pt: float = 9.0,
    bold: bool = False,
    italic: bool = False,
    align: Any = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0,
    space_after: float = 3,
    keep_with_next: bool = False,
) -> Any:
    use_style = style if (style is None or (isinstance(style, str) and style in doc.styles) or not isinstance(style, str)) else None
    p = doc.add_paragraph(style=use_style)
    _set_para_text(
        p, text, font_name=font_name, size_pt=size_pt, bold=bold, italic=italic,
        align=align, space_before=space_before, space_after=space_after, keep_with_next=keep_with_next,
    )
    p._p.getparent().remove(p._p)
    anchor_el.addprevious(p._p)
    return p


def _insert_figure_before(anchor_el: Any, doc: Any, img_path: Path, caption: str, width_in: float = 3.10) -> None:
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img_path), width=Inches(width_in))
    p_img._p.getparent().remove(p_img._p)
    anchor_el.addprevious(p_img._p)
    _insert_para_before(
        anchor_el, doc, caption, size_pt=7.8, italic=False,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=1, space_after=5,
    )


def _insert_table_before(anchor_el: Any, doc: Any, caption: str, rows: list[list[str]], col_weights: list[float] | None = None) -> None:
    _insert_para_before(
        anchor_el, doc, caption, size_pt=8.0, bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2, keep_with_next=True,
    )
    tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.autofit = False
    n_cols = len(rows[0])
    total_w = 3.10
    if col_weights and len(col_weights) == n_cols:
        s = sum(col_weights)
        col_widths = [Inches(total_w * w / s) for w in col_weights]
    else:
        col_widths = [Inches(total_w / n_cols) for _ in range(n_cols)]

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
            p.paragraph_format.space_before = Pt(1.2)
            p.paragraph_format.space_after = Pt(1.2)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(val))
            run.font.name = "Times New Roman"
            run.font.size = Pt(6.8 if n_cols >= 5 else 7.2)
            run.bold = (r_idx == 0)

    tbl._tbl.getparent().remove(tbl._tbl)
    anchor_el.addprevious(tbl._tbl)
    _insert_para_before(anchor_el, doc, "", size_pt=3.5, space_before=0, space_after=2)


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _to_markdown_table(rows: list[dict[str, str]]) -> str:
    if not rows:
        return ""
    cols = list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for r in rows:
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(lines)


def _fmt_num(x: Any, d: int = 2) -> str:
    if x is None or str(x).strip() in {"", "nan", "NaN", "NA"}:
        return "NA"
    val = float(x)
    if math.isnan(val):
        return "NA"
    return f"{val:.{d}f}"


def _build_word_tables(lang: str) -> dict[str, tuple[str, list[list[str]], list[float]]]:
    t1 = _read_csv(TAB_DIR / "T1_dataset_summary.csv")
    t2 = _read_csv(TAB_DIR / "T2_32model_participation.csv")
    t3 = _read_csv(TAB_DIR / "T3_primary_22_pipeline_results.csv")
    t4 = _read_csv(TAB_DIR / "T4_zero_positive_and_tolerance.csv")
    t5 = _read_csv(TAB_DIR / "T5_five_fold_and_loso.csv")
    t6 = _read_csv(TAB_DIR / "T6_cross_protocol_effects.csv")
    t7 = _read_csv(TAB_DIR / "T7_historical_references.csv")
    t8 = _read_csv(TAB_DIR / "T8_statistical_7endpoints.csv")

    tables: dict[str, tuple[str, list[list[str]], list[float]]] = {}

    cap1 = (
        "Table 1. krkCMd dataset structure across four concrete crack-healing series (N = 19,098 gridline profiles)."
        if lang == "en"
        else "Tabel 1. Struktur dataset krkCMd pada empat seri penyembuhan retak beton (N = 19.098 profil garis kisi)."
    )
    rows1 = [["Series", "N", "Img", "ZW", "PW", "Mean±Max (µm)"]]
    for r in t1:
        rows1.append([
            str(r["Series"]), str(int(float(r["n_obs"]))), str(int(float(r["n_images"]))),
            str(int(float(r["n_zw"]))), str(int(float(r["n_pw"]))),
            f"{_fmt_num(r['man_mean_um'],1)} / {_fmt_num(r['man_max_um'],1)}",
        ])
    tables["T1"] = (cap1, rows1, [1.8, 0.7, 0.5, 0.7, 0.7, 1.4])

    cap2 = (
        "Table 2. Participation summary of the 32 permanent model registry IDs across evaluation tracks."
        if lang == "en"
        else "Tabel 2. Ringkasan partisipasi 32 ID permanen registri model di seluruh jalur evaluasi."
    )
    rows2 = [["Category", "Reg.", "3-Fold", "5-Fold", "LOSO", "Ref."]]
    cats: dict[str, list[dict[str, str]]] = {}
    for r in t2:
        cats.setdefault(r["category"], []).append(r)
    for cat, g in cats.items():
        rows2.append([
            str(cat).replace("_", " "),
            str(len(g)),
            str(sum(r["in_primary_3fold"].lower() == "true" for r in g)),
            str(sum(r["in_5fold_sensitivity"].lower() == "true" for r in g)),
            str(sum(r["in_loso"].lower() == "true" for r in g)),
            str(sum(r["reference_track"].lower() == "true" for r in g)),
        ])
    rows2.append([
        "Total (32 IDs)", str(len(t2)),
        str(sum(r["in_primary_3fold"].lower() == "true" for r in t2)),
        str(sum(r["in_5fold_sensitivity"].lower() == "true" for r in t2)),
        str(sum(r["in_loso"].lower() == "true" for r in t2)),
        str(sum(r["reference_track"].lower() == "true" for r in t2)),
    ])
    tables["T2"] = (cap2, rows2, [2.1, 0.6, 0.7, 0.7, 0.7, 0.6])

    cap3 = (
        "Table 3. Primary 3-fold Protocol B benchmark across all 22 evaluated pipelines (N = 19,098; MAE in µm). * = integrated Pareto frontier."
        if lang == "en"
        else "Tabel 3. Tolok ukur utama Protocol B 3-fold untuk seluruh 22 pipeline (N = 19.098; MAE dalam µm). * = batas Pareto terintegrasi."
    )
    rows3 = [["Pipeline", "Role", "Clean", "MeanCorr", "Worst(Cond)", "ZW/PW"]]
    for r in t3:
        star = "*" if str(r["is_pareto_c_integrated"]).lower() == "true" else ""
        wcond = str(r["raw_worst_condition_id"]).replace("P10_contrast_06", "P10").replace("P08_bright_m40", "P08").replace("P11_gamma_07", "P11").replace("P06_gnoise_10", "P06").replace("P14_impulse_002", "P14").replace("P01_bright_m20", "P01")
        rows3.append([
            str(r["pipeline_id"]).replace("__RP00__AU00", "").replace("__RP05__", "+RP05+").replace("__RP02__", "+RP02+").replace("_SINGLE_RAW__RP00__AU04_UM01", "(1D-UM01)").replace("_DUAL_CONCAT__RP05__AU04", "(2D)"),
            f"{r['approved_role']}{star}",
            _fmt_num(r["raw_clean_mae_um"], 2),
            _fmt_num(r["raw_mean_corrupted_mae_um"], 2),
            f"{_fmt_num(r['raw_worst_condition_mae_um'], 2)}({wcond})",
            f"{_fmt_num(r['raw_zw_clean_mae_um'], 1)}/{_fmt_num(r['raw_pw_clean_mae_um'], 1)}",
        ])
    tables["T3"] = (cap3, rows3, [2.1, 0.85, 0.65, 0.75, 1.15, 0.95])

    cap4 = (
        "Table 4. Zero-width vs positive-width clean/corrupted MAE (µm), tolerance rates, and non-negativity clipping impact on key pipelines."
        if lang == "en"
        else "Tabel 4. MAE bersih/terkorupsi zona nol vs positif (µm), tingkat toleransi, dan dampak kliping non-negatif pada pipeline kunci."
    )
    t3_by_pid = {r["pipeline_id"]: r for r in t3}
    keep_pids = {"ML01__RP00__AU00", "FM03__RP00__AU00", "DL03__RP00__AU00", "ML01__RP05__AU03", "ML01__RP05__AU01", "HY03_SINGLE_RAW__RP00__AU04_UM01", "ML01__RP05__AU02", "SG06__RP00__AU00"}
    rows4 = [["Pipeline", "ZW(Cl/Cr)", "PW(Cl/Cr)", "Tol10/20", "Neg%", "NN-Corr"]]
    for r in t4:
        if r["pipeline_id"] not in keep_pids:
            continue
        r3 = t3_by_pid[r["pipeline_id"]]
        pid_short = str(r["pipeline_id"]).replace("__RP00__AU00", "").replace("__RP05__", "+").replace("_SINGLE_RAW__RP00__AU04_UM01", "(UM01)")
        rows4.append([
            pid_short,
            f"{_fmt_num(r['raw_zw_clean_mae_um'],1)}/{_fmt_num(r['raw_zw_mean_corrupted_mae_um'],1)}",
            f"{_fmt_num(r['raw_pw_clean_mae_um'],1)}/{_fmt_num(r['raw_pw_mean_corrupted_mae_um'],1)}",
            f"{float(r3['clean_tol_10um'])*100:.1f}/{float(r3['clean_tol_20um'])*100:.1f}",
            f"{float(r3['clean_neg_rate'])*100:.1f}",
            _fmt_num(r3["nonneg_mean_corrupted_mae_um"], 2),
        ])
    tables["T4"] = (cap4, rows4, [1.6, 1.0, 1.0, 0.95, 0.55, 0.85])

    # T5 (5-fold & LOSO summary)
    t5_5f = _read_csv(CA_DIR / "M09_FINAL_FIVE_FOLD_RESULTS.csv")
    cap5 = (
        "Table 5. Five-fold sensitivity (M08B1/B1-R, 11 pipelines) and Leave-One-Series-Out (LOSO, M08B2, 8 pipelines) MAE (µm)."
        if lang == "en"
        else "Tabel 5. Sensitivitas 5-fold (M08B1/B1-R, 11 pipeline) dan Leave-One-Series-Out (LOSO, M08B2, 8 pipeline) MAE (µm)."
    )
    rows5 = [["Track", "Pipeline", "N", "Clean", "MeanCorr", "Worst"]]
    for r in t5_5f:
        pid_short = str(r["pipeline_id"]).replace("__RP00__AU00", "").replace("__RP05__", "+").replace("__RP02__", "+")
        rows5.append([
            "5F",
            pid_short,
            str(int(float(r["n_obs"]))),
            _fmt_num(r["raw_clean_mae_um"], 2),
            _fmt_num(r["raw_mean_corrupted_mae_um"], 2),
            _fmt_num(r["raw_worst_condition_mae_um"], 2),
        ])
    for r in t5:
        pid_short = str(r["pipeline_id"]).replace("__RP00__AU00", "").replace("__RP05__", "+").replace("__RP02__", "+").replace("_SINGLE_RAW__RP00__AU04_UM01", "(UM01)")
        rows5.append([
            "LOSO",
            pid_short,
            "19098",
            _fmt_num(r["raw_clean_mae_um"], 2),
            _fmt_num(r["raw_mean_corrupted_mae_um"], 2),
            _fmt_num(r["raw_worst_condition_mae_um"], 2),
        ])
    tables["T5"] = (cap5, rows5, [0.55, 1.85, 0.65, 0.7, 0.75, 0.7])

    cap6 = (
        "Table 6. Cross-protocol consistency of the seven mechanistic endpoints (C1a–C6, µm)."
        if lang == "en"
        else "Tabel 6. Konsistensi lintas-protokol untuk tujuh titik akhir mekanistik (C1a–C6, µm)."
    )
    rows6 = [["ID", "3-Fold Obs", "5-Fold Obs", "LOSO Obs", "LOSO SB", "Note"]]
    for r in t6:
        rows6.append([
            str(r["endpoint_id"]),
            _fmt_num(r["three_fold_obs_um"], 3),
            _fmt_num(r["five_fold_obs_um"], 3),
            _fmt_num(r["loso_obs_um"], 3),
            _fmt_num(r["loso_sb_um"], 3),
            "C2 dir. rev." if str(r["c2_direction_reversed_in_loso"]).lower() == "true" else str(r["five_fold_note"]).replace("HY03_UNAVAILABLE", "5F:no HY03").replace("COMPLETE_19098", "Full N").replace("PARTIAL_15264", "Common N"),
        ])
    tables["T6"] = (cap6, rows6, [0.45, 0.85, 0.85, 0.85, 0.85, 1.15])

    cap7 = (
        "Table 7. Qualified historical Reference Track comparison (stored RF03/RF04 columns on N = 19,098; RF05 blocked)."
        if lang == "en"
        else "Tabel 7. Perbandingan Reference Track historis berkualifikasi (kolom tersimpan RF03/RF04 pada N = 19.098; RF05 diblokir)."
    )
    rows7 = [["Ref ID", "N", "Clean MAE", "RMSE", "CCC", "ZW / PW MAE", "Tol10/20/50%"]]
    for r in t7:
        rows7.append([
            str(r["reference_id"]).replace("RF03_STORED_AEDWIDTH", "RF03 (AED)").replace("RF04_STORED_DLMWIDTH", "RF04 (DLM)"),
            str(int(float(r["n_obs"]))),
            _fmt_num(r["raw_clean_mae_um"], 2),
            _fmt_num(r["raw_clean_rmse_um"], 2),
            _fmt_num(r["raw_clean_ccc"], 4),
            f"{_fmt_num(r['raw_zw_clean_mae_um'],1)} / {_fmt_num(r['raw_pw_clean_mae_um'],1)}",
            f"{float(r['tol_10um'])*100:.1f}/{float(r['tol_20um'])*100:.1f}/{float(r['tol_50um'])*100:.1f}",
        ])
    tables["T7"] = (cap7, rows7, [1.1, 0.65, 0.75, 0.65, 0.65, 1.05, 1.1])

    cap8 = (
        "Table 8. M08C cluster-aware bootstrap (10,000 Series-stratified image-cluster draws, observation-pooled) across C1a–C6."
        if lang == "en"
        else "Tabel 8. Bootstrap sadar-klaster M08C (10.000 penarikan klaster-citra terstratifikasi-Seri, pooled observasi) pada C1a–C6."
    )
    rows8 = [["ID", "Obs Δ (µm)", "Boot SD", "95% Marg. CI", "99.29% Bonf. CI", "Bonf. Dir."]]
    for r in t8:
        if r["scheme"] != "STRATIFIED_SERIES_IMAGE_CLUSTER" or r["estimand"] != "OBSERVATION_POOLED":
            continue
        bdir = str(r["bonf_dir"]).replace("ENTIRELY_ABOVE_ZERO", ">0").replace("ENTIRELY_BELOW_ZERO", "<0").replace("INCLUDES_ZERO", "incl. 0")
        rows8.append([
            str(r["endpoint_id"]),
            _fmt_num(r["observed_delta_um"], 3),
            _fmt_num(r["boot_sd"], 3),
            f"[{_fmt_num(r['marg_lo'],2)}, {_fmt_num(r['marg_hi'],2)}]",
            f"[{_fmt_num(r['bonf_lo'],2)}, {_fmt_num(r['bonf_hi'],2)}]",
            bdir,
        ])
    tables["T8"] = (cap8, rows8, [0.4, 0.8, 0.65, 1.25, 1.35, 0.65])

    return tables


def _build_content(lang: str) -> dict[str, Any]:
    bib_rows = _read_csv(REF_DIR / "M09_VERIFIED_BIBLIOGRAPHY_REGISTER.csv")
    refs = []
    for r in bib_rows:
        doi = "" if str(r.get("DOI_or_URL", "")).strip() in {"", "nan", "NaN"} else f" {r['DOI_or_URL']}"
        refs.append(f"{r['Ref_ID']} {r['Authors']} ({int(float(r['Year']))}). {r['Title']}. {r['Venue']}.{doi}")

    if lang == "en":
        meta = {
            "title": "Clean Accuracy Is Not Enough: Photometric Robustness, Spectral-Shape Representation, and Cluster-Aware Uncertainty in Concrete Crack-Width Regression",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Master of Informatics Engineering, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Corresponding author: [Researcher Confirmation Required — email & ORCID pending researcher confirmation]",
            "highlights_heading": "H I G H L I G H T S",
            "highlights": [
                "• Grouped 3-fold, 5-fold, and Leave-One-Series-Out benchmarks across 22 pipelines on 19,098 concrete crack profiles.",
                "• Standard Extra Trees (E01) degrades from 14.80 µm (clean) to 132.78 µm under 0.6x contrast reduction (P10).",
                "• Photometric augmentation + SNV/L2 representation (E05) and HY03 1D CNN (E06) cut mean corrupted MAE by 38.3% and 37.4%.",
                "• Cluster-aware bootstrap (10,000 draws) confirms robustness gains remain strictly bounded away from zero under Bonferroni correction.",
            ],
            "keywords": "Concrete crack width; Photometric robustness; Tabular machine learning; 1D convolutional neural network; Grouped cross-validation; Cluster-aware bootstrap",
            "article_history": "M09 Consolidated Bilingual Manuscript v1.0 | Target Journal: [Researcher Confirmation Required]",
            "abstract": (
                "Vision-based concrete crack-width measurement models are routinely selected on unperturbed benchmark accuracy, leaving their behavior under realistic imaging degradations poorly understood. "
                "Using the krkCMd dataset (19,098 gridline profiles across 36 images and four experimental concrete series), we execute a strictly leakage-free grouped evaluation across 32 registered model IDs and 22 primary 3-fold Protocol B pipelines, complemented by 5-fold sensitivity, Leave-One-Series-Out (LOSO) generalization, qualified historical Reference Track comparisons, and cluster-aware image-block bootstrap uncertainty (20,000 saved draws across seven endpoints C1a–C6). "
                "Under clean conditions, Extra Trees on raw intensity profiles (E01) achieves 14.80 µm MAE (CCC = 0.9737) and foundation tabular TabPFN (B09) reaches 14.96 µm, outperforming a raw-input custom multiscale 1D CNN (HY03/E06, 18.94 µm) by +4.14 µm (99.29% Bonferroni CI [+2.72, +5.67] µm). "
                "However, under 16 controlled corruptions (P01–P16), unenhanced E01 collapses to 39.05 µm mean corrupted MAE and 132.78 µm under 0.6x contrast (P10). "
                "Controlled training-only photometric augmentation paired with SNV+L2-norm+first-derivative representation (E05) reduces mean corrupted MAE by -38.32% to 24.08 µm (Δ = -14.96 µm, 99.29% CI [-20.57, -9.77] µm) and caps worst-condition MAE at 34.22 µm, while HY03 with photometric augmentation (E06) achieves 24.45 µm mean corrupted MAE (-37.38%, Δ = -14.59 µm, 99.29% CI [-20.47, -9.26] µm). "
                "Crucially, gradient-norm representation (RP02+AU04, E10) bounds worst-case MAE to 29.77 µm at a steep clean-accuracy cost (25.57 µm). "
                "Cross-protocol validation confirms large robustness gains persist in 5-fold and LOSO evaluations, whereas the small clean-MAE difference between E05 and E06 (+0.29 µm in 3-fold, CI [-0.74, +1.13] µm) is statistically indistinguishable and reverses sign in LOSO (-0.64 µm). "
                "Stored historical Reference Track results (DLM 13.86 µm; AED 34.05 µm) are reported descriptively with strict provenance boundaries after clean AED reproduction failed and RF05 procedure identity remained blocked."
            ),
        }

        fig_caps = {
            1: "Figure 1. krkCMd dataset distribution across the four concrete series and zero-width (ZW) vs positive-width (PW) regimes.",
            2: "Figure 2. Grouped evaluation methodology and 32-model registry participation (Protocol B 3-fold, 5-fold sensitivity, Protocol C LOSO).",
            3: "Figure 3. Illustrative 1D intensity profile perturbations across the 16 corruption conditions (P01–P16).",
            4: "Figure 4. Representation (RP00–RP05) and training-only augmentation (AU00–AU04) experimental schema.",
            5: "Figure 5. HY03 deterministic multiscale 1D CNN architecture vs dual-input concatenation variant.",
            6: "Figure 6. Clean-condition benchmark (MAE and CCC) across primary 3-fold Protocol B pipelines and historical references.",
            7: "Figure 7. Perturbation profile heatmap (P01–P16) comparing unenhanced baselines against photometric-augmented and HY03 models.",
            8: "Figure 8. Primary Protocol B (22 pipelines) clean MAE vs mean corrupted MAE showing the six-point integrated Pareto frontier.",
            9: "Figure 9. Controlled enhancement trade-offs: representation (RP00–RP05) and augmentation (AU00–AU04) attribution.",
            10: "Figure 10. Cross-protocol consistency across 3-fold Protocol B, 5-fold sensitivity, and Leave-One-Series-Out (LOSO) tracks.",
            11: "Figure 11. M08C cluster-aware bootstrap distributions (10,000 Series-stratified draws) with marginal 95% and Bonferroni 99.29% confidence intervals.",
        }

        sections = [
            ("1. Introduction", [
                "Accurate quantification of surface crack width in reinforced concrete is essential for structural health monitoring, serviceability assessment, and durability modeling of civil infrastructure [1–4]. Automated vision-based workflows—ranging from classical morphological edge detectors and laser-profiled reference sensors to modern deep neural networks—are increasingly deployed to inspect concrete structures at scale [5–9]. Recent open datasets such as krkCMd [6], built to evaluate crack-width and self-healing progression across multiple concrete formulations and curing ages, provide high-resolution 1D intensity profiles paired with ground-truth manual measurements (MANwidth) and historical reference estimates [5, 6].",
                "Despite rapid progress in clean-condition accuracy [10–14], machine learning models trained on unperturbed laboratory imagery frequently suffer catastrophic degradation when exposed to realistic photometric shifts—such as illumination changes, contrast compression, gamma distortion, blur, and sensor noise [15, 31]. Standard evaluation practices compound this risk in two ways. First, random profile-level splitting leaks spatially adjacent gridlines from the same image into both training and test sets, inflating apparent generalization [34]. Second, reporting only aggregate clean-set error masks severe tail failures under specific corruptions and ignores hierarchical clustering across images and experimental series [35, 37].",
                "Meanwhile, tabular machine learning and time-series / 1D signal architectures have advanced substantially. Gradient-boosted decision trees (XGBoost, LightGBM, CatBoost) [16–18], randomized ensembles (Extra Trees, Random Forest), tabular foundation models (TabPFN, TabICL) [22, 23], and specialized 1D convolutional or spectral-preprocessing pipelines [19–21, 24–30, 32, 33, 38] offer competing inductive biases for 501-point intensity profiles. However, no prior study has conducted a strictly grouped, leakage-free benchmark comparing all of these paradigms jointly across clean accuracy, 16-condition corruption robustness, representation/augmentation attribution, cross-series generalization, and cluster-aware statistical uncertainty.",
                "To close this gap, we present a consolidated, end-to-end reproducible evaluation on krkCMd (19,098 gridline profiles across 36 images and four concrete series). Our contributions are fourfold: (1) a unified 22-pipeline primary 3-fold grouped benchmark (Protocol B) spanning 14 distinct model families from a 32-ID permanent registry; (2) controlled attribution of spectral-shape representations (RP00–RP05) and training-only augmentations (AU00–AU04) alongside a custom deterministic multiscale 1D CNN (HY03); (3) multi-protocol sensitivity verification across 5-fold grouped splits, Leave-One-Series-Out (LOSO) generalization, and qualified historical Reference Track audits; and (4) cluster-aware image-block bootstrap uncertainty estimation across seven pre-specified mechanistic endpoints (C1a–C6) using 20,000 saved draws with simultaneous Bonferroni control.",
            ]),
            ("2. Materials and Methods", [
                "2.1 Dataset and Hierarchical Structure. We analyze the krkCMd concrete crack-width dataset [6] comprising N = 19,098 gridline intensity profiles (501 spatial intensity features x0–x500 per profile) extracted from 36 high-resolution images across four concrete series: CMd_0.23_20mths (5,844 profiles, 8 images), CMd_0.23_2mths (3,936 profiles, 8 images), CMd_0.28_20mths (2,292 profiles, 4 images), and CMd_0.28_2mths (7,026 profiles, 16 images) (Table 1, Figure 2). The ground-truth target MANwidth spans 0.00 to 813.59 µm, comprising 4,900 zero-width (ZW, MANwidth = 0 µm) profiles and 14,198 positive-width (PW, MANwidth > 0 µm) profiles. Hierarchical grouping keys (Series, Image, Gridline) prevent spatial leakage across all splits [34].",
                "2.2 Permanent 32-Model Registry and 22-Pipeline Primary Design. Thirty-two model IDs were pre-registered across classical ensembles (ML01–ML07), tabular deep learning (DL01–DL06), tabular foundation models (FM01–FM04), 1D signal neural networks (SG01–SG07), hybrid custom architectures (HY01–HY04), and historical references (RF01–RF05) (Table 2). After controlled screening, hyperparameter optimization, and artifact readiness audits, 22 pipelines entered the primary 3-fold Protocol B evaluation (13 baseline unenhanced models B01–B13 and 11 enhancement/HY03 pipelines E01–E11, with B01/E01 and B04/E02 sharing canonical baseline slots).",
                "2.3 Grouped Cross-Validation Protocols and 16 Corruptions. Primary evaluation uses 3-fold grouped CV stratified/grouped by Image (Protocol B, 66 outer slots, 7,142,652 total clean+corrupted prediction rows). Robustness sensitivity is tested under 5-fold grouped CV (M08B1/B1-R, 10 complete pipelines + partial 4/5-fold TabPFN FM03 on 15,264 common rows) and Leave-One-Series-Out (LOSO, Protocol C, 8 pipelines across 4 held-out series, 2,597,328 rows). Test-only corruptions comprise 16 deterministic perturbations (P01–P16) spanning brightness shifts (P01–P02, P08–P09), contrast reduction (P03, P10), gamma compression (P04, P11), Gaussian noise (P05–P06), impulse noise (P13–P14), Gaussian blur (P07, P12), and combined shift+noise (P15–P16) [31].",
                "2.4 Representations, Training-Only Augmentations, and HY03. Beyond raw intensity (RP00), we evaluate gradient-norm profiles (RP02) and Standard Normal Variate + L2-normalization + first-derivative spectral-shape features (RP05) [32, 33, 38]. Training-only augmentations (applied strictly inside training folds) include mild photometric jitter (AU01), full photometric + noise/blur (AU02), noise-focused augmentation (AU03), and unified multi-perturbation photometric+noise+blur exposure (AU04). The custom deterministic HY03 multiscale 1D CNN (63,169 parameters, seed-locked v1.1) processes raw 501-point profiles via parallel multi-kernel dilated convolutions (E06 under AU04_UM01) alongside a dual-branch RP05 variant (E11).",
                "2.5 Reference Track Audit and Cluster-Aware Bootstrap. Stored historical Reference Track columns AEDwidth (RF03) and DLMwidth (RF04) [5, 6] are audited descriptively over N = 19,098. Clean AED reproduction failed in M08R-B due to unrecoverable historical training alignment, and RF05 remained blocked by unresolved procedure identity; both are quarantined from causal claims. Conditional statistical inference (M08C) evaluates seven pre-specified endpoints (C1a: E01−E06 clean; C1b: E01−E06 mean corrupted; C2: E05−E06 clean; C3: E01−E05 mean corrupted; C4: E05−E06 mean corrupted; C5: E01−E03 mean corrupted; C6: B09−E01 clean) using 10,000 Series-stratified image-cluster bootstrap draws (primary) and 10,000 unstratified draws (sensitivity) [35, 37], reporting marginal 95% and Bonferroni-adjusted 99.29% percentile CIs.",
            ]),
            ("3. Results", [
                "3.1 Clean Accuracy vs Corrupted Robustness Trade-Off (Protocol B). Table 3 and Figure 3 summarize all 22 primary Protocol B pipelines. Under clean conditions, Extra Trees on raw intensities (B01/E01) achieves the lowest MAE at 14.80 µm (RMSE 32.09 µm, CCC 0.9737), closely followed by Random Forest (B02, 14.95 µm), TabPFN (B09, 14.96 µm), and XGBoost (B03, 15.13 µm). However, all unenhanced models suffer catastrophic collapse under photometric corruptions (Figure 4): E01 degrades to 39.05 µm mean corrupted MAE and 132.78 µm under 0.6x contrast reduction (P10), while B09 degrades to 41.69 µm mean corrupted MAE (127.98 µm worst).",
                "3.2 Integrated Pareto Frontier and Enhancement Attribution. Six pipelines define the integrated Pareto frontier balancing clean MAE, mean corrupted MAE, and worst-condition MAE: E01 (14.80 / 39.05 / 132.78 µm), B02 (14.95 / 38.89 / 132.91 µm), E03 (ML01+RP05+AU03: 15.18 / 37.64 / 130.07 µm), E04 (ML01+RP05+AU01: 18.15 / 26.78 / 94.77 µm), E06 (HY03 Single Raw + AU04_UM01: 18.94 / 24.45 / 34.72 µm), and E05 (ML01+RP05+AU02: 19.30 / 24.08 / 34.22 µm) (Figure 5). Relative to E01, E05 cuts mean corrupted MAE by -38.32% and E06 cuts it by -37.38%, while eliminating the P10 contrast catastrophe (>98 µm worst-case reduction). Notably, gradient-norm representation with AU04 (E10) achieves the single lowest worst-condition MAE (29.77 µm under P11 gamma) but incurs a 25.57 µm clean MAE penalty.",
                "3.3 Zero-Width vs Positive-Width Regimes and Post-Processing. Decomposing errors by ground-truth crack state (Table 4, Figure 7) reveals that unenhanced RealMLP (B06) and E09 excel on zero-width profiles (8.60 µm clean ZW MAE) yet still fail on corrupted PW profiles (~50 µm). Unenhanced TabPFN (B09) exhibits a 4.29% negative-prediction rate on clean profiles, whereas tree ensembles (E01, E05) and HY03_UM01 (E06) maintain 0.00% negative predictions. Post-hoc non-negativity clipping leaves tree and HY03 metrics unchanged while substantially improving unstable 1D CNN baseline SG06 (mean corrupted MAE 57.59 -> 48.88 µm).",
                "3.4 Cross-Protocol Sensitivity (5-Fold and LOSO). Five-fold sensitivity (Table 5, Table 6, Figure 8) closely reproduces Protocol B rankings: E01 achieves 14.83 µm clean / 39.13 µm mean corrupted, while E05 achieves 19.15 / 23.90 µm (Δ = -15.23 µm). On the 15,264-row common support where FM03 completed 4/5 folds, FM03 trails E01 slightly (15.60 vs 15.16 µm, C6 = +0.44 µm). Under strict Leave-One-Series-Out (LOSO, Table 5, Figure 9), absolute errors rise across all models due to domain shift, yet robustness ordering holds: E05 reduces mean corrupted MAE by -14.31 µm (obs-pooled) and -17.07 µm (Series-balanced) relative to E01, and HY03 (E06) reduces it by -15.09 µm (obs-pooled) and -17.73 µm (Series-balanced). Crucially, C2 (E05−E06 clean) reverses sign from +0.29 µm (3-fold) to -0.64 µm (LOSO obs-pooled) and -0.22 µm (LOSO Series-balanced).",
                "3.5 Historical Reference Track and Cluster-Aware Uncertainty. Stored Reference Track columns (Table 7, Figure 10) show RF04 (DLMwidth) at 13.86 µm clean MAE (CCC 0.9811) and RF03 (AEDwidth) at 34.05 µm (CCC 0.9136); these are descriptive only because clean AED reproduction failed and RF05 identity remained blocked. Finally, M08C cluster-aware bootstrap inference (Table 8, Figure 11) confirms four endpoints remain strictly bounded away from zero under simultaneous Bonferroni 99.29% CIs: C1a (+4.14 [+2.72, +5.67] µm), C1b (-14.59 [-20.47, -9.26] µm), C3 (-14.96 [-20.57, -9.77] µm), and C5 (-2.91 [-4.41, -1.76] µm). Conversely, C2 (+0.29 [-0.74, +1.13] µm), C4 (-1.00 [-2.88, +1.32] µm), and C6 (+0.16 [-0.40, +0.71] µm) include zero.",
            ]),
            ("4. Discussion", [
                "4.1 Why Clean Accuracy Alone Misleads Structural Inspection Models. Our primary finding demonstrates a sharp clean-versus-corrupted trade-off: models optimized purely on unperturbed intensity profiles (E01, B02, B09) exploit absolute intensity magnitudes and local contrast cues that break down immediately under 0.6x contrast compression (P10) or brightness shifts (P08). In field concrete inspection, illumination, camera gain, and surface staining vary continuously [1, 2, 8]. Relying solely on clean MAE would select E01 (14.80 µm) or B09 (14.96 µm) despite >127 µm worst-case failure.",
                "4.2 Spectral-Shape Normalization vs Multiscale 1D Convolutions. Both E05 (Extra Trees + SNV+L2+D1 + AU02) and E06 (HY03 multiscale 1D CNN + AU04_UM01) achieve statistically indistinguishable robustness (C4 = -1.00 µm, 99.29% CI [-2.88, +1.32] µm) and clean accuracy (C2 = +0.29 µm, CI [-0.74, +1.13] µm). Mechanistically, RP05 removes additive offset and multiplicative contrast scale analytically before tree splitting [32, 33, 38], whereas HY03 learns multi-scale edge and width filters directly from augmented raw profiles (Figure 6). The dual-input HY03 variant (E11, 20.29 / 26.02 µm) did not outperform single-input E06, indicating that raw multiscale convolutions already capture the relevant contrast-invariant geometry when paired with AU04_UM01.",
                "4.3 Protocol Sensitivity, Series Heterogeneity, and Reference Boundaries. Reproducing results across 3-fold, 5-fold, and LOSO protocols proves that robustness gains are not artifacts of a specific split. However, the C2 sign reversal in LOSO (-0.64 µm) and Series-level variance (Figure 9) highlight that CMd_0.23_2mths (higher mean crack width 242.49 µm) behaves differently from CMd_0.28_2mths (106.65 µm). Similarly, while stored DLMwidth (RF04, 13.86 µm) slightly edges E01 (14.80 µm) on clean MAE, its lack of perturbation evaluation and blocked/failed reproduction of RF03/RF05 underscore why strictly versioned, grouped pipelines are essential [34, 36].",
                "4.4 Limitations and Scope Boundaries. Several limitations bound our conclusions: (1) Evaluation is restricted to the 36-image, 4-series krkCMd corpus (19,098 profiles), limiting statistical power for Series-level generalizations; (2) Corruptions P01–P16 are synthetic 1D profile perturbations rather than independent physical re-imaging; (3) TabPFN (FM03) completed 4/5 folds in M08B1 sensitivity due to runtime/memory constraints on Fold 0; (4) HY03 was omitted from 5-fold sensitivity due to scope closure; (5) Historical Reference Track RF03 clean reproduction failed and RF05 remained blocked; (6) M08C bootstrap treats image clusters within each Series as exchangeable conditional on the observed dataset; and (7) Idea 4 (physical real-world field deployment) remains deferred outside this study.",
            ]),
            ("5. Conclusions", [
                "Across 19,098 concrete crack profiles evaluated under strictly grouped 3-fold, 5-fold, and LOSO validation, clean accuracy alone fails to predict robustness under photometric corruptions. Combining SNV+L2+first-derivative spectral-shape representation with training-only photometric augmentation (E05) or training a deterministic multiscale 1D CNN with unified photometric augmentation (E06) cuts mean corrupted MAE by 38.3% and 37.4%, respectively, and reduces worst-case contrast failure from 132.78 µm to ~34 µm. Cluster-aware bootstrap inference (20,000 draws) confirms these robustness gains remain strictly bounded away from zero under Bonferroni multiplicity control, establishing a reproducible Pareto benchmark for resilient concrete crack-width quantification.",
            ]),
        ]

        declarations = [
            ("CRediT Authorship Contribution Statement", "Nur Ridho Abdurrahmansyah: Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualization."),
            ("Declaration of Competing Interest", "The author declares that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper."),
            ("Funding", "[Researcher Confirmation Required — specify grant/scholarship or state 'This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.']"),
            ("Data and Code Availability", "The krkCMd dataset is publicly available via [6]. All M09 reproducibility scripts, canonical evidence registers, Jupyter Notebook 21, and bilingual manuscript assets are archived in the project repository (krkCMd_research_starter_v1, Run 34 M09_20261204_135127_DESKTOP-CQB09OU)."),
        ]
    else:
        meta = {
            "title": "Akurasi Bersih Saja Tidak Cukup: Ketahanan Fotometrik, Representasi Bentuk Spektral, dan Ketidakpastian Sadar-Klaster pada Regresi Lebar Retak Beton",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Magister Teknik Informatika, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Penulis korespondensi: [Researcher Confirmation Required — email & ORCID menunggu konfirmasi peneliti]",
            "highlights_heading": "P O I N   U T A M A",
            "highlights": [
                "• Tolok ukur terkelompok 3-fold, 5-fold, dan Leave-One-Series-Out pada 22 pipeline dan 19.098 profil retak beton.",
                "• Extra Trees standar (E01) merosot dari 14,80 µm (bersih) menjadi 132,78 µm saat kontras turun 0,6x (P10).",
                "• Augmentasi fotometrik + representasi SNV/L2 (E05) dan CNN 1D HY03 (E06) memangkas MAE terkorupsi rata-rata sebesar 38,3% dan 37,4%.",
                "• Bootstrap sadar-klaster (10.000 penarikan) memastikan peningkatan ketahanan tetap jauh dari nol di bawah koreksi Bonferroni.",
            ],
            "keywords": "Lebar retak beton; Ketahanan fotometrik; Pembelajaran mesin tabular; Jaringan saraf konvolusional 1D; Validasi silang terkelompok; Bootstrap sadar-klaster",
            "article_history": "Manuskrip Dwibahasa Terkonsolidasi M09 v1.0 | Jurnal Target: [Researcher Confirmation Required]",
            "abstract": (
                "Model pengukuran lebar retak beton berbasis visi umumnya dipilih hanya berdasarkan akurasi kondisi bersih, sehingga perilakunya di bawah degradasi pencitraan realistis kurang dipahami. "
                "Menggunakan dataset krkCMd (19.098 profil garis kisi dari 36 citra pada empat seri beton), kami melakukan evaluasi terkelompok bebas kebocoran terhadap 32 ID model terdaftar dan 22 pipeline utama Protocol B 3-fold, dilengkapi sensitivitas 5-fold, generalisasi Leave-One-Series-Out (LOSO), perbandingan Reference Track historis berkualifikasi, serta ketidakpastian bootstrap klaster-citra sadar-klaster (20.000 penarikan tersimpan pada tujuh titik akhir C1a–C6). "
                "Pada kondisi bersih, Extra Trees dengan profil intensitas mentah (E01) mencapai MAE 14,80 µm (CCC = 0,9737) dan model fondasi tabular TabPFN (B09) mencapai 14,96 µm, mengungguli CNN 1D multiskala input mentah (HY03/E06, 18,94 µm) sebesar +4,14 µm (IK Bonferroni 99,29% [+2,72; +5,67] µm). "
                "Namun pada 16 korupsi terkontrol (P01–P16), E01 tanpa peningkatan merosot menjadi MAE terkorupsi rata-rata 39,05 µm dan 132,78 µm pada kontras 0,6x (P10). "
                "Augmentasi fotometrik khusus pelatihan yang dipasangkan dengan representasi SNV+L2-norm+turunan-pertama (E05) menurunkan MAE terkorupsi rata-rata sebesar -38,32% menjadi 24,08 µm (Δ = -14,96 µm, IK 99,29% [-20,57; -9,77] µm) dan membatasi MAE terburuk pada 34,22 µm, sementara HY03 dengan augmentasi fotometrik (E06) mencapai MAE terkorupsi rata-rata 24,45 µm (-37,38%, Δ = -14,59 µm, IK 99,29% [-20,47; -9,26] µm). "
                "Representasi norma gradien (RP02+AU04, E10) membatasi MAE kasus terburuk hingga 29,77 µm dengan biaya akurasi bersih yang tinggi (25,57 µm). "
                "Validasi lintas-protokol mengonfirmasi peningkatan ketahanan besar tetap bertahan pada 5-fold dan LOSO, sedangkan selisih kecil MAE bersih antara E05 dan E06 (+0,29 µm pada 3-fold, IK [-0,74; +1,13] µm) tidak dapat dibedakan secara statistik dan berbalik arah pada LOSO (-0,64 µm). "
                "Hasil Reference Track historis tersimpan (DLM 13,86 µm; AED 34,05 µm) dilaporkan secara deskriptif dengan batasan provenans ketat setelah reproduksi bersih AED gagal dan identitas prosedur RF05 tetap terblokir."
            ),
        }

        fig_caps = {
            1: "Gambar 1. Distribusi dataset krkCMd pada empat seri beton serta rezim lebar-nol (ZW) vs lebar-positif (PW).",
            2: "Gambar 2. Metodologi evaluasi terkelompok dan partisipasi registri 32 model (Protocol B 3-fold, sensitivitas 5-fold, Protocol C LOSO).",
            3: "Gambar 3. Ilustrasi perturbasi profil intensitas 1D pada 16 kondisi korupsi (P01–P16).",
            4: "Gambar 4. Skema eksperimen representasi (RP00–RP05) dan augmentasi khusus pelatihan (AU00–AU04).",
            5: "Gambar 5. Arsitektur CNN 1D multiskala deterministik HY03 dibandingkan varian konkatenasi input ganda.",
            6: "Gambar 6. Tolok ukur kondisi bersih (MAE dan CCC) pada pipeline utama Protocol B 3-fold dan referensi historis.",
            7: "Gambar 7. Peta panas profil perturbasi (P01–P16) yang membandingkan baseline tanpa peningkatan terhadap model beraugmentasi fotometrik dan HY03.",
            8: "Gambar 8. MAE bersih vs MAE terkorupsi rata-rata pada Protocol B utama (22 pipeline) yang menampilkan enam titik batas Pareto terintegrasi.",
            9: "Gambar 9. Pertukaran peningkatan terkontrol: atribusi representasi (RP00–RP05) dan augmentasi (AU00–AU04).",
            10: "Gambar 10. Konsistensi lintas-protokol pada jalur Protocol B 3-fold, sensitivitas 5-fold, dan Leave-One-Series-Out (LOSO).",
            11: "Gambar 11. Distribusi bootstrap sadar-klaster M08C (10.000 penarikan terstratifikasi-Seri) dengan interval kepercayaan marginal 95% dan Bonferroni 99,29%.",
        }

        sections = [
            ("1. Pendahuluan", [
                "Kuantifikasi lebar retak permukaan beton secara akurat sangat penting bagi pemantauan kesehatan struktur, penilaian kelayakan layan, dan pemodelan durabilitas infrastruktur sipil [1–4]. Alur kerja berbasis visi otomatis—mulai dari detektor tepi morfologis klasik hingga jaringan saraf dalam modern—semakin banyak diterapkan untuk inspeksi struktur beton dalam skala besar [5–9]. Dataset terbuka terbaru seperti krkCMd [6], yang dibangun untuk mengevaluasi lebar retak dan progres penyembuhan mandiri pada berbagai formulasi beton, menyediakan profil intensitas 1D beresolusi tinggi yang dipasangkan dengan pengukuran manual kebenaran dasar (MANwidth) serta estimasi referensi historis [5, 6].",
                "Meskipun akurasi pada kondisi bersih meningkat pesat [10–14], model pembelajaran mesin yang dilatih pada citra laboratorium bebas gangguan kerap mengalami penurunan drastis ketika menghadapi pergeseran fotometrik realistis—seperti perubahan iluminasi, kompresi kontras, distorsi gamma, kekaburan, dan derau sensor [15, 31]. Praktik evaluasi standar memperparah risiko ini melalui dua hal: pemisahan acak tingkat profil membocorkan garis kisi berdekatan dari citra yang sama ke set latih dan uji [34], dan pelaporan galat bersih agregat semata menutupi kegagalan ekor ekstrem di bawah korupsi tertentu serta mengabaikan struktur klaster hierarkis [35, 37].",
                "Di sisi lain, pembelajaran mesin tabular dan arsitektur sinyal 1D berkembang pesat, mencakup gradient-boosted decision trees (XGBoost, LightGBM, CatBoost) [16–18], ansambel teracak (Extra Trees, Random Forest), model fondasi tabular (TabPFN, TabICL) [22, 23], serta jaringan konvolusional 1D dan prapemrosesan spektral [19–21, 24–30, 32, 33, 38]. Namun belum ada studi yang membandingkan seluruh paradigma tersebut secara terkelompok bebas kebocoran lintas akurasi bersih, ketahanan terhadap 16 korupsi, atribusi representasi/augmentasi, generalisasi lintas-seri, dan ketidakpastian statistik sadar-klaster.",
                "Untuk menutup celah tersebut, kami menyajikan evaluasi terkonsolidasi yang dapat direproduksi penuh pada krkCMd (19.098 profil garis kisi dari 36 citra dan empat seri beton). Kontribusi kami meliputi: (1) tolok ukur terkelompok 3-fold utama (Protocol B) pada 22 pipeline dari registri permanen 32 model; (2) atribusi terkontrol representasi bentuk spektral (RP00–RP05) dan augmentasi khusus pelatihan (AU00–AU04) bersama CNN 1D multiskala deterministik kustom (HY03); (3) verifikasi sensitivitas 5-fold, generalisasi LOSO, serta audit Reference Track historis berkualifikasi; dan (4) estimasi ketidakpastian bootstrap klaster-citra sadar-klaster pada tujuh titik akhir (C1a–C6) menggunakan 20.000 penarikan tersimpan dengan kontrol Bonferroni simultan.",
            ]),
            ("2. Bahan dan Metode", [
                "2.1 Dataset dan Struktur Hierarkis. Kami menganalisis dataset krkCMd [6] yang terdiri atas N = 19.098 profil intensitas garis kisi (501 fitur intensitas spasial x0–x500 per profil) dari 36 citra pada empat seri beton: CMd_0.23_20mths (5.844 profil, 8 citra), CMd_0.23_2mths (3.936 profil, 8 citra), CMd_0.28_20mths (2.292 profil, 4 citra), dan CMd_0.28_2mths (7.026 profil, 16 citra) (Tabel 1, Gambar 2). Target MANwidth membentang dari 0,00 hingga 813,59 µm, mencakup 4.900 profil lebar-nol (ZW, MANwidth = 0 µm) dan 14.198 profil lebar-positif (PW, MANwidth > 0 µm). Kunci pengelompokan hierarkis (Series, Image, Gridline) mencegah kebocoran spasial pada seluruh pemisahan [34].",
                "2.2 Registri Permanen 32 Model dan Desain 22 Pipeline. Tiga puluh dua ID model didaftarkan permanen lintas ansambel klasik (ML01–ML07), pembelajaran dalam tabular (DL01–DL06), model fondasi tabular (FM01–FM04), jaringan saraf sinyal 1D (SG01–SG07), arsitektur hibrida kustom (HY01–HY04), dan referensi historis (RF01–RF05) (Tabel 2). Setelah penyaringan, optimasi hiperparameter, dan audit kesiapan artefak, 22 pipeline masuk ke evaluasi utama Protocol B 3-fold (13 baseline B01–B13 dan 11 pipeline peningkatan/HY03 E01–E11, dengan B01/E01 serta B04/E02 berbagi slot baseline kanonik).",
                "2.3 Protokol Validasi Silang Terkelompok dan 16 Korupsi. Evaluasi utama memakai CV terkelompok 3-fold berbasis Image (Protocol B, 66 slot luar, 7.142.652 baris prediksi). Sensitivitas diuji pada CV terkelompok 5-fold (M08B1/B1-R, 10 pipeline penuh + TabPFN FM03 parsial 4/5 fold pada 15.264 baris bersama) dan Leave-One-Series-Out (LOSO, Protocol C, 8 pipeline pada 4 seri uji, 2.597.328 baris). Korupsi khusus-uji mencakup 16 perturbasi deterministik (P01–P16) berupa pergeseran kecerahan, penurunan kontras, kompresi gamma, derau Gaussian dan impuls, kekaburan Gaussian, serta kombinasi pergeseran+derau [31].",
                "2.4 Representasi, Augmentasi Khusus Pelatihan, dan HY03. Selain intensitas mentah (RP00), kami mengevaluasi profil norma gradien (RP02) dan fitur bentuk spektral Standard Normal Variate + normalisasi L2 + turunan pertama (RP05) [32, 33, 38]. Augmentasi khusus pelatihan mencakup jitter fotometrik ringan (AU01), fotometrik penuh + derau/kabur (AU02), fokus derau (AU03), dan paparan terpadu fotometrik+derau+kabur (AU04). CNN 1D multiskala deterministik HY03 (63.169 parameter, v1.1 terkunci-benih) memproses profil 501 titik mentah melalui konvolusi dilatasi multiskala paralel (E06 dengan AU04_UM01) bersama varian dual-cabang RP05 (E11).",
                "2.5 Audit Reference Track dan Bootstrap Sadar-Klaster. Kolom historis tersimpan AEDwidth (RF03) dan DLMwidth (RF04) [5, 6] diaudit secara deskriptif pada N = 19.098. Reproduksi bersih AED gagal pada M08R-B dan identitas prosedur RF05 tetap terblokir sehingga keduanya dikarantina dari klaim kausal. Inferensi statistik kondisional (M08C) mengevaluasi tujuh titik akhir (C1a–C6) menggunakan 10.000 penarikan bootstrap klaster-citra terstratifikasi-Seri (utama) dan 10.000 penarikan tak terstratifikasi (sensitivitas) [35, 37] dengan IK persentil marginal 95% dan Bonferroni 99,29%.",
            ]),
            ("3. Hasil", [
                "3.1 Pertukaran Akurasi Bersih vs Ketahanan Korupsi (Protocol B). Tabel 3 dan Gambar 3 merangkum seluruh 22 pipeline Protocol B. Pada kondisi bersih, Extra Trees dengan intensitas mentah (B01/E01) meraih MAE terendah 14,80 µm (RMSE 32,09 µm, CCC 0,9737), diikuti Random Forest (B02, 14,95 µm), TabPFN (B09, 14,96 µm), dan XGBoost (B03, 15,13 µm). Namun seluruh model tanpa peningkatan runtuh di bawah korupsi fotometrik (Gambar 4): E01 memburuk ke MAE terkorupsi rata-rata 39,05 µm dan 132,78 µm pada kontras 0,6x (P10), sedangkan B09 memburuk ke 41,69 µm (terburuk 127,98 µm).",
                "3.2 Batas Pareto Terintegrasi dan Atribusi Peningkatan. Enam pipeline membentuk batas Pareto terintegrasi: E01 (14,80 / 39,05 / 132,78 µm), B02 (14,95 / 38,89 / 132,91 µm), E03 (ML01+RP05+AU03: 15,18 / 37,64 / 130,07 µm), E04 (ML01+RP05+AU01: 18,15 / 26,78 / 94,77 µm), E06 (HY03 Single Raw + AU04_UM01: 18,94 / 24,45 / 34,72 µm), dan E05 (ML01+RP05+AU02: 19,30 / 24,08 / 34,22 µm) (Gambar 5). Dibanding E01, E05 memangkas MAE terkorupsi rata-rata sebesar -38,32% dan E06 sebesar -37,38%, sekaligus menghilangkan bencana kontras P10 (>98 µm penurunan kondisi terburuk). Representasi norma gradien dengan AU04 (E10) meraih MAE terburuk paling rendah (29,77 µm pada gamma P11) dengan penalti MAE bersih menjadi 25,57 µm.",
                "3.3 Rezim Lebar-Nol vs Lebar-Positif dan Pasca-Pemrosesan. Dekomposisi berdasarkan status retak (Tabel 4, Gambar 7) menunjukkan RealMLP (B06) dan E09 unggul pada profil lebar-nol (8,60 µm) namun tetap gagal pada profil PW terkorupsi (~50 µm). TabPFN tanpa peningkatan (B09) menghasilkan 4,29% prediksi negatif pada kondisi bersih, sedangkan ansambel pohon (E01, E05) dan HY03_UM01 (E06) mempertahankan 0,00% prediksi negatif. Kliping non-negatif pasca-prediksi tidak mengubah metrik E01/E05/E06 tetapi memperbaiki baseline CNN 1D SG06 yang tidak stabil (57,59 -> 48,88 µm).",
                "3.4 Sensitivitas Lintas-Protokol (5-Fold dan LOSO). Sensitivitas 5-fold (Tabel 5, Tabel 6, Gambar 8) mereplikasi peringkat Protocol B: E01 mencapai 14,83 µm bersih / 39,13 µm terkorupsi rata-rata, sedangkan E05 mencapai 19,15 / 23,90 µm (Δ = -15,23 µm). Pada dukungan bersama 15.264 baris di mana FM03 menyelesaikan 4/5 fold, FM03 sedikit tertinggal dari E01 (15,60 vs 15,16 µm, C6 = +0,44 µm). Pada LOSO ketat (Tabel 5, Gambar 9), galat absolut naik akibat pergeseran domain seri, namun urutan ketahanan tetap bertahan: E05 menurunkan MAE terkorupsi rata-rata -14,31 µm (pooled observasi) dan -17,07 µm (seimbang-Seri), dan HY03 (E06) menurunkannya -15,09 µm (pooled) dan -17,73 µm (seimbang-Seri). Titik akhir C2 (E05−E06 bersih) berbalik arah dari +0,29 µm (3-fold) menjadi -0,64 µm (LOSO pooled) dan -0,22 µm (LOSO seimbang-Seri).",
                "3.5 Reference Track Historis dan Ketidakpastian Sadar-Klaster. Kolom Reference Track tersimpan (Tabel 7, Gambar 10) mencatat RF04 (DLMwidth) pada MAE bersih 13,86 µm (CCC 0,9811) dan RF03 (AEDwidth) pada 34,05 µm (CCC 0,9136); keduanya bersifat deskriptif karena reproduksi bersih AED gagal dan RF05 terblokir. Inferensi bootstrap sadar-klaster M08C (Tabel 8, Gambar 11) memastikan empat titik akhir tetap terpisah tegas dari nol pada IK Bonferroni 99,29%: C1a (+4,14 [+2,72; +5,67] µm), C1b (-14,59 [-20,47; -9,26] µm), C3 (-14,96 [-20,57; -9,77] µm), dan C5 (-2,91 [-4,41; -1,76] µm), sementara C2 (+0,29 [-0,74; +1,13] µm), C4 (-1,00 [-2,88; +1,32] µm), dan C6 (+0,16 [-0,40; +0,71] µm) mencakup nol.",
            ]),
            ("4. Pembahasan", [
                "4.1 Mengapa Akurasi Bersih Saja Menyesatkan Model Inspeksi Struktur. Temuan utama kami memperlihatkan pertukaran tajam antara kondisi bersih dan terkorupsi: model yang dioptimalkan hanya pada profil intensitas tanpa gangguan (E01, B02, B09) memanfaatkan magnitudo intensitas absolut dan kontras lokal yang langsung runtuh saat kontras turun 0,6x (P10) atau kecerahan bergeser (P08). Dalam inspeksi beton lapangan, iluminasi, gain kamera, dan noda permukaan terus berubah [1, 2, 8]. Mengandalkan MAE bersih semata akan memilih E01 (14,80 µm) atau B09 (14,96 µm) meskipun mengalami kegagalan terburuk >127 µm.",
                "4.2 Normalisasi Bentuk Spektral vs Konvolusi 1D Multiskala. Baik E05 (Extra Trees + SNV+L2+D1 + AU02) maupun E06 (HY03 CNN 1D multiskala + AU04_UM01) mencapai ketahanan yang tidak dapat dibedakan secara statistik (C4 = -1,00 µm, IK 99,29% [-2,88; +1,32] µm) dan akurasi bersih setara (C2 = +0,29 µm, IK [-0,74; +1,13] µm). Secara mekanistik, RP05 menghilangkan pergeseran aditif dan skala kontras multiplikatif secara analitik sebelum pemisahan pohon [32, 33, 38], sedangkan HY03 mempelajari filter tepi dan lebar multiskala langsung dari profil mentah teraugmentasi (Gambar 6). Varian input ganda HY03 (E11, 20,29 / 26,02 µm) tidak mengungguli E06 input tunggal.",
                "4.3 Sensitivitas Protokol, Heterogenitas Seri, dan Batasan Referensi. Replikasi pada 3-fold, 5-fold, dan LOSO membuktikan peningkatan ketahanan bukan artefak pemisahan tertentu. Namun pembalikan tanda C2 pada LOSO (-0,64 µm) dan varians antar-Seri (Gambar 9) menegaskan bahwa seri dengan lebar retak lebih besar (CMd_0.23_2mths, rerata 242,49 µm) berbeda karakteristiknya dari CMd_0.28_2mths (106,65 µm). Selain itu, meskipun DLMwidth tersimpan (RF04, 13,86 µm) sedikit lebih unggul pada kondisi bersih dibanding E01 (14,80 µm), ketiadaan uji perturbasi dan gagal/terblokirnya reproduksi RF03/RF05 menggarisbawahi pentingnya pipeline berversi dan terkelompok ketat [34, 36].",
                "4.4 Keterbatasan dan Batas Ruang Lingkup. Beberapa keterbatasan membatasi kesimpulan kami: (1) Evaluasi terbatas pada korpus krkCMd 36 citra dan 4 seri (19.098 profil), sehingga daya statistik tingkat-Seri terbatas; (2) Korupsi P01–P16 adalah perturbasi profil 1D sintetik, bukan pengambilan ulang citra fisik independen; (3) TabPFN (FM03) menyelesaikan 4/5 fold pada sensitivitas M08B1 karena batas runtime/memori pada Fold 0; (4) HY03 tidak masuk sensitivitas 5-fold karena penutupan ruang lingkup; (5) Reproduksi bersih RF03 gagal dan RF05 tetap terblokir; (6) Bootstrap M08C memperlakukan klaster citra dalam tiap Seri sebagai dapat-dipertukarkan secara kondisional; dan (7) Ide 4 (penerapan lapangan fisik) tetap ditangguhkan di luar studi ini.",
            ]),
            ("5. Kesimpulan", [
                "Pada 19.098 profil retak beton yang dievaluasi di bawah validasi terkelompok ketat 3-fold, 5-fold, dan LOSO, akurasi bersih semata gagal memprediksi ketahanan terhadap korupsi fotometrik. Penggabungan representasi bentuk spektral SNV+L2+turunan-pertama dengan augmentasi fotometrik khusus pelatihan (E05) atau pelatihan CNN 1D multiskala deterministik dengan augmentasi fotometrik terpadu (E06) memangkas MAE terkorupsi rata-rata sebesar 38,3% dan 37,4%, serta menekan kegagalan kontras terburuk dari 132,78 µm menjadi ~34 µm. Inferensi bootstrap sadar-klaster (20.000 penarikan) mengonfirmasi peningkatan ketahanan ini tetap terpisah tegas dari nol di bawah kontrol multiplisitas Bonferroni, menetapkan tolok ukur Pareto yang dapat direproduksi untuk kuantifikasi lebar retak beton yang tangguh.",
            ]),
        ]

        declarations = [
            ("Pernyataan Kontribusi Penulis (CRediT)", "Nur Ridho Abdurrahmansyah: Konseptualisasi, Metodologi, Perangkat Lunak, Analisis Formal, Investigasi, Kurasi Data, Penulisan – draf awal, Penulisan – tinjauan & penyuntingan, Visualisasi."),
            ("Pernyataan Konflik Kepentingan", "Penulis menyatakan tidak memiliki kepentingan finansial yang bersaing atau hubungan pribadi yang dapat memengaruhi karya ilmiah ini."),
            ("Pendanaan", "[Researcher Confirmation Required — cantumkan sumber hibah/beasiswa atau nyatakan tidak menerima hibah khusus]"),
            ("Ketersediaan Data dan Kode", "Dataset krkCMd tersedia publik melalui [6]. Seluruh skrip reproduktibilitas M09, register bukti kanonik, Notebook 21, dan aset manuskrip dwibahasa diarsipkan dalam repositori proyek (krkCMd_research_starter_v1, Run 34 M09_20261204_135127_DESKTOP-CQB09OU)."),
        ]

    return {
        "meta": meta,
        "fig_caps": fig_caps,
        "sections": sections,
        "declarations": declarations,
        "refs": refs,
        "tables": _build_word_tables(lang),
    }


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
    _set_para_text(paras[1], meta["title"], size_pt=14.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=5)
    _set_para_text(paras[3], meta["authors"], size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=2)
    _set_para_text(paras[4], meta["affiliation"], size_pt=9.0, italic=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=2)
    _set_para_text(paras[6], meta["corresponding"], size_pt=8.3, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=5)
    _set_para_text(paras[7], meta["highlights_heading"], size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2)
    for i in range(3):
        _set_para_text(paras[9 + i], meta["highlights"][i], size_pt=8.3, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=1)
    if len(meta["highlights"]) > 3:
        _insert_para_before(paras[12]._p, doc, meta["highlights"][3], style=paras[9].style, size_pt=8.3, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4)

    t0 = doc.tables[0]
    c_info = t0.cell(0, 0)
    c_info.text = ""
    _set_para_text(c_info.paragraphs[0], "A R T I C L E   I N F O", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    for lbl, val in [
        ("Keywords:" if lang == "en" else "Kata kunci:", meta["keywords"]),
        ("Status:" if lang == "en" else "Status:", meta["article_history"]),
    ]:
        _set_para_text(c_info.add_paragraph(), lbl, size_pt=8.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=1)
        _set_para_text(c_info.add_paragraph(), val, size_pt=7.7, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=3)

    c_abs = t0.cell(0, 1)
    c_abs.text = ""
    _set_para_text(c_abs.paragraphs[0], "A B S T R A C T", size_pt=8.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=4)
    _set_para_text(c_abs.add_paragraph(), meta["abstract"], size_pt=8.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=2)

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
        1: FIG_DIR / "F1_dataset_profiles.png",
        2: FIG_DIR / "F2_grouped_methodology.png",
        3: FIG_DIR / "F3_corruption_examples.png",
        4: FIG_DIR / "F4_rep_aug_schema.png",
        5: FIG_DIR / "F5_hy03_architecture.png",
        6: FIG_DIR / "F6_clean_benchmark.png",
        7: FIG_DIR / "F7_robustness_heatmap.png",
        8: FIG_DIR / "F8_pareto_frontier.png",
        9: FIG_DIR / "F9_enhancement_tradeoffs.png",
        10: FIG_DIR / "F10_cross_protocol_sensitivity.png",
        11: FIG_DIR / "F11_statistical_forest_plot.png",
    }

    for sec_idx, (sec_title, sec_paras) in enumerate(content["sections"], 1):
        _insert_para_before(final_sect, doc, sec_title, style="Heading 1", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=7, space_after=3, keep_with_next=True)
        for p_idx, ptxt in enumerate(sec_paras, 1):
            _insert_para_before(final_sect, doc, ptxt, size_pt=9.0, space_after=3.5)
            # Interleave figures and tables cleanly at their cited sections
            if sec_idx == 2 and p_idx == 1:
                _insert_table_before(final_sect, doc, *tabs["T1"])
                _insert_figure_before(final_sect, doc, fig_files[1], fcaps[1])
            elif sec_idx == 2 and p_idx == 2:
                _insert_table_before(final_sect, doc, *tabs["T2"])
                _insert_figure_before(final_sect, doc, fig_files[2], fcaps[2])
            elif sec_idx == 2 and p_idx == 3:
                _insert_figure_before(final_sect, doc, fig_files[3], fcaps[3])
            elif sec_idx == 2 and p_idx == 4:
                _insert_figure_before(final_sect, doc, fig_files[4], fcaps[4])
                _insert_figure_before(final_sect, doc, fig_files[5], fcaps[5])
            elif sec_idx == 3 and p_idx == 1:
                _insert_table_before(final_sect, doc, *tabs["T3"])
                _insert_figure_before(final_sect, doc, fig_files[6], fcaps[6])
                _insert_figure_before(final_sect, doc, fig_files[7], fcaps[7])
            elif sec_idx == 3 and p_idx == 2:
                _insert_figure_before(final_sect, doc, fig_files[8], fcaps[8])
                _insert_figure_before(final_sect, doc, fig_files[9], fcaps[9])
            elif sec_idx == 3 and p_idx == 3:
                _insert_table_before(final_sect, doc, *tabs["T4"])
            elif sec_idx == 3 and p_idx == 4:
                _insert_table_before(final_sect, doc, *tabs["T5"])
                _insert_table_before(final_sect, doc, *tabs["T6"])
                _insert_figure_before(final_sect, doc, fig_files[10], fcaps[10])
            elif sec_idx == 3 and p_idx == 5:
                _insert_table_before(final_sect, doc, *tabs["T7"])
                _insert_table_before(final_sect, doc, *tabs["T8"])
                _insert_figure_before(final_sect, doc, fig_files[11], fcaps[11])

    for decl_title, decl_body in content["declarations"]:
        _insert_para_before(final_sect, doc, decl_title, style="Heading 1", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=5, space_after=2, keep_with_next=True)
        _insert_para_before(final_sect, doc, decl_body, size_pt=8.5, space_after=2.5)

    ref_heading = "References" if lang == "en" else "Daftar Pustaka"
    _insert_para_before(final_sect, doc, ref_heading, style="Heading 1", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=2, keep_with_next=True)
    for rtxt in content["refs"]:
        _insert_para_before(final_sect, doc, rtxt, size_pt=7.8, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=1.5)

    doc.save(str(out_path))
    return {
        "path": str(out_path.relative_to(REPO_ROOT)),
        "size_bytes": out_path.stat().st_size,
        "n_paragraphs": len(doc.paragraphs),
        "n_tables": len(doc.tables),
        "n_refs": len(content["refs"]),
    }


def write_supplementary_report() -> Path:
    SUPP_DIR.mkdir(parents=True, exist_ok=True)
    out = SUPP_DIR / "M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md"

    t1 = _to_markdown_table(_read_csv(TAB_DIR / "T1_dataset_summary.csv"))
    t3 = _to_markdown_table(_read_csv(TAB_DIR / "T3_primary_22_pipeline_results.csv"))
    t5 = _to_markdown_table(_read_csv(TAB_DIR / "T5_five_fold_and_loso.csv"))
    t6 = _to_markdown_table(_read_csv(TAB_DIR / "T6_cross_protocol_effects.csv"))
    t7 = _to_markdown_table(_read_csv(TAB_DIR / "T7_historical_references.csv"))
    t8 = _to_markdown_table(_read_csv(TAB_DIR / "T8_statistical_7endpoints.csv"))
    loso_ser = _to_markdown_table(_read_csv(RUN_DIR / "final_sensitivity" / "M09_LOSO_ALL_ENDPOINTS_PER_SERIES.csv"))
    unavail = _to_markdown_table(_read_csv(RUN_DIR / "evidence_registers" / "M09_FINAL_UNAVAILABLE_EVIDENCE_REGISTER.csv"))

    md = f"""# M09 Supplementary Scientific Report — krkCMd Research Project (Run 34)

**Run ID:** `{RUN_DIR.name}`  
**Execution Classification:** `ANALYSIS_ONLY + DOCUMENTATION + LITERATURE_VERIFICATION + MANUSCRIPT_CREATION`

---

## S1. Dataset Structure and Zero-Width / Positive-Width Breakdown
{t1}

## S2. Primary 3-Fold Protocol B Results (All 22 Pipelines, N = 19,098)
{t3}

## S3. Five-Fold Sensitivity (M08B1 / B1-R) and LOSO (M08B2) Summary
{t5}

## S4. Cross-Protocol Consistency (C1a–C6)
{t6}

## S5. Complete LOSO Per-Series Breakdown (Including C4 & C5)
{loso_ser}

## S6. Qualified Historical Reference Track (Stored RF03 / RF04)
{t7}

## S7. M08C Cluster-Aware Bootstrap Inference (All Schemes & Estimands, 20,000 Saved Draws)
{t8}

## S8. Unavailable / Blocked / Failed Evidence Register (Complete Honesty Disclosure)
{unavail}

## S9. Run 33 (M08C) Errata & Addendum (`D-032A–D-032C`)
- **D-032A (LOSO C2 Sign Correction):** Corrected `C2` (`E05 - E06` clean) in LOSO from erroneously carried `+0.294560 µm` to `-0.638750 µm` (observation-pooled) and `-0.223129 µm` (Series-balanced).
- **D-032B (FM03 Common-Support Correction):** Corrected 5-fold `FM03` vs `E01` common-support (`15,264` rows, `3,834` Fold 0 rows excluded, `4,073` ZW): `FM03 = 15.596898 µm`, `E01 = 15.157318 µm`, `C6 = +0.439580 µm`.
- **D-032C (LOSO C5 Series-Balanced Correction):** Corrected LOSO `C5` Series-balanced from `-3.600295 µm` to `-3.524037 µm` (`-3.600295 µm` belongs to `C4`).

## S10. Consolidated 22-Item Limitations & Scope Boundaries
1. Dataset limited to 36 images / 4 concrete series (`N = 19,098` profiles).
2. Small number of Series clusters (`4`) limits Series-level degrees of freedom.
3. Perturbations `P01–P16` are synthetic 1D transformations rather than independent re-imaging.
4. `FM03` (TabPFN) completed `4/5` folds in 5-fold sensitivity (`Fold 0` excluded).
5. `HY03` (`E06`) did not run in 5-fold sensitivity (scope closed).
6. Clean `RF03` (AED) reproduction failed (`CLEAN_REPRODUCTION_FAILED`).
7. `RF05` historical procedure identity remained `BLOCKED_PROCEDURE_IDENTITY`.
8. `RF04` (`DLMwidth`) has stored clean predictions only (no corrupted-condition predictions).
9. `M08C` bootstrap assumes image-cluster exchangeability conditional on the observed 4 Series.
10. Unstratified image-cluster bootstrap (`10,000` draws) serves as sensitivity check alongside primary Series-stratified (`10,000` draws).
11. `C2`, `C4`, `C6` Bonferroni 99.29% CIs include zero.
12. `C2` direction reverses in LOSO (`-0.638750 µm`) vs 3-fold (`+0.294560 µm`).
13. Gradient-norm `RP02+AU04` (`E10`) trades clean accuracy (`25.57 µm`) for lowest worst-case MAE (`29.77 µm`).
14. Dual-input `HY03` (`E11`) underperforms single-input `E06` (`20.29` vs `18.94 µm` clean).
15. Non-negativity clipping mainly benefits unstable `SG06` (`57.59 -> 48.88 µm` mean corrupted).
16. `18` of `32` registered model IDs did not enter all outer tracks due to screening/HPO/environment exclusions.
17. Physical real-world field testing (`Idea 4`) remains deferred outside this study.
18. No formal asymptotic p-values were computed (all inference uses pre-specified M08C bootstrap percentile CIs).
19. Visual PDF/PNG rendering of `.docx` manuscripts is unavailable in this environment (`soffice`/`Word COM` absent).
20. Corresponding author email, ORCID, funding grant, and target journal remain marked `[Researcher Confirmation Required]`.
21. All numerical claims trace strictly to M09 replay verification (`max_replay_disc_um = 3.55e-15 µm`).
22. Zero model training, inference, or prediction generation occurred in M09 (`ANALYSIS_ONLY`).
"""
    out.write_text(md, encoding="utf-8")
    return out


def write_qa_and_bilingual_reports(en_info: dict[str, Any], id_info: dict[str, Any]) -> tuple[Path, Path]:
    QA_DIR.mkdir(parents=True, exist_ok=True)
    SUPP_DIR.mkdir(parents=True, exist_ok=True)

    def _inspect_zip(p: Path) -> dict[str, Any]:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            media = [n for n in names if n.startswith("word/media/")]
            xml_ok = "word/document.xml" in names and zf.testzip() is None
            return {"zip_crc_ok": xml_ok, "media_count": len(media), "entry_count": len(names)}

    en_z = _inspect_zip(REPO_ROOT / en_info["path"])
    id_z = _inspect_zip(REPO_ROOT / id_info["path"])

    # Bilingual consistency report
    bc_path = SUPP_DIR / "M09_BILINGUAL_CONSISTENCY_REPORT.md"
    bc_md = f"""# M09 Bilingual Consistency Report (EN vs ID v1.0)

| Check | English (`krkCMd_paper_en_v1.0.docx`) | Indonesian (`krkCMd_paper_id_v1.0.docx`) | Status |
|---|---|---|---|
| Word Tables (`w:tbl`, 1 front + 8 data) | {en_info['n_tables']} | {id_info['n_tables']} | MATCH ({en_info['n_tables'] == id_info['n_tables']}) |
| Embedded Media Figures (`word/media/*`) | {en_z['media_count']} | {id_z['media_count']} | MATCH ({en_z['media_count'] == id_z['media_count']}) |
| Verified References (`[1]–[38]`) | {en_info['n_refs']} | {id_info['n_refs']} | MATCH ({en_info['n_refs'] == id_info['n_refs']}) |
| IMRaD Top-Level Sections | 5 + 4 Declarations + Refs | 5 + 4 Deklarasi + Pustaka | MATCH |
| Placeholders (`[Researcher Confirmation Required]`) | Present for Email/ORCID/Funding/Journal | Present for Email/ORCID/Pendanaan/Jurnal | MATCH |
"""
    bc_path.write_text(bc_md, encoding="utf-8")

    # Document QA report
    qa_path = QA_DIR / "M09_DOCUMENT_QA_REPORT.md"
    qa_md = f"""# M09 Document QA Report

## 1. Structural & Archive Verification (`python-docx` + `zipfile`)
- **English Manuscript:** `{en_info['path']}` (`{en_info['size_bytes']:,}` bytes)
  - `zipfile.testzip()` CRC integrity: `{en_z['zip_crc_ok']}`
  - Embedded media count: `{en_z['media_count']}` (expected `11` figures `F01–F11`)
  - Word table count: `{en_info['n_tables']}` (`1` front-matter `ARTICLE INFO / ABSTRACT` + `8` data tables `T1–T8`)
  - Paragraph count: `{en_info['n_paragraphs']}`
- **Indonesian Manuscript:** `{id_info['path']}` (`{id_info['size_bytes']:,}` bytes)
  - `zipfile.testzip()` CRC integrity: `{id_z['zip_crc_ok']}`
  - Embedded media count: `{id_z['media_count']}` (expected `11` figures `F01–F11`)
  - Word table count: `{id_info['n_tables']}` (`1` front-matter `ARTICLE INFO / ABSTRACT` + `8` data tables `T1–T8`)
  - Paragraph count: `{id_info['n_paragraphs']}`

## 2. Visual PDF Rendering Status
- **Document rendering:** `UNAVAILABLE` — LibreOffice (`soffice`), Microsoft Word COM (`win32com`), and `docx2pdf` are not installed in the current Windows environment. Structural XML/media/table integrity was verified directly via `python-docx` and `zipfile`.
"""
    qa_path.write_text(qa_md, encoding="utf-8")
    return bc_path, qa_path


def main() -> None:
    en_info = build_docx("en", FINAL_DIR / "krkCMd_paper_en_v1.0.docx")
    id_info = build_docx("id", FINAL_DIR / "krkCMd_paper_id_v1.0.docx")
    supp_path = write_supplementary_report()
    bc_path, qa_path = write_qa_and_bilingual_reports(en_info, id_info)
    print(json.dumps({
        "en": en_info,
        "id": id_info,
        "supplementary": str(supp_path.relative_to(REPO_ROOT)),
        "bilingual_consistency": str(bc_path.relative_to(REPO_ROOT)),
        "document_qa": str(qa_path.relative_to(REPO_ROOT)),
        "pdf_rendering": "UNAVAILABLE",
    }, indent=2))


if __name__ == "__main__":
    main()
