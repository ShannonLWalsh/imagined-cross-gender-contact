# Phase 6C — targeted full-text verification

Run `python check_statistics.py` with Python, SciPy, NumPy and statsmodels installed. This regenerates six CSV tables from transcribed published summaries, without respondent-level data. These are arithmetic and summary-statistic checks, NOT replications from raw data. All decisions and multiplicity families are retrospective.

Sources: Hao et al. (2022), DOI 10.16719/j.cnki.1671-6981.20220420, pp. 920–922 and Table 3 (p. 921); Van Vugt & Iredale (2013), DOI 10.1111/j.2044-8295.2011.02093.x, final version pp. 6–10; Iredale et al. (2008), pp. 389–390; Stefkovics (2026), DOI 10.1093/poq/nfag022, supplement Tables S5–S10.

Hao: Welch comparisons are unadjusted reconstructions from rounded summary values, not the authors' covariate-adjusted models. Resource extraction is reversed so positive values always favor cooperation. Holm across three outcomes within each sex is illustrative, not a reconstruction of a prespecified family.

Van Vugt: tail probabilities assume printed test statistics and dfs are accurate; a mismatch does not identify which printed number is wrong. Partial eta squared is implied by F and dfs, and need not equal generalized eta squared. Round change checks assume 20 subjects per condition, as implied by the published dfs, and reproduce independent-sample calculations; proper paired inference needs within-person covariance. Iredale interaction assumes 15 per cell as implied by printed dfs, but five reported exclusions make this uncertain; the reconstruction is diagnostic only.

ESS: interval calculations use rounded coefficients/SEs and normal critical values. Holm uses printed p-values (0.001 substituted conservatively for <0.001); the male-specific family is separate from the common-effect family. The S10 'Offend' interaction was not displayed, and its displayed interviewer coefficient is from a model without the interaction; do not treat it as an independently estimated male-specific coefficient. The 11-test correction conservatively includes that p-value. No individual-level ESS replication performed.

Other sources reviewed qualitatively: Benstead (2014), DOI 10.1093/ijpor/edt024; Mikołajczak et al. (2025), DOI 10.1177/13684302241311544. No pooled meta-analysis: intervention, comparator, outcome, and samples differ; some samples overlap.
