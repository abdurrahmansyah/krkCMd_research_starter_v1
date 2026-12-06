"""PW05/PW07 Phase 4: Reconstruct Bilingual Publication Manuscripts v1.2 (EN & ID).

Generates:
  - manuscript/publication_v1.2/krkCMd_paper_en_v1.2.docx
  - manuscript/publication_v1.2/krkCMd_paper_id_v1.2.docx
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
PUB_DIR = REPO_ROOT / "manuscript" / "publication_v1.2"
TAB_DIR = PUB_DIR / "tables"
FIG_DIR = PUB_DIR / "figures"
LIT_DIR = PUB_DIR / "literature"


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _fmt(x: Any, d: int = 2) -> str:
    if x is None or str(x).strip() in {"", "nan", "NaN", "NA"}:
        return "NA"
    v = float(x)
    return "NA" if math.isnan(v) else f"{v:.{d}f}"


def _set_para(
    para: Any, text: str, *, font_name: str = "Times New Roman", size_pt: float = 9.0,
    bold: bool = False, italic: bool = False, align: Any = WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before: float = 0, space_after: float = 3.2, keep_with_next: bool = False,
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
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    pPr = p._p.get_or_add_pPr()
    cols_xml = '<w:cols w:num="1" w:space="454"/>' if num_cols == 1 else '<w:cols w:num="2" w:equalWidth="1" w:space="454"/>'
    sect_xml = (
        f'<w:sectPr {nsdecls("w")}>'
        '<w:type w:val="continuous"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="709" w:footer="709" w:gutter="0"/>'
        f'{cols_xml}</w:sectPr>'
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
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=2)
    _insert_para_before(anchor_el, doc, caption, size_pt=8.2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=2, keep_with_next=True)
    tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
    tbl.autofit = False
    n_cols = len(rows[0])
    total_w = 6.60 if full_width else 3.12
    s = sum(col_weights)
    col_widths = [Inches(total_w * w / s) for w in col_weights]

    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="3B5B7C"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="3B5B7C"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="none"/><w:right w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    ))

    font_sz = 7.6 if full_width else (7.0 if n_cols >= 5 else 7.4)
    for r_idx, row_data in enumerate(rows):
        trPr = tbl.rows[r_idx]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if r_idx == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx, c_idx)
            cell.width = col_widths[c_idx]
            if r_idx == 0:
                cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="EDF2F7"/>'))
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
        _insert_continuous_sect_break_before(anchor_el, doc, num_cols=1)


def _build_word_tables(lang: str) -> dict[str, tuple[str, list[list[str]], list[float], bool]]:
    t1 = _read_csv(TAB_DIR / "T1_dataset_characteristics.csv")
    t2 = _read_csv(TAB_DIR / "T2_model_families_and_selected_configs.csv")
    t3 = _read_csv(TAB_DIR / "T3_clean_and_corrupted_primary_22.csv")
    t5 = _read_csv(TAB_DIR / "T5_e01_e05_e10_profiles.csv")
    t6 = _read_csv(TAB_DIR / "T6_cross_protocol_sensitivity.csv")
    t7 = _read_csv(TAB_DIR / "T7_statistical_endpoints_and_intervals.csv")
    t8 = _read_csv(TAB_DIR / "T8_raw_vs_nonneg_and_references.csv")
    t9 = _read_csv(TAB_DIR / "T9_limitations_summary.csv")

    tables: dict[str, tuple[str, list[list[str]], list[float], bool]] = {}

    cap1 = "Table 1. krkCMd dataset characteristics across four concrete Series." if lang == "en" else "Tabel 1. Karakteristik dataset krkCMd pada empat Seri beton."
    r1 = [["Series", "N", "Images", "Gridlines", "ZW", "PW", "Mean / Max (µm)"]]
    for r in t1:
        r1.append([r["Series"], str(int(float(r["n_obs"]))), str(int(float(r["n_images"]))), str(int(float(r["n_gridlines"]))), str(int(float(r["n_zw"]))), str(int(float(r["n_pw"]))), f"{_fmt(r['man_mean_um'],1)} / {_fmt(r['man_max_um'],1)}"])
    tables["T1"] = (cap1, r1, [1.6, 0.65, 0.55, 0.7, 0.6, 0.65, 1.3], True)

    cap2 = "Table 2. Registered model families and outer evaluation participation." if lang == "en" else "Tabel 2. Keluarga model terdaftar dan partisipasi evaluasi luar."
    r2 = [["Family (IDs)", "Reg.", "3-Fold", "5-Fold", "LOSO", "Ref."]]
    cats: dict[str, list[dict[str, str]]] = {}
    for r in t2:
        cats.setdefault(r["category"], []).append(r)
    lbls = {"classical_boosting": "Classical ML (ML01–07)", "tabular_deep_learning": "Tabular DL (DL01–05)", "tabular_foundation": "Foundation (FM01–04)", "spatial_signal": "Spatial Signal (SG01–06)", "hybrid_custom": "Hybrid/Custom (HY01–05)", "reference_comparators": "Ref/Basic (RF01–05)"}
    for ck, g in cats.items():
        r2.append([lbls.get(ck, ck), str(len(g)), str(sum(x["in_primary_3fold"].lower() == "true" for x in g)), str(sum(x["in_5fold_sensitivity"].lower() == "true" for x in g)), str(sum(x["in_loso"].lower() == "true" for x in g)), str(sum(x["reference_track"].lower() == "true" for x in g))])
    r2.append(["Total (32 IDs)", "32", "14", "6", "5", "3"])
    tables["T2"] = (cap2, r2, [1.8, 0.5, 0.55, 0.55, 0.55, 0.5], False)

    cap3 = "Table 3. Primary 3-fold Protocol B benchmark across 22 unique pipelines (raw µm)." if lang == "en" else "Tabel 3. Tolok ukur utama Protocol B 3-fold pada 22 pipeline unik (µm mentah)."
    r3 = [["Pipeline", "CLEAN MAE", "RMSE", "CCC", "MeanCorr MAE", "Worst MAE (Cond)", "2D Pareto"]]
    for r in t3:
        star = "Yes*" if str(r["is_pareto_c_integrated"]).lower() == "true" else "No"
        r3.append([r["readable_name"], _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_clean_rmse_um"], 2), _fmt(r["raw_clean_ccc"], 4), _fmt(r["raw_mean_corrupted_mae_um"], 3), f"{_fmt(r['raw_worst_condition_mae_um'], 2)} ({r['raw_worst_condition_id'].split('_')[0]})", star])
    tables["T3"] = (cap3, r3, [2.1, 0.75, 0.6, 0.65, 0.85, 1.05, 0.6], True)

    cap5 = "Table 4. Objective-dependent performance profiles within Extra Trees." if lang == "en" else "Tabel 4. Profil performa bergantung-objektif pada keluarga Extra Trees."
    r5 = [["Profile Role", "Pipeline", "CLEAN MAE", "MeanCorr MAE", "Worst MAE (Cond)", "2D Pareto"]]
    for r in t5:
        r5.append([r["profile_role"], r["readable_name"], _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_mean_corrupted_mae_um"], 3), f"{_fmt(r['raw_worst_condition_mae_um'], 3)} ({r['raw_worst_condition_id'].split('_')[0]})", "Yes" if str(r["is_pareto_c_integrated"]).lower() == "true" else "No"])
    tables["T5"] = (cap5, r5, [1.35, 1.65, 0.8, 0.9, 1.25, 0.65], True)

    cap6 = "Table 5. Five-fold sensitivity and 4-Series LOSO MAE (µm)." if lang == "en" else "Tabel 5. Sensitivitas 5-fold dan LOSO 4-Seri MAE (µm)."
    r6 = [["Track", "Pipeline", "Folds", "N", "CLEAN MAE", "MeanCorr MAE", "Worst MAE"]]
    for r in t6:
        r6.append(["5-Fold" if "5Fold" in r["track"] else "LOSO", r["readable_name"], str(int(float(r["n_folds"]))), str(int(float(r["n_obs"]))), _fmt(r["raw_clean_mae_um"], 3), _fmt(r["raw_mean_corrupted_mae_um"], 3), _fmt(r["raw_worst_condition_mae_um"], 2)])
    tables["T6"] = (cap6, r6, [0.65, 2.15, 0.5, 0.65, 0.85, 0.9, 0.8], True)

    cap7 = "Table 6. Approved statistical endpoints and conditional bootstrap intervals (µm)." if lang == "en" else "Tabel 6. Titik akhir statistik dan interval bootstrap bersyarat (µm)."
    r7 = [["ID", "Model A - Model B (Objective)", "Obs Δ", "95% Marginal CI", "99.29% Bonferroni CI", "Disposition"]]
    ep_desc = {"C1a": "E06 - E01 (CLEAN)", "C1b": "E06 - E01 (MeanCorr)", "C2": "E06 - E07 (MeanCorr)", "C3": "E05 - E01 (MeanCorr)", "C4": "E10 - E07 (WorstCond)", "C5": "E09 - E01 (MeanCorr ZW)", "C6": "B09 - E01 (CLEAN)"}
    for r in t7:
        if r["scheme"] != "STRATIFIED_SERIES_IMAGE_CLUSTER" or r["estimand"] != "OBSERVATION_POOLED":
            continue
        disp = "Entirely > 0" if r["bonf_dir"] == "ENTIRELY_ABOVE_ZERO" else ("Entirely < 0" if r["bonf_dir"] == "ENTIRELY_BELOW_ZERO" else "Includes 0")
        r7.append([r["endpoint_id"], ep_desc[r["endpoint_id"]], _fmt(r["observed_delta_um"], 4), f"[{_fmt(r['marg_lo'],4)}, {_fmt(r['marg_hi'],4)}]", f"[{_fmt(r['bonf_lo'],4)}, {_fmt(r['bonf_hi'],4)}]", disp])
    tables["T7"] = (cap7, r7, [0.4, 1.9, 0.75, 1.3, 1.4, 0.85], True)

    cap8 = "Table 7. Raw versus nonnegative clipping impact on key pipelines (µm)." if lang == "en" else "Tabel 7. Dampak kliping non-negatif terhadap metrik mentah (µm)."
    r8 = [["Pipeline", "CLEAN Neg%", "Raw CLEAN", "NN CLEAN", "Raw MeanCorr", "NN MeanCorr"]]
    for r in t8:
        r8.append([r["readable_name"], f"{float(r['clean_neg_rate'])*100:.2f}%", _fmt(r["raw_clean_mae_um"], 3), _fmt(r["nonneg_clean_mae_um"], 3), _fmt(r["raw_mean_corrupted_mae_um"], 3), _fmt(r["nonneg_mean_corrupted_mae_um"], 3)])
    tables["T8"] = (cap8, r8, [2.1, 0.85, 0.85, 0.85, 0.95, 0.95], True)

    cap9 = "Table 8. Key scope and methodological limitations." if lang == "en" else "Tabel 8. Ringkasan batasan ruang lingkup dan metodologi."
    r9 = [["ID", "Category", "Documented Limitation"]]
    for r in t9:
        r9.append([r["lim_id"], r["category"], r["summary"]])
    tables["T9"] = (cap9, r9, [0.5, 1.3, 4.8], True)

    return tables


def _build_content(lang: str) -> dict[str, Any]:
    bib_rows = _read_csv(LIT_DIR / "PW03_REFERENCE_VERIFICATION_REGISTER.csv")
    refs = []
    for r in bib_rows:
        doi = "" if not str(r.get("doi_or_url", "")).strip() else f" {r['doi_or_url']}"
        refs.append(f"{r['new_ref_id']} {r['authors']} ({int(float(r['year']))}). {r['title']}. {r['venue']}.{doi}")

    if lang == "en":
        meta = {
            "title": "Beyond Clean Accuracy: Representation and Training Strategies for Robust Concrete Crack-Width Estimation",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Master's Program in Informatics Engineering, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Corresponding author: [Researcher Confirmation Required — corresponding author & ORCID pending confirmation]",
            "highlights_heading": "H I G H L I G H T S",
            "highlights": [
                "• Clean accuracy alone fails to predict degradation sensitivity in profile-based crack-width regression.",
                "• Raw+SNV representation with contrast augmentation (E05) reduces mean corrupted MAE by 38.3% (39.05 to 24.08 µm).",
                "• Distinct Extra Trees strategies optimize clean MAE (E01: 14.80 µm), mean corrupted MAE (E05), and worst-case MAE (E10: 29.77 µm).",
                "• Grouped 3-fold, 5-fold, LOSO, and paired image-cluster bootstrap evaluations confirm objective-dependent selection.",
            ],
            "keywords": "Concrete crack width; Quantitative measurement robustness; Spatial intensity profiles; Input representation; Photometric augmentation; TabICLv2; Grouped cross-validation",
            "article_history": "PW05–PW07 Researcher-Review Manuscript v1.2 | Target Journal: [Researcher Confirmation Required]",
            "abstract": (
                "Reliable AI-based crack-width estimation requires a balance between predictive accuracy and robustness to variations in visual information quality. "
                "This study investigates how model selection, input representation, and training augmentation influence this balance in concrete crack-width regression from direct one-dimensional spatial intensity profiles. "
                "A multi-paradigm experimental framework evaluates 22 unique predictive pipelines spanning 14 participating model families from a 32-ID registry using 19,098 reference-paired profiles (x1–x501) from the public krkCMd dataset under clean inputs and 16 controlled synthetic degradation conditions. "
                "Representation transformations (including per-profile standard normal variate normalization and raw+SNV concatenation), training-only photometric augmentation, and a deterministic multiscale 1D convolutional architecture (HY03) are evaluated as complementary robustness strategies. "
                "Extra Trees on raw profiles (E01) achieves the lowest observed clean mean absolute error (MAE) of 14.80 µm, closely matched by TabICLv2 (14.96 µm), yet degrades to 39.05 µm mean corrupted MAE and 132.78 µm under 0.6x contrast reduction. "
                "Combining raw and standardized intensity representations with training-only contrast augmentation (E05) reduces mean corrupted MAE by 38.3% to 24.08 µm, with a clean MAE of 19.30 µm; this reduction persists across grouped three-fold (-14.96 µm), five-fold (-15.23 µm), and leave-one-Series-out (-14.31 µm observation-pooled; -17.07 µm Series-balanced) evaluations. "
                "Standardized profiles with mixed augmentation (E10) achieve the lowest observed worst-condition MAE of 29.77 µm (clean MAE 25.57 µm), while single-stream HY03 (E06, fixed 50 epochs) provides a competitive accuracy–robustness trade-off (18.94 µm clean; 24.45 µm mean corrupted). "
                "Paired image-cluster bootstrap intervals (10,000 stratified draws) characterize conditional uncertainty across seven pre-specified endpoints. "
                "These findings establish distinct performance profiles for clean accuracy, average corruption robustness, and worst-condition robustness, highlighting the importance of representation and training design alongside architecture selection."
            ),
        }
        fig_caps = {
            1: "Figure 1. Spatial brightness profile under clean and contrast-compressed conditions.",
            2: "Figure 2. Multi-paradigm research framework for profile-based crack-width estimation.",
            3: "Figure 3. Grouped training-only augmentation and held-out synthetic degradation pipeline.",
            4: "Figure 4. Clean and mean corrupted MAE across primary Protocol B pipelines.",
            5: "Figure 5. Condition-wise sensitivity across clean and 16 synthetic perturbations.",
            6: "Figure 6. Two-dimensional accuracy–robustness Pareto frontier (raw clean vs mean corrupted MAE).",
            7: "Figure 7. Cross-protocol consistency of E05 minus E01 mean corrupted MAE.",
            8: "Figure 8. Conditional image-cluster bootstrap intervals across seven approved endpoints.",
        }
        sections = [
            ("1. Introduction", [
                "Quantitative measurement of surface crack width in concrete infrastructure is essential for structural condition assessment, serviceability verification, and durability modeling [1–4]. Automated vision-based workflows reduce manual inspection subjectivity and enable dense measurement across crack trajectories [5–9]. However, reliable quantitative estimation in engineering practice requires models that remain accurate not only on ideal laboratory acquisitions, but also when visual information quality varies due to illumination shifts, contrast compression, sensor noise, or optical blur [15, 31].",
                "When visual quality degrades, regression models trained solely on unperturbed inputs often experience severe error inflation because learned decision boundaries rely on absolute intensity magnitudes and local edge contrast [31, 32]. Existing crack-width studies address visual degradation primarily through two-dimensional image restoration, segmentation architecture refinement, or post-processing calibration [3, 4, 8]. A complementary computational setting concerns direct regression from one-dimensional spatial intensity profiles extracted perpendicular to crack trajectories [5, 6]. Understanding how predictive model families, input representations, and training augmentation shape accuracy and robustness in this direct profile-regression setting remains an important open question.",
                "Addressing this question requires disciplined evaluation protocols. Random row-wise data splitting leaks spatially adjacent profiles from the same crack image into both training and test sets, artificially inflating apparent performance [34]. Likewise, evaluating solely on clean-condition aggregates masks catastrophic tail failures under specific degradations such as contrast loss, and overlooks hierarchical clustering across repeated gridlines and concrete specimens [35, 37].",
                "Accordingly, this study investigates reliable AI-based quantitative measurement under degraded observations through the concrete crack-width regression medium using the public krkCMd corpus (19,098 spatial brightness profiles across 36 images and four concrete Series) [6]. Three focused research questions guide the evaluation: (RQ1) How do diverse predictive model paradigms—spanning conventional tree ensembles [15–19], tabular deep learning [20–23], tabular foundation models including TabICLv2 [24–26], adapted spatial signal regressors [27–30], and a custom multiscale 1D convolutional network (HY03)—compare in clean-input accuracy and robustness under controlled intensity-profile degradation? (RQ2) How do input representation and training-only augmentation influence the accuracy–robustness trade-off in direct crack-width regression? (RQ3) Do preferred predictive strategies differ according to clean accuracy, average corruption robustness, and worst-condition robustness, and how consistent are these findings across internal grouped evaluation protocols?",
                "The study makes four bounded contributions: (1) a multi-paradigm grouped benchmark of 22 unique pipelines under clean inputs and 16 controlled synthetic perturbations; (2) an empirical analysis of how standardized profile representations and training-only photometric augmentation shift clean accuracy versus corruption robustness; (3) evidence of distinct objective-dependent model-selection profiles for clean, average-corruption, and worst-condition objectives; and (4) grouped sensitivity analyses (three-fold, five-fold, and leave-one-Series-out) paired with conditional image-cluster bootstrap uncertainty characterization.",
            ]),
            ("2. Materials and Methods", [
                "2.1 Research Framework and Experimental Scope. The experimental framework links multi-paradigm model comparison, controlled representation and training-only augmentation, 16 deterministic test-time perturbations, and grouped cross-validation (Figure 2). All scientific model training and resampling cycles follow frozen approved configurations, and the study strictly evaluates direct 1D spatial intensity-profile regression rather than end-to-end 2D image segmentation.",
                "2.2 Dataset Structure and Measurement Reference. Experiments use the raw krkCMd dataset [6] (SHA-256 verified, 19,098 observations, 510 columns) acquired from flatbed optical scans at 6,400 dpi (physical scale 3.96875 µm/px). Each row provides 501 spatial brightness features x1–x501 (grayscale intensity 0–255) paired with a manual optical reference width MANwidth (0.00–813.59 µm; 4,900 exact zero-width and 14,198 positive-width observations) (Table 1, Figure 1). Observations are hierarchically nested within four concrete Series, 36 Series+Image groups, 3,183 Gridlines, and six healing Stages (1–6). Historical columns AEDwidth and DLMwidth are excluded from AI model inputs and retained solely for qualified descriptive comparison. MANwidth is treated as a manual reference measurement subject to human measurement uncertainty.",
                "2.3 Input Representations and Preprocessing. Six frozen representations are evaluated: RP00 raw brightness (501 features), RP01 per-profile mean centering (501), RP02 per-profile Standard Normal Variate SNV(x) = (x - mean(x)) / max(std(x, ddof=0), 1e-8) [38] (501), RP03 first spatial derivative (501), RP04 Gaussian-smoothed derivative (501), and RP05 concatenation [RP00(x), RP02(x)] (1,002 features). Notably, RP05 retains raw brightness and contrast alongside SNV rather than removing all scale information, and krkCMd profiles represent spatial pixel coordinates rather than wavelength spectra.",
                "2.4 Predictive Model Families. Thirty-two permanent model IDs were pre-registered across classical ML (ML01–ML07), tabular deep learning (DL01–DL05), tabular foundation models (FM01–FM04, where FM03 is TabICLv2 [25] and FM01/FM02 are TabPFN candidates blocked by licensing), spatial signal regressors (SG01–SG06, where SG06 is MultiROCKET-HYDRA Regression [28, 29]), hybrid architectures (HY01–HY05), and reference comparators (RF01–RF05) (Table 2). Following screening and hyperparameter optimization (95 configuration slots: 92 completed, 3 duplicate/reused), 22 unique pipelines spanning 14 distinct model IDs entered primary evaluation (aliases E01=B01 Extra Trees Raw; E02=B04 LightGBM Raw).",
                "2.5 Controlled Input Degradation and Training Augmentation. Held-out test folds are evaluated under CLEAN plus 16 deterministic synthetic profile perturbations (P01–P16) [31] spanning brightness shifts (-20, +20, -40, +40), contrast scaling (0.8x, 1.2x, 0.6x), Gaussian noise (sigma=5, 10), Gaussian smoothing (sigma=1), gamma (0.7, 1.5), illumination gradient (+/-20), salt-and-pepper impulse noise (p=0.02), 4x downsampling, and combined contrast+brightness+noise, assuming label preservation (Figure 3). Separately, training-only augmentations (PCG64 deterministic, 2x fitting expansion with unchanged MANwidth; no blur) apply AU00 (none), AU01 (brightness U[-40, 40]), AU02 (contrast U[0.6, 1.4] around profile mean), AU03 (Gaussian noise sigma U[0, 10]), or AU04 (contrast -> brightness -> noise -> single clip).",
                "2.6 HY03 Multiscale CNN and Controlled Comparisons. The deterministic HY03 v1.1 branch (61,056 params) applies three parallel standard convolutions (k=3, 7, 15; 1->16 channels; dilation=1; GELU), concatenation (48ch), Conv1d(48->64, k=5), MaxPool1d(2), Conv1d(64->64, k=3), a fixed non-trainable [250, 8] adaptive-average-equivalent pooling buffer, Flatten(512), and Linear(512->64). E06 uses single-stream Raw + AU04_UM01 (fixed 50 epochs, 63,169 trainable params), whereas E11 uses V06 Dual Gated fusion + AU04 (fixed 100 epochs, 132,481 params; retained display alias DUAL_CONCAT). Because augmentation doubles fitting rows, diversity and training exposure co-occur in AU01–AU04 comparisons.",
                "2.7 Evaluation Protocols, Metrics, Pareto Objective, and Uncertainty. Unlike historical exploratory Protocol A (image overlap remained), primary evaluation uses 3-fold Series+Image grouped CV (6,246 / 6,444 / 6,408 held-out rows; 66 slots) [34]. Sensitivity uses 5-fold grouped CV (10 complete pipelines + partial 4/5-fold FM03 after Fold 0 G08 failure; no accepted E06 due to loader failures) and 4-Series LOSO (8 complete pipelines); neither constitutes external-dataset validation. Primary metrics use raw predictions (MAE, RMSE, Lin's CCC [36], mean corrupted MAE, and model-specific worst-condition MAE), while post-hoc nonnegative clipping max(0, y_raw) is reported separately. The accepted Pareto frontier is two-dimensional (minimizing raw clean MAE and raw mean corrupted MAE). Conditional uncertainty (M08C) evaluates seven pre-specified endpoints (C1a–C6, Table 6) specified before resampling but after descriptive outcome access, using 10,000 Series-stratified paired image-cluster bootstrap draws [35, 37] (marginal 95% and Bonferroni 99.29% percentile intervals) without formal hypothesis testing.",
            ]),
            ("3. Results", [
                "3.1 Clean-Input Predictive Performance. Across all 22 primary Protocol B pipelines (Table 3, Figure 4), Extra Trees on raw profiles (E01/B01) achieves the lowest clean MAE at 14.799 µm (RMSE 32.088 µm, CCC 0.9737), closely followed by Random Forest (B02, 14.948 µm) and TabICLv2 (B09, 14.959 µm). Single-stream HY03 (E06) records 18.941 µm clean MAE.",
                "3.2 Corruption Sensitivity. Under the 16 synthetic perturbations, unenhanced clean leaders degrade severely (Figure 5): E01 increases to 39.046 µm mean corrupted MAE and 132.782 µm under 0.6x contrast reduction (P10), while TabICLv2 (B09) degrades to 41.685 µm mean corrupted MAE (127.979 µm worst).",
                "3.3 Representation and Training Augmentation (E01 vs E05). Combining raw+SNV concatenation with training-only contrast augmentation (E05) reduces mean corrupted MAE by 38.3% from 39.046 to 24.084 µm and reduces worst-condition MAE from 132.782 to 34.218 µm (P08 brightness -40), accompanied by a clean-MAE trade-off of 19.304 µm (C3 = -14.962 µm, 99.29% CI [-20.568, -9.772] µm).",
                "3.4 Multiscale CNN Performance and Raw vs Nonnegative Policy. Single-stream HY03 (E06) achieves 24.451 µm mean corrupted MAE (-37.4% vs E01, worst 34.725 µm), whereas dual-gated E11 records 20.287 µm clean / 26.021 µm mean corrupted MAE. Separating raw from post-hoc nonnegative clipping (Table 7) reveals that E06 produces 9.195% negative predictions on clean inputs (clipping shifts clean MAE from 18.941 to 18.531 µm and mean corrupted from 24.451 to 24.005 µm), TabICLv2 B09 produces 4.288%, and MultiROCKET-HYDRA B11 produces 11.111% (mean corrupted 50.594 to 48.667 µm), whereas Extra Trees E01 and E05 maintain 0.00% negative predictions.",
                "3.5 Objective-Dependent Trade-Offs and 2D Pareto Frontier. Six pipelines populate the two-dimensional Pareto frontier (E01/B01, B02, E03, E04, E06, E05; Figure 6). Within Extra Trees (Table 4), distinct configurations optimize each objective: E01 leads clean MAE (14.799 µm), E05 leads mean corrupted MAE (24.084 µm), and E10 (SNV + AU04 mixed) achieves the lowest model-specific worst-condition MAE (29.770 µm under P11 gamma) at a clean-MAE cost of 25.571 µm.",
                "3.6 Zero-Width Subgroup Reliability. On the 4,900 zero-width profiles, RealMLP Raw+SNV Noise (E09) achieves 8.609 µm clean ZW MAE and reduces mean corrupted ZW MAE relative to E01 (C5 = -2.911 µm, 99.29% CI [-4.413, -1.763] µm).",
                "3.7 Evaluation Protocol Sensitivity (3-Fold, 5-Fold, LOSO). Five-fold sensitivity and 4-Series LOSO confirm that E05 minus E01 robustness gains persist across splits: -14.962 µm (3-fold), -15.230 µm (5-fold), -14.311 µm (LOSO observation-pooled), and -17.067 µm (LOSO Series-balanced) (Table 5, Figure 7). In 5-fold sensitivity, FM03 TabICLv2 failed Fold 0 under gate G08 (0.1241 > 0.10 µm), yielding a 4/5-fold matched N=15,264 clean difference of +0.4396 µm (15.597 vs 15.157 µm) compared with +0.3560 µm in restricted 3-fold and +0.1596 µm in full 3-fold. In LOSO, C2 (E06 - E07 mean corrupted MAE) reverses direction from +0.295 µm (3-fold) to -0.639 µm (LOSO obs-pooled) and -0.223 µm (LOSO Series-balanced).",
                "3.8 Conditional Statistical Uncertainty and Historical References. Across the seven endpoints (Table 6, Figure 8), four 99.29% Bonferroni intervals lie entirely on one side of zero (C1a [+2.717, +5.673], C1b [-20.475, -9.258], C3 [-20.568, -9.772], C5 [-4.413, -1.763] µm), while three include zero (C2 [-0.740, +1.129], C4 [-2.884, +1.315], C6 [-0.396, +0.710] µm). Stored historical references record DLMwidth at 13.855 µm and AEDwidth at 34.054 µm clean MAE; prospective RF03 AED reproduction failed (295 mismatches, max 234.156 µm) and RF05 remained blocked.",
            ]),
            ("4. Discussion", [
                "4.1 Beyond Clean-Input Accuracy. These results demonstrate that clean-input accuracy alone does not characterize quantitative measurement reliability under degraded inputs. Extra Trees (E01) and TabICLv2 (B09) exploit unperturbed intensity magnitudes and local contrast cues that fail sharply when contrast drops to 0.6x (P10). Consequently, model selection must account for the intended operating envelope.",
                "4.2 Representation, Augmentation, and Objective-Dependent Selection. Combining raw and SNV profiles with contrast augmentation (E05) preserves raw scale information while exposing tree splits to contrast-rescaled realizations, cutting mean corrupted MAE by 38.3%. Pure SNV with mixed augmentation (E10) further stabilizes worst-condition error (29.770 µm) by removing profile-level offset and scale, albeit at a clean-accuracy penalty (25.571 µm). Because AU01–AU04 double the fitting sample count, augmentation diversity and training exposure co-occur and cannot be isolated as independent causal mechanisms without dedicated update-matched controls.",
                "4.3 HY03 Positioning and Cross-Domain Context. Single-stream HY03 (E06) sits on the 2D Pareto frontier and performs competitively with enhanced tree ensembles, though it does not universally outperform E05 (C2 includes zero in 3-fold and reverses in LOSO) and experienced five original loader failures in 5-fold sensitivity. Together with spectroscopy [32, 33, 38] and tabular foundation-model calibration studies [25], these findings indicate that robustness is shaped jointly by representation, training strategy, and model architecture within the evaluated profile-regression setting.",
                "4.4 Relationship to Image-Based Crack Methods and Limitations. Compared with 2D generative restoration, segmentation-based geometry, and calibrated post-processing [3, 4, 8] or original DLM/AED systems [5, 6], direct 1D profile regression offers a compact benchmark medium but lacks independent 2D field validation. Key limitations (Table 8) include reliance on a single public dataset (4 Series, 36 images), synthetic 1D perturbations assuming label preservation, overlapping CV training sets, post-descriptive endpoint timing without formal p-values, incomplete 5-fold FM03/HY03 coverage, and non-equivalent provenance for stored DLM/AED baselines. Future research should pursue compatible external crack-image datasets with calibrated physical scales and image-to-profile acquisition variability.",
            ]),
            ("5. Conclusions", [
                "Clean-input accuracy alone does not establish robustness in profile-based concrete crack-width estimation. Across 19,098 krkCMd profiles and 22 grouped pipelines, Extra Trees and TabICLv2 achieve strong clean accuracy (~14.8–15.0 µm MAE) yet degrade severely under synthetic contrast compression (>127 µm). Raw+SNV representation paired with training-only contrast augmentation (E05) reduces mean corrupted MAE by 38.3% (to 24.08 µm) across 3-fold, 5-fold, and LOSO splits, while pure SNV with mixed augmentation (E10) achieves the lowest worst-condition MAE (29.77 µm) and single-stream HY03 (E06) offers a competitive trade-off. Robustness-oriented quantitative estimation therefore depends on input representation and training strategy alongside model architecture, making selection dependent on the target measurement objective.",
            ]),
        ]
        declarations = [
            ("CRediT Authorship Contribution Statement", "[Researcher Confirmation Required]"),
            ("Declaration of Competing Interest", "[Researcher Confirmation Required]"),
            ("Funding", "[Researcher Confirmation Required]"),
            ("AI-Assisted Writing Disclosure", "[Researcher Confirmation Required]"),
            ("Data and Code Availability", "[Researcher Confirmation Required — source dataset krkCMd available via [6]]"),
        ]
    else:
        meta = {
            "title": "Melampaui Akurasi pada Kondisi Normal: Strategi Representasi dan Pelatihan untuk Estimasi Lebar Retak Beton yang Robust",
            "authors": "Nur Ridho Abdurrahmansyah",
            "affiliation": "Program Magister Teknik Informatika, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
            "corresponding": "*Penulis korespondensi: [Researcher Confirmation Required — email & ORCID menunggu konfirmasi peneliti]",
            "highlights_heading": "P O I N   U T A M A",
            "highlights": [
                "• Akurasi kondisi normal semata gagal memprediksi sensitivitas degradasi pada regresi lebar retak berbasis profil.",
                "• Representasi raw+SNV dengan augmentasi kontras (E05) menurunkan MAE terkorupsi rata-rata sebesar 38,3% (39,05 menjadi 24,08 µm).",
                "• Strategi Extra Trees yang berbeda mengoptimalkan MAE bersih (E01: 14,80 µm), MAE terkorupsi rata-rata (E05), dan MAE kondisi terburuk (E10: 29,77 µm).",
                "• Evaluasi berkelompok 3-fold, 5-fold, LOSO, dan bootstrap klaster-citra mengonfirmasi pemilihan model bergantung pada objektif.",
            ],
            "keywords": "Lebar retak beton; Ketahanan pengukuran kuantitatif; Profil intensitas spasial; Representasi input; Augmentasi fotometrik; TabICLv2; Validasi silang berkelompok",
            "article_history": "Manuskrip Tinjauan Peneliti PW05–PW07 v1.2 | Jurnal Target: [Researcher Confirmation Required]",
            "abstract": (
                "Estimasi lebar retak beton berbasis AI yang andal menuntut keseimbangan antara akurasi prediktif dan ketahanan terhadap variasi kualitas informasi visual. "
                "Studi ini menyelidiki bagaimana pemilihan model, representasi input, dan augmentasi pelatihan memengaruhi keseimbangan tersebut pada regresi lebar retak beton langsung dari profil intensitas spasial satu dimensi. "
                "Kerangka eksperimen multiparadigma mengevaluasi 22 pipeline prediktif unik yang mencakup 14 keluarga model berpartisipasi dari registri 32 ID menggunakan 19.098 profil berpasangan acuan (x1–x501) dari dataset publik krkCMd pada kondisi bersih dan 16 kondisi degradasi sintetis terkontrol. "
                "Transformasi representasi (termasuk normalisasi standard normal variate per-profil dan konkatenasi raw+SNV), augmentasi fotometrik khusus pelatihan, serta arsitektur konvolusional 1D multiskala deterministik (HY03) dievaluasi sebagai strategi peningkatan ketahanan yang saling melengkapi. "
                "Extra Trees pada profil mentah (E01) mencapai MAE kondisi bersih terendah sebesar 14,80 µm, diikuti ketat oleh TabICLv2 (14,96 µm), namun merosot menjadi 39,05 µm pada MAE terkorupsi rata-rata dan 132,78 µm saat kontras turun 0,6x. "
                "Penggabungan representasi intensitas mentah dan terstandardisasi dengan augmentasi kontras khusus pelatihan (E05) menurunkan MAE terkorupsi rata-rata sebesar 38,3% menjadi 24,08 µm (MAE bersih 19,30 µm); penurunan ini konsisten pada evaluasi berkelompok 3-fold (-14,96 µm), 5-fold (-15,23 µm), dan leave-one-Series-out (-14,31 µm pooled observasi; -17,07 µm seimbang-Seri). "
                "Profil terstandardisasi dengan augmentasi campuran (E10) mencapai MAE kondisi terburuk terendah sebesar 29,77 µm (MAE bersih 25,57 µm), sementara HY03 aliran-tunggal (E06, 50 epoch tetap) memberikan trade-off akurasi–ketahanan yang kompetitif (18,94 µm bersih; 24,45 µm terkorupsi rata-rata). "
                "Interval bootstrap klaster-citra berpasangan (10.000 penarikan terstratifikasi) mengkarakterisasi ketidakpastian bersyarat pada tujuh titik akhir yang ditetapkan sebelum resampling. "
                "Temuan ini menegaskan profil performa berbeda untuk akurasi bersih, ketahanan rata-rata, dan ketahanan kondisi terburuk, serta menyoroti pentingnya desain representasi dan pelatihan di samping pemilihan arsitektur."
            ),
        }
        fig_caps = {
            1: "Gambar 1. Profil intensitas kecerahan spasial pada kondisi normal dan kompresi kontras.",
            2: "Gambar 2. Kerangka penelitian multiparadigma untuk estimasi lebar retak berbasis profil.",
            3: "Gambar 3. Alur augmentasi khusus pelatihan dan evaluasi degradasi sintetis pada data uji.",
            4: "Gambar 4. MAE kondisi bersih dan terkorupsi rata-rata pada pipeline utama Protocol B.",
            5: "Gambar 5. Sensitivitas per kondisi pada kondisi bersih dan 16 perturbasi sintetis.",
            6: "Gambar 6. Batas Pareto dua dimensi akurasi–ketahanan (MAE bersih vs terkorupsi rata-rata).",
            7: "Gambar 7. Konsistensi lintas-protokol selisih MAE terkorupsi rata-rata E05 minus E01.",
            8: "Gambar 8. Interval bootstrap klaster-citra bersyarat pada tujuh titik akhir yang disetujui.",
        }
        sections = [
            ("1. Pendahuluan", [
                "Pengukuran kuantitatif lebar retak permukaan pada infrastruktur beton sangat penting untuk penilaian kondisi struktur, kelayakan layan, dan pemodelan durabilitas [1–4]. Alur kerja berbasis visi otomatis mengurangi subjektivitas inspeksi manual dan memungkinkan pengukuran rapat sepanjang lintasan retak [5–9]. Namun pengukuran kuantitatif yang andal menuntut model yang tetap akurat tidak hanya pada akuisisi laboratorium ideal, melainkan juga ketika kualitas visual berubah akibat pergeseran iluminasi, kompresi kontras, derau sensor, atau kekaburan optik [15, 31].",
                "Ketika kualitas visual menurun, model regresi yang dilatih hanya pada data tanpa gangguan kerap mengalami lonjakan galat karena batas keputusan bergantung pada magnitudo intensitas absolut dan kontras tepi lokal [31, 32]. Studi terdahulu umumnya menangani degradasi visual melalui restorasi citra 2D, penyempurnaan segmentasi, atau kalibrasi pasca-pemrosesan [3, 4, 8]. Konteks komputasional komplementer adalah regresi langsung dari profil intensitas spasial 1D [5, 6]. Bagaimana keluarga model, representasi input, dan augmentasi pelatihan membentuk akurasi serta ketahanan pada regresi profil langsung masih memerlukan evaluasi sistematis.",
                "Evaluasi tersebut juga membutuhkan protokol yang disiplin. Pemisahan acak tingkat baris membocorkan profil berdekatan dari citra yang sama [34], sedangkan rata-rata kondisi bersih menutupi kegagalan ekor pada penurunan kontras serta mengabaikan struktur klaster citra dan spesimen [35, 37]. Oleh karena itu, studi ini mengevaluasi pengukuran kuantitatif yang andal di bawah observasi terdegradasi melalui korpus krkCMd (19.098 profil dari 36 citra dan empat Seri beton) [6] dengan tiga pertanyaan penelitian: (RQ1) bagaimana perbandingan paradigma model [15–30] pada kondisi bersih dan terdegradasi; (RQ2) bagaimana pengaruh representasi dan augmentasi pelatihan terhadap trade-off akurasi–ketahanan; dan (RQ3) apakah strategi terbaik berbeda menurut objektif akurasi bersih, ketahanan rata-rata, dan ketahanan kondisi terburuk lintas protokol berkelompok.",
                "Kontribusi studi meliputi empat hal: (1) tolok ukur berkelompok multiparadigma pada 22 pipeline unik di bawah kondisi bersih dan 16 perturbasi sintetis; (2) analisis empiris efek representasi terstandardisasi dan augmentasi fotometrik khusus pelatihan; (3) bukti profil pemilihan model bergantung-objektif; serta (4) sensitivitas 3-fold, 5-fold, dan LOSO yang dilengkapi ketidakpastian bootstrap klaster-citra bersyarat.",
            ]),
            ("2. Bahan dan Metode", [
                "2.1 Kerangka Penelitian dan Ruang Lingkup. Kerangka penelitian menghubungkan perbandingan model multiparadigma, representasi dan augmentasi khusus pelatihan, 16 perturbasi uji deterministik, serta validasi silang berkelompok (Gambar 2). Studi ini berfokus secara ketat pada regresi profil intensitas spasial 1D langsung.",
                "2.2 Struktur Dataset dan Pengukuran Acuan. Dataset krkCMd [6] (SHA-256 terverifikasi, 19.098 baris, 510 kolom) berasal dari pemindaian optik 6.400 dpi (skala fisik 3,96875 µm/px). Tiap baris memuat 501 fitur intensitas spasial x1–x501 (0–255) dengan acuan manual MANwidth (0,00–813,59 µm; 4.900 lebar-nol dan 14.198 lebar-positif) pada 4 Seri, 36 citra, 3.183 Gridline, dan 6 Stage (Tabel 1, Gambar 1). Kolom AEDwidth dan DLMwidth tidak menjadi input AI dan hanya diaudit secara deskriptif.",
                "2.3 Representasi Input dan Prapemrosesan. Enam representasi beku dievaluasi: RP00 mentah (501), RP01 pemusatan rata-rata (501), RP02 Standard Normal Variate per-profil SNV(x) = (x - mean(x)) / max(std(x, ddof=0), 1e-8) [38] (501), RP03 turunan spasial pertama (501), RP04 turunan berpenghalus Gaussian (501), dan RP05 konkatenasi [RP00(x), RP02(x)] (1.002 fitur yang mempertahankan informasi kecerahan dan kontras mentah bersama SNV).",
                "2.4 Keluarga Model Prediktif. Tiga puluh dua ID permanen didaftarkan pada kategori ML klasik (ML01–ML07), DL tabular (DL01–DL05), model fondasi tabular (FM01–FM04, dengan FM03 = TabICLv2 [25] dan FM01/FM02 kandidat TabPFN terhalang lisensi), sinyal spasial (SG01–SG06, dengan SG06 = MultiROCKET-HYDRA Regression [28, 29]), hibrida (HY01–HY05), dan pembanding (RF01–RF05) (Tabel 2). Sebanyak 22 pipeline unik (14 ID model berpartisipasi) masuk evaluasi utama (alias E01=B01, E02=B04).",
                "2.5 Degradasi Input, Augmentasi Pelatihan, dan HY03. Data uji dievaluasi pada CLEAN dan 16 perturbasi sintetis (P01–P16) [31] dengan asumsi label tetap (Gambar 3). Augmentasi khusus pelatihan (PCG64, ekspansi 2x tanpa blur) menerapkan AU00, AU01 (kecerahan U[-40, 40]), AU02 (kontras U[0,6, 1,4]), AU03 (derau U[0, 10]), atau AU04 (kontras -> kecerahan -> derau -> kliping). Cabang HY03 v1.1 (61.056 parameter) memakai konvolusi paralel standar (k=3, 7, 15; dilation=1; GELU) dan pooling ekuivalen tetap [250, 8]; E06 adalah aliran-tunggal Raw + AU04_UM01 (50 epoch, 63.169 parameter) sedangkan E11 adalah V06 Dual Gated + AU04 (100 epoch, 132.481 parameter).",
                "2.6 Protokol Evaluasi, Metrik, Pareto 2D, dan Ketidakpastian. Evaluasi utama memakai CV berkelompok Series+Image 3-fold (6.246 / 6.444 / 6.408 baris) [34], dilengkapi sensitivitas 5-fold (10 penuh + FM03 parsial 4/5; tanpa E06) dan LOSO 4-Seri (8 penuh). Metrik utama memakai prediksi mentah (MAE, RMSE, CCC [36]) dan kliping non-negatif max(0, y_raw) dilaporkan terpisah. Batas Pareto adalah 2D (MAE bersih mentah vs MAE terkorupsi rata-rata mentah). Ketidakpastian bersyarat (M08C) mengevaluasi tujuh titik akhir (C1a–C6, Tabel 6) melalui 10.000 penarikan bootstrap klaster-citra terstratifikasi-Seri [35, 37] tanpa uji hipotesis formal.",
            ]),
            ("3. Hasil", [
                "3.1 Akurasi Kondisi Bersih dan Sensitivitas Korupsi. Pada Protocol B 3-fold (Tabel 3, Gambar 4), Extra Trees mentah (E01/B01) meraih MAE bersih terendah 14,799 µm (CCC 0,9737), diikuti Random Forest (14,948 µm) dan TabICLv2 (B09, 14,959 µm), sementara HY03 E06 mencapai 18,941 µm. Namun pada P01–P16 (Gambar 5), E01 memburuk ke 39,046 µm rata-rata dan 132,782 µm pada P10 (kontras 0,6x), serta TabICLv2 B09 ke 41,685 µm.",
                "3.2 Representasi dan Augmentasi (E01 vs E05) serta HY03. Penggabungan raw+SNV dengan augmentasi kontras (E05) memangkas MAE terkorupsi rata-rata sebesar 38,3% menjadi 24,084 µm (terburuk 34,218 µm; bersih 19,304 µm; C3 = -14,962 µm, IK 99,29% [-20,568; -9,772] µm). HY03 E06 mencapai 24,451 µm (-37,4%), sedangkan E11 mencapai 20,287 µm bersih / 26,021 µm terkorupsi rata-rata. Pemisahan metrik mentah dan non-negatif (Tabel 7) menunjukkan E06 menghasilkan 9,195% prediksi negatif (kliping menggeser MAE bersih 18,941 -> 18,531 µm) dan MultiROCKET-HYDRA B11 menghasilkan 11,111% (terkorupsi 50,594 -> 48,667 µm), sedangkan E01 dan E05 mempertahankan 0,00%.",
                "3.3 Trade-Off Bergantung-Objektif, Subgrup Lebar-Nol, dan Sensitivitas Protokol. Enam pipeline membentuk batas Pareto 2D (E01, B02, E03, E04, E06, E05; Gambar 6). Di dalam Extra Trees (Tabel 4), E01 unggul pada kondisi bersih (14,799 µm), E05 pada rata-rata korupsi (24,084 µm), dan E10 (SNV + AU04) pada kondisi terburuk (29,770 µm; bersih 25,571 µm). Pada 4.900 observasi lebar-nol, E09 mencapai C5 = -2,911 µm [-4,413; -1,763]. Keunggulan E05 vs E01 bertahan pada 3-fold (-14,962 µm), 5-fold (-15,230 µm), LOSO pooled (-14,311 µm), dan LOSO seimbang-Seri (-17,067 µm) (Tabel 5, Gambar 7). Pada 5-fold, FM03 gagal Fold 0 (G08 0,1241 > 0,10 µm; dukungan bersama N=15.264: +0,4396 vs +0,3560 µm pada 3-fold terbatas), sedangkan pada LOSO C2 berbalik arah (+0,295 -> -0,639 µm).",
                "3.4 Ketidakpastian Bersyarat dan Referensi Historis. Empat interval Bonferroni 99,29% terpisah tegas dari nol (C1a, C1b, C3, C5) dan tiga mencakup nol (C2, C4, C6) (Tabel 6, Gambar 8). Referensi tersimpan mencatat DLMwidth 13,855 µm dan AEDwidth 34,054 µm (reproduksi RF03 gagal; RF05 terblokir).",
            ]),
            ("4. Pembahasan", [
                "4.1 Melampaui Akurasi Kondisi Normal dan Peran Representasi. Akurasi bersih semata gagal memprediksi ketahanan terhadap kompresi kontras (P10). Penggabungan raw+SNV dengan augmentasi kontras (E05) mempertahankan skala mentah sekaligus melatih pohon pada variasi kontras, sementara SNV murni (E10) menekan galat terburuk (29,770 µm) dengan penalti akurasi bersih. Karena AU01–AU04 menggandakan baris latih, keragaman augmentasi dan paparan pelatihan terjadi bersamaan.",
                "4.2 Posisi HY03, Konteks Literatur, dan Keterbatasan. HY03 E06 kompetitif di batas Pareto 2D namun tidak mengungguli E05 secara universal. Mengacu literatur spektroskopi [32, 33, 38] dan fondasi tabular [25], ketahanan dibentuk bersama oleh representasi, pelatihan, dan arsitektur. Keterbatasan utama (Tabel 8) meliputi satu dataset publik (4 Seri, 36 citra), perturbasi sintetis 1D, tumpang-tindih latih CV, penetapan titik akhir pasca-akses deskriptif, cakupan parsial 5-fold, dan ketidaksetaraan provenans DLM/AED.",
            ]),
            ("5. Kesimpulan", [
                "Akurasi kondisi normal saja tidak menjamin ketahanan pada estimasi lebar retak beton berbasis profil. Extra Trees dan TabICLv2 unggul pada kondisi bersih (~14,8–15,0 µm) namun rentan terhadap penurunan kontras (>127 µm). Strategi representasi raw+SNV dan augmentasi kontras (E05) memangkas galat terkorupsi rata-rata sebesar 38,3% lintas 3-fold, 5-fold, dan LOSO, sementara E10 meminimalkan galat kondisi terburuk (29,77 µm). Dengan demikian, ketahanan estimasi kuantitatif ditentukan bersama oleh representasi input, strategi pelatihan, dan arsitektur model sesuai objektif pengukuran.",
            ]),
        ]
        declarations = [
            ("Pernyataan Kontribusi Penulis (CRediT)", "[Researcher Confirmation Required]"),
            ("Pernyataan Konflik Kepentingan", "[Researcher Confirmation Required]"),
            ("Pendanaan", "[Researcher Confirmation Required]"),
            ("Pengungkapan Penulisan Berbantuan AI", "[Researcher Confirmation Required]"),
            ("Ketersediaan Data dan Kode", "[Researcher Confirmation Required — dataset sumber krkCMd tersedia melalui [6]]"),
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
    for el in children[sect_idx + 1 : -1]:
        body.remove(el)

    fig_files = {
        1: FIG_DIR / "F1_measurement_robustness.png",
        2: FIG_DIR / "F2_research_framework.png",
        3: FIG_DIR / "F3_experimental_methodology.png",
        4: FIG_DIR / "F4_model_performance.png",
        5: FIG_DIR / "F5_corruption_sensitivity.png",
        6: FIG_DIR / "F6_accuracy_robustness_tradeoffs.png",
        7: FIG_DIR / "F7_cross_protocol_consistency.png",
        8: FIG_DIR / "F8_conditional_uncertainty.png",
    }

    for sec_idx, (sec_title, sec_paras) in enumerate(content["sections"], 1):
        _insert_para_before(final_sect, doc, sec_title, size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=7, space_after=3, keep_with_next=True)
        for p_idx, ptxt in enumerate(sec_paras, 1):
            _insert_para_before(final_sect, doc, ptxt, size_pt=9.2, space_after=3.5)
            if sec_idx == 2 and p_idx == 1:
                _insert_figure_before(final_sect, doc, fig_files[2], fcaps[2], width_in=6.20, full_width=True)
            elif sec_idx == 2 and p_idx == 2:
                _insert_table_before(final_sect, doc, *tabs["T1"])
                _insert_figure_before(final_sect, doc, fig_files[1], fcaps[1], width_in=3.12, full_width=False)
            elif sec_idx == 2 and p_idx == 4:
                _insert_table_before(final_sect, doc, *tabs["T2"])
            elif sec_idx == 2 and p_idx == 5:
                _insert_figure_before(final_sect, doc, fig_files[3], fcaps[3], width_in=6.20, full_width=True)
            elif sec_idx == 3 and p_idx == 1:
                _insert_table_before(final_sect, doc, *tabs["T3"])
                _insert_figure_before(final_sect, doc, fig_files[4], fcaps[4], width_in=6.20, full_width=True)
            elif sec_idx == 3 and p_idx == 2:
                _insert_figure_before(final_sect, doc, fig_files[5], fcaps[5], width_in=6.20, full_width=True)
                if lang == "id":
                    _insert_table_before(final_sect, doc, *tabs["T8"])
            elif lang == "en" and sec_idx == 3 and p_idx == 4:
                _insert_table_before(final_sect, doc, *tabs["T8"])
            elif (lang == "en" and sec_idx == 3 and p_idx == 5) or (lang == "id" and sec_idx == 3 and p_idx == 3):
                _insert_table_before(final_sect, doc, *tabs["T5"])
                _insert_figure_before(final_sect, doc, fig_files[6], fcaps[6], width_in=3.12, full_width=False)
                if lang == "id":
                    _insert_table_before(final_sect, doc, *tabs["T6"])
                    _insert_figure_before(final_sect, doc, fig_files[7], fcaps[7], width_in=3.12, full_width=False)
            elif lang == "en" and sec_idx == 3 and p_idx == 7:
                _insert_table_before(final_sect, doc, *tabs["T6"])
                _insert_figure_before(final_sect, doc, fig_files[7], fcaps[7], width_in=3.12, full_width=False)
            elif (lang == "en" and sec_idx == 3 and p_idx == 8) or (lang == "id" and sec_idx == 3 and p_idx == 4):
                _insert_table_before(final_sect, doc, *tabs["T7"])
                _insert_figure_before(final_sect, doc, fig_files[8], fcaps[8], width_in=6.20, full_width=True)
            elif (lang == "en" and sec_idx == 4 and p_idx == 4) or (lang == "id" and sec_idx == 4 and p_idx == 2):
                _insert_table_before(final_sect, doc, *tabs["T9"])

    for decl_title, decl_body in content["declarations"]:
        _insert_para_before(final_sect, doc, decl_title, size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=5, space_after=2, keep_with_next=True)
        _insert_para_before(final_sect, doc, decl_body, size_pt=8.5, space_after=2.5)

    ref_heading = "References" if lang == "en" else "Daftar Pustaka"
    _insert_para_before(final_sect, doc, ref_heading, size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=2, keep_with_next=True)
    for rtxt in content["refs"]:
        _insert_para_before(final_sect, doc, rtxt, size_pt=7.8, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=1.5)

    doc.save(str(out_path))
    return {"path": str(out_path.relative_to(REPO_ROOT)), "size_bytes": out_path.stat().st_size, "n_paragraphs": len(doc.paragraphs), "n_tables": len(doc.tables)}


def main() -> None:
    en_info = build_docx("en", PUB_DIR / "krkCMd_paper_en_v1.2.docx")
    id_info = build_docx("id", PUB_DIR / "krkCMd_paper_id_v1.2.docx")
    print(json.dumps({"en": en_info, "id": id_info}, indent=2))


if __name__ == "__main__":
    main()
