<img src="images/nike_logo.png" alt="Nike logo" width="90" align="right">

# Nike India – Customer Purchase & Retail Performance Analysis

![Banner](images/banner.png)

![Python](https://img.shields.io/badge/Python-3.10+-111111?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-FA5400?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-111111?logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-FA5400)

Cleaning and analysis of a year of Nike India order data (April 2024 – March 2025) to find where profit is made and where it is lost, with business recommendations.

> Python case study from **WsCube Tech**. Educational project only. Nike and the Nike logo are trademarks of Nike, Inc.; this project is not affiliated with or endorsed by Nike.

---

## Business problem

Nike India sells through five channels: the Nike App, Nike.com, flagship stores, franchise partner stores and marketplaces (Myntra, Ajio). The retail analytics team wants to know:

- Which products move and where the revenue and profit come from
- Which discounts work and which only give margin away
- Which cities, channels and campaigns underperform
- Which product category has the highest return rate

## Dataset

Raw, order-level sales export: about **3,240 rows × 23 columns**, with missing values, duplicate orders and inconsistent city names, just like a real system export. See [`data/README.md`](data/README.md) for the column list and how to run the notebook with your own copy of the file (the CSV itself is not included).

## What I did

| Step | Work |
|---|---|
| 1–2 | Loaded the data, checked shape, types, missing values, duplicates and unique values |
| 3 | Cleaned the data: removed 40 duplicate orders, fixed dates, standardised 30 city spellings into 15, handled missing values column by column, wrapped loading in `try-except` |
| 4–5 | Baseline business numbers and discount-bucket analysis (Low / Medium / High) |
| 6–8 | Lists, tuples, dictionaries, reusable functions, list comprehension, Series and DataFrames |
| 9–10 | Filtering, top products and orders, revenue and profit by category / channel / region, underperformers and return rates |
| 11 | Packaged everything into a reusable **sales analyser** ([`src/analyser.py`](src/analyser.py)) |

### How missing values were handled

| Column | Decision | Why |
|---|---|---|
| `customer_segment` | `GUEST` id → Guest Checkout; others copied from the customer's other orders; 1 row `Unknown` | The segment is fixed per customer |
| `unit_price` | `gross_revenue / quantity` | `gross_revenue = unit_price × quantity` holds in every row |
| `payment_method` | `Unknown` | No other column explains it; filling with UPI would invent payments |
| `delivery_days` | Left blank | Missing only for store channels, where nothing is delivered |
| `customer_rating` | Left blank | Customers who did not rate; filling would invent opinions |

## Key findings

| Metric | Value |
|---|---|
| Unique orders (after cleaning) | 3,200 |
| Units sold | 4,973 |
| Net revenue | Rs. 2.78 crore |
| Profit / margin | Rs. 1.21 crore / 43.43% |
| Average order value | Rs. 8,676.91 (median Rs. 6,296) |

1. **Revenue is concentrated.** The top 10 products bring 77% of revenue, and footwear gives about 72% of revenue and profit.
2. **Deep discounts erase profit.** Margin falls from 51.2% (Low) to 41.0% (Medium) to 17.6% (High). All 59 loss-making orders are at the 50% discount level.
3. **Two campaigns earn about half the margin.** End of Season Sale (26.9%) and Diwali Festive Sale (27.8%) against 45% to 48% for most others.
4. **Weak spots:** Kochi (city), Flagship Store (channel). East looks smaller only because it has 3 cities instead of 4; revenue per city is about the same everywhere.
5. **Returns:** Footwear has the highest return rate (8.15% vs 7.22% overall); Surat (11.0%), Pune, Patna and Lucknow are flagged, as is the Nike App (8.3%).

<p align="center">
  <img src="images/01_top10_products.png" width="48%">
  <img src="images/03_discount_impact.png" width="48%">
</p>
<p align="center">
  <img src="images/04_campaign_margin.png" width="48%">
  <img src="images/05_return_rate_by_city.png" width="48%">
</p>

## Business recommendations

1. **Cap discounts at 30%** and stop 50% offers.
2. **Rework the End of Season and Diwali sales** so margin is not given away.
3. **Protect stock of the top premium footwear.**
4. **Reduce footwear returns** with better size and fit guidance; investigate Surat, Pune, Patna and Lucknow.
5. **Raise basket value in the Nike App** with bundles and accessories, and review Kochi and the Flagship Store.
6. **Fix the data export** (duplicates, blank prices and payment methods) so future files arrive clean.

## Report and presentation

- [`notebooks/nike_india_analysis.pdf`](notebooks/nike_india_analysis.pdf): full analysis report (PDF version of the notebook)
- [`presentation/Nike_India_Retail_Analysis.pdf`](presentation/Nike_India_Retail_Analysis.pdf): 9-slide presentation (view directly on GitHub)
- [`presentation/Nike_India_Retail_Analysis.pptx`](presentation/Nike_India_Retail_Analysis.pptx): editable presentation

## Repository structure

```
nike-india-retail-performance-analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── README.md               # data description (CSV not included)
├── notebooks/
│   ├── nike_india_analysis.ipynb   # full analysis, Q1 to Q11, with outputs
│   └── nike_india_analysis.pdf     # PDF version of the notebook
├── src/
│   └── analyser.py             # reusable sales analyser
├── images/                     # banner and charts
└── presentation/               # PDF and PPTX
```

## How to run

```bash
git clone https://github.com/dhrjA0716/nike-india-retail-performance-analysis.git
cd nike-india-retail-performance-analysis
pip install -r requirements.txt
# put Nike_India_Sales_Raw.csv inside the notebooks/ folder (next to the notebook), then:
jupyter notebook notebooks/nike_india_analysis.ipynb
# or run the analyser report:
python src/analyser.py notebooks/Nike_India_Sales_Raw.csv
```

## Tools

Python · Pandas · NumPy · Matplotlib · Jupyter Notebook

## Author

[@dhrjA0716](https://github.com/dhrjA0716)
