# Official review reconciliation (December 4, 2026)

This bounded post-publication revision responds to the official AI review of [aiXiv paper aixiv.261204.000003, version 1.0](https://aixiv.science/abs/aixiv.261204.000003). It does not claim independent human peer review or a new confirmatory analysis. The article title, abstract, keywords, principal estimates, conclusions, historical analytical code, numerical output tables and figures are unchanged. The reviewer's questions are addressed in [response_to_review.md](response_to_review.md).

The new [estimand check](check_estimands.py) reads the original SAV via the existing layout-specific decoder and verifies explicit sample/score/weight/variance formulas against archived aggregate results. It checks all 30 shared-battery fixed-weight rows (N, estimate, SE and two CI endpoints); all 18 standardized-score HC2 rows and nine matched raw-score HC2 rows (N, closed-form point estimate, fitted coefficient, HC2 SE and CI endpoints); and nine sample domain SDs. Total: 321 scalar comparisons, absolute tolerance 1e-10. The results are in [estimand_checks.csv](estimand_checks.csv). All passed, maximum absolute difference 1.75e-14. These are arithmetic cross-checks, not 321 independent tests. Neither the decoder nor the original assignment process is independently validated; HC2 fits use statsmodels as in the original implementation. No permutation draws or full historical pipeline were rerun, and no new inferential specification was selected.

To regenerate, from the repository root with the documented dependencies and the original source file obtained from [Harvard Dataverse](https://doi.org/10.7910/DVN/9RU8WI):

```bash
python review_revision/check_estimands.py ../original_inputs/JonesCW_Kuwait_SaudiArabia.sav ../estimand_checks_new.csv
```

The script verifies the input SHA-256 digest and refuses to overwrite an existing output file. Compare the numeric cells using the same tolerance, not byte identity across different numerical environments. Only aggregate verification results are written. No original data are redistributed. The complete historical reproduction workflow remains in the root README.
