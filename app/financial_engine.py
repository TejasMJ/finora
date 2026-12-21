
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "financial_sample_processed.csv"


def load_financial_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    return pd.read_csv(DATA_PATH, parse_dates=["Date"])


def calculate_financial_kpis(df):
    total_sales = df["Sales"].sum()
    total_cogs = df["COGS"].sum()
    total_profit = df["Profit"].sum()
    gross_sales = df["Gross Sales"].sum()
    total_discounts = df["Discounts"].sum()

    return {
        "total_sales": round(total_sales, 2),
        "total_cogs": round(total_cogs, 2),
        "total_profit": round(total_profit, 2),
        "gross_sales": round(gross_sales, 2),
        "total_discounts": round(total_discounts, 2),
        "profit_margin": round((total_profit / total_sales) * 100, 2),
        "cogs_ratio": round((total_cogs / total_sales) * 100, 2),
        "discount_rate": round((total_discounts / gross_sales) * 100, 2),
        "units_sold": round(df["Units Sold"].sum(), 2),
        "total_records": len(df)
    }
