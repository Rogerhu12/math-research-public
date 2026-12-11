# R2167. Continuous selection restores the fourth fixed-metric refinement on a separate space–time grid

Using only the three position corrections saved by [R2146](R2146-a-time-interpolation-loss-after-a-fourth-spatial-refinement.md), a continuous choice of their amplitudes reduces the worst error on a single held-out grid and 263 physical times from $2.609590\cdot10^{-9}$ to $1.681571\cdot10^{-9}$. The initial physical surface, its metric, the material sphere and the time interval are those of [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md). The old fourth-level direct time interpolants had made the independent peak worse. This new fourth-level decrease is a numerical result on the stated grid. The all-time guarantee below concerns the selector's finite set of material probes.

## A continuous selection rule with a two-sided bound

Write $F$ for the locked third-level movie, $V_i$, $i=1,2,3$, for the saved fourth-level step 1, 2 and 4 position corrections in a single frozen order-71 angular basis. All $V_{i,0}=0$. For every $i$ consider $aV_i$ with
$$
 a\in\{1/32,1/16,1/8,1/4,1/2,3/4,1\}.
$$
At a material probe whiten by the actual initial form $g'_0$. Write $A$ for the whitened tangent matrix of $F$, with columns indexed by the two material coordinates, and $B_j$ for the whitened tangent matrix of one of these 21 candidate corrections. Put
$$
 R=A^TA-I,\qquad L_j=A^TB_j+B_j^TA,\qquad Q_j=B_j^TB_j.
$$
At each time set $S_0=\max_p\|R\|_{\rm op}$ on the selected material probes. Score a candidate by
$$
 S_j=\max_p\max\{\lambda_{\max}(R+L_j+Q_j),\lambda_{\max}(-R-L_j)\}.
$$
This bounds both signs of its actual Gram discrepancy. For an integer $h=2$ or $6$, use gains $d_j=(S_0-S_j)_+/(S_0+10^{-19})$, weights $w_j=d_j^h/(10^{-18}+\sum_i d_i^h)$, and put the remaining weight on the uncorrected map. The resulting movie is $F+\sum_j w_j a_jV_{i(j)}$.

All scores, gains and weights in the exact mathematical definition are continuous in time. This yields continuity in the spatial $C^2$ norm; the weights have no spatial derivatives. Also $B(w)^TB(w)\preceq\sum w_jQ_j$ when the zero correction is included. Therefore the upper sign of the selected Gram discrepancy is bounded by the same convex combination of candidate scores, while its lower sign is bounded by the convex combination of $\lambda_{\max}(-R-L_j)$ and the zero score $S_0$. Every nonzero candidate weight has $S_j<S_0$. On the selection probes at every time the actual spectral discrepancy of the exact rule is consequently at most the original peak $S_0(t)$. It is strictly smaller whenever at least one candidate has positive gain. The same argument would hold for a selector defined by a maximum over the entire compact material surface; the implemented selector uses finite probes.

## Separate physical audit

The probe grid uses 99 shoulder, 67 disk and 73 quarter-longitude coordinates. The separate grid uses 203, 141 and 157; its interior nodes have offset .341 instead of the probe offset .5. Both include the chart ends, poles, waist and quarter-angle axes. The common time list contains the 257 phases $j/256$, the three R2142 slab peak times, and the three R2146 between-node peaks. At each held-out phase the probe grid determines the weights, then the held-out material grid evaluates the actual nonlinear discrepancy. Curvature was measured on that same held-out grid.

| Movie or gain exponent | Largest measured relative spectral error | Time of peak | Largest measured absolute principal curvature |
|---|---:|---:|---:|
| Uncorrected R2151 fine movie | $2.609589667\cdot10^{-9}$ | .015225383132953851 | 3.009987955 |
| $h=2$ | $1.723998042\cdot10^{-9}$ | .01953125 | 3.009982595 |
| $h=6$ | $1.681570657\cdot10^{-9}$ | .01953125 | 3.009982443 |

The $h=6$ peak is on the shoulder near $x=1.24879906833,\ q=0$. On the audit grid the $h=6$ maximum position correction from the third-level film was $3.561\cdot10^{-7}$; the maxima of the changes of its two physical tangent rows were $3.516\cdot10^{-6}$ and $1.120\cdot10^{-5}$. These are sample measurements. They do not enclose the spatial gaps or prove the all-time curvature bound.

The program reads R2151's three exact archived bases and fixes one fourth-level basis for this experiment. For each it uses 256-bit Arb for the six endpoint constraints and the conversion of the unique quintic Hermite correction to six low Chebyshev coefficients. It checks each subsequent binary64 conversion to absolute error $10^{-13}(1+|\text{coefficient}|)$ before using the coefficient in the numerical audit. The three input corrections use the actual node arrays and stored coefficients in the three R2146 audit artifacts.

## How to certify the same selected film over the whole surface

The computation of nonlinear weights in time can be omitted from a uniform *upper*-bound proof. In the frame whitened by $g'_0$, suppose the four complete trajectories $F$ and $F+V_i$ each have uniform relative spectral error at most $b$, and $\max_i\|DV_i(g'_0)^{-1/2}\|_{\rm op}\le d$. Every convex combination, including either actual R2167 choice, then has an all-time, all-material upper bound $b+d^2$. Indeed the mixture Gram matrix is the convex combination of the individual Grams minus the positive semidefinite covariance of the whitened tangent corrections; that covariance is bounded above by $d^2I$. Alternatively, it suffices to bound both signs of the 21 candidate surrogate scores over the full material and time domains. The two numerical reductions above alone give neither such a bound nor convergence to $10^{-11}$. The radius test of [R2159](R2159-chartwise-coercivity-and-an-embedding-budget-for-refinements-of-the-fixed-fine-sphere.md) also requires whole-domain bounds on the selected correction and its actual curvatures.

## Reproduction

[Public run 48876971841](https://github.com/Rogerhu12/math-research-public/actions/runs/48876971841) · [pinned workflow and selector code](https://github.com/Rogerhu12/math-research-public/blob/93800211949d6ad985582a1418d689c467a34960/.github/workflows/larger-6b811939-choose-continuous-fourth-level-corrections.yml) · [full table, all coefficients of the selected weights at the audit times, and fourth basis](https://github.com/Rogerhu12/math-research-public/actions/runs/48876971841/artifacts/16570721446)

For the uncommitted numerical inputs, the SHA-256 of the output archive is 3068c08f7e38208002a497cf79bac9869ad1e88ad915b6ed3819877a1cd1bbc6. Its fourth-basis NPZ has SHA-256 afc90f94d284726fb5990a3af16a8af3367f2ad1888c3a6cd1d4aedc08513e7c and the JSON report 221acf125b54cb6ab980a5dea5d2f81678cf9ff6782fd9863334d51cc1821150.
