# M07B Literature Positioning & Novelty Boundary

## 1. Established Prior Art
- Physics-aware/imaging corruption augmentation (photometric shift, contrast/gamma, Gaussian blur, sensor noise) for 1D optical profiles and metrology signals is standard robustness practice.
- Standard Normal Variate (`SNV`, `RP02`) and Raw+SNV feature concatenation (`RP05`) are classical chemometric/spectroscopic normalization techniques.

## 2. M07B Empirical Contribution & Novelty Boundary
- **Bounded Claim:** On `12,216` grouped inner-CV rows of micro-crack brightness profiles, neither `RP05` alone (M07A) nor single-family augmentation alone (`AU01`–`AU03`) matches the joint synergy of `RP05 + AU04` (`ML05__RP05__AU04`: `20.96 µm` clean / `24.18 µm` corrupted / `31.23 µm` worst-condition).
- **Non-Claim:** No claim of general domain-adaptation across unseen imaging setups (Protocol C / Domain Adaptation remain deferred), and no claim of custom neural architecture novelty (deferred to M07C).
