# Hasil Run 33 — M08C: Analisis Statistik Sadar-Klaster, Estimasi Ketidakpastian Bersyarat, Interpretasi Ilmiah, dan Penutupan Analisis Akhir

**Run ID:** `M08C_20261204_121442_DESKTOP-CQB09OU`  
**Tanggal:** 2026-12-04  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Parent Run:** `M08RB_20261204_110854_DESKTOP-CQB09OU` (Run 32)  
**Status Akhir (Section 113):**
- **Historical Closure:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Prediction Evidence Identity:** `COMPLETE_VERIFIED`
- **Statistical Preflight:** `COMPLETE_VERIFIED`
- **Statistical Execution:** `COMPLETE_SEVEN_ENDPOINT_FAMILY`
- **Independent Verification:** `COMPLETE_VERIFIED`
- **Overall Run 33:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

---

## TINDAKAN MANUAL PENELITI
- **D-031A–D-031L Verbatim:** Tercatat di `docs/DECISIONS.md` dan `governance/M08C_RESEARCHER_AUTHORIZATION.md`.
- **Bukti & Penutupan Historis Run 32:** Run 32 diterima (`M08C_RUN32_RESEARCHER_ACCEPTANCE_ADDENDUM.md`), erratum infrastruktur dicatat (`M08C_RUN32_INFRASTRUCTURE_AND_TERMINOLOGY_ERRATUM.md`), Reference Track ditutup (`RF03`: `CLEAN_REPRODUCTION_FAILED`, `RF04`: `HISTORICAL_STORED_REFERENCE_ONLY`, `RF05`: `BLOCKED_PROCEDURE_IDENTITY`), seluruh eksekusi model AI `M00–M08R-B` (`13.246.128` baris prediksi, `32` ID permanen) ditutup formal.
- **Koreksi Provenans Historis:** Label provisional `TabR`/`TabM`, provenans per-lipatan `SG06` (F0 Run 27 vs F1/F2 Run 23), pemetaan `HY03` (`E06` vs `E11`), dan rekonstruksi konteks `FM03` tercatat tanpa mengubah file prediksi historis.
- **Identitas Input Statistik:** `7` pipeline terpilih x `3` fold x `17` kondisi = `2.272.662` baris prediksi terverifikasi (`0` duplikat, `0` ketidakcocokan target `MANwidth`); `19.098` observasi (`4.900` zero-width, `14.198` positive-width), `36` klaster `Series+Image` (`8, 8, 4, 16`), `protocol_b_series_image_3fold.csv` (`6c4c7364...`).
- **Kontrak & Eksekusi Bootstrap:** `7` endpoint (`C1a–C6`), kebijakan `y_pred_raw_um`, `7/7` tes preflight PASS, `PCG64` (`SeedSequence([42, 80033, 1])` & `[42, 80033, 2]`), `10.000` draw terstratifikasi + `10.000` draw tidak terstratifikasi = `20.000` draw tersimpan (`9,094 s <= 1.800,0 s`).
- **Verifikasi Independen:** `max_loop_discrepancy = 2,84e-14 µm`, `max_row_replay_discrepancy = 2,42e-14 µm <= 1e-9 µm` pada replay baris langsung; `0` uji hipotesis formal/p-value/Holm/ekuivalensi; `0` fitting/inferensi model baru; `Notebook 20` (+ `.html`) dieksekusi bersih pada `krkcmd-research-newpc` (replay-only); `9/9` venv identik; `11/11` berkas terlindungi cocok; `5/5` ZIP di `for_review/` terverifikasi dengan `INTERNAL_SHA256_MANIFEST.csv` & `M08C_SHA256SUMS.txt`.
- **Berhenti Bersih (`D-031L`):** Menunggu otorisasi peneliti untuk `M09`.

---

## A. Ringkasan Eksekutif
Run 33 (`M08C`, `ANALYSIS_ONLY`) mengeksekusi satu siklus analisis statistik bootstrap klaster gambar berpasangan (`20.000` draw total dalam `9,094 s`) atas `7` endpoint praregistrasi pada `2.272.662` baris prediksi tersimpan yang telah terverifikasi penuh, tanpa pelatihan atau inferensi model baru dan tanpa uji p-value formal.

## B–C. Penutupan Historis & Bukti Ilmiah Akhir (`D-031A`–`D-031F`)
Seluruh siklus eksekusi model AI (`M00–M08B2`, `13.246.128` baris prediksi: `7.142.652` Protocol B + `3.506.148` 5-fold + `2.597.328` LOSO) dan Reference Track (`M08R-A/B`) ditutup secara formal.

## D–F. Populasi, 7 Endpoint & Metodologi Bootstrap Klaster (`D-031G`–`D-031I`)
- **Unit Resampling:** `36` klaster `Series+Image` (`8, 8, 4, 16` pada 4 Series), menjaga seluruh observasi Gridline, Stage 1–6, model berpasangan, dan 16 kondisi korup tetap bersama.
- **Skema:** Primer = `STRATIFIED_SERIES_IMAGE_CLUSTER` (`10.000` draw, `0` invalid); Sensitivitas = `UNSTRATIFIED_IMAGE_CLUSTER` (`10.000` draw, `0` invalid pada observation-pooled, `138` draw menghilangkan minimal satu Series sehingga `966` slot sekunder Series-balanced invalid).

## G. Hasil Statistik Utama (Stratified Observation-Pooled, `N=10.000`, µm)
| Endpoint | Model A − B | Observed Δ (µm) | Marginal 95% Interval | Bonferroni 99,29% (`0,05/7`) | Arah Interval |
|---|---|---:|---|---|---|
| `C1a` (`CLEAN`) | `E06 − E01` | `+4,1414` | `[3,0787, 5,2714]` | `[2,7167, 5,6726]` | `ENTIRELY_ABOVE_ZERO` |
| `C1b` (`Mean Corr`) | `E06 − E01` | `-14,5949` | `[-18,5755, -10,6339]` | `[-20,4747, -9,2579]` | `ENTIRELY_BELOW_ZERO` |
| `C2` (`Mean Corr`) | `E06 − E07` | `+0,2946` | `[-0,4347, 0,9418]` | `[-0,7401, 1,1292]` | `INCLUDES_ZERO` |
| `C3` (`Mean Corr`) | `E05 − E01` | `-14,9623` | `[-18,8227, -11,1195]` | `[-20,5678, -9,7718]` | `ENTIRELY_BELOW_ZERO` |
| `C4` (`Worst Cond`) | `E10 − E07` | `-1,0027` | `[-2,2957, 0,8071]` | `[-2,8837, 1,3153]` | `INCLUDES_ZERO` |
| `C5` (`Mean Corr ZW`) | `E09 − E01` | `-2,9109` | `[-3,9695, -1,9753]` | `[-4,4126, -1,7628]` | `ENTIRELY_BELOW_ZERO` |
| `C6` (`CLEAN`) | `B09 − E01` | `+0,1596` | `[-0,2452, 0,5541]` | `[-0,3960, 0,7098]` | `INCLUDES_ZERO` |

## H. Analisis Sensitivitas
- **Unstratified Observation-Pooled:** Konsisten arah pada seluruh 7 endpoint (`C1a` `[2,9992, 5,3224]`, `C1b` `[-19,5284, -10,1690]`, `C2` `[-0,6537, 1,1032]`, `C3` `[-19,6358, -10,6497]`, `C4` `[-2,6628, 1,3014]`, `C5` `[-4,1227, -1,8753]`, `C6` `[-0,3354, 0,6486]`).
- **Series-Balanced Stratified:** `C1b` (`-16,8589 µm`), `C3` (`-17,4609 µm`), `C4` (`-1,7390 µm`, `[-2,8513, -0,2920]`), `C5` (`-2,6111 µm`), `C6` (`+0,4930 µm`, `[0,0142, 1,0460]`) menunjukkan sensitivitas pembobotan antar-Series.
- **Per-Series & Per-Image (`36` klaster):** `C1b` dan `C3` negatif di `4/4` Series dan `31/36` klaster gambar; `C5` negatif di `4/4` Series dan `34/36` klaster gambar; `C1a` positif di `4/4` Series dan `34/36` klaster gambar.
- **Lintas Protokol (`5-fold` & `LOSO`):** Pada LOSO, `C1b = -15,0891 µm`, `C3 = -14,3114 µm`, `C4 = -2,3262 µm`, `C5 = -3,3140 µm`, `C1a = +3,8833 µm`, `C2 = -0,6388 µm`, `C6 = +0,5557 µm` (arah konsisten).

## I–L. Verifikasi Independen, Interpretasi, Keterbatasan & Reproduksibilitas
- **Verifikasi Independen:** `max_loop_discrepancy = 2,84e-14 µm`, `max_row_replay_discrepancy = 2,42e-14 µm`.
- **Keterbatasan:** Ketidakpastian bersyarat pada prediksi OOF tetap, 16 korup beku, 36 klaster gambar, 4 Series, tumpang tindih data pelatihan antar-lipatan CV, dan pemilihan endpoint pasca-observasi deskriptif.
- **Reproduksibilitas:** `15` figur (`PNG`+`SVG`+`_data.csv`), `Notebook 20` (+ `.html`), `5/5` ZIP terverifikasi (`INTERNAL_SHA256_MANIFEST.csv` & `M08C_SHA256SUMS.txt`).

## M–N. Rencana M09 (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`) & Keputusan Peneliti
- Menyiapkan spesifikasi `Notebook 21`, pemetaan bukti ke naskah IMRaD dwibahasa, dan daftar tabel/figur utama pada `m09_planning/`.
- **Berhenti bersih (`D-031L`)** menunggu otorisasi eksplisit peneliti untuk **M09**.
