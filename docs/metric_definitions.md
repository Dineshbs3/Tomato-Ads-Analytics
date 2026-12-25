# Tomato Ads - Metric Definitions

## Data Quality Findings

- Found 1,200 duplicate order_id records initially.
- Removed 1,195 exact duplicate rows using SELECT DISTINCT.
- 5 duplicate order_id groups still require investigation.
- Found 400 missing customer_id values.

### Missing customer_id breakdown
- Delivered: 385
- Cancelled: 12
- Payment failed: 3

### Data Quality Decisions
- Original orders table was preserved.
- Missing customer IDs were not replaced with guessed values.
- Orders with missing customer IDs can still be used for suitable order-level metrics, but not customer-level analysis.
## 11. Final Order Data Cleaning

- Original orders table was preserved.
- Created `orders_clean` view using SELECT DISTINCT.
- Removed 1,195 exact duplicate rows.
- Identified 5 remaining duplicate order IDs.
- Two duplicate groups had different city spellings: Bangalore and Bengaluru. Standardized by retaining Bengaluru.
- Three duplicate groups had one NULL customer_id and one non-NULL customer_id. Retained the record with the available customer_id.
- Created `orders_final_clean` view using ROW_NUMBER().
- Final clean rows: 811,935.
- Unique order IDs: 811,935.
- Remaining duplicate order IDs: 0.

**Limitation:** The selected records are based on documented cleaning assumptions. Original records remain unchanged.