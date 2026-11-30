# Laporan Hasil Run 14 — M05C: Penyelesaian Optimasi Hyperparameter, Pemulihan Numerik & Penutupan Ilmiah M05

- **Run ID:** `M05C_20261130_113526_DESKTOP-CQB09OU` (Lanjutan dari `M05_20261127_212657_DESKTOP-CQB09OU`)
- **Status Fase:** **PASS / COMPLETE (`95 / 95` slot HPO terakuntansi; `84` trial TPE baru `COMPLETE`; `RF05` fold 2 pulih `PASS`; Freeze, Refit Akhir & Validasi Post-HPO `12 / 12 PASS`)**
- **Keputusan Disetujui:** `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F` (`docs/DECISIONS.md`).

---

## 1. Rekonsiliasi Run 13, Provisioning Optuna & Pemulihan `RF05`

1. **Verifikasi Bukti M05 (`M05C_HISTORICAL_EVIDENCE_VERIFICATION.json`):** `11` trial HPO selesai + `2` jangkar selesai (`158.808` baris OOF) terverifikasi utuh (`max_diff=0.0`).
2. **Rekonsiliasi 8 Kegagalan Awal (`D-012B`):** Seluruh `8` kegagalan `KeyError` di `load_inner_fold_arrays` terbukti terjadi sebelum preprocessing/fitting (`PRE_FIT_TECHNICAL_FAILURE_EXEMPT`), menyisakan tepat **`84` trial TPE tambahan** (`M05C_TECHNICAL_FAILURE_RECONCILIATION.csv`). Waktu eksekusinya tetap dibebankan ke anggaran (`2.407,67 dtk`).
3. **Provisioning `.venv-hpo` (`D-012A`):** Environment terisolasi `.venv-hpo` berhasil dibuat dengan **`optuna==5.1.0`** dan `PyYAML==6.0.4` (`pip check` bersih; 8 `.venv*` lama tidak berubah). Smoke test sintetis (`TPESampler(seed=42, n_startup_trials=3)`, `NopPruner`, SQLite) dan import `8` baseline `scientific_v1` lulus 100%.
4. **Pemulihan `RF05` Fold 2 (`D-012C`):** Percobaan terkontrol tunggal pada `RF05` fold 2 **PASS** tanpa mengubah optimizer (`SGD(lr=1e-3, momentum=0.9)`), `pi2mi=3.96875`, maupun seed, menghasilkan OOF 3-fold lengkap (`12.216` baris: `MAE=32,58 µm`, `RMSE=50,81 µm`, `CCC=0,9412`).

---

## 2. Eksekusi Optuna TPE & Anggaran Kumulatif

- **Trial Baru Dijalankan:** **`84 / 84`** slot terpakai (`81` dieksekusi penuh 3-fold + `3` duplikat konfigurasi identik dilewati & memakai ulang nilai OOF; **`0` trial gagal**!).
- **Anggaran HPO Kumulatif (`M05C_CUMULATIVE_BUDGET_SUMMARY.csv`):**
  - Run 13: `2.407,67 dtk` + Run 14: `15.450,50 dtk` = **`17.858,17 dtk`** dari **`43.200,0 dtk`** (**`41,34%`**; sisa **`25.341,83 dtk`**).
- **Perbandingan Inner CV (`scientific_v1` vs Terpilih, `n=12.216` OOF):**
  - `ML05` LightGBM: `15,5040 -> 14,8746 µm` (`+4,06%`)
  - `DL03` RealMLP: `17,0795 -> 16,4330 µm` (`+3,79%`)
  - `ML06` CatBoost: `15,4785 -> 15,1429 µm` (`+2,17%`)
  - `ML04` XGBoost: `15,0640 -> 14,8443 µm` (`+1,46%`)
  - `ML02` Random Forest: `14,7406 -> 14,6124 µm` (`+0,87%`)
  - `FM03` TabICLv2 (`n_estimators=16`): `14,7566 -> 14,7029 µm` (`+0,36%`)
  - `ML01` Extra Trees: `14,6950 -> 14,6841 µm` (`+0,07%`)
  - `DL02` FT-Transformer & `SG06` MultiROCKET-HYDRA: `BASELINE_SELECTED` (`16,5251` & `22,7491 µm`).

---

## 3. Leaderboard Validasi Post-HPO (`n=3.060` Protocol A, `12 / 12 PASS`)

| Peringkat | Model | Status Seleksi | Post-HPO Raw MAE (µm) | Clipped MAE (µm) | Raw RMSE (µm) | Lin's CCC | M04B MAE (µm) | Δ vs M04B (µm) |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `FM03` TabICLv2 (`n_est=16`) | `TUNED_SELECTED` | **14,37** | 14,36 | 29,11 | 0,9795 | 14,39 | `-0,02` |
| 2 | `ML01` Extra Trees | `TUNED_SELECTED` | **14,41** | 14,41 | 29,82 | 0,9784 | 14,25 | `+0,16` |
| 3 | `ML02` Random Forest | `TUNED_SELECTED` | **14,50** | 14,50 | 29,91 | 0,9782 | 14,56 | `-0,06` |
| 4 | `ML05` LightGBM | `TUNED_SELECTED` | **14,64** | 14,59 | 29,40 | 0,9790 | 15,00 | `-0,36` |
| 5 | `ML04` XGBoost | `TUNED_SELECTED` | **14,74** | 14,70 | 30,46 | 0,9774 | 14,74 | `-0,00` |
| 6 | `ML06` CatBoost | `TUNED_SELECTED` | **15,10** | 15,02 | 29,46 | 0,9789 | 14,98 | `+0,11` |
| 7 | `DL03` RealMLP | `TUNED_SELECTED` | **15,97** | 15,97 | 31,45 | 0,9761 | 16,66 | `-0,69` |
| 8 | `DL02` FT-Transformer | `BASELINE_SELECTED` | **18,32** | 18,32 | 33,83 | 0,9716 | 16,73 | `+1,59` (`D-011C`) |
| 9 | `SG06` MultiROCKET-HYDRA | `BASELINE_SELECTED` | **22,33** | 20,61 | 33,46 | 0,9730 | 22,33 | `0,00` |
| 10 | `RF05` DLM retrained | `FIXED_ANCHOR` | **23,87** | 23,85 | 39,18 | 0,9622 | 17,49 | `+6,37` (`D-011C`) |
| 11 | `RF02` Linear Regression | `FIXED_ANCHOR` | **52,45** | 46,02 | 70,37 | 0,8722 | 52,45 | `0,00` |
| 12 | `RF01` Dummy Mean | `FIXED_ANCHOR` | **120,27** | 120,27 | 145,79 | ~0,0000 | 120,27 | `0,00` |

**Pembanding Historis (Terpisah):** `DLMwidth` (`MAE=14,59 µm`, `RMSE=27,14 µm`, `CCC=0,9820`) dan `AEDwidth` (`MAE=33,21 µm`, `RMSE=52,19 µm`, `CCC=0,9288`).

---

## 4. Verifikasi Teknis, Integritas & Paket Review

- **Unit Tests (`M05C_UNIT_TEST_RESULTS.txt`):** `50 / 50` lulus (`OK` dalam `4,036 dtk`).
- **Integritas Before/After (`M05C_BEFORE_AFTER_INTEGRITY.json`):** `all_environments_unchanged=true` (8 `.venv*` lama tidak berubah) dan `all_protected_files_unchanged=true` (13 berkas inti/data/split/manuskrip tidak berubah).
- **Notebook & Laporan:** `03_M05C_hyperparameter_optimization_analysis.ipynb` berhasil dieksekusi (`nbconvert --execute` exit `0`) beserta ekspor HTML statis (`03_M05C_hyperparameter_optimization_analysis_static.html`).
- **Paket Review (`M05C_review_package.zip`):** `64,265 MB` (`67.387.210` byte), `985` entri (terverifikasi `testzip()` + SHA-256 tiap entri), SHA-256: `65aa52fff2085bb7fdee207a731a0023c6969342e75d4169dc3a3e41455c7314`.

---

### TINDAKAN MANUAL PENELITI

1. **Pembuatan `.venv-hpo`:** Sudah berhasil dibuat dan divalidasi (`optuna==5.1.0`, `PyYAML==6.0.4`); **tidak diperlukan instalasi software tambahan**.
2. **Persetujuan Ilmiah Lanjutan:** Peneliti perlu meninjau `M06_PROPOSED_MODEL_ROSTER.md` dan `M06_RESEARCHER_APPROVAL_REQUIRED.md` untuk menyetujui eksekusi **Protocol B / C** dan/atau **M06 Robustness** (atau Reference Track `RF03`/`RF04`).
3. **Eksekusi Notebook Manual:** Opsional — `03_M05C_hyperparameter_optimization_analysis.ipynb` sudah ter-eksekusi otomatis (`03_M05C_hyperparameter_optimization_analysis.executed.ipynb`), namun peneliti dapat membukanya ulang di Jupyter dengan kernel `krkcmd-research-newpc`.
4. **Pengaturan Sleep Windows, Lisensi & Git:** Tidak ada perubahan sleep Windows; tidak ada aksi lisensi wajib; tidak ada `git commit` / `git push` otomatis.
5. **File untuk Diunggah ke ChatGPT:**
   1. `c:\PROJECT\krkCMd_research_starter_v1\for_review\result_run_14_M05C.md`
   2. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M05C_20261130_113526_DESKTOP-CQB09OU\M05C_review_package.zip`
