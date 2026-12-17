# KPI tree

**North Star: monthly orders across Tier-1 listings = 480255** (total_monthly_orders). Owner: Category lead.

North Star = tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480254.95, which differs from 480255 only by rounding.

| Influencing metric | Formula or column | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Listed restaurants | tier1_rows | 1257 | Each added listing brings its own orders. | Restaurant onboarding manager |
| Average orders per restaurant | mean of monthly_orders | 382.0644 | Higher demand per listing raises the total. | Growth marketing manager |
| Mid-tier share | tier_Mid / tier1_rows = 582 / 1257 | 0.4630 | Mid has the highest mean orders, so the mix affects the average. | Category pricing manager |
| Biryani orders per restaurant | mean_orders, Biryani | 590.3534 | Demand in the strongest cuisine lifts the average. | Cuisine category manager |

| Guardrail | Value | How pushing orders could damage it | Owner |
|---|---|---|---|
| Mean rating | mean_rating_clean = 4.0872 | Fast onboarding could admit weaker restaurants. | Restaurant quality manager |
| Chain share | 245 / 1257 = 0.1949 | Chasing volume could favour chains over independents. | Partnerships manager |
| Blank-rating share (all cities) | 109 / 1620 = 0.0673 | Many new listings could arrive without ratings. | Catalog data manager |

This tree is **descriptive**: it shows what happened. Part C adds a prescriptive step by recommending where to invest.
