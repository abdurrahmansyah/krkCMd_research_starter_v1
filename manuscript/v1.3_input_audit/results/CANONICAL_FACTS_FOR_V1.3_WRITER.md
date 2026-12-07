# Canonical facts for the v1.3 writer

## Source authority and verification

The researcher-approved decisions in `docs/DECISIONS.md` govern the audit. D-031H fixes the seven endpoint definitions. D-031I–J fix the bootstrap and interval contract. D-033A accepts Run 34's archive and prediction linkage and preserves prior scientific decisions. D-033B keeps the original agent disposition `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`, records the reviewer disposition `PARTIAL_WITH_DOCUMENTED_LIMITATIONS`, and classifies both v1.0 manuscripts `MAJOR_REVISION_REQUIRED`. D-033C corrects scientific identities. D-033D preserves approved endpoint identities and signed estimates, the corrected interpretation, and the two-objective Pareto frontier. Run 35's canonical and endpoint audit files corroborate these decisions. The handoff snapshot labels Run 35 researcher review pending.

The primary numerical authority is `reports/runs/M09_20261204_135127_DESKTOP-CQB09OU/` and the editorial reconciliation is `reports/runs/M09R_20261204_190524_DESKTOP-CQB09OU/`. D-032A–C and the accepted historical closure documents resolve the cross-protocol errata. Use the [claim-to-source matrix](CANONICAL_CLAIM_TO_SOURCE_MATRIX.csv) for exact repository paths, CSV row selectors and source SHA-256 values. Use the [gap register](MISSING_OR_UNAVAILABLE_EVIDENCE_V1.3.csv) for unavailable inputs and the [discrepancy register](../quality_control/MANUSCRIPT_V1.2_DISCREPANCY_REGISTER.csv) for specific bilingual and historical-source corrections.

- `for_review/PAPER_WRITING_HANDOFF/PAPER_HANDOFF_02_RESULTS.zip` SHA-256 `b8f5d66a235bd9c6f0e2dc2e643581ca593b545bbe4447f44bdb4bae6626bab0`. All 36 ZIP members passed CRC checking and all 35 manifest entries matched sizes and SHA-256 hashes. Expanded member copies matched, and all 21 `M09_*` canonical result tables matched the corresponding Run 34 copies byte for byte.
- `for_review/PAPER_WRITING_HANDOFF/PAPER_HANDOFF_05_REPRODUCIBILITY.zip` SHA-256 `c412edb3a678c66f5e7c16ea8f37cecced834e68f8c10684d70701a00813b69e`. All 10 ZIP members passed CRC checking and all nine manifest entries matched sizes and SHA-256 hashes and expanded copies.
- Reading the raw CSV confirmed the dataset dimensions and group/target counts below. Reading the primary result and condition tables confirmed 22 unique pipelines and 374 unique pipeline-condition combinations. The endpoint table was compared with Run 35's endpoint audit and the endpoint rows extracted from both v1.2 DOCX files. Run 34's original archive audit reported six ZIPs, 125 entries, 119 internal checksums and historical linkage for 152/152 prediction-member hashes. Those counts are inherited from D-033A and its addendum. Notebook 21 reproduces part of the prediction-to-metric chain and replays saved draws from existing sufficient statistics.

## Dataset, registry and evaluation design

- `data/raw/krkCMd_table.csv` SHA-256 `ccca7965b225f77d35567573bb557a6e0476122c381e14ab1bda898df9f9b909`. 19,098 observations, 510 columns, 501 grayscale brightness features `x1`–`x501`. The manual reference is `MANwidth` in µm, 0 to 813.5938, with 4,900 exact zeros and 14,198 positive widths. Acquisition at 6,400 dpi implies 3.96875 µm per pixel. Stored `AEDwidth` and `DLMwidth` are reference-track columns. Group counts are four Series, 36 Series+Image groups and 3,183 Series+Image+Gridline groups with stages 1–6.
- The registry has 32 permanent IDs across six categories. ML01–ML07, DL01–DL05, FM01–FM04, SG01–SG06, HY01–HY05 and RF01–RF05. The 22 unique primary pipelines use 14 distinct IDs. The 13 baseline and 11 enhancement roles share E01=B01 (Extra Trees Raw) and E02=B04 (LightGBM Raw). FM03/B09 is TabICLv2 Raw. FM01 and FM02 are distinct TabPFN candidates with licensing blockers. SG06/B11 is MultiROCKET-HYDRA Regression.
- Primary Protocol B is three-fold grouped by Series+Image, with 6,246, 6,444 and 6,408 held-out rows. Coverage is 22 complete unique pipelines, 66 logical slots and 7,142,652 prediction records. Five-fold sensitivity held-out row counts are 3,834 / 3,828 / 3,816 / 3,786 / 3,834. It has 10 complete pipelines plus four accepted FM03 folds, with 54 accepted slots and 3,506,148 prediction records. Protocol C evaluates four held-out Series, eight complete pipelines, 32 slots and 2,597,328 prediction records. Together these are 13,246,128 prediction records over repeated observations of the same 19,098 profiles. Grouping excludes the held-out image groups within each primary fold. Training folds overlap, selection used this dataset and all protocols are internal.
- Six frozen representations are RP00 Raw, RP01 mean-centering, RP02 per-profile SNV using population standard deviation with epsilon floor 1e-8, RP03 first spatial derivative, RP04 Gaussian-smoothed first derivative, and RP05 concatenation of RP00 and RP02 with 1,002 features. The raw half of RP05 preserves absolute intensity and scale.
- Fit-time AU00 is no augmentation. AU01 is brightness offset U[−40, 40]. AU02 is mean-centered contrast scaling U[0.6, 1.4]. AU03 is Gaussian noise with sigma U[0, 10]. AU04 applies contrast, brightness, Gaussian noise and one clip to [0,255] in that order. Fit-time augmentation retains the target and adds one augmented record per original fitting row. Diversity and training exposure can co-occur.
- Held-out conditions are CLEAN and P01/P02 brightness −20/+20, P03/P04 contrast 0.8/1.2, P05/P06 Gaussian noise sigma 5/10, P07 Gaussian smoothing sigma 1, P08/P09 brightness −40/+40, P10 contrast 0.6, P11/P12 gamma 0.7/1.5, P13 a single linear additive illumination ramp from −20 to +20 over 501 positions followed by clipping, P14 salt-and-pepper impulse probability 0.02, P15 downsample factor 4 with interpolation, and P16 combined (contrast 0.85, brightness shift −15, Gaussian noise sigma 5, clipping after each transform). These frozen transformations operate on held-out profiles with label preservation assumed.
- E05 is Extra Trees (ML01), RP05 Raw+SNV, AU02 contrast. E10 is Extra Trees (ML01), RP02 SNV, AU04 mixed. An older M08AC roster displayed E10 on the single-stream HY03 row. Join accepted results on the canonical role and preserve frozen pipeline keys as provenance. E06 is HY03 single-stream Raw RP00 AU04_UM01, fixed 50 epochs, 63,169 trainable parameters. E11 is the executed HY03 V06 Dual Gated Raw+SNV AU04 configuration, fixed 100 epochs, 132,481 trainable parameters. The storage alias is `HY03_DUAL_CONCAT__RP05__AU04`. D-023B accepts this nomenclature discrepancy and documents historical preprocessing evidence limitations.
- HY03 uses standard parallel Conv1d kernels 3, 7 and 15 with dilation 1, concatenation, 48→64 convolution, max-pooling, 64→64 convolution, fixed adaptive-average-equivalent pooling and a dense branch output. E11 gates the Raw and SNV branch outputs. True dual concatenation variants have 126,273 trainable parameters.

## Primary metrics and robustness objectives

Raw MAE and RMSE are in µm and Lin's CCC is dimensionless. Mean corrupted MAE equally averages P01–P16 condition MAEs. Model-specific worst MAE takes the maximum over P01–P16 for each model. Among the 22 primary pipelines, the observed leaders are E01 for clean, E05 for mean corrupted and E10 for model-specific worst MAE. E05 reduces mean corrupted MAE from 39.046250 to 24.083936 µm (38.32%) within the primary protocol and increases clean MAE from 14.799237 to 19.303845 µm. The estimated difference pertains to this combined representation and augmentation pipeline comparison.

| Pipeline | Raw clean MAE | Clean RMSE | Clean CCC | Raw mean corrupted MAE | Raw worst MAE | Worst condition |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| B01 / E01 | 14.799237 | 32.087501 | 0.973713 | 39.046250 | 132.781638 | P10_contrast_06 |
| B02 | 14.948338 | 32.257463 | 0.973456 | 38.885365 | 132.910739 | P10_contrast_06 |
| B09 | 14.958804 | 32.685968 | 0.972808 | 41.685243 | 127.979155 | P10_contrast_06 |
| E05 | 19.303845 | 36.268821 | 0.965253 | 24.083936 | 34.217675 | P08_bright_m40 |
| E06 | 18.940644 | 35.236833 | 0.967540 | 24.451352 | 34.724824 | P10_contrast_06 |
| E07 | 20.602451 | 38.574793 | 0.960363 | 24.156792 | 30.772531 | P08_bright_m40 |
| E09 | 16.039843 | 34.269802 | 0.970445 | 37.792598 | 134.708248 | P10_contrast_06 |
| E10 | 25.570629 | 43.910342 | 0.947917 | 26.748043 | 29.769831 | P11_gamma_07 |
| E11 | 20.287094 | 39.774133 | 0.959194 | 26.021285 | 33.967957 | P10_contrast_06 |
| B11 | 23.817407 | 35.912655 | 0.967314 | 50.593798 | 105.117033 | P06_gnoise_10 |

The primary two-dimensional Pareto set minimizes raw CLEAN MAE and raw mean corrupted MAE. Its six members are E01/B01, B02, E03, E04, E06 and E05. E10 leads only on the separate worst-condition objective. All rankings are descriptive for the examined data and corruption set.

Nonnegative reporting applies post-hoc max(0, raw prediction). The primary clean negative-rate denominator is 19,098. E01/E05 have 0% clean negative predictions. B09 has 4.288%, E06 9.195%, E11 8.833% and B11 11.111%. E06 clean MAE changes 18.940644→18.531123 µm and mean corrupted 24.451352→24.005106 µm. B11 primary mean corrupted changes 50.593798→48.666735 µm. Its separate LOSO mean corrupted change is 57.591867→48.884712 µm. Keep the raw policy attached to primary effects and rankings.

Zero-width and positive-width use `MANwidth = 0` and `MANwidth > 0`, with 4,900 and 14,198 rows. E09 records 8.608985 and 9.573730 µm raw ZW clean and mean corrupted MAE, and 18.604373 and 47.531466 µm raw PW clean and mean corrupted MAE. E01 ZW clean/mean corrupted MAE is 10.479211/12.484661 µm and PW clean/mean corrupted MAE is 16.290160/48.213160 µm. Use the linked subgroup evidence for all 22 pipelines. C5 compares ZW predictions only.

## Signed D-031H endpoint family

Endpoint effects are raw A-minus-B objective differences in µm. Positive values indicate higher error for A. The primary observation-pooled bootstrap used 10,000 shared Series-stratified paired Series+Image cluster draws. The unstratified sensitivity used 10,000 separate saved draws. For C4 the procedure maximizes each model separately over P01–P16 per draw before subtraction. Endpoint definitions followed descriptive outcome access and preceded resampling. Marginal 95% intervals and Bonferroni-adjusted two-sided percentile intervals (per-endpoint nominal coverage about 99.29%) characterize conditional uncertainty over fixed predictions. Coverage is approximate, with four Series, overlapping training sets and post-selection dependence. Interval inclusion of zero does not establish equivalence. The authorized family has no formal p-values.

| Endpoint | Signed contrast | Objective | Population N | Observed − | 95% marginal interval | 99.29% Bonferroni interval |
| --- | --- | --- | ---: | ---: | --- | --- |
| C1a | E06 − E01 | CLEAN MAE | 19,098 | +4.141407 | [+3.078665, +5.271410] | [+2.716655, +5.672552] |
| C1b | E06 − E01 | mean P01–P16 MAE | 19,098 | -14.594898 | [-18.575500, -10.633908] | [-20.474671, -9.257861] |
| C2 | E06 − E07 | mean P01–P16 MAE | 19,098 | +0.294560 | [-0.434687, +0.941832] | [-0.740095, +1.129232] |
| C3 | E10 − E07 | model-specific maximum P01–P16 MAE | 19,098 | -14.962315 | [-18.822709, -11.119492] | [-20.567779, -9.771840] |
| C4 | E09 − E01 | mean P01–P16 zero-width MAE | 4,900 | -1.002699 | [-2.295724, +0.807131] | [-2.883750, +1.315266] |
| C5 | B09 − E01 | CLEAN MAE | 19,098 | -2.910932 | [-3.969450, -1.975281] | [-4.412565, -1.762803] |

C1a is positive and C1b, C3 and C5 are negative across their adjusted intervals. C2, C4 and C6 intervals include zero. The E06/E07 comparison is C2 and the E05/E01 comparison is C3. C4's primary worst condition is P11 gamma for E10 and P08 brightness for E07. Use the narrower wording "lowest observed worst-condition MAE" for the primary E10 ranking.

## Sensitivity, missing data and historical references

| Endpoint | Primary 3-fold − | Five-fold − | LOSO pooled − | LOSO Series-balanced − |
| --- | ---: | ---: | ---: | ---: |
| C1a | +4.141407 | Unavailable (E06) | +3.883298 | +2.613573 |
| C1b | -14.594898 | Unavailable (E06) | -15.089068 | -17.727415 |
| C2 | +0.294560 | Unavailable (E06) | -0.638750 | -0.223129 |
| C3 | -14.962315 | -15.229739 | -14.311384 | -17.066705 |
| C4 | -1.002699 | -1.397400 | -2.326185 | -3.600295 |
| C5 | -2.910932 | -2.936165 | -3.313950 | -3.524037 |
| C6 | +0.159568 | +0.439580 | +0.555663 | +1.046332 |

All cross-protocol values are signed µm. Five-fold C3–C5 are complete. C6 five-fold is partial matched support. FM03 Fold 0 failed G08 (0.124099731 µm > 0.10 µm), leaving 15,264 matched rows, including 4,073 ZW. On full primary support, FM03/E01 clean MAEs are 14.958804/14.799237 µm (Δ +0.159568). On primary restricted support they are 15.517236/15.161274 µm (Δ +0.355962). On five-fold matched support they are 15.596898/15.157318 µm (Δ +0.439580). The paired FM03 comparison uses the restricted E01 support. Five original HY03 E06 loader failures and unsuccessful recovery with a loader schema error explain its five-fold gaps. No accepted paired E06 comparisons exist there.

LOSO C2 reverses pooled direction from primary +0.294560 to −0.638750 µm (equal Series −0.223129 µm). C2's Series effects are +1.417590, −4.545345, +3.865137 and −1.629897 µm respectively for `CMd_0.23_20mths`, `CMd_0.23_2mths`, `CMd_0.28_20mths` and `CMd_0.28_2mths`. LOSO C5 is −3.524037 µm equal Series, distinct from C4's −3.600295 µm. C3 stays negative across the evaluated tracks and all four LOSO Series. Report its primary percent and each protocol's signed absolute difference separately.

The historical stored CLEAN MAEs are 34.053778 µm for RF03 `AEDwidth` and 13.855390 µm for RF04 `DLMwidth`, each on 19,098 rows. Their provenance differs from grouped AI pipelines. The prospective AED V2 analytical CLEAN reproduction had 19,020 supported rows, 18,725 exact matches, 295 mismatches, 78 unsupported rows and maximum discrepancy 234.15625 µm. AED corruption predictions halted at that gate. DLM corruption predictions are unavailable. RF05 retrained DLM was blocked at the historical procedure-identity gate because of an unresolved learning-rate schedule conflict. RF03/RF04 historical numbers support descriptive context. Keep the study interpretation within the public krkCMd corpus, synthetic stressors, observed Series and conditional uncertainty.
