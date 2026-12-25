
# M3 – Incrementality Analysis

## Objective
Estimate whether restaurant advertising (Boost) generated incremental GMV beyond the revenue that may have occurred without advertising.

## Methodology
- Treatment group: Restaurants that ran Boost campaigns.
- Control group: Restaurants that never ran campaigns.
- Matching: One-to-one matching within the same city and cuisine.
- Matching variables: Two pre-campaign 28-day GMV periods.
- Matching algorithm: Hungarian algorithm.
- Outcome: Delivered GMV using items_value_inr.
- Analysis: Difference-in-Differences (DiD).
- Post period: First 28 days after campaign launch.
- Confidence interval: 5,000-repetition matched-pair bootstrap.

## Matching Results
- Eligible treatment restaurants: 411
- Matched pairs: 390
- Unique control restaurants: 390
- Repeated controls: 0
- Unmatched treatment restaurants: 21

## Pre-trend Diagnostic
- Mean pre-trend gap: ₹62.27
- 95% confidence interval: -₹1,324.90 to ₹1,449.44
- P-value: 0.9297

No statistically significant difference was detected in this single pre-period trend comparison. This does not prove the parallel-trends assumption.

## Incrementality Results
- Average incremental GMV per matched restaurant: ₹6,452.65
- 95% bootstrap confidence interval: ₹4,875.12 to ₹8,150.02
- Estimated incremental GMV across 390 restaurants: ₹25,16,532
- First 28-day ad spend: ₹27,60,087.39
- Estimated incremental ROAS: 0.91x

## Interpretation
The preliminary matched DiD estimate suggests that Boost generated approximately ₹0.91 in incremental GMV for every ₹1 of advertising spend during the first 28 days.

This is lower than the attributed ROAS calculated in M2 because attributed revenue is not necessarily revenue caused by advertising.

## Limitations
1. This is observational analysis, not a randomized experiment.
2. A single pre-trend comparison cannot establish parallel trends.
3. Matching was performed within city and cuisine, without a maximum matching-distance caliper.
4. Twenty-one eligible treatment restaurants could not be matched.
5. Results may be affected by unobserved differences and staggered campaign launch dates.
6. Incremental GMV is not profit. Advertising costs, discounts, delivery costs and restaurant margins are not deducted.

## Conclusion
The preliminary analysis estimates a positive incremental GMV effect, but the estimated incremental ROAS of 0.91x is below 1.0x. Further validation is required before making a definitive causal or profitability claim.
