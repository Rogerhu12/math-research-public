# R407. The complete mixed curvature of the frozen finite negative body is attained by a genuine positive cap

Use the frozen seven-angle waist, $H=.32$, $\lambda=.15$, and $c=2/3-.0000993993685275221$ of the [negative-geometry certificate](../notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md). Take $p=0$ on the negative meridian, with the sphere-ended positive metric of [R395](R395-spherical-pole-positive-cap-with-complete-finite-budget.md). Let $B_*(\theta)$ be the outward physical mixed second-form entry that this entire negative surface produces at its root radius $a_*$. Normalize its even $\pi$-periodic primitive by $Q_*(0)=0$ and $Q_*'=-a_*^2 B_*$. Then
$$
 \|Q_*'\|_\infty<.235228,\qquad
 -1.201689<Q_*''<1.110940\quad\text{a.e.},\qquad
 \operatorname{osc}Q_*<.216149.                                  \tag{1}
$$

The fixed positive metric admits a genuine $C^{1,1}$ limiting isometric cap through the regular pole, smooth in the strictly positive interior, whose complete physical mixed trace is exactly $B_*$. The positive second form has uniform operator bound $7.33$ in the interior. Its entire circular row $C[Q_*]$ is uniquely determined as an $L^\infty$ weak-* root trace. The remaining seam condition is $C[Q_*]=C_*$ in the same positive orientation, where $C_*$ comes from the actual frozen negative surface. A joined $C^2$ embedded surface requires this additional equality.

## Continuous negative calculation

The negative continuation theorem gives the true field on this complete band. Apply [R400](R400-full-negative-residual-control-and-true-root-traces.md) to the piecewise dyadic full-angle field with 8184 positive raw Fourier modes, physical frequencies $2k$ and degree eight in each normalized time slab. The partition has 12288 equal intervals in $[0,\pi/2]$. The scalar input uses the [integer waist](../notes/2026-12-05-a95a6ced-frozen-waist-integer-fourier.md) including its complete derivative tails and the outward degree-twelve analytic meridian Taylor coefficients. The initial material-jet errors were bounded by
$$
 (6.704\,10^{-14},\quad1.790\,10^{-9},\quad4.984\,10^{-5}).
$$

The [full error proof](../notes/2026-12-05-a95a6ced-negative-jet-verification.md) gives the angular Bernstein enclosure on 131072 nodes for the first eight time powers and the positive angular-jet convolution for every remaining power. It pays the four radial remainder terms, the infinite clock, the numerical time-step error, the principal rotations and both components of each packed FFT. In particular each separated time derivative pays the companion field's $(j+1)$-st coefficient divided by the step size. The two low raw field derivatives pay the spatial leakage of the companion through a closed Parseval bound. The resulting physical residuals and both material derivatives apply at every angle and time of each slab.

Integrate R400's three transformed inequalities and its two unscaled late-$v$ inequalities by the first-exit boxes of that proof. Each restart pays its true dyadic mismatch. The eight independent intervals have identical scalar input digests and their time indices cover the required range exactly once. One join between independently generated trajectories had an additional material-jet jump bound $1.784\,10^{-8}$. It enters the comparison before the next interval. At the other six joins the endpoint fields agreed. After the final transition to the actual dyadic rim, the three $u$-jet errors and the two $v$-jet errors were bounded by
$$
 (8.964\,10^{-10},\ .0000128320,\ 3.548061,\ .00000244681,\ .452754).
$$
The physical quotient estimates of R400 give
$$
 \|B_*-\bar B\|_\infty<3.738\,10^{-7},\qquad
 \|(B_*-\bar B)_\theta\|_\infty<.069042 .
$$
Here $\bar B=\bar u/\bar v$ is evaluated in the true angle, with the root derivatives interpreted weakly where necessary. The final kernel encloses its denominator between sampled nodes, the second quotient derivative mesh correction and the complete clock error. It gives $\|\bar B\|_\infty<.177799$ and the continuous interval $[-.770671,.839264]$ for its material derivative. For the oscillation it encloses every nodal prefix of the primitive and every angle between nodes by the full Lipschitz rectangle cost. The reflected negative solution gives the even $\pi$-periodic true primitive. The quotient estimates, $a_*^2<1.323$ and the outward enclosure give (1).

## Attainment on positive disks

The second physical mixed chart of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) asks for $\|Q'\|_\infty\le.25$, $-2\le Q''\le1.15$, and $\operatorname{osc}Q\le.230$. Inequalities (1) lie strictly inside all three bounds. The primitive $Q_*$ is $C^{1,1}$. Convolve it with smooth nonnegative symmetric periodic approximate identities. The resulting $Q_j$ preserve all three bounds and the two reflections and converge uniformly with their first derivatives. Choose cuts $\epsilon_j\downarrow0$ in the uniform R399 range. The genuine positive disks satisfy
$$
 B_j^{\rm out}(\epsilon_j,\theta)=-Q_j'(\theta)/a_{\epsilon_j}^2
         \longrightarrow -Q_*'(\theta)/a_*^2=B_*(\theta)
 \quad\text{uniformly over the entire rim}.
$$
Uniform second-form bounds, regular pole normalization and strict-interior elliptic compactness give the stated cap. The primitive maximum principle and radial pairing estimates in R399 give interior uniqueness up to rigid motion and the unique circular root trace. This proof uses the physical mixed boundary condition. The high directional row prescribed in R393 is an independent boundary choice and has not been imposed on these disks.

## Reproduction and separate comparison

The eight continuous intervals came from [run 47465433312](https://github.com/Rogerhu12/math-research-public/actions/runs/47465433312), workflow revision 36e3727874db61bd7907c9b005091aedf724d38b. The corrected aggregate used [run 47467786293, job 145508780048](https://github.com/Rogerhu12/math-research-public/actions/runs/47467786293/job/145508780048) at revision 26879f4796408367686a9cf5f540349f81f4729a. The aggregate shipped with the earlier interval jobs omits the separate companion ledger. Use the corrected aggregate. For full reproduction the first revision generates the scalar input and all eight sets of continuous bounds. The second consumes them unchanged; the transient artifact transfer can equivalently be made between local directories with the same filenames.

The independent [48-harmonic endpoint calculation](../notes/2026-12-05-a95a6ced-negative-rim-48-comparison.md) on this identical negative field gives $\|\delta Q'\|_\infty<.001888$, $\operatorname{osc}\delta Q<.000031732$, and $-.384642<\delta Q''<.336980$ with this first comparator. The donor's positive-orientation circular curvature at the two material axes is respectively in $[.5925064,.5925082]$ and $[.8054643,.8054676]$. The R405 neighborhood further asks for $\|\delta Q''\|_\infty\le.32$; the first comparator leaves this threshold open.

## The true positive circular row lies in the R405 band

The same negative input also satisfies all the hypotheses of [R405](R405-a-full-boundary-primitive-neighborhood-with-a-weak-curvature-band-at-the-true-root.md). In the notation of that result and for its exact 48-harmonic reference $Q_{48}$,
$$
 \operatorname{osc}(Q_*-Q_{48})<.000030210,\qquad
 \|(Q_*-Q_{48})'\|_\infty<.00188730,\qquad
 -.308898<(Q_*-Q_{48})''<.261236\quad\text{a.e.}                 \tag{2}
$$
Thus for the explicit R405 comparison function $P_0(\theta)$ the **entire genuine weak circular root trace** satisfies
$$
 P_0(\theta)-.085\le a_* C[Q_*](\theta)\le P_0(\theta)+.085
 \quad\text{for almost every material angle }\theta.              \tag{3}
$$
The bounds in (2) strictly meet $.00004,.0022,.32$. The limiting disk in (3) uses the actual complete mixed entry of the same negative body; the 48 coefficients define only the center of this positive boundary neighborhood.

For the refinement use the [physical-weight comparison](../notes/2026-12-05-a95a6ced-negative-jet-physical-weight.md) on the same eight input intervals above. If $\omega=-v$, then $\omega^j$ times the $j$th derivative error cancels exactly the leading differentiated transport term on each true R400 characteristic. The weight is the same on both rows at each material point, preserving the dissipative singular matrix. The supplement proves both weighted inequalities, the two unscaled late-$v$ comparisons, and their switch/jump rules including the actual cross-runner difference. From the FFT anchors at both ends of each interval and the interior drift of the dyadic field, the true weight on every cell is $>.69547489$, and on the final cell it is $>1.24047084$. The independent componentwise five-jet bounds become
$$
 (8.964\,10^{-10},\ .000004576,\ .426790,\ .0000008807,\ .077293).
$$
The complete quotient cost is now $\|B_*-\bar B\|_\infty<1.350\,10^{-7}$ and $\|(B_*-\bar B)_\theta\|_\infty<.011790$. In particular the frozen true boundary itself satisfies the stronger slopes $-1.125944<Q_*''<1.035196$ a.e. Apply the independent same-material-angle 48-harmonic kernel, its between-node bounds, and the cumulative primitive quadrature from the [endpoint proof](../notes/2026-12-05-a95a6ced-negative-rim-48-comparison.md) to obtain (2). The positive-orientation negative circular curvatures at the axes are correspondingly enclosed in $[.59250695,.59250758]$ and $[.80546540,.80546656]$.

The [weighted aggregate run 47469383313, job 145513994164](https://github.com/Rogerhu12/math-research-public/actions/runs/47469383313/job/145513994164) used workflow revision dd5bb3599b8875e4ead62cf33b5d3de23ba4d84f. The physical-weight code is [negative-jet-weighted.py](../notes/2026-12-05-a95a6ced-negative-jet-weighted.py). The new scalar comparison and independent endpoint calculation reuse the original interval data identified below. Equation (3) is a weak full-function enclosure. Equality to the true donor circular row remains unproved.

## A true-projection input for the positive circular moments

Use the [exact 384-harmonic input](../notes/2026-12-05-a95a6ced-exact-384-mixed-cap-input.json), with its indicated dyadic denominator. Let $B_m(\theta)=\sum_{j=1}^m b_{2j}\sin(2j\theta)$ from the first $m$ entries, and define $Q_m'=-a_*^2B_m$. These are exact finite trial primitives for the positive cap. On the real negative surface the **complete** primitive distances obey
$$
\begin{array}{c|cccc}
m&128&192&256&384\\ \hline
\operatorname{osc}(Q_*-Q_m)
 &<7.618532\,10^{-7}&<1.785069\,10^{-7}
 &<7.722884\,10^{-8}&<1.823609\,10^{-8}.
\end{array}                                                     \tag{4}
$$
The 384 input also satisfies $\|(Q_*-Q_{384})'\|_\infty<.000012750$ and $\|(Q_*-Q_{384})''\|_\infty<.020582$ from the same weighted endpoint comparison. It follows from the stronger genuine slopes above that $Q_{384}$ lies in the second R399 box. By [R408](R408-lipschitz-transfer-of-the-complete-weak-circular-row.md), setting $g=C[Q_*]-C[Q_{384}]$ gives
$$
 |\langle g\rangle|<.00005865,\qquad
 |\langle g\cos(2\theta)\rangle|<.00011120,\qquad
 \|(-\partial_\theta^2)^{-1}(g-\langle g\rangle)\|_\infty<.00011634.
$$
This compares outputs of two genuine positive boundary problems on the *same* metric. The matching target on the negative side is still $C_*$.

For the proof of (4), apply the [conservative Codazzi identity and period estimate](../notes/2026-12-05-a95a6ced-negative-rim-codazzi-primitive.md) to the entire original negative time grid. The starting true and dyadic mixed rows are identically zero. The radial flux contains $a s_t(Kv+u^2/v)$ and the late factor $s_t/n$ is bounded at the root. Thus the original scaled zeroth error $<8.964\,10^{-10}$ suffices for its integral. The full cost for the true primitive on the final dyadic field was $<1.682994\,10^{-9}$, including $1.623775\,10^{-9}$ for the radial flux, $5.839953\,10^{-11}$ for the integrated continuous residual, and $8.193800\,10^{-13}$ for the dyadic jumps. Combine with the complete trig/angle/mesh/trapezoid comparison of each exact finite input. The [conservation program](../notes/2026-12-05-a95a6ced-negative-rim-codazzi-primitive.py) returned the four costs in (4) on the native executor. The input artifact of the weighted job was identified by SHA-256 eb500e6951f345196700c5983a8e64543a57a68e003555148a9dfd94f18ea6ce. Its exact positive parameters are in the small linked JSON; their [generation program](../notes/2026-12-05-a95a6ced-physical-rim-dyadic-trials.py) and full continuous comparison are independent of any accuracy hypothesis on the floating Fourier interpolation used to choose them.

The SHA-256 manifest identifies the scalar input, the eight complete arrays of interval estimates, and the final dyadic rim consumed by the corrected calculation.

```text
16be6e6de1cab00c5ffa3fd8a7b751203d20a66a0d449655153981de41bb0887  input.bin
6de15c2e2b66621dd801a7ebad546dd63fa24c45a1ef627aa4b499c2ed57b1b2  part-0.npz
2da1447a695131333357cd1dc29f21dbcdb586efcc04006aa990e615c719ccd2  part-1.npz
5770c8691fdfae1eaf547329f2e4860adfecd83c7936a5f29fa4c09b751a12ee  part-2.npz
d7b916d396c568b4bb5930b966243ddf2ef1a4e2f263a0d27173b984328b0d8c  part-3.npz
a64347809ff9fa9cfd844eaa2472a9273f9d76c8c668b821263d11194648d149  part-4.npz
a9e30f216af7c0195a8d6a14783948d2cf32ffec6166f6a2cb2a784c2f20d82d  part-5.npz
f8803a0a07bf71874edda180a7cf40bc2c5a438481a8daf66272535432a77903  part-6.npz
41c18660789e4f357c74520989fd34d0d7999378525fb39fc1af5ec5f1e56cad  part-7.npz
3369677831517a6198f641d8a94821e3070d085e9cd56d88dda7f0604f16687d  part-7.npz.rim.npz
```
