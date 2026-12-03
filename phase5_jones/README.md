# Jones (2024), Phase 5 audit
Run with Python, NumPy, pandas, SciPy, statsmodels and python-docx:

```
python phase5.py /path/to/JonesCW_Kuwait_SaudiArabia.sav /path/to/supplement.docx /path/to/output
```
Put JonesCW_SPSS_Output.docx beside the SAV to enable the SPSS coefficient-table cross-check. The bundled numeric SAV reader supports this particular archive layout. No original participant-level data are bundled. The one-record recoding CSV contains hypothetical model coefficients, not questionnaire records or IDs. Results concern retrospective diagnostics and are not preregistered. Read analysis_plan.md for specification choices and extensions. The candidate items' original wording and scoring remain unresolved. All moderation is conditional on observed post-treatment covariates, so effects are descriptive associations unless stability and missingness assumptions hold.

## Output map
- appendix_E.csv, spss_regression_crosscheck.csv: published rounded coefficients/SEs and archived coefficient tables (including duplicated pooled tolerance).
- original_religiosity.csv, demographic_moderators.csv, religiosity_multiverse.csv, subgroups.csv: published and alternative moderation analyses.
- joint_demographic_family.csv, joint_moderation.csv, joint_subgroups.csv, site_moderation.csv: joint-score and correlated standardized moderation estimates.
- shrinkage.csv, sampling_covariance.csv: normal likelihood and hierarchical prior sensitivity.
- posttreatment_balance.csv, religiosity_distribution.csv, religiosity_missing_stress.csv, joint_missing_religiosity.csv, one_record_recoding.csv, balanced_recoding_stress.csv: response stability and hypothetical classification stress tests.
- stereotype_midpoints.csv, stereotype_correlations.csv, stereotype_moderation.csv: construct and mechanism diagnostics.
- missing_bounds.csv, itemwise_bounds.csv: finite-sample endpoint bounds for scalar available-index or fully weighted item-score targets, including all possible allocations of excluded cases. Not confidence intervals.
