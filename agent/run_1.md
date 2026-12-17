# Guided run

## My first message
Paste agent_spec.md and grounding_pack.md exactly as sent.

## Assistant reply

## My question
Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## Assistant reply 

Recommendation
Swiggy should prioritise Biryani, South Indian and Mughlai for further investment evaluation.

Confidence is moderate overall. Biryani is the strongest and most reliable candidate, while South Indian and Mughlai are provisional picks based on the base scoring model.
Top three cuisines
Rank	Cuisine	Base score	Confidence
1	Biryani	0.8050	High
2	South Indian	0.3730	Moderate–low
3	Mughlai	0.2326	Moderate–low
Why these three?
- Biryani: Highest mean orders per restaurant at 590.3534. It is also the only cuisine that remains in the top three across all four weight sets.
- South Indian: Second-highest base investment score. However, its stability across alternative weight sets is not established.
- Mughlai: Third-highest base investment score. Its score is relatively close to Desserts (0.2063), making its position less secure.
How sure are we?
High confidence
 Biryani

Lower confidence
 South Indian and Mughlai

The dataset contains 1,257 Tier-1 restaurants and 480,255 monthly orders, with a mean rating of 4.0872.

Important caveats:
1. Evidence covers only one month.
2. North Indian leads total orders with 97,609, but total orders alone do not establish investment attractiveness.
3. Pizza vs Mughlai has p = 0.4979; H0 was not rejected. This does not prove the cuisines are equal.
4. Premium vs Mid mean orders are 325.3695 vs 433.1409; H0 was rejected.
5. Cause unknown: the data does not establish why these patterns occur.
Final decision: Biryani is the firmest candidate. South Indian and Mughlai should remain provisional pending further validation, particularly against Desserts.

This is a decision-support recommendation, not approval of investment or spending.
