# Laporan Akhir Run 34 — Milestone M09 (`M09_20261204_135127_DESKTOP-CQB09OU`)

**Proyek:** `krkCMd_research_starter_v1`  
**Peneliti:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Klasifikasi Eksekusi:** `ANALYSIS_ONLY + DOCUMENTATION + LITERATURE_VERIFICATION + MANUSCRIPT_CREATION`  
**Status Akhir Run 34 (M09):** `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`

---

## A–C. Penutupan Historis, Errata Run 33, dan Register Induk (`D-032A–D-032C`)
- **Penerimaan Run 33 (`M08C`):** Ditutup secara resmi dengan status `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` disertai tiga koreksi errata terdokumentasi:
  - **`D-032A`:** Koreksi arah `C2` (`E05 - E06` bersih) pada LOSO dari `+0,294560 µm` menjadi `-0,638750 µm` (pooled observasi) dan `-0,223129 µm` (seimbang-Seri).
  - **`D-032B`:** Koreksi dukungan bersama 5-fold `FM03` vs `E01` (`15.264` baris, `3.834` baris Fold 0 dikecualikan, `4.073` ZW): `FM03 = 15,596898 µm`, `E01 = 15,157318 µm`, `C6 = +0,439580 µm`.
  - **`D-032C`:** Koreksi LOSO `C5` seimbang-Seri menjadi `-3,524037 µm` (`-3,600295 µm` adalah milik `C4`).
- **Allowlist & Registri 32 Model:** `152` slot luar terverifikasi (`66` Primary 3-fold + `54` 5-fold + `32` LOSO) dalam `M09_MASTER_ACCEPTED_PREDICTION_ALLOWLIST.csv`; seluruh `32` ID model permanen tercatat pada `M09_FINAL_32_MODEL_PARTICIPATION_REGISTER.csv` (`14` di 3-fold, `6` di 5-fold, `5` di LOSO, `3` di Reference Track).

## D–F. Rekonstruksi Komputasional & Replay Statistik (`51,297 s <= 7.200,0 s`)
- **Rekonstruksi Penuh:** `22` pipeline Protocol B utama (`N = 19.098`), `11` pipeline 5-fold (`10` penuh + `FM03` `4/5` fold), `8` pipeline LOSO, dan `2` kolom referensi historis tersimpan (`RF03 AED = 34,053778 µm`, `RF04 DLM = 13,855390 µm`).
- **Batas Pareto Terintegrasi (Protocol B):** `["B01 / E01", "B02", "E03", "E04", "E06", "E05"]`.
  - `E01` (`ML01__RP00__AU00`): Bersih `14,799 µm` | Terkorupsi Rata-rata `39,046 µm` | Terburuk `132,782 µm` (`P10_contrast_06`).
  - `E05` (`ML01__RP05__AU02`): Bersih `19,304 µm` | Terkorupsi Rata-rata `24,084 µm` (`-38,32%` vs `E01`) | Terburuk `34,218 µm` (`P08_bright_m40`).
  - `E06` (`HY03_SINGLE_RAW__RP00__AU04_UM01`): Bersih `18,941 µm` | Terkorupsi Rata-rata `24,451 µm` (`-37,38%` vs `E01`) | Terburuk `34,725 µm` (`P10_contrast_06`).
  - `E10` (`ML01__RP02__AU04`): Terburuk terendah `29,770 µm` (`P11_gamma_07`), dengan biaya MAE bersih `25,571 µm`.
- **Replay Statistik M08C (`20.000` penarikan tersimpan):** `max_replay_disc_um = 3,55e-15 µm`. Empat titik akhir terpisah tegas dari nol pada IK Bonferroni 99,29% (`C1a`, `C1b`, `C3`, `C5`), sedangkan `C2`, `C4`, dan `C6` mencakup nol.

## G–J. Verifikasi Literatur, Klaim, Aset Publikasi, dan Notebook 21
- **Literatur & Klaim:** `38` referensi terverifikasi (`[1]–[38]`) pada `krkCMd_references_v1.0.bib`, `.csl.json`, dan `M09_VERIFIED_BIBLIOGRAPHY_REGISTER.csv`; `6` klaim utama terverifikasi pada `M09_FINAL_CLAIM_TO_EVIDENCE_REGISTER.csv`.
- **Aset Publikasi:** `8` tabel CSV kanonik (`T1–T8`) di `manuscript/final/tables/` dan `11` figur (`300 dpi` PNG + SVG + `_data.csv`) di `manuscript/final/figures/`, terdaftar di `M09_PUBLICATION_ASSET_REGISTER.csv`.
- **Notebook 21:** `notebooks/21_M09_consolidated_reproducibility_and_scientific_results.ipynb` (`1.090.823` byte) dan `.html` (`1.342.812` byte) berhasil dieksekusi penuh pada kernel `krkcmd-research-newpc`.

## K–N. Manuskrip Dwibahasa, Laporan Suplemen, dan QA Dokumen
- **Inggris:** `manuscript/final/krkCMd_paper_en_v1.0.docx` (`2.025.181` byte, `121` paragraf, `9` tabel Word, `11` gambar tertanam, `38` referensi).
- **Indonesia:** `manuscript/final/krkCMd_paper_id_v1.0.docx` (`2.024.763` byte, `121` paragraf, `9` tabel Word, `11` gambar tertanam, `38` referensi).
- **Suplemen & Konsistensi:** `manuscript/final/supplementary/M09_SUPPLEMENTARY_SCIENTIFIC_REPORT.md` (`S1–S10`, `22` keterbatasan lengkap) dan `M09_BILINGUAL_CONSISTENCY_REPORT.md`.
- **QA Dokumen:** `manuscript/final/document_qa/M09_DOCUMENT_QA_REPORT.md` — verifikasi struktur `python-docx` + `zipfile.testzip()` lulus penuh; **visual PDF rendering: `UNAVAILABLE`** karena LibreOffice (`soffice`) dan Microsoft Word COM (`win32com`/`docx2pdf`) tidak terpasang di lingkungan saat ini.

## O. Pemaketan Terverifikasi & Audit Lingkungan
- **Lingkungan (`9/9` venv):** `0` perubahan paket (`unchanged: true`, `M09_FINAL_ENVIRONMENT_READINESS_AFTER.json`).
- **Berkas Terlindungi (`16/16`):** `0` perubahan hash SHA-256 (`all_unchanged: true`, `M09_PROTECTED_FILE_AFTER_VERIFICATION.csv`).
- **6 Arsip ZIP di `for_review/`** (semuanya lulus `testzip()` dan verifikasi `INTERNAL_SHA256_MANIFEST.csv`, SHA-256 tercatat di `for_review/M09_SHA256SUMS.txt` & `M09_ARCHIVE_INTEGRITY_VERIFICATION.json`):
  1. `M09_bilingual_manuscript_package.zip` (`4.060.231` byte, `5` berkas)
  2. `M09_publication_assets.zip` (`2.166.982` byte, `36` berkas)
  3. `M09_literature_and_claim_verification.zip` (`35.393` byte, `10` berkas)
  4. `M09_consolidated_reproducibility_package.zip` (`1.638.914` byte, `35` berkas)
  5. `M09_supplementary_scientific_evidence.zip` (`26.399` byte, `13` berkas)
  6. `M09_review_package.zip` (`4.087.127` byte, `20` berkas)

---

## TINDAKAN MANUAL PENELITI (Bagian 128)
1. **Konfirmasi Metadata Penulis & Jurnal:** Ganti penanda `[Researcher Confirmation Required]` pada kedua berkas `.docx` (`krkCMd_paper_en_v1.0.docx` & `krkCMd_paper_id_v1.0.docx`) dengan email korespondensi, ORCID, pernyataan pendanaan/hibah resmi, dan nama jurnal target.
2. **Inspeksi Visual `.docx`:** Buka kedua berkas `.docx` secara manual di Microsoft Word atau LibreOffice Writer pada mesin dengan Office/LibreOffice untuk memeriksa tata letak 2 kolom, pemotongan halaman tabel/gambar, dan ekspor PDF final sebelum pengajuan jurnal (`Document rendering: UNAVAILABLE` pada lingkungan eksekusi saat ini).
3. **Keputusan Review Publikasi (Bagian 132):** Tinjau 6 paket ZIP di `for_review/`, pilih versi bahasa pengajuan utama (EN/ID), dan lakukan commit/push Git serta pengajuan jurnal secara manual bila telah disetujui.

---

## Ringkasan Batasan & Verifikasi Akhir (Bagian 129–131)
- **Kepatuhan Cap:** `0` pelatihan model baru, `0` inferensi/prediksi baru, `0` penarikan bootstrap baru, `0` p-value formal baru, `0` modifikasi venv, `0` auto-commit/push Git, dan `51,297 s <= 7.200,0 s` untuk rekonstruksi/replay.
- **Klasifikasi Status Akhir Run 34 (M09):** **`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`** (seluruh analisis, verifikasi literatur, aset publikasi, Notebook 21, manuskrip dwibahasa, dan 6 paket ZIP terverifikasi lengkap; visual PDF rendering tidak tersedia di lingkungan saat ini dan metadata korespondensi/pendanaan/jurnal menunggu konfirmasi peneliti).
