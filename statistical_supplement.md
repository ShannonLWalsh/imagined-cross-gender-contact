# Statistical supplement

**Shannon L. Walsh** · [ORCID: 0009-0009-7755-0223](https://orcid.org/0009-0009-7755-0223)

## Imagined Contact with a Woman versus a Man: A Reanalysis of Men's Civic and Prosocial Survey Responses in Kuwait and Saudi Arabia

Companion to the revised article (official AI review response, December 2026). All additional analyses are retrospective; this supplement documents the methods and supporting results of the same-data reassessment. Tables below are selected for interpretation, not a substitute for the complete CSVs. Signs are female-character minus male-character, or female minus male interviewer in S7. The original experimental outcomes range from 1 to 7. Intervals are unadjusted unless expressly labeled. F and M denote the female-character and male-character conditions. Full references appear in the main article. Original data: [Jones (2023)](https://doi.org/10.7910/DVN/9RU8WI) and [Jones and Mitchell](https://doi.org/10.7910/DVN/8FBFZK). The supporting materials are available in the [public GitHub repository](https://github.com/ShannonLWalsh/imagined-cross-gender-contact). Repository-relative file paths identify the supporting files; in the PDF, these link to the corresponding files on GitHub.

## S1. Original reproduction and outcome definitions

The original SAV has 389 retained cases; treatment is stored as 1 = woman, 2 = man. Recode reverse-keyed items as 8 − raw response, and take means over available items. Openness uses o_twosides and o_r_onecorrect; egalitarianism uses w_improve and w_equalpay; rule-following uses govben_r, bribe_r, speed_r, exagres_r and hirefamily_r; law-abidingness is its bribe_r/speed_r subset. Saudi tolerance uses q7a, q7b_r, q7c, q7d. The archived scoring checks cover 16 transformations and 182 displayed SPSS statistics. ID uniqueness holds within site, not globally. Original classroom allocation and excluded-case assignments are unknown. All source-derived labels remain as archived; the candidate items are not validated additions.


*Table S1.* Arm-level descriptive statistics and conventional equal-variance confidence intervals for the published available-item outcomes.

| Site | Outcome | n (F) | F mean (SD) | n (M) | M mean (SD) | Difference [95% CI] |
|---|---|---:|---:|---:|---:|---:|
| Kuwait | Openness | 98 | 5.15 (1.31) | 91 | 4.68 (1.33) | 0.477 [0.098, 0.856] |
| Kuwait | Egalitarianism | 98 | 4.14 (1.76) | 91 | 3.51 (1.46) | 0.627 [0.160, 1.094] |
| Kuwait | Rule-following | 97 | 5.55 (0.90) | 87 | 5.28 (0.94) | 0.273 [0.005, 0.540] |
| Kuwait | Law-abidingness | 97 | 5.81 (1.02) | 87 | 5.49 (1.19) | 0.320 [-0.001, 0.642] |
| Saudi Arabia | Openness | 93 | 5.01 (1.15) | 96 | 4.58 (1.39) | 0.427 [0.061, 0.793] |
| Saudi Arabia | Egalitarianism | 89 | 3.52 (1.59) | 94 | 3.43 (1.47) | 0.091 [-0.356, 0.539] |
| Saudi Arabia | Rule-following | 92 | 5.56 (0.73) | 96 | 5.65 (0.84) | -0.092 [-0.319, 0.135] |
| Saudi Arabia | Law-abidingness | 92 | 5.89 (0.95) | 96 | 5.81 (1.13) | 0.079 [-0.222, 0.380] |
| Saudi Arabia | Tolerance | 92 | 4.33 (1.16) | 96 | 4.01 (1.05) | 0.318 [0.001, 0.636] |

Full-precision descriptive statistics: [`reporting/arm_level_descriptives.csv`](reporting/arm_level_descriptives.csv).


**Complete output and methods:** [`phase1_jones/README.md`](phase1_jones/README.md); [`phase1_jones/scoring_checks.csv`](phase1_jones/scoring_checks.csv); [`phase1_jones/spss_output_crosscheck.csv`](phase1_jones/spss_output_crosscheck.csv); [`phase1_jones/contrasts.csv`](phase1_jones/contrasts.csv); [`phase1_jones/questionnaire_crosswalk.csv`](phase1_jones/questionnaire_crosswalk.csv); [`phase1_jones/id_audit.csv`](phase1_jones/id_audit.csv); [`phase1_jones/stimulus_image_audit.csv`](phase1_jones/stimulus_image_audit.csv)


## S2. Reliability and conditional item selection

Use the same full-battery complete sample within each domain for all subsets of at least two items. The 278 fixed and 556 varying-sample specifications and 58 singleton rows include repeated scoring formulas. Candidate-inclusive results use unconfirmed o_r_wrong and litter_r as archived; reversing them is a stress test, not a validated alternative. Alpha percentile intervals use stratified bootstrap; polychoric estimates are fixed-margin two-step approximations. Parallel analysis is exploratory and does not establish invariance. The pooled four-specification openness comparison below holds N constant. Higher alpha is not proof of superior construct validity. Candidate correlations and ceiling diagnostics are reported in S10. In the archived polarity stress test, the four hypothetical scoring combinations yield pooled point estimates .205–.237 on N = 335. As-archived scoring is more plausible given the positive pairwise associations; reversal is an extreme sensitivity check only, not a validated alternative.

*Table S2.* Fixed-sample openness scoring sensitivity (pooled N = 369).

| items | n | alpha | difference | d | p |
| --- | --- | --- | --- | --- | --- |
| o_twosides;o_r_onecorrect | 369 | 0.04257 | 0.427 | 0.330 | 0.00162 |
| o_twosides;o_r_wrong | 369 | 0.08130 | 0.109 | 0.08634 | 0.408 |
| o_r_onecorrect;o_r_wrong | 369 | 0.367 | 0.247 | 0.175 | 0.09276 |
| o_twosides;o_r_onecorrect;o_r_wrong | 369 | 0.247 | 0.261 | 0.230 | 0.02773 |

**Complete output and methods:** [`phase2_jones/README.md`](phase2_jones/README.md); [`phase2_jones/analysis_plan.md`](phase2_jones/analysis_plan.md); [`phase2_jones/reliability.csv`](phase2_jones/reliability.csv); [`phase2_jones/item_correlations.csv`](phase2_jones/item_correlations.csv); [`phase2_jones/paired_reliability_changes.csv`](phase2_jones/paired_reliability_changes.csv); [`phase2_jones/polychoric_summary.csv`](phase2_jones/polychoric_summary.csv); [`phase2_jones/parallel_analysis.csv`](phase2_jones/parallel_analysis.csv); [`phase2_jones/multiverse_fixed.csv`](phase2_jones/multiverse_fixed.csv); [`phase2_jones/multiverse_varying.csv`](phase2_jones/multiverse_varying.csv); [`phase2_jones/singletons_fixed.csv`](phase2_jones/singletons_fixed.csv); [`phase2_jones/selection_contrasts.csv`](phase2_jones/selection_contrasts.csv); [`phase8_jones/polarity_stress.csv`](phase8_jones/polarity_stress.csv)


## S3. Joint inference, specification search and shrinkage

The formal score and estimator definitions appear in Section 3 of the revised manuscript. The fixed-weight estimator is implemented in [`phase3_jones/phase3.py`](phase3_jones/phase3.py), which conditions on the nonmissing score mask and recomputes the Welch variance after each retained-assignment permutation. Standardization and HC2 site-adjusted regression are implemented in [`revision/diagnostics.py`](revision/diagnostics.py); the matched raw-score refits are archived in [`phase8_jones/table2_refit.csv`](phase8_jones/table2_refit.csv). A focused formula check against the archived results is documented in [`review_revision/README.md`](review_revision/README.md) and [`review_revision/estimand_checks.csv`](review_revision/estimand_checks.csv). It checks observed-score estimates and scale/variance definitions, not fresh permutation draws or independent randomization validity.

The 49,999 synchronized permutations preserve retained within-site arm totals and all observed item correlations; the reference distribution is conditional on complete individual randomization and the sharp null, including fixed selection/missingness. Pooled permutation estimators use fixed site weights; the manuscript composite regression uses site fixed effects and HC2 t-reference. These are distinct estimators. Holm families cover nine site-specific, four pooled, 13 combined published contrasts; 24 fixed shared-battery aggregate tests; and the expanded 40-test diagnostic family (24 fixed, six documented-only, eight Saudi fixed, two Saudi documented). Dependence-aware maxT does not guarantee strong FWER control absent appropriate subset-null exchangeability. The 197-comparison search is a hypothetical stress test, not a historical selection model. Overlapping hypotheses do not invalidate Holm by themselves, but duplicates can make it conservative and mixing scoring, samples and sites is not a correction for the complete research process. The principal documented-only score was prioritized after seeing the alternatives. Figure S1 displays the complete shared-battery universe of 30 archived rows (ten choices per site or pooled setting), in a common order of the pooled estimates. The chart includes duplicated Saudi estimates when the samples coincide. No extra inference is attached to the ordering. Standardized-domain sensitivity and the documented-only site contrast are in S10. Directional tests and conjunctions are secondary. Hierarchical estimates average six standardized site-domain effects equally, with plug-in sampling covariance and half-normal heterogeneity scales; no inference to a population of countries. Standardized composite effects and this mean are different estimands. Equivalence margins ±.20 and ±.30 SD are illustrative, not validated minimum important effects.

*Table S3.* Hierarchical shrinkage under alternative prior scales; equal-site/domain average of standardized effects.

| family | prior | raw | posterior_mean | lower | upper |
| --- | --- | --- | --- | --- | --- |
| documented9 | skeptical | 0.209 | 0.183 | 0.07303 | 0.294 |
| documented9 | moderate | 0.209 | 0.200 | 0.08595 | 0.315 |
| documented9 | wide | 0.209 | 0.206 | 0.09067 | 0.322 |
| published_fixed11 | skeptical | 0.203 | 0.178 | 0.06738 | 0.289 |
| published_fixed11 | moderate | 0.203 | 0.195 | 0.07999 | 0.310 |
| published_fixed11 | wide | 0.203 | 0.201 | 0.08463 | 0.317 |
| expanded11 | skeptical | 0.160 | 0.136 | 0.02322 | 0.250 |
| expanded11 | moderate | 0.160 | 0.151 | 0.03297 | 0.270 |
| expanded11 | wide | 0.160 | 0.157 | 0.03690 | 0.277 |

**Complete output and methods:** [`phase3_jones/README.md`](phase3_jones/README.md); [`phase3_jones/analysis_plan.md`](phase3_jones/analysis_plan.md); [`phase3_jones/tests.csv`](phase3_jones/tests.csv); [`phase3_jones/adjustments.csv`](phase3_jones/adjustments.csv); [`phase3_jones/omnibus.csv`](phase3_jones/omnibus.csv); [`phase3_jones/replication_conjunction.csv`](phase3_jones/replication_conjunction.csv); [`phase3_jones/selection_robustness.csv`](phase3_jones/selection_robustness.csv); [`phase3_jones/shrinkage.csv`](phase3_jones/shrinkage.csv); [`phase3_jones/prior_scales.csv`](phase3_jones/prior_scales.csv); [`phase3_jones/sampling_covariance.csv`](phase3_jones/sampling_covariance.csv); [`phase8_jones/joint_family_40.csv`](phase8_jones/joint_family_40.csv); [`phase2_jones/joint_site_interactions.csv`](phase2_jones/joint_site_interactions.csv)


## S4. Missing responses and excluded questionnaires

Two bounds target different estimands: published available-item indices with missing whole scores, versus intended full-item scores with missing constituents assigned scale endpoints. For each site enumerate the allocation of three Kuwaiti and six Saudi excluded cases to either condition, allowing their scores to range from 1 to 7. Pooled bounds retain fixed site weights. These are sample identification regions and not population confidence intervals. They make no missing-at-random assumption but rely on the known scale and exclusion totals. The documented openness, Kuwait egalitarianism and Saudi tolerance full-item lower bounds remain positive; the broader composites do not.

*Table S4.* Finite-sample identification bounds for full-item means, with and without excluded questionnaires.

| site | outcome | retained_low | retained_high | full_low | full_high |
| --- | --- | --- | --- | --- | --- |
| Kuwait | pub | 0.06889 | 0.845 | -0.03803 | 0.942 |
| Saudi | pub | -0.03930 | 0.305 | -0.254 | 0.508 |
| Kuwait | exp | -0.01004 | 0.763 | -0.116 | 0.862 |
| Saudi | exp | -0.07292 | 0.263 | -0.293 | 0.474 |
| Kuwait | openness_pub | 0.143 | 0.781 | 0.03036 | 0.886 |
| Saudi | openness_pub | 0.286 | 0.537 | 0.05113 | 0.742 |
| Kuwait | openness_exp | -0.04248 | 0.587 | -0.151 | 0.692 |
| Saudi | openness_exp | 0.155 | 0.386 | -0.08567 | 0.604 |
| Kuwait | rule_pub | -0.202 | 0.848 | -0.324 | 0.964 |
| Saudi | rule_pub | -0.251 | 0.02687 | -0.516 | 0.293 |
| Kuwait | rule_exp | -0.253 | 0.795 | -0.379 | 0.916 |
| Saudi | rule_exp | -0.221 | 0.05301 | -0.496 | 0.328 |
| Kuwait | egalitarianism | 0.266 | 0.905 | 0.167 | 0.983 |
| Saudi | egalitarianism | -0.153 | 0.352 | -0.355 | 0.549 |
| Saudi | tolerance | 0.212 | 0.416 | 0.01619 | 0.589 |
| Saudi | sa_pub | 0.02340 | 0.333 | -0.186 | 0.528 |
| Saudi | sa_exp | -0.00181 | 0.302 | -0.215 | 0.502 |
| Pooled | egalitarianism | 0.06003 | 0.633 | -0.09149 | 0.769 |
| Pooled | exp | -0.04092 | 0.518 | -0.204 | 0.670 |
| Pooled | openness_exp | 0.05447 | 0.488 | -0.119 | 0.649 |
| Pooled | openness_pub | 0.213 | 0.662 | 0.04064 | 0.815 |
| Pooled | pub | 0.01577 | 0.580 | -0.145 | 0.727 |
| Pooled | rule_exp | -0.237 | 0.431 | -0.437 | 0.625 |
| Pooled | rule_pub | -0.226 | 0.445 | -0.419 | 0.632 |

**Complete output and methods:** [`phase5_jones/missing_bounds.csv`](phase5_jones/missing_bounds.csv); [`phase5_jones/itemwise_bounds.csv`](phase5_jones/itemwise_bounds.csv); [`phase8_jones/bounds_refit.csv`](phase8_jones/bounds_refit.csv)


## S5. Response-style diagnostics

Separate agreement from action justifiability. The balanced favorable agreement contrast is half the difference between average raw positive-keyed and negative-keyed responses. It is not a validated acquiescence measure. The 19,999 synchronized permutations compare observed response patterns; clip scores to 2–6 or map categories 1–3, 4 and 5–7 to 1, 4 and 7 respectively. Threshold differences sum exactly to the mean difference. Endpoint, midpoint, response completeness, within-person dispersion and uniform shift diagnostics cannot separate content-sensitive self-presentation from true changes in attitude. Family-specific Holm corrections are not corrections across all 854 diagnostics.

*Table S5.* Keying contrast: average favorable content-sensitive response differences.

| battery | n | difference | ci_low | ci_high | p | holm |
| --- | --- | --- | --- | --- | --- | --- |
| shared9 | 338 | 0.435 | 0.210 | 0.660 | 0.00015 | 0.00360 |
| shared11 | 335 | 0.242 | 0.04883 | 0.434 | 0.01425 | 0.228 |
| shared9_on11 | 335 | 0.416 | 0.191 | 0.641 | 0.00025 | 0.00450 |

**Complete output and methods:** [`phase4_jones/README.md`](phase4_jones/README.md); [`phase4_jones/analysis_plan.md`](phase4_jones/analysis_plan.md); [`phase4_jones/diagnostics.csv`](phase4_jones/diagnostics.csv); [`phase4_jones/category_probabilities.csv`](phase4_jones/category_probabilities.csv); [`phase4_jones/threshold_summary.csv`](phase4_jones/threshold_summary.csv); [`phase4_jones/uniform_shift.csv`](phase4_jones/uniform_shift.csv)


## S6. Moderator and stereotype diagnostics

Religiosity is coded 1 religious, 2 somewhat, 3 not religious. The female-indicator interaction is positive when the favorable treatment difference increases with lower reported religiosity. The published syntax uses treatment 1/2, not the appendix’s 0/1 coding. The 39 individual demographic tests, 18 joint demographic tests, combined 57 and 126-specification religiosity families are alternative retrospective diagnostics. Neither absence of a significant demographic balance difference nor uniform missing-category imputations establishes individual moderator stability. On the expanded fixed battery, the nine arm-uniform assignments of the 16 missing religiosity reports yield interaction slopes .320–.486 (nominal p = .00062–.0217); see the linked missing-religiosity table. These assignments do not bound arbitrary respondent-specific imputations. The balanced adjacent reclassification stress intentionally selects outcome-informed exchanges within arm and site, preserving all category totals. It is not an estimated misclassification model. The 42 stereotype moderation tests are imprecise and do not identify mediation or benevolent sexism; warmth and truthfulness are distinct ratings. Age is recorded in only 23 Saudi cases. MDEs are precision diagnostics conditional on observed SEs. Within-site and direct site-by-moderator contrasts are also reported in S10. Site-specific differences in significance do not identify stronger moderation in Saudi Arabia.

*Table S6.* Pooled linear interactions with decreasing reported religiosity.

| family | n | b | lo | hi | p | holm_all | holm_57 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| published | 319 | 0.474 | 0.184 | 0.765 | 0.00146 | 0.02624 | 0.08311 |
| expanded | 319 | 0.462 | 0.176 | 0.748 | 0.00162 | 0.02760 | 0.09092 |

**Complete output and methods:** [`phase5_jones/README.md`](phase5_jones/README.md); [`phase5_jones/analysis_plan.md`](phase5_jones/analysis_plan.md); [`phase5_jones/appendix_E.csv`](phase5_jones/appendix_E.csv); [`phase5_jones/spss_regression_crosscheck.csv`](phase5_jones/spss_regression_crosscheck.csv); [`phase5_jones/demographic_moderators.csv`](phase5_jones/demographic_moderators.csv); [`phase5_jones/joint_demographic_family.csv`](phase5_jones/joint_demographic_family.csv); [`phase5_jones/joint_moderation.csv`](phase5_jones/joint_moderation.csv); [`phase5_jones/joint_subgroups.csv`](phase5_jones/joint_subgroups.csv); [`phase5_jones/religiosity_multiverse.csv`](phase5_jones/religiosity_multiverse.csv); [`phase5_jones/shrinkage.csv`](phase5_jones/shrinkage.csv); [`phase5_jones/posttreatment_balance.csv`](phase5_jones/posttreatment_balance.csv); [`phase5_jones/joint_missing_religiosity.csv`](phase5_jones/joint_missing_religiosity.csv); [`phase5_jones/balanced_recoding_stress.csv`](phase5_jones/balanced_recoding_stress.csv); [`phase5_jones/stereotype_midpoints.csv`](phase5_jones/stereotype_midpoints.csv); [`phase5_jones/stereotype_moderation.csv`](phase5_jones/stereotype_moderation.csv); [`phase8_jones/moderator_family_57.csv`](phase8_jones/moderator_family_57.csv)


## S7. Auxiliary interviewer-gender audit (Jones & Mitchell, 2025)

The survey includes 4,411 records; Saudi Arabia excluded because only one of 322 male respondents was interviewed by a woman. Table 5 and 6 focal coefficients reproduce closely, not every model coefficient. Weighted N is a sum of weights, not the number of cases or effective N. Cluster groups are provisional because true interviewer identifiers are unknown. District overlap weighting balances fitted predictors by construction; AUC is in-sample, and intervals condition on estimated weights. Country heterogeneity is approximate. The ordinal threshold and missing-score analyses are exploratory. Jordan did not administer attendance. The nonresponse syntax uses `<6` where `<=6` is required. All alternative models remain observational.

*Table S7.* Religious-attendance coefficient under alternative survey variance assumptions.

| variance | n | beta | se | lo | hi | p |
| --- | --- | --- | --- | --- | --- | --- |
| published | 1318 | 0.139 | 0.04907 | 0.04247 | 0.235 | 0.00477 |
| HC2 | 1318 | 0.139 | 0.04680 | 0.04693 | 0.231 | 0.00309 |
| id | 1318 | 0.139 | 0.116 | -0.09253 | 0.370 | 0.236 |
| idsex | 1318 | 0.139 | 0.119 | -0.09745 | 0.375 | 0.247 |
| idregion | 1318 | 0.139 | 0.106 | -0.06959 | 0.347 | 0.191 |
| district | 1318 | 0.139 | 0.127 | -0.123 | 0.400 | 0.286 |
| datekey | 1318 | 0.139 | 0.06519 | 0.00952 | 0.268 | 0.03559 |

**Complete output and methods:** [`phase6b_jones/README.md`](phase6b_jones/README.md); [`phase6b_jones/table2_replication.csv`](phase6b_jones/table2_replication.csv); [`phase6b_jones/tables5_6_reconciliation.csv`](phase6b_jones/tables5_6_reconciliation.csv); [`phase6b_jones/model_sensitivity.csv`](phase6b_jones/model_sensitivity.csv); [`phase6b_jones/identifier_audit.csv`](phase6b_jones/identifier_audit.csv); [`phase6b_jones/geographic_support.csv`](phase6b_jones/geographic_support.csv); [`phase6b_jones/assignment_models.csv`](phase6b_jones/assignment_models.csv); [`phase6b_jones/overlap_weight_models.csv`](phase6b_jones/overlap_weight_models.csv); [`phase6b_jones/country_sensitivity.csv`](phase6b_jones/country_sensitivity.csv); [`phase6b_jones/heterogeneity.csv`](phase6b_jones/heterogeneity.csv); [`phase6b_jones/religiosity_encodings.csv`](phase6b_jones/religiosity_encodings.csv); [`phase6b_jones/religiosity_missing_bounds.csv`](phase6b_jones/religiosity_missing_bounds.csv); [`phase6b_jones/joint_signed.csv`](phase6b_jones/joint_signed.csv); [`phase6b_jones/common_sample_content_contrast.csv`](phase6b_jones/common_sample_content_contrast.csv)


## S8. External evidence and summary-statistic audits

Van Vugt and Iredale (2013) and Iredale et al. (2008) report male monetary contribution differences under female observation. Donations are probabilistically incentivized, and the 2013 second experiment also measures volunteering sign-up without follow-up. Ninety participants overlap across the first experiment and the earlier paper. Reported sex-by-audience interactions are inconclusive; the earlier exclusion counts do not reconcile with the printed degrees of freedom. Recalculation from the final 2013 article's statistics shows, for example, that F(1,38) = 3.69 implies p = .0623 for female versus no observer volunteering, not p < .05. Round-specific t-tests appear to use independent-sample degrees of freedom despite repeated decisions. These findings do not invalidate all monetary contribution evidence; they limit precision and independence. Reputationally motivated contributions can benefit others without establishing enduring dispositions.

Hao et al. (2022), Table 3: male contrasts reconstructed from 21 treated and 16 control observations, with favorable direction harmonized; Welch p and Holm across three tasks. Task order is fixed; payments unverified. Stefkovics (2026), Supplement S5–S10: two of eleven common-effect associations (workplace insults, equal payments) survive Holm. Separately, ten outcomes show the interaction term; three male-reference policy associations (parliament, insults, payments) survive Holm (upper bounds .010, .032, .010; eleven-slot sensitivity with p = 1 for the unavailable term: .011, .036, .011). The Offend stereotype outcome has no displayed interaction term. Its main interviewer coefficient does not establish a separate male-specific contrast. The revised table [`revision/ess_male_interaction_models.csv`](revision/ess_male_interaction_models.csv) excludes that row; the historical table remains available. Benstead (2014) uses only twenty interviewers and imperfect assignment. The specialized contact review and Norwegian studies motivate distinct generalization questions. The earlier external evidence register is historical: later full-text audits supersede its preliminary access and inference judgments. No pooled meta-analysis or participant-level replication of these six external studies is claimed.

*Table S8.* Reconstructed male subgroup effects in Hao et al. (2022).

| task | favorable_difference | hedges_g | lower95 | upper95 | p | holm_within_sex |
| --- | --- | --- | --- | --- | --- | --- |
| prisoner | 0.190 | 1.066 | 0.07112 | 0.309 | 0.00269 | 0.00808 |
| resource | -12.290 | -0.632 | -24.268 | -0.312 | 0.04464 | 0.08929 |
| public_goods | 1.750 | 0.07598 | -13.763 | 17.263 | 0.819 | 0.819 |

**Complete output and methods:** [`phase6_jones/evidence_register.md`](phase6_jones/evidence_register.md); [`phase6c_jones/README.md`](phase6c_jones/README.md); [`phase6c_jones/hao_table3_reconstruction.csv`](phase6c_jones/hao_table3_reconstruction.csv); [`phase6c_jones/ess_summary_audit.csv`](phase6c_jones/ess_summary_audit.csv); [`phase6c_jones/ess_male_coefficients.csv`](phase6c_jones/ess_male_coefficients.csv); [`phase6c_jones/reported_statistic_audit.csv`](phase6c_jones/reported_statistic_audit.csv); [`phase6c_jones/round_change_independent_reconstruction.csv`](phase6c_jones/round_change_independent_reconstruction.csv); [`phase6c_jones/iredale_conditional_interaction.csv`](phase6c_jones/iredale_conditional_interaction.csv)


## S9. Verification and limitations

The claim matrix and numerical-source register document the analytical record; the broader multiplicity corrections and current claim matrix supersede earlier strength judgments. The 205 separate-implementation arithmetic checks use the same decoded dataset and reproduce original contrasts, composite regressions, missing-data bounds and pooled religiosity interactions; they are not 205 independent studies or tests. A critic separately reported agreement using pyreadstat; their code was not independently inspected. The new targeted diagnostics are documented in S10. See the repository README for executable verification, source hash matching and remaining limitations. All additional analyses are retrospective. Unknown candidate wording and historical item selection, original allocation structure, excluded cases and auxiliary interviewer identifiers limit interpretation.


**Complete output and methods:** [`phase7_jones/claim_matrix.csv`](phase7_jones/claim_matrix.csv); [`phase7_jones/numerical_anchors.csv`](phase7_jones/numerical_anchors.csv); [`phase8_jones/formula_checks.csv`](phase8_jones/formula_checks.csv); [`phase8_jones/review.md`](phase8_jones/review.md); [`input_manifest.csv`](input_manifest.csv); [`README.md`](README.md)


## S10. Targeted sensitivity and design diagnostics

The supplementary analyses added after prepublication critical feedback are bounded to the requested checks; all are retrospective. The script `revision/diagnostics.py` uses the original numeric SAV decoder, reconstructs the documented and matched samples, fits OLS with HC2 t-reference uncertainty, and extracts earlier permutation and moderator outputs. The principal aggregate uses all complete documented respondents (N = 338); the matched N = 335 sample is retained for comparing scoring only. The site-by-treatment contrast is the coefficient of the female × Kuwait indicator in the saturated two-site regression. It is not a country-level causal contrast. No new permutation family or full-pipeline rerun is claimed.

![Shared-battery specification display](figures/specification_curve.png){width=100%}

*Figure S1.* All ten archived raw-point shared-battery specifications for each setting. D = complete documented-item sample; M = complete matched candidate-item sample; O and R denote added openness and rule candidate items; domain/item = equal-domain/equal-item weights. The primary retrospective specification is marked with a square. Points and normal-reference 95% intervals are from the fixed-site-weight permutation-analysis estimators (not simultaneous intervals). The order is by pooled estimate; duplicated rows arising from identical samples are shown for transparency. See S3 for the distinct Saudi four-domain battery and the broader multiplicity families. No new selection-adjusted inference is attached to this figure.

*Table S9.* Standardized-domain sensitivity (HC2 t-reference pooled estimates; interval estimates condition on sample-derived scales).

| Battery | SD basis | N | Difference [95% CI] | p |
|---|---|---:|---:|---:|
| Documented | Pooled | 338 | .212 [.095, .330] | .00044 |
| Documented | Within site | 338 | .205 [.088, .323] | .00064 |
| Matched published | Pooled | 335 | .206 [.088, .323] | .00066 |
| Matched published | Within site | 335 | .199 [.081, .316] | .00097 |
| Expanded | Pooled | 335 | .162 [.040, .284] | .00920 |
| Expanded | Within site | 335 | .156 [.035, .277] | .01159 |

Pooled regressions include site fixed effects. Domain means are divided by their sample SD calculated across arms (and centered at the corresponding mean); equal weighting of the three standardized domains targets mean domain-SD units, not SD units of the final composite. All setting-specific estimates, domain SDs and the documented-only site interaction are in the linked outputs.

*Table S10.* Rule-following observed-scale headroom, fixed Kuwaiti six-item sample (N = 167).

| Item | Male-condition headroom | Female − male [95% CI] |
|---|---:|---:|
| Government benefits | 2.190 | .304 [−.242, .849] |
| Bribery | .456 | .115 [−.223, .452] |
| Speeding | 2.443 | .602 [.108, 1.097] |
| Exaggeration | 2.013 | .376 [−.120, .872] |
| Hiring family | 1.329 | .181 [−.332, .695] |
| Littering candidate | .494 | −.143 [−.525, .239] |

Headroom is seven minus the male-condition mean, not a latent censoring adjustment. The pooled observed ceiling is 75.8% for litter_r and 82.1% for bribery. The treatment contrast in the within-person bribery-minus-candidate difference is .257 [−.072, .587], p = .125 (HC2). The documented-mean-minus-candidate contrast is .458 [.144, .772], p = .00448. These contrasts are descriptive and not new confirmatory tests. The documented-only Kuwaiti item decomposition separately holds N = 169 for the rule index and N = 186 for the equality index. All nine shared items and two candidates have ceiling, floor and mean summaries in the linked output. No correction for unobserved latent variation is identified.

The original study compared effect magnitudes with the Miles and Crisp (2014) meta-analytic benchmark. That comparison is less informative if attention is concentrated on significant contrasts: under a normal-reference approximation with SE = √(2/95) = .145, the two-sided .05 threshold is |d̂| ≈ .284. For hypothetical true effects of .10, .15 and .30, expected absolute estimates conditional on significance are .352, .362 and .406, respectively (exaggeration ratios 3.52, 2.42 and 1.35; Gelman and Carlin, 2014). These design calculations illustrate possible Type M error, not actual inflation in Jones’s estimates; the relevant selection process and true effects are unknown. The meta-analytic benchmark covers different outcomes and settings and is not immune to small-study or reporting-selection concerns. It cannot independently validate effect magnitudes here.

*Table S11.* Hypothetical Type M design calculations (normal reference, 95 per arm).

| Assumed true d | Power | Expected absolute significant estimate | Type M ratio |
|---:|---:|---:|---:|
| .10 | .106 | .352 | 3.52 |
| .15 | .179 | .362 | 2.42 |
| .20 | .281 | .374 | 1.87 |
| .30 | .543 | .406 | 1.35 |
| .35 | .674 | .427 | 1.22 |

With known SE s = sqrt(2/95), assume an estimate normally distributed with mean d and SD s. Retain the tails beyond ±1.96s (exact normal .975 quantile). Divide the expectation of the absolute estimate in these tails by the total tail probability to get the conditional mean, then divide by the hypothesized true d. This follows the design-analysis principle of Gelman and Carlin (2014), but does not estimate the true effect or model the actual publication-selection process. The output also reports the conditional sign-error probability. All effect sizes are hypothetical sensitivity inputs, not external prior estimates.

*Table S12.* Existing site-specific linear interactions per category of decreasing reported religiosity (matched moderation battery).

| Setting | N | Published interaction [95% CI] | p | Expanded interaction [95% CI] | p |
|---|---:|---:|---:|---:|---:|
| Kuwait | 157 | .382 [−.084, .848] | .1071 | .455 [−.009, .919] | .0546 |
| Saudi Arabia | 162 | .569 [.218, .919] | .00164 | .469 [.130, .809] | .00709 |
| Pooled | 319 | .474 [.184, .765] | .00146 | .462 [.176, .748] | .00162 |

The pooled model includes site-specific nuisance terms. Direct Saudi-minus-Kuwait interaction contrasts: .187 [−.392, .765], p = .527 (published) and .014 [−.556, .585], p = .960 (expanded). The categorical two-degree-of-freedom pooled tests with site nuisance terms yield nominal p = .00301 and .00206. These are exploratory post-treatment subgroup analyses. See S6 for broader multiplicity and missingness diagnostics.

**Complete output and methods:** [`revision/README.md`](revision/README.md); [`revision/diagnostics.py`](revision/diagnostics.py); [`revision/standardized_composites.csv`](revision/standardized_composites.csv); [`revision/domain_sd.csv`](revision/domain_sd.csv); [`revision/documented_site_interaction.csv`](revision/documented_site_interaction.csv); [`revision/specification_curve.csv`](revision/specification_curve.csv); [`revision/item_ceiling.csv`](revision/item_ceiling.csv); [`revision/kuwait_headroom.csv`](revision/kuwait_headroom.csv); [`revision/kuwait_item_decomposition.csv`](revision/kuwait_item_decomposition.csv); [`revision/candidate_correlations.csv`](revision/candidate_correlations.csv); [`revision/type_m_design.csv`](revision/type_m_design.csv); [`revision/within_site_moderation.csv`](revision/within_site_moderation.csv); [`revision/site_moderation_contrast.csv`](revision/site_moderation_contrast.csv); [`revision/ess_male_interaction_models.csv`](revision/ess_male_interaction_models.csv).


## S11. Final reporting and archival provenance

### S11.1 Sample eligibility, item directions and effect magnitude

Table 1 in the main article inventories all principal eligibility sets. The companion CSV reports female/male arm counts for each set; exclusions cannot be assigned to arms. The principal documented-only sample includes 88/102 female and 77/96 male-condition retained Kuwaiti records (Fisher p = .26050), and 85/94 and 88/97 Saudi records (p = 1.000). These are descriptive retention comparisons, not evidence that selection is ignorable.

*Table S13.* Documented constituent response differences by sample (female minus male; original favorable scoring).

| Item | Kuwait available | Saudi available | Kuwait complete | Saudi complete |
|---|---:|---:|---:|---:|
| Consider both sides | +0.454 | +0.147 | +0.378 | +0.014 |
| Reject one correct view | +0.500 | +0.696 | +0.519 | +0.652 |
| Women in government | +0.479 | +0.291 | +0.471 | +0.224 |
| Equal pay/opportunity | +0.760 | -0.108 | +0.708 | -0.064 |
| Government benefits | +0.278 | -0.127 | +0.370 | -0.084 |
| Bribery | +0.044 | +0.186 | +0.115 | +0.172 |
| Speeding | +0.602 | -0.028 | +0.570 | +0.049 |
| Exaggeration | +0.379 | -0.405 | +0.354 | -0.388 |
| Hiring family | +0.093 | -0.091 | +0.193 | -0.175 |

Available-item denominators vary by item. Complete-case denominators are 88 versus 77 (Kuwait) and 85 versus 88 (Saudi Arabia). The item differences are correlated; counting their signs is descriptive, not an independent nine-trial test. The complete-case composite Cohen's d values use the pooled within-arm SD, .775 and .626 respectively. They differ from standardized-domain averages and hierarchical domain means. The illustrative composite Type M diagnostics condition on a hypothetical normal-reference SE of sqrt(1/88 + 1/77), two-sided .05 significance, and hypothetical true d of .15, .30 or .584; expected absolute significant estimates are .387, .428 and .597 (ratios 2.58, 1.43, 1.02). The calculations do not model selection over settings or scoring choices.

### S11.2 Provenance of candidate variables

The SAV metadata and supplied syntax establish the following sequence: govben_r, bribe_r, speed_r, litter_r, exagres_r, hirefamily_r (positions 23–28). The index just_abceg_r is computed from all except litter_r; this is consistent with the latter being position d if the index letters are item positions. Nothing confirms an item f. The raw names litter and o_wrong are absent, and the syntax supplies no compute commands for either candidate. All seven documented paired raw/reversed variables match 8 minus raw on every observed pair. The candidate names and correlations therefore support as-archived polarity, but the original transformation, item meaning and administration are unconfirmed. The adjacent o_r_onecorrect and o_r_wrong names offer additional circumstantial evidence. The letters in openmind_bd and women_ie could represent item positions or another naming convention (for example instrumental/equality); the existence, number and contents of any further administered items cannot be inferred. No selection intent is inferred.

### S11.3 Matched-score inference retained from the preceding manuscript

For the matched-sample scoring sensitivity, the same 335 respondents have all eleven documented and candidate shared items. Table S14 fixes this sample and varies only the scoring rule.

| Setting | Published-item composite | Conditional expanded composite | Expanded equal-item composite |
|---|---:|---:|---:|
| Kuwait (162) | .439 [.199, .679] | .342 [.101, .582] | .292 [.077, .508] |
| Saudi Arabia (173) | .109 [−.079, .297] | .077 [−.103, .257] | .042 [−.119, .202] |
| Pooled (335) | .268 [.117, .420] | .205 [.056, .353] | .163 [.030, .296] |

*Table S14.* HC2 t-reference estimates and unadjusted 95% confidence intervals, original score units; pooled estimates include site fixed effects. The first two columns use equal-domain weights. Expanded scoring is conditional on candidate item meaning. These are observed complete-case contrasts. Figure S2 visualizes the same matched-sample comparisons.

![Matched-sample composite differences and unadjusted 95% confidence intervals](figures/composite_effects.png){width=95%}

*Figure S2.* Female-minus-male scenario contrasts for the published and conditionally expanded equal-domain composites, on the same 335 complete-item respondents. Error bars: HC2 t-reference 95% confidence intervals; pooled models include site fixed effects. Source: regression results summarized in Table S14.


The expanded aggregate remains positive in Kuwait and the pooled sample across scoring choices. For the pooled equal-domain score the two-sided permutation p is .00052 for published items and .00644 for expanded items (the permutation analysis pools using fixed site weights, giving differences .269 and .205). Holm p across all 24 fixed-sample site-by-scoring combinations is .01196 and .07728, respectively. Thus the expanded aggregate provides nominal evidence and directional robustness, not significance under every family correction. Signed-domain tests similarly favor the pooled documented (p = .00028) and expanded (p = .00408) batteries, while the expanded unrestricted squared-statistic omnibus is inconclusive (p = .0689). The estimands and nulls differ. Including the six shared documented-only aggregate tests and ten Saudi four-domain aggregate tests produces a 40-row diagnostic family. Two-sided Holm p values are .01872 for the fixed-sample published pooled score and .15456 for its expanded counterpart; corresponding one-sided adjusted p values are .00760 and .07728. The documented-only pooled score has two-sided Holm p = .01326 in this broader family. Some rows are duplicates or highly overlapping, and the family is not an omnibus correction across every analysis in the investigation. It is a transparent sensitivity diagnostic rather than a unique inferential standard. The pooled expanded score has maxT p = .03966 within the original 24-test two-sided family; its more favorable calibration is conditional on the global sharp null. A positive point estimate across specifications should not be confused with simultaneous statistical evidence for every specification.

The Saudi four-domain comparison deserves separate reporting because tolerance was administered only in Saudi Arabia. On the 172-person fixed sample the published equal-domain difference is .164 (directional p = .03632, two-sided p = .07016); the expanded difference is .139 (directional p = .05822, two-sided p = .11352). Neither survives Holm correction across the eight Saudi fixed-battery aggregate specifications (two-sided adjusted p = .49112 and .64104). Including tolerance makes the Saudi evidence more favorable than the three-domain comparison, although it remains inconclusive. On the 335-person matched sample, the shared-domain Kuwait–Saudi difference is .330 points for the published score (unadjusted p = .0333) and .265 for the expanded score (p = .0826); neither survives correction across eight site-interaction comparisons. The principal documented-only contrast and matched published contrast both yield nominal evidence of heterogeneity, while expanded scoring yields weaker evidence. We report the unadjusted interaction alongside the conservative family diagnostic, not as evidence of equivalence or as a definitive between-setting difference. Differences in significance by site do not identify a difference in effects.

Correlated hierarchical shrinkage gives an expanded equal-site/domain average of .136 to .157 observed SD units across the three prior choices; the moderate-prior estimate is .151, with 95% credible interval [.033, .270]. This estimand averages standardized domain effects and is not the standardized-domain composite sensitivity reported above. The published fixed-sample equivalent under moderate priors is .195 [.080, .310]. Both are model-dependent and ignore unknown historical selection. The data favor a small favorable average response pattern, principally supported by Kuwait. They do not establish a common effect across all domains or an equivalent aggregate response in both sites. The differences between settings may reflect country, task, sampling or other design differences; they cannot identify national cultural moderation.

### S11.4 Detailed moderation sensitivity

The joint pattern is more informative. On 319 fixed-item respondents with recorded religiosity, the pooled equal-domain interaction per one-category decrease in religiosity is .474 [.184, .765] for published items and .462 [.176, .748] for expanded items (p = .00146 and .00162; Holm p = .0262 and .0276 within 18 joint demographic comparisons). The two-degree-of-freedom categorical interaction with site nuisance terms gives nominal p = .00301 (published) and .00206 (expanded); correlated six-domain/site estimates likewise support the direction. Within Kuwait the linear interactions are .382 [−.084, .848] (p = .107) and .455 [−.009, .919] (p = .0546); within Saudi Arabia they are .569 [.218, .919] (p = .00164) and .469 [.130, .809] (p = .00709). Direct Saudi-minus-Kuwait moderation contrasts are .187 (p = .527) and .014 (p = .960), respectively. Thus the Saudi pattern is relevant to the imagined-interview design, but neither significance differences nor the direct interaction support attributing it to a stronger audience mechanism. The site-specific results are on the same 319-person moderation battery (157 Kuwait, 162 Saudi). Combining the 39 individual demographic tests and the 18 joint-score tests into a 57-row family gives Holm p = .0831 for the published pooled interaction and .0909 for the expanded pooled interaction. None survives this broader correction or the 126-specification religiosity correction. The focused result therefore warrants a prospective test, not a claim of multiplicity-robust confirmation across the broader moderator search. Expanded subgroup estimates are −.286 [−.607, .035] among the religious, .287 [.120, .454] among somewhat religious and .602 [.156, 1.049] among nonreligious respondents. Figure S3 displays these subgroup contrasts. This is affirmative exploratory evidence of heterogeneity by reported religiosity, not evidence that religious identification itself causes the interaction or that religious men respond negatively as a population. Pre-treatment measurement would enable a cleaner analysis of treatment-effect heterogeneity by baseline religiosity, but would not identify the causal effect of religiosity itself without additional assumptions or an independent source of exogenous variation.

![Scenario contrasts by reported religiosity](figures/religiosity_effects.png){width=95%}

*Figure S3.* Exploratory pooled equal-domain contrasts by reported religiosity on the fixed 319-person sample. Points represent site-weighted subgroup contrasts; intervals are unadjusted normal-reference 95% confidence intervals. Religiosity was recorded after the manipulation; these are not estimates of causal moderation by baseline religious beliefs.




### S11.5 Detailed external context

The auxiliary same-data reanalysis of Jones and Mitchell (2025) is relevant but not a direct replication. Their weighted attendance coefficient is .139 (conventional SE .049, p = .0048; N = 1,318); 70 of 99 country-specific interviewer numbers occur under both recorded genders. Under one provisional grouping (country, number and gender) the SE becomes .119 (p = .247). Because true interviewer and sampling-unit IDs are unknown, this is a sensitivity scenario, not an established correction or a definitive test of interviewer effects. Geographic adjustment preserves positive pooled estimates; country estimates differ substantially, and Qatar’s telephone mode is confounded with country. The full model and dependence diagnostics, country heterogeneity, joint tests, sample-count discrepancies and nonresponse coding correction are retained in Supplement S7. Actual interviewer associations with reported religious attendance cannot identify whether post-scenario religious self-identification was affected in the original experiments.

#### Behavioral and longitudinal evidence

Independent evidence makes genuine behavioral and attitude effects plausible. Miles and Crisp (2014) report favorable average effects in the general imagined-contact literature (with the magnitude caveats discussed above), while Paluck, Green and Green (2019) emphasize the restricted evidence base for randomized contact studies with delayed outcomes. These broader literatures do not directly estimate generalized civic effects of gender contact. Hao et al. (2022) compare imagined pleasant opposite-sex cooperation with imagining a university lecture, so gender contact is not isolated from social cooperation. Reconstructed unadjusted male estimates (21 treated, 16 controls) show more cooperative prisoner’s-dilemma choices (g = 1.07, Holm p = .0081 across three tasks), less favorable common-resource extraction (g = −.63, Holm p = .0893), and a near-zero public-goods effect (g = .08). Task order is fixed, payment implementation is unverified, and mediation through implicit associations is not causally identified. The study is a useful behavioral analogue, not a direct replication.

Van Vugt and Iredale (2013) and Iredale et al. (2008) report male monetary contribution differences under female observation. Donations are probabilistically incentivized, and the 2013 second experiment measures volunteering sign-up without follow-up. Ninety participants overlap across the first experiment and the earlier paper. Sex-by-audience interactions are inconclusive; summary-statistic checks reveal reporting discrepancies and possible mishandling of repeated decisions (Supplement S8). These qualifications limit precision and independence rather than invalidating all contribution evidence. Reputationally motivated contributions can benefit others without establishing enduring dispositions.

The Norwegian randomized military studies show that real mixed-gender cooperation can alter gender-specific attitudes and hypothetical leader evaluations (Finseraas et al., 2016; Dahl et al., 2021). The latter reports changes after eight weeks but no detected persistent attitude or occupational-choice differences at six months or later follow-up. These related studies should not be assumed independent without verifying their cohort overlap. Battaglini et al. (2023) provide evidence of actual hiring decisions after randomly assigned judicial-panel exposure to female colleagues. These stronger field designs establish that contact can change particular attitudes and choices, not necessarily unrelated civic character. The specialized review by Mikołajczak et al. (2025) emphasizes contact quality, interdependence and the possible divergence between interpersonal harmony and structural equality. Bush and Prather (2021) provide related evidence of ideological heterogeneity in responses to gender composition, but Islamist orientation is not equivalent to religiosity and willingness to contact officeholders is a different outcome. We do not pool these interventions into a single meta-analytic estimate. This is a targeted evidential review, not an exhaustive registered systematic review.


**Complete output and methods:** [`final_reporting/diagnostics.py`](final_reporting/diagnostics.py); [`final_reporting/sample_flow.csv`](final_reporting/sample_flow.csv); [`final_reporting/inclusion.csv`](final_reporting/inclusion.csv); [`final_reporting/item_directions.csv`](final_reporting/item_directions.csv); [`final_reporting/composite_effect_sizes.csv`](final_reporting/composite_effect_sizes.csv); [`final_reporting/composite_type_m.csv`](final_reporting/composite_type_m.csv); [`final_reporting/reverse_scoring.csv`](final_reporting/reverse_scoring.csv); [`final_reporting/variable_order.csv`](final_reporting/variable_order.csv).


### S11.6 Conditional candidate-variable contrasts and scale headroom

In the candidate-variable analysis, the published openness pair has the largest estimated favorable difference and lowest alpha among the four tested constructions in each setting. In the pooled 369-person fixed candidate sample, the two documented items yield .427 points (d = .330, p = .0016), whereas their three-item expansion yields .261 (d = .230, p = .0277). The two alternative pairs yield .109 and .247 points; neither is individually significant. The difference between the documented-item mean and the candidate-item response has an estimated treatment contrast of .498 (95% CI [.106, .890], p = .0128); its Holm p across six site/domain selection contrasts is .0642. The expanded openness alpha rises from .043 to .247 on the fixed sample but remains weak. The rule-following expansion raises pooled alpha from .468 to .578 and attenuates the already modest pooled estimate; the Kuwaiti published-minus-candidate contrast is .458 (p = .0045, Holm p = .0269). Alpha changes partially reflect item count, and alternative arbitrary subsets do not all measure the same construct equally well. The candidate results are conditional on unverified wording and polarity. They raise the value of obtaining full questionnaires but do not establish selective reporting or that the expanded indices are preferable. In the four-specification candidate-inclusive pooled openness family, the published pair has two-sided permutation p = .00154 and within-domain maxT p = .00448. An extensive 197-comparison reference distribution covering eligible sites and domain subsets gives maxT p = .07742 for the same pair (global sharp-null calibration, not a reconstruction of actual research decisions). The within-domain evidence is stronger than the broad-search evidence. No causal account of the original selection process follows. Candidate correlations support, but do not validate, the archived polarity: o_r_wrong correlates .045 and .223 with the two openness items; litter_r correlates .137–.444 with the documented rule items. The polarity reversal exercise is therefore relegated to Supplement S2 as an extreme diagnostic.

Item distributions offer an additional explanation for attenuation. In the pooled sample, 75.8% of observed litter_r responses and 82.1% of bribery responses are at the favorable maximum of seven. On the fixed 167-person Kuwaiti six-item rule battery, male-condition mean headroom (7 minus mean) is .494 for litter_r and .456 for bribery, compared with 2.443 for speeding. The corresponding treatment differences are −.143, .115 and .602. The five documented rule items average a .316-point difference; the bribery-minus-candidate comparison is .257 (HC2 p = .125). This is a narrower and less precise contrast than the published-minus-candidate .458. Restricted headroom may compress observed effects and complicates interpretation of the selection contrast. It neither mathematically prevents a .316-point candidate effect nor estimates how much attenuation reflects latent censoring. We do not infer selective reporting from this contrast.
