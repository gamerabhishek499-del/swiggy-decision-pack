import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import pandas as pd
from helpers import welch_test
from part_a import build_clean, write_results


def build_cuisine_table(df):
    group = df.groupby("cuisine")
    table = pd.DataFrame({"restaurants": group["monthly_orders"].count(),
                          "total_orders": group["monthly_orders"].sum().astype(int),
                          "mean_orders": group["monthly_orders"].mean(),
                          "mean_rating": group["rating"].mean()})
    return table.sort_values(by="total_orders", ascending=False)


if __name__ == "__main__":
    df = build_clean()[0]
    cuisine = build_cuisine_table(df)
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")

    group = df.groupby("price_tier")["monthly_orders"]
    tier = pd.DataFrame({"restaurants": group.count(), "total_orders": group.sum().astype(int),
                         "mean_orders": group.mean()}).sort_values(by="mean_orders", ascending=False)
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")

    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    group = df.groupby("cell")["monthly_orders"]
    cell = pd.DataFrame({"restaurants": group.count(), "mean_orders": group.mean()})
    cell = cell[cell["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)
    r = {"top_cuisine_by_total_orders": cuisine.index[0],
         "top_cuisine_total_orders": int(cuisine["total_orders"].iloc[0]),
         "top_cuisine_by_mean_orders": by_mean.index[0],
         "top_cuisine_mean_orders": float(by_mean["mean_orders"].iloc[0]),
         "top_price_tier_by_mean_orders": tier.index[0]}
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        r["mean_orders_" + name] = float(tier.loc[name, "mean_orders"])
    r["cells_with_10_or_more"] = len(cell)
    r["best_cell"] = cell.index[0]
    r["best_cell_mean_orders"] = float(cell["mean_orders"].iloc[0])

    tests = [("test1", "price_tier", "Premium", "Mid"), ("test2", "cuisine", "Pizza", "Mughlai")]
    for name, column, first, second in tests:
        a = df.loc[df[column] == first, "monthly_orders"]
        b = df.loc[df[column] == second, "monthly_orders"]
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        r[name + "_mean_a"] = float(mean_a)
        r[name + "_mean_b"] = float(mean_b)
        r[name + "_t"] = float(t)
        r[name + "_df"] = float(dof)
        r[name + "_p_one_tail"] = float(p)
        r[name + "_reject_h0"] = "yes" if p < 0.05 else "no"
    write_results("outputs/part_b_results.txt", r)
