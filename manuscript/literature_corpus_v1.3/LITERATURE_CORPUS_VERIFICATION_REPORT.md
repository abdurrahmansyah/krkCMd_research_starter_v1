# Literature corpus verification report

PW08-LITERATURE-CORPUS-02 · 7 December 2026

## Coverage

| Measure | Verified count |
| --- | ---: |
| Original PDFs identified under papers/ | 145 |
| Original PDF hashes matching the PW08 baseline before and after extraction | 145 |
| Stable IDs and individual Markdown files | 145 |
| Physical PDF pages | 3,350 |
| Sequential Markdown page headings | 3,350 |
| Pages with selectable text in Markdown | 3,350 |
| Missing or empty page extracts | 0 |
| Decoded text characters, excluding metadata and annotations | 11,385,001 |
| Whitespace-token word count | 1,668,713 |
| Individual Markdown files, bytes | 12,668,023 |
| Selected source-page previews | 8 |

A second PDF read compared every physical page's decoded line multiset with the literal text stored in Markdown. The comparison passed for all 3,350 pages. It checks retained characters and lines while allowing the extractor to change the order. YAML fields and stable identifiers were verified against the index. The CSV and JSONL indexes matched, and each covered the same 145 PDFs. All 20 source audit documents matched the prior input audit's recorded checksums.

## Remaining fidelity limits

- 825 pages used two-column ordering. Automated checks flagged 460 pages for possible reading-order ambiguity and 464 pages for possible glyph-encoding issues. The QA counts can overlap.
- The visual register records 777 table caption candidates. Of these, 601 have a structured grid candidate and 176 have unresolved cell structure. Scientific values, headers and image-filled cells should be checked against the original page.
- The register flags 1,152 pages with candidate mathematical lines. The underlying characters are retained where decoded, and exact equation layout requires the original. This is a page count, since the scanner does not establish a unique-equation total.
- LIT-103 page 001 has a malformed embedded ICC profile. The PDF decoder ignored that profile and the text verification passed. Rendering LIT-051 page 012 generated tagged-PDF repair messages. The returned preview was readable on inspection. Three other vector-dense pages skipped the optional grid detector. These limitations are traced in the QA register.
- The corpus does not contain a new literature review, independent scientific validation, or recreated image-only content. See [extraction limitations](LITERATURE_EXTRACTION_LIMITATIONS.md) and the [visual register](LITERATURE_VISUAL_EVIDENCE_REGISTER.csv) for page-level guidance.

## Archive integrity

| Archive | ZIP entries | Checksummed payloads | Compressed archive bytes | Uncompressed member bytes |
| --- | ---: | ---: | ---: | ---: |
| [LITERATURE_CORPUS_00_INDEX_AND_QA.zip](LITERATURE_CORPUS_00_INDEX_AND_QA.zip) | 15 | 14 | 3,512,096 | 5,918,173 |
| [LITERATURE_CORPUS_01_LIT001-030.zip](LITERATURE_CORPUS_01_LIT001-030.zip) | 31 | 30 | 735,271 | 2,223,757 |
| [LITERATURE_CORPUS_02_LIT031-060.zip](LITERATURE_CORPUS_02_LIT031-060.zip) | 31 | 30 | 783,691 | 2,392,684 |
| [LITERATURE_CORPUS_03_LIT061-090.zip](LITERATURE_CORPUS_03_LIT061-090.zip) | 31 | 30 | 952,560 | 2,861,482 |
| [LITERATURE_CORPUS_04_LIT091-120.zip](LITERATURE_CORPUS_04_LIT091-120.zip) | 31 | 30 | 911,034 | 2,720,167 |
| [LITERATURE_CORPUS_05_LIT121-145.zip](LITERATURE_CORPUS_05_LIT121-145.zip) | 26 | 25 | 834,428 | 2,494,052 |
| Total | 165 | 159 | 7,729,080 | 18,610,315 |

Uncompressed totals include internal manifests. The six archives passed ZIP CRC checks. Each internal SHA-256 manifest exactly covered its payload entries. Each archived payload matched its on-disk file byte for byte. The six archive SHA-256 values are listed in [LITERATURE_CORPUS_SHA256SUMS.txt](LITERATURE_CORPUS_SHA256SUMS.txt).

## Source preservation and execution scope

The original PDFs have a total size of 921,831,475 bytes. Every source PDF and every checksummed PW08 input-audit document retained its verified digest. Git HEAD remained `be7376e7c08f8237cc19404f9bff25ca3f65bc36`. Git status showed additions only in the requested corpus directory. The extraction used the existing isolated PDF toolchain, and scientific environments remained untouched. No model training, inference, HPO, statistical evaluation, manuscript generation, commit, or push was executed.
