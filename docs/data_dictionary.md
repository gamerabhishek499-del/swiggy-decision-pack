# Data dictionary

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number | Identifier | Catalog data | 45 duplicate rows repeat listings and would double-count them. |
| restaurants_raw | restaurant_name | Restaurant name | Text | Catalog data | Names may not be unique, so do not join or count by name. |
| restaurants_raw | city | City of listing | 12 cities after cleaning | Catalog data | 24 raw spellings for 12 cities. |
| restaurants_raw | cuisine | Main cuisine | 12 cuisines after cleaning | Category | 21 raw spellings for 12 cuisines. |
| restaurants_raw | price_for_two | Typical price for two | INR | Pricing | 13 impossible values above INR 3000. |
| restaurants_raw | rating | Average customer rating | 0 to 5 | Restaurant quality | 109 blank and 14 impossible values. |
| restaurants_raw | rating_count | Number of ratings | Count | Restaurant quality | A rating based on few ratings is unreliable; the mean rating here is not weighted by it. |
| restaurants_raw | monthly_orders | Orders in one month | Count | Order analytics | 13 negative values. |
| restaurants_raw | is_chain | Belongs to a chain | Yes / No | Partnerships | 89 de-duplicated rows are not exactly Yes or No. |
