# Literature extraction limitations

## What COMPLETE measures

A document has COMPLETE extraction status when the recorded source PDF hash and page count match the baseline, every physical PDF page has a sequential Markdown heading, and each page has selectable extracted text. Text quality and visual fidelity have independent QA fields. Status inherited from the prior audit describes literature reading depth and carries no new scientific review.

The page extract retains decoded text lines and their characters. Table grids, page headings, metadata, and limitation markers are excluded from text character and word counts. Word count is a whitespace-token approximation, useful for comparing extraction volume. It is sensitive to the publisher's line layout and is less informative for writing systems without space-delimited words.

## Text, geometry and symbols

- **Reading order.** A central-gutter heuristic was applied to 825 pages. Automated checks flagged 460 pages with rotated text or overlap between a spanning block and neighboring columns. The displayed order may also differ on pages not flagged, especially with sidebars, multiple columns, footnotes, vertical labels, or floating captions. The text pass retains all decoded lines. Use the original page for sequencing.
- **Glyphs.** 464 pages include replacement, selected control, or private-use glyphs. See the visual register for physical pages and counts. These include font encoding and decorative glyph cases. Exact glyph meaning and placement require visual inspection.
- **Tables.** 777 table caption candidates were detected. 601 yielded a nearby structured grid candidate and 176 have unresolved cell structure in the Markdown. Grid candidates can misrepresent merged or multirow headers, blank cells, footnote marks, and image-filled cells. Captions may include a prose cross-reference picked up by the heuristic, and uncaptured tables may remain. Verify any table value against its row and column in the original PDF.
- **Equations.** The detector flagged 1,152 physical pages with 18,869 potential math-text lines. Counts describe heuristic candidates, not a count of unique equations. Symbols may be linearized, and fractions, matrices, scripts, numbering, and spatial relationships require the PDF. The candidate detector can miss unnumbered, vector-only, or image-only equations.
- **Graphics.** Selectable captions are retained. Embedded images and vector drawings remain in the original PDF except for eight selected full-page previews. The visual register is a locator, and figure text baked into images may be absent from Markdown. Page 012 of LIT-051 illustrates a visually rich Table 2 whose detected grid contains selectable cell text only.

## Known document-specific issues

| PDF location | Issue and disposition |
| --- | --- |
| LIT-022 page 013, LIT-027 page 010, LIT-046 page 019 | A vector-dense page exceeded the optional grid detector's path limit. Page text is present. Refer to the original for the table structure. |
| LIT-051 page 012 | MuPDF repaired invalid or missing tagged-PDF parent references during the PNG render. The figure and table preview was visually checked and the decoded text remains readable. |
| LIT-103 page 001 | MuPDF reported `cmsOpenProfileFromMem failed` and ignored a malformed embedded ICC color profile. Page text was available and a source-to-Markdown text check was performed. Use the original for any color-dependent interpretation. |
| LIT-031, LIT-078 and LIT-137 | The prior pypdf extraction reported AES dependency errors. PyMuPDF opened these locally, and every physical page yielded text. |

Zero whole pages lacked extracted text. No OCR or equation reconstruction was applied. The source PDFs remain the authority for layout, image pixels, and mathematics.
