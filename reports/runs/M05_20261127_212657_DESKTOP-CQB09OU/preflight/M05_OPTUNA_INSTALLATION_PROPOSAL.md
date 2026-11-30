# M05 Optuna Installation Proposal (Isolated Controller Environment)

- **Run ID:** `M05_20261127_212657_DESKTOP-CQB09OU`
- **Preflight Finding:** `optuna` is **NOT installed** in any of the 8 existing validated environments (`.venv`, `.venv-boost`, `.venv-signal-cpu`, `.venv-deep`, `.venv-signal-tf`, `.venv-signal-hydra`, `.venv-foundation`, `.venv-tabr`).
- **Governance Rule (Section 5):** No silent installation; no substitution with Random Search; Optuna TPE execution (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL02`, `DL03`, `SG06`) is marked **`BLOCKED`** pending explicit researcher approval.

## Proposed Minimal Isolated Environment
- **Target Path:** `.venv-hpo` (Python 3.11.9, completely isolated from all 8 validated `.venv*` environments)
- **Estimated Storage:** ~120–160 MB
- **Resolver Evidence:** `.\.venv\Scripts\python.exe -m pip install --dry-run --ignore-installed --report optuna_dry_run_report.json optuna`

| Package | Resolved Version | License | Role |
|---|---|---|---|
| `optuna` | `5.1.0` | MIT | Central TPE study controller (`TPESampler(seed=42)`) |
| `alembic` | `1.20.1` | MIT | SQLite study storage migration |
| `SQLAlchemy` | `2.1.9` | MIT | Persistent SQLite study backend |
| `colorlog` | `6.12.0` | MIT | Optuna logging |
| `numpy` | `2.4.6` | BSD-3-Clause | Numerical arrays |
| `PyYAML` | `6.0.4` | MIT | Config loading |
| `packaging` | `26.4` | Apache-2.0 / BSD-2-Clause | Version parsing |
| `tqdm` | `4.70.1` | MPL-2.0 AND MIT | Progress bars |
| `typing_extensions` | `4.16.0` | PSF-2.0 | Typing backports |
| `colorama` | `0.4.6` | BSD-3-Clause | Windows console colors |
| `Mako` | `1.4.3` | MIT | Alembic templates |
| `MarkupSafe` | `3.0.4` | BSD-3-Clause | Mako dependency |

## Exact Command (Only After Researcher Approval)
```powershell
python -m venv .venv-hpo
.\.venv-hpo\Scripts\python.exe -m pip install optuna==5.1.0 PyYAML==6.0.4
```
