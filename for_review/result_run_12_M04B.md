Analyzed DECISIONS.md:L60-101
Created m04b_init_and_verify.py
Ran initialize M04B run dir, integrity, hardware, and M04A verification · Exited with code 1
Edited DECISIONS.md

`D-010A`–`D-010E` have been appended to `docs/DECISIONS.md` (preserving all historical decisions). Waiting for `task-840` (`m04b_init_and_verify.py`) to finish.

Edited m04b_init_and_verify.py
Ran re-run M04B initialization and M04A verification · Exited with code 1

`task-847` is running `m04b_init_and_verify.py` (with `.cache` checkpoint scan). Waiting for completion notification.

Edited m04b_init_and_verify.py
Ran run M04B initialization and M04A verification

`task-852` is running M04B initialization, hardware/power inspection, and 16-point M04A evidence verification. Waiting for completion notification.


Analyzed M04B_HARDWARE_ENVIRONMENT.json:L1-25
Created M04B_RESEARCHER_AUTHORIZATION.md
Created M04B_EXECUTION_MANIFEST.yaml
Created M04B_CORRECTIVE_PREFLIGHT.md
Created run_m04b_recovery.py
Ran run M04B authorized recovery for FM04, SG02, SG03 · Exited with code 1
Analyzed experiment_runner.py:L95-111
Edited experiment_runner.py
Ran run M04B authorized recovery for FM04, SG02, SG03
Created m04b_bootstrap.py
Created test_m04b_validation_and_bootstrap.py
Created consolidate_m04b.py
Checked task Run M04B authorized recovery for FM04, SG02, SG03
Edited test_m04b_validation_and_bootstrap.py
Edited test_m04b_validation_and_bootstrap.py
Ran run all unit tests including M04B validation and bootstrap tests
Created M05_PROPOSED_HPO_PLAN.md
Created M05_PROPOSED_SEARCH_SPACES.yaml
Created M05_PROPOSED_BUDGET_SCENARIOS.csv
Created M05_RESEARCHER_APPROVAL_REQUIRED.md
Created build_m04b_notebook.py
Ran create M04B analysis notebook
Checked task Run M04B authorized recovery for FM04, SG02, SG03

`task-868` is executing the M04B authorized recovery attempts (`FM04` 7,200s cap, followed by `SG02` and `SG03` 10,800s cap each). All M04B consolidation, exploratory paired bootstrap, M05 HPO planning, 44-test unit suite, and analysis notebook builder are ready. Waiting for `task-868` to finish.

Checked task Run M04B authorized recovery for FM04, SG02, SG03

`FM04` (`TabDPT`) **PASSED** cleanly in `1,862.938s` (`suspend=False`). `task-868` is now running `SG02` (`ResNet-1D`, 10,800s cap), to be followed by `SG03` (`InceptionTime`, 10,800s cap). Waiting for completion notification.

Ran consolidate all 23 models, run bootstrap, and execute M04B notebook · Exited with code 1

`task-897` consolidated all 23 successful screening models (`70,380` prediction rows) and exploratory paired bootstrap (`B=10,000`), and is now executing `02_M04B_screening_completion_analysis.ipynb` and exporting its HTML report. Waiting for completion notification.


Created render_m04b_figures.py
Ran render 8 M04B publication figures
Analyzed M04B_BOOTSTRAP_MODEL_INTERVALS.csv:L1-26
Analyzed M04B_BOOTSTRAP_PAIRED_MAE_DIFFERENCES.csv:L1-30
Analyzed M04B_ZERO_WIDTH_ANALYSIS.csv:L1-24
Analyzed M04B_NEGATIVE_PREDICTION_ANALYSIS.csv:L1-24
Created M04B_RECOVERY_REPORT.md
Created M04B_EXPLORATORY_STATISTICAL_ANALYSIS.md
Created M04B_PROPOSED_FINALIST_ROSTERS.md
Created M04B_FINALIST_EVIDENCE_MATRIX.csv
Created M04B_SCIENTIFIC_SCREENING_CLOSURE_REPORT.md
Created result_run_12_M04B.md
Edited EXPERIMENT_LOG.md
Created m04b_finalize.py
Ran finalize M04B integrity, unit tests, review ZIP, and git status

`task-919` is finalizing M04B before/after integrity checks, 44 unit tests, `M04B_review_package.zip` + SHA-256 manifests, and `git status`. Waiting for completion notification.


# Laporan Hasil Run 12 — M04B: Penyelesaian Screening Ilmiah, Analisis Statistik Eksploratori & Seleksi Finalis

Milestone **M04B** (`M04B_20261127_164911_DESKTOP-CQB09OU`) telah **SELESAI** dan berhenti sebelum M05 untuk menunggu tinjauan dan persetujuan peneliti.

---

## 1. Verifikasi M04A, Pemulihan 3 Kandidat & Status 32 Model

- **Verifikasi Bukti M04A (16-Poin):** **PASS** ([M04A_EVIDENCE_VERIFICATION.json](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04A_EVIDENCE_VERIFICATION.json)) — seluruh `20 / 20` kandidat `PASS` M04A (`61.200` prediksi) valid dan tidak dilatih ulang.
- **Track A Pemulihan (`3 / 3 PASS`, 1 percobaan masing-masing, `suspend_detected=False`):**
  - **`FM04` (`TabDPT`, `.venv-foundation` `cuda:0`, batas `7.200s`):** **`PASS`** dalam **`1.862,94 dtk`** (~31 menit) — `MAE = 23,90 µm`, `RMSE = 40,65 µm`, `CCC = 0,9591`.
  - **`SG02` (`ResNet-1D`, `.venv-signal-tf` CPU-only TF, batas `10.800s`):** **`PASS`** dalam **`5.082,38 dtk`** (~84,7 menit) — `MAE = 56,42 µm`, `RMSE = 78,84 µm`, `CCC = 0,8999`.
  - **`SG03` (`InceptionTime`, `n_regressors=1` single-member, CPU-only TF, batas `10.800s`):** **`PASS`** dalam **`5.890,92 dtk`** (~98,2 menit) — `MAE = 75,03 µm`, `RMSE = 108,22 µm`, `CCC = 0,8418`.
- **Status 32 Model Terdaftar ([M04B_MODEL_STATUS.csv](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_MODEL_STATUS.csv)):** **`23 / 23` kandidat screening `PASS`** (`70.380` baris prediksi validasi), `2` `BLOCKED_LICENSE` (`FM01`, `FM02`), `2` `REFERENCE_PENDING_IMPL` (`RF03`, `RF04`), `5` `DESIGN_REQUIRED` (`HY01–HY05`), dan **`0` Approved untuk M05 HPO**.

---

## 2. Leaderboard Terkonsolidasi & Bootstrap Eksploratori (`D-010C`, `D-010E`)

- **Peringkat Utama (MAE Raw, `n=3.060`, `35` klaster `Series + Image`, `B=10.000`, `seed=42`):**
  1. `ML01` Extra Trees: **`14,25 µm`** `[10,95; 18,32]` (`RMSE=28,94`, `CCC=0,9796`)
  2. `FM03` TabICLv2 (zero-shot): **`14,39 µm`** `[10,63; 19,08]` (`RMSE=29,17`, `CCC=0,9794`; ΔMAE vs `ML01`: `+0,14 [-0,48; +0,88]`)
  3. `ML02` Random Forest: **`14,56 µm`** `[11,17; 18,81]`
  4. `ML04` XGBoost: **`14,74 µm`** `[11,49; 18,81]`
  5. `ML06` CatBoost: **`14,98 µm`** `[11,50; 19,36]` (`RMSE=29,05`)
  6. `ML05` LightGBM: **`15,00 µm`** `[11,66; 19,19]`
  7. `ML03` HGB: **`15,24 µm`** `[11,85; 19,44]`
  8–13: `DL03` (`16,66`), `DL02` (`16,73`), `RF05` (`17,49`), `SG06` (`22,33`), `DL05` (`23,52`), `FM04` (`23,90`).
  14–23: `DL04` (`23,95`), `DL01` (`24,21`), `SG05` (`26,25`), `SG04` (`27,72`), `ML07` (`29,72`), `SG01` (`41,88`), `RF02` (`52,45`), `SG02` (`56,42`), `SG03` (`75,03`), `RF01` (`120,27`).
- **Pembanding Historis (Terpisah — Tidak Independen):** `DLMwidth` (`14,59 µm`, `[11,26; 18,84]`, `RMSE=27,14`, `CCC=0,9820`) dan `AEDwidth` (`33,21 µm`, `[27,57; 39,61]`).
- **Dokumen Lengkap:** [result_run_12_M04B.md](file:///c:/PROJECT/krkCMd_research_starter_v1/for_review/result_run_12_M04B.md), [M04B_SCIENTIFIC_SCREENING_CLOSURE_REPORT.md](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_SCIENTIFIC_SCREENING_CLOSURE_REPORT.md), [M04B_EXPLORATORY_STATISTICAL_ANALYSIS.md](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_EXPLORATORY_STATISTICAL_ANALYSIS.md), [M04B_PROPOSED_FINALIST_ROSTERS.md](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_PROPOSED_FINALIST_ROSTERS.md), dan [M05_PROPOSED_HPO_PLAN.md](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M05_PROPOSED_HPO_PLAN.md).

---

## 3. Verifikasi Integritas, Unit Test & Notebook

- **Integritas & Unit Test:** `ENVS_UNCHANGED=True` (8 `.venv*`), `FILES_UNCHANGED=True` (12 file terproteksi), `UNIT_TESTS_RC=0` (`44` unit tests `OK`, [M04B_UNIT_TEST_RESULTS.txt](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_UNIT_TEST_RESULTS.txt)), rekomputasi independen MAE/RMSE `max_diff=0.0`.
- **Notebook & Figur:** [02_M04B_screening_completion_analysis.ipynb](file:///c:/PROJECT/krkCMd_research_starter_v1/notebooks/02_M04B_screening_completion_analysis.ipynb) dibuat lengkap (23 bagian). Eksekusi otomatis `jupyter nbconvert` diblokir oleh kebijakan **Windows Application Control** pada `_zmq` ([M04B_NOTEBOOK_EXECUTION_LOG.txt](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_NOTEBOOK_EXECUTION_LOG.txt)), namun seluruh **8 figur publikasi** tetap berhasil dirender ke `figures/*.png`.
- **Review Package:** [M04B_review_package.zip](file:///c:/PROJECT/krkCMd_research_starter_v1/reports/runs/M04B_20261127_164911_DESKTOP-CQB09OU/M04B_review_package.zip) (`77` entri, **`4,12 MB`**, SHA-256 `681D439CF20BD5D71D7514421BE651583D3ACE3390009F1FBD2F36D5EB659500`, `ZIP_INTEGRITY=OK`).

---

### TINDAKAN MANUAL PENELITI

1. **Instalasi Software:** Tidak diperlukan. Seluruh 8 `.venv*` tidak berubah.
2. **Eksekusi Notebook Manual:** Diperlukan jika menginginkan `.ipynb` ter-eksekusi dan `.html` (karena `_zmq` diblokir Windows Application Control saat `nbconvert`):
   - **Notebook:** `c:\PROJECT\krkCMd_research_starter_v1\notebooks\02_M04B_screening_completion_analysis.ipynb`
   - **Kernel:** `krkcmd-research-newpc`
   - **Target HTML (jika diekspor):** `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M04B_20261127_164911_DESKTOP-CQB09OU\02_M04B_screening_completion_analysis.html`
3. **Sleep Windows:** AC Sleep & Hibernate sudah `0x00000000` (Never) dan tidak diubah oleh agen; tidak ada yang perlu dipulihkan.
4. **Checkpoint / Lisensi:** Tidak ada tindakan wajib kecuali ingin membuka `FM01`/`FM02` (`TABPFN_TOKEN`).
5. **Pemeriksaan Git Aman:** Tidak ada `git commit`/`git push` otomatis; 2 file sementara `.keras` di root (`1795681367142376600.keras`, `1795684965468312200.keras`) dibiarkan utuh dan dikecualikan dari ZIP.
6. **File untuk Diunggah ke ChatGPT:**
   1. `c:\PROJECT\krkCMd_research_starter_v1\for_review\result_run_12_M04B.md`
   2. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M04B_20261127_164911_DESKTOP-CQB09OU\M04B_review_package.zip` (`4,12 MB`, `77` file, SHA-256 `681D439CF20BD5D71D7514421BE651583D3ACE3390009F1FBD2F36D5EB659500`)

---

## Status Gerbang Penghentian (Section 24)

- **Governance (`D-009A–J` preserved, `D-010A–E` recorded, 32 IDs retained):** `PASS`
- **Track A Recovery (`FM04`, `SG02`, `SG03`, 1 attempt each, caps respected):** `PASS`
- **Track B/C Consolidation, Recomputation & Exploratory Bootstrap (`B=10.000`):** `PASS`
- **Track D Finalist Proposals & M05 HPO Planning:** `PASS`
- **Notebook Auto-Execution (`nbconvert` blocked by App Control on `_zmq`):** `BLOCKED` (figures rendered separately)
- **Unit Tests (`44/44`), Integrity & Review ZIP:** `PASS`
- **Test Eval / Protocol B / 5-Fold / LOSO / HPO / Robustness / HY01–05 / Ref Track / Git Commit:** `NOT_EXECUTED`

**Berhenti setelah M04B** — menunggu tinjauan dan persetujuan eksplisit peneliti sebelum M05.