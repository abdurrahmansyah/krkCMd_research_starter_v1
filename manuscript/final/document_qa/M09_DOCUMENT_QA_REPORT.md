# M09 Document QA Report

## 1. Structural & Archive Verification (`python-docx` + `zipfile`)
- **English Manuscript:** `manuscript\final\krkCMd_paper_en_v1.0.docx` (`2,025,181` bytes)
  - `zipfile.testzip()` CRC integrity: `True`
  - Embedded media count: `11` (expected `11` figures `F01–F11`)
  - Word table count: `9` (`1` front-matter `ARTICLE INFO / ABSTRACT` + `8` data tables `T1–T8`)
  - Paragraph count: `121`
- **Indonesian Manuscript:** `manuscript\final\krkCMd_paper_id_v1.0.docx` (`2,024,763` bytes)
  - `zipfile.testzip()` CRC integrity: `True`
  - Embedded media count: `11` (expected `11` figures `F01–F11`)
  - Word table count: `9` (`1` front-matter `ARTICLE INFO / ABSTRACT` + `8` data tables `T1–T8`)
  - Paragraph count: `121`

## 2. Visual PDF Rendering Status
- **Document rendering:** `UNAVAILABLE` — LibreOffice (`soffice`), Microsoft Word COM (`win32com`), and `docx2pdf` are not installed in the current Windows environment. Structural XML/media/table integrity was verified directly via `python-docx` and `zipfile`.
