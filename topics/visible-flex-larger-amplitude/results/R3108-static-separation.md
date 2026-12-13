# R3108. Eliminating the angle and pricing the height pairs for the polynomial clock

Use R3104 at a fixed Gram control, in a continuous $g$-orthonormal material frame. In the solver below lengths of the control fields are expressed in $10^{-9}$ ambient units, and relative squared-length errors in ppb. The angular variable can be removed exactly. This includes the angular maximizations inside the two-point test.

## Scalar evaluation and separation

Let $Z$ be the current Gram residual including the tangent control, and $B_j$ the nineteen R3104 slope matrices including the factor $-2$. There are two choices.

* Use all the $B_j$, taking the intersection of their feasible height intervals.
* Fix a symmetric $B$, and take $\gamma\ge\max_j\|B_j-B\|_{\rm op}$. Use just $B\pm\gamma I$. This is sufficient because the resulting spectral price is $\|Z+h B\|_{\rm op}+\gamma |h|$.

In the first case use the following single-matrix calculation with $\gamma=0$ for each slope separately. Separate $Z$ into its half trace $f$ and vector $p=((Z_{11}-Z_{22})/2,Z_{12})$. Use $g_1,q$ for the corresponding parts of $B$. Minimize
$$
 |f+h g_1|+|p+h q|+\gamma|h|
$$
on $[-30,30]$. A complete finite list consists of both ends, zero, any isolated trace zero, and the following interior candidates. For $\beta=\pm g_1\pm\gamma$, $n=|q|^2>\beta^2$, use
$$
 h=-\frac{p\cdot q}{n}-\frac{\beta |\det(p,q)|}{n\sqrt{n-\beta^2}} .
$$
Include $-p\cdot q/n$ too when $n>0$. Indeed the absolute scalar terms are affine on the open sign intervals. On each the derivative of the remaining term is $(p\cdot q+hn)/|p+hq|$ wherever defined. The extra point covers a possible cusp. A flat interval needs only an endpoint. If $q=0$ the scalar breakpoints suffice.

For a trial price $a$ above that minimum start at any minimizer $h$. For each sign and each slope $D=B\pm\gamma I$ let
$$
 P=a I\pm (Z+hD),\qquad Q=\pm D
$$
using the same sign in $P,Q$. The generalized eigenvalues $\lambda$ of $(Q,P)$ impose $1+\lambda(z-h)\ge0$. Intersect all the resulting intervals and $[-30,30]$. This gives exactly the feasible heights $z$, by congruence with $P^{-1/2}$. At equality with the minimum one can intersect the intervals at decreasing larger prices or test the two diagonal entries and determinant directly. The same calculation works as a box certificate. Enclose a central $Z$ in operator norm to accuracy $\epsilon$, take $a-\epsilon$ for it and enlarge $\gamma$ to include all slope variations in the box. The resulting interval works throughout the box. To retain arbitrarily small margins one can keep all nineteen families separately and enclose each about its own center.

At a failed height comparison take an active signed eigendirection at each of the two limiting endpoints. A lower endpoint supplied by a directional constraint has negative slope and an upper endpoint positive slope, when the corresponding interval has interior. A constant endpoint is simply a bound on the height. Thus the cuts of R3092 follow by combining at most two linear rows. At a singleton interval the same cuts follow by limits from larger prices. A signed eigendirection at any trial height still gives a valid row even if it misses the maximizer. The floating point search can use such rows and reprice the primal variables independently.

## Testing the material pairs

For the R3104 input use the R3100 chord bound
$$
 d(r)=.66132\sin\left(\min\{\pi/2,\sqrt{1-3\cdot10^{-9}}\,r/.66132\}\right)
$$
at initial distance $r$. In the solver units $C(x)$ is $10000x^2$ up to $.005$ and $100x-.25$ thereafter. Suppose a finite list of material intervals is $[l_i,u_i]$ and set $w_i=l_i-\min_j u_j$. Skip $w_i\le0$. For the remaining $i$ the only possible violations are inside the initial ball of radius
$$
 \frac{.66132}{\sqrt{1-3\cdot10^{-9}}}\arcsin\frac{C^{-1}(w_i)}{.66132}.
$$
Indeed $w_i\le60$ and $C^{-1}(60)=.6025$. Test the actual gap on every point returned in this ball. With full reflection orbits and invariant intervals one needs only the distances of componentwise absolute positions, since these realize the smallest distances over the orbits. For boxes of initial radius $r_i$ around their centers one can enlarge each query by $r_i+\max_j r_j$ and lower the pair distance by $r_i+r_j$, truncated below at zero. Thus no dense table of pairs or angular samples is needed. The ball query has no worst-case sparsity guarantee.

## Local inverse fields

Let $c$ be a center, $a$ a unit ambient direction and $r\le.09$. Write $v=X-c$. Use
$$
 W=a(a\cdot v)(1-|v|^2/r^2)_+^3,\qquad V=\Pi_{T_X} W.
$$
The radial map $v\mapsto v(1-|v|^2/r^2)_+^3$ has derivative eigenvalues $(1-u)^3,(1-u)^2(1-7u)$ inside its support, $u=|v|^2/r^2$. Both have absolute value at most one. Thus $|V|\le r$ and $\|dV\|_g\le 1+3.025r$, since the operator norm of the derivative of the orthogonal tangent projection in a unit direction equals the length of the normal derivative. Sum over all eight coordinate reflections of $a,c$. At most $m=2^{\#\{j:|c_j|<r\}}$ copies can contribute at a point. A coefficient budget
$$
 \sum_i |v_i|m_i(1+3.025r_i)\le 79
$$
therefore satisfies both R3092 tangent bounds. To use larger dictionaries the same budget can be imposed separately on each material box, summing only over the reflected supports that meet that box. This also gives both bounds everywhere and permits arbitrarily many disjoint supports.

## Numerical scope

The [solver](https://github.com/Rogerhu12/math-research-public/commit/138e85582ea93220bd5cf1c1f860d04b28376461) uses $B=B_9$ and the second slope option. It reconstructs the seven whole-sphere two-jets at the actual stamps, transforms to degree-six Bernstein form, adds the elevated linear correction and uses products of coefficients for the Gram and second form. At each material grid point the thirteen price tests therefore treat the whole interval in exact arithmetic. The additional five real clocks test the time-combined tangent controls with their actual normalized slopes. These are floating point calculations on finite material grids. A continuous spatial certificate would require enclosures such as the box calculation above.

## Results for the interval from knot 19 to knot 20

Use the [completed replay](https://github.com/Rogerhu12/math-research-public/actions/runs/49061094754/job/150912606207), artifact 16660211042. Compare $Q_6F+sC$ at $s=19/30$ and at $s=1$ as justified by R3116. The replay adds $sC$ directly to the degree-six controls by degree elevation of its affine interpolation. The test projects a cubic Cartesian field tangentially and includes an auxiliary scalar cubic for the least squares solve. It clips spectral values iteratively and retains the best trial separately for each coefficient. In the audit, discard the scalar cubic and recompute the height price with all the material pairs. On both held grids the sampled tangent sizes permit the full step. Here are the resulting upper endpoints of the numerical price searches on the second grid $(432,207,.639)$, in ppb.

$s$ | Comparison | Zero tangent | Cubic 0 | Cubic 1 | Cubic 2
---|---|---:|---:|---:|---:
$19/30$ | Thirteen controls | 1.835080 | 3.176029 | 16.855564 | 42.311541
$19/30$ | Five clocks | 1.834318 | 2.920306 | 16.748853 | 42.310129
$1$ | Thirteen controls | 1.490048 | 8.930695 | 43.716371 | 51.485679
$1$ | Five clocks | 1.490002 | 8.906154 | 43.654716 | 51.052617

The clocks use local fractions $0,.193,.5,.817,1$. The degradation persists at the physical times, so the control enclosure alone cannot explain it. This calculation gives no descent result for independently fitted inverse labels. Even the baseline misses the R2300 knot-19 witness for the **uncorrected** Gram at full strength, since these prices permit a nonzero height and the grid is finite.

Two further tests at $19/30$ used the compact tangent dictionary or the R3112 gradient cone. For the compact dictionary the two maxima with and without fitted columns agreed to the reported precision on all three grids. For the gradient test on $(190,90,.412)$, the upper endpoints for the chord bound, the lifted zero vector and the lifted gradient search were respectively $1.831164,1.831220,1.831220$ ppb. The latter two use a common ball enclosing the simultaneous chords and tolerance $.0003$. There is no resolved advantage at this resolution. The SHA-256 values for the reports are

* `joint-thirteen.json` — `aedc918e7f76d05fc1774ef2a04da87a45b2dcc9d19c8704b942a6689afe87c7`
* `full-thirteen.json` — `0e2ef007a8e0fe25fc8a5fe08e4b41c6aa80791a03a517946407c9a5c697e43b`
* `static-thirteen.json` — `f7c2d759fcd89cfd2d787af33b7ad9ad4138b8af388b6b3b79eeaf8cb0fff740`
* `tilted-height.json` — `fcc77a02fb6d4915789ac8089e32d5c710ba293653956d70340c0212167fc2fb`

## Actual height and inverse-label replay

A separate [physical test](https://github.com/Rogerhu12/math-research-public/actions/runs/49055061943/job/150892985633) used $Y=(1-s)F+sP$ with $s=19/30$. This includes the residual $(1-s)(F-Q_6F)$ compared with R3104. The finite program projects trigonometric Cartesian fields tangentially at $X$, and uses scalar ambient cosine products on the moving positions. It solves linear programs at knots 17 through 24, takes zero coefficients on all other knots and interpolates the coefficients affinely. It then solves both actual equations, projecting the displaced initial label to $X$ and moving normally to the level $\rho_Y=\eta$. The inverse pullback is priced by comparing these two induced Grams at the common preimage. These are the ray and nearest-label calculations preceding $C^2$ smoothing in R3092.

Here is a whole-domain safety estimate for these controls in exact arithmetic. For a tangential column with frequency vector $k$ the value and derivative bounds in the solver units are $1$ and $|k|+3.025$ by the tangent projection estimate. For an ambient product of cosines the three bounds are $1,|k|,|k|^2$ by componentwise differentiation. The absolute coefficient sums use the four weights $4+|k|$ for the vector columns and $1,|k|,|k|^2$ for the scalar columns in their respective budgets. All eight post-rounding maxima are below $76,24,94,1260$ respectively by the program, with the frequencies and coefficients in the archive. There are fewer than 200 terms per sum and the rounding margins to $77,25,95,1300$ cover the binary64 norms and sums. Thus the R3092 vector bounds and R3088 scalar bounds hold on every intervening clock. Starting from $E(Y)<2.883$ ppb, the two linear charges in R3092 are at most $154$ and $2(3.025)25(1+3\cdot10^{-9})$ ppb. R3092's quadratic and smoothing charges and change of denominator give an actual continuous spatial $C^2$ movie with error below $309$ ppb and reach above $.330655$. Both updates vanish at both endpoints. This safety estimate is too coarse to decide descent.

For the floating point replay, the reported material-grid maxima in ppb were

Grid | Clock set | Input | Output
---|---|---:|---:
$(77,38,.376)$ | All knots and all midpoints | 1.843470 | 1.784200
$(243,112,.831)$ | Support intervals at $0,.263,.5,.787$ | 1.844959 | 1.732500
$(389,183,.236)$ | Support intervals at $0,.5$ | 1.845138 | 1.812546

The last grid finds the new peak at clock 20 on the disk, at $(3.322970284160745,.708184221839611)$. Here the linear prediction is $1.812545$ ppb. On the same clock the largest pointwise difference of computed linear and replay prices anywhere on that grid is about $.01308$ ppb. This discrepancy is much larger than the exact-arithmetic quadratic allowance and remains a numerical accuracy concern. The table certifies neither a decrease of the true maximum nor a rate under refinement. Artifact 16655991272 contains `physical-level-coordinates.json` with SHA-256 `a77a11ec73cdde377904410f21f5475c3f55993bd303e50b33c205416c0b7ef3`.
