# M07C HY03 Architecture Limitations & Future Alternatives

- **Design Limitations:** Zero-padding edge artifacts; `MaxPool1D(2)` drops final unpaired spatial position at length `501 -> 250`; `AdaptiveAvgPool1D(8)` compresses `250 -> 8` bins; unequal parameter capacities (`V01–V03` vs `V04–V05` vs `V06`); internal gate values `g` are uncalibrated latent weights, not corruption probabilities.
- **Deferred Alternatives (Require Separate Approval):** Capacity-matched controls, residual spatial encoders, explicit intensity-summary features, zero-aware multi-task heads.
