# Swiggy Restaurant Catalog Decision Pack

## Run order (from the repository root)
    pip install -r requirements.txt
    python3 generate_data.py
    python3 code/part_a.py
    python3 code/part_b.py
    python3 code/part_c.py

## Fingerprint
    restaurants_raw.csv rows = 1665
    sum of monthly_orders = 538485
    sum of price_for_two = 800700

## Why each cleaning rule is reasonable
1. Duplicates: an exact copy adds no information and would count the same orders twice.
2. Defects are counted before any change so that the size of each problem stays on record.
3. Text is standardised so that one city or cuisine is not split into several groups.
4. Impossible values are replaced by the median, which extreme values barely move, and the row is kept.
5. A blank rating is filled with the mean because the restaurant's orders are still valid data.
6. Scope is limited to the eight Tier-1 cities because the decision is about those cities.
7. Price tiers turn a continuous price into groups the category team can act on.

All three medians were computed on valid values of the de-duplicated table (all cities) before any replacement. The rating mean was computed after the replacements and before filling blanks.

## AI help
An AI assistant (Claude) drafted the code in `code/`, this README and first drafts of the files in `docs/` and `agent/`.
