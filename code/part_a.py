import sys
sys.path.insert(0, ".")
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_MAP = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
            "calcutta": "Kolkata", "madras": "Chennai"}


def fix_city(value):
    text = value.strip().lower()
    return CITY_MAP.get(text, text.title())


def fix_cuisine(value):
    text = value.strip().lower().replace("-", " ").replace("fastfood", "fast food")
    return text.title()


def fix_chain(value):
    return 1 if str(value).strip().lower() in ["yes", "y"] else 0


def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def build_clean():
    """Return the clean Tier-1 table and the Part A results."""
    raw = load_csv("data/restaurants_raw.csv")
    r = {"raw_rows": len(raw)}
    # 1. duplicates
    df = drop_exact_duplicates(raw).copy()
    r["duplicate_rows"] = len(raw) - len(df)
    r["rows_after_dedupe"] = len(df)
    # 2. count defects before changing anything
    r["blank_rating"] = int(df["rating"].isna().sum())
    bad_rating = df["rating"] > 5
    bad_price = df["price_for_two"] > 3000
    bad_orders = df["monthly_orders"] < 0
    r["impossible_rating"] = int(bad_rating.sum())
    r["impossible_price"] = int(bad_price.sum())
    r["negative_orders"] = int(bad_orders.sum())
    r["distinct_city_spellings_before"] = count_distinct(df["city"])
    r["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])
    # used only in the data dictionary
    bad_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())
    # 3. standardise text
    df["city"] = df["city"].map(fix_city)
    df["cuisine"] = df["cuisine"].map(fix_cuisine)
    df["is_chain"] = df["is_chain"].map(fix_chain)
    r["distinct_city_after"] = count_distinct(df["city"])
    r["distinct_cuisine_after"] = count_distinct(df["cuisine"])
    # 4. medians of valid values first, then replace
    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    r["median_valid_rating"] = float(med_rating)
    r["median_valid_price"] = float(med_price)
    r["median_valid_orders"] = float(med_orders)
    for column, mask, median in [("rating", bad_rating, med_rating),
                                 ("price_for_two", bad_price, med_price),
                                 ("monthly_orders", bad_orders, med_orders)]:
        df[column] = df[column].mask(mask, median)
    # 5. blank ratings get the mean
    mean_rating = df["rating"].mean()
    r["mean_rating_observed"] = float(mean_rating)
    df["rating"] = df["rating"].fillna(mean_rating)
    # 6. scope
    tier1 = df[df["city"].isin(TIER1)].copy()
    r["tier1_rows"] = len(tier1)
    r["tier2_rows_excluded"] = len(df) - len(tier1)
    r["chain_restaurants"] = int(tier1["is_chain"].sum())
    # 7. price tier
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        r["tier_" + name] = int((tier1["price_tier"] == name).sum())
    r["total_monthly_orders"] = int(tier1["monthly_orders"].sum())
    r["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    r["mean_rating_clean"] = float(tier1["rating"].mean())
    return tier1, r, bad_chain


def write_results(path, results):
    with open(path, "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":
    tier1, results, bad_chain = build_clean()
    write_results("outputs/part_a_results.txt", results)
    raw = load_csv("data/restaurants_raw.csv")
    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        f.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")
    print("is_chain not exactly Yes/No:", bad_chain)
