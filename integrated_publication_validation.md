# Integrated publication packaging (4 December 2026)

Prepared following the official review of aiXiv version 1.1. The revised article (18 pages) and the existing statistical supplement (16 pages) form a single 34-page PDF for a single-file submission. The article adds a supplement signpost, an equal-domain versus equal-item worked example, and an explicit independence/assignment qualification for the variance and permutation diagnostics. Bibliography paragraph spacing changes from 6 to 4 pt to avoid a one-reference overflow page; typography otherwise unchanged. The title, abstract, keywords, conclusions and all previously reported numerical results are retained. The worked example is hypothetical, not a new empirical result.

## Verification

- Reconstructed the local baseline from the final reproducibility archive and official-review update; all 203 manifest entries matched before editing. The separately distributed Phase 14 PDFs had the same extracted text and page counts as the archived PDFs, but different bytes; the checksummed archive was used as the baseline. The live aiXiv and GitHub files were not retrieved or modified.
- All 125 existing CSV files (including the Phase 14 formula-check table), all four figures, prior analytical scripts, and the standalone supplement PDF and source are byte-for-byte unchanged. No new statistical tests or reruns of the full pipeline were conducted.
- The 34 combined pages match the two component PDFs page-by-page in extracted text and in raster pixels at 0.8x resolution (PyMuPDF 1.26.7). All pages visually inspected via a contact sheet; changed text and the first page inspected at larger scale.
- 43 bookmarks; 384 link annotations (317 external URI links and 67 internal links). All 353 source link rectangles and destinations verified, except the intentionally retargeted title-page supplement link, which points to PDF page 19. All 31 additional internal links use in-range destinations. Printed page numbering retained; viewer page labels distinguish the supplement (S-1 to S-16). Original same-page footnote destinations retained.
- The integrated file is a packaging/accessibility revision, not a new independent replication. The reviewer may still truncate or omit portions of a long PDF; no claim is made that the next automated review will consider all pages or return a higher rating.

## Scope and reproducibility

No changes to the previously archived evidence hierarchy, inferential specifications, candidate-variable status, moderation interpretation or conclusions. See `review_revision/response_to_review.md` for the preceding review response. The second review's legitimate clarifications are addressed in Section 3; its suggestion of a prospective-style analysis cannot make an already examined dataset prospective. The full supplementary evidence is included in the integrated edition instead of being available only through an external repository. Preserve prior aiXiv versions and associated Git commits.

Recreate the combined PDF using `python build_integrated.py --out ../Jones_integrated_publication.pdf` with the distributed standalone PDFs and rendering requirements. The script does not modify either input. For rebuilding the standalone PDFs, see the root README.
