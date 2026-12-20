"""
Nike India - Sales Analyser
Run:  python src/analyser.py notebooks/Nike_India_Sales_Raw.csv
Prints headline numbers, top products, category and channel performance,
discount impact and return-rate flags for the Nike India sales export.
"""
import sys
import pandas as pd
import numpy as np

def load_and_clean(file_path):
    try:
        df = pd.read_csv(file_path)
        df['order_date'] = pd.to_datetime(df['order_date'], format='%m/%d/%Y', errors='coerce')
        df['store_city'] = df['store_city'].str.strip().str.title()
        df = (df.sort_values('payment_method')
                .drop_duplicates(subset='order_id', keep='first')
                .sort_index().reset_index(drop=True))
        guest = df['customer_segment'].isnull() & (df['customer_id'] == 'GUEST')
        df.loc[guest, 'customer_segment'] = 'Guest Checkout'
        lookup = df.dropna(subset=['customer_segment']).groupby('customer_id')['customer_segment'].first()
        m = df['customer_segment'].isnull()
        df.loc[m, 'customer_segment'] = df.loc[m, 'customer_id'].map(lookup)
        df['customer_segment'] = df['customer_segment'].fillna('Unknown')
        p = df['unit_price'].isnull()
        df.loc[p, 'unit_price'] = df.loc[p, 'gross_revenue'] / df.loc[p, 'quantity']
        df['payment_method'] = df['payment_method'].fillna('Unknown')
        conditions = [df['discount_pct'] > 30,
                      (df['discount_pct'] >= 10) & (df['discount_pct'] <= 30)]
        df['Discount_Category'] = np.select(conditions, ['High', 'Medium'], default='Low')
        return df
    except FileNotFoundError:
        print("File not found. Please check the file name and path.")
    except pd.errors.EmptyDataError:
        print("The file is empty.")
    except Exception as e:
        print("Something went wrong while loading or cleaning:", e)
    return None

def print_heading(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

def show_headline_numbers(df):
    print_heading("HEADLINE NUMBERS")
    revenue = df['net_revenue'].sum()
    profit = df['profit'].sum()
    print(f"Total orders       : {len(df):,}")
    print(f"Total units sold   : {int(df['quantity'].sum()):,}")
    print(f"Total net revenue  : Rs. {revenue:,.2f}")
    print(f"Total profit       : Rs. {profit:,.2f}")
    print(f"Profit margin      : {profit / revenue * 100:.2f}%")
    print(f"Average order value: Rs. {df['net_revenue'].mean():,.2f}")

def show_top_products(df, n=5):
    print_heading(f"TOP {n} PRODUCTS BY REVENUE")
    top = df.groupby('product_name')['net_revenue'].sum().sort_values(ascending=False).head(n)
    for rank, (product, revenue) in enumerate(top.items(), start=1):
        print(f"{rank}. {product:<22} Rs. {revenue:>14,.2f}  ({revenue / df['net_revenue'].sum() * 100:.1f}%)")

def show_group_performance(df, col, title):
    print_heading(title)
    t = df.groupby(col).agg(orders=('order_id', 'count'),
                            revenue=('net_revenue', 'sum'),
                            profit=('profit', 'sum'))
    t['margin_pct'] = t['profit'] / t['revenue'] * 100
    t['revenue_share_pct'] = t['revenue'] / t['revenue'].sum() * 100
    print(t.sort_values('revenue', ascending=False).round(2).to_string())

def show_discount_impact(df):
    print_heading("DISCOUNT IMPACT ON PROFIT")
    t = df.groupby('Discount_Category').agg(orders=('order_id', 'count'),
                                            revenue=('net_revenue', 'sum'),
                                            profit=('profit', 'sum'),
                                            avg_profit_per_order=('profit', 'mean'),
                                            loss_orders=('profit', lambda s: (s < 0).sum()))
    t['margin_pct'] = t['profit'] / t['revenue'] * 100
    print(t.reindex(['Low', 'Medium', 'High']).round(2).to_string())

def show_return_flags(df, gap=0.5):
    print_heading(f"RETURN-RATE FLAGS (flag = {gap} point or more above overall rate)")
    overall = (df['return_flag'] == 'Yes').mean() * 100
    print(f"Overall return rate: {overall:.2f}%\n")
    for col in ['category', 'channel', 'store_city']:
        rate = df.groupby(col)['return_flag'].apply(lambda s: (s == 'Yes').mean() * 100)
        flagged = rate[rate >= overall + gap].sort_values(ascending=False)
        print(f"By {col}:")
        if flagged.empty:
            print("   no group flagged")
        for name, r in flagged.items():
            print(f"   FLAG - {name}: {r:.2f}%")

def run_analyser(file_path):
    df = load_and_clean(file_path)
    if df is None:
        print("Analyser stopped because the data could not be loaded.")
        return
    print("NIKE INDIA - SALES ANALYSER (Apr 2024 - Mar 2025)")
    show_headline_numbers(df)
    show_top_products(df)
    show_group_performance(df, 'category', "CATEGORY PERFORMANCE")
    show_group_performance(df, 'channel', "CHANNEL PERFORMANCE")
    show_discount_impact(df)
    show_return_flags(df)

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "notebooks/Nike_India_Sales_Raw.csv"
    run_analyser(path)
