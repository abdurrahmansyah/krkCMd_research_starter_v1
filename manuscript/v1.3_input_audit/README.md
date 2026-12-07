# PW08-INPUT-AUDIT-01

Research evidence package for the English and Indonesian krkCMd v1.3 manuscript author. Audited 7 December 2026. Repository-relative source paths refer to the krkCMd research workspace. The archive contains audit documents and indexes. Primary publications, prediction archives and historical artifacts remain at their recorded source locations.

## Start here

| Question | Audit files |
| --- | --- |
| What can the manuscript state? | [Canonical facts](results/CANONICAL_FACTS_FOR_V1.3_WRITER.md), [claim-to-source matrix](results/CANONICAL_CLAIM_TO_SOURCE_MATRIX.csv) and [unavailable evidence](results/MISSING_OR_UNAVAILABLE_EVIDENCE_V1.3.csv) |
| Which draft statements need correction? | [Bilingual v1.2 and historical supplementary discrepancy register](quality_control/MANUSCRIPT_V1.2_DISCREPANCY_REGISTER.csv) |
| Which external sources support each argument? | [145-PDF inventory](literature/LIT_145_MASTER_INVENTORY.csv), [priority full-text findings](literature/LIT_PRIORITY_FULLTEXT_REVIEW.md), [research positioning](literature/LIT_RESEARCH_GAP_AND_POSITIONING.md), [citation-to-claim matrix](literature/LIT_CITATION_TO_CLAIM_MATRIX.csv) |
| Which references are independently verified? | [Bibliography verification](literature/LIT_BIBLIOGRAPHY_VERIFICATION.csv), [working BibTeX](literature/krkCMd_v1.3_references.bib), [open reference items](literature/LIT_UNRESOLVED_REFERENCES.csv) |
| Which settings and controls were used? | [HPO audit](methods/HPO_AND_MODEL_CONFIGURATION_AUDIT.md), [selected settings](methods/HPO_SELECTED_PARAMETERS.csv), [search space](methods/HPO_SEARCH_SPACE.csv), [software versions](methods/MODEL_SOFTWARE_VERSION_REGISTER.csv), [M07D audit](methods/M07D_CONTROLLED_ATTRIBUTION_AUDIT.md), [design](methods/M07D_ATTRIBUTION_DESIGN.md) and [comparison data](results/M07D_CONTROLLED_COMPARISON_TABLE.csv) |
| Which source data belong in each figure and table? | [Visual source register](visuals/PUBLICATION_VISUAL_SOURCE_REGISTER.csv) |

## How to use the evidence

Use signed decisions first, especially D-031H and D-033A–D, followed by frozen implementation, registry and accepted result tables. Cite the exact population, protocol, prediction track and endpoint. M07D controls use inner development CV. Primary 3-fold Protocol B uses outer image-grouped evaluation. Five-fold sensitivity, four-Series LOSO and stored AED/DLM comparisons each have distinct support and comparability limits. The author should use the signed A-minus-B definitions and the existing conditional image-cluster intervals. In particular, C2 is E06 minus E07 on mean corrupted MAE, C4 compares model-specific worst conditions, and C5 uses zero-width mean corrupted MAE.

The inventory counted 145 PDF files, including the uppercase-extension PDF, and excluded .gitkeep. All 145 hashes match the previous inventory and each PDF yielded text on every page. PyMuPDF recovered all three AES files that previously failed with the pypdf cryptography dependency error. Of the 145, 43 received a substantive page-referenced review, 64 were screened at abstract level, and 38 were screened using metadata and the front page. All-page extraction was recorded separately from reading depth. Selected full-text visual panels and tables were inspected directly. Two related external sources, HYDRA and the 2017 analytic width-measurement predecessor, were also inspected through publisher or author-posted article text. The original Barnes SNV article remains abstract-level. The working bibliography starts from 38 inherited entries and contains 60 records. Fresh registry, publisher, official proceedings or author-repository verification covers 80 of the 145 local PDFs. The other 65 have local bibliographic evidence and pending independent verification. The unresolved register also records the Barnes access limitation and two publication-year conventions. The literature search and page review were targeted.

The audit documents selected method and source limitations, including the RealMLP optimizer-update mismatch, failed HY03 five-fold sensitivity, partial FM03 five-fold support, failed prospective AED reproduction and historical DLM limits. External field transfer, matching corruptions for historical references and resource comparisons retain the availability stated in the canonical sources. The old supplementary report's FM03 and RP02 labels and v1.2’s use of C2 are addressed in the discrepancy register.

## Integrity and scope

The package uses saved files and archived evidence. The M07D audit included an arithmetic parity check on already saved predictions. The audit produced no new predictions or endpoints. No fitting, tuning, inference, cross-validation, LOSO or bootstrap was run. No scientific file, historical publication package, decision log, experiment log or DOCX was edited. Git identified an existing modification to notebook 21 before the audit. Its SHA-256 was checked again at packaging. This README is a guide to sources for manuscript drafting.

The ZIP contains the audit documents and SHA256SUMS.txt. The checksum manifest lists the audit documents with paths relative to this folder. The archive digest is reported separately from the manifest to avoid a circular dependency.
