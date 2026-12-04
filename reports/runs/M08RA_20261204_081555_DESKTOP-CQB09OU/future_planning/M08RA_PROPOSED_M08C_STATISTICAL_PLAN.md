# Proposed M08C Cluster-Aware Statistical Analysis Plan

**Status:** `PROPOSED_NOT_AUTHORIZED_FOR_EXECUTION` (no inferential analysis executed in Run 31)

- **Primary Population:** Complete accepted 3-fold Protocol B (`19,098` observations, `36` `Series+Image` clusters, `3,183` physical `Gridline` groups, `6` repeated stages/Gridline, `4` measurement Series).
- **Estimands:** Observation-pooled, Series-balanced, Zero-width, and Positive-width mean paired `Delta AE` (Clean & Mean Corrupted across fixed 16 conditions).
- **Uncertainty:** Paired `Series+Image` cluster bootstrap (`B=2000`, fixed seed; compare unstratified vs Series-stratified resampling, acknowledging 36 clusters & 4 Series cannot generalize to an unlimited external Series population, and post-selection dependence limits confirmatory claims).
- **Multiplicity:** Holm-Bonferroni adjustment within prespecified primary contrast family.
- **LOSO (`M08B2`):** Report per-Series, observation-pooled, Series-balanced, and worst-Series descriptive differences only (4 Series too few for row-level or external Series bootstrap inference).
