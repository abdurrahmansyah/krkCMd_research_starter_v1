# M06 Proposed Comparative Robustness Roster (Planning Only)

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Status:** `PROPOSED` (Zero actual-data robustness experiments executed in M05; awaiting M05 TPE completion & researcher approval)
- **Proposed Roster:**
  1. **Frozen M05 Balanced Finalists (9 models):** `ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `FM03` (TabICLv2, `offload_mode="cpu"`), `DL02`, `DL03`, `SG06`.
  2. **Fixed Anchors (3 models):** `RF05` (with M04B/approved schedule), `RF02`, `RF01`.
  3. **Deferred M04B Comparators (Fixed Configs):** `DL05` (TabM), `DL04` (TabR), `FM04` (TabDPT, clean/targeted subset due to ~31 min/eval), `SG04` (LITETime).
- **Perturbation Protocol:** `M03_PERTURBATION_REGISTER.yaml` (`16` conditions across `9` implemented families in `src/features/perturbations.py`).
