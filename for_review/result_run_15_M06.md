# Laporan Hasil Run 15 — M06: Benchmark Robustness Komparatif, Inferensi Model Beku & Analisis Reliabilitas

- **Run ID:** `M06_20261130_182450_DESKTOP-CQB09OU`
- **Status Fase:** **PARTIAL (`13 / 15` model full-sweep `COMPLETE` di seluruh `16` perturbasi + `CLEAN` = `221` pasangan / `676.260` prediksi, `0` kondisi gagal; `DL02` & `RF05` `BLOCKED_ARTIFACT_MISSING`; `FM04` TabDPT `BLOCKED_CLEAN_PARITY`)**
- **Keputusan Disetujui:** `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I` (`docs/DECISIONS.md`).

---

## 1. Tata Kelola, Preflight Korektif M05C & Isolasi Data

1. **Snapshot Kode Sumber M05C & M06 (`M06_SOURCE_SNAPSHOT_INVENTORY.csv`):** Seluruh **`48` file Python** (`src/`, `scripts/`, `tests/`) disalin ke `source_snapshots/current_repo/` dan disertakan ke `M06_review_package.zip`. Keterbatasan historis M05C (tidak adanya snapshot Python di ZIP M05C) didokumentasikan eksplisit di `M06_M05C_SOURCE_PROVENANCE_REPORT.md`.
2. **Rekonsiliasi Fingerprint Konfigurasi (`M06_CONFIGURATION_FINGERPRINT_RECONCILIATION.csv`):** Seluruh **`16 / 16`** konfigurasi aktif M06 terverifikasi **`RECONCILED_EXACT_SEMANTIC_MATCH`** (`semantic_config_sha256` identik). Ke-6 perbedaan hash M05C (`ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL03`) terbukti murni berasal dari format dump JSON mentah (urutan key Optuna vs dump refit), bukan perubahan parameter ilmiah.
3. **Isolasi Data (`M06_DATA_ACCESS_AUDIT.json`):** Evaluasi hanya memakai validasi Protocol A (`3.060` baris, `510` grup gridline, `35` grup gambar; `770` baris zero-width, `2.290` baris positive-width). Konteks train (`12.216` baris untuk `FM03`/`FM04`; `9.772` inner-train M04A untuk `DL04`) terisolasi. Data test historis (`3.822` baris) tetap terkunci (`0` paparan).

---

## 2. Kesiapan Artifak & Gerbang Paritas Prediksi Bersih (`n=3.060`)

- **13 Model `READY` & `CLEAN PARITY PASS`:**
  - `ML01`, `ML02`, `ML04`, `ML05`, `ML06`, `DL03`, `SG06`, `RF01`, `RF02` (`max_abs_diff <= 3.81e-4 µm`, `mae_diff <= 9.7e-7 µm`), `FM03` TabICLv2 (`max_abs_diff=5.68e-14 µm`), serta pembanding M04A `DL04` TabR (`8.53e-14 µm`), `DL05` TabM (`6.77e-5 µm`), dan `SG04` LITETime (`5.68e-14 µm`).
- **3 Model Diblokir Sesuai Tata Kelola (Tanpa Retraining Otomatis):**
  - `DL02` FT-Transformer & `RF05` DLM Retrained: **`BLOCKED_ARTIFACT_MISSING`** — M05C hanya menyimpan metadata JSON (`496 B` & `341 B`), bukan bobot `.pt` `state_dict`.
  - `FM04` TabDPT: **`BLOCKED_CLEAN_PARITY`** — MAE agregat bersih mirip (`23,89` vs `23,90 µm`), namun deviasi per baris mencapai **`51,74 µm`** (`mean_abs_diff=4,75 µm`, `3.042/3.060` di luar toleransi `0,01 µm`) akibat non-determinisme GPU/retrieval; dihentikan sebelum sweep korup sesuai Bagian 10.

---

## 3. Registri Perturbasi & Leaderboard Full-Sweep (`13` Model × `16` Kondisi)

Seluruh `16` kondisi perturbasi M03 (`P01`–`P16`, `9` keluarga, `seed=42`, `[0, 255]`, panjang `501`) dibangkitkan terpusat dan terverifikasi deterministik (`max_diff=0,0`).

| Peringkat | ID | Model | Sumber | Clean MAE (µm) | Mean Corrupted MAE (µm) | Worst MAE (µm) | Kondisi Terburuk | Mean ΔMAE (µm) | Rel Deg (%) |
|---:|---|---|---|---:|---:|---:|---|---:|---:|
| 1 | `DL04` | TabR | M04A | 23,95 | **36,92** | 112,38 | `P10_contrast_06` | +12,97 | **+54,16%** |
| 2 | `ML05` | LightGBM | M05C | 14,64 | **39,46** | 141,62 | `P10_contrast_06` | +24,82 | +169,52% |
| 3 | `ML02` | Random Forest | M05C | 14,50 | **39,52** | 136,92 | `P10_contrast_06` | +25,02 | +172,51% |
| 4 | `ML04` | XGBoost | M05C | 14,74 | **39,74** | 140,41 | `P10_contrast_06` | +25,00 | +169,59% |
| 5 | `ML01` | Extra Trees | M05C | 14,41 | **39,75** | 136,16 | `P10_contrast_06` | +25,34 | +175,79% |
| 6 | `DL05` | TabM | M04A | 23,52 | **40,32** | 117,26 | `P10_contrast_06` | +16,80 | +71,42% |
| 7 | `ML06` | CatBoost | M05C | 15,10 | **41,29** | 136,46 | `P10_contrast_06` | +26,19 | +173,50% |
| 8 | `FM03` | TabICLv2 | M05C | 14,37 | **41,80** | 130,97 | `P10_contrast_06` | +27,43 | +190,87% |
| 9 | `DL03` | RealMLP | M05C | 15,97 | **41,85** | 140,66 | `P10_contrast_06` | +25,88 | +162,03% |
| 10 | `SG04` | LITETime | M04A | 27,72 | **55,05** | 103,44 | `P10_contrast_06` | +27,32 | +98,57% |
| 11 | `SG06` | MultiROCKET-HYDRA | M05C | 22,33 | **56,00** | 180,15 | `P06_gnoise_10` | +33,66 | +150,72% |
| 12 | `RF02` | Linear Regression | M05C | 52,45 | **70,84** | 190,60 | `P14_impulse_002` | +18,39 | +35,06% |
| 13 | `RF01` | Dummy Mean | M05C | 120,27 | **120,27** | 120,27 | `P01_bright_m20` | 0,00 | 0,00% |

**Pembanding Historis Clean-Only (`HISTORICAL_CLEAN_REFERENCE`):** `DLMwidth` (`MAE=14,5927 µm`, `RMSE=27,1390 µm`, `CCC=0,9820`) dan `AEDwidth` (`MAE=33,2130 µm`, `RMSE=52,1886 µm`, `CCC=0,9288`) — tidak diekstrapolasi ke kondisi korup.

---

## 4. Verifikasi Kualitas, Integritas & Paket Review

- **Rekomputasi Metrik Independen (`M06_METRIC_RECOMPUTATION.json`):** **PASS** (`221` pasangan / `676.260` baris; `max_mae_recomp_diff = 0.0`, `max_rmse_recomp_diff = 0.0`).
- **Unit Tests (`M06_UNIT_TEST_RESULTS.txt`):** **`54 / 54` PASS** (`OK` dalam `3,920 dtk`).
- **Integritas Before/After (`M06_BEFORE_AFTER_INTEGRITY.json`):** `all_environments_unchanged = true` (`9` `.venv*`), `all_protected_files_unchanged = true`.
- **Notebook & HTML:** `04_M06_comparative_robustness_analysis.ipynb` berhasil dieksekusi (`nbconvert --execute` exit `0`) dan diekspor ke HTML.
- **Paket Review (`M06_review_package.zip`):** `6,017 MB` (`6.309.372` byte), `359` entri (termasuk `48` file Python sumber/test), SHA-256: `86e3c10668d0e4bf727b8f056912cc0212c1ac0a8b2bd1ef5bb4bd758d02692a`.
- **Paket Bukti Prediksi (`M06_prediction_evidence.zip`):** `68,318 MB` (`71.636.672` byte), `16` entri, SHA-256: `7a50a7bbe1d94f7ad249da8958cf71afc87a3da85431158016996b2b111b5053`.

---

### TINDAKAN MANUAL PENELITI

1. **Instalasi Software Tambahan:** Tidak diperlukan (semua 9 `.venv*` tetap utuh tanpa perubahan).
2. **Pemulihan Artifak / Refit Model:** `DL02` dan `RF05` diblokir (`BLOCKED_ARTIFACT_MISSING` karena M05C hanya menyimpan JSON metadata), dan `FM04` TabDPT diblokir (`BLOCKED_CLEAN_PARITY` dengan drift bersih `51,74 µm`). Peneliti perlu memutuskan pada `M07_RESEARCHER_APPROVAL_REQUIRED.md` apakah ingin menyetujui refit pemulihan eksak `DL02`/`RF05` atau langsung melanjutkan ke **M07 Enhancement (`HY01–HY05`, SNV, augmentasi train-only)**.
3. **Persetujuan Subset TabDPT (`FM04`):** Jika `FM04` ingin dievaluasi ulang secara statistik multi-seed, diperlukan persetujuan eksplisit peneliti.
4. **Eksekusi Notebook Manual:** Opsional — `04_M06_comparative_robustness_analysis.ipynb` sudah dieksekusi otomatis (`exit 0`) di `reports/runs/M06_20261130_182450_DESKTOP-CQB09OU/notebook/04_M06_comparative_robustness_analysis.executed.ipynb` (kernel `krkcmd-research-newpc`).
5. **Pengaturan Power Windows, Lisensi & Git:** Tidak ada perubahan sleep/kebijakan Windows; `FM01`/`FM02` tetap `BLOCKED_LICENSE`; tidak ada `git commit`/`git push` otomatis (`git status` bersih dari data mentah/artifak berat).
6. **File untuk Diunggah ke ChatGPT:**
   1. `c:\PROJECT\krkCMd_research_starter_v1\for_review\result_run_15_M06.md`
   2. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06_20261130_182450_DESKTOP-CQB09OU\M06_review_package.zip`
   3. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06_20261130_182450_DESKTOP-CQB09OU\M06_prediction_evidence.zip`
   4. `c:\PROJECT\krkCMd_research_starter_v1\notebooks\04_M06_comparative_robustness_analysis.ipynb`
   5. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M06_20261130_182450_DESKTOP-CQB09OU\notebook\04_M06_comparative_robustness_analysis.html`
