import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")
import pandas as pd
from part_a import build_clean, write_results
from part_b import build_cuisine_table

# weights: (mean_orders, mean_rating, restaurants)
BASE = (0.50, 0.30, -0.20)
SETS = {"demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40)}


def zscore(column):
    return (column - column.mean()) / column.std()


def rank(z, weights):
    score = (weights[0] * z["z_mean_orders"] + weights[1] * z["z_mean_rating"]
             + weights[2] * z["z_restaurants"])
    return score.sort_values(ascending=False)


if __name__ == "__main__":
    cuisine = build_cuisine_table(build_clean()[0])
    z = pd.DataFrame({"z_mean_orders": zscore(cuisine["mean_orders"]),
                      "z_mean_rating": zscore(cuisine["mean_rating"]),
                      "z_restaurants": zscore(cuisine["restaurants"])})
    base = rank(z, BASE)
    table = z.loc[base.index].copy()
    table["score"] = base
    table.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    picks = list(base.index[:3])
    r = {}
    for i in range(3):
        r[f"pick_{i + 1}"] = picks[i]
    for i in range(3):
        r[f"pick_{i + 1}_score"] = float(base.iloc[i])
    tops = {}
    for name, weights in SETS.items():
        tops[name] = list(rank(z, weights).index[:3])
        r["top3_" + name] = "; ".join(tops[name])
    stable = [p for p in picks if all(p in top for top in tops.values())]
    r["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    r["count_stable_in_all_four"] = len(stable)
    write_results("outputs/part_c_results.txt", r)
