# Targeted post-feedback revision

Run with the original locally supplied, manifest-matched `JonesCW_Kuwait_SaudiArabia.sav`:

```
python revision/diagnostics.py ../original_inputs/JonesCW_Kuwait_SaudiArabia.sav ../revision_check
```

This produces twelve aggregate CSVs. The script reconstructs fixed documented/expanded samples and computes HC2 t-reference regressions for standardized domains, the documented-only site interaction, observed ceiling/headroom and fixed-sample item contrasts. The Type M calculation uses a known normal-reference standard error and hypothetical true effects. The specification display and moderator tables extract the existing archived outputs rather than rerunning the permutation or moderation searches. The ESS correction excludes the stereotype Offend model with no displayed interaction, and reports a ten-test family and eleven-slot upper-bound sensitivity. The historical table is preserved unchanged. No additional preregistration or confirmatory inference is asserted.

All rows are aggregate statistics; no individual records are distributed. These diagnostics do not identify latent ceiling compression, actual selective reporting, causal moderation by baseline religiosity or a country-specific causal mechanism. External feedback is described as reported independent reconstruction, not certified code reproduction or formal peer review.
