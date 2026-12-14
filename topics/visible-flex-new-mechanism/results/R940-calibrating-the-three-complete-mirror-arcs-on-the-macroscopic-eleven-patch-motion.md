# Exact calibration of the three mirror arcs on the eleven-patch quartic sphere

**Proved for the full motion by an interval computation.** The eleven-patch quartic sphere admits a continuous physical change of its three coordinate scales that makes the two meridian quarter-arcs identically $2.286702$ long and the equatorial quarter-arc identically $1.534398$ long. All three equalities hold at every time. Its actual initial diameter is below $2.986464748$. Its reach exceeds $.298649301>.10000094D_0$ throughout the motion. At one time its material displacement exceeds $.300146D_0$ and its registered image displacement is positive. The calibrated images admit material maps and a single smooth metric for which all three mirror circles match in their **full tangent-plane tensor** throughout the clock. The common metric on the complementary open disks and its fixed-input refinement remain open.

The original eleven-patch images have a strictly positive refinement floor even under unrestricted continuous reparametrization. The physical calibration removes the changing meridian length used to prove that floor. [Original physical input](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md) and [fixed-image refinement floor](./R940-three-nonconstant-mirror-curvatures-and-one-changing-arc-force-a-physical-shape-correction.md).

## True material velocities and interval integration

Write $D_\alpha=\operatorname{diag}(e^{\alpha_x},e^{\alpha_y},e^{\alpha_z})$. The 71 first-half links have five time controls each. Recover the actual original position and its quartic increments, including the endpoint increments. All eleven localized fields vanish on neighborhoods of the three mirrors. For either vertical meridian, evaluate the six radial position controls at the mirror angle and form their forward differences with the degree-four Bernstein weights multiplied by 5. For the waist, differentiate the first radial control in each angular cell and multiply by 2 to obtain the derivative in its unit local coordinate. Both operations take place in the original physical parametrization. The input's common positive spatial scale is denoted by $s_0$.

For an arc in plane $ij$ let $V_t$ be this two-component derivative before common scaling. For $a=i,j$ form
$$
 H_a(t)=s_0\sum_{\rm cells}\int_0^1 \frac{V_{t,a}^2}{|V_0|}\,du .
$$
The rigorous integration first freezes the midpoint of **every coefficient of every velocity control polynomial**, including the highest angular coefficient. For a cell in the centered coordinate $x=2u-1$, write $\widehat V_{\ell,a}$ for the frozen polynomial and let $\varepsilon$ be the maximum over all controls and components of the sum of absolute coefficient radii. Then $|V_{\ell,a}-\widehat V_{\ell,a}|\le\varepsilon$ pointwise. This covers angle-dependent Taylor remainders. Choose $M$ above all $|\widehat V_{\ell,a}|$, $d_0>0$ below $|\widehat V_0|$ on the cell, and put $d=d_0-2\varepsilon>0$. For every pair of control velocities in one world component, the absolute error of its weighted product integral relative to the frozen integral is at most
$$
 s_0\left(\frac{2M\varepsilon+\varepsilon^2}{d}
              +\frac{2 M^2\varepsilon}{d_0d}\right).
$$
The first term accounts for the two numerator factors. The second bounds the change in reciprocal initial speed.

For the frozen integrals, form the positive weight $1/\sqrt{|\widehat V_0|^2}$ by the interval binomial expansion on subdivisions for which its normalized squared argument differs from 1 by less than $1/8$. Integrate powers of $x$ against this weight once per cell. The corresponding moment matrix acts on the five time-control rows; add the absolute error above to each entry of the resulting $5\times5$ matrix. Entry $(\ell,h)$ contributes to the temporal Bernstein coefficient $\ell+h$ with factor $\binom4\ell\binom4h/\binom8{\ell+h}$. There are 102 cells per meridian, 240 on the waist, nine coefficients per link and 64 time subdivisions of every link. The native program checks all first-half links; reflection, time-reversal and axis exchange give the other half.

Set $r_*=\sqrt{(1+.00007475)/(1-.00007475)}$. The original full tensor certificate bounds $|V_t|/|V_0|$ in $[1/r_*,r_*]$. For each edge,
$$
 L(t)\in \tfrac12(L(0)+H_i(t)+H_j(t))-
                [0,\tfrac12 L(0)(r_*-1)^2].
$$
This follows by expanding $(|V_t|/|V_0|-1)^2$. The first axis share in the derivative of $\log L(D_\alpha F_t)$ at $\alpha=0$ lies in $[1/r_*,r_*]H_i(t)/L(t)$. The two shares sum to one.

## Actual scale factors throughout the clock

For the ordered edges $xz,yz,xy$, the Jacobian of the three log lengths at zero has rows
$$
 (a,0,1-a),\qquad(0,b,1-b),\qquad(d,1-d,0).
$$
If every nonzero entry is at least $\mu$, the max-norm inverse bound is $2/\mu-1$. Indeed each inverse row sums to one and its single negative entry has magnitude at most $(1-\mu)/\mu$. Evaluating the explicit inverse on each time box gives the Newton step $u=J^{-1}(\log L^*-\log L(0;\,t))$, where $L(0;\,t)$ denotes the physical lengths at time $t$ at zero scale change. The Hessian of each log length has nonnegative quadratic form bounded by $2\|v\|_\infty^2$: it is twice the average conditional variance of the chosen world-coordinate entry of $v$, plus the variance of its conditional mean. Thus the frozen-Jacobian iteration is a contraction on $\|\alpha\|_\infty\le36\cdot10^{-6}$ as soon as $\|u\|_\infty+C(36\cdot10^{-6})^2$ is within this radius and $2C(36\cdot10^{-6})<1$. [Three-length inversion and the material correction on the entire mirror network](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md).

The interval return gives $\mu>.18628854$, $\|u\|_\infty<30.835529$ ppm, and one can use $C=11$. The unique true solution differs from $u$ by at most $.014256$ ppm, hence $\|\alpha\|_\infty<30.85$ ppm. The target lengths are the same on exchanged meridians, so uniqueness preserves time exchange. The solution is continuous in time, and each physical map acts linearly on space, preserving the required spatial $C^2$ regularity and continuity. Before any further material reparametrization, the original comparison metric gives a uniform relative error below $137$ ppm by multiplying its two bounds by $e^{\pm2(30.85\cdot10^{-6})}$. The exact mirror-network matching uses a further material map fixing the axial labels. Its proof also gives a time-independent open neighborhood of the three circles passing one ppm, without a specified width. The bound of $137$ ppm applies in the original parametrization.

## Diameter, tube and simultaneous displacement

The componentwise upper bounds for $\alpha(0)$ in ppm are $(-11.11391,29.30390,-21.33875)$. On the outer initial cells $k\ge79$, the actual radius is below $1.493222287$ and $|y|<.954550$. For $k<79$ the radius is below $1.49186394$. Using the looser componentwise caps $(-10,31,-20)$ ppm gives $D_0<2.986464748$. The high-cell bound uses the $y$ coordinates of all six radial Bernstein controls on all 240 angular cells, split into four angle subintervals and enlarged by the full $.00014$ physical displacement window. [Initial tail calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/49390959765/job/152014725374) and [initial radius partition](./R940-three-nonconstant-mirror-curvatures-and-one-changing-arc-force-a-physical-shape-correction.md#a-physically-modified-input).

For a linear map, the two-sided normal–chord characterization of reach transfers a lower bound $R$ to $R\sigma_{\min}^2/\sigma_{\max}$. The verified joint minimum of all $2u_i-u_j$, decreased by three nonlinear error bounds, gives
$$
 \operatorname{reach}(D_{\alpha(t)}F_t)
 \ \ge\ .298672\exp(-76.002037\cdot10^{-6})>.298649301 .
$$
Retaining the joint minimum on each closed time box is necessary for this numerical margin.

The two original initial half-chords differ by more than $.89648629622149$. Each half-chord is at most $1.493223$ and its change is bounded by $1.493223(e^{36\cdot10^{-6}}-1)$. The endpoints exchange the two axes. As the initially shorter half-chord approaches the new long value, its gain exceeds $.300146D_0$ on an entire interval of attained half-chord values of width $5\cdot10^{-7}$. Every value gives a two-label displacement bound after any Euclidean registration. The square of one such half-chord is a regular value of squared radius on the initial sphere. At the attaining time the two axial mirrors make it a critical value. Any congruence preserves the unique center of inversion and therefore these critical values. This gives positive registered Hausdorff distance at that same time. [Endpoint data and simultaneous displacement argument](./R940-the-entire-axis-exchange-preserves-both-macro-witnesses-with-a-larger-intermediate-position-window.md).

[Corrected integration and root enclosure source 70dee902](https://github.com/Rogerhu12/math-research-public/blob/70dee902042e9181c0342b9d79ab727ecf35ebe7/topics/visible-flex-new-mechanism/scripts/r940_certify_the_linearized_axis_factors_and_the_full_nonlinear_mirror_calibration_on_the_quartic_motion.py) and [native run 49394491250, job 152027279542](https://github.com/Rogerhu12/math-research-public/actions/runs/49394491250/job/152027279542). Its archive 16808264947 has SHA-256 1fd5a2f59aa25a57d5b34ca8e7125d532c3097cd8fac6551f69524850e01af1f. The earlier trial without the separate integral enclosure for angle-dependent coefficient radii is superseded by this run.

The physical interpolation $D_{s\alpha(t)}F_t$ for $0\le s\le1$ also retains the strict diameter, reach and simultaneous displacement bounds above. For the initial diameter the squared norm $\sum_i e^{2s\alpha_i(0)}F_{0,i}^2$ is convex in $s$, so its maximum is bounded by the larger endpoint envelope. The tube factor is $\exp(s\min_{i,j}(2\alpha_i-\alpha_j))$, again bounded below by the two endpoints. All axial half-chord payments decrease when the logarithms are scaled toward zero. Thus one can continue physical shape and material coordinates along this path while retaining a positive geometry budget. The three prescribed lengths hold on the fully calibrated endpoint $s=1$.

The [endpoint exchange test](./R940-a-continuous-symmetric-shape-path-forces-an-exact-exchange-isometry-of-its-endpoint-metric.md) shows that retaining these particular three-mirror endpoints imposes a positive refinement floor even if the intermediate physical images are changed. The initial curvatures of the two exchanged axes differ by more than $7.39$, so opening the initial and final shapes is necessary for this endpoint mechanism.
