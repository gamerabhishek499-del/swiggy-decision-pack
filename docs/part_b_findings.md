# Part B findings

**(a)** North Indian is first by total orders (97609). Biryani is first by orders per restaurant (590.3534). They differ because North Indian has 192 restaurants against 116 for Biryani, so its total is larger although each restaurant gets fewer orders.

**(b)** Mid is the leading price tier (433.1409 mean orders). The best cell with at least 10 restaurants is Biryani | Mid (627.2469).

**(c) Test 1.** H0: mean orders of Premium ≥ mean orders of Mid. H1: Premium < Mid. alpha = 0.05. Means are 325.3695 and 433.1409, p = 0.0000 (printed to 4 decimals), so we reject H0. The claim that premium restaurants are where the volume is does not hold. A Type I error would mean concluding Premium gets fewer orders when it does not, and wrongly moving investment from Premium to Mid.

**(d) Test 2.** H0: mean orders of Pizza ≥ mean orders of Mughlai. H1: Pizza < Mughlai. alpha = 0.05. Means are 332.1134 and 332.2267, p = 0.4979, so we fail to reject H0. This is not proof that Pizza does at least as well as Mughlai, or that the two are equal; the data only gives no evidence that Pizza is lower. A Type II error would mean Pizza really does get fewer orders and we missed it, so it could receive investment it does not merit.

**(e)** Cuisine mix is a possible lurking variable: 36 of the 45 Luxe restaurants are Continental, so low Luxe orders may reflect cuisine rather than price. This is correlation, not causation.
