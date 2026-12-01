"""Run 19 (M07B-R) Part II: HY03 Design Preparation (Document-Level Only, Zero Executable Model Code)."""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
M07B_DIR = ROOT / "reports" / "runs" / "M07B_20261201_113741_DESKTOP-CQB09OU"
M07BR_DIR = sorted((ROOT / "reports" / "runs").glob("M07BR_*"))[-1]
DESIGN_DIR = M07BR_DIR / "m07c_design"
M07D_DIR = M07BR_DIR / "m07d_planning"
FIG_DIR = M07BR_DIR / "figures"

DESIGN_DIR.mkdir(parents=True, exist_ok=True)
M07D_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def conv1d_out_len(l_in: int, k: int, p: int, s: int = 1, d: int = 1) -> int:
    return math.floor((l_in + 2 * p - d * (k - 1) - 1) / s + 1)


def conv1d_params(c_in: int, c_out: int, k: int) -> int:
    return c_out * (c_in * k + 1)


def linear_params(d_in: int, d_out: int) -> int:
    return d_out * (d_in + 1)


def generate_design_docs() -> dict:
    # 1. Variant Register (6 planning variants)
    variants = [
        ("HY03-V01", "Single-stream raw multiscale CNN", "AU00", "RP00 (x/255)", "None", "Concat->Head64", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
        ("HY03-V02", "Single-stream raw multiscale CNN", "AU04", "RP00 (x/255)", "None", "Concat->Head64", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
        ("HY03-V03", "Single-stream SNV multiscale CNN", "AU04", "None", "RP02 (SNV)", "Concat->Head64", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
        ("HY03-V04", "Dual-stream concatenation fusion", "AU00", "RP00 (x/255)", "RP02 (SNV)", "Concat128->Head", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
        ("HY03-V05", "Dual-stream concatenation fusion", "AU04", "RP00 (x/255)", "RP02 (SNV)", "Concat128->Head", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
        ("HY03-V06", "Dual-stream feature-wise gated fusion", "AU04", "RP00 (x/255)", "RP02 (SNV)", "SigmoidGate64->Head", "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION"),
    ]
    pd.DataFrame(variants, columns=[
        "variant_id", "architecture", "training_policy", "raw_stream", "snv_stream", "fusion_head", "authorization_status"
    ]).to_csv(DESIGN_DIR / "M07C_HY03_VARIANT_REGISTER_PROPOSED.csv", index=False)

    # 2. Architecture YAML
    arch_yaml = {
        "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION",
        "model_id": "HY03",
        "model_name": "HY03 Dual-Stream Multiscale CNN",
        "input_contract": {"raw_stream": "x / 255.0 -> [B, 1, 501]", "snv_stream": "RP02(x) -> [B, 1, 501]"},
        "branch_spec": {
            "stem": [
                {"op": "Conv1D", "c_in": 1, "c_out": 16, "k": 3, "p": 1, "s": 1, "d": 1, "act": "GELU"},
                {"op": "Conv1D", "c_in": 1, "c_out": 16, "k": 7, "p": 3, "s": 1, "d": 1, "act": "GELU"},
                {"op": "Conv1D", "c_in": 1, "c_out": 16, "k": 15, "p": 7, "s": 1, "d": 1, "act": "GELU"},
            ],
            "encoder": [
                {"op": "Conv1D", "c_in": 48, "c_out": 64, "k": 5, "p": 2, "s": 1, "d": 1, "act": "GELU"},
                {"op": "MaxPool1D", "k": 2, "s": 2, "p": 0, "ceil_mode": False},
                {"op": "Conv1D", "c_in": 64, "c_out": 64, "k": 3, "p": 1, "s": 1, "d": 1, "act": "GELU"},
                {"op": "AdaptiveAvgPool1D", "output_size": 8},
                {"op": "Flatten"},
                {"op": "Linear", "d_in": 512, "d_out": 64, "act": "GELU"},
            ],
        },
        "heads": {
            "single_stream": ["Linear(64, 32)", "GELU", "Linear(32, 1)"],
            "dual_concat": ["Concat([h_raw, h_snv]) -> 128", "Linear(128, 32)", "GELU", "Linear(32, 1)"],
            "dual_gated": ["g = sigmoid(Linear(128, 64)([h_raw, h_snv]))", "h = g*h_raw + (1-g)*h_snv", "Linear(64, 32)", "GELU", "Linear(32, 1)"],
        },
    }
    (DESIGN_DIR / "M07C_HY03_ARCHITECTURE_PROPOSED.yaml").write_text(
        yaml.safe_dump(arch_yaml, sort_keys=False), encoding="utf-8"
    )

    # 3. Tensor Shape Register
    l_stem = conv1d_out_len(501, 3, 1)
    l_enc1 = conv1d_out_len(l_stem, 5, 2)
    l_pool = conv1d_out_len(l_enc1, 2, 0, s=2)
    l_enc2 = conv1d_out_len(l_pool, 3, 1)
    shape_rows = []
    for vid in ["HY03-V01", "HY03-V02", "HY03-V03", "HY03-V04", "HY03-V05", "HY03-V06"]:
        branches = ["raw"] if vid in {"HY03-V01", "HY03-V02"} else (["snv"] if vid == "HY03-V03" else ["raw", "snv"])
        for br in branches:
            shape_rows.extend([
                (vid, br, "stem_k3", "Conv1D", "[B,1,501]", f"[B,16,{l_stem}]", 3, 1, 1, 1, "GELU", "floor((501+2-3)/1+1)=501", "Zero-padding edge effect"),
                (vid, br, "stem_k7", "Conv1D", "[B,1,501]", f"[B,16,{l_stem}]", 7, 3, 1, 1, "GELU", "floor((501+6-7)/1+1)=501", "Zero-padding edge effect"),
                (vid, br, "stem_k15", "Conv1D", "[B,1,501]", f"[B,16,{l_stem}]", 15, 7, 1, 1, "GELU", "floor((501+14-15)/1+1)=501", "Zero-padding edge effect"),
                (vid, br, "stem_concat", "Concat", "[B,16,501]x3", "[B,48,501]", "-", "-", "-", "-", "None", "Channel concat", "None"),
                (vid, br, "enc_conv1", "Conv1D", "[B,48,501]", f"[B,64,{l_enc1}]", 5, 2, 1, 1, "GELU", "floor((501+4-5)/1+1)=501", "None"),
                (vid, br, "enc_maxpool", "MaxPool1D", f"[B,64,{l_enc1}]", f"[B,64,{l_pool}]", 2, 0, 2, 1, "None", "floor((501-2)/2+1)=250", "Odd length 501 drops final unpaired pos"),
                (vid, br, "enc_conv2", "Conv1D", f"[B,64,{l_pool}]", f"[B,64,{l_enc2}]", 3, 1, 1, 1, "GELU", "floor((250+2-3)/1+1)=250", "None"),
                (vid, br, "enc_adapool", "AdaptiveAvgPool1D", f"[B,64,{l_enc2}]", "[B,64,8]", "-", "-", "-", "-", "None", "8 coarse spatial bins", "Coarse spatial compression"),
                (vid, br, "enc_flatten", "Flatten", "[B,64,8]", "[B,512]", "-", "-", "-", "-", "None", "64*8=512", "None"),
                (vid, br, "enc_proj", "Linear", "[B,512]", "[B,64]", "-", "-", "-", "-", "GELU", "512->64", "None"),
            ])
    pd.DataFrame(shape_rows, columns=[
        "variant_id", "branch_id", "layer_id", "operation", "input_shape", "output_shape",
        "kernel", "padding", "stride", "dilation", "activation", "shape_derivation", "design_limitation"
    ]).to_csv(DESIGN_DIR / "M07C_HY03_TENSOR_SHAPE_REGISTER.csv", index=False)

    # 4. Analytical Parameter Count Register
    p_k3 = conv1d_params(1, 16, 3)
    p_k7 = conv1d_params(1, 16, 7)
    p_k15 = conv1d_params(1, 16, 15)
    p_c1 = conv1d_params(48, 64, 5)
    p_c2 = conv1d_params(64, 64, 3)
    p_proj = linear_params(512, 64)
    p_branch = p_k3 + p_k7 + p_k15 + p_c1 + p_c2 + p_proj

    p_head_single = linear_params(64, 32) + linear_params(32, 1)
    p_head_concat = linear_params(128, 32) + linear_params(32, 1)
    p_gate = linear_params(128, 64)

    tot_single = p_branch + p_head_single
    tot_concat = 2 * p_branch + p_head_concat
    tot_gated = 2 * p_branch + p_gate + p_head_single

    param_rows = [
        ("branch_stem_k3", "Conv1D(1->16, k=3)", p_k3),
        ("branch_stem_k7", "Conv1D(1->16, k=7)", p_k7),
        ("branch_stem_k15", "Conv1D(1->16, k=15)", p_k15),
        ("branch_enc_conv1", "Conv1D(48->64, k=5)", p_c1),
        ("branch_enc_conv2", "Conv1D(64->64, k=3)", p_c2),
        ("branch_enc_proj", "Linear(512->64)", p_proj),
        ("single_stream_branch_total", "One stream branch subtotal", p_branch),
        ("single_stream_total (V01-V03)", "1 branch + Head(64->32->1)", tot_single),
        ("dual_concat_total (V04-V05)", "2 branches + Head(128->32->1)", tot_concat),
        ("dual_gated_total (V06)", "2 branches + Gate(128->64) + Head(64->32->1)", tot_gated),
    ]
    pd.DataFrame(param_rows, columns=["component", "specification", "analytical_trainable_params"]).to_csv(
        DESIGN_DIR / "M07C_HY03_PARAMETER_COUNT_REGISTER.csv", index=False
    )

    (DESIGN_DIR / "M07C_HY03_ANALYTICAL_COMPLEXITY_REPORT.md").write_text(
        f"""# M07C HY03 Analytical Complexity Report (Not Runtime-Verified)

- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`
- **Analytical Parameter Counts (exact formula `C_out*(C_in*k + 1)` and `D_out*(D_in + 1)`):**
  - One stream branch: **`{p_branch:,}`** (`64 + 128 + 256 + 15,424 + 12,352 + 32,832`)
  - Single-stream (`HY03-V01..V03`): **`{tot_single:,}`** (`{p_branch:,} + {p_head_single:,}`)
  - Dual-stream concatenation (`HY03-V04..V05`): **`{tot_concat:,}`** (`2 * {p_branch:,} + {p_head_concat:,}`, ratio `{tot_concat/tot_single:.3f}x` single-stream)
  - Dual-stream gated (`HY03-V06`): **`{tot_gated:,}`** (`2 * {p_branch:,} + {p_gate:,} + {p_head_single:,}`, `+{tot_gated - tot_concat:,}` vs `V05`, ratio `{tot_gated/tot_single:.3f}x` single-stream)
- **Discrepancy Note vs Prior Narrative Estimate:** Prior narrative listed `64,384 / 66,497 / 132,929 / 139,137`; independent analytical calculation yields **`{p_branch:,} / {tot_single:,} / {tot_concat:,} / {tot_gated:,}`** (difference of `3,328` per branch). Analytical values govern this specification.
""",
        encoding="utf-8",
    )

    # 5. Training Contract YAML
    train_yaml = {
        "status": "PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION",
        "environment": ".venv-deep",
        "framework": "PyTorch",
        "device": "cuda",
        "seed": 42,
        "deterministic_algorithms": True,
        "cudnn_deterministic": True,
        "cudnn_benchmark": False,
        "optimizer": "AdamW",
        "learning_rate": 0.001,
        "lr_schedule": "constant",
        "weight_decay": 0.0001,
        "betas": [0.9, 0.999],
        "eps": 1e-8,
        "gradient_clipping": None,
        "mixed_precision": "fp32",
        "batch_size": 128,
        "drop_last": False,
        "shuffle": True,
        "dataloader_num_workers": 0,
        "epochs": 100,
        "early_stopping": False,
        "loss": "MSELoss on standardized training target y_std = (y - mu_train) / sigma_train (ddof=0, floor=1e-8)",
        "nonfinite_loss_policy": "fail_fast_and_abort",
        "max_attempt_timeout_sec": 1800,
    }
    (DESIGN_DIR / "M07C_PROPOSED_TRAINING_CONTRACT.yaml").write_text(
        yaml.safe_dump(train_yaml, sort_keys=False), encoding="utf-8"
    )

    # 6. Baseline Anchor Register (read from M07B metrics)
    fc = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_M07A_M07B_COMBINED.csv")
    zw = pd.read_csv(M07B_DIR / "metrics" / "M07B_ZERO_WIDTH_MATCHED_COMPARISONS.csv")
    anchors = [
        ("ML01__RP00__AU00", "Clean-accuracy anchor"),
        ("ML05__RP05__AU04", "Computationally efficient robustness anchor"),
        ("ML01__RP05__AU04", "Extra Trees robustness anchor"),
        ("ML01__RP05__AU02", "Contrast augmentation anchor"),
        ("ML01__RP05__AU01", "Intermediate trade-off anchor"),
        ("ML01__RP02__AU04", "Worst-condition anchor"),
        ("DL03__RP05__AU03", "Zero-width reliability anchor"),
    ]
    anc_rows = []
    for vid, role in anchors:
        sub = fc[fc["variant_id"] == vid]
        zsub = zw[zw["variant_id"] == vid]
        if len(sub) == 1:
            r = sub.iloc[0]
            anc_rows.append({
                "variant_id": vid,
                "anchor_role": role,
                "clean_mae_um": float(r["clean_mae_um"]),
                "mean_corrupted_mae_um": float(r["mean_corrupted_mae_um"]),
                "worst_condition_mae_um": float(r["worst_condition_mae_um"]),
                "zw_mean_corrupted_mae_um": float(zsub.iloc[0]["zw_mean_corrupted_mae_um"]) if len(zsub) == 1 else None,
            })
    pd.DataFrame(anc_rows).to_csv(DESIGN_DIR / "M07C_PROPOSED_BASELINE_ANCHOR_REGISTER.csv", index=False)

    # 7. Markdown Specifications
    docs_map = {
        DESIGN_DIR / "M07C_HY03_DESIGN_SPECIFICATION_v1.md": f"""# M07C HY03 Dual-Stream Multiscale CNN — Design Specification v1

- **Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (`D-017H`, `D-017I`)
- **Research Question:** Can learned complementary representations of absolute brightness intensity (`x / 255`) and normalized spatial profile shape (`RP02` SNV) improve the clean-accuracy vs robustness trade-off while preserving zero-width reliability?
- **Planning Roster:** `HY03-V01` through `HY03-V06` (`6` variants; `HY01/HY02/HY04/HY05` remain inactive).
- **Analytical Parameter Totals:** Single-stream `{tot_single:,}`, Dual-concat `{tot_concat:,}`, Dual-gated `{tot_gated:,}`.
""",
        DESIGN_DIR / "M07C_HY03_ARCHITECTURE_LIMITATIONS.md": """# M07C HY03 Architecture Limitations & Future Alternatives

- **Design Limitations:** Zero-padding edge artifacts; `MaxPool1D(2)` drops final unpaired spatial position at length `501 -> 250`; `AdaptiveAvgPool1D(8)` compresses `250 -> 8` bins; unequal parameter capacities (`V01–V03` vs `V04–V05` vs `V06`); internal gate values `g` are uncalibrated latent weights, not corruption probabilities.
- **Deferred Alternatives (Require Separate Approval):** Capacity-matched controls, residual spatial encoders, explicit intensity-summary features, zero-aware multi-task heads.
""",
        DESIGN_DIR / "M07C_PROPOSED_GROUPED_EVALUATION_PROTOCOL.md": """# M07C Proposed Grouped Evaluation Protocol

- **Population:** Exact M05 3-fold `Series + Image` inner CV (`12,216` rows: `4,056 / 4,074 / 4,086`), zero Protocol A val/test exposure, zero Protocol B/C.
- **Training:** `AU00` (`8,160 / 8,142 / 8,130`) or existing verified `AU04` (`16,320 / 16,284 / 16,260`).
- **Evaluation:** Reuse `51` canonical M07A evaluation matrices (`CLEAN` + `P01–P16`), asserting exact `np.array_equal` on `source_row_id`.
""",
        DESIGN_DIR / "M07C_PROPOSED_RESOURCE_AND_COMPUTE_PLAN.md": """# M07C Proposed Resource & Compute Plan

- **Ceiling:** `6` variants x `3` folds = `18` fitting procedures, `306` fold-condition evaluations, `1,246,032` max new predictions, `18` artifacts.
- **Derived Exposure Estimates (100 epochs, batch_size=128, drop_last=False):** `AU00` ~64 batches/epoch (~6,400 updates); `AU04` ~128 batches/epoch (~12,800 updates).
- **Workstation Policy:** Core i9-10900KF, 128 GiB RAM, Quadro RTX 6000 (24 GiB VRAM, sm_75); max worker RAM 64 GiB, max VRAM 20 GiB, 1 active worker, synthetic compatibility gate required before real fitting.
""",
        DESIGN_DIR / "M07C_PROPOSED_SCIENTIFIC_ACCEPTANCE_GATE.md": """# M07C Proposed 16-Point Scientific Acceptance Gate

Before any future resume or acceptance, verify: (1) authorized variant-fold ID, (2) unique attempt ID, (3) worker `COMPLETE`/`PASS`, (4) runner `exit_code=0`, (5) valid watchdog outcome, (6) fitted artifact presence & SHA-256, (7) verified preprocessing/target-transform state, (8) reload probe `PASS`, (9) canonical prediction keys unique, (10) exact held-out membership, (11) exact condition fingerprints, (12) all 17 conditions complete, (13) finite raw predictions, (14) exact target identity, (15) exact nonnegative clipping, (16) atomic completion registration.
""",
        DESIGN_DIR / "M07C_PROPOSED_PERSISTENCE_AND_RELOAD_CONTRACT.md": """# M07C Proposed Persistence & Reload Contract

Persist full PyTorch `state_dict`, buffers, `mu_train`, `sigma_train`, input/SNV contracts, config/arch/membership/aug hashes, and reload-probe numerical diff (`<= 1e-5` µm) before scientific inference. Scientific inference must execute from the reloaded artifact.
""",
        DESIGN_DIR / "M07C_PROPOSED_WORKER_ISOLATION_AND_EXECUTION_CONTRACT.md": """# M07C Proposed Worker Isolation & Execution Contract

Training worker receives only authorized fitting profiles, targets, and frozen config; inference worker receives only verified reloaded artifact and canonical evaluation matrix with exact `source_row_id` assertion; independent scorer computes metrics from saved predictions.
""",
        DESIGN_DIR / "M07C_PROPOSED_ARCHITECTURE_LITERATURE_AND_NOVELTY_BOUNDARY.md": """# M07C HY03 Literature & Novelty Boundary

Multi-scale 1D convolutions, dual-stream inputs, SNV, concatenation, gated fusion, and photometric augmentation are individually established methods. Any contribution claim is strictly bounded to controlled empirical evaluation on `krkCMd` crack-width measurement; no external literature search was executed in M07B-R.
""",
        DESIGN_DIR / "M07C_RESEARCHER_APPROVAL_REQUIRED.md": """# M07C Researcher Approval Required

Run 19 (`M07B-R`) authorizes design preparation **only**. Explicit researcher approval is required before: (1) creating executable `HY03` model classes, (2) running synthetic compatibility tests, (3) running `18` grouped inner-CV fits in `.venv-deep`, or (4) running any `M07D` ablation controls.
""",
        M07D_DIR / "M07D_PROPOSED_CONTROLLED_ABLATION_REGISTER.md": """# M07D Proposed Controlled Ablation Register (Design Only)

- **Control A (Clean Duplication):** 2x clean rows vs `AU04` to separate sample exposure from augmentation diversity.
- **Control B (Optimizer-Update Matching):** Equal optimizer-update budgets across `AU00` and `AU04`.
- **Control C (Capacity Matching):** Parameter-matched single-stream vs dual-stream controls.
- **Control D (Fusion Control):** Gated vs concatenation under matched capacity.
- **Control E (Representation Dependence):** Retrained branch-removal ablations vs post-hoc masking.
- **Control F (Augmentation Component Ablation):** Limited component-removal if justified by M07C.
- **Control G (Zero-Width Reliability):** Evaluate whether zero-aware loss/head is warranted.
""",
    }
    for path, content in docs_map.items():
        path.write_text(content, encoding="utf-8")

    return {"branch_params": p_branch, "single": tot_single, "concat": tot_concat, "gated": tot_gated}


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)


def draw_box(ax, x, y, w, h, text, fc="#e8f1fa", ec="#1f4e79", fontsize=8):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", facecolor=fc, edgecolor=ec, lw=1.2)
    ax.add_patch(rect)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize)


def generate_15_diagrams(params: dict) -> list[str]:
    saved = []

    def make_flow_diagram(stem: str, title: str, boxes: list[tuple[float, float, float, float, str, str]], arrows: list[tuple[float, float, float, float]]):
        fig, ax = plt.subplots(figsize=(9, 4.2))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 5)
        ax.axis("off")
        ax.set_title(title + " [PROPOSED DESIGN ONLY]", fontsize=10.5, fontweight="bold")
        for x, y, w, h, txt, fc in boxes:
            draw_box(ax, x, y, w, h, txt, fc=fc)
        for x1, y1, x2, y2 in arrows:
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1.3, color="#333333"))
        save_fig(fig, stem)
        saved.append(stem)

    # 1-12 Architecture & protocol diagrams
    make_flow_diagram("fig01_hy03_overall_architecture", "1. HY03 Dual-Stream Multiscale CNN Overall Architecture",
        [(0.3, 3.2, 1.8, 1.0, "Raw Stream\nx/255 [B,1,501]", "#e8f1fa"),
         (0.3, 0.8, 1.8, 1.0, "SNV Stream\nRP02 [B,1,501]", "#eaf7ea"),
         (2.7, 3.2, 2.3, 1.0, "Raw Multiscale\nCNN -> [B,64]", "#d9e8fb"),
         (2.7, 0.8, 2.3, 1.0, "SNV Multiscale\nCNN -> [B,64]", "#d8f0d8"),
         (5.6, 2.0, 2.0, 1.0, "Fusion\n(Concat / Gate)", "#fff2cc"),
         (8.1, 2.0, 1.6, 1.0, "MLP Head\n-> [B,1] µm", "#fce4d6")],
        [(2.1, 3.7, 2.7, 3.7), (2.1, 1.3, 2.7, 1.3), (5.0, 3.7, 5.6, 2.7), (5.0, 1.3, 5.6, 2.3), (7.6, 2.5, 8.1, 2.5)])

    make_flow_diagram("fig02_hy03_raw_stream", "2. Raw Stream Processing",
        [(0.5, 2.0, 2.0, 1.0, "Input x\n[B, 501] in [0,255]", "#e8f1fa"),
         (3.2, 2.0, 2.2, 1.0, "Fixed Scale x/255\n(No fit stats)", "#d9e8fb"),
         (6.2, 2.0, 2.6, 1.0, "Raw Tensor [B,1,501]\nPreserves intensity", "#cfe2f3")],
        [(2.5, 2.5, 3.2, 2.5), (5.4, 2.5, 6.2, 2.5)])

    make_flow_diagram("fig03_hy03_snv_stream", "3. SNV Stream Processing (Frozen RP02)",
        [(0.5, 2.0, 2.0, 1.0, "Input x\n[B, 501]", "#eaf7ea"),
         (3.2, 2.0, 2.4, 1.0, "(x - mu) / max(sd,1e-8)\nddof=0 per profile", "#d8f0d8"),
         (6.3, 2.0, 2.6, 1.0, "SNV Tensor [B,1,501]\nAffine-invariant shape", "#c6e6c6")],
        [(2.5, 2.5, 3.2, 2.5), (5.6, 2.5, 6.3, 2.5)])

    make_flow_diagram("fig04_hy03_parallel_kernels", "4. Parallel Multiscale Kernel Stem (k=3, 7, 15)",
        [(0.4, 2.0, 1.6, 1.0, "Input\n[B,1,501]", "#f2f2f2"),
         (2.8, 3.6, 2.5, 0.9, "Conv1D(1->16, k=3, p=1)\n+ GELU -> [B,16,501]", "#e8f1fa"),
         (2.8, 2.05, 2.5, 0.9, "Conv1D(1->16, k=7, p=3)\n+ GELU -> [B,16,501]", "#d9e8fb"),
         (2.8, 0.5, 2.5, 0.9, "Conv1D(1->16, k=15, p=7)\n+ GELU -> [B,16,501]", "#cfe2f3"),
         (6.2, 2.0, 2.6, 1.0, "Channel Concat\n[B,48,501]", "#fff2cc")],
        [(2.0, 2.5, 2.8, 4.0), (2.0, 2.5, 2.8, 2.5), (2.0, 2.5, 2.8, 0.95), (5.3, 4.0, 6.2, 2.7), (5.3, 2.5, 6.2, 2.5), (5.3, 0.95, 6.2, 2.3)])

    make_flow_diagram("fig05_hy03_branch_tensor_shapes", "5. Exact Branch Tensor Shape Progression",
        [(0.2, 2.0, 1.4, 1.0, "[B,1,501]", "#f2f2f2"),
         (1.8, 2.0, 1.5, 1.0, "Stem\n[B,48,501]", "#e8f1fa"),
         (3.5, 2.0, 1.6, 1.0, "Conv5+Pool2\n[B,64,250]", "#d9e8fb"),
         (5.3, 2.0, 1.6, 1.0, "Conv3+AAP8\n[B,64,8]", "#cfe2f3"),
         (7.1, 2.0, 1.3, 1.0, "Flatten\n[B,512]", "#fff2cc"),
         (8.6, 2.0, 1.2, 1.0, "Proj\n[B,64]", "#fce4d6")],
        [(1.6, 2.5, 1.8, 2.5), (3.3, 2.5, 3.5, 2.5), (5.1, 2.5, 5.3, 2.5), (6.9, 2.5, 7.1, 2.5), (8.4, 2.5, 8.6, 2.5)])

    make_flow_diagram("fig06_hy03_spatial_encoder_pooling", "6. Spatial Encoder & Coarse Adaptive Pooling",
        [(0.4, 2.0, 2.0, 1.0, "Conv1D(48->64, k=5)\n+ GELU -> [B,64,501]", "#e8f1fa"),
         (2.8, 2.0, 2.0, 1.0, "MaxPool1D(k=2, s=2)\n[B,64,250] (drops 501st)", "#d9e8fb"),
         (5.2, 2.0, 2.0, 1.0, "Conv1D(64->64, k=3)\n+ GELU -> [B,64,250]", "#cfe2f3"),
         (7.6, 2.0, 2.0, 1.0, "AdaptiveAvgPool(8)\nFlatten->Linear(512,64)", "#fff2cc")],
        [(2.4, 2.5, 2.8, 2.5), (4.8, 2.5, 5.2, 2.5), (7.2, 2.5, 7.6, 2.5)])

    make_flow_diagram("fig07_hy03_single_stream_head", "7. Single-Stream Regression Head (V01-V03)",
        [(0.8, 2.0, 2.0, 1.0, "Embedding h\n[B, 64]", "#e8f1fa"),
         (3.6, 2.0, 2.4, 1.0, "Linear(64->32) + GELU\n[B, 32]", "#fff2cc"),
         (6.8, 2.0, 2.2, 1.0, "Linear(32->1)\nRaw µm [B, 1]", "#fce4d6")],
        [(2.8, 2.5, 3.6, 2.5), (6.0, 2.5, 6.8, 2.5)])

    make_flow_diagram("fig08_hy03_dual_concat_fusion", "8. Dual-Stream Concatenation Fusion (V04-V05)",
        [(0.5, 3.1, 2.0, 1.0, "h_raw [B,64]", "#e8f1fa"),
         (0.5, 0.9, 2.0, 1.0, "h_snv [B,64]", "#eaf7ea"),
         (3.3, 2.0, 2.3, 1.0, "Concat [h_raw; h_snv]\n[B, 128]", "#fff2cc"),
         (6.4, 2.0, 2.6, 1.0, "Linear(128->32)->GELU\n->Linear(32->1) [B,1]", "#fce4d6")],
        [(2.5, 3.6, 3.3, 2.7), (2.5, 1.4, 3.3, 2.3), (5.6, 2.5, 6.4, 2.5)])

    make_flow_diagram("fig09_hy03_gated_fusion", "9. Feature-Wise Gated Fusion (V06)",
        [(0.4, 3.2, 1.8, 0.9, "h_raw [B,64]", "#e8f1fa"),
         (0.4, 0.9, 1.8, 0.9, "h_snv [B,64]", "#eaf7ea"),
         (2.8, 2.0, 2.4, 1.0, "g = sigmoid(W_g[h_raw;h_snv]+b)\n[B, 64]", "#fff2cc"),
         (5.7, 2.0, 2.2, 1.0, "h = g*h_raw + (1-g)*h_snv\n[B, 64]", "#fde9d9"),
         (8.2, 2.0, 1.5, 1.0, "Head 64->32->1\n[B, 1]", "#fce4d6")],
        [(2.2, 3.6, 2.8, 2.7), (2.2, 1.3, 2.8, 2.3), (5.2, 2.5, 5.7, 2.5), (7.9, 2.5, 8.2, 2.5)])

    make_flow_diagram("fig10_hy03_variant_matrix", "10. Proposed Six-Variant Planning Matrix (18 Fits)",
        [(0.4, 3.4, 2.8, 0.9, "V01: Single Raw | AU00", "#e8f1fa"),
         (0.4, 2.1, 2.8, 0.9, "V02: Single Raw | AU04", "#d9e8fb"),
         (0.4, 0.8, 2.8, 0.9, "V03: Single SNV | AU04", "#eaf7ea"),
         (3.8, 3.4, 2.8, 0.9, "V04: Dual Concat | AU00", "#fff2cc"),
         (3.8, 2.1, 2.8, 0.9, "V05: Dual Concat | AU04", "#ffe699"),
         (3.8, 0.8, 2.8, 0.9, "V06: Dual Gated | AU04", "#fce4d6"),
         (7.2, 2.1, 2.4, 1.0, "3 Inner Folds\n= 18 Fits / 306 Evals", "#f2f2f2")],
        [(3.2, 2.55, 7.2, 2.6), (6.6, 2.55, 7.2, 2.6)])

    make_flow_diagram("fig11_hy03_grouped_protocol", "11. Future Grouped Training & Evaluation Protocol",
        [(0.4, 2.0, 2.4, 1.0, "M05 3-Fold Inner CV\n(12,216 rows, 36 groups)", "#e8f1fa"),
         (3.4, 2.0, 2.6, 1.0, "AU00 or Existing AU04\n(Zero val/test exposure)", "#eaf7ea"),
         (6.6, 2.0, 2.8, 1.0, "51 Canonical M07A Eval\n(Exact source_row_id order)", "#fff2cc")],
        [(2.8, 2.5, 3.4, 2.5), (6.0, 2.5, 6.6, 2.5)])

    make_flow_diagram("fig12_hy03_acceptance_pipeline", "12. Proposed 16-Point Scientific Acceptance Pipeline",
        [(0.4, 2.0, 2.1, 1.0, "Worker Fit + Save\nstate_dict + mu/sd", "#e8f1fa"),
         (3.0, 2.0, 2.1, 1.0, "Reload Probe\n(<=1e-5 µm diff)", "#d8f0d8"),
         (5.6, 2.0, 2.1, 1.0, "17-Cond Eval\n+ Row-Order Assert", "#fff2cc"),
         (8.1, 2.0, 1.6, 1.0, "Atomic Ledger\nRegister", "#fce4d6")],
        [(2.5, 2.5, 3.0, 2.5), (5.1, 2.5, 5.6, 2.5), (7.7, 2.5, 8.1, 2.5)])

    # 13. Existing M07A/M07B Pareto Anchors (Actual historical metrics)
    fb = pd.read_csv(M07B_DIR / "metrics" / "M07B_PARETO_BALANCED_DESIGN.csv")
    fig, ax = plt.subplots(figsize=(8.0, 5.2))
    ax.scatter(fb["clean_mae_um"], fb["mean_corrupted_mae_um"], c="#888888", alpha=0.65, label="25 Balanced Variants")
    front = fb[fb["pareto_frontier_b"]].sort_values("clean_mae_um")
    ax.scatter(front["clean_mae_um"], front["mean_corrupted_mae_um"], c="#d62728", s=90, label="Frontier B Anchors")
    ax.plot(front["clean_mae_um"], front["mean_corrupted_mae_um"], "r--", lw=1.2)
    for _, r in front.iterrows():
        ax.annotate(r["variant_id"], (r["clean_mae_um"], r["mean_corrupted_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("Clean OOF MAE (µm)")
    ax.set_ylabel("Mean Corrupted OOF MAE (µm)")
    ax.set_title("13. Existing M07A/M07B Pareto Anchors Motivating HY03 (Actual Historical Data)")
    ax.legend()
    save_fig(fig, "fig13_hy03_motivating_pareto_anchors")
    saved.append("fig13_hy03_motivating_pareto_anchors")

    # 14. Zero-width vs overall robustness motivation (Actual historical metrics)
    zw = pd.read_csv(M07B_DIR / "metrics" / "M07B_ZERO_WIDTH_MATCHED_COMPARISONS.csv")
    mrg = fb.merge(zw[["variant_id", "zw_clean_mae_um", "zw_mean_corrupted_mae_um"]], on="variant_id")
    fig, ax = plt.subplots(figsize=(8.0, 5.2))
    ax.scatter(mrg["mean_corrupted_mae_um"], mrg["zw_mean_corrupted_mae_um"], c="#1f77b4", s=70, alpha=0.8)
    for vid in ["ML01__RP00__AU00", "ML05__RP05__AU04", "ML01__RP05__AU04", "DL03__RP05__AU03"]:
        sub = mrg[mrg["variant_id"] == vid]
        if len(sub) == 1:
            ax.annotate(vid, (sub.iloc[0]["mean_corrupted_mae_um"], sub.iloc[0]["zw_mean_corrupted_mae_um"]), xytext=(4, 4), textcoords="offset points", fontsize=7.5)
    ax.set_xlabel("Overall Mean Corrupted MAE (µm)")
    ax.set_ylabel("Zero-Width Mean Corrupted MAE (µm, n=3,167)")
    ax.set_title("14. Zero-Width Reliability vs Overall Robustness (Actual M07B Data)")
    save_fig(fig, "fig14_hy03_zero_width_motivation")
    saved.append("fig14_hy03_zero_width_motivation")

    # 15. Analytical Parameter Count Comparison
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    labels = ["Single-Stream\n(HY03-V01..V03)", "Dual-Concat\n(HY03-V04..V05)", "Dual-Gated\n(HY03-V06)"]
    vals = [params["single"], params["concat"], params["gated"]]
    bars = ax.bar(labels, vals, color=["#1f77b4", "#ff7f0e", "#2ca02c"], width=0.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2000, f"{v:,}", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax.set_ylabel("Analytical Trainable Parameters")
    ax.set_title("15. Analytical Parameter-Count Comparison [PROPOSED DESIGN ONLY]")
    ax.set_ylim(0, max(vals) * 1.15)
    save_fig(fig, "fig15_hy03_analytical_parameter_counts")
    saved.append("fig15_hy03_analytical_parameter_counts")

    return saved


def main() -> None:
    params = generate_design_docs()
    figs = generate_15_diagrams(params)
    print(json.dumps({"params": params, "diagrams_count": len(figs)}, indent=2))


if __name__ == "__main__":
    main()
