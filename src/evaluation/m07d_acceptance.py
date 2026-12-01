"""Explicit atomic 16-point scientific acceptance gate for M07D (D-020D)."""

from __future__ import annotations

from typing import Any, Dict, List


REQUIRED_17_CONDITIONS = {
    "CLEAN",
    "P01_bright_m20", "P02_bright_p20", "P03_contrast_08", "P04_contrast_12",
    "P05_gnoise_5", "P06_gnoise_10", "P07_gsmooth_1", "P08_bright_m40",
    "P09_bright_p40", "P10_contrast_06", "P11_gamma_07", "P12_gamma_15",
    "P13_illum_grad_20", "P14_impulse_002", "P15_downsample_4", "P16_combined",
}


def evaluate_16_point_acceptance(ctx: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluate all 16 acceptance gates individually without collapsing missing evidence."""
    gates: List[Dict[str, Any]] = []

    def add(gid: str, ok: bool, reason: str = "") -> None:
        gates.append({"gate_id": gid, "passed": bool(ok), "reason": "OK" if ok else reason})

    # G01 Authorization
    add("G01_AUTHORIZATION", bool(ctx.get("authorized_variant_fold")), "Unauthorized variant, fold, or policy")
    # G02 Attempt identity & budget
    add("G02_ATTEMPT_IDENTITY", bool(ctx.get("attempt_id") == "attempt_001" and ctx.get("budget_reserved") and not ctx.get("retry_attempted")), "Invalid attempt identity, missing budget, or retry")
    # G03 Worker evidence
    add("G03_WORKER_EVIDENCE", bool(ctx.get("train_worker_status") == "COMPLETE" and ctx.get("inf_worker_status") == "COMPLETE"), "Missing or failed worker record")
    # G04 Runner evidence
    add("G04_RUNNER_EVIDENCE", bool(ctx.get("runner_present") and ctx.get("runner_returncode") == 0 and ctx.get("runner_status") == "PASS"), "Missing runner record or nonzero returncode")
    # G05 Watchdog evidence
    add("G05_WATCHDOG_EVIDENCE", bool(ctx.get("watchdog_present") and ctx.get("timed_out") is False and ctx.get("suspend_detected") is False and ctx.get("violation_reason") is None), "Missing watchdog, timeout, suspend, or resource violation")
    # G06 Fitted artifact
    add("G06_FITTED_ARTIFACT", bool(ctx.get("artifact_exists") and ctx.get("artifact_hash_match") and ctx.get("artifact_has_fitted_state")), "Missing artifact, hash mismatch, or metadata-only artifact")
    # G07 Scientific identity
    add(
        "G07_SCIENTIFIC_IDENTITY",
        bool(
            ctx.get("config_verified")
            and ctx.get("fit_pop_hash_match")
            and ctx.get("fit_membership_exact")
            and not ctx.get("heldout_contamination")
            and ctx.get("epochs_match")
            and ctx.get("updates_match")
            and not ctx.get("cpu_fallback_used")
        ),
        "Config, fitting population, membership, epoch/update count, or CUDA contract failed",
    )
    # G08 Reload parity
    add(
        "G08_RELOAD_PARITY",
        bool(
            ctx.get("reload_probe_present")
            and ctx.get("reload_artifact_hash_match")
            and ctx.get("reload_max_diff_um") is not None
            and float(ctx["reload_max_diff_um"]) <= float(ctx.get("reload_tolerance_um", 1e-5))
            and ctx.get("inference_used_reloaded_artifact")
        ),
        "Missing/failed reload parity or inference did not use reloaded artifact",
    )
    # G09 Prediction keys
    add("G09_PREDICTION_KEYS", bool(ctx.get("canonical_keys_unique") and ctx.get("prediction_count_exact")), "Duplicate canonical keys or wrong prediction row count")
    # G10 Held-out identity
    add("G10_HELDOUT_IDENTITY", bool(ctx.get("heldout_membership_exact") and ctx.get("heldout_row_order_exact")), "Held-out membership or row order mismatch")
    # G11 Evaluation identity
    add("G11_EVALUATION_IDENTITY", bool(ctx.get("eval_matrix_hashes_match") and ctx.get("eval_dtypes_match")), "Evaluation matrix array hash or dtype mismatch")
    # G12 Condition coverage
    add("G12_CONDITION_COVERAGE", set(ctx.get("conditions_present", [])) == REQUIRED_17_CONDITIONS, "Incomplete 17-condition coverage")
    # G13 Numerical validity
    add("G13_NUMERICAL_VALIDITY", bool(ctx.get("all_raw_predictions_finite")), "Non-finite raw predictions")
    # G14 Target and units
    add("G14_TARGET_AND_UNITS", bool(ctx.get("targets_exact_match") and ctx.get("units_um")), "MANwidth target mismatch or invalid units")
    # G15 Nonnegative policy
    add("G15_NONNEGATIVE_POLICY", bool(ctx.get("nonnegative_clipping_exact")), "Nonnegative clipping != max(0, raw)")
    # G16 Atomic acceptance
    all_15 = all(g["passed"] for g in gates)
    add("G16_ATOMIC_ACCEPTANCE", bool(all_15 and ctx.get("atomic_commit_ok")), "One or more gates failed or atomic commit interrupted")

    return {
        "accepted": all(g["passed"] for g in gates),
        "passed_count": sum(1 for g in gates if g["passed"]),
        "total_gates": len(gates),
        "gates": gates,
    }
