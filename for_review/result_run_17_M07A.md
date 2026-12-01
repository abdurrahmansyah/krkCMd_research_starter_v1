# Laporan Hasil Run 17 — M07A: Benchmark Preprocessing Profil Kecerahan Terkontrol & Invariansi

- **Run ID:** `M07A_20261201_092725_DESKTOP-CQB09OU`
- **Status Fase:** **COMPLETE (`24 / 24` varian model-representasi; `72 / 72` prosedur fitting inner-fold terverifikasi persistensi & reload; `1.224 / 1.224` evaluasi fold-kondisi = `4.984.128` baris OOF; `0` kegagalan; `0` paparan data validasi/test)**
- **Keputusan Disetujui:** `D-009A–J`, `D-010A–E`, `D-011A–J`, `D-012A–F`, `D-013A–I`, `D-014A–H`, `D-015A–J` (`docs/DECISIONS.md`).

---

## 1. Penutupan Korektif M06B & Tata Kelola (`D-015A`–`D-015D`)

1. **Penerimaan Penutupan Parsial M06/M06B:** `13` model full-sweep lengkap (`221` pasangan / `676.260` prediksi) diterima; `DL02`, `RF05`, dan `FM04` ditangguhkan (`M07A_DEFERRED_RECOVERY_STATUS.csv`); tidak ada `M06C`.
2. **Deviasi Prosedur Pemulihan (`M07A_M06B_PROTOCOL_DEVIATION_RECORD.md`):** Tercatat resmi sebagai `RECOVERY_PROCEDURE_MEMBERSHIP_MISMATCH`: M05C memakai `10.212` train / `2.004` ES, sedangkan M06B memakai `8.160` train / `4.056` ES sebelum refit `12.216`.
3. **Pemulihan Sumber Hilang (`M07A_HISTORICAL_SOURCE_PROVENANCE.csv`):** `src/evaluation/m06b_neural_recovery.py` ditemukan, di-snapshot, dan disertakan ke `M07A_review_package.zip` (`64` file `.py` terverifikasi).

---

## 2. Desain Terkontrol, Gerbang Sintetis & Isolasi Inner CV (`D-015E`–`D-015H`)

- **Model (Hyperparameter M05C Beku, `seed=42`):** `ML01` Extra Trees (`.venv`), `ML05` LightGBM (`.venv-boost`), `ML06` CatBoost (`.venv-boost`), `DL03` RealMLP (`REALMLP_FULL_INNER_TRAIN_FIXED_EPOCHS`, `n_epochs=140`, `.venv-deep`).
- **Representasi (`RP00`–`RP05`):** `RP00_raw_v1` (501), `RP01_mean_center_v1` (501), `RP02_snv_v1` (501, `ddof=0`, `eps=1e-8`), `RP03_derivative_v1` (501, `edge_order=1`), `RP04_gaussian_derivative_v1` (501, `sigma=1.0`, `mode='nearest'`), `RP05_raw_snv_concat_v1` (1.002).
- **Gerbang Sintetis:** Uji invariansi matematis **PASS**; uji kompatibilitas + persistensi/reload pada **`24 / 24`** kombinasi **PASS**.
- **Inner CV (`M07A_INNER_CV_MEMBERSHIP_AUDIT.csv`):** `12.216` baris train Protocol A (`3.167` zero-width / `9.049` positive-width), `3` fold `Series+Image` tanpa overlap grup, `0` paparan validasi (`3.060`) dan test (`3.822`). Seluruh `51` matriks kondisi bersama (`3` fold × [`CLEAN` + `P01`–`P16`]) dibangkitkan terpusat sebelum preprocessing (`clean -> corruption -> representation -> estimator`).

---

## 3. Hasil Utama Pooled OOF (`n=12.216`, `4.984.128` Baris)

### Global Pareto Frontier (`5` Varian Non-Dominated dari `24`)

| Varian | Clean OOF MAE (µm) | Mean Corrupted MAE (µm) | Worst MAE (µm) | Kondisi Terburuk |
|---|---:|---:|---:|---|
| `DL03__RP02` (RealMLP + SNV) | 23,74 | **25,95** | 36,10 | `P08_bright_m40` |
| `DL03__RP01` (RealMLP + MeanCenter) | 23,61 | **28,41** | 49,27 | `P10_contrast_06` |
| `DL03__RP04` (RealMLP + GaussDeriv) | 18,81 | **36,73** | 104,22 | `P10_contrast_06` |
| `ML05__RP00` (LightGBM + Raw) | 14,87 | **38,85** | 136,40 | `P10_contrast_06` |
| `ML01__RP00` (Extra Trees + Raw) | **14,68** | 38,97 | 132,34 | `P10_contrast_06` |

### Ringkasan Efek Representasi vs `RP00` Terpadan (`M07A_MATCHED_RAW_BASELINE_COMPARISON.csv`)

- **`RP02` (SNV):** Menurunkan Mean Corrupted MAE sebesar **`29,16%–36,67%`** dan Worst MAE sebesar **`~100 µm`** pada semua 4 model (`DL03__RP02`: `40,99 -> 25,95 µm`, `ML01__RP02`: `38,97 -> 26,01 µm`, `ML05__RP02`: `38,85 -> 26,72 µm`, `ML06__RP02`: `40,41 -> 28,62 µm`), namun dengan trade-off akurasi bersih `+7,30` s.d. `+11,86 µm` (`IMPROVES_ROBUSTNESS_WITH_CLEAN_TRADEOFF`).
- **`RP01` (Mean Centering):** Menurunkan Mean Corrupted MAE `22,23%–30,68%` (trade-off bersih `+7,18` s.d. `+11,84 µm`), namun masih rentan terhadap `P10_contrast_06`.
- **`RP03` & `RP04` (Turunan Spasial):** Memperburuk kedua objektif pada model pohon (`ML01`, `ML05`, `ML06`), sedangkan pada `DL03` `RP04` menurunkan Mean Corrupted MAE `-10,40%` (`18,81 µm` bersih).
- **`RP05` (Raw + SNV, `1.002` fitur):** Menjaga Clean MAE (`15,27–16,45 µm`), namun tanpa augmentasi training estimator tetap bertumpu pada blok raw sehingga perbaikan korupsinya kecil (`-4,51%` pada `DL03`, `-0,96%` pada `ML06`).

---

## 4. Verifikasi Kualitas, Integritas & Paket Review

- **Rekomputasi NumPy Independen (`M07A_METRIC_RECOMPUTATION.json`):** **PASS** (`4.984.128` baris; `max_mae_diff = 2,84e-14`, `max_rmse_diff = 1,42e-14`; `3.167` zero-width / `9.049` positive-width).
- **Unit Tests (`M07A_UNIT_TEST_RESULTS.txt`):** **`60 / 60` PASS** (`OK` dalam `6,380 dtk`).
- **Integritas Before/After (`M07A_BEFORE_AFTER_INTEGRITY.json`):** `all_environments_unchanged = true` (`9` `.venv*`), `all_protected_files_unchanged = true` (`22` berkas).
- **Notebook & HTML:** `06_M07A_controlled_preprocessing_analysis.ipynb` dieksekusi (`exit 0`) dan diekspor ke HTML.

---

### TINDAKAN MANUAL PENELITI

1. **Instalasi Software Tambahan:** Tidak diperlukan (semua 9 `.venv*` tetap utuh).
2. **Persetujuan Konvensi & Komputasi:** Seluruh 24 kombinasi & 72 prosedur fitting lulus gerbang sintetis, tersimpan lokal (`72 / 72` `.pkl`), lulus uji reload (`72 / 72`), dan selesai tanpa varian terblokir.
3. **Isolasi Data:** Validasi historis (`3.060` baris) dan test historis (`3.822` baris) tetap terisolasi (`0` paparan).
4. **Persetujuan Langkah Berikutnya (`M07B_RESEARCHER_APPROVAL_REQUIRED.md`):** Peneliti perlu meninjau hasil M07A (khususnya trade-off bersih vs korup pada `RP02` dan kegagalan `RP05` tanpa augmentasi) untuk menyetujui rancangan **M07B (augmentasi train-only pada `RP05`/`RP02`)** dan/atau `HY01–HY05`.
5. **Eksekusi Notebook Manual:** Opsional — `06_M07A_controlled_preprocessing_analysis.ipynb` sudah dieksekusi otomatis (`exit 0`, kernel `krkcmd-research-newpc`).
   - Notebook sumber: `c:\PROJECT\krkCMd_research_starter_v1\notebooks\06_M07A_controlled_preprocessing_analysis.ipynb`
   - Notebook tereksekusi: `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\notebook\06_M07A_controlled_preprocessing_analysis.executed.ipynb`
   - Ekspor HTML: `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\notebook\06_M07A_controlled_preprocessing_analysis.html`
6. **Pengaturan Power, Lisensi & Git:** Tidak ada perubahan power Windows; `FM01`/`FM02` tetap `BLOCKED_LICENSE`; tidak ada `git commit`/`git push` otomatis.
7. **File untuk Diunggah ke ChatGPT** *(arsip M06/M06B terdahulu tidak perlu diunggah ulang)*:
   1. `c:\PROJECT\krkCMd_research_starter_v1\for_review\result_run_17_M07A.md`
   2. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\M07A_review_package.zip` — `4,083 MB` (`4.281.472` byte), `231` entri (`64` file `.py`, termasuk `m06b_neural_recovery.py`), SHA-256: `81be43313f9711e96fd3a40abb95c3b46ed44ef16af571ddb38139ceaaf92fc0`
   3. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\M07A_prediction_evidence_ML01.zip` — `17,823 MB` (`18.689.186` byte), `4` entri (`1.246.032` baris OOF), SHA-256: `c883a6ed679e321cf7d53bd749818af6624dbbf403dd451cdf29dcb349aaa89e`
   4. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\M07A_prediction_evidence_ML05.zip` — `19,396 MB` (`20.338.703` byte), `4` entri (`1.246.032` baris OOF), SHA-256: `ba36b0dbe19b0f0b513fa29619992606965ac09223ac22baea47ecedf90b0c9f`
   5. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\M07A_prediction_evidence_ML06.zip` — `19,369 MB` (`20.310.142` byte), `4` entri (`1.246.032` baris OOF), SHA-256: `cc6e3c641492c7a27422381ef32e58ea4a6496e8b62f4d7180e8045235292407`
   6. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\M07A_prediction_evidence_DL03.zip` — `16,063 MB` (`16.843.224` byte), `4` entri (`1.246.032` baris OOF), SHA-256: `2d1430cb6899db44063d55b8f9ca3866b55036ffd1eea6474a8cfedda7de1ac5`
   7. `c:\PROJECT\krkCMd_research_starter_v1\notebooks\06_M07A_controlled_preprocessing_analysis.ipynb`
   8. `c:\PROJECT\krkCMd_research_starter_v1\reports\runs\M07A_20261201_092725_DESKTOP-CQB09OU\notebook\06_M07A_controlled_preprocessing_analysis.html`
