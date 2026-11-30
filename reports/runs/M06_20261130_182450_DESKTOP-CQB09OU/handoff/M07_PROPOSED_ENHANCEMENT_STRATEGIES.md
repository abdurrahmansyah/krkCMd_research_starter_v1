# M07 Proposed Robustness Enhancement Strategies (Planning Only)

## HY01 — SNV + CatBoost
- **Motivating M06 Weakness:** Severe sensitivity of ML06 CatBoost to contrast (`136.46 µm`) and brightness shifts.
- **Scientific Hypothesis:** Standard Normal Variate (per-profile zero-mean, unit-std) removes linear brightness/contrast shifts before CatBoost.
- **Model Family:** `classical_boosting`
- **Required Implementation:** Pipeline(SNV, CatBoost)
- **Comparison Baseline:** ML06 M05C
- **Expected Advantages:** Invariance to linear brightness/contrast
- **Potential Drawbacks:** May alter absolute intensity cues for zero-width vs wide cracks
- **Clean-Accuracy Trade-off:** Verify clean MAE vs 14.4-15.1 µm
- **Robustness Evaluation Requirement:** Evaluate clean + all 16 perturbations on inner CV
- **Data Leakage Risk:** Zero leakage (per-instance transform)
- **Compute Implications:** Low CPU cost
- **Literature Gap:** Profile-wise SNV underexplored for crack width
- **Required Ablation:** SNV vs raw vs raw+SNV
- **Required Researcher Approval:** Researcher approval for M07

## HY02 — Derivative + Extra Trees
- **Motivating M06 Weakness:** ML01 Extra Trees degrades `+175.79%` under brightness/contrast shifts.
- **Scientific Hypothesis:** First-order spatial derivative emphasizes crack edges invariant to constant brightness offsets.
- **Model Family:** `classical_boosting`
- **Required Implementation:** 1st-order diff/Savitzky-Golay + Extra Trees
- **Comparison Baseline:** ML01 M05C
- **Expected Advantages:** Shift-invariant edge features
- **Potential Drawbacks:** Amplifies high-frequency Gaussian/impulse noise
- **Clean-Accuracy Trade-off:** Possible slight clean MAE trade-off
- **Robustness Evaluation Requirement:** Evaluate clean + 16 perturbations
- **Data Leakage Risk:** Zero leakage
- **Compute Implications:** Low CPU cost
- **Literature Gap:** Derivative preprocessing for crack profiles
- **Required Ablation:** Raw vs 1st-deriv vs SavGol+ExtraTrees
- **Required Researcher Approval:** Researcher approval for M07

## HY03 — Dual-stream Multiscale CNN
- **Motivating M06 Weakness:** SG04/SG06 spatial models struggle on clean (`22-28 µm`) or Gaussian noise (`180 µm`).
- **Scientific Hypothesis:** Dual raw + normalized multiscale 1D-CNN branches preserve both absolute intensity and contrast-normalized shape.
- **Model Family:** `spatial_signal_regression`
- **Required Implementation:** PyTorch Dual-Stream 1D-CNN
- **Comparison Baseline:** SG04 / SG06
- **Expected Advantages:** Balances clean intensity & shift invariance
- **Potential Drawbacks:** Higher training cost & tuning complexity
- **Clean-Accuracy Trade-off:** Aim <= 15 µm clean
- **Robustness Evaluation Requirement:** Evaluate clean + 16 perturbations
- **Data Leakage Risk:** Train-only scaler fit
- **Compute Implications:** Moderate GPU cost
- **Literature Gap:** Dual-stream crack-width CNN
- **Required Ablation:** Single-stream vs dual-stream + aug
- **Required Researcher Approval:** Researcher approval for M07

## HY04 — CNN + CatBoost
- **Motivating M06 Weakness:** Pure spatial CNNs underperform trees on clean tabular features; trees lack spatial shift-invariance.
- **Scientific Hypothesis:** Extract 1D-CNN spatial embeddings + raw/SNV summary features for CatBoost.
- **Model Family:** `custom_hybrid_approaches`
- **Required Implementation:** Frozen/CV-trained CNN + CatBoost
- **Comparison Baseline:** ML06 / HY01
- **Expected Advantages:** Combines spatial & tabular strengths
- **Potential Drawbacks:** Two-stage leakage risk if OOF not used
- **Clean-Accuracy Trade-off:** Low clean trade-off
- **Robustness Evaluation Requirement:** Strict inner-CV OOF feature extraction
- **Data Leakage Risk:** Must fit CNN strictly per inner fold
- **Compute Implications:** Moderate GPU+CPU
- **Literature Gap:** Hybrid CNN-GBDT for 1D profiles
- **Required Ablation:** CNN-only vs CatBoost vs CNN+CatBoost
- **Required Researcher Approval:** Researcher approval for M07

## HY05 — Robust Stacking Ensemble
- **Motivating M06 Weakness:** No single model dominates both clean (`FM03` #1) and corrupted (`DL04` #1) regimes.
- **Scientific Hypothesis:** Group-CV stacking of complementary families (`FM03`/`ML05`/`DL04`/SNV-model) improves Pareto frontier.
- **Model Family:** `custom_hybrid_approaches`
- **Required Implementation:** Out-of-fold Ridge/Nonneg Stacking
- **Comparison Baseline:** Best single M05C/M07 model
- **Expected Advantages:** Balances clean & corrupted accuracy
- **Potential Drawbacks:** Higher inference latency (`FM03` + `DL04`)
- **Clean-Accuracy Trade-off:** Minimal clean degradation
- **Robustness Evaluation Requirement:** Evaluate clean + 16 perturbations
- **Data Leakage Risk:** Strict grouped OOF stacking
- **Compute Implications:** Sum of base-model costs
- **Literature Gap:** Multi-paradigm robust stacking
- **Required Ablation:** Uniform avg vs OOF stack
- **Required Researcher Approval:** Researcher approval for M07

## Controlled Multi-Perturbation Augmentation
- **Motivating M06 Weakness:** Frozen models trained only on clean profiles extrapolate poorly under `P10_contrast_06` & `P06_gnoise_10`.
- **Scientific Hypothesis:** Train-only bounded brightness/contrast/noise augmentation improves generalization across perturbations.
- **Model Family:** `all_trainable`
- **Required Implementation:** Train-only augmentation wrapper (never val/test)
- **Comparison Baseline:** Clean-trained M05C models
- **Expected Advantages:** Direct robustness gain across families
- **Potential Drawbacks:** Potential clean-MAE slight degradation
- **Clean-Accuracy Trade-off:** Measure clean delta explicitly
- **Robustness Evaluation Requirement:** Evaluate clean + 16 perturbations
- **Data Leakage Risk:** Strictly train-fold only
- **Compute Implications:** 2x-4x training time
- **Literature Gap:** Augmentation for 1D crack profiles
- **Required Ablation:** Clean-only vs single-aug vs multi-aug
- **Required Researcher Approval:** Researcher approval for M07

## Nonnegative Post-Processing & Calibration
- **Motivating M06 Weakness:** Models like `SG06` (`22.33 -> 20.61 µm` clean) and `RF02` (`52.45 -> 46.02 µm`) emit negative widths.
- **Scientific Hypothesis:** Enforcing `max(0, y_pred)` + train-fitted isotonic/linear calibration eliminates physically impossible widths.
- **Model Family:** `post_processing`
- **Required Implementation:** Nonnegative clip + train-fitted calibration
- **Comparison Baseline:** Raw predictions
- **Expected Advantages:** Zero training cost, physical validity
- **Potential Drawbacks:** Does not fix large positive errors
- **Clean-Accuracy Trade-off:** Improves or neutral on clean
- **Robustness Evaluation Requirement:** Report raw and clipped separately
- **Data Leakage Risk:** Fit calibration on train only
- **Compute Implications:** Negligible
- **Literature Gap:** Physical constraint post-processing
- **Required Ablation:** Raw vs clipped vs calibrated
- **Required Researcher Approval:** Researcher approval for M07
