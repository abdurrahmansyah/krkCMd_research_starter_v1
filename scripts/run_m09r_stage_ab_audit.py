"""M09-R Stages A & B: Run Directory, Inventory, Run 34 Acceptance Addendum & v1.0 Error Audit.

Creates exclusive reports/runs/M09R_<timestamp>_DESKTOP-CQB09OU/ and writes:
  - governance/M09R_RESEARCHER_AUTHORIZATION.md
  - historical_acceptance/M09R_RUN34_RESEARCHER_ACCEPTANCE_ADDENDUM.md
  - historical_acceptance/M09R_HISTORICAL_INFRASTRUCTURE_ERRATUM.md
  - historical_acceptance/M09R_PROTECTED_FILE_REGISTER.csv
  - source_inventory/M09R_SOURCE_INVENTORY.csv
  - manuscript_error_audit/M09R_V1_MANUSCRIPT_ERROR_INVENTORY.csv
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import socket
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def create_run_dir() -> Path:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_dir = REPO_ROOT / "reports" / "runs" / f"M09R_{ts}_{host}"
    subs = [
        "governance", "source_inventory", "historical_acceptance", "manuscript_error_audit",
        "canonical_facts", "numerical_reconciliation", "statistical_reconciliation",
        "literature", "claims", "narrative", "publication_tables", "publication_figures",
        "manuscript_sources", "reproducibility", "document_qa", "final_verification", "handoff",
    ]
    for s in subs:
        (run_dir / s).mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "reports" / "runs" / "LATEST_M09R_RUN.txt").write_text(
        str(run_dir.relative_to(REPO_ROOT)), encoding="utf-8"
    )
    return run_dir


def write_governance_and_acceptance(run_dir: Path) -> None:
    dec_txt = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    idx = dec_txt.find("## D-033A")
    assert idx != -1, "D-033A not found in docs/DECISIONS.md"
    (run_dir / "governance" / "M09R_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M09-R Exact Researcher Authorization (D-033A–D-033L)\n\n"
        "Status: `APPROVED BY RESEARCHER`\n\n" + dec_txt[idx:].strip() + "\n",
        encoding="utf-8",
    )

    (run_dir / "historical_acceptance" / "M09R_RUN34_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# M09-R Run 34 Researcher Acceptance Addendum\n\n"
        "- **Parent Run 34 ID:** `M09_20261204_135127_DESKTOP-CQB09OU`\n"
        "- **Original Agent-Reported Disposition:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (preserved)\n"
        "- **Researcher-Approved Reviewer Disposition:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`\n"
        "- **English v1.0 Manuscript Disposition:** `MAJOR_REVISION_REQUIRED`\n"
        "- **Indonesian v1.0 Manuscript Disposition:** `MAJOR_REVISION_REQUIRED`\n\n"
        "## Inherited Independent Researcher-Review Evidence (Run 34)\n"
        "- Six verified external ZIP archives in `for_review/`.\n"
        "- `125` actual archive entries; `119` verified internal member checksums (no duplicate member paths).\n"
        "- `152/152` actual historical prediction-member SHA-256 matches.\n"
        "- `66/66` primary Protocol B logical slots (`7,142,652` prediction records across `22` unique pipelines).\n"
        "- `54/54` accepted 5-fold logical slots (`3,506,148` prediction records: `10` complete + `1` partial FM03).\n"
        "- `32/32` LOSO logical slots (`2,597,328` prediction records across `8` complete pipelines).\n"
        "- Combined outer AI prediction records preserved: `13,246,128` (repeated observations over `N = 19,098` profiles, not independent samples).\n"
        "- Seven accepted statistical endpoints (`C1a–C6`) and `20,000` existing saved bootstrap draws.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_acceptance" / "M09R_HISTORICAL_INFRASTRUCTURE_ERRATUM.md").write_text(
        "# M09-R Historical Infrastructure Erratum (Run 34 Qualification)\n\n"
        "**Run 34 Analysis Infrastructure Classification:** `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`\n\n"
        "1. The master allowlist contains `152` logical slots and seven columns.\n"
        "2. Historical source-member hash linkage was independently verified during researcher review.\n"
        "3. Full canonical procedure fingerprint coverage remained incomplete.\n"
        "4. Actual prediction verification did not implement every originally requested identity gate.\n"
        "5. Target comparison used an absolute tolerance rather than exact identity.\n"
        "6. Existing nonnegative columns were not universally checked against `max(0, raw)`.\n"
        "7. Four recorded test methods did not cover all requested negative tests.\n"
        "8. Notebook 21 performed live reconstruction for a limited prediction sample (`E01` slice).\n"
        "9. Much of Notebook 21 displayed consolidated result tables.\n"
        "10. Recursive dependency packaging was incomplete (`m08c_cluster_statistics.py`, `m08c_intervals.py` omitted).\n"
        "11. The `51.297 s` record is a recorded reconstruction-stage duration, not verified complete M09 computational time.\n"
        "12. Complete cumulative deadline enforcement was not established.\n"
        "13. External and internal archive hashes were verified successfully.\n"
        "14. Byte integrity does not resolve manuscript scientific discrepancies.\n",
        encoding="utf-8",
    )


def inventory_sources_and_protected(run_dir: Path) -> None:
    run34 = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"
    run33 = REPO_ROOT / "reports" / "runs" / "M08C_20261204_121442_DESKTOP-CQB09OU"
    sources = [
        ("governance", REPO_ROOT / "AGENT.md"),
        ("governance", REPO_ROOT / "docs" / "DECISIONS.md"),
        ("governance", REPO_ROOT / "docs" / "EXPERIMENT_LOG.md"),
        ("registry", REPO_ROOT / "configs" / "model_registry.yaml"),
        ("dataset", REPO_ROOT / "data" / "raw" / "krkCMd_table.csv"),
        ("splits", REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_3fold.csv"),
        ("splits", REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_series_image_5fold.csv"),
        ("splits", REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv"),
        ("impl_rep", REPO_ROOT / "src" / "features" / "m07a_representations.py"),
        ("impl_aug", REPO_ROOT / "src" / "features" / "m07b_augmentation.py"),
        ("impl_pert", REPO_ROOT / "src" / "features" / "perturbations.py"),
        ("impl_hy03", REPO_ROOT / "src" / "models" / "hy03_multiscale_cnn_v1_1.py"),
        ("impl_hy03_base", REPO_ROOT / "src" / "models" / "hy03_multiscale_cnn.py"),
        ("impl_m08c_stats", REPO_ROOT / "src" / "evaluation" / "m08c_cluster_statistics.py"),
        ("impl_m08c_int", REPO_ROOT / "src" / "evaluation" / "m08c_intervals.py"),
        ("impl_m09", REPO_ROOT / "src" / "evaluation" / "m09_analysis.py"),
        ("stat_arrays", run33 / "resampling_draws" / "M08C_CLUSTER_MULTIPLICITY_MATRICES.npz"),
        ("stat_db", run33 / "persistent_ledger" / "m08c_statistical_budget.sqlite"),
        ("m09_primary", run34 / "consolidated_analysis" / "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv"),
        ("m09_5fold", run34 / "consolidated_analysis" / "M09_FINAL_FIVE_FOLD_RESULTS.csv"),
        ("m09_loso", run34 / "consolidated_analysis" / "M09_FINAL_LOSO_RESULTS.csv"),
        ("m09_refs", run34 / "consolidated_analysis" / "M09_FINAL_HISTORICAL_REFERENCE_RESULTS.csv"),
        ("m09_allowlist", run34 / "evidence_registers" / "M09_MASTER_ACCEPTED_PREDICTION_ALLOWLIST.csv"),
        ("m09_claims", run34 / "claim_validation" / "M09_FINAL_CLAIM_TO_EVIDENCE_REGISTER.csv"),
        ("notebook21", REPO_ROOT / "notebooks" / "21_M09_consolidated_reproducibility_and_scientific_results.ipynb"),
        ("template", REPO_ROOT / "manuscript" / "templates" / "Template_2Kolom_Elsevier.docx"),
        ("v1_en", REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_en_v1.0.docx"),
        ("v1_id", REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_id_v1.0.docx"),
        ("run34_report", REPO_ROOT / "for_review" / "result_run_34_M09.md"),
    ]
    inv_rows = []
    for cat, p in sources:
        ex = p.exists()
        inv_rows.append({
            "category": cat,
            "relative_path": p.relative_to(REPO_ROOT).as_posix(),
            "exists": ex,
            "size_bytes": p.stat().st_size if ex else None,
            "sha256": sha256_file(p) if ex else None,
        })
    inv_df = pd.DataFrame(inv_rows)
    inv_df.to_csv(run_dir / "source_inventory" / "M09R_SOURCE_INVENTORY.csv", index=False)

    # Protected file baseline (all immutable historical files)
    prot_cats = {"dataset", "splits", "impl_rep", "impl_aug", "impl_pert", "impl_hy03", "impl_hy03_base", "impl_m08c_stats", "impl_m08c_int", "stat_arrays", "stat_db", "notebook21", "template", "v1_en", "v1_id", "run34_report"}
    prot_df = inv_df[inv_df["category"].isin(prot_cats)].copy()
    prot_df.to_csv(run_dir / "historical_acceptance" / "M09R_PROTECTED_FILE_REGISTER.csv", index=False)


def _extract_docx_text(path: Path) -> str:
    with zipfile.ZipFile(path, "r") as zf:
        root = ET.fromstring(zf.read("word/document.xml"))
    return "\n".join(t.text for t in root.iter() if t.tag.endswith("}t") and t.text)


def audit_v1_manuscripts(run_dir: Path) -> int:
    # Programmatic inspection of both v1.0 DOCX files to confirm actual presence of errors
    en_text = _extract_docx_text(REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_en_v1.0.docx")
    id_text = _extract_docx_text(REPO_ROOT / "manuscript" / "final" / "krkCMd_paper_id_v1.0.docx")

    issues = [
        ("ERR-001", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Abstract / Results / Tables / Figures", "T3, F6-F10, Abstract", "FM03 / B09 described as TabPFN", "MODEL_IDENTITY", "CRITICAL", "configs/model_registry.yaml", "FM03 = TabICLv2; B09 = FM03 Raw (FM01/FM02 are separate TabPFN candidates)", "All foundation model claims & C6", "Replace FM03/B09 identity with TabICLv2 everywhere"),
        ("ERR-002", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.4 / Results 3.2 / Abstract", "2.4, 3.2, Abstract", "RP02 described as gradient-norm; RP05 described as SNV + L2-norm + first-derivative removing offset/scale analytically", "REPRESENTATION_DEFINITION", "CRITICAL", "src/features/m07a_representations.py", "RP02 = per-profile SNV (ddof=0, eps=1e-8); RP05 = Raw+SNV concatenation (501+501=1,002)", "All E03-E05, E07-E10 mechanistic claims", "Rewrite RP02/RP05 definitions and remove L2/first-derivative/full-invariance claims"),
        ("ERR-003", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.4", "2.4", "AU02 described as full photometric + noise/blur; AU04 described as including blur", "AUGMENTATION_DEFINITION", "CRITICAL", "src/features/m07b_augmentation.py", "AU01 = brightness [-40,40]; AU02 = contrast [0.6,1.4]; AU03 = noise sigma [0,10]; AU04 = contrast->brightness->noise->clip (NO blur)", "All augmentation attribution claims", "Use exact frozen AU01-AU04 definitions without blur"),
        ("ERR-004", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.3", "2.3", "P04/P07/P12/P13/P15/P16 mapped to wrong corruption types", "CORRUPTION_MAPPING", "CRITICAL", "src/features/perturbations.py", "P04=contrast_12, P07=gsmooth_1, P12=gamma_15, P13=illum_grad_20, P14=impulse_002, P15=downsample_4, P16=combined", "Corruption taxonomy & Discussion", "Include exact 16-condition table P01-P16"),
        ("ERR-005", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.4 / Results 3.2 / Discussion", "2.4, 3.2, 4.2", "HY03 described as dilated convolutions; E11 labeled DUAL_CONCAT", "ARCHITECTURE_IDENTITY", "CRITICAL", "src/models/hy03_multiscale_cnn_v1_1.py", "Standard dilation=1 parallel stems k=3,7,15; E06=Single Raw AU04_UM01 fixed50 (63,169 params); E11=V06 Dual Gated AU04 fixed100 (132,481 params)", "HY03 architectural claims & E11 comparison", "Correct architecture diagram, parameter counts, and E06/E11 identities"),
        ("ERR-006", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.5 / Results 3.4-3.5 / Discussion / Abstract", "2.5, 3.4, 3.5, 4.2, 4.3", "C2 described as E05-E06 clean; C4 as E05-E06 mean corrupted; C5 as E01-E03", "STATISTICAL_ENDPOINT", "CRITICAL", "D-031H & M08C outputs", "C1a=E06-E01 CLEAN; C1b=E06-E01 MeanCorr; C2=E06-E07 MeanCorr; C3=E05-E01 MeanCorr; C4=E10-E07 Worst; C5=E09-E01 MeanCorrZW; C6=B09-E01 CLEAN", "All 7 statistical claims & LOSO C2 reversal", "Reconcile all C1a-C6 definitions and interpretations"),
        ("ERR-007", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Results 3.3", "3.3, T4", "Claims HY03 E06 has 0.00% negative predictions and SG06 corrupted MAE = 57.59 -> 48.88 µm", "NUMERICAL_ERROR", "CRITICAL", "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", "E06 clean neg rate = 9.195% (raw 18.941 -> nn 18.531; corr 24.451 -> 24.005); B11 SG06 clean neg = 11.111% (corr 50.594 -> 48.667)", "Zero-width & non-negative post-processing", "Replace with exact canonical CSV numbers"),
        ("ERR-008", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.1", "2.1", "Features named x0-x500", "DATASET_CONTRACT", "MAJOR", "data/raw/krkCMd_table.csv", "Original CSV columns are x1-x501 (501 features, 510 total cols)", "Dataset specification", "Correct feature names to x1-x501"),
        ("ERR-009", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.2", "2.2", "Registry ranges written as DL01-DL06, SG01-SG07, HY01-HY04", "REGISTRY_RANGE", "MAJOR", "configs/model_registry.yaml", "DL01-DL05 (5), SG01-SG06 (6), HY01-HY05 (5); SG06 is MultiROCKET-HYDRA (not CNN)", "Model registry description", "Correct all category ranges and SG06 identity"),
        ("ERR-010", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Results 3.2", "3.2, T3", "Describes 6-member Pareto frontier as 3-objective (clean, mean corr, worst)", "PARETO_OBJECTIVE", "MAJOR", "M09_FINAL_PARETO_REGISTER.csv", "Accepted 6-member frontier is 2-dimensional (raw CLEAN MAE vs raw Mean Corrupted MAE)", "Pareto frontier claims", "State 2D objective explicitly and annotate worst-condition separately"),
        ("ERR-011", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Results 3.4 / Discussion 4.4", "3.4, 4.4", "States FM03 5-fold failure was runtime/memory and HY03 omitted for scope closure", "PROVENANCE_ERROR", "MAJOR", "M08B1/M08B1-R ledgers", "FM03 fold 0 failed G08 (0.1241 > 0.10 µm); HY03 had 5 original loader failures + schema recovery failure", "Sensitivity provenance", "Report exact G08 and loader/schema failure causes"),
        ("ERR-012", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Methods 2.5 / Discussion 4.4", "2.5, 4.4", "States RF03 AED failed due to historical training alignment", "PROVENANCE_ERROR", "MAJOR", "M08R-B outputs", "AED is analytical (no training); prospective V2 CLEAN reproduction failed (295 mismatches, 78 unsupported, max disc 234.15625 µm)", "Reference Track interpretation", "Remove training-alignment wording for AED"),
        ("ERR-013", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Results 3.4", "3.4", "Omits Primary 3-fold restricted common-support (+0.3560 µm) when comparing FM03 vs E01", "OMITTED_SENSITIVITY", "MAJOR", "M09_FINAL_FIVE_FOLD_RESULTS.csv & D-032B", "Primary full (+0.1596), Primary restricted N=15,264 (+0.3560), 5-fold matched N=15,264 (+0.4396)", "FM03 common-support comparison", "Include all three matched comparison rows"),
        ("ERR-014", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Introduction / Discussion / Abstract", "Intro, 4.2, Abstract", "Unsupported novelty ('no prior study'), 'strictly leakage-free', 'statistically indistinguishable' equivalence", "CLAIM_OVERREACH", "MAJOR", "D-033D, D-033F", "Bounded novelty; group exclusion reduces within-fold overlap without eliminating dataset-level selection dependence; zero-including CIs do not establish equivalence", "Scientific positioning & conclusions", "Replace with bounded, qualified scientific wording"),
        ("ERR-015", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Declarations", "Declarations", "Unsupported CRediT & 'no competing interests' declared without researcher confirmation", "DECLARATION_CONTROL", "MAJOR", "D-033K", "Both CRediT and Competing Interests must remain [Researcher Confirmation Required]", "Declarations block", "Restore [Researcher Confirmation Required] placeholders"),
        ("ERR-016", "both", "krkCMd_paper_{en,id}_v1.0.docx", "Tables / Layout", "T1-T8", "Wide tables forced into narrow 3.10 in single-column width causing clipped/cramped text; T3 missing RMSE/CCC", "LAYOUT_FORMATTING", "MAJOR", "Template_2Kolom_Elsevier.docx", "Use full-width 1-column sections for wide tables, repeated headers, complete RMSE/CCC columns", "Document readability", "Restructure wide tables into 1-col full-width sections"),
    ]
    # Verify programmatic detection in v1.0 text
    assert "TabPFN" in en_text and "TabPFN" in id_text, "Expected TabPFN error in v1.0"
    assert "x0" in en_text and "x0" in id_text, "Expected x0-x500 error in v1.0"
    assert "57.59" in en_text and "57.59" in id_text, "Expected 57.59 error in v1.0"

    cols = [
        "issue_id", "language", "document", "section", "paragraph_or_table_identifier",
        "actual_original_statement", "issue_category", "severity", "authoritative_evidence",
        "correct_definition", "affected_related_claims", "required_action",
    ]
    df = pd.DataFrame(issues, columns=cols)
    df.to_csv(run_dir / "manuscript_error_audit" / "M09R_V1_MANUSCRIPT_ERROR_INVENTORY.csv", index=False)
    return len(df)


def main() -> None:
    run_dir = create_run_dir()
    write_governance_and_acceptance(run_dir)
    inventory_sources_and_protected(run_dir)
    n_issues = audit_v1_manuscripts(run_dir)
    print(json.dumps({
        "run_dir": str(run_dir.relative_to(REPO_ROOT)),
        "v1_error_inventory_count": n_issues,
        "stages_ab": "COMPLETE",
    }, indent=2))


if __name__ == "__main__":
    main()
