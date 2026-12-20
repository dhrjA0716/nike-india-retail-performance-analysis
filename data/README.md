# Data

The analysis uses `Nike_India_Sales_Raw.csv`, a raw order-level sales export
(April 2024 - March 2025, about 3,240 rows and 23 columns) provided by
WsCube Tech as part of the Python case study.

The CSV is **not included in this repository** (it is listed in `.gitignore`)
because the dataset belongs to the course. To run the notebook yourself:

1. Get the file from the course material.
2. Save it as `Nike_India_Sales_Raw.csv` in the `notebooks/` folder, next to the notebook.
3. Open `notebooks/nike_india_analysis.ipynb` and run all cells.

All outputs from my run are already saved inside the notebook, so you can read
the full analysis on GitHub without running anything.

## Columns

| Group | Columns |
|---|---|
| Order and customer | order_id, order_date, customer_id, customer_segment |
| Product | product_name, category, sub_category, gender_target |
| Pricing | unit_price, quantity, discount_pct |
| Money | gross_revenue, net_revenue, cogs, profit |
| Where and how | channel, store_city, region, payment_method, campaign |
| Outcome | return_flag, delivery_days, customer_rating |
