# krkCMd literature corpus v1.3

PW08-LITERATURE-CORPUS-02 · 7 December 2026

This corpus contains one searchable Markdown file per local paper. Each file begins with YAML metadata and uses a heading such as `## PDF Page 001` for the one-based physical PDF page. Publisher page numbers, when present in the PDF text, remain in the page extract and may differ from the heading.

| File or folder | Contents |
| --- | --- |
| `papers_md/` | 145 paper files with stable LIT-001–145 IDs |
| [CSV index](LITERATURE_CORPUS_INDEX.csv) and [JSONL index](LITERATURE_CORPUS_INDEX.jsonl) | Original PDF paths and hashes, Markdown paths and hashes, title, DOI, physical pages, bibliographic status, topic, inherited review status, claim and bibliography keys, and ZIP membership |
| [Extraction QA](LITERATURE_EXTRACTION_QA.csv) | Page coverage, text counts, layout heuristics, encoding and extraction warnings, and which documents need direct visual checks |
| [Visual evidence register](LITERATURE_VISUAL_EVIDENCE_REGISTER.csv) | Detected captions, table-grid and math candidates, original-page locators, and the selected preview paths |
| [Extraction limitations](LITERATURE_EXTRACTION_LIMITATIONS.md) | Interpretation of QA counts, known page-specific issues and toolchain details |
| `visual_evidence/` | Eight full-page PNG previews, rendered from the local PDFs at 125 dpi |
| [Archive checksums](LITERATURE_CORPUS_SHA256SUMS.txt) | SHA-256 for the five paper ZIPs and the index ZIP |
| [Verification report](LITERATURE_CORPUS_VERIFICATION_REPORT.md) | Final coverage, byte counts, archive integrity, and source preservation |

## Search and cite

Open either index by stable paper ID, author, title, or DOI. Search the `papers_md/` folder for a phrase across documents. Source text is set in literal blocks so it remains searchable even when lines contain Markdown syntax, decimal values, or symbols. At line breaks some publishers split words or identifiers, so search a shorter token if an exact phrase yields no hits. The original relative path in the index is relative to the research repository root. A null DOI in YAML/JSONL means the baseline did not locate one. Bibliography and claim keys refer to PW08-INPUT-AUDIT-01.

For a quotation, equation, figure, or table, open the matching original physical page. Captions and graphics retain the source identity through the PDF path, SHA-256, DOI where available, and LIT ID. The PNG filenames and visual register retain their physical PDF page addresses.

## Extraction method and dependencies

- Python 3.11.9 on Windows. Corpus processing used PyMuPDF 2.2 (MuPDF 1.28.6) from the isolated installation already validated by PW08-INPUT-AUDIT-01. Scientific environments were not changed.
- PyMuPDF positioned text blocks preserve line text, including selectable captions, references, appendices, and symbols. A central-gutter heuristic orders likely two-column pages. Spanning blocks are kept as boundaries and ambiguous layouts are flagged. The extract keeps PDF line breaks, headers, footers and hyphenation.
- Selected table captions are matched to nearby PyMuPDF `find_tables(strategy="lines_strict")` candidate grids. The Markdown includes the original page text and, where available, a supplemental table grid. Mathematical content remains linearized, with markers for pages that require inspection.
- PyMuPDF4LLM was considered. The corpus uses positioned native text and a separate table pass so the retained text can be compared against the PDF decoder at page level. The existing isolated PyYAML 6.0.4 parsed YAML during verification. Python standard-library CSV, JSON, ZIP and SHA-256 utilities produced the indexes and packaging.
- Baseline files are `LIT_145_MASTER_INVENTORY.csv`, `LIT_BIBLIOGRAPHY_VERIFICATION.csv`, `LIT_CITATION_TO_CLAIM_MATRIX.csv`, and `LIT_PRIORITY_FULLTEXT_REVIEW.md` in `manuscript/v1.3_input_audit/literature/`. Bibliographic metadata and scientific review depth are inherited. Corpus extraction is a separate status.

## Archive layout

Each paper ZIP holds its assigned LIT range under `papers_md/`. Unpack the six ZIPs to a common folder to preserve the index-relative paths. Each contains its own `SHA256SUMS.txt` at the archive root, so verify the manifest from inside its archive or extract it into a separate folder. The index ZIP holds the documentation, indexes, both QA registers and `visual_evidence/`. The whole-archive digest list and final verification report sit alongside the ZIPs.
