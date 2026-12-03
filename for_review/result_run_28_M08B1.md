# Laporan Hasil Run 28 (`M08B1`) — Evaluasi Sensitivitas Berkelompok Lima-Lipat Terbekukan, Penutupan Reproduksibilitas Eksekutabel, dan Analisis Ilmiah Protocol B Terpadan

- **Run ID:** `M08B1_20261203_163201_DESKTOP-CQB09OU`
- **Klasifikasi Status Akhir (Bagian 125):**
  - **Infrastruktur Korektif:** `COMPLETE`
  - **Cakupan Numerik Ilmiah:** `PARTIAL` (`10/12` pipeline lengkap 5-lipat, `1/12` parsial `4/5` fold, `1/12` gagal `0/5` fold)
  - **Penerimaan Prosedur:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
  - **Status Keseluruhan Run 28:** `PARTIAL_SCIENTIFIC_COVERAGE`
- **Tata Kelola:** `D-026A`–`D-026L` verbatim (`docs/DECISIONS.md`), `EXP-025` (`docs/EXPERIMENT_LOG.md`)

---

## A. Ringkasan Eksekutif

- **Slot Terotorisasi / Dicoba / Diterima:** `60` slot terotorisasi (`12` pipeline × `5` fold), `60` dicoba, **`54/60` `FINALIZATION_VERIFIED`** (`10/12` pipeline lengkap `3,246,660` baris + `FM03` `4/5` fold `259,488` baris = **`3,506,148` baris prediksi diterima**, `918` evaluasi kondisi-fold).
- **Slot Ditolak / Gagal (Tanpa Retry):** `5` slot `HY03_SINGLE_RAW__RP00__AU04_UM01__F0..F4` (`FAILED_FITTING_OR_CONTEXT` akibat `TypeError: load_hy03_v11_artifact() missing 1 required positional argument: 'variant_id'` pada `scripts/m08b1_fit_worker.py`) dan `1` slot `FM03__RP00__AU00__F0` (`FAILED_G08`: `A1_vs_A2` & `A1_vs_B1` max diff `0.1241 µm > 0.10 µm`).
- **Konsumsi Anggaran Waktu Kumulatif:** **`20,053.23 s`** dari batas kumulatif `57,600.0 s` (`0` retry otomatis, `0` pelanggaran batas waktu).

## B. Penutupan Formal Milestone Sebelumnya

- **Penerimaan Run 27 (`D-026A`, `D-026B`):** Run 27 (`M08AFR_20261202_150110_DESKTOP-CQB09OU`) ditutup resmi sebagai `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`4` slot pulih, `68` evaluasi kondisi, `430,848` prediksi baru, `22/22` definisi lengkap, `7,142,652` baris prediksi terintegrasi), dengan status asli `COMPLETE_FULL_APPROVED_PROTOCOL_B_CLOSURE` tetap dipertahankan.
- **Erratum Pemetaan `D-025` (`D-026D`):** `M08B1_D025_AUTHORIZATION_MAPPING_ERRATUM.md` & `M08B1_D025_EXACT_AUTHORIZATION_SNAPSHOT.md` ditambahkan secara *append-only* tanpa mengubah entri historis `docs/DECISIONS.md`.
- **Koreksi `FM-D06` (`D-026D`):** `M08B1_RUN26_FMD06_INTERPRETATION_ERRATUM.md` mengoreksi kegagalan `FM-D06` sebagai `GPU_VRAM_BUDGET_EXCEEDED` (`~22,678.0 MiB` vs `19,545.8 MiB` batas watchdog) pada diagnostik sintetis AMP-disabled yang memang diotorisasi pada Run 26.
- **Keterbatasan Historis Run 27:** Seluruh `9` keterbatasan tinjauan independen Run 27 dicatat dalam `M08B1_HISTORICAL_LIMITATIONS_REGISTER.csv`.

## C. Infrastruktur Pengendali Korektif & Eksekutabel

- **Cakupan Sumber:** Sumber Run 27 dikumpulkan *read-only* ke `source_snapshots/run27_recovered/`. Sumber Run 28 dibekukan sebelum eksekusi dalam `M08B1_PREEXECUTION_SOURCE_MANIFEST.json`.
- **Pengendali & Ledger 12-State:** `src/evaluation/m08b1_ledger.py` (`m08b1_scientific_budget.sqlite`), `src/evaluation/m08b1_gates.py` (crosswalk `G01–G16` & token kriptografis `G08` dengan `token_sha256`), `scripts/m08b1_fit_worker.py`, `scripts/m08b1_fm03_worker.py`, `scripts/m08b1_scoring_worker.py`, dan `scripts/run_m08b1_controller.py`.
- **Uji Integrasi Fixture:** `tests/test_m08b1_controller_integration.py` lulus **`5/5`** (`Ran 5 tests in 1.064s — OK`) menghasilkan `M08B1_CORRECTIVE_SCIENTIFIC_START_GATE.json`.
- **Transaksi Imutabel:** Setiap slot yang diterima menulis `gate_precommit.json`, `acceptance_transaction_record.json`, `gate_postcommit_verification.json`, `publication_verification.json`, dan `complete_attempt_accounting.json` secara eksklusif.

## D. Desain Ilmiah Lima-Lipat

- **Manifes Tetap:** `protocol_b_series_image_5fold.csv` pada `19,098` observasi (`36` grup `Series + Image`, `4,900` zero-width, `14,198` positive-width), held-out per fold `3,834 / 3,828 / 3,816 / 3,786 / 3,834`, fitting `15,264 / 15,270 / 15,282 / 15,312 / 15,264`, nol tumpang tindih baris maupun grup gambar.
- **Roster 12 Pipeline Terotorisasi:** `E01/B01 ML01__RP00__AU00`, `B02 ML02__RP00__AU00`, `E03 ML01__RP05__AU03`, `E04 ML01__RP05__AU01`, `E06 HY03_SINGLE_RAW__RP00__AU04_UM01`, `E05 ML01__RP05__AU02`, `E07 ML01__RP05__AU04`, `E08 ML05__RP05__AU04`, `E10 ML01__RP02__AU04`, `E09 DL03__RP05__AU03`, `B09 FM03__RP00__AU00`, `B11 SG06__RP00__AU00`.

## E. Augmentasi Pelatihan Lima-Lipat

- Dihasilkan dan diverifikasi secara independen **20 matriks fold-policy** (`5` fold × `AU01–AU04`) khusus data fitting (*training-only*) menggunakan `PCG64`, `BASE_SEED=42`, `NAMESPACE=80028` (`src/features/m08b1_augmentation.py`), menghasilkan `305,568` salinan teraugmentasi baru (`611,136` baris total terverifikasi, target `MANwidth` identik tanpa kontaminasi held-out).

## F. Penggunaan Ulang Evaluasi Kanonik

- Seluruh `51` matriks evaluasi 3-lipat historis diverifikasi terhadap `krkCMd_table.csv` (`SHA-256` cocok), lalu direpartisi berdasarkan `source_row_id` ke **85 matriks evaluasi 5-lipat bebas label** (`5` fold × `17` kondisi = `324,666` baris/pipeline) dengan **100% kesamaan baris eksak** (`M08B1_EVALUATION_REPARTITION_VERIFICATION.json`), tanpa regenerasi korupsinya.

## G. Kesiapan Numerik Spesifik Model (`G08`)

- `ML01`, `ML02`, `ML05` (`<= 1e-6 µm`), `DL03` (`<= 1e-4 µm`), dan `SG06` (`<= 1e-4 µm`, `3` panggilan probe termasuk pengulangan objek reloaded) semuanya lulus `G08` pada `5/5` fold.
- `FM03`: `F1–F4` lulus `G08` (`<= 0.10 µm` untuk `A1/A2/B1/B2`, Context B tetap hidup hingga akhir inferensi), sedangkan **`FM03__RP00__AU00__F0` gagal `G08`** (`A1_vs_A2` & `A1_vs_B1` max diff `0.1241 µm > 0.10 µm`, sedangkan `B1_vs_B2` & `A2_vs_B2` `0.0 µm`) sehingga diblokir sebelum inferensi tanpa Context C.
- `HY03_SINGLE_RAW__RP00__AU04_UM01`: gagal pada tahap `FITTING_OR_CONTEXT_CONSTRUCTION` (`5/5` fold) akibat argumen `variant_id` yang hilang saat memanggil `load_hy03_v11_artifact`.

## H. Hasil Ilmiah Lima-Lipat (`10/12` Pipeline Lengkap)

| Role | Pipeline ID | RAW CLEAN MAE (µm) | RAW CLEAN CCC | RAW Mean Corrupted MAE (µm) | Worst Condition (µm) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `E01/B01` | `ML01__RP00__AU00` | `14.8346` | `0.9739` | `39.1309` | `130.5694` (`P10_contrast_06`) |
| `B02` | `ML02__RP00__AU00` | `14.8640` | `0.9736` | `38.6476` | `131.3804` (`P10_contrast_06`) |
| `E03` | `ML01__RP05__AU03` | `15.1065` | `0.9747` | `37.7985` | `129.6414` (`P10_contrast_06`) |
| `E09` | `DL03__RP05__AU03` | `15.7992` | `0.9709` | `38.8052` | `137.5803` (`P10_contrast_06`) |
| `E04` | `ML01__RP05__AU01` | `17.8870` | `0.9691` | `26.4515` | `95.0662` (`P10_contrast_06`) |
| `E05` | `ML01__RP05__AU02` | `19.1468` | `0.9652` | `23.9012` | `33.9118` (`P08_bright_m40`) |
| `E07` | `ML01__RP05__AU04` | `20.3337` | `0.9609` | `23.9150` | `30.8152` (`P08_bright_m40`) |
| `E08` | `ML05__RP05__AU04` | `20.4790` | `0.9610` | `23.9528` | `30.7036` (`P08_bright_m40`) |
| `B11` | `SG06__RP00__AU00` | `23.9095` | `0.9672` | `55.3838` | `175.9583` (`P14_impulse_002`) |
| `E10` | `ML01__RP02__AU04` | `25.1666` | `0.9491` | `26.3874` | `29.4178` (`P08_bright_m40`) |

- **Parsial (`FM03__RP00__AU00`, `4/5` fold F1–F4, tidak diperingkatkan lengkap):** CLEAN MAE per fold = `14.4015` (F1), `24.2643` (F2), `11.4220` (F3), `12.2864 µm` (F4).

## I. Temuan Sensitivitas Terpadan (3-Lipat vs 5-Lipat)

- **Konsistensi Akurasi & Robustness:** Seluruh pipeline `Extra Trees`, `Random Forest`, `LightGBM`, dan `RealMLP` menunjukkan penurunan tipis MAE CLEAN pada 5-lipat (`-0.07` hingga `-0.40 µm`, kecuali `E01` `+0.0353 µm`) sejalan dengan ukuran populasi fitting yang lebih besar (`~15.3k` vs `~12.8k` clean).
- **Perilaku Spesifik Sinyal:** `SG06` mempertahankan sensitivitas khas terhadap `P14_impulse_002` (`175.9583 µm`, Mean Corrupted naik `+4.79 µm` menjadi `55.3838 µm`).
- **Pareto Frontier C5 (`5` anggota):** `ML01__RP00__AU00`, `ML02__RP00__AU00`, `ML01__RP05__AU03`, `ML01__RP05__AU01`, dan `ML01__RP05__AU02` — seluruh `5` anggota Pareto non-HY03 dari frontier 3-lipat tetap bertahan persis di Frontier C5.

## J. Penggunaan Sumber Daya

- Total waktu lengkap terverifikasi (`54` slot): **`20,053.23 s`** (`~5.57` jam) dari batas kumulatif `57,600.0 s` (`ML01` RP00 `~38–40 s`/fold, `ML01` RP05 AU `~279–329 s`/fold, `ML02` `~35–39 s`/fold, `ML05` `~26 s`/fold, `DL03` `~395–399 s`/fold, `SG06` `~740–747 s`/fold, `FM03` F1–F4 `~1,799–1,841 s`/fold).

## K. Keterbatasan Ilmiah

- Evaluasi internal berkelompok pada `19,098` observasi yang sama (bukan validasi eksternal); perbedaan 3-lipat vs 5-lipat menggabungkan perubahan ukuran fitting, realisasi augmentasi baru (`80028`), dan eksposur optimizer; `E08`/`E09`/`E06` tidak memiliki jangkar raw 5-lipat baru; `FM03` `F0` & `HY03` `F0–F4` tidak lengkap.

## L. Rencana Penelitian Berikutnya (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`)

- Roster usulan `M08B2` (LOSO `protocol_c_leave_one_series_out.csv`), rencana `Reference Track` (`RF03`/`RF04`/`RF05`), dan rencana analisis statistik cluster-aware `M08C` (`36` klaster) disiapkan di `future_planning/` dengan status `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`.

---

## TINDAKAN MANUAL PENELITI

- `D-026A–L` disimpan verbatim di `docs/DECISIONS.md`: **YA**.
- Erratum `D-025` & `FM-D06` dibuat append-only dan catatan historis dipelihara: **YA**.
- Sumber Run 27 dikumpulkan *read-only* & sumber Run 28 dibekukan sebelum eksekusi (`M08B1_PREEXECUTION_SOURCE_MANIFEST.json`): **YA**.
- Uji integrasi pengendali berbasis fixture lulus (`tests/test_m08b1_controller_integration.py`, `5/5` OK): **YA**.
- Roster tepat 12 pipeline & manifes 5-lipat asli (`protocol_b_series_image_5fold.csv`) terverifikasi tanpa perubahan: **YA**.
- Seluruh 20 matriks augmentasi *training-only* (`namespace=80028`) terverifikasi: **YA**.
- Seluruh 85 matriks evaluasi direpartisi dari 51 matriks historis dengan `100%` kesamaan baris eksak tanpa regenerasi korupsinya: **YA**.
- Jumlah fit aktual non-FM03: **`55` dimulai / `50` selesai** (`5` slot `HY03` gagal di worker).
- Jumlah konstruksi konteks `FM03` per fold: **`2` per fold (`10` total across 5 folds, tidak pernah ada konteks ke-3)**.
- Kesiapan numerik `G08` mendahului seluruh inferensi ilmiah (`FM03` F0 diblokir sebelum inferensi, seluruh vektor `A1/A2/B1/B2` & `orig/reload/repeat` tersimpan): **YA**.
- Cakupan diterima: **`54/60` slot (`3,506,148` baris), `10/12` pipeline lengkap (`3,246,660` baris)**; retry otomatis: **`0`**; `env_unchanged`: **`True` (`9/9`)**; verifikasi prediksi independen & eksekusi Notebook 15 (`krkcmd-research-newpc`): **LULUS**.
- Pengemasan `.py` aktual & integritas arsip ZIP (`for_review/M08B1_SHA256SUMS.txt`): **LULUS** (`10` arsip terverifikasi).
- **Otorisasi peneliti berikutnya diperlukan** sebelum eksekusi `M08B2` (LOSO), `Reference Track`, `M08C`, atau kemungkinan perbaikan terpisah untuk `HY03`/`FM03 F0`.
