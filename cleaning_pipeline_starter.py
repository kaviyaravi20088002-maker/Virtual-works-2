"""Reusable cleaning for used_car_listings.csv (Data Science internship, Task 2).

Fill in each step. Keep the order; every step should print the row count before and after,
so your README cleaning-log table matches what the code does.
"""
import pandas as pd


def log_step(name, before, after):
    print(f"{name:45s} rows before: {before:6d}  after: {after:6d}")


def clean_listings(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    n = len(df)
    # 1. Exact duplicates
    # df = ...
    log_step("1. exact duplicates", n, len(df))

    n = len(df)
    # 2. The same car listed twice with a new listing_id (all columns except listing_id are equal)
    # df = ...
    log_step("2. re-posted listings", n, len(df))

    # 3. Labels: fuel case, transmission M/A, city spellings and spaces
    # 4. Types: numbers stored as text, blanks to NaN
    # 5. Impossible values and outliers: km_driven, price_lakh (decide: drop, cap or fix, and say why)
    # 6. Missing values: mileage_kmpl, engine_cc (electric cars have none), owners

    return df


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # df["car_age"] = 2025 - df["year"]
    # TODO: at least 3 more features
    return df


if __name__ == "__main__":
    raw = pd.read_csv("used_car_listings.csv")
    clean = add_features(clean_listings(raw))
    clean.to_csv("used_car_listings_clean.csv", index=False)
