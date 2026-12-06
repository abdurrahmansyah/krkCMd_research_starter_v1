"""Handoff Step 3: Literature Inventory (145 PDFs), Triage, Priority Inspection & Research Gap.

Creates in for_review/PAPER_WRITING_HANDOFF/:
  - LITERATURE_MASTER_INVENTORY.csv
  - LITERATURE_DUPLICATE_REGISTER.csv
  - LITERATURE_ACCESS_LIMITATIONS.csv
  - LITERATURE_EVIDENCE_MATRIX.csv
  - PRIORITY_PAPER_READING_NOTES.md
  - LITERATURE_TO_MANUSCRIPT_SECTION_MAP.csv
  - RESEARCH_GAP_EVIDENCE_MATRIX.csv
  - RESEARCH_POSITIONING_REPORT.md
  - NOVELTY_AND_CLAIM_LIMITATIONS.md
  - EXTERNAL_DATASET_FEASIBILITY_REGISTER.csv
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

import pandas as pd
from pypdf import PdfReader

REPO_ROOT = Path(__file__).resolve().parents[1]
PAPERS_DIR = REPO_ROOT / "papers"
HANDOFF_DIR = REPO_ROOT / "for_review" / "PAPER_WRITING_HANDOFF"
DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def triage_category(name: str, text_snip: str) -> tuple[str, str]:
    low = (name + " " + text_snip[:600]).lower()
    if any(k in low for k in ["metasensor for crack-width", "dataset for developing deep learning models to assess crack width"]):
        return "A", "Original krkCMd dataset & DLM/AED methods"
    if any(k in low for k in ["crack width", "crack-width", "crack_width", "crack detection", "crack segmentation", "concrete crack"]):
        return "B", "Concrete crack-width estimation / detection"
    if any(k in low for k in ["corruption", "perturbation", "adversarial", "degradation", "illumination", "noise robustness"]):
        return "C", "Visual degradation and imaging robustness"
    if any(k in low for k in ["tabpfn", "tabicl", "tabdpt", "tabular foundation", "tabarena"]):
        return "F", "Tabular foundation models"
    if any(k in low for k in ["xgboost", "lightgbm", "catboost", "random forest", "extremely randomized", "tree-based", "tabular data", "tabm", "tabr", "realmlp", "ft-transformer"]):
        return "E", "Tabular machine learning and deep learning"
    if any(k in low for k in ["extrinsic regression", "rocket", "inceptiontime", "time series", "1d cnn", "1d-cnn"]):
        return "G", "Spatial signal and extrinsic regression"
    if any(k in low for k in ["spectral", "standard normal variate", "preprocessing", "calibration-invariant", "spectroscopy"]):
        return "H", "Representation preprocessing, normalization & spectroscopy"
    if any(k in low for k in ["augmentation"]):
        return "I", "Training augmentation"
    if any(k in low for k in ["cross-validation", "bootstrap", "agreement", "concordance"]):
        return "L", "Grouped evaluation and statistical uncertainty"
    if any(k in low for k in ["self-healing", "compressive strength", "recycled aggregate", "seismic", "durability"]):
        return "M", "Related civil engineering / low direct model relevance"
    return "M", "Other or low relevance"


def inspect_papers() -> dict[str, Any]:
    all_files = sorted(p for p in PAPERS_DIR.rglob("*") if p.is_file())
    inv_rows = []
    access_lim = []
    sha_groups: dict[str, list[str]] = {}

    priority_notes: list[str] = [
        "# PRIORITY PAPER READING NOTES (Actual Local PDF Inspection via pypdf)\n",
        "> **Inspection Policy:** Every note below records the exact local PDF path, SHA-256, page count, and pages actually inspected via `pypdf`.\n",
    ]
    priority_keywords = [
        "dataset for developing deep learning models to assess crack width",
        "deep learning metasensor for crack-width assessment",
        "tabiclv2",
        "accurate predictions on small data with a tabular foundation model",
        "better by default",
        "tabm",
        "tabr",
        "tabarena",
        "why do tree-based models still outperform",
        "benchmarking neural network robustness",
        "cross-validation strategies for data with temporal",
        "agreement between methods of measurement",
        "time series extrinsic regression",
        "towards calibration-invariant spectroscopy",
        "a review on spectral data preprocessing",
    ]
    n_priority_inspected = 0

    for fp in all_files:
        rel = fp.relative_to(REPO_ROOT).as_posix()
        sha = sha256_file(fp)
        sha_groups.setdefault(sha, []).append(rel)

        if fp.suffix.lower() != ".pdf":
            access_lim.append({"relative_path": rel, "issue": f"Non-PDF file ({fp.suffix})", "text_extracted": False})
            inv_rows.append({
                "filename": fp.name, "relative_path": rel, "sha256": sha, "size_bytes": fp.stat().st_size,
                "num_pages": 0, "extracted_title": "", "meta_author": "", "year_guess": "",
                "doi_detected": "", "triage_class": "M", "topic": "Non-PDF artifact",
                "full_text_accessible": False, "text_extraction_available": False, "verification_status": "NON_PDF_SKIPPED",
            })
            continue

        year_m = re.match(r"^(\d{4})\s+", fp.name)
        yr_guess = year_m.group(1) if year_m else ""
        num_pages = 0
        meta_title = ""
        meta_author = ""
        text_p12 = ""
        doi_det = ""
        text_ok = False
        ver_stat = "METADATA_ONLY"
        try:
            reader = PdfReader(str(fp))
            num_pages = len(reader.pages)
            info = reader.metadata or {}
            meta_title = str(info.get("/Title", "") or "").strip()
            meta_author = str(info.get("/Author", "") or "").strip()
            pages_txt = []
            for p_i in range(min(2, num_pages)):
                t = reader.pages[p_i].extract_text() or ""
                if t.strip():
                    pages_txt.append(t)
            text_p12 = "\n".join(pages_txt)
            if len(text_p12.strip()) >= 80:
                text_ok = True
                ver_stat = "PARTIAL_INSPECTED_P1_2"
                dm = DOI_RE.search(text_p12)
                if dm:
                    doi_det = dm.group(0).rstrip(".,;)")
            else:
                access_lim.append({"relative_path": rel, "issue": "Scanned or minimal extractable text on pages 1-2", "text_extracted": False})
                ver_stat = "TEXT_EXTRACTION_LIMITED"
        except Exception as exc:
            access_lim.append({"relative_path": rel, "issue": f"pypdf read error: {exc}", "text_extracted": False})
            ver_stat = "READ_ERROR"

        t_cls, topic = triage_category(fp.name, text_p12)
        first_line = next((ln.strip() for ln in text_p12.splitlines() if len(ln.strip()) > 15), "")
        disp_title = meta_title if len(meta_title) > 10 else (first_line[:140] or fp.stem)

        # Deep reading note for priority papers
        is_prio = any(pk in fp.name.lower() for pk in priority_keywords)
        if is_prio and text_ok:
            n_priority_inspected += 1
            ver_stat = "PARTIAL_INSPECTED_PRIORITY"
            clean_snip = re.sub(r"\s+", " ", text_p12)[:900]
            priority_notes.append(
                f"## {n_priority_inspected}. `{fp.name}`\n"
                f"- **Path:** `{rel}` | **Pages:** `{num_pages}` | **SHA-256:** `{sha[:16]}...` | **DOI detected:** `{doi_det or 'Not on pp.1-2'}`\n"
                f"- **Triage Class:** `{t_cls}` ({topic}) | **Inspection Depth:** `PARTIAL_INSPECTED (pp. 1–2)`\n"
                f"- **Extracted Opening Excerpt:** {clean_snip}...\n"
            )

        inv_rows.append({
            "filename": fp.name, "relative_path": rel, "sha256": sha, "size_bytes": fp.stat().st_size,
            "num_pages": num_pages, "extracted_title": disp_title[:160], "meta_author": meta_author[:100],
            "year_guess": yr_guess, "doi_detected": doi_det, "triage_class": t_cls, "topic": topic,
            "full_text_accessible": text_ok, "text_extraction_available": text_ok, "verification_status": ver_stat,
        })

    inv_df = pd.DataFrame(inv_rows)
    inv_df.to_csv(HANDOFF_DIR / "LITERATURE_MASTER_INVENTORY.csv", index=False)

    dup_rows = [{"sha256": s, "count": len(ps), "paths": "; ".join(ps)} for s, ps in sha_groups.items() if len(ps) > 1]
    pd.DataFrame(dup_rows, columns=["sha256", "count", "paths"]).to_csv(HANDOFF_DIR / "LITERATURE_DUPLICATE_REGISTER.csv", index=False)
    pd.DataFrame(access_lim, columns=["relative_path", "issue", "text_extracted"]).to_csv(HANDOFF_DIR / "LITERATURE_ACCESS_LIMITATIONS.csv", index=False)
    (HANDOFF_DIR / "PRIORITY_PAPER_READING_NOTES.md").write_text("\n".join(priority_notes), encoding="utf-8")

    # Evidence Matrix & Section Map (aligned with v1.1 verified 38-ref bibliography)
    bib_ver = pd.read_csv(REPO_ROOT / "manuscript" / "final" / "v1.1" / "references" / "M09R_CITATION_VERIFICATION.csv")
    bib_ver["triage_class"] = bib_ver.apply(lambda r: triage_category(str(r["title"]), "")[0], axis=1)
    bib_ver.to_csv(HANDOFF_DIR / "LITERATURE_EVIDENCE_MATRIX.csv", index=False)

    sec_map = [
        ("1. Introduction", "[1-9, 15-31, 34-37]", "Crack-width motivation, krkCMd origin, visual degradation risk, multi-paradigm & grouped CV motivation"),
        ("2. Materials & Methods", "[5, 6, 15-38]", "krkCMd dataset [6], 32-ID families [15-30], SNV [38], corruptions [31], grouped CV [34], CCC [36], cluster bootstrap [35, 37]"),
        ("3. Results", "[5, 6, 25]", "krkCMd benchmark, TabICLv2 B09 [25], historical AED/DLM [5, 6]"),
        ("4. Discussion", "[5, 6, 20, 22, 25, 31, 34, 38]", "Tree vs TabICLv2 competitiveness [20, 25], SNV & augmentation trade-offs [38], grouped/LOSO sensitivity [34]"),
    ]
    pd.DataFrame(sec_map, columns=["manuscript_section", "citations", "supported_narrative_points"]).to_csv(
        HANDOFF_DIR / "LITERATURE_TO_MANUSCRIPT_SECTION_MAP.csv", index=False
    )

    return {
        "total_files_in_papers": len(all_files),
        "total_pdfs": int((inv_df["num_pages"] > 0).sum() + sum(1 for r in access_lim if r["relative_path"].endswith(".pdf") and "error" in r["issue"].lower())),
        "pdfs_text_extracted": int(inv_df["text_extraction_available"].sum()),
        "priority_papers_inspected": n_priority_inspected,
        "exact_sha_duplicates": len(dup_rows),
        "access_limitations_count": len(access_lim),
    }


def write_research_gap_and_external_datasets() -> None:
    gap_rows = [
        ("POS-A", "Robust concrete crack-width measurement", "Strong domain fit; krkCMd [6] + DLM [5]; synthetic P01-P16 stress tests", "Supported within krkCMd; synthetic corruptions != physical re-imaging"),
        ("POS-B", "Accuracy-robustness trade-offs in spatial intensity-profile regression", "Directly grounded in 22-pipeline 2D Pareto frontier & P01-P16 sensitivity", "Strongest empirical positioning; domain remains concrete crack-width"),
        ("POS-C", "AI quantitative measurement under visual degradation (concrete domain)", "Frames problem as reliable quantitative measurement under degraded observations", "Do not claim cross-domain validation beyond krkCMd"),
        ("POS-D", "Multi-paradigm robustness benchmarking", "Spans Classical ML, Tabular DL, TabICLv2, Spatial Signal (SG04/SG06), and custom HY03", "Do not claim 'first-ever' benchmark solely due to model roster"),
        ("POS-E", "Controlled representation & training-only augmentation", "RP00-RP05 & AU00-AU04 with PCG64 deterministic expansion", "Diversity and 2x exposure co-occur; E06 vs E11 differ in epochs"),
    ]
    pd.DataFrame(gap_rows, columns=["positioning_id", "positioning_theme", "supporting_evidence", "claim_boundaries"]).to_csv(
        HANDOFF_DIR / "RESEARCH_GAP_EVIDENCE_MATRIX.csv", index=False
    )

    (HANDOFF_DIR / "RESEARCH_POSITIONING_REPORT.md").write_text(
        "# RESEARCH POSITIONING REPORT (Target: 10–20 Page Q1/Q2 Journal)\n\n"
        "- **Recommended Positioning:** Reliable AI-based quantitative measurement under degraded observations, investigated through accuracy–robustness trade-offs in concrete crack-width regression using spatial brightness profiles.\n"
        "- **Why This Works for Q1/Q2:** Leads with a genuine engineering/measurement reliability problem (clean-trained models collapse >127 µm under 0.6x contrast reduction), evaluates five distinct AI paradigms under leakage-controlled Series+Image grouped CV and 4-Series LOSO, isolates representation vs training-only augmentation effects, and quantifies conditional image-cluster uncertainty without overclaiming.\n"
        "- **Candidate Title:** *Beyond Clean Accuracy: A Multi-Paradigm Benchmark for Robust Concrete Crack-Width Estimation* (pending researcher confirmation).\n",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "NOVELTY_AND_CLAIM_LIMITATIONS.md").write_text(
        "# NOVELTY AND CLAIM LIMITATIONS\n\n"
        "1. Do NOT claim 'no prior study exists' or 'first-ever benchmark' without exhaustive systematic review.\n"
        "2. Do NOT claim cross-domain validation (only krkCMd concrete crack profiles were evaluated).\n"
        "3. Do NOT claim synthetic P01–P16 corruptions replicate measured field camera/lighting distributions.\n"
        "4. Do NOT claim HY03 is universally superior (E01 leads CLEAN MAE; E05 leads Mean Corrupted MAE).\n"
        "5. Do NOT claim statistical significance or equivalence (bootstrap percentile intervals only).\n",
        encoding="utf-8",
    )

    ext_rows = [
        ("krkCMd Raw Images (Zenodo 14568863)", "Concrete crack images (6,400 dpi, ~38.6 GB)", "Retraining / physical re-extraction", "Same study source; 501-px profile extraction", "NOT_EXECUTED (deferred)"),
        ("Carrasco et al. (2021) crack_width", "Concrete crack images", "Conceptual literature comparison only", "Different acquisition/calibration; resizing to 501 pts does NOT establish compatibility", "LITERATURE_ONLY"),
        ("Concrete Crack Segmentation Datasets (e.g., Crack500 / DeepCrack)", "Pixel-level segmentation masks", "No direct 501-pt profile inference", "Lacks calibrated 6,400 dpi spatial brightness profiles & MANwidth", "INCOMPATIBLE_WITHOUT_REEXTRACTION"),
        ("Time-Series Extrinsic Regression (Tan et al., 2021)", "1D continuous target signals", "Conceptual / architecture comparator only", "Different physical domains (not optical crack width)", "CONCEPTUAL_ONLY"),
        ("NIR / Spectroscopy Calibration Transfer", "1D spectral intensity curves", "Conceptual SNV preprocessing analogy only", "Wavelength spectra != spatial pixel brightness", "CONCEPTUAL_ONLY"),
    ]
    pd.DataFrame(ext_rows, columns=["dataset_or_domain", "modality", "compatibility_level", "technical_rationale", "status"]).to_csv(
        HANDOFF_DIR / "EXTERNAL_DATASET_FEASIBILITY_REGISTER.csv", index=False
    )


def main() -> None:
    res = inspect_papers()
    write_research_gap_and_external_datasets()
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
