# Two independent waist harmonics and a positive region between two saddle belts

**Numerical investigation.** In the [single-belt computation](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md) the second and fourth harmonics of angular speed on the waist were both negative in coordinates starting at the long axis. The [two marked axis test](../results/R940-the-second-and-fourth-speed-harmonics-required-for-a-thirty-percent-waist.md) requires substantially larger magnitudes with opposite signs. Here we vary both harmonics independently and include a positive-curvature region between two negative belts on each half of the sphere. The [standalone script](../scripts/r940_match_a_positive_region_between_two_saddle_belts_and_fit_two_waist_harmonics.js) continues the data through all three finite changes of curvature sign and the entire pole. Each of the two negative belts uses transport and each positive region uses a two-sided boundary computation.

This is a different reference from the [rigorous two-frequency calculation](../results/R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md). The latter starts at a positive waist. Its arithmetic and nonlinear existence conclusions cannot be imported for the numerical profile below.

## Geometry and input

Use the [waist convention and equations](../results/R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md) with material polar angle $\theta$. At the planar waist $\theta$ is arclength. The normal angle there is $\eta$, and
$$
    W_0(\eta)=\frac{d\theta}{d\eta}=1+\sum_{k=1}^n c_k\cos(2k\eta),\qquad
    \theta(0)=0 .
$$
Integrate the horizontal tangent $(-\sin\eta,\cos\eta)$ against $W_0\,d\eta$ keeping the coordinate reflections. Use $f''=Bf$, $p=f'$, $f(0)=1$, $p(0)=0$,
$$
    g_0=1+p^2,\qquad \frac{ds}{dx}=\frac{\sqrt{g_0}}{f^2},\qquad
    R=1/f,\qquad g=ds^2+R^2d\theta^2.
$$
The four consecutive finite intervals on the upper hemisphere have lengths
$$
   L_1=\frac{\tau_1}{d(1-\sigma/2)},\qquad
   L_2=\frac{h}{a(1-\sigma)},\qquad
   L_3=\frac{\tau_2}{b(1-\sigma)},\qquad
   L_4=\sigma L_3,\qquad \sigma=1/8 .
$$
On each interval write $y\in[0,1]$ for the fraction of the interval already traversed. With $P(y)=y^2(3-2y)$ on $[0,1]$ extended by constants, put $\ell(y)=P(y/\sigma)$, $r(y)=\ell(1-y)$. The four coefficients and the infinite end are
$$
           -d^2 r(y),\qquad a^2\ell(y)r(y),\qquad
           -b^2\ell(y)r(y),\qquad q^2 P(y),\qquad q^2.
$$
The changes of sign have zero derivative on both sides. For the last interval use the exponential solution for $f$ and the [polar compactification](../results/R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md). The fixed constants are given in the table.

| Input | $d$ | $a$ | $h$ | $b$ | $q$ |
|---|---:|---:|---:|---:|---:|
| A | 1.2594501157 | 1.6163839153 | .3643106207 | 1.7121128319 | 2.1174572626 |
| B | .7327783610 | .8187046362 | .3053013037 | 1.2930209350 | 1.9247766868 |

The numbers in the table are rounded. Use the script for the full inputs. The shooting widths are positive, with the following numerical values.

| Input | $c_1$ | $c_2$ | $\tau_1$ | $\tau_2$ |
|---|---:|---:|---:|---:|
| A | $-.53$ | $.075$ | .3383834069 | .3754363254 |
| B | $-.4$ | $.1$ | .3243611496 | .3621796948 |

## Passage between the two negative belts

The second form entries below are in the orthonormal frame of the metric. The angular entry is $n_{\rm ang}=f(1+g_0u)/\sqrt{g_0}$ and the mixed entry is $m=f^2v$. Fields $u,v$ have cosine and sine coefficients respectively in the fixed material angle. On either negative interval use
$$
             W=\frac1{1+g_0u},\qquad V=g_0 v W,\qquad
             H=\theta_\eta/W .
$$
Start at the waist with $W=W_0$, $V=0$, $H=1$. Use the [moving angular grid](R940-shooting-through-a-positive-waist-and-a-whole-negative-belt-with-a-moving-angular-grid.md) with $\theta_x=-V$, carrying all three frame vectors and the point itself. At the end of a negative interval use the quadrature forms
$$
             u\,d\theta=\frac{H(1-W)}{g_0}\,d\eta,\qquad
             v\,d\theta=\frac{HV}{g_0}\,d\eta .
$$
These formulas retain the original grid index from the waist even on the second negative belt.

For the intervening positive region the input at its **left** end is the entire vector of $u$ coefficients returned by the first belt, including the mean. Use $n$ extra shooting unknowns $z_k$ at the **right** end, specifying
$$
                        v_{2k}+a u_{2k}=z_k,\qquad 1\le k\le n .
$$
This is a choice of coordinates for the unknown right trace. The same [Lobatto boundary recursion](R940-matching-the-positive-ramp-and-the-pole-as-one-boundary-problem-at-the-fifteen-percent-waist.md) as on the polar ramp applies. Start the backward affine relation $v_{2k}=Y-Zu_{2k}$ with $Y=z_k$, $Z=a$. The zero-frequency recurrence integrates a scalar source. After the backward pass add a constant to restore the left mean. Then solve forward for the nonconstant coefficients, update all sources, and iterate.

Across this region keep each transported $\theta$ fixed. Evaluate $u,v$ at these angles for the frame integrations. Initialize the second negative interval by the formulas for $W,V,H$ above using the same $\theta_\eta$ carried to the start of the positive interval. At the second negative exit, the positive ramp and the polar part use the joined boundary problem of the single-belt computation.

The two shooting residuals at each index are the mismatches of the mixed entry variable $v_{2k}$ at the first negative exit and $v_{2k}/q$ at the second negative exit, scaled by $1/2$. They give $2n$ equations. After fixing $c_1,c_2$, the $2n$ unknowns are $c_3,\ldots,c_n$, all $z_k$, and $\tau_1,\tau_2$. The polar mean mismatch and the defects of positions and frames are separate checks. The script also measures the pointwise defects of $(1/W,V)$ at entry to the first positive piece, and of $(u,v/q)$ at entry to the polar ramp and at the ramp-to-pole join.

## Reproduction and independent refinement

Run the Node file without options for A or with `--second` for B. Add `--fit` for the more expensive coefficient fit from a six-mode seed, or `--rows` for the uncorrected frame arrays of the fitted mesh. The arrays include position, the full three-dimensional frame and the three entries of the shape operator in the [original row format](R940-a-northern-frame-and-both-material-derivatives-at-the-fifteen-percent-waist.md). The final fit has 14 modes for A and 22 for B. At that mesh the retained residuals have maximum absolute component below $2\cdot10^{-15}$ in each fit. The omitted modes remain important.

All three diagnostic resolutions per input fix the whole coefficient vector, with zero padding in both sets of positive frequencies at the larger mode counts. The metric reference uses 2048 panels on each of the first three finite intervals, 512 on the fourth and 2048 in the compactified polar variable. For each of the numerical rows we use the [closed $C^2$ interpolation](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md) with the same angle and arclength conventions, including the polar jet adjustment. In particular, the entries used for the Gram and curvature tests are derivatives of the interpolated position. The comparison resizes the numerical arclength interval to the fixed reference interval. Use `model().at(s,theta,phase)` as in the previous computation. The phase is an angular translation in radians.

In each line below $N$ is the number of angular intervals on a quadrant. The first three finite parts each have $M$ panels, the fourth has $M/4$ and the compactified pole has $M/2$. The bridge and pole checks are the two pointwise shape discrepancies just described. The frame column includes the position and all three frame vectors at the pole before correction. Gram is the sampled maximum spectral error relative to the fixed metric after correction and interpolation.

| Input | $n$ | $N$ | $M$ | Bridge | Pole | Frame | Gram |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 14 | 30 | 32 | $6.96\cdot10^{-5}$ | .002114 | .0001202 | .005563 |
| A | 14 | 36 | 48 | $6.96\cdot10^{-5}$ | .002117 | .0001181 | .005408 |
| A | 18 | 52 | 80 | $4.85\cdot10^{-5}$ | .001831 | .0002508 | .003806 |
| B | 22 | 42 | 56 | $5.72\cdot10^{-8}$ | .00004097 | $1.38\cdot10^{-6}$ | .0001078 |
| B | 22 | 62 | 88 | $2.06\cdot10^{-9}$ | .00004103 | $1.45\cdot10^{-6}$ | .0001084 |
| B | 28 | 84 | 144 | $9.71\cdot10^{-9}$ | .00003108 | $1.28\cdot10^{-6}$ | .00004829 |

A further diagnostic is to vary the fit dimension itself before freezing the input. In B the pointwise discrepancy at the last positive piece went from $.01133$ at six modes to $.0003515$ at twelve modes to $.00004103$ at twenty-two. The first bridge discrepancy on those three fits was $.002179$, $1.75\cdot10^{-6}$ and $2.06\cdot10^{-9}$. The dominant remaining mismatch is at the polar piece. In the final B mesh the two largest absolute coefficients among the last three $z_k$ are about $8.2\cdot10^{-6}$ and $2.04\cdot10^{-5}$. Resolving the polar rematching requires more than reducing the error of integration through the two negative belts.

## Size and limitations

In A the two marked waist half widths are approximately $1.171474$ and $.818597$. On the finer diagnostic mesh twice the largest sampled norm was $3.709085$ and the largest absolute principal curvature was $2.63744$. This gives a marked change about $.09514D$ by the opposed axes and a local curvature radius about $.10222D$. In B the half widths are about $1.126607$ and $.860076$, the diameter sample $5.057093$ and peak curvature $1.88090$. The corresponding ratios are $.05270$ and $.10513$.

These values show that the two positive regions allow the desired sign of the fourth harmonic at a substantial second harmonic. The magnitudes are still short of the two-axis requirements. The metric discrepancy in both cases exceeds the tolerance, and the fixed-input measurements do not establish continued error decrease. In particular the endpoint discrepancy in A rises on refinement. The sampled curvature test alone does not control reach. No uniform immersion or embedding estimate is asserted. A pure angular shift has fixed unmarked image.
