
# Tomato Ads - Star Schema

## Fact Tables

### 1. Fact Orders
Source: orders.csv
Grain: One row per order.
Primary Key: order_id

Measures:
- items_value_inr
- delivery_fee_inr
- discount_inr

### 2. Fact Ad Clicks
Source: ad_clicks.csv
Grain: One row per ad click.
Primary Key: click_id

Measures:
- cost_inr

### 3. Fact Ad Impressions
Source: ad_impressions.csv
Grain: One row per campaign per date.
Measures:
- impressions
- viewable_impressions

### 4. Fact Sessions
Source: sessions.csv
Grain: One row per city, date, platform and app version.
Measure:
- sessions

## Dimension Tables

### Dim Restaurants
Source: restaurants.csv
Primary Key: restaurant_id

Attributes:
- name
- city
- cuisine
- rating
- avg_item_price
- onboarded_at

### Dim Campaigns
Source: campaigns.csv
Primary Key: campaign_id

Attributes:
- restaurant_id
- start_date
- end_date
- cpc_bid_inr
- daily_budget_inr
- objective

### Dim Date
Derived from calendar dates and event dates.

Attributes:
- date
- week
- month
- year

### Dim City
City reference for restaurant, order and
calendar analysis.

## City-Date Context

Source: calendar.csv

Grain: One row per city per date.

Attributes:
- rain_mm
- is_festival
- festival_name

## Relationships

- Fact Orders -> Dim Restaurants
- Fact Ad Clicks -> Dim Restaurants
- Fact Ad Clicks -> Dim Campaigns
- Fact Ad Impressions -> Dim Campaigns
- Fact Sessions -> Dim City
- Fact Orders -> Dim Date
- Fact Ad Clicks -> Dim Date
- Fact Ad Impressions -> Dim Date
- Fact Sessions -> Dim Date
## 10. Data Quality Findings
### Initial Data Quality Issues
- Original orders table contained 813,135 rows.
- Identified 1,200 duplicate order_id records initially.
- Removed 1,195 exact duplicate rows.
- Investigated and resolved 5 remaining duplicate order_id groups.
- Initially identified 400 missing customer_id values.
### Final Cleaned Orders
- Final cleaned table: orders_final_clean.
- Final row count: 811,935.
- Duplicate order_id values: 0.
- Missing customer_id values: 397.
- Missing customer IDs were retained as NULL and were not replaced with guessed values.
- Original orders table was preserved.
