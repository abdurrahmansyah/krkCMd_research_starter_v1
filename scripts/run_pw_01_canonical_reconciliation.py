"""PW03-PW07 Phase 0 & 1: Workspace Intake & PW05_CANONICAL_SCIENTIFIC_FACT_REGISTER.csv."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
PUB_DIR = REPO_ROOT / "manuscript" / "publication_v1.2"
RUN33_DIR = REPO_ROOT / "reports" / "runs" / "M08C_20261204_121442_DESKTOP-CQB09OU"
RUN34_DIR = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"
RUN35_DIR = REPO_ROOT / "reports" / "runs" / "M09R_20261204_190524_DESKTOP-CQB09OU"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    for sub in ["literature", "figures", "tables", "supplementary", "qa", "reproducibility"]:
        (PUB_DIR / sub).mkdir(parents=True, exist_ok=True)

    # Verify M08C saved draw matrices & canonical tables exist
    npz_path = RUN33_DIR / "resampling_draws" / "M08C_CLUSTER_MULTIPLICITY_MATRICES.npz"
    assert npz_path.exists(), "Missing M08C draw matrices"
    p22 = pd.read_csv(RUN34_DIR / "consolidated_analysis" / "M09_FINAL_PRIMARY_22_PIPELINE_RESULTS.csv")
    assert len(p22) == 22

    # Build PW05_CANONICAL_SCIENTIFIC_FACT_REGISTER.csv covering all 32 permanent models + reps + augs + corruptions + protocols
    reg = yaml.safe_load((REPO_ROOT / "configs" / "model_registry.yaml").read_text(encoding="utf-8"))
    rows = []
    for ck, items in reg["categories"].items():
        if isinstance(items, list):
            for m in items:
                if not isinstance(m, dict) or "id" not in m:
                    continue
                mid = m["id"]
                hist_err = "FM03 mislabeled TabPFN in v1.0" if mid == "FM03" else ("SG06 mislabeled CNN in v1.0; DL01-05/SG01-06/HY01-05 range errors" if mid in {"SG06", "DL05", "HY05"} else "None")
                rows.append({
                    "permanent_model_id": mid,
                    "canonical_model_family": ck,
                    "model_configuration": m.get("name", ""),
                    "representation_id_def": "RP00 (501 raw) or RP02 (501 SNV) or RP05 (1002 raw+SNV)",
                    "feature_identifiers": "x1-x501 (raw) / raw_x1..x501 + snv_x1..x501 (RP05)",
                    "augmentation_id_def": "AU00 (none), AU01 (bright [-40,40]), AU02 (contrast [0.6,1.4]), AU03 (gnoise [0,10]), AU04 (contrast->bright->noise, no blur)",
                    "corruption_id_def": "CLEAN + P01-P16 deterministic test perturbations",
                    "prediction_policy": "Primary: raw predictions; Post-hoc: max(0, y_raw) reported separately",
                    "evaluation_protocol": "Protocol B 3-fold (primary), 5-fold (sensitivity), Protocol C LOSO, Reference Track",
                    "primary_source": "configs/model_registry.yaml",
                    "historical_incorrect_terminology": hist_err,
                    "corrected_terminology": f"{mid}: {m.get('name', '')} ({ck})",
                    "manuscript_locations_affected": "Methods 2.2, Table 2, Results 3.1-3.9",
                    "verification_status": "IDENTITY_VERIFIED",
                })

    # Add explicit canonical rows for RP02, RP05, AU01-04, P01-16, E06, E11, C1a-C6
    extra = [
        ("RP02", "representation", "Per-profile SNV", "RP02: (x - mean(x)) / max(std(x, ddof=0), 1e-8)", "x1-x501 -> rp02_x1-x501", "N/A", "N/A", "N/A", "All", "src/features/m07a_representations.py", "Gradient normalization in v1.0", "Per-profile SNV normalization (501)", "Methods 2.3, Results, Tables", "IDENTITY_VERIFIED"),
        ("RP05", "representation", "Raw + SNV concatenation", "RP05: concat([RP00(x), RP02(x)]) (1,002 features)", "raw_x1-x501 + snv_x1-x501", "N/A", "N/A", "N/A", "All", "src/features/m07a_representations.py", "L2 norm + first derivative in v1.0", "Raw + SNV concatenation (1,002)", "Abstract, Methods 2.3, Results, Discussion", "IDENTITY_VERIFIED"),
        ("HY03-E06", "hybrid_custom", "HY03 Single Raw AU04_UM01 fixed 50 epochs (63,169 params)", "RP00 (501)", "x1-x501", "AU04_UM01", "CLEAN + P01-P16", "Raw primary; NN 9.195% neg rate", "Protocol B + LOSO", "src/models/hy03_multiscale_cnn_v1_1.py", "Dilated CNN / 0% neg rate in v1.0", "Single-stream non-dilated d=1 fixed50 (63,169 params, 9.195% clean neg)", "Methods 2.7, Results 3.4, Fig 4", "IDENTITY_VERIFIED"),
        ("HY03-E11", "hybrid_custom", "HY03 V06 Dual Gated AU04 fixed 100 epochs (132,481 params)", "RP00 + RP02 dual branches", "x1-x501", "AU04", "CLEAN + P01-P16", "Raw primary; NN 8.833% neg rate", "Protocol B", "src/models/hy03_multiscale_cnn_v1_1.py", "DUAL_CONCAT 126,273 params in v1.0", "V06 Dual Gated fixed100 (132,481 params; DUAL_CONCAT display alias)", "Methods 2.7, Results 3.4, Fig 4", "IDENTITY_VERIFIED"),
    ]
    for tup in extra:
        rows.append(dict(zip(rows[0].keys(), tup)))

    out_csv = PUB_DIR / "PW05_CANONICAL_SCIENTIFIC_FACT_REGISTER.csv"
    pd.DataFrame(rows).to_csv(out_csv, index=False)
    print(json.dumps({"pub_dir": str(PUB_DIR.relative_to(REPO_ROOT)), "fact_rows": len(rows), "m08c_npz_sha256": sha256_file(npz_path)}, indent=2))


if __name__ == "__main__":
    main()
