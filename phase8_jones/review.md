# Phase 8 — Adversarial methodological review and publication-readiness audit

## Recommendation: major targeted revision, not withdrawal or another unrestricted multiverse

The Phase 7 manuscript's central distinction survives scrutiny: a favorable observed response difference need not establish a validated psychological construct, a particular causal mechanism, or persistent behavior. The strongest evidence is for documented scores, particularly in Kuwait; expanded scores and religiosity interactions are more family-sensitive than some earlier phase summaries imply. The original paper already acknowledges impression management, untested mechanisms and the complexity of real interaction. The novelty of the reanalysis must be its quantitative contributions, not the discovery of those caveats. This is a self-adversarial review by the same assistant, not a report by an independent human referee.

## Targeted numerical verification

A separate implementation of the arithmetic (using the existing layout-specific SAV decoder) reconstructed the 13 original-score contrasts (52 checks: group counts, estimates and equal-variance p-values), nine Table 2 fits (45 checks), the 24 site and pooled itemwise bound rows (96 checks), and two pooled religiosity interaction models (12 checks). All 205 checks agree with archived values, maximum absolute discrepancy 8.44e-15. This verifies selected calculations, not the original randomization, validity, remote data identity, or every prior model. The seven numerical CSV files and revised manuscript match byte-for-byte in a clean rerun. No native SPSS execution or full permutation rerun was undertaken in this phase.

## Major issues and disposition

| ID | Finding | Severity | Disposition |
|---|---|---|---|
| A1 | The title risks an artificial dichotomy; original author explicitly entertains impression management, affect and stereotypes and acknowledges mechanism/generalization limitations (Jones 2024 pp. 19–23). | Major framing | Proposed neutral title; novelty centered on actual numerical findings. |
| A2 | Complete-case contrast is conditional on retained respondents, no neutral baseline; one named character per gender per site; individual assignment/classroom structure incompletely documented. | Major identification | Clarified estimand and limitations; no pure gender stimulus-population or all-randomized ITT claim. |
| A3 | The manuscript omits the documented-only complete sample and alternative family including Saudi full battery; two-sided expanded inference weakens further. | Major | Added documented-only N338 and 40-row diagnostic family. |
| A4 | Saudi tolerance was measured only there. Omitting its four-domain result gives an unfairly unfavorable impression of that experiment. | Major | Added fixed-172 full-battery estimates, nominal directional/two-sided p-values and eight-test Holm. |
| A5 | Comparing Kuwait significance with Saudi non-significance is not a heterogeneity test. | Major | Added direct site contrasts and multiple-comparison qualification. |
| A6 | The draft omits broad selection-adjusted pooled openness p-values. | Major | Added fixed candidate-sample p=.00154, within-domain maxT=.00448 and broad 197-row maxT=.07742; not actual historical search. |
| A7 | Low alpha is not proof of invalidity, particularly for a formative score. Candidate wording, polarity, timing and selection rationale unverified. | Major | Added bootstrap interval and descriptive-versus-reflective distinction. Candidate aggregate sign remains positive in all four hypothetical polarity configurations; not endorsement of reverse scoring. |
| A8 | Positive full-item bounds for Kuwaiti egalitarianism and Saudi tolerance omitted. | Major balance | Added both alongside openness and adverse aggregate bounds. |
| A9 | Original keying decomposition is not a validated acquiescence measure. | Moderate | Clarified half-difference definition and content confounding; no claim that all response styles are excluded. |
| A10 | Focused 18-test moderator family may understate the broader search across individual and joint outcomes. | Major | Combined 39 individual +18 joint tests; pooled interaction Holm p=.0831 documented/.0909 expanded. All remain exploratory. |
| A11 | Post-treatment timing raises possible classification bias, but no observed distribution shift establishes actual contamination; worst-case exchanges are outcome-informed. | Major | Added explicit distinction and methodological citation. |
| A12 | Cluster convention in 2025 survey cannot be certified; nonrandom assignment and different attendance versus identity measures. Two weighted sample discrepancies were absent from draft. | Major | Added sample discrepancies, preserved provisional variance language and distinct estimands. Do not frame survey as definitive evidence of reporting bias. |
| A13 | ESS interaction table contains one omitted coefficient; using a noninteraction p-value for conservative family counting is not a separate male estimate. | Moderate | Added explanation; existing male policy associations unaffected. |
| A14 | External review is targeted, not exhaustive; broader imagined-contact evidence and relevant cross-national African interviewer study omitted. | Moderate | Added Miles/Crisp, Paluck/Green/Green, and Sundström/Stockemer summary-level triangulation. No new quantitative claims about the latter. |
| A15 | Selective reporting and author intent cannot be inferred. | Major | Preserved conditional language; no author response assumed. |
| A16 | Reproducibility repository and citation verification not finalized. | Publication blocker | Verified selected numerical anchors and source links; proposed revised manuscript and audit are local. Need canonical repository, licenses, metadata, complete supplement, final editorial check. |
| A17 | The same assistant cannot supply independent peer review. | Publication blocker for any claim of independent review | Label accurately; seek external methods review before submission if feasible. |

## New diagnostics

### Aggregate multiplicity

The 40-row family is the union of 24 fixed shared-battery tests, six shared documented-only tests, eight Saudi fixed-15 tests, and two Saudi documented-only tests. Some rows duplicate a score/sample; retaining them makes the stress test conservative. This does not account for every analysis ever performed; it is not the uniquely correct family. The individual p-values come from archived synchronized permutations, not a new Monte Carlo run. See `joint_family_40.csv`.

| Score | Two-sided p | Holm (40) | Directional p | Directional Holm (40) |
|---|---:|---:|---:|---:|
| Pooled documented-only, N338 | .00034 | .01326 | .00006 | .00240 |
| Pooled published, N335 | .00052 | .01872 | .00020 | .00760 |
| Pooled expanded, N335 | .00644 | .15456 | .00322 | .07728 |
| Kuwait expanded | .00530 | .13250 | .00290 | .07250 |

The 24-row two-sided maxT p=.03966 for expanded pooled remains a favorable dependence-aware finding under the assumed sharp global null; it does not license a global claim of strong family-wise control in all subset-null configurations. Both results belong in the manuscript.

### Moderator multiplicity

The 57-test union of 39 individual and 18 joint demographic interactions gives Holm p=.083109 for the published pooled aggregate religiosity interaction and .090922 for the expanded pooled interaction. The focused 18-test Holm p-values are .026245 and .027601. The broader 126-model diagnostic likewise does not survive. This is not a refutation of the coherent estimates or a reason to discard the exploratory hypothesis; it establishes the need for prospective validation. See `moderator_family_57.csv`.

### Candidate polarity

On the fixed 335 sample, the pooled equal-domain HC2 point estimates under (as archived, both), (reverse rule only), (reverse openness only), (reverse both) are .204740, .205088, .237108, .237455. These do not resolve wording or scale semantics. The as-archived inclusion is not a recommended replacement for the published index; the conditional stress test indicates the average sign does not depend on either unknown polarity.

## Cited-source reconciliation

Jones original article: https://doi.org/10.1017/XPS.2023.15 (pp. 17–23); Dataverse DOI confirmed by article: https://doi.org/10.7910/DVN/9RU8WI. Jones & Mitchell article DOI: https://doi.org/10.1093/poq/nfaf016; archive DOI https://doi.org/10.7910/DVN/8FBFZK. Both remote archive byte identities and unique interviewer IDs remain unverified. Full texts supplied by the user were checked earlier; this phase revisited the primary article, numerical archives, and selected reference metadata. The 2008 donation DOI and 2013 volume/pages are restored, Hao's full author list extracted from its published English abstract. Added methodological references: Holm 1979 (10.2307/4615733); Sijtsma 2009 (10.1007/s11336-008-9101-0); Montgomery et al. 2018 (10.1111/ajps.12357). Added contextual sources: Miles and Crisp (10.1177/1368430213510573), Paluck et al. (10.1017/bpp.2018.25), Sundström and Stockemer (10.1093/poq/nfac031). The latter source's full text could not be reliably retrieved in this phase; only its published summary supports the added qualitative sentence. Norwegian cohort overlap remains unresolved and no independent-count assertion is made.

## Editorial disposition

A separately saved proposed revision addresses the substantive findings; it is longer than the Phase 7 draft because it makes previously omitted evidence explicit. It is not a final journal-formatted manuscript, a registered analysis, or a full systematic review. The original working manuscript is unchanged. Before submission, consolidate the main text (target venue's word limit), move the more peripheral external statistic audits into a structured supplement, verify all citations, ensure every table maps to the numerical source register, verify and release a clean public repository consistent with data licenses, and obtain author clarification if possible. No additional unbounded exploratory reanalysis is warranted. If no clarifications arrive, keep the primary results restricted to documented items and qualify all candidate and clustering analyses. Seek an independent reviewer, without presenting the present self-review as independent validation.
