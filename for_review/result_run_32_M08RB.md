# Hasil Run 32 — M08R-B: Reproduksi Referensi Terbatas, Audit DLM Terkontrol, dan Penutupan Jalur Referensi Ilmiah

**Run ID:** `M08RB_20261204_110854_DESKTOP-CQB09OU`  
**Tanggal:** 2026-12-04  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Parent Run:** `M08RA_20261204_081555_DESKTOP-CQB09OU` (Run 31)  
**Status Akhir (Section 119):**
- **Historical Matched-Analysis Correction:** `COMPLETE_VERIFIED`
- **RF03 (`RF03_AED_ORIGINAL_PORT_V2`):** `CLEAN_REPRODUCTION_FAILED`
- **RF04 (`RF04_STORED_DLMWIDTH`):** `HISTORICAL_STORED_REFERENCE_ONLY`
- **RF05 (`RF05__RP00__AU00__FIXED50`):** `BLOCKED_PROCEDURE_IDENTITY`
- **Infrastructure:** `COMPLETE_VERIFIED`
- **Overall Run 32:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Reference Track:** `CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`

---

## TINDAKAN MANUAL PENELITI
- **Otorisasi D-030A–D-030L:** Tercatat verbatim di `docs/DECISIONS.md` dan `governance/M08RB_RESEARCHER_AUTHORIZATION.md`.
- **Bukti Historis Run 31:** Tidak diubah (`m08ra_synthetic_budget.sqlite` & arsip Run 31 terjaga).
- **Koreksi Roster 22 AI & Eksklusi:** `22` definisi AI unik disetujui (`420.156` baris CLEAN) + `2` referensi tersimpan (`38.196` baris); `5` substitusi tidak sah dikeluarkan; `RF01`, `RF02`, `E11` dipulihkan; `FM03` 5-fold parsial (`4/5` fold, `15.264` baris) dipisahkan pada `M08RB_CORRECTED_FIVE_FOLD_FM03_COMMON_SUPPORT.csv`.
- **Identitas Dataset, Split & Evaluasi Kanonik:** `krkCMd_table.csv` (`CCCA7965...`, `19.098` baris, `Stage 1–6`), `protocol_b_series_image_3fold.csv` (`6c4c7364...`, `6.246 / 6.444 / 6.408`), `51` matriks evaluasi kanonik terverifikasi; `3.183` stack 6-stage `Series+Image+Gridline` terverifikasi.
- **Freeze & Uji AED V2:** `src/reference/aed_original_port_v2.py` (`V1` tetap utuh); `7/7` tes integrasi negatif PASS; `4/4` job sintetis (`RB-S01..RB-S04`, total `8,077 s <= 1.200,0 s`) `FINALIZATION_VERIFIED`.
- **Hasil Reproduksi CLEAN RF03:** `1` pass CLEAN (`19.098` baris); `18.725/19.098` cocok piksel bulat eksak (`<= 0,0001 µm`); `13` stack (`78` baris) `UNSUPPORTED_WORKSHEET_BOUNDARY`; `max_abs_discrepancy = 234,15625 µm` -> **Gerbang `D-030F` GAGAL**, `P01–P16` dihentikan (`0` diterima, `19.098` disimpan di `rejected_evidence/`).
- **RF04 & RF05:** `RF04` `0` inferensi/fitting/konversi baru; `RF05` `70.113` parameter arsitektur terverifikasi tetapi `DIBLOKIR` pada Stage E/H (`BLOCKED_PROCEDURE_IDENTITY`) karena konflik jadwal LR (`D-030I` `0,001..0,00001` vs `M05C` konstan `0,001`, tidak ada bentuk jadwal historis) -> `0` fit ilmiah, `0` langkah optimizer, `0` artefak ilmiah, `0` prediksi RF05.
- **Anggaran & Verifikasi:** Total waktu ilmiah `2,0 s <= 6.000,0 s`; `0` retry; `0` analisis inferensial; `9/9` venv identik; `14/14` berkas terlindungi cocok; `Notebook 19` (+ `.html`) dieksekusi bersih pada `krkcmd-research-newpc`; `5/5` ZIP di `for_review/` terverifikasi dengan `INTERNAL_SHA256_MANIFEST.csv` & `M08RB_SHA256SUMS.txt`.
- **Mandatory Stop:** Berhenti penuh (`D-030L`), Reference Track ditutup, menunggu otorisasi `M08C`.

---

## A. Ringkasan Eksekutif
Run 32 (`M08R-B`) menyelesaikan koreksi menyeluruh analisis matched-reference (`22` definisi AI unik), koreksi sumber `RF03` AED Port V2, kesiapan sintetis terbatas (`4/4` job PASS dalam `8,077 s`), eksekusi gerbang reproduksi `CLEAN` `RF03`, serta penutupan formal Reference Track.

## B–C. Penerimaan Run 31 & Koreksi Analisis Matched-Reference (`D-030A`–`D-030C`)
- Run 31 (`M08RA_20261204_081555_DESKTOP-CQB09OU`) diterima dengan seluruh `11` limitasi terdokumentasi.
- Tabel matched-reference Protocol B dikoreksi menjadi tepat **22 definisi AI unik** (`420.156` baris CLEAN, `0` duplikat, `MANwidth` terverifikasi `rtol=0, atol=1e-6`), mengeluarkan 5 definisi tidak sah dan memulihkan `RF01`, `RF02`, serta `E11` (`HY03_DUAL_CONCAT__RP05__AU04`).
- Perbandingan 5-fold memisahkan `10` pipeline lengkap dari `FM03` parsial (`4/5` fold, `15.264` baris common support).

## D–E. AED Port V2 & Reproduksi CLEAN (`D-030D`, `D-030F`, `D-030G`)
- `RF03_AED_ORIGINAL_PORT_V2` mengoreksi inisialisasi sisi kanan (`y_lower + step - y_lower`), inisialisasi sisi kiri, batas `j±2`, semantik `Variant/Null`, pemetaan `Stage 1–6`, serta penolakan eksplisit akses di luar `x1..x501` (`UNSUPPORTED_WORKSHEET_BOUNDARY`).
- Pada evaluasi `CLEAN` (`19.098` baris / `3.183` stack): **`18.725` (`98,05%`) cocok piksel bulat eksak (`<= 0,0001 µm`)**, `median = 0,0 µm`, `p95 = 5e-5 µm`; namun **`13` stack (`78` baris)** memicu `UNSUPPORTED_WORKSHEET_BOUNDARY` dan **`295` baris** memiliki perbedaan piksel hingga `234,15625 µm`.
- Sesuai `D-030F`/`D-030G`, gerbang reproduksi dinyatakan **GAGAL (`CLEAN_REPRODUCTION_FAILED`)**, kelanjutan `P01–P16` dihentikan, dan tidak ada modifikasi pasca-observasi pada `V2`.

## F–H. RF04 Closure & RF05 Blocked Procedure Identity (`D-030H`–`D-030J`)
- **`RF04`:** Ditutup sebagai `HISTORICAL_STORED_REFERENCE_ONLY` (`13,8554 µm` CLEAN MAE, `TRAINING_OVERLAP_DOCUMENTED` / `EXACT_TRAINING_MEMBERSHIP_UNVERIFIED`).
- **`RF05`:** Audit Stage E menemukan bahwa seluruh konfigurasi beku historis (`M05C` `RF05_m05c_final_meta.json`, `m05c_final_refit_worker.py`, `m06b_neural_recovery.py`) menggunakan `SGD(lr=0.001, momentum=0.9)` **konstan tanpa scheduler**, yang bertentangan dengan `D-030I` (`lr 0,001 hingga 0,00001`). Sesuai Section 42 & Section 3 (larangan menyimpulkan bentuk jadwal `linear`/`cosine`/`exponential` secara diam-diam), eksekusi ilmiah `RF05` diblokir secara jujur sebagai `BLOCKED_PROCEDURE_IDENTITY`.

## I–L. Hasil Terintegrasi, Infrastruktur, Verifikasi Independen & Penutupan
- **Infrastruktur:** `7/7` tes negatif (`tests/test_m08rb_controller_integration.py`) PASS; `4/4` job sintetis (`RB-S01..RB-S04`) `FINALIZATION_VERIFIED` (`8,077 s`).
- **Verifikasi Independen:** `M08RB_INDEPENDENT_PREDICTION_VERIFICATION.json` mengonfirmasi `18.725` pixel match dan `max_abs_discrepancy = 234,15625 µm` (`matches_controller_report = True`); metrik matched 22-AI terverifikasi (`0,0 µm` diskrepansi).
- **Penutupan Reference Track:** `CLOSED_WITH_ACTUAL_RECORDED_DISPOSITIONS`.

## M–N. Rencana Final M08C (`PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION`) & Keputusan Peneliti
- **M08C:** `7` kontras endpoint (`C1a, C1b, C2, C3, C4, C5, C6`) pada populasi Protocol B (`19.098` observasi, `36` klaster `Series+Image`, `10.000` bootstrap klaster berpasangan, `seed=42`, koreksi Holm-Bonferroni). Kontras RF05 tetap `NOT_ELIGIBLE` kecuali RF05 diotorisasi ulang dengan kontrak scheduler eksplisit.
- **Berhenti bersih (`D-030L`)** menunggu otorisasi peneliti untuk `M08C`.
