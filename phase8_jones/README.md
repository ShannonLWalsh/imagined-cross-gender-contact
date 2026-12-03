# Jones — Phase 8 targeted audit

Run from the package directory:

```
python audit.py /path/to/prior_phase_root ./results
python revise.py /path/to/prior_phase_root ./results
```

Python with numpy, pandas, scipy and statsmodels. The prior root must contain the local original `JonesCW_Kuwait_SaudiArabia.sav`, extracted `phase1_jones`, `phase2_jones`, `phase3_jones`, `phase5_jones`, and `phase7_jones` directories. The local SAV is not redistributed. The same layout-specific decoder as earlier phases is supplied; this is a fresh arithmetic implementation, not independent data acquisition or an independently developed SAV reader. The 205 comparisons are fields within correlated models, not independent experiments. The 40- and 57-row corrections reuse existing p-values. No full prior-model or permutation rerun is claimed. `review.md` describes the review and unresolved limitations, `manuscript_revised_working.md` is a proposed revision (not a replacement of Phase 7). The 7 CSV output files and revised manuscript were verified byte-for-byte in a second clean output directory. Original source and prior archives are not included. No raw cases or interviewer names are included. `SHA256SUMS.txt` covers the files distributed in this package, excluding itself.
