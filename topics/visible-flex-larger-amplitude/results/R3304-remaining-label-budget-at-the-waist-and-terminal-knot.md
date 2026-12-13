# R3304. Using the remaining label budget at the waist and free terminal knot

The last R3288 trial is limited by the curvature bound at one shoulder root. This limits a simultaneous scaling of the new position and label fields. A change of labels alone consumes no curvature allowance. Retain the R3296 fields and the R3288 last six new vectors. This construction starts with 103 separately replayed physical intervals, including the last six, and the original R3204 exterior test covers the other 289.

## Separate budgets at five physical times

The following sizes and derivatives are in nanounits in the R3228 convention. Require each new ambient vector field $W$ before projection to have size below 20 and
$$
                \|dW\|_{\rm flat}/.21999+4|W|<22000 .
$$
The R3212 estimate shows this suffices for the new tangent label part, including the derivative of the projection. The budget is available at each of the following five distinct knots.

* At 392 the R3288 test on the final chosen vector gives old label size below 5 and projected derivative below 3000. No additional scalar height is allowed in this update.
* At 176 the R3268 word consumes at most three quarters of the allowance. The only new strip there is the R3280 waist strip. Re-evaluate the three unprojected R3280 components at that knot on their original cubic partition. Require their bounds below 5 and 3000 respectively, leaving at least 20 and 22000 from the remaining quarter. The R3296 additions are at other knots.
* At 185, 190 and 205 use the spare quarter of the corresponding R3268 combinations. These three knots are outside all the subsequent applied supports. In particular the R3276 addition is on 223–228.

The time profile of each trial is one at its central knot and zero at the neighboring knots, with affine interpolation. At 392 there is only one neighboring knot. The new supports are disjoint in time. Existing label bounds were certified on every layer where a knot contributes. The added fields use uniform label bounds so the previous layer-wise convex combinations still work. Curvature and the graph as a set are unchanged. The terminal displacement test uses the updated labels in the full R3288 budget.

## Signed proposals and acceptance

Use the R3280 strip for the waist and both R3296 strips elsewhere. The three supports in space are disjoint, so take their largest size and derivative bounds. At 176 only the first strip is used. Elsewhere use all three. Use the R3280 ball arithmetic control bounds on the size and derivative on the waist strip. The wider strips use R3296. In fitting, include the contact coordinates of the last interval from R3288, the R3296 contacts of the two intervals at 176, or the corresponding R3268 contacts at the selected three-quarter choices for the other knots. Use two shifted samples per span with phase $.41$ as in R3296.

In the common spectral fit take the nineteen variable controls from each incident interval. The coefficients for the linear proposal are $j/19$ with $j=1,\ldots,19$ on the left and $(19-j)/19$ with $j=0,\ldots,18$ on the right when present. Include the actual previous fields wherever the new field acts. For ranking increments apply the full polarized R3296 formula with the elevated squares $j(j-1)/342$ on the left and $(19-j)(18-j)/342$ on the right. Use thresholds 19 and 21000 for the training step and the strict bounds above on each retained binary proposal.

Recompute both control and direct prices over the affected intervals using the old and new full fields. For each knot take one step from the R3280 list applying to all its strips and both adjacent intervals. Require nonincrease of the two prices on both grids. At 392 require nonincrease of each direct terminal comparison as well, and minimize the larger terminal value first. Then minimize the largest of the four interval prices followed by their sum and the step. Combine the selected steps on their disjoint supports and restore the unchanged prices on every other interval from R3296 and R3288. As in those two calculations the geometry estimate holds on the continuous sphere, whereas the small Gram prices refer to finite spatial grids.


## Five simultaneous decisions

The [source](https://github.com/Rogerhu12/math-research-public/commit/78d5f4373ec8917e954ec007df3e8e595967f55b) ran in [job 151124292124](https://github.com/Rogerhu12/math-research-public/actions/runs/49128026552/job/151124292124). Before adding the new fields, the 176 waist strip has size and derivative below $.830,204$ in the stated units. The terminal field gives $3.177,2046$ as corresponding upper bounds. These are within the two allowances. The old terminal curvature test is above $3.02428999999$, so the independent label budget is useful there.

The table gives the selected fractions and upper roundings of the resulting twenty-control prices on the incident intervals in ppb.

Knot | Fraction | Shifted | Partition
---:|---:|---:|---:
176 | 1/16 | .883277 | .886075
185 | 1/8 | .835657 | .878231
190 | 1/32 | .862396 | .877918
205 | 1/32 | .851237 | .884132
392 | 3/4 | .636713 | .693171

At 392 the direct prices drop to below $.563903$ and $.606793$ from the R3288 values above $.639766$ and $.696876$. This is a separate terminal choice from R3300 and gives larger terminal samples than that choice on both grids.

The whole-clock control and direct prices each drop from above $.905290$ to below $.883277$ on the shifted grid, and from above $.905365$ to below $.886075$ on the partition grid. Both new maxima are shared by intervals 174 and 175. The maximum on the partition grid over 203 and 204 still exceeds $.884131$. In particular increasing the step at 176 alone cannot cross that value. The two other fractions at 185 and 190 show very small changes on the partition grid. Their acceptance uses the stored binary comparisons and cannot establish a strict decrease of the corresponding true maxima.

[Artifact 16682558372](https://github.com/Rogerhu12/math-research-public/actions/runs/49128026552/artifacts/16682558372) contains the following JSON records by knot and the complete report, identified by SHA-256.

* 176 — `13dd04de0686dc4ddaae1ec0b5d78652b39be01aeeab5c3798922f9742855d77`
* 185 — `87ff3bafbecb907b550ec888846e9c34e127a56d9ab5b7fc645fc55ee64905c6`
* 190 — `52e2d813218d6c2a977a7b0009a9bc9806fa78cad4c0f3c0f28241e057e5dd3a`
* 205 — `926de1f0a449eefc367455c9b7baf0659ee0541af763cf2a1f7034df0c3f3a51`
* 392 — `020a891abd36cfb189667cf401cfa31211dd01c136abece81f0c2b593c3b0034`
* Report — `1641309e040446b9b09de74550a22c1af2656cd2c0cb835caee79347b2e3b319`
