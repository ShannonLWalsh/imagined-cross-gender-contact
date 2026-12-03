# Jones (2024), Phase 2 — psychometric and outcome-selection audit

## Reproduction
The original SAV is required; the package does not redistribute participant-level data. SHA256: `cad4478f40643a7a3b261418a78a2cc8598c278f63ab409615babdb951a091f2`.

Python 3 with numpy 2.3.5, pandas 2.2.3, scipy 1.17.0, statsmodels 0.14.6, matplotlib 3.10.8. Run from the extracted directory:

```
python phase2.py /path/to/JonesCW_Kuwait_SaudiArabia.sav ./results
python diagnostic_extension.py /path/to/JonesCW_Kuwait_SaudiArabia.sav ./results
```

The numeric-only reader is the Phase 1 decoder for this archive's layout; the main script independently verifies seven reverse scores and all five published outcome definitions. No use of native SPSS. Seeds 20261201 and 20261202. `analysis_plan.md` was written before this phase's main multiverse calculation, but prior analyses had already revealed effects. `diagnostic_extension.py` contains additional post-main-run diagnostics: paired bootstrap changes in alpha/average inter-item correlation (4,000 stratified resamples); fixed-margin two-step polychoric correlations via bivariate Gaussian quadrature, no PSD smoothing or polychoric parallel analysis; joint site interactions. All are exploratory.

## Outputs
- `multiverse_fixed.csv`: 278 rows, all subsets >=2 within each domain and site/pool, separately for documented and candidate-inclusive full-battery complete samples. Includes repeated item formulas on different reference samples. `multiverse_varying.csv`: 556 rows, available-case and subset-complete variants; formulas may repeat across families. Neither counts independent tests. `singletons_fixed.csv` has 58 single-item rows. `multiverse_summary.csv` aggregates fixed specifications; `equal_size_ranks.csv` and `equal_size_specifications.csv` show comparable cardinality selections.
- `reliability.csv`, `item_correlations.csv`, `item_rest.csv`, `paired_reliability_changes.csv`, `item_distributions.csv`: measurement audit; percentile bootstrap CIs stratified by site and arm. Negative alpha is retained. Pooled within-site/arm centering is sensitivity only. `polychoric_pairs.csv`, `polychoric_summary.csv`: ordinal correlation sensitivity, ordinal alpha is a latent-response standardized consistency summary, not observed-score reliability. `parallel_analysis.csv`, `component_loadings.csv`: exploratory component retention by Pearson/Spearman permutation parallel analysis, not a confirmatory factor model.
- `selection_contrasts.csv`: treatment effect on within-person published-item mean minus candidate response, on same fixed sample. Not evidence of intent or a test of original selection process. `candidate_polarity.csv`: stress tests, reversing undocumented variables is NOT a recommended specification. `content_contrasts.csv`, `full_index_missingness.csv`: substantive contrasts and scoring-rule sensitivity.
- `joint_sensitivity.csv`: 84 rows, equal-domain and equal-item weighting, all 4 candidate inclusion options, three domain sets and available-item benchmark; some rows repeat because excluded domains make candidate status immaterial. `joint_site_interactions.csv`: 8 exploratory design/site contrasts. Pooled regression uses site fixed effect with HC2 robust SE and t-reference. Site-specific d uses within-arm pooled SD; pooled standardized coefficient uses within-site/arm SD. Figure CI bars divide raw HC2 interval by fixed observed SD, not full sampling uncertainty of Cohen d. All p values unadjusted unless noted in the accompanying analysis.
- Two PNG specification curves: candidate-inclusive domain, all >=2 subsets, on fixed sample; published diamond, expanded square. No rank across substantively different domains.

## Interpretation limits
Archived `o_r_wrong` and `litter_r` may represent dogmatism and littering but exact original wording/scoring are unconfirmed. Including them as stored is a conditional sensitivity analysis. The original questionnaire and selection history remain unavailable. Within-domain subset comparisons cannot identify which psychological construct is most valid or establish selective reporting. No measurement invariance, mediation, behavioral change, or long-term impact is established. Complete-case analyses condition on post-treatment response availability, not all randomized participants. No classroom identifiers; individual-level HC2 inference assumes independent observations. Phase 3 will evaluate joint inference and multiplicity more fully.
