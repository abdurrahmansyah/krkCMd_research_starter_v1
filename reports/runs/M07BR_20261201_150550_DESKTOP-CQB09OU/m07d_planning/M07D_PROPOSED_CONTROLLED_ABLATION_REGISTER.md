# M07D Proposed Controlled Ablation Register (Design Only)

- **Control A (Clean Duplication):** 2x clean rows vs `AU04` to separate sample exposure from augmentation diversity.
- **Control B (Optimizer-Update Matching):** Equal optimizer-update budgets across `AU00` and `AU04`.
- **Control C (Capacity Matching):** Parameter-matched single-stream vs dual-stream controls.
- **Control D (Fusion Control):** Gated vs concatenation under matched capacity.
- **Control E (Representation Dependence):** Retrained branch-removal ablations vs post-hoc masking.
- **Control F (Augmentation Component Ablation):** Limited component-removal if justified by M07C.
- **Control G (Zero-Width Reliability):** Evaluate whether zero-aware loss/head is warranted.
