# Fifteen physical directions separate the full continuous convex hull of pose metrics

**Proved by interval computation.** Let $F_t$ be any of the [two-grid motions with zero, five, eleven or twelve changes](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md). Let $G_t=dF_t^T dF_t$. Take a probability measure on the **entire** time interval, the same measure at every material point. A common tensor of the form
$$
                        H=\int G_t\,d\mu(t)
$$
has maximum relative spectral error strictly greater than **93.07212125 ppm**. For measures supported on the 570 quarter clocks the lower bound is **93.22823270 ppm**. These bounds are for a restricted choice of comparison. The eleven-change motion already admits a different single comparison strictly below 74.75 ppm.

**Cost of correcting the physical positions.** Hold any such original $H$ fixed. If a motion $Y_t$ has maximum relative error at most one ppm relative to $H$, the change in the differential must satisfy
$$
           \|dY_t-dF_t\|_{H\to\mathbb R^3}>46.03497\cdot 10^{-6}
$$
at one of at most thirty specified label and time pairs. This applies to nonsymmetric corrections as well. It places no restriction on the direction of the correction away from the tested labels.

## The finite test

Let $J$ exchange the two material axes. In these motions pulling back by $J$ permutes poses by time reversal, because the simultaneous ambient axis exchange drops out of the Gram tensor. If $H$ passes a given error threshold on the full motion, so does the arithmetic mean of $H$ and $J^*H$ by the linear matrix inequalities. This average is a probability average over the first 71 independent links of
$$
                  B_s=\tfrac12(G_s+J^*G_s).
$$
The same argument works for a test using just the chosen labels and directions together with their images under the exchange and reversal. In particular the finite test does not require $H$ itself to have the symmetry.

For each of fifteen material vectors $v_j$ take a fixed pose $t_j$, sign $\sigma_j=\pm1$ and weight $\alpha_j>0$. Define
$$
 X_j=G_{t_j}[v_j,v_j],\qquad U_j(s)=B_s[v_j,v_j].
$$
Relative error at most $e$ implies
$$
 \sum_j\alpha_j\sigma_j X_j
 \le \int \sum_j\alpha_j(\sigma_j+e)U_j(s)\,d\nu(s)
$$
for the induced probability measure $\nu$ on the independent links. With the strictly positive denominator this gives the necessary inequality
$$
 10^6 e\ \ge\
 \min_s \frac{10^6\sum_j\alpha_j\sigma_j(X_j-U_j(s))}
                   {\sum_j\alpha_j U_j(s)}.                    \tag{1}
$$
When the measure uses just the quarter poses the minimum is taken over those poses.

The statement about $Y_t$ follows by writing $dF=dY+(dF-dY)$. If the operator norm of the last term is at most $a$ on all the indicated pairs, the relative errors of $F$ against $H$ there are bounded by $10^{-6}+2\sqrt{1+10^{-6}}a+a^2$. By (1) this requires
$$
 a>\sqrt{1+93.07212125\cdot10^{-6}}-\sqrt{1+10^{-6}}
 >46.03497\cdot10^{-6}.
$$

## Reproducible directions and verification

**Choice of the short list.** [Source](https://github.com/Rogerhu12/math-research-public/blob/b0b5686df809d27cdbbf63db4286f30c245fcbfd/topics/visible-flex-new-mechanism/scripts/r940_active_material_directions_outside_twelve_changes_for_the_affine_metric_weights.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/b0b5686df809d27cdbbf63db4286f30c245fcbfd/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49375908735](https://github.com/Rogerhu12/math-research-public/actions/runs/49375908735), job 151961057055. Archive 16800824402 SHA-256 570521186827fc4c924a890612eafae8fe5dfbd91ee93df6d901f2baba4e0c13. The weighted-directions.json SHA-256 is ceaf8041d8e2bd80bd979ff347ebffa275cffe2dec45073aeb374b2a7453d91d.

**Interval verification.** [Source](https://github.com/Rogerhu12/math-research-public/blob/c9279947e7ee050567d09e3cbb9203db42cc99e9/topics/visible-flex-new-mechanism/scripts/r940_a_lower_bound_for_the_full_continuous_convex_hull_from_fifteen_true_material_directions.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/c9279947e7ee050567d09e3cbb9203db42cc99e9/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49376631270](https://github.com/Rogerhu12/math-research-public/actions/runs/49376631270), job 151963669236. Archive 16803155479 SHA-256 1e16f4a865958a89490fd5381bc8d1aab3bf86571408ab7672e34285495b993c. The whole-time-hull.json SHA-256 is 032d0e80328a6afbde69dc91f17434260cd3c2370e9e6b5b885fccd29dfa63ab.

The choice routine searches for active constraints of a convex-weight problem using the [constant-weight analysis](../notes/R940-physical-refinements-against-fixed-continuum-metrics-of-the-quartic-motion.md#constant-weights-on-the-quarter-poses) and excludes the later changes. Only the rounded positive weights and directions of the resulting list are used by the proof. In particular no assertion of numerical optimality or correctness of an LP basis is required.

Each record is $(j,k,x,n,z,\sigma,r,t,\alpha)$ with integer entries. Use angular cell $j$ with local argument $x$ and radial cell $k$ with Bernstein fraction $n/4$. The tangent coefficients $(r,t)$ are in the original derivative frame $(\partial_v/L,\partial_\phi/C)$ before the common ambient scaling. All cells have $k<93$, so the special pole derivative representation is unnecessary. The common powers of ten suppressed in the two coefficients and in the weights cancel out of (1), as does the common ambient scale. The first half of the clock indices $0,\dots,284$ uses the actual cell and the second half $285,\dots,569$ uses the reversed angular panel $239-j$ with its angular derivative sign changed. The raw clock modulo 285 is four times the independent link parameter with its integer part included. Its endpoint 284 uses the right endpoint of link 70.

The verification rejects any record in a paired rectangle of the eleven changes or in the twelfth rectangle. For the five-change version the only affected radial indices are 48 through 52 and 69 through 73. The second range contains no test record. In the first range the two tested angular indices are 0 and 24, both below the smallest affected angular index 32. This checks those earlier supports separately. On these test labels the angular and radial first jets agree with the unmodified two-grid data. The code reconstructs their two derivative columns for all five quartic position controls of both sides of every independent link, with angular reversal on the reflected side. After contracting with the chosen tangent vector, let $W_i$ be those five spatial vectors. Then the degree-eight squared-speed controls are
$$
        \sum_{i+l=k}\binom4i\binom4l\, W_i\cdot W_l /\binom8k .
$$
Evaluate the indicated control polynomial at $t_j$ for $X_j$. Average the two side polynomials on a common independent link for $U_j$. The numerator and denominator of (1) are thereby actual degree-eight control arrays with interval coefficients.

On a subinterval with all denominator controls positive the ratio is a convex combination of the nine corresponding control ratios. This supplies a lower bound, and direct evaluation on the quarter clocks and subdivision midpoints supplies upper bounds on the minimum. The program splits both arrays at the midpoint by de Casteljau subdivision until the gap is below $10^{-7}$ ppm. It accepts 88 leaves across the 71 independent links. The minimum of the test ratio in (1) is in $(93.07212125243,93.07212125927)$ ppm, with the upper test on link 67 at fraction $2573/4096$. The restriction to quarter clocks gives a lower enclosure above 93.22823270112 ppm. No upper bound on the best comparison error follows from the upper test on this one ratio.
