# Tomato Ads - Star Schema Design

## 1. Fact Tables

### Fact Orders
- Source: orders_final_clean
- Grain: One row per order
- Primary Key: order_id
- Foreign Key: restaurant_id
- Measures:
  - items_value_inr
  - delivery_fee_inr
  - discount_inr

### Fact Ad Clicks
- Source: ad_clicks
- Grain: One row per ad click
- Primary Key: click_id
- Foreign Keys:
  - restaurant_id
  - campaign_id
- Measure:
  - cost_inr

### Fact Ad Impressions
- Source: ad_impressions
- Grain: One row per campaign per date
- Foreign Key: campaign_id
- Measures:
  - impressions
  - viewable_impressions

### Fact Sessions
- Source: sessions
- Grain: One row per city, date, platform and app version
- Measure:
  - sessions

## 2. Dimension Tables

### Dim Restaurant
- Primary Key: restaurant_id
- Attributes:
  - name
  - city
  - cuisine
  - rating
  - avg_item_price
  - onboarded_at

### Dim Campaign
- Primary Key: campaign_id
- Foreign Key: restaurant_id
- Attributes:
  - start_date
  - end_date
  - cpc_bid_inr
  - daily_budget_inr
  - objective

### Dim Date
- Date
- Week
- Month
- Year

### Dim City
- City name

## 3. City-Date Context

Source: calendar

Grain: One row per city per date

Attributes:
- date
- city
- rain_mm
- is_festival
- festival_name

## 4. Relationships

- Fact Orders -> Dim Restaurant
- Fact Ad Clicks -> Dim Restaurant
- Fact Ad Clicks -> Dim Campaign
- Fact Ad Impressions -> Dim Campaign
- Fact Sessions -> Dim City
- Fact Orders -> Dim Date
- Fact Ad Clicks -> Dim Date
- Fact Ad Impressions -> Dim Date
- Fact Sessions -> Dim Date

## 5. Design Notes

- Fact tables store measurable business events.
- Dimension tables provide descriptive information.
- City-Date Context stores local weather and festival information.
- Original source tables are preserved.
- Orders use the orders_final_clean view for analysis.