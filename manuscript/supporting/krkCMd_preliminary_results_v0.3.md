# krkCMd Preliminary Results Companion (v0.3 — Researcher Review Only)

> [!IMPORTANT]
> This document is for **internal researcher review only**. It is NOT merged into `krkCMd_paper_en_v0.3.docx` or `krkCMd_paper_id_v0.3.docx`, which follow `INTRODUCTION_FOCUSED_NO_RESULTS`.
> All metrics below are `RAW` primary OOF metrics across `19,098` observations in Protocol B (3-fold `Series + Image` grouped CV) unless noted otherwise. Run 26 synthetic diagnostics are excluded from scientific crack-width rankings.

## 1. Formally Accepted Anchor (Run 25 — `M08A-C`, `20/22` Approved Pipelines)
- **Run ID:** `M08AC_20261202_114234_DESKTOP-CQB09OU` (Accepted via `M08AF_RUN25_RESEARCHER_ACCEPTANCE_ADDENDUM.md`)
- **Coverage:** `20/22` unique approved pipelines (`11/13` Track I, `11/11` Track II; `6,493,320` rows). `SG06` (`2/3` folds) and `FM03` (`0/3` folds) were incomplete in Run 25; `5` unauthorized Run 23 substitutes are excluded.

| Pipeline | Track | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst-Condition MAE (µm) | Evidence Status |
|---|---|---:|---:|---:|---|
| `B01/E01 ML01__RP00__AU00` (Extra Trees) | I & II | 14.7992 | 39.0463 | 132.7816 (`P10_contrast_06`) | ACCEPTED (Run 23/25) |
| `B02 ML02__RP00__AU00` (Random Forest) | I | 14.9483 | 38.8854 | — | ACCEPTED (Run 23/25) |
| `E03 ML01__RP05__AU03` (ET Noise Aug) | II | 15.1808 | 37.6387 | — | ACCEPTED (Run 25) |
| `E09 DL03__RP05__AU03` (RealMLP Noise Aug) | II | 16.0398 | 37.7926 | — | ACCEPTED (Run 25) |
| `E04 ML01__RP05__AU01` (ET Bright Aug) | II | 18.1481 | 26.7822 | 94.7737 (`P10_contrast_06`) | ACCEPTED (Run 25) |
| `E06 HY03_SINGLE_RAW__RP00__AU04_UM01` | II | 18.9406 | 24.4514 | — | ACCEPTED (Run 23/25) |
| `E05 ML01__RP05__AU02` (ET Contrast Aug) | II | 19.3038 | 24.0839 | 34.2177 (`P08_bright_m40`) | ACCEPTED (Run 25) |
| `E10 ML01__RP02__AU04` (ET SNV Mixed Aug) | II | 25.5706 | 26.7480 | 29.7698 (`P11_gamma_07`) | ACCEPTED (Run 25) |

- **Pareto Frontier C (Run 25, `RAW` Clean MAE vs. Mean Corrupted MAE):** 6 non-dominated pipelines (`ML01__RP00__AU00`, `ML02__RP00__AU00`, `ML01__RP05__AU03`, `ML01__RP05__AU01`, `HY03_SINGLE_RAW__RP00__AU04_UM01`, `ML01__RP05__AU02`).

## 2. Completed Recovery Snapshot (Run 27 — `M08A-FR`, `22/22` Closure, Pending Formal Acceptance)
- **Run ID:** `M08AFR_20261202_150110_DESKTOP-CQB09OU` (`EXP-024`, `for_review/result_run_27_M08A_FR.md`)
- **Evidence Status:** `COMPLETED_PENDING_FORMAL_RESEARCHER_ACCEPTANCE` (`D-026A` not yet recorded in `docs/DECISIONS.md`).
- **Recovered Track I Pipelines:**
  - `B09 FM03__RP00__AU00` (`TabICLv2`, `Option F-B`, `use_amp='auto'`): `RAW Clean MAE = 14.9588 µm` (`CCC = 0.9728`, `RMSE = 32.6860 µm`), `RAW Mean Corrupted MAE = 41.6852 µm`, `Worst = 127.9792 µm` (`P10_contrast_06`).
  - `B11 SG06__RP00__AU00` (`MultiROCKET-HYDRA`, `Option S-A` fold 0 artifact reload): `RAW Clean MAE = 23.8174 µm` (`CCC = 0.9673`, `RMSE = 35.9127 µm`), `RAW Mean Corrupted MAE = 50.5938 µm`, `Worst = 105.1170 µm` (`P06_gnoise_10`).
- **Integrated Pareto Frontier C (`22/22`):** Unchanged 6 non-dominated pipelines from Run 25.

## 3. Known Limitations
- Inferential cluster-aware statistical testing (`M08C`), 5-fold sensitivity (`M08B1`), LOSO (`M08B2`), and Reference Track (`RF03`/`RF05`) have not been executed.
- All results above are descriptive Protocol B OOF metrics and must not be cited as statistically significant superiority before `M08C`.
