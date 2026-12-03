# D-025 Recorded Authorization Snapshot

- **Provenance Note:** The original verbatim Run 27 prompt text is not stored as a separate file on the workstation; below is the exact preserved `D-025A`–`D-025L` text recorded in `docs/DECISIONS.md`.

## D-025A — Researcher Acceptance of Run 26 (`M08A-F`) Technical Diagnostics (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Formally accept Run 26 (`M08AF_20261202_141256_DESKTOP-CQB09OU`) with status `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`11/12` synthetic jobs `COMPLETED`, `1/12` `FM-D06` `FAILED` under disallowed `use_amp=False`, `796.88 s` total runtime, `4` SHA-256 verified ZIPs). Document the numerical interpretation erratum that `SG06` fold 0 historical probe discrepancy (`3.0517578125e-05 µm`) equals `4` local Float32 ULPs at `~72.88937 µm` (`1` ULP = `7.62939453125e-6 µm`).

## D-025B — Strict Bounded Scientific Recovery Scope (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Authorize Run 27 (`M08A-FR`) to recover strictly `4` slots across Protocol B (`CLEAN + P01–P16`, reusing existing `51` canonical evaluation matrices): `SG06-F0-SA` (`SG06__RP00__AU00` fold `0`) and `FM03-F0-FB`, `FM03-F1-FB`, `FM03-F2-FB` (`FM03__RP00__AU00` folds `0, 1, 2`). All other `20/22` approved complete pipelines and Run 23–25 evidence remain untouched.

## D-025C — `SG06` Artifact-Reload Recovery Contract (`SG06-F0-SA`) (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recover `SG06` fold `0` strictly by reloading existing serialized artifact `SG06__RP00__AU00__fold_0.pkl` (`0` refits). Prospective absolute reload/repeatability tolerance is frozen at `<= 1e-4 µm` (`0.0001 µm`) on the predefined 64-row synthetic probe (`Load A` vs `Load B`), accompanied by `1` exact historical-probe replay against saved original Run 23 predictions.

## D-025D — `FM03` Context-Reconstruction Recovery Contract (`FM03-F0-FB`..`F2-FB`) (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Recover `FM03` (`TabICLv2`) folds `0, 1, 2` using exact context reconstruction (`Option F-B`, max `2` context constructions per fold = `6` total) with `use_amp="auto"`, `offload_mode="cpu"`, `batch_size=1`, `n_estimators=16`, `use_fa3=False`, `random_state=42`, local checkpoint `tabicl-regressor-v2-20260212.ckpt`, CUDA enabled, and prospective context-reconstruction tolerance `<= 0.10 µm` on the predefined 64-row synthetic probe (`Context A` vs `Context B`). `Context B` must remain alive through controller `G08` readiness verification and `17`-condition held-out inference.

## D-025E — Mandatory Corrective Controller & Feasibility Gate Prior to Scientific Execution (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Implement and verify the full `M08A-FR` recovery ledger, `G01–G16` gates, workers, and controller with fixture-based integration tests (`M08AFR_CORRECTIVE_START_GATE.json`) before executing any scientific recovery slot. No automatic retries, tolerance widening, or AMP-disabled recovery is permitted.

## D-025F — Strict Recovery Compute & Row-Count Caps (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Enforce hard caps: `4` slots max, `0` `SG06` refits, `6` `FM03` context constructions, `1` `SG06` historical-probe replay, `68` fold-condition evaluations, `430,848` new predictions (`SG06` F0 `106,182`; `FM03` F0 `106,182`, F1 `109,548`, F2 `108,936`), `1,800 s` `SG06` wall-clock cap, `7,200 s`/fold `FM03` wall-clock cap, and `23,400 s` cumulative execution cap.

## D-025G — Immutability, Label-Free Inference & Environment Preservation (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Preserve all Run 23–26 files, ledgers, and ZIP archives immutably; keep held-out worker inputs strictly label-free (`51` eval matrices); preserve all `9` virtual environments (`env_unchanged=True`); perform zero checkpoint downloads (`allow_auto_download=False`).

## D-025H — Integrated Protocol B Closure Policy (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Integrate **only newly `ACCEPTED`** Run 27 recovery slots with preserved Run 23–25 Protocol B evidence (`20/22` approved complete, `6,493,320` rows; up to `22/22`, `7,142,652` rows), recomputing Track I and Track II raw/nonnegative metrics, Pareto Frontiers A/B/C, zero/positive-width, tolerances, and subgroups with independent NumPy verification.

## D-025I — Visualization & Notebook 14 Execution (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Generate integrated Protocol B publication figures (`PNG` + `SVG`) and execute `notebooks/14_M08AFR_protocol_b_recovery_and_integrated_closure.ipynb` with `.html` export.

## D-025J — Prospective Sensitivity & Reference Track Planning Only (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Verify existing `protocol_b_series_image_5fold.csv` and `protocol_c_leave_one_series_out.csv` manifests and prepare `M08B1`, `M08B2`, Reference Track, and `M08C` proposals strictly marked `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.

## D-025K — Verified Archive Packaging & Experiment Logging (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Package verified Run 27 ZIP archives with `INTERNAL_SHA256_MANIFEST.csv` and `M08AFR_SHA256SUMS.txt`, append `EXP-024` to `docs/EXPERIMENT_LOG.md`, and produce `for_review/result_run_27_M08A_FR.md` in Indonesian.

## D-025L — M08A-FR Mandatory Stop Gate (2026-12-02)
- Status: APPROVED BY RESEARCHER
- Decision: Stop cleanly after Run 27 integrated Protocol B closure, packaging, and handoff without executing `M08B1`, `M08B2`, Reference Track, `M08C`, or any unauthorized refits/HPO/domain adaptation.
