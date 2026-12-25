# Tomato Ads - Data Dictionary

## 1. Orders
- order_id: Unique order identifier
- restaurant_id: Restaurant identifier
- customer_id: Customer identifier
- city: Customer order city
- order_ts: Order timestamp
- platform: Android or iOS
- app_version: Application version
- payment_method: Payment method
- items_value_inr: Item value in INR
- delivery_fee_inr: Delivery fee
- discount_inr: Discount amount
- status: Order status

## 2. Ad Clicks
- click_id: Unique click identifier
- restaurant_id: Restaurant identifier
- customer_id: Customer identifier
- click_ts: Click timestamp
- campaign_id: Campaign identifier
- cost_inr: Cost per click
- platform: Click platform

## 3. Restaurants
- restaurant_id: Unique restaurant identifier
- name: Restaurant name
- city: Restaurant city
- cuisine: Cuisine type
- rating: Restaurant rating
- avg_item_price: Average item price
- onboarded_at: Registration date

## 4. Campaigns
- campaign_id: Unique campaign identifier
- restaurant_id: Restaurant identifier
- start_date: Campaign start date
- end_date: Campaign end date
- cpc_bid_inr: Cost per click bid
- daily_budget_inr: Daily campaign budget
- objective: Campaign objective

## 5. Ad Impressions
- campaign_id: Campaign identifier
- date: Impression date
- impressions: Total impressions
- viewable_impressions: Viewable impressions

## 6. Sessions
- city: City name
- date: Session date
- platform: Platform
- app_version: Application version
- sessions: Total sessions

## 7. Calendar
- date: Calendar date
- city: City name
- rain_mm: Rainfall in millimeters
- is_festival: Festival indicator
- festival_name: Festival name