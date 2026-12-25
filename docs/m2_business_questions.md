# M2 – Business Questions and Analysis Results
## Project: Tomato Ads Analytics
All order-based analyses use the cleaned `orders_final_clean` table.
## Q1–Q15 Business Results
| Question | Business Metric | Final Result |
|---|---|---|
| Q1 | Total Delivered GMV | ?440,228,493 |
| Q2 | Restaurants that ran Boost | 411 |
| Q3 | Overall CTR | 2.29% |
| Q4 | Click-to-Order Conversion | 8.23% |
| Q5 | Total Ad Spend | ?7,774,394.02 |
| Q6 | Attributed Revenue | ?29,440,017 |
| Q6 | Attributed ROAS | 3.79x |
| Q7 | Highest CTR City | Ahmedabad – 3.33% |
| Q8 | Best Converting Cuisine | Pizza – 7.30% |
| Q9 | Before Boost AOV | ?580.63 |
| Q9 | After Boost AOV | ?578.17 |
| Q9 | AOV Difference | -?2.46 |
| Q10 | Kolkata Lowest GMV Week | 2026-08-24 |
| Q10 | Previous Week GMV | ?1,891,416 |
| Q10 | Lowest Week GMV | ?1,497,802 |
| Q10 | GMV Fall | ?393,614 |
| Q11 | Cancellation Share | 3.95% |
| Q11 | Payment Failed Share | 1.59% |
| Q12 | Top Ad Spending Restaurant | Che Street Food Kitchen 93 |
| Q12 | Restaurant ID | RCHE093 |
| Q12 | Restaurant City | Chennai |
| Q12 | Total Ad Spend | ?40,783.67 |
| Q13 | Total Advertisers | 411 |
| Q13 | Top 10% Advertiser Spend Share | 19.26% |
| Q14 | Week 20 GMV (2026-08-17) | ?17,249,386 |
| Q14 | Week 21 GMV (2026-08-24) | ?17,364,122 |
| Q14 | Week 21 GMV Increase | ?114,736 |
| Q15 | Distinct Customers with Ad Click and Order | 39,927 |
## Metric Definitions and Assumptions
1. GMV uses `items_value_inr` from delivered orders.
2. Ad spend is calculated using the sum of `cost_inr` from ad clicks.
3. CTR = Total Clicks / Total Impressions × 100.
4. Click-to-order attribution uses the same customer and restaurant, with an order occurring after the click within seven days.
5. Attributed revenue includes delivered orders only.
6. Q6 uses the last eligible click per order to avoid double-counting attributed revenue.
7. Q8 cuisine conversion is calculated at click level; one order may match multiple eligible clicks.
8. Q9 compares delivered-order AOV in the 30-day periods before and after the first campaign launch. This comparison alone does not prove causation.
9. Incremental ROAS requires a separate causal analysis and is not the same as attributed ROAS.
10. Order-based metrics use `orders_final_clean`, which contains 811,935 unique orders.
## Data Cleaning Note
- Original orders: 813,135.
- Exact duplicate rows removed: 1,195.
- Remaining duplicate order ID groups were investigated and resolved.
- Final cleaned orders: 811,935.
- Final duplicate order IDs: 0.
- Missing customer IDs retained as NULL rather than guessed.
## Important Limitations
- 397 cleaned orders have missing customer IDs.
- Customer-level analysis may exclude records where customer ID is unavailable.
- Attributed ROAS is not proof that advertising caused the revenue.
- Week 21 GMV increased compared with Week 20, but this alone does not establish the cause of the increase.
## M2 Status
All 15 business question scripts have been executed. Q12 connection error was fixed and the final restaurant details were verified.
