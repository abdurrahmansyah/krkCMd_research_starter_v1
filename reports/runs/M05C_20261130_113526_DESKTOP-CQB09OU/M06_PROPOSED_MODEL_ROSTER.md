# M06 Proposed Comparative Robustness Roster (Awaiting Researcher Approval)

- **Run ID:** `M05C_20261130_113526_DESKTOP-CQB09OU`
- **Status:** `PROPOSED` (Zero robustness experiments executed in M05C; zero automatic approval)

## Proposed Candidates
1. **Frozen M05C Balanced Finalists (`9` models — 7 tuned + 2 baseline-selected):**
   `FM03` (`n_estimators=16`, `14.37 µm`), `ML01` (`14.41 µm`), `ML02` (`14.50 µm`), `ML05` (`14.64 µm`), `ML04` (`14.74 µm`), `ML06` (`15.10 µm`), `DL03` (`15.97 µm`), `DL02` (`18.32 µm`), `SG06` (`22.33 µm`).
2. **Fixed Scientific Anchors (`3` models):** `RF05`, `RF02`, `RF01`.
3. **Optional Fixed-Config M04B Comparators:** `DL05` (`TabM`), `DL04` (`TabR`), `FM04` (`TabDPT`, clean/targeted subset due to ~31 min/eval), `SG04` (`LITETime`).
- **Perturbation Protocol:** `M03_PERTURBATION_REGISTER.yaml` (`16` conditions across `9` implemented families in `src/features/perturbations.py`).
