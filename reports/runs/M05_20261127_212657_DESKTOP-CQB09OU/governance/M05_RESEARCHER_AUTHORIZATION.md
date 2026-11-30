# M05 Researcher Authorization Snapshot

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Authorization Date:** 2026-11-27
- **Approved Decisions (`docs/DECISIONS.md`):** `D-009A`–`D-009J` + `D-010A`–`D-010E` + `D-011A`–`D-011J` (`APPROVED BY RESEARCHER`)
- **Optuna Preflight Status:** **UNAVAILABLE** in all 8 `.venv*` environments (`ModuleNotFoundError: No module named 'optuna'`). Per Section 5, TPE execution for `ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `SG06` is **BLOCKED** pending researcher approval of an isolated `.venv-hpo` controller environment (`M05_OPTUNA_INSTALLATION_PROPOSAL.md`).
- **Authorized Non-Optuna Stages Executed in This Run:**
  - Stage A: Mandatory preflight, inner CV manifest (`12,216` rows, 3-fold `Series + Image`), search-space validation & freeze, Optuna dry-run resolver proposal.
  - Stage B: `scientific_v1` 3-fold inner CV baselines for all 9 Balanced optimization candidates (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `FM03`, `SG06`).
  - Stage C (Discrete `FM03` only): 3-trial discrete `TabICLv2` inference configuration search (`scientific_v1` + 2 additional configurations, explicitly permitted without Optuna under Section 5).
  - Stage D: Fixed scientific anchors (`RF01`, `RF02`, `RF05`) on the exact same 3-fold inner CV.
- **Blocked Stages (Awaiting Optuna `.venv-hpo` Approval):** Stage C TPE (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `SG06`), Stage E (`Configuration Freeze`), Stage F (`Final Refit`), Stage G (`Post-HPO Validation`).
