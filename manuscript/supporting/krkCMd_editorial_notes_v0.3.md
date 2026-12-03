# krkCMd Manuscript Editorial Notes (v0.3)

## 1. Title Options and Evaluation

### Working Title (Used in v0.3 Drafts)
- **EN:** *Accuracy and Robustness of AI-Based Concrete Crack Width Estimation from Brightness Profiles: A Multi-Paradigm Benchmark*
- **ID:** *Akurasi dan Robustness Estimasi Lebar Retak Beton Berbasis AI dari Profil Kecerahan: Benchmark Multi-Paradigma*
- **Evaluation:** High problem clarity; accurately reflects Idea 1 (multi-paradigm benchmark) and Idea 2A/2B (accuracy and robustness); avoids premature winning-model claims; concise and suitable for civil/structural health monitoring and engineering informatics journals.

### Alternative 1
- **EN:** *Comprehensive Benchmarking and Robustness Enhancement of AI Models for Concrete Crack Width Estimation Using Brightness Profiles*
- **ID:** *Benchmarking Komprehensif dan Peningkatan Robustness Model AI untuk Estimasi Lebar Retak Beton Menggunakan Profil Kecerahan*
- **Evaluation:** Explicitly highlights enhancement (Idea 2B), though slightly longer and uses "Comprehensive", which must be carefully scoped to the 22 evaluated pipelines.

### Alternative 2
- **EN:** *Beyond Accuracy: Investigating the Reliability of AI-Based Concrete Crack Width Estimation under Input Degradation*
- **ID:** *Melampaui Akurasi: Investigasi Keandalan Estimasi Lebar Retak Beton Berbasis AI di Bawah Degradasi Input*
- **Evaluation:** Strong conceptual hook ("Beyond Accuracy"), well aligned with G2, though less explicit about the multi-paradigm benchmark scope.

*Note: No title is finalized; researcher approval is required.*

## 2. Provisional Abstract & Highlights Status
- The abstract (~220 words) is **provisional** (`INTRODUCTION_FOCUSED_NO_RESULTS`): it covers background, scientific problem, objectives, methodology, and scope without fabricating results or conclusions.
- Highlights (4 bullets, <=85 characters each in EN) are saved in `manuscript/krkCMd_highlights_en_v0.3.txt` and `manuscript/krkCMd_highlights_id_v0.3.txt`.

## 3. Template & Environment Notes
- Base template: `manuscript/templates/Template_2Kolom_Elsevier.docx` (A4 portrait, 1-column front matter + 2-column IMRaD body with 8 mm column gap).
- All template instruction boxes ("Panduan: ..."), lorem ipsum, and placeholder citations were removed.
- A lightweight isolated environment (`.venv-manuscript` with `python-docx` and `lxml`) was created outside the 9 scientific model environments (`env_unchanged=True`).
