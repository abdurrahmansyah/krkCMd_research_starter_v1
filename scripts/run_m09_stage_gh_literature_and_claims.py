"""Run 34 (M09) Stages G & H:
Verified bibliography consolidation (v1.0 .bib, .csl.json, registers) and Claim-to-Evidence mapping.
"""

from __future__ import annotations

import json
from pathlib import Path
import shutil

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = Path((REPO_ROOT / "reports" / "runs" / "LATEST_M09_RUN.txt").read_text(encoding="utf-8").strip())
LIT_DIR = RUN_DIR / "literature"
CLAIM_DIR = RUN_DIR / "claim_validation"
FINAL_REF_DIR = REPO_ROOT / "manuscript" / "final" / "references"


def main() -> None:
    FINAL_REF_DIR.mkdir(parents=True, exist_ok=True)
    ref_v03 = pd.read_csv(REPO_ROOT / "manuscript" / "references" / "krkCMd_reference_inventory_v0.3.csv")

    # Add primary statistical bootstrap & SNV references if not already present
    extra_refs = [
        {
            "Ref_ID": f"[{len(ref_v03) + 1}]",
            "BibTeX_Key": "efron1993bootstrap",
            "Authors": "Efron, B., & Tibshirani, R. J.",
            "Year": 1993,
            "Title": "An Introduction to the Bootstrap",
            "Venue": "Chapman & Hall/CRC",
            "DOI_or_URL": "https://doi.org/10.1201/9780429246593",
            "Publication_Status": "Book",
            "Local_PDF_Path": "",
            "Verification_Status": "VERIFIED_BIBLIOGRAPHIC_METADATA",
        },
        {
            "Ref_ID": f"[{len(ref_v03) + 2}]",
            "BibTeX_Key": "barnes1989snv",
            "Authors": "Barnes, R. J., Dhanoa, M. S., & Lister, S. J.",
            "Year": 1989,
            "Title": "Standard Normal Variate Transformation and De-trending of Near-Infrared Diffuse Reflectance Spectra",
            "Venue": "Applied Spectroscopy",
            "DOI_or_URL": "https://doi.org/10.1366/0003702894202201",
            "Publication_Status": "Journal Article",
            "Local_PDF_Path": "",
            "Verification_Status": "VERIFIED_BIBLIOGRAPHIC_METADATA",
        },
    ]
    existing_keys = set(ref_v03["BibTeX_Key"].tolist())
    to_add = [r for r in extra_refs if r["BibTeX_Key"] not in existing_keys]
    bib_df = pd.concat([ref_v03, pd.DataFrame(to_add)], ignore_index=True)

    bib_df.to_csv(LIT_DIR / "M09_VERIFIED_BIBLIOGRAPHY_REGISTER.csv", index=False)
    bib_df.to_csv(FINAL_REF_DIR / "M09_VERIFIED_BIBLIOGRAPHY_REGISTER.csv", index=False)

    # Copy v0.3 .bib and append extra bibtex entries
    bib_v03_txt = (REPO_ROOT / "manuscript" / "references" / "krkCMd_references_v0.3.bib").read_text(encoding="utf-8")
    extra_bib = (
        "\n@book{efron1993bootstrap,\n"
        "  author = {Efron, Bradley and Tibshirani, Robert J.},\n"
        "  title = {An Introduction to the Bootstrap},\n"
        "  year = {1993},\n"
        "  publisher = {Chapman \\& Hall/CRC},\n"
        "  doi = {10.1201/9780429246593}\n"
        "}\n\n"
        "@article{barnes1989snv,\n"
        "  author = {Barnes, R. J. and Dhanoa, M. S. and Lister, S. J.},\n"
        "  title = {Standard Normal Variate Transformation and De-trending of Near-Infrared Diffuse Reflectance Spectra},\n"
        "  journal = {Applied Spectroscopy},\n"
        "  volume = {43},\n"
        "  number = {5},\n"
        "  pages = {772--777},\n"
        "  year = {1989},\n"
        "  doi = {10.1366/0003702894202201}\n"
        "}\n"
    )
    bib_v10_txt = bib_v03_txt.rstrip() + "\n" + extra_bib
    (LIT_DIR / "krkCMd_references_v1.0.bib").write_text(bib_v10_txt, encoding="utf-8")
    (FINAL_REF_DIR / "krkCMd_references_v1.0.bib").write_text(bib_v10_txt, encoding="utf-8")

    # CSL-JSON export
    csl_items = []
    for _, r in bib_df.iterrows():
        csl_items.append({
            "id": r["BibTeX_Key"],
            "type": "book" if r["Publication_Status"] == "Book" else "article-journal",
            "title": str(r["Title"]),
            "container-title": str(r["Venue"]),
            "issued": {"date-parts": [[int(r["Year"])]]},
            "DOI": str(r["DOI_or_URL"]).replace("https://doi.org/", "") if pd.notna(r["DOI_or_URL"]) and "doi.org" in str(r["DOI_or_URL"]) else "",
        })
    (LIT_DIR / "krkCMd_references_v1.0.csl.json").write_text(json.dumps(csl_items, indent=2), encoding="utf-8")
    (FINAL_REF_DIR / "krkCMd_references_v1.0.csl.json").write_text(json.dumps(csl_items, indent=2), encoding="utf-8")

    # Unresolved references (preprints without DOI or abstract-only)
    unres = bib_df[bib_df["Verification_Status"].isin(["PREPRINT_VERIFIED", "VERIFIED_ABSTRACT"])].copy()
    unres.to_csv(LIT_DIR / "M09_UNRESOLVED_REFERENCE_REGISTER.csv", index=False)

    (LIT_DIR / "M09_LITERATURE_VERIFICATION_REPORT.md").write_text(
        "# M09 Literature Verification Report\n\n"
        f"- **Total Verified References:** `{len(bib_df)}`\n"
        f"- **Full-Text Verified (local PDFs):** `{int((bib_df['Verification_Status'] == 'VERIFIED_FULL_TEXT').sum())}`\n"
        f"- **Preprint Verified:** `{int((bib_df['Verification_Status'] == 'PREPRINT_VERIFIED').sum())}`\n"
        "- **Primary Dataset & Method Anchors:** Jakubowski & Tomczak (2024, *Constr. Build. Mater.* 422, 135768; 2025, *Sci. Data* 12, 165; Zenodo 14568863).\n",
        encoding="utf-8",
    )

    # Citation-to-claim register
    shutil.copy2(REPO_ROOT / "manuscript" / "references" / "krkCMd_citation_evidence_matrix_v0.3.csv", LIT_DIR / "M09_CITATION_TO_CLAIM_REGISTER.csv")

    # Final Claim-to-Evidence Register (covering RQ1-RQ6 & mandatory claim restrictions)
    claims = [
        {"claim_id": "CL01", "rq": "RQ1", "section": "Results 4.2", "english": "Extra Trees Raw (E01/B01) achieved the lowest observed primary Protocol B CLEAN MAE (14.799 um), closely followed by Random Forest Raw (14.948 um) and TabICLv2 Raw (14.959 um).", "indonesian": "Extra Trees Raw (E01/B01) mencapai MAE CLEAN primer Protocol B terendah yang diamati (14,799 um), diikuti ketat oleh Random Forest Raw (14,948 um) dan TabICLv2 Raw (14,959 um).", "evidence_file": "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", "disposition": "SUPPORTED"},
        {"claim_id": "CL02", "rq": "RQ2", "section": "Results 4.3", "english": "Clean-trained pipelines degraded substantially under synthetic photometric and signal corruptions (E01 mean corrupted MAE 39.046 um; P10 contrast_06 worst-condition MAE 132.782 um).", "indonesian": "Pipeline yang dilatih pada data bersih mengalami penurunan performa signifikan di bawah gangguan fotometrik dan sinyal sintetis (MAE korup rata-rata E01 39,046 um; MAE kondisi terburuk P10 contrast_06 132,782 um).", "evidence_file": "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", "disposition": "SUPPORTED"},
        {"claim_id": "CL03", "rq": "RQ3", "section": "Results 4.4", "english": "Combined raw+SNV representation and training-only augmentation substantially improved corruption robustness (E05 mean corrupted MAE 24.084 um, 38.32% relative reduction vs E01; E10 worst-condition MAE 29.770 um).", "indonesian": "Kombinasi representasi raw+SNV dan augmentasi khusus pelatihan meningkatkan ketahanan terhadap gangguan secara substansial (MAE korup rata-rata E05 24,084 um, reduksi relatif 38,32% vs E01; MAE kondisi terburuk E10 29,770 um).", "evidence_file": "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", "disposition": "SUPPORTED_WITH_QUALIFICATION"},
        {"claim_id": "CL04", "rq": "RQ4", "section": "Results 4.5", "english": "The custom HY03 Single Raw fixed-50-epoch model (E06, 63,169 parameters) ranked on the integrated Pareto frontier (18.941 um CLEAN, 24.451 um mean corrupted MAE), offering competitive robustness without universal superiority over augmented Extra Trees.", "indonesian": "Model kustom HY03 Single Raw fixed-50-epoch (E06, 63.169 parameter) berada pada frontier Pareto terintegrasi (MAE CLEAN 18,941 um, MAE korup rata-rata 24,451 um), menawarkan ketahanan kompetitif tanpa superioritas universal terhadap Extra Trees teraugmentasi.", "evidence_file": "M09_FINAL_PARETO_REGISTER.csv", "disposition": "SUPPORTED"},
        {"claim_id": "CL05", "rq": "RQ5", "section": "Results 4.7", "english": "Across LOSO (8 complete pipelines), CLEAN MAE increased modestly (+0.37 to +1.20 um vs Protocol B), and C2 reversed observed sign (+0.295 um in Protocol B vs -0.639 um in LOSO), highlighting Series-dependent sensitivity.", "indonesian": "Pada LOSO (8 pipeline lengkap), MAE CLEAN meningkat moderat (+0,37 hingga +1,20 um vs Protocol B), dan C2 membalik arah yang diamati (+0,295 um pada Protocol B vs -0,639 um pada LOSO), menunjukkan sensitivitas antar-Series.", "evidence_file": "M09_CROSS_PROTOCOL_EXACT_PAIRED_EFFECTS.csv", "disposition": "SUPPORTED_WITH_QUALIFICATION"},
        {"claim_id": "CL06", "rq": "RQ6", "section": "Results 4.9", "english": "In the 10,000-draw Series-stratified image-cluster bootstrap, Bonferroni-adjusted intervals for C1b (-14.595 [-20.475, -9.258] um), C3 (-14.962 [-20.568, -9.772] um), and C5 (-2.911 [-4.413, -1.763] um) lay entirely below zero, C1a (+4.141 [2.717, 5.673] um) entirely above zero, and C2/C4/C6 included zero; historical stored AEDwidth (34.054 um) and DLMwidth (13.855 um) remain qualified non-OOF references.", "indonesian": "Pada bootstrap klaster gambar terstratifikasi-Series 10.000 draw, interval tersesuaikan Bonferroni untuk C1b (-14,595 [-20,475, -9,258] um), C3 (-14,962 [-20,568, -9,772] um), dan C5 (-2,911 [-4,413, -1,763] um) seluruhnya di bawah nol, C1a (+4,141 [2,717, 5,673] um) seluruhnya di atas nol, dan C2/C4/C6 mencakup nol; AEDwidth (34,054 um) dan DLMwidth (13,855 um) tersimpan tetap berstatus referensi historis terkualifikasi.", "evidence_file": "M09_FINAL_STATISTICAL_RESULTS.csv", "disposition": "SUPPORTED_WITH_QUALIFICATION"},
    ]
    pd.DataFrame(claims).to_csv(CLAIM_DIR / "M09_FINAL_CLAIM_TO_EVIDENCE_REGISTER.csv", index=False)
    print(json.dumps({"total_refs": len(bib_df), "claims": len(claims), "status": "STAGES_GH_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
