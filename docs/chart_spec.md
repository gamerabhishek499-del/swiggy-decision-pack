# Chart specification

## Chart 1: Where is demand per restaurant highest?
Horizontal bar chart (comparison across categories), sorted. X: mean orders per restaurant per month. Y: cuisine. Baseline zero, because bar length encodes value and a cut axis gives a lie factor above 1. Colour: one colour-blind-safe hue for the recommended three, grey for the rest.

| cuisine | mean_orders |
|---|---|
| Biryani | 590.3534 |
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Mughlai | 332.2267 |
| Pizza | 332.1134 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Desserts | 219.3750 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

## Chart 2: Which price tier gets more orders per restaurant?
Column chart (comparison), tiers in price order. X: price tier. Y: mean orders per restaurant per month. Baseline zero for the same reason as Chart 1. Colour: one hue, darker for higher price (ordered categories).

| price_tier | mean_orders |
|---|---|
| Budget | 361.4941 |
| Mid | 433.1409 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

## Chart 3: Is demand high where ratings are high?
Scatter plot (relationship). X: mean rating (0 to 5 scale). Y: mean orders per restaurant per month. Y starts at zero; X may be zoomed because points encode position, not length, and the axis must be labelled clearly. Colour: recommended cuisines in blue, others grey, each point labelled.

| cuisine | mean_rating | mean_orders |
|---|---|---|
| North Indian | 4.0635 | 508.3802 |
| Fast Food | 3.8124 | 465.7677 |
| Biryani | 4.1004 | 590.3534 |
| South Indian | 4.1838 | 442.5410 |
| Chinese | 3.8902 | 380.2979 |
| Pizza | 4.0125 | 332.1134 |
| Mughlai | 4.2032 | 332.2267 |
| Desserts | 4.5202 | 219.3750 |
| Street Food | 3.9636 | 282.4583 |
| Bakery | 4.3551 | 242.1571 |
| Continental | 4.0751 | 160.9846 |
| Healthy Bowls | 4.2581 | 150.2679 |

## Dashboard
A tiled layout avoids overlap: Chart 1 on the left, Charts 2 and 3 stacked on the right. Clicking a cuisine in Chart 1 filters Chart 2 and highlights it in Chart 3. The reader gets a city filter. The tables above are all-Tier-1 values.
