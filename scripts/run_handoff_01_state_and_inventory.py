"""Handoff Step 1: Current Research State & Complete Read-Only Workspace Inventory.

Creates in for_review/PAPER_WRITING_HANDOFF/:
  - CURRENT_RESEARCH_STATE.md
  - MASTER_FILE_INVENTORY.csv
  - MASTER_ACCEPTED_EVIDENCE_REGISTER.csv
  - MASTER_SOURCE_LOCATION_REGISTER.csv
  - MISSING_OR_UNAVAILABLE_EVIDENCE.csv
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
HANDOFF_DIR = REPO_ROOT / "for_review" / "PAPER_WRITING_HANDOFF"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_current_research_state() -> None:
    md = """# CURRENT RESEARCH STATE — krkCMd Research Project

**Last Inspected Timestamp:** 2026-12-06  
**Project:** `krkCMd_research_starter_v1`  
**Researcher:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)

---

## 1. Latest Completed Milestones & Dispositions

| Milestone | Run Sequence / ID | Agent-Reported Status | Researcher Review / Verification Status | Notes |
|---|---|---|---|---|
| **M00–M07D** | Runs 01–22 | Closed | Accepted | Baseline, 32-ID registry, frozen splits (`M03`), screening/HPO (`M05C`), representations `RP00–05` (`M07A`), augmentations `AU00–04` (`M07B`), HY03 v1.1 (`M07C-R`), attribution (`M07D`) |
| **M08A / A-R / A-C / A-F / A-FR** | Runs 23–27 | Closed | Accepted (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`) | Primary 3-fold Protocol B: `22/22` unique pipelines, `66/66` outer slots, `7,142,652` prediction rows |
| **M08B1 / B1-R** | Runs 28–29 | Closed | Accepted (`PARTIAL` for FM03 & HY03) | 5-fold sensitivity: `10/12` complete + `FM03` `4/5` (`Fold 0` failed `G08` `0.1241 > 0.10 µm`) + `HY03` `0/5` (`5` loader failures + schema recovery failure); `54` slots, `3,506,148` rows |
| **M08B2** | Run 30 (`M08B2_20261204_020217_DESKTOP-CQB09OU`) | Closed | Accepted | Protocol C 4-Series LOSO: `8/8` complete, `32` slots, `2,597,328` rows |
| **M08R-A / R-B** | Runs 31–32 (`M08RB_20261204_110854_DESKTOP-CQB09OU`) | Closed | Accepted (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`) | Stored `RF03` (`AEDwidth`) & `RF04` (`DLMwidth`); prospective `RF03` V2 CLEAN reproduction `FAILED` (`295` mismatches, `78` unsupported, max `234.15625 µm`); `RF05` `BLOCKED_PROCEDURE_IDENTITY` |
| **M08C** | Run 33 (`M08C_20261204_121442_DESKTOP-CQB09OU`) | Closed | Accepted with Run 34 errata (`D-032A–C`) | Cluster-aware bootstrap: `7` approved endpoints (`C1a–C6`), `20,000` saved draws (`10,000` Series-stratified + `10,000` unstratified) |
| **M09** | Run 34 (`M09_20261204_135127_DESKTOP-CQB09OU`) | `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` | Researcher disposition: `PARTIAL_WITH_DOCUMENTED_LIMITATIONS` (`D-033B`); `v1.0` manuscripts: `MAJOR_REVISION_REQUIRED` | `6` verified ZIPs, `125` entries, `119` checksums, `152/152` prediction SHA-256 matches; `v1.0` manuscripts had critical identity/statistical errors |
| **M09-R** | Run 35 (`M09R_20261204_190524_DESKTOP-CQB09OU`) | `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` | **PENDING RESEARCHER REVIEW** (not yet independently accepted) | Corrected `v1.1` EN/ID DOCX manuscripts, canonical fact gate (`PASS`), `7`-endpoint editorial gate (`PASS`), `8` tables, `11` redesigned `300 dpi` figures, `5` verified ZIPs; **visual PDF rendering `UNAVAILABLE`** |

---

## 2. Scientific & Manuscript Readiness Summary
- **Closed Scientific Execution:** All model training, HPO, inference, corruption/augmentation generation, and bootstrap resampling cycles are **formally closed** (`13,246,128` combined outer AI prediction records across `152` logical slots over `N = 19,098` profiles — repeated observations, not independent samples).
- **Independent Numerical Verification:** Primary `22`-pipeline metrics, `20,000`-draw `M08C` replay (`max_replay_disc_um = 3.55e-15 µm`), and Run 35 `15`-anchor numerical claim audit (`0.0` rounding discrepancy) are verified against canonical CSVs.
- **Manuscript Readiness:** `v1.1` manuscripts (`manuscript/final/v1.1/krkCMd_paper_{en,id}_v1.1.docx`) resolve the `16` critical/major `v1.0` errors, but **remain pending**: (1) researcher visual inspection / PDF export in Microsoft Word or LibreOffice (`UNAVAILABLE` in this environment), (2) researcher confirmation of title, author/ORCID/corresponding email, CRediT, competing interests, funding, AI disclosure, data/code release scope, and target journal, and (3) final journal-specific 10–20 page Q1/Q2 editorial crafting.
"""
    (HANDOFF_DIR / "CURRENT_RESEARCH_STATE.md").write_text(md, encoding="utf-8")


def build_inventories() -> dict[str, int]:
    # 1. MASTER_FILE_INVENTORY.csv across key project directories (excluding large .venv, __pycache__, .git, and raw prediction binaries/csv.gz which are indexed by directory)
    include_dirs = [
        ("dataset", REPO_ROOT / "data" / "raw"),
        ("dataset_interim", REPO_ROOT / "data" / "interim"),
        ("configs", REPO_ROOT / "configs"),
        ("src", REPO_ROOT / "src"),
        ("scripts", REPO_ROOT / "scripts"),
        ("tests", REPO_ROOT / "tests"),
        ("notebooks", REPO_ROOT / "notebooks"),
        ("manuscript", REPO_ROOT / "manuscript"),
        ("docs", REPO_ROOT / "docs"),
        ("references", REPO_ROOT / "references"),
        ("for_review", REPO_ROOT / "for_review"),
    ]
    rows = []
    for cat, d in include_dirs:
        if not d.exists():
            continue
        for fp in sorted(d.rglob("*")):
            if not fp.is_file():
                continue
            rel = fp.relative_to(REPO_ROOT).as_posix()
            if "__pycache__" in rel or "PAPER_WRITING_HANDOFF" in rel:
                continue
            sz = fp.stat().st_size
            sha = sha256_file(fp) if sz <= 50 * 1024 * 1024 else "SKIPPED_LARGE_FILE"
            ms = "M09-R" if ("v1.1" in rel or "m09r" in rel.lower() or "M09R" in rel) else ("M09" if ("m09" in rel.lower() or "M09" in rel or "21_M09" in rel) else "M00-M08C")
            status = "FROZEN_SOURCE" if cat in {"dataset", "configs", "src"} else ("HISTORICAL_OUTPUT" if ms != "M09-R" else "M09R_PENDING_REVIEW")
            rows.append({
                "relative_path": rel,
                "category": cat,
                "role": fp.suffix.lstrip(".") or "file",
                "milestone": ms,
                "size_bytes": sz,
                "sha256": sha,
                "scientific_status": status,
                "relevance_to_manuscript": "HIGH" if cat in {"dataset", "configs", "src", "manuscript", "docs"} else "SUPPORTING",
            })
    # Also index key run directories (summaries, manifests, consolidated outputs, without duplicating prediction .csv.gz)
    for run_glob in ["M03_2026*", "M08A_2026*", "M08AC_*", "M08AFR_*", "M08B1_2026*", "M08B1R_*", "M08B2_*", "M08RB_*", "M08C_*", "M09_2026*", "M09R_*"]:
        for rdir in sorted((REPO_ROOT / "reports" / "runs").glob(run_glob)):
            for fp in sorted(rdir.rglob("*")):
                if not fp.is_file():
                    continue
                rel = fp.relative_to(REPO_ROOT).as_posix()
                if any(x in rel for x in ["/predictions/", "/checkpoints/", "/models/", ".pt", ".pkl", ".joblib"]):
                    continue
                sz = fp.stat().st_size
                if sz > 20 * 1024 * 1024:
                    continue
                rows.append({
                    "relative_path": rel,
                    "category": "run_artifact",
                    "role": fp.suffix.lstrip(".") or "file",
                    "milestone": rdir.name.split("_")[0],
                    "size_bytes": sz,
                    "sha256": sha256_file(fp) if sz <= 10 * 1024 * 1024 else "SKIPPED_LARGE_FILE",
                    "scientific_status": "ACCEPTED_EVIDENCE" if not rdir.name.startswith("M09R") else "M09R_PENDING_REVIEW",
                    "relevance_to_manuscript": "HIGH" if any(k in rel for k in ["consolidated", "canonical", "statistical", "literature", "claims"]) else "PROVENANCE",
                })
    inv_df = pd.DataFrame(rows)
    inv_df.to_csv(HANDOFF_DIR / "MASTER_FILE_INVENTORY.csv", index=False)

    # 2. MASTER_ACCEPTED_EVIDENCE_REGISTER.csv
    acc_rows = [
        ("EV-01", "Raw krkCMd dataset (N=19,098, 510 cols, x1-x501)", "data/raw/krkCMd_table.csv", "M00", "IDENTITY_VERIFIED", "Primary dataset"),
        ("EV-02", "Frozen 3-fold, 5-fold, LOSO split manifests", "reports/runs/M03_20261126_132016_DESKTOP-CQB09OU/M03_PROPOSED_SPLIT_MANIFESTS/", "M03", "ACCEPTED_FROZEN", "Grouped CV splits"),
        ("EV-03", "Permanent 32-model registry", "configs/model_registry.yaml", "M01-M05C", "ACCEPTED_FROZEN", "All 32 permanent IDs"),
        ("EV-04", "Frozen representations RP00-RP05", "src/features/m07a_representations.py", "M07A", "ACCEPTED_FROZEN", "Exact RP02 SNV & RP05 Raw+SNV"),
        ("EV-05", "Frozen training augmentations AU00-AU04", "src/features/m07b_augmentation.py", "M07B", "ACCEPTED_FROZEN", "Exact PCG64 training-only policies"),
        ("EV-06", "Frozen perturbations P01-P16", "src/features/perturbations.py", "M03/M06", "ACCEPTED_FROZEN", "16 synthetic stress tests"),
        ("EV-07", "HY03 v1.1 deterministic CNN implementation", "src/models/hy03_multiscale_cnn_v1_1.py", "M07C-R", "ACCEPTED_FROZEN", "E06 (63,169) & E11 V06 (132,481)"),
        ("EV-08", "Primary 3-fold Protocol B (66 slots, 7,142,652 rows)", "reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/consolidated_analysis/M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv", "M08A-FR", "ACCEPTED_VERIFIED", "22 unique pipelines"),
        ("EV-09", "5-fold grouped sensitivity (54 slots, 3,506,148 rows)", "reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/consolidated_analysis/M09_FINAL_FIVE_FOLD_RESULTS.csv", "M08B1/B1-R", "ACCEPTED_PARTIAL", "10 full + FM03 4/5 + no E06"),
        ("EV-10", "Protocol C 4-Series LOSO (32 slots, 2,597,328 rows)", "reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/consolidated_analysis/M09_FINAL_LOSO_RESULTS.csv", "M08B2", "ACCEPTED_VERIFIED", "8 full pipelines"),
        ("EV-11", "Historical Reference Track (stored AED & DLM)", "reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/consolidated_analysis/M09_FINAL_HISTORICAL_REFERENCE_RESULTS.csv", "M08R-A/B", "DESCRIPTIVE_ONLY", "RF03 repro failed; RF05 blocked"),
        ("EV-12", "M08C 7-endpoint cluster bootstrap (20,000 saved draws)", "reports/runs/M08C_20261204_121442_DESKTOP-CQB09OU/", "M08C", "ACCEPTED_WITH_ERRATA", "D-032A-C errata applied in M09"),
        ("EV-13", "M09-R Canonical Fact Gate & 7-Endpoint Audit", "reports/runs/M09R_20261204_190524_DESKTOP-CQB09OU/", "M09-R", "PENDING_RESEARCHER_REVIEW", "Corrected v1.1 editorial baseline"),
    ]
    pd.DataFrame(acc_rows, columns=["evidence_id", "description", "location", "milestone", "status", "notes"]).to_csv(
        HANDOFF_DIR / "MASTER_ACCEPTED_EVIDENCE_REGISTER.csv", index=False
    )

    # 3. MASTER_SOURCE_LOCATION_REGISTER.csv
    src_locs = [
        ("raw_dataset", "data/raw/krkCMd_table.csv", "19,098 rows x 510 cols"),
        ("prediction_archives_3fold", "reports/runs/M08{A,AC,AFR}_*/predictions/", "66 slots, 7,142,652 rows (not duplicated)"),
        ("prediction_archives_5fold", "reports/runs/M08{B1,B1R}_*/predictions/", "54 slots, 3,506,148 rows (not duplicated)"),
        ("prediction_archives_loso", "reports/runs/M08B2_*/predictions/", "32 slots, 2,597,328 rows (not duplicated)"),
        ("m08c_saved_draws", "reports/runs/M08C_20261204_121442_DESKTOP-CQB09OU/resampling_draws/M08C_CLUSTER_MULTIPLICITY_MATRICES.npz", "20,000 saved cluster multiplicity draws"),
        ("m09_consolidated_tables", "reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/consolidated_analysis/", "Primary, 5-fold, LOSO, Pareto, Subgroup, Reference CSVs"),
        ("m09r_canonical_facts_and_qa", "reports/runs/M09R_20261204_190524_DESKTOP-CQB09OU/", "Canonical YAML, Error Inventory, Audits, QA"),
        ("v1_1_manuscript_assets", "manuscript/final/v1.1/", "EN & ID v1.1 DOCX, tables, 300-dpi figures, refs"),
        ("papers_library", "papers/", "145 PDFs + 1 non-PDF file"),
    ]
    pd.DataFrame(src_locs, columns=["resource_key", "relative_location", "contents"]).to_csv(
        HANDOFF_DIR / "MASTER_SOURCE_LOCATION_REGISTER.csv", index=False
    )

    # 4. MISSING_OR_UNAVAILABLE_EVIDENCE.csv
    missing = [
        ("MISS-01", "FM03 TabICLv2 5-fold Fold 0 predictions", "FAILED_G08 (context discrepancy 0.124099731 > 0.10 um)", "Use 4/5 common-support sensitivity (N=15,264)"),
        ("MISS-02", "HY03 E06 5-fold predictions", "5 original loader failures + schema recovery failure", "Absent from 5-fold C1a/C1b/C2"),
        ("MISS-03", "RF03 AED prospective V2 CLEAN reproduction", "FAILED (295 mismatches, 78 unsupported, max 234.15625 um)", "Report stored AEDwidth descriptively only"),
        ("MISS-04", "RF04 DLMwidth corrupted-condition evaluations & training provenance", "Historical stored column only; no native corruption runs", "Do not compare robustness against Protocol B"),
        ("MISS-05", "RF05 retrained DLM Protocol B", "BLOCKED_PROCEDURE_IDENTITY (unresolved LR schedule conflict)", "Omitted from primary grouped evaluation"),
        ("MISS-06", "Visual PDF rendering of v1.0 / v1.1 DOCX", "UNAVAILABLE (LibreOffice soffice & Word COM/docx2pdf absent)", "Researcher must inspect DOCX visually in Word/LibreOffice"),
        ("MISS-07", "Independent external dataset evaluation", "Deferred (Idea 4 out of scope)", "Report as key limitation and future work"),
        ("MISS-08", "Formal hypothesis tests / p-values / equivalence margins", "Not authorized (conditional bootstrap percentile CIs only)", "Avoid significance/equivalence wording"),
    ]
    pd.DataFrame(missing, columns=["gap_id", "missing_evidence", "cause", "manuscript_handling"]).to_csv(
        HANDOFF_DIR / "MISSING_OR_UNAVAILABLE_EVIDENCE.csv", index=False
    )
    return {"file_inventory_rows": len(inv_df), "missing_items": len(missing)}


def main() -> None:
    HANDOFF_DIR.mkdir(parents=True, exist_ok=True)
    write_current_research_state()
    res = build_inventories()
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
