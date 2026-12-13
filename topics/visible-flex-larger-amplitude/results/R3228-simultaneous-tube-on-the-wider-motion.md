# R3228. A simultaneous tube test on the enlarged set of material knots

**Proved geometry with numerical metric comparisons.** Use the fourteen-knot geometry calculation of R3212 with the larger label test of R3220. Take the position coefficients of R3204 as binary inputs. The fields before construction are now piecewise affine on the entire clock. The two end vectors are exactly zero.

## Doubling the allowed material slope

Take the loose label size $10^{-7}$ of R3220 and permit $d=\|dh\|_a\le2\cdot10^{-5}$. Keep the other R3208 global bounds. With $B=.01$, $b=3\cdot10^{-7}$ and $r=2\cdot10^{-7}$, direct substitution into the two rows of R3208 (4) gives $\epsilon=2.1\cdot10^{-9}$ and $\delta=2.1\cdot10^{-16}$ as strict upper bounds. The change in the normal is bounded by
$$
 \frac{d+\epsilon}{1-\epsilon}<.000021.
$$
Indeed the gradient of the defining function has normal component at least $1-\epsilon$ and tangential component bounded by $d+\epsilon$. The angle is acute and its chord is at most its tangent. The same R3208 support argument therefore works. In the curvature comparison replace $1-2.02\cdot10^{-9}$ by $1-2.1\cdot10^{-9}$. The ray derivative error is now bounded by $\gamma=2.2\cdot10^{-9}$ and the right hand side of R3208 (5) by $9\cdot10^{-14}$. Including the $4.7\cdot10^{-13}$ projection charge of R3220 and the height and normalization terms gives the following upper price in ppb for any verified degree-nineteen bound $p_*$ in the same units.
$$
 \frac{p_*+.00067}{.99979}.                                      \tag{1}
$$
This allows a larger height slope without requiring any third derivatives. The same projection and smoothing arguments preserve the spatial regularity and continuity in the stated topology.

## All time layers touched by a field

Use the four closed intervals cut out by $0,1/16,1/4,3/4,1$. The first two take the R2253 data from slab zero, and only the first uses the R3216 improvement. The others take slabs one and two, respectively. The R3116 comparison with the first and second strip bounds of the 393 correction uses each layer's own connection and lower stretch. The R3192 first-order projection of the Cartesian derivative is unnecessary here. The R3212 transfer of the scalar Hessian, the identification of neighboring roots by the coordinate lengths, and the R3208 ball-average test are applied separately on all layers.

For every nonzero knot $j$ let $I_j=[t_{j-1},t_{j+1}]$. Test the field at $j$ on each layer meeting the interior of $I_j$ in a nontrivial interval, using **the same field on that whole layer** for the test. If a layer touches just one endpoint of $I_j$, the coefficient of that field there is zero. Thus no contribution is omitted. At any intervening physical time the nonzero contributions are a convex combination of tested fields and zero, and all the endpoint bounds are valid simultaneously on at least one closed layer containing that time. On a fixed layer the R3212 neighbor lists, stretch estimates and curvature caps are common to all these fields. This gives the entire time test by convexity, with no loss proportional to the number of active knots.

## Improving only the required shoulder bounds

In the three later layers take the maximum of the full-step R3208 curvature test over the active fields on each shoulder root. For entries at least $3.02429$, take up to the 500 largest for a second pass. Run the R2245 joint-vertex comparison on the original root over its **whole original slab**, using $3.014$ and then $3.018$ in case of failure. The R3216 forced splits and discarded children are omitted here. The calculation uses the same native positions, precomputed reserves, corrected derivatives and old joint weights as R3216. Add $10^{-6}$ to a passing coefficient and take the smaller of this bound and the original R2253 cap. On every other root keep the old bound. The independent R3116 cap $3.022825$ on the disk stays in force. No root is accepted on account of the preliminary ranking.

After repricing, repeat the complete geometry calculation from the original arrays on every layer. At each nonzero knot choose the smallest of the resulting loose dyadic steps over the layers tested for that knot. Use this multiplier on all four fields together and preserve the original zero vectors. For a separate larger library repeat the search with a maximum multiplier of two. The comparison with the loose test capped at one is checked at every knot. Any nonnegative steps up to the larger common maxima also satisfy the tube test, irrespective of the price of the resulting metric. The error formula (1) above with the new fields applies to the resulting motion. The formulas refer to exact products of the recorded dyadic multipliers and binary data. The new binary array of products is a numerical replay of those parameters.

## Direct comparisons

Keep the R3204 grids including the additional contacts. Whenever a step differs from one recompute both of its incident intervals using the adjusted fields at both endpoints. Unchanged intervals reuse their original records. The program checks that the affected rows and the original exterior rows partition all 392 interval indices. The prices are still the full degree-nineteen expression and the physical comparisons of the two differentiated maps before averaging and projection. The exterior uses all thirteen old Bernstein controls. The spatial maxima in these comparisons are finite tests. The geometry proof above covers the entire material sphere.


## Accepted fields and observed prices

The [recalculation](https://github.com/Rogerhu12/math-research-public/commit/cef0eaf91b6c838340152a63d49a44ecc4cab57c) in [job 151057899159](https://github.com/Rogerhu12/math-research-public/actions/runs/49107033615/job/151057899159) found 90 nonzero vectors on the 91 selected knots. Knot 179 has the zero vector. With the old geometric bounds the minimum allowed multiplier was $.024659931659698486$ and 63 of the 90 required a reduction from one. All **367** requested shoulder roots passed the second calculation at the first coefficient $3.014$, giving the improved bound $3.014001$ on those roots.

The final geometric comparison accepts **34 full words and 56 reduced words**, with minimum multiplier $.04806417226791382$ at knot 208. In particular every choice of independent multipliers in $[0,.0480641]$ at the 90 nonzero knots gives a thick motion. The larger individual limits in the archive are also simultaneous, by the layer argument above. The resulting averaged and relabeled motions start at the same $X$, retain the R3116 terminal map and its displacement witnesses, and have reach $>.330655>D_0/10$ on the whole sphere and clock.

Some of the limiting tests are as follows. The displayed multipliers are rounded down from the capped-at-one column. The next two columns are upper bounds evaluated at the actual dyadic choice, with $|h|$ in nanounits. The curvature column includes the additional numerical reserve in the test.

Knot | Multiplier | Scalar size bound | Curvature bound
---:|---:|---:|---:
19 | 1 | 50.999 | 3.022907
27 | 1 | 62.401 | 3.022930
36 | .45890730 | 100 | 3.022960
174 | .10179120 | 100 | 3.023814
188 | 1 | 32.908 | 3.023956
190 | .11432725 | 100 | 3.023813
191 | .05433797 | 100 | 3.023805
208 | .04806417 | 100 | 3.023804

For example at 191 the bound on scalar size is $99.9999126$ rounded up, despite the curvature margin. The size test uses separate absolute controls on the tensor and the polar supplement. A small field on a grid can still give a large sum of these bounds.

With the capped-at-one choice the program recomputes 66 of the 97 incident intervals and carries over the remaining 31 unchanged. Both grids use the R3204 common price below $.808152$ ppb on the 295 other intervals. The maxima over all 392 interval records in ppb are

Grid | Polynomial controls | Five direct samples on incident intervals | Limiting control interval
---|---:|---:|---:
Shifted | 1.011181 | 1.011154 | 190
Partition | 1.052866 | 1.052866 | 187 and 188

These numbers give the observed comparison for an admissible geometry selection. They do not certify the small premise of (1) between spatial nodes. In particular the geometry check alone does not give a continuum estimate of $1.052866$ ppb.

Artifact 16675676702 includes these files with their SHA-256 values.

 * `wide-geometry-initial.json` — `992240f012f0b0c83d85f812eb79074e06e860d52f72dc2144fe1729effe14c7`
 * `additional-caps.json` — `c9bac847d731db94c85fea1eaa1ecaee477a5b19a72e6df8b7e4a50ed3c24209`
 * `wide-geometry-final.json` — `9810800a59395a8f3839fc1b29cf4400e4b4385ac34e744863092bfc13801854`
 * `wide-geometry-scaled.npz` — `fc3e76f4cae800d76652fe7bd9d20fe163201cabb0eef0a8f5af75282ae6424c`
 * `wide-geometry-held.json` — `961bd28779a2dbf3a61d379cfb0aa80788f5fe9e73bc9c90f1332b3ffc4af361`
