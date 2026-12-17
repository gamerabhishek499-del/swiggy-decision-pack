# Grounding pack

## Facts
| Fact | Value | Source file |
|---|---|---|
| Tier-1 restaurants | 1257 | outputs/part_a_results.txt |
| Total monthly orders | 480255 | outputs/part_a_results.txt |
| Mean rating | 4.0872 | outputs/part_a_results.txt |
| Duplicate rows removed | 45 | outputs/part_a_results.txt |
| Top cuisine by total orders | North Indian, 97609 | outputs/part_b_results.txt |
| Top cuisine by mean orders | Biryani, 590.3534 | outputs/part_b_results.txt |
| Premium vs Mid mean orders | 325.3695 vs 433.1409, H0 rejected | outputs/part_b_results.txt |
| Pizza vs Mughlai | p = 0.4979, H0 not rejected | outputs/part_b_results.txt |
| Base top three and scores | Biryani 0.8050; South Indian 0.3730; Mughlai 0.2326 | outputs/part_c_results.txt |
| Stable in all four weight sets | Biryani only | outputs/part_c_results.txt |
| Fourth-placed score | Desserts 0.2063 | outputs/part_c_scores.csv |

## Decision guidelines
1. Compare cuisines on orders per restaurant, not total orders alone.
2. Call a difference real only if the one-tailed p-value is below 0.05.
3. Call a pick firm only if it is in the top three under all four weight sets.
4. Never recommend on one number; consider orders, rating and crowding together.
5. Failing to reject H0 does not mean two groups are equal.
