# Statistical findings for curators

1. **Sex:** Women survived at approximately 74%, compared with 19% of men. The chi-square test shows an extremely strong association (p approximately 1.2e-58), with a large effect size (Cramér's V approximately 0.541).

2. **Passenger class:** Survival fell from approximately 63% in first class to 24% in third class (chi-square p approximately 4.5e-23). Even among women, third-class survival was only 50%.

3. **Age:** Survivors were approximately two years younger on average than non-survivors. The Welch t-test is statistically significant at the 5% level (p approximately 0.04), but the age difference is small in practical terms.

## Additional observations

- Fare is strongly right-skewed. Its 99th percentile is approximately 249, and 20 fares exceed three standard deviations.
- The Mann-Whitney test is appropriate for comparing skewed fare distributions.
- Log-transforming Fare produces a stronger linear correlation with survival than using raw Fare.
- These are associations in the training dataset, not proof of causation.

## Parameterised reporting

Papermill executes the same notebook with different decision thresholds. At 0.35, recall and F1 increased compared with the default 0.50 threshold, while ROC AUC remained unchanged. Choosing a threshold using the hold-out test set would leak information from that test set into model decisions and produce an optimistically biased F1 estimate. Threshold selection should use training or cross-validation data, leaving the hold-out set for final evaluation.
