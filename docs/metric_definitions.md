# Tomato Ads - Metric Definitions
## Data Quality Findings
- Initially identified 1,200 duplicate order_id records.
- Removed 1,195 exact duplicate rows using SELECT DISTINCT.
- Investigated the 5 remaining duplicate order_id groups.
- Initially found 400 missing customer_id values in orders_clean.
### Initial Missing customer_id breakdown
- Delivered: 385
- Cancelled: 12
- Payment failed: 3
### Data Quality Decisions
- Original orders table was preserved.
- Missing customer IDs were not replaced with guessed values.
- Orders with missing customer IDs can be used for suitable order-level metrics, but not customer-level analysis.
## Final Order Data Cleaning
- Created orders_clean view using SELECT DISTINCT.
- Removed 1,195 exact duplicate rows.
- Investigated all 5 remaining duplicate order IDs.
- Two duplicate groups had different city spellings: Bangalore and Bengaluru. Retained Bengaluru.
- Three duplicate groups had one NULL customer_id and one non-NULL customer_id. Retained the record with the available customer_id.
- Created orders_final_clean view using ROW_NUMBER().
- Final clean rows: 811,935.
- Unique order IDs: 811,935.
- Remaining duplicate order IDs: 0.
- Final missing customer_id values: 397.
### Final Validation
- Star schema validation: all 9 tables returned expected row counts.
- Relationship validation: all 4 checks passed.
- Final duplicate validation: passed.
- Original source records remain unchanged.
**Limitation:** Cleaning decisions are based on documented assumptions. Missing customer IDs remain NULL and are excluded from customer-level analysis where a customer ID is required.
