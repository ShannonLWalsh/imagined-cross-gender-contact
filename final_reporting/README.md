# Final reporting and provenance diagnostics

Run from the repository root using the original manifest-matched primary SAV and syntax:

```
python final_reporting/diagnostics.py ../original_inputs/JonesCW_Kuwait_SaudiArabia.sav ../original_inputs/JonesCW_Kuwait_SaudiArabia.sps ../final_reporting_check
```

Seven aggregate/metadata CSVs reproduce the sample inventory, arm inclusion rates and Fisher tests, item directions under two eligibility rules, composite effect sizes, hypothetical Type M calculations, documented reverse-scoring cross-checks and stored variable order. Administration totals are from Jones (2024), Appendix A. No new permutation search or hierarchical model fit is undertaken; the hierarchical figures are taken from the archived documented9 moderate-prior output. Names and ordering are circumstantial provenance, not evidence of candidate wording or selection intent. Outputs contain no participant records. Verification: `verification/final_reporting_comparison.csv`.
