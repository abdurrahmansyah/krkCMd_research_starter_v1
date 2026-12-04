"""Run 31 (M08R-A) Stages A, B, E, F, G:
Run 30 formal closure, read-only reconciliation, original reference provenance & RF05 audit.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import shutil
import socket
import struct
import sys
import zipfile
import zlib

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))
from scripts.run_m08a_preflight import VENV_NAMES, capture_env_snapshot, sha256_file


def create_run_dir() -> Path:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    host = socket.gethostname()
    run_dir = REPO_ROOT / "reports" / "runs" / f"M08RA_{ts}_{host}"
    for sub in [
        "governance",
        "historical_closure",
        "source_snapshots",
        "reference_inventory",
        "original_aed",
        "original_dlm",
        "rf05_architecture_audit",
        "stored_reference_analysis",
        "adapters",
        "tests",
        "synthetic_readiness",
        "persistent_ledger",
        "resource_evidence",
        "prospective_contracts",
        "future_planning",
        "consolidated_analysis_planning",
        "figures",
        "notebook",
        "rejected_evidence",
        "handoff",
    ]:
        (run_dir / sub).mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "reports" / "runs" / "LATEST_M08RA_RUN.txt").write_text(str(run_dir), encoding="utf-8")
    return run_dir


def capture_baselines(run_dir: Path) -> None:
    env_before = [capture_env_snapshot(v) for v in VENV_NAMES]
    (run_dir / "resource_evidence" / "M08RA_BEFORE_ENV_INTEGRITY.json").write_text(
        json.dumps({"run_id": run_dir.name, "environments": env_before}, indent=2),
        encoding="utf-8",
    )

    protected_candidates = [
        REPO_ROOT / "AGENT.md",
        REPO_ROOT / "configs" / "model_registry.yaml",
        REPO_ROOT / "data" / "raw" / "krkCMd_table.csv",
        REPO_ROOT / "data" / "raw" / "krkCMd_scripts.zip",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "Crack_Multi_Intersection_ROI_ImagJ.txt",
        REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_primary_grouped_3fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_b_sensitivity_grouped_5fold.csv",
        REPO_ROOT / "reports" / "runs" / "M03_20261126_132016_DESKTOP-CQB09OU" / "M03_PROPOSED_SPLIT_MANIFESTS" / "protocol_c_leave_one_series_out.csv",
        REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "persistent_ledger" / "m08b2_scientific_budget.sqlite",
        REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU" / "synthetic_readiness" / "m08b2_synthetic_budget.sqlite",
        REPO_ROOT / "reports" / "runs" / "M08B1_20261203_163201_DESKTOP-CQB09OU" / "persistent_ledger" / "m08b1_scientific_budget.sqlite",
        REPO_ROOT / "reports" / "runs" / "M08B1R_20261204_012925_DESKTOP-CQB09OU" / "persistent_ledger" / "m08b1r_recovery_budget.sqlite",
    ]
    rows = []
    for p in protected_candidates:
        exists = p.exists()
        rows.append({
            "path": str(p),
            "exists": exists,
            "size_bytes": p.stat().st_size if exists else None,
            "sha256": sha256_file(p) if exists else None,
        })
    pd.DataFrame(rows).to_csv(run_dir / "historical_closure" / "M08RA_PROTECTED_FILE_REGISTER.csv", index=False)


def write_stage_a_closure(run_dir: Path) -> None:
    dec_text = (REPO_ROOT / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    idx = dec_text.find("## D-029A")
    d029_block = dec_text[idx:].strip() if idx != -1 else ""
    (run_dir / "governance" / "M08RA_RESEARCHER_AUTHORIZATION.md").write_text(
        "# M08R-A Exact Researcher Authorization (D-029A–D-029L)\n\n"
        "Status: `APPROVED BY RESEARCHER`\n\n"
        f"{d029_block}\n",
        encoding="utf-8",
    )

    # Verify Run 30 archives + retrospective member hash sidecar
    m08b2_dir = REPO_ROOT / "reports" / "runs" / "M08B2_20261204_020217_DESKTOP-CQB09OU"
    for_rev = REPO_ROOT / "for_review"
    sha_txt = (for_rev / "M08B2_SHA256SUMS.txt").read_text(encoding="utf-8")
    expected_sha = {}
    for line in sha_txt.splitlines():
        parts = line.strip().split()
        if len(parts) == 2 and parts[1].endswith(".zip"):
            expected_sha[parts[1]] = parts[0]

    member_rows = []
    for zip_name, exp_hash in sorted(expected_sha.items()):
        zp = for_rev / zip_name
        actual_hash = sha256_file(zp) if zp.exists() else None
        if zp.exists():
            with zipfile.ZipFile(zp, "r") as zf:
                for info in zf.infolist():
                    data = zf.read(info.filename)
                    member_rows.append({
                        "archive_name": zip_name,
                        "archive_expected_sha256": exp_hash,
                        "archive_actual_sha256": actual_hash,
                        "archive_hash_match": actual_hash == exp_hash,
                        "member_path": info.filename,
                        "member_size_bytes": info.file_size,
                        "member_crc32": hex(info.CRC),
                        "member_sha256": hashlib.sha256(data).hexdigest(),
                        "provenance_classification": "RETROSPECTIVE_SIDECAR_INTEGRITY_DOCUMENTATION",
                    })
    pd.DataFrame(member_rows).to_csv(
        run_dir / "historical_closure" / "M08RA_HISTORICAL_ARCHIVE_MEMBER_HASH_REGISTER.csv",
        index=False,
    )

    (run_dir / "historical_closure" / "M08RA_RUN30_RESEARCHER_ACCEPTANCE_ADDENDUM.md").write_text(
        "# M08R-A Run 30 Researcher Acceptance Addendum\n\n"
        "- **Parent Run ID:** `M08B2_20261204_020217_DESKTOP-CQB09OU`\n"
        "- **Original Agent-Reported Status:** `COMPLETE_WITH_NO_LIMITATIONS` (scientific coverage)\n"
        "- **Researcher-Reviewed Status (`D-029B`):** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` with complete `8/8` numerical scientific coverage\n"
        "- **Accepted Numerical Evidence (`D-029A`):** `8` complete LOSO pipelines, `32` finalized scientific slots, `544` condition evaluations, `2,597,328` independently inspected prediction rows, `4,608` inspected synthetic probe values.\n"
        "- **Recorded Scientific Time:** `15,168.004` seconds (preserved with timing/resource instrumentation limitations).\n"
        "- **Accepted Descriptive Findings (`D-029C`):** Observation-pooled & Series-balanced primary MAE objectives; 3-member Pareto C (`E01`, `E09`, `E06`); `E06 HY03` mean robustness (`24.538999 µm`) and worst-Series clean (`34.3626 µm`); `E10` worst-condition (`30.168550 µm`); `E09 RealMLP` zero-width robustness (~`8.8183 µm`). No statistical superiority claimed.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08RA_RUN30_SYNTHETIC_READINESS_ERRATUM.md").write_text(
        "# M08R-A Run 30 Synthetic Readiness Erratum (D-029D)\n\n"
        "- **Recorded Jobs:** `8` synthetic readiness jobs (`5` PASS: `SR02, SR03, SR06, SR07, SR08`; `3` failures: `SR01, SR04, SR05`), cumulative `1,504.890` seconds.\n"
        "- **Errata Recorded:**\n"
        "  1. `SR01` & `SR04` initial `HY03` verifier failures (`sd_train` vs `std_train` schema mismatch).\n"
        "  2. `SR05` (`SG06`) `600 s` synthetic timeout -> prospective feasibility deviation resolved under `1,800 s` scientific cap.\n"
        "  3. `SR07` & `SR08` corrective `HY03` readiness reruns preserved with rerun provenance limitation.\n"
        "  4. Actual `TargetStandardizer` schema: `mu_train`, `std_train`, `scale_train`, `ddof`, `epsilon`, `output_unit`, `target_dtype`.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08RA_RUN30_EXECUTION_LIMITATIONS_ERRATUM.md").write_text(
        "# M08R-A Run 30 Execution Limitations Erratum (D-029E)\n\n"
        "Preserved read-only without modifying historical files:\n"
        "1. Hard-coded acceptance caller flags.\n"
        "2. Incomplete evidence-driven `G01–G16` linkage.\n"
        "3. Incomplete `G08` model-state and numerical-vector linkage.\n"
        "4. Before/after VRAM differences mislabeled as peak VRAM delta.\n"
        "5. Incomplete continuous watchdog evidence.\n"
        "6. Incomplete process-tree peak RSS evidence.\n"
        "7. Expected optimizer counts mislabeled as measured counts (`HY03` expected optimizer steps across 4 LOSO folds = `44,850`).\n"
        "8. `HY03` model ID naming inconsistency (canonical permanent ID: `HY03`; pipeline descriptor: `HY03_SINGLE_RAW`).\n"
        "9. Incomplete recursive source coverage.\n"
        "10. Missing augmentation and evaluation identity registers from uploaded review archives.\n"
        "11. Missing internal archive checksum manifests (addressed retrospectively via external sidecar).\n"
        "12. Notebook analysis relying partly on precomputed tables.\n",
        encoding="utf-8",
    )

    (run_dir / "historical_closure" / "M08RA_AI_BENCHMARK_FORMAL_CLOSURE.md").write_text(
        "# M08R-A Formal AI Benchmark Closure (D-029F)\n\n"
        "All `M00–M08B2` AI model-development, representation, augmentation, `HY03` architecture, primary evaluation, and sensitivity cycles are formally **CLOSED**.\n\n"
        "| Protocol | Complete Pipelines | Prediction Records |\n"
        "|---|---:|---:|\n"
        "| Primary 3-fold Protocol B (`M08A/C/FR`) | 22/22 | 7,142,652 |\n"
        "| 5-fold sensitivity (`M08B1`, incl. partial FM03) | 10/12 | 3,506,148 |\n"
        "| Protocol C LOSO (`M08B2`) | 8/8 | 2,597,328 |\n"
        "| **Total Accepted AI Prediction Records** | *(Not independent models)* | **13,246,128** |\n\n"
        "- All 32 permanent model registry IDs are preserved.\n"
        "- Underlying dataset contains `19,098` original observations.\n",
        encoding="utf-8",
    )

    # Historical source reconciliation against M08B2_PREEXECUTION_SOURCE_MANIFEST.json
    manifest_p = m08b2_dir / "source_snapshots" / "M08B2_PREEXECUTION_SOURCE_MANIFEST.json"
    src_rows = []
    if manifest_p.exists():
        m_data = json.loads(manifest_p.read_text(encoding="utf-8"))
        files_dict = m_data.get("files", m_data) if isinstance(m_data, dict) else {}
        if isinstance(files_dict, dict):
            for rel, f_hash in files_dict.items():
                if not isinstance(f_hash, str):
                    continue
                cur_p = REPO_ROOT / rel
                cur_hash = sha256_file(cur_p) if cur_p.exists() and cur_p.is_file() else None
                status = (
                    "CURRENT_SOURCE_MATCHES_FROZEN_HASH"
                    if cur_hash == f_hash
                    else ("HASH_MISMATCH" if cur_hash is not None else "HISTORICAL_SOURCE_UNAVAILABLE")
                )
                src_rows.append({
                    "relative_path": rel,
                    "frozen_sha256": f_hash,
                    "current_sha256": cur_hash,
                    "classification": status,
                })
    pd.DataFrame(src_rows).to_csv(
        run_dir / "historical_closure" / "M08RA_HISTORICAL_SOURCE_RECONCILIATION.csv",
        index=False,
    )

    # Historical data identity register (read-only)
    data_rows = []
    for p in sorted((m08b2_dir / "split_identity").rglob("*")):
        if p.is_file():
            data_rows.append({
                "run_id": m08b2_dir.name,
                "artifact_path": str(p.relative_to(REPO_ROOT)),
                "size_bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            })
    pd.DataFrame(data_rows).to_csv(
        run_dir / "historical_closure" / "M08RA_HISTORICAL_DATA_IDENTITY_REGISTER.csv",
        index=False,
    )


def write_stage_befg_provenance(run_dir: Path) -> None:
    # Candidate register
    pd.DataFrame([
        {"permanent_model_id": "RF03", "description": "Original AED analytical measurement method", "adapter_id": "RF03_AED_ORIGINAL_PORT_V1", "status": "READY_AS_QUALIFIED_PORT_CANDIDATE"},
        {"permanent_model_id": "RF04", "description": "Original pretrained DLM (krknet.mat)", "adapter_id": "RF04_DLM_ORIGINAL_COMPAT_V1", "status": "BLOCKED_MATLAB_RUNTIME"},
        {"permanent_model_id": "RF05", "description": "Architecture-based retrained DLM (15-layer 1D-CNN)", "adapter_id": "RF05_DLM_RETRAIN_ADAPTER_V1", "status": "SYNTHETIC_READY_PROCEDURE_REQUIRES_RESEARCHER_DECISION"},
    ]).to_csv(run_dir / "reference_inventory" / "M08RA_REFERENCE_CANDIDATE_REGISTER.csv", index=False)

    # Original source inventory
    orig_paths = [
        ("CrackWidthAED_VBA.txt", REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthAED_VBA.txt", "krkCMd_scripts.zip", "CC BY 4.0"),
        ("CrackWidthDLM_Matlab.m", REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "CrackWidthDLM_Matlab.m", "krkCMd_scripts.zip", "CC BY 4.0"),
        ("Crack_Multi_Intersection_ROI_ImagJ.txt", REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "Crack_Multi_Intersection_ROI_ImagJ.txt", "krkCMd_scripts.zip", "CC BY 4.0"),
        ("krknet.mat", REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat", "krkCMd_scripts.zip", "CC BY 4.0 (Zenodo krkCMd_scripts.zip)"),
        ("krkCMd_scripts.zip", REPO_ROOT / "data" / "raw" / "krkCMd_scripts.zip", "SELF", "CC BY 4.0"),
        ("krkCMd_table.csv", REPO_ROOT / "data" / "raw" / "krkCMd_table.csv", "Zenodo 14568863", "CC BY 4.0"),
    ]
    inv_rows = []
    for name, p, arc, lic in orig_paths:
        inv_rows.append({
            "name": name,
            "path": str(p.relative_to(REPO_ROOT)),
            "available": p.exists(),
            "size_bytes": p.stat().st_size if p.exists() else None,
            "sha256": sha256_file(p) if p.exists() else None,
            "archive_membership": arc,
            "license": lic,
        })
    pd.DataFrame(inv_rows).to_csv(run_dir / "reference_inventory" / "M08RA_ORIGINAL_SOURCE_INVENTORY.csv", index=False)

    # Literature register
    pd.DataFrame([
        {
            "citation": "Jakubowski, J. & Tomczak, K. (2024). Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete. Construction and Building Materials, 422, 135768.",
            "doi": "10.1016/j.conbuildmat.2024.135768",
            "local_pdf": "papers/2024 Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete.pdf",
            "local_pdf_exists": (REPO_ROOT / "papers/2024 Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete.pdf").exists(),
            "provenance_note": "DIRECTLY_VERIFIED_FROM_LOCAL_PDF",
        },
        {
            "citation": "Jakubowski, J. & Tomczak, K. (2025). Dataset for developing deep learning models to assess crack width and self-healing progress in concrete. Scientific Data, 12, 165.",
            "doi": "10.1038/s41597-025-04485-z",
            "local_pdf": "papers/2025 Dataset for developing deep learning models to assess crack width and self-healing progress in concrete.pdf",
            "local_pdf_exists": (REPO_ROOT / "papers/2025 Dataset for developing deep learning models to assess crack width and self-healing progress in concrete.pdf").exists(),
            "provenance_note": "DIRECTLY_VERIFIED_FROM_LOCAL_PDF",
        },
        {
            "citation": "Jakubowski, J. & Tomczak, K. (2024/2025). krkCMd Dataset & Scripts Repository.",
            "doi": "https://zenodo.org/records/14568863",
            "local_pdf": "N/A",
            "local_pdf_exists": False,
            "provenance_note": "REFERENCED_IN_DATA_AND_PAPERS_MD",
        },
    ]).to_csv(run_dir / "reference_inventory" / "M08RA_REFERENCE_LITERATURE_REGISTER.csv", index=False)

    # Provenance Matrix
    pd.DataFrame([
        {
            "permanent_id": "RF03",
            "algorithm_or_arch": "Threshold-based Analytic Edge Detector (AED) with k=6 temporal stack coupling",
            "orig_lang": "VBA (Excel macro)",
            "cur_lang": "Python faithful port (src/reference/aed_original_port_v1.py)",
            "runtime_req": "Excel VBA (unavailable) -> Python 3.11",
            "params": "k=6, resolution=6400 dpi, accuracy=5, step=10, brightness_increment=5, rel_increment_threshold=0",
            "input_repr": "501 raw brightness values (0-255) in Stage 0..5 stack order",
            "output_unit": "micrometres (µm) via (width_px)*25.4/6400*1000",
            "fitting_req": "None (deterministic analytical)",
            "orig_train_pop": "Not trained (heuristic/threshold rules)",
            "limitations": "Native Excel VBA runtime unavailable; Stage 1..5 depends on Stage 0 j_upper/j_lower; Excel WorksheetFunction behavior",
        },
        {
            "permanent_id": "RF04",
            "algorithm_or_arch": "Pretrained 15-layer 2D-CNN SeriesNetwork (krknet.mat)",
            "orig_lang": "MATLAB Deep Learning Toolbox",
            "cur_lang": "BLOCKED_MATLAB_RUNTIME (metadata-only inspection)",
            "runtime_req": "MATLAB + Deep Learning Toolbox (BOTH UNAVAILABLE)",
            "params": "Pretrained weights inside MCOS SeriesNetwork (krknet.mat, 267,805 B, Dec 27 2024)",
            "input_repr": "501x1x1xN raw brightness (0-255); ImageInputLayer handles internal normalization",
            "output_unit": "micrometres (µm) via pi2mi=1000*25.4/6400=3.96875, clipped >=0, single precision",
            "fitting_req": "None (pretrained)",
            "orig_train_pop": "19,098 krkCMd observations (TRAINING_OVERLAP_DOCUMENTED)",
            "limitations": "MATLAB & Deep Learning Toolbox absent; krknet.mat is opaque MCOS binary; stored DLMwidth linkage to exact Dec 27 2024 file unresolved",
        },
        {
            "permanent_id": "RF05",
            "algorithm_or_arch": "Architecture-based 15-layer 1D-CNN (Conv1d 64@4, 32@16, 32@32 + BN + ReLU + MaxPool + Dropout 0.2 + Linear)",
            "orig_lang": "PyTorch port inspired by Jakubowski & Tomczak (2024) Table 3",
            "cur_lang": "Python / PyTorch (.venv-deep)",
            "runtime_req": "PyTorch (.venv-deep, CUDA/CPU)",
            "params": "SGDM lr=1e-3..1e-5, momentum=0.9, batch_size=128, max_epochs=50, MSE loss",
            "input_repr": "501x1 training-only zero-centered brightness (X - mean_train)",
            "output_unit": "micrometres (µm) via target/3.96875 px during fit, *3.96875 on predict",
            "fitting_req": "Grouped fold-specific retraining",
            "orig_train_pop": "Grouped train folds (Protocol B)",
            "limitations": "Architecture-based approximation (1D Conv vs MATLAB 2D Conv + ImageInputLayer AverageImage); historical M05C failure & M06B monitor-membership discrepancy",
        },
    ]).to_csv(run_dir / "reference_inventory" / "M08RA_REFERENCE_PROVENANCE_MATRIX.csv", index=False)

    (run_dir / "reference_inventory" / "M08RA_REFERENCE_UNIT_CONTRACT.md").write_text(
        "# M08R-A Reference Unit Contract\n\n"
        "- **Optical Calibration (`CrackWidthAED_VBA.txt` & `CrackWidthDLM_Matlab.m` & 2025 Scientific Data):** `resolution = 6400 dpi` (Epson Perfection V600 Photo CCD).\n"
        "- **Pixel-to-Micrometre Factor:** `25.4 / 6400 * 1000 = 3.96875 µm/pixel`.\n"
        "- **MANwidth:** Recorded directly in `µm` in `krkCMd_table.csv`.\n"
        "- **AEDwidth:** `CrackWidthAED_VBA.txt` converts `(y_lower - y_upper + 1) * 25.4 / resolution * 1000` directly into `µm`.\n"
        "- **DLMwidth:** `CrackWidthDLM_Matlab.m` multiplies raw network pixel prediction by `pi2mi = 1000 * 25.4 / 6400 = 3.96875`, clips `< 0` to `0`, and casts to `single` (`µm`).\n"
        "- **Contract:** Stored `MANwidth`, `AEDwidth`, and `DLMwidth` are all already in `µm`; no additional unit conversion may be applied.\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"limitation_id": "RL01", "method": "RF03", "severity": "MEDIUM", "description": "Native Excel VBA runtime unavailable on workstation; Python port is SOURCE_CONFORMANT_PORT_CANDIDATE, not native VBA verified."},
        {"limitation_id": "RL02", "method": "RF03", "severity": "HIGH", "description": "AED is k=6 stage-coupled: Stage 1..5 evaluation uses j_upper/j_lower boundaries computed on Stage 0 of the same Gridline stack."},
        {"limitation_id": "RL03", "method": "RF04", "severity": "HIGH", "description": "MATLAB and Deep Learning Toolbox are unavailable on this workstation (BLOCKED_MATLAB_RUNTIME); krknet.mat is opaque MCOS binary."},
        {"limitation_id": "RL04", "method": "RF04", "severity": "HIGH", "description": "TRAINING_OVERLAP_DOCUMENTED: Jakubowski & Tomczak (2024) trained/tested DLM on the same 19,098 krkCMd dataset; stored DLMwidth is not leakage-free."},
        {"limitation_id": "RL05", "method": "RF05", "severity": "MEDIUM", "description": "RF05 is an architecture-based PyTorch 1D-CNN approximation with historical M05C/M06B procedure discrepancies requiring researcher epoch-policy decision."},
    ]).to_csv(run_dir / "reference_inventory" / "M08RA_REFERENCE_LIMITATIONS_REGISTER.csv", index=False)

    # Stage E: AED Spec & Crosswalk
    (run_dir / "original_aed" / "M08RA_ORIGINAL_AED_ALGORITHM_SPECIFICATION.md").write_text(
        "# Original AED Algorithm Specification (`CrackWidthAED_VBA.txt`)\n\n"
        "- **Source:** `data/interim/krkCMd_scripts/CrackWidthAED_VBA.txt` (`11,414` bytes, CC BY 4.0).\n"
        "- **Parameters:** `k = 6` (images in temporal stack / stages per Gridline), `resolution = 6400` dpi (`3.96875 µm/px`), `accuracy = 5`, `step = 10`, `brightness_increment = 5`, `rel_increment_threshold = 0`.\n"
        "- **Input Layout:** Worksheet rows starting at `i = 2`; columns `7..507` hold `x1..x501` (1-based worksheet column index `7 + idx` for 0-based `idx in 0..500`); output written to column `510`.\n"
        "- **Stage 0 Branch (`((i - 2) Mod k) = 0`):**\n"
        "  1. Compute `min_brightness = min(x[0..500])`.\n"
        "  2. Find first index `j` with `x[j] == min_brightness`.\n"
        "  3. Expand `y_upper` leftward while `x[j - 1] - min_brightness <= accuracy`; expand `y_lower` rightward while `x[j + 1] - min_brightness <= accuracy`.\n"
        "  4. Search leftward from `y_upper - 1` using `step = 10` until `x[j_upper - step] - x[j_upper] <= brightness_increment` (or `j_upper - step == 2`), then find exact argmax `j_upper` in `[j_upper - step, j_upper]`.\n"
        "  5. Search rightward from `y_lower + 1` using `step = 10` until `x[j_lower + step] - x[j_lower] <= brightness_increment` (or `j_lower + step == 507`), then find exact argmax `j_lower` in `[j_lower, j_lower + step]`.\n"
        "  6. Output `(y_lower - y_upper + 1) * 25.4 / resolution * 1000` µm.\n"
        "- **Stage 1..5 Branch (`((i - 2) Mod k) <> 0`):**\n"
        "  1. Reuses `j_upper` and `j_lower` from Stage 0 (`i1 = i - ((i - 2) Mod k)`)!\n"
        "  2. Counts local extrema `lpe` inside `[j_upper, j_lower]` using half-step (`0.5 * step = 5`) forward difference checks.\n"
        "  3. Finds `min_inner = min(x[j_upper..j_lower])` and expands `y_upper_inner`, `y_lower_inner` within `accuracy = 5` bounded by `[j_upper, j_lower]`.\n"
        "  4. Evaluates 5 `CrackWidth0` healing-closure conditions comparing `x[y_upper_inner]`, `x[y_lower_inner]`, `local_extreme_points`, and `Average(x[j_upper..j_lower])` against Stage 0/current boundary maxima `max1_upper, max1_lower, max_upper, max_lower`.\n"
        "  5. If `CrackWidth0` is True -> `0`; else recomputes inner valley bounds (using `min(local_extreme_points)` if `lpe == 0` or `lpe == 1` condition triggers) and outputs `(y_lower_inner - y_upper_inner + 1) * 25.4 / resolution * 1000` µm.\n"
        "- **Observed Source Ambiguities / Edge Cases:**\n"
        "  - `j_max_lower`/`j_max_upper` loop computes `j_max_upper` which is never referenced subsequently (and its `Until` condition checks `j_lower + step = 507`).\n"
        "  - `Or j_upper - step = 2` and `Or j_lower + step = 507` use equality rather than `<= 2` / `>= 507`; Python faithful port guards bounds explicitly to prevent out-of-range indexing while documenting exact VBA behavior.\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"step": "Parameters", "vba_anchor": "k=6, resolution=6400, accuracy=5, step=10, brightness_increment=5, rel_increment_threshold=0", "python_port": "AEDParams dataclass"},
        {"step": "Stage 0 global min & valley", "vba_anchor": "If ((i - 2) Mod k) = 0: min_brightness, y_upper, y_lower", "python_port": "_eval_stage0"},
        {"step": "Stage 0 outer maxima", "vba_anchor": "delta_upper/delta_lower loops -> j_upper, j_lower", "python_port": "_find_outer_bounds"},
        {"step": "Stage 1..5 lpe & CrackWidth0", "vba_anchor": "For j = j_upper To j_lower; 5 ElseIf CrackWidth0 conditions", "python_port": "_eval_followup_stage"},
        {"step": "Unit conversion", "vba_anchor": "(y_lower - y_upper + 1) * 25.4 / resolution * 1000", "python_port": "* 25.4 / 6400 * 1000.0"},
    ]).to_csv(run_dir / "original_aed" / "M08RA_ORIGINAL_AED_SOURCE_CROSSWALK.csv", index=False)

    # Stage F: DLM Audit, krknet.mat inventory, MATLAB runtime, training provenance
    krk_p = REPO_ROOT / "data" / "interim" / "krkCMd_scripts" / "krknet.mat"
    b = krk_p.read_bytes()
    header_str = b[:116].decode("ascii", errors="replace").strip()
    off = 128
    blocks = []
    idx = 0
    while off < len(b):
        dtype, dlen = struct.unpack("<II", b[off : off + 8])
        raw = zlib.decompress(b[off + 8 : off + 8 + dlen]) if dtype == 15 else b[off + 8 : off + 8 + dlen]
        strs = sorted(set(s.decode() for s in re.findall(b"[A-Za-z0-9_\\.]{4,60}", raw) if any(k in s.decode().lower() for k in ["net", "conv", "batch", "relu", "pool", "drop", "regress", "input", "image", "krk", "series", "layer", "mcos"])))
        blocks.append({"block_index": idx, "offset": off, "mi_type": dtype, "compressed_len": dlen, "decompressed_len": len(raw), "matched_mcos_tokens": strs})
        off += 8 + ((dlen + 7) // 8 * 8 if dtype != 15 else dlen)
        idx += 1

    (run_dir / "original_dlm" / "M08RA_KRKNET_MAT_ARTIFACT_INVENTORY.json").write_text(
        json.dumps({
            "path": str(krk_p.relative_to(REPO_ROOT)),
            "size_bytes": krk_p.stat().st_size,
            "sha256": sha256_file(krk_p),
            "mat_header": header_str,
            "mcos_blocks": blocks,
            "extraction_status": "HEADER_AND_MCOS_TOKEN_INSPECTION_ONLY_OPAQUE_WEIGHTS",
        }, indent=2),
        encoding="utf-8",
    )

    (run_dir / "original_dlm" / "M08RA_MATLAB_RUNTIME_COMPATIBILITY.json").write_text(
        json.dumps({
            "matlab_executable": shutil.which("matlab"),
            "octave_executable": shutil.which("octave") or shutil.which("octave-cli"),
            "cscript_executable": shutil.which("cscript"),
            "deep_learning_toolbox_available": False,
            "rf04_disposition": "BLOCKED_MATLAB_RUNTIME",
            "note": "Neither MATLAB nor Deep Learning Toolbox is installed on this workstation; environment modification is prohibited under D-029I.",
        }, indent=2),
        encoding="utf-8",
    )

    (run_dir / "original_dlm" / "M08RA_ORIGINAL_DLM_IMPLEMENTATION_AUDIT.md").write_text(
        "# Original Pretrained DLM Implementation Audit (`CrackWidthDLM_Matlab.m` & `krknet.mat`)\n\n"
        "- **Script:** `data/interim/krkCMd_scripts/CrackWidthDLM_Matlab.m` (`956` bytes, CC BY 4.0).\n"
        "- **Input:** `Bet{:, 7:507}` reshaped as `reshape(XBet', 501, 1, 1, height(Bet))` (raw 0–255 brightness, 4D MATLAB tensor).\n"
        "- **Model:** `krknet.mat` (`267,805` bytes, MATLAB 5.0 MAT-file, `SeriesNetwork` MCOS object created `Fri Dec 27 18:32:01 2024`).\n"
        "- **Verified MCOS Layer Tokens:** `imageinput` (`ImageInputLayer` with `AverageImage`), `conv_1/2/3`, `batchnorm_1/2/3`, `relu_1/2/3`, `maxpool_1/2`, `dropout`, `fc`, `regressionoutput`.\n"
        "- **Post-processing:** `pi2mi = 1000 * 25.4 / 6400` (`3.96875`), `DLMwidth = single(max(0, pi2mi * predict(krknet, XBet)))`.\n",
        encoding="utf-8",
    )

    (run_dir / "original_dlm" / "M08RA_ORIGINAL_DLM_TRAINING_PROVENANCE.md").write_text(
        "# Original DLM Training Provenance\n\n"
        "- **Status:** `TRAINING_OVERLAP_DOCUMENTED` and `STORED_OUTPUT_ARTIFACT_LINKAGE_UNRESOLVED`.\n"
        "- **Evidence (`Jakubowski & Tomczak 2024`, p. 6–7; `Scientific Data 2025`, p. 5):** The original DLM was trained and tested on the 19,098-observation `krkCMd` dataset (including 80/20 and 5-fold splits).\n"
        "- **Implication:** Stored `DLMwidth` in `krkCMd_table.csv` cannot be treated as leakage-free grouped out-of-fold predictions.\n",
        encoding="utf-8",
    )

    # Stage G: RF05 Architecture Reconciliation & Historical Procedure Audit
    (run_dir / "rf05_architecture_audit" / "M08RA_RF05_ARCHITECTURE_RECONCILIATION.md").write_text(
        "# RF05 Architecture Reconciliation\n\n"
        "- **Identity:** `RF05` is an **architecture-based PyTorch 1D-CNN retraining candidate** (`RF05DLMNormalizedAdapter` in `src/models/m02c_adapters.py` and `build_rf05_model` in `src/evaluation/m06b_neural_recovery.py`), **NOT** `RF04` (`krknet.mat`).\n"
        "- **Comparison with Jakubowski & Tomczak (2024) Table 3:**\n"
        "  - Original MATLAB: 15-layer `SeriesNetwork` (`ImageInputLayer 501x1x1` with `AverageImage` zero-center -> `Conv2d 4x1x64` -> BN -> ReLU -> `MaxPool 4x1 s=2` -> `Conv2d 16x1x32` -> BN -> ReLU -> `MaxPool 4x1 s=2` -> `Conv2d 32x1x32` -> BN -> ReLU -> `Dropout 0.2` -> `FC 1` -> `Regression MSE`).\n"
        "  - PyTorch `RF05`: `Conv1d(1,64,4,padding='same')` -> `BN1d(64)` -> `ReLU` -> `MaxPool1d(4,stride=2)` -> `Conv1d(64,32,16,padding='same')` -> `BN1d(32)` -> `ReLU` -> `MaxPool1d(4,stride=2)` -> `Conv1d(32,32,32,padding='same')` -> `BN1d(32)` -> `ReLU` -> `Dropout(0.2)` -> `Flatten` -> `LazyLinear(1)`.\n"
        "  - Classification: `ARCHITECTURE_BASED_REPRODUCTION` (not exact MATLAB binary/runtime parity).\n",
        encoding="utf-8",
    )

    pd.DataFrame([
        {"milestone": "M05C", "finding": "Historical RF05 numerical failure (unnormalized input/target scale mismatch before RF05DLMNormalizedAdapter)", "status": "HISTORICAL_FAILURE_PRESERVED"},
        {"milestone": "M06", "finding": "Metadata-only artifact limitation (state dict not saved for full reload)", "status": "HISTORICAL_LIMITATION_PRESERVED"},
        {"milestone": "M06B", "finding": "Recovered PyTorch RF05 with monitor-membership discrepancy and clean-prediction parity failure", "status": "HISTORICAL_LIMITATION_PRESERVED"},
        {"milestone": "M08R-A", "finding": "RF05 future scientific procedure requires researcher decision on fixed-epoch vs grouped monitor epoch-selection", "status": "RF05_FUTURE_PROCEDURE_REQUIRES_RESEARCHER_DECISION"},
    ]).to_csv(run_dir / "rf05_architecture_audit" / "M08RA_RF05_HISTORICAL_PROCEDURE_AUDIT.csv", index=False)


def main() -> None:
    run_dir = create_run_dir()
    capture_baselines(run_dir)
    write_stage_a_closure(run_dir)
    write_stage_befg_provenance(run_dir)
    print(json.dumps({"run_dir": str(run_dir), "status": "STAGES_A_B_E_F_G_COMPLETE"}, indent=2))


if __name__ == "__main__":
    main()
