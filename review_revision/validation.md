# Revision validation (December 4, 2026)

- Baseline reconstructed from original final reproducibility ZIP plus final title update ZIP; baseline manifest verified 198/198. Separate previously supplied publication PDFs have identical extracted text and page counts to the corresponding ZIP PDFs, although their bytes differ. Remote repository and submitted PDF bytes were not independently retrieved.
- 124/124 existing CSVs unchanged byte-for-byte; 4/4 figure files unchanged byte-for-byte. All earlier analysis code unchanged; only renderer and publication files updated. No original files removed.
- Title, abstract, keywords, conclusion, references and original footnote text preserved exactly in Markdown.
- New formula audit: 321/321 passed; maximum absolute discrepancy 1.75e-14; tolerance 1e-10. Same numeric decoder; no fresh permutation or full historical pipeline run.
- Both PDFs rendered using existing distributed figures; contact sheets inspected for all pages and changed equations and tables examined at larger scale. The main manuscript is 18 pages (previously 16), the supplement 16 (previously 14).
- Jones_final_manuscript.pdf: 18 pages; 72 PDF link annotations; 0 distinct repository file targets verified against local package.
- Jones_final_statistical_supplement.pdf: 16 pages; 280 PDF link annotations; 111 distinct repository file targets verified against local package.
- Author, ORCID and repository links preserved; 3/3 same-page footnotes have forward and return link annotations.
- New release manifest covers all distributed files except itself. Original published version should remain in the scientific record. The current package is prepared for a subsequent aiXiv version; no live submission or remote repository modification was performed.
