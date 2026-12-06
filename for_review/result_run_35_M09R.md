# Laporan Akhir Run 35 — Milestone M09-R (`M09R_20261204_190524_DESKTOP-CQB09OU`)

**Proyek:** `krkCMd_research_starter_v1`  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Klasifikasi Eksekusi:** `EDITORIAL_CORRECTION + SCIENTIFIC_FACT_RECONCILIATION + LITERATURE_VERIFICATION + PUBLICATION_ASSET_CORRECTION + REPRODUCIBILITY_DOCUMENTATION`  
**Status Akhir M09-R:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

---

## A. Ringkasan Eksekutif
Siklus koreksi editorial komprehensif **Run 35 (`M09-R`)** telah diselesaikan berdasarkan fakta kanonik terverifikasi tanpa satu pun eksekusi model, inferensi, atau penarikan bootstrap baru. Seluruh **16 kategori kesalahan kritis/mayor** pada manuskrip `v1.0` telah diaudit, direkonsiliasi terhadap sumber kode dan tabel kanonik, serta dibangun ulang ke dalam manuskrip dwibahasa **`v1.1`** (`manuscript/final/v1.1/krkCMd_paper_en_v1.1.docx` dan `krkCMd_paper_id_v1.1.docx`) beserta aset publikasi yang didesain ulang, dokumentasi reproduktibilitas portabel, dan **5 arsip ZIP terverifikasi** di `for_review/`.

## B. Otorisasi `D-033` dan Penerimaan Run 34
- Keputusan **`D-033A–D-033L`** telah dicatat secara verbatim pada `docs/DECISIONS.md` dan `governance/M09R_RESEARCHER_AUTHORIZATION.md`.
- Addendum Run 34 (`historical_acceptance/M09R_RUN34_RESEARCHER_ACCEPTANCE_ADDENDUM.md`) mempertahankan status laporan agen awal (`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`), mencatat disposisi penelaah peneliti (`PARTIAL_WITH_DOCUMENTED_LIMITATIONS`), mengklasifikasikan kedua manuskrip `v1.0` sebagai `MAJOR_REVISION_REQUIRED` (tanpa menimpa berkas `v1.0`), serta mencatat bukti bawaan penelaahan independen (6 ZIP, 125 entri arsip, 119 checksum internal, dan 152/152 kecocokan SHA-256 prediksi historis).

## C. Pelestarian Penutupan Ilmiah Historis
Seluruh penutupan ilmiah terdahulu tetap utuh dan tidak dibuka kembali: `32` ID model permanen, `22` pipeline unik Protocol B (`66` slot, `7.142.652` baris prediksi), `10` pipeline penuh + `1` parsial `FM03` pada 5-fold (`54` slot, `3.506.148` baris), `8` pipeline LOSO (`32` slot, `2.597.328` baris), total `13.246.128` rekaman prediksi luar (pengamatan berulang pada `N = 19.098` profil, bukan sampel independen), `7` titik akhir statistik, dan `20.000` penarikan bootstrap tersimpan.

## D. Inventaris Kesalahan `v1.0` (`M09R_V1_MANUSCRIPT_ERROR_INVENTORY.csv`)
Sebanyak **16 masalah terdokumentasi** (`7 CRITICAL`, `9 MAJOR`) teridentifikasi dan seluruhnya berstatus `RESOLVED_IN_V1_1` pada `M09R_MANUSCRIPT_CORRECTION_REGISTER.csv`:
- **CRITICAL (`7`):** Identitas `FM03/B09 = TabICLv2` (bukan TabPFN); `RP02 = SNV` & `RP05 = Raw+SNV` `1.002` fitur (tanpa L2/turunan); `AU01–AU04` tanpa blur; pemetaan tepat `P01–P16`; arsitektur `HY03` non-dilasi (`d=1`) dengan `E06` (`63.169` param, `50` epoch) dan `E11` `V06 Dual Gated` (`132.481` param, `100` epoch); definisi tepat `C1a–C6` (`D-031H`); koreksi angka `HY03 E06` (`9,195%` negatif) dan `B11 SG06` (`50,594 -> 48,667 µm`).
- **MAJOR (`9`):** Nama fitur `x1–x501`; rentang registri (`DL01–05`, `SG01–06` bukan CNN, `HY01–05`, `RF01–05`); batas Pareto 2D (`raw CLEAN` vs `raw MeanCorr`); penyebab gagal 5-fold `FM03` (`G08 0,1241 > 0,10 µm`) & `HY03` (`5` kegagalan loader); sifat analitik `RF03 AED`; dukungan bersama terbatas 3-fold `FM03` (`+0,3560 µm`); penghapusan klaim kebaruan mutlak/ekuivalensi/bebas-kebocoran mutlak; pengembalian `[Researcher Confirmation Required]` pada deklarasi; serta tata letak tabel lebar ke seksi penuh 1 kolom (`6,60 in`).

## E. Verifikasi Identitas Ilmiah Kanonik (`M09R_CANONICAL_FACT_GATE_REPORT.json`)
Gerbang fakta kanonik (`15/15` pemeriksaan) berstatus **`PASS`** sebelum pembuatan manuskrip, memverifikasi SHA-256 dataset mentah (`CCCA7965...`), `x1–x501`, registri `32` ID, `src/features/m07a_representations.py`, `src/features/m07b_augmentation.py`, `src/features/perturbations.py`, dan `src/models/hy03_multiscale_cnn_v1_1.py`.

## F. Koreksi Titik Akhir Statistik (`M09R_STATISTICAL_EDITORIAL_GATE.json`)
Seluruh `7` titik akhir `D-031H` (`C1a–C6`, selisih bertanda `A - B`, `M08C` `10.000` penarikan klaster terstratifikasi-Seri) lulus audit identitas (`PASS`):
- `C1a (E06-E01 CLEAN)`: `+4,1414 µm`, IK 99,29% `[+2,7167; +5,6726]` (di atas nol)
- `C1b (E06-E01 MeanCorr)`: `-14,5949 µm`, IK 99,29% `[-20,4747; -9,2579]` (di bawah nol)
- `C2 (E06-E07 MeanCorr)`: `+0,2946 µm`, IK 99,29% `[-0,7401; +1,1292]` (mencakup nol; berbalik arah di LOSO `-0,6388 µm`)
- `C3 (E05-E01 MeanCorr)`: `-14,9623 µm`, IK 99,29% `[-20,5678; -9,7718]` (di bawah nol)
- `C4 (E10-E07 Worst)`: `-1,0027 µm`, IK 99,29% `[-2,8837; +1,3153]` (mencakup nol)
- `C5 (E09-E01 MeanCorr ZW)`: `-2,9109 µm`, IK 99,29% `[-4,4126; -1,7628]` (di bawah nol)
- `C6 (B09-E01 CLEAN)`: `+0,1596 µm`, IK 99,29% `[-0,3960; +0,7098]` (mencakup nol)

## G–H. Rekonsiliasi Numerik, Provenans & Audit Literatur
- `15/15` jangkar numerik direkonsiliasi (`max_rounding_disc = 0,0`) pada `M09R_NUMERICAL_CLAIM_AUDIT.csv`.
- `38` referensi terverifikasi (`33` PDF lokal diverifikasi ulang SHA-256 pada Run 35), `5` koreksi bibliografi (`BIB-CORR-01..05`), termasuk perbaikan `[17–19]` vs `[15, 16]`, `[25]` TabICLv2, dan `[38]` SNV.

## I–L. Narasi Ilmiah, Manuskrip `v1.1`, dan Aset Publikasi
- **Judul Kerja (`D-033G` / Bagian 54):** *Accuracy–Robustness Trade-offs in Concrete Crack-Width Estimation: A Multi-Paradigm AI Benchmark with Controlled Photometric Augmentation and Grouped Evaluation* (ID: *Trade-off Akurasi dan Ketahanan dalam Estimasi Lebar Retak Beton: Benchmark AI Multiparadigma dengan Augmentasi Fotometrik Terkontrol dan Evaluasi Berkelompok*).
- **Inggris `v1.1`:** `manuscript/final/v1.1/krkCMd_paper_en_v1.1.docx` (`1.188.354` byte, `4.583` kata, `9` tabel Word, `8` gambar utama, `38` referensi).
- **Indonesia `v1.1`:** `manuscript/final/v1.1/krkCMd_paper_id_v1.1.docx` (`1.187.916` byte, `4.377` kata, `9` tabel Word, `8` gambar utama, `38` referensi).
- **Aset Publikasi:** `8` tabel kanonik + `11` gambar `300 dpi` PNG/SVG (`F1–F8` utama + `SF1–SF3` suplemen) di `manuscript/final/v1.1/`.

## M–Q. Reproduktibilitas, QA Dokumen, Ruang Lingkup & Integritas Arsip
- **Notebook 21:** Dikualifikasikan sebagai `EXECUTED_WITH_PARTIAL_RECONSTRUCTION_COVERAGE` (`10` sel: `5` Markdown, `5` Kode; rekonstruksi sampel `E01`, tampilan CSV tersimpan, replay `M08C`). Dependensi rekursif AST tercatat pada `M09R_RECURSIVE_SOURCE_DEPENDENCY_REGISTER.csv` (termasuk `m08c_cluster_statistics.py` dan `m08c_intervals.py`).
- **QA Dokumen & Rendering:** Audit XML `v1.1` memastikan `0` pola terlarang tersisa; tabel lebar ditempatkan pada seksi `1-kolom` penuh (`6,60 in`) dengan `w:tblHeader` dan `w:cantSplit`. **Visual PDF rendering: `UNAVAILABLE`** (LibreOffice/Word COM tidak terpasang).
- **Berkas Terlindungi & Ruang Lingkup:** `18/18` berkas terlindungi tidak berubah (`0` selisih); seluruh `15` operasi terlarang tercatat `0` (`M09R_OPERATION_AND_SCOPE_REGISTER.json`).
- **5 Arsip ZIP Terverifikasi di `for_review/`** (`M09R_ARCHIVE_INTEGRITY_VERIFICATION.json` & `M09R_SHA256SUMS.txt`):
  1. `M09R_bilingual_manuscript_package.zip` (`4.037.802` byte, `49` anggota)
  2. `M09R_publication_assets.zip` (`1.614.800` byte, `40` anggota)
  3. `M09R_literature_and_claim_verification.zip` (`27.753` byte, `10` anggota)
  4. `M09R_reproducibility_documentation.zip` (`8.376` byte, `7` anggota)
  5. `M09R_review_package.zip` (`28.595` byte, `21` anggota)

## R–S. Keterbatasan & Penghentian Wajib (`D-033L`)
Seluruh 27 keterbatasan substantif tercantum langsung dalam Bagian 5 kedua manuskrip `v1.1`. Sesuai `D-033L`, eksekusi berhenti bersih di sini untuk tinjauan akhir peneliti.

---

## TINDAKAN MANUAL PENELITI (Bagian 110 & 112)
Daftar keputusan publikasi yang belum ditetapkan dan memerlukan konfirmasi eksplisit peneliti pada `krkCMd_paper_en_v1.1.docx` dan `krkCMd_paper_id_v1.1.docx`:
- Judul artikel final, daftar penulis final, dan redaksi afiliasi resmi.
- Penulis korespondensi (email) dan ORCID.
- Kontribusi CRediT, pernyataan konflik kepentingan (*competing interests*), sumber pendanaan (*funding*), dan pengungkapan penulisan berbantuan AI.
- Ruang lingkup rilis publik data dan kode.
- Pemilihan jurnal target, pemformatan spesifik jurnal, inspeksi visual `.docx` / ekspor PDF pada mesin dengan Microsoft Word atau LibreOffice (`Visual PDF rendering: UNAVAILABLE` di lingkungan saat ini), persetujuan pembimbing, dan otorisasi pengajuan publikasi final.

---

## Klasifikasi Status Akhir Komponen (Bagian 111)
- **Historical scientific closure:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Canonical scientific fact register:** `COMPLETE_VERIFIED`
- **Statistical editorial reconciliation:** `COMPLETE_VERIFIED`
- **Literature verification:** `COMPLETE_FOR_INCLUDED_CLAIMS`
- **Publication asset correction:** `COMPLETE`
- **English v1.1:** `COMPLETE_CONTENT_WITH_DOCUMENTED_FORMATTING_LIMITATIONS`
- **Indonesian v1.1:** `COMPLETE_CONTENT_WITH_DOCUMENTED_FORMATTING_LIMITATIONS`
- **Document visual review:** `UNAVAILABLE`
- **Reproducibility documentation:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
- **Overall M09-R:** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`
