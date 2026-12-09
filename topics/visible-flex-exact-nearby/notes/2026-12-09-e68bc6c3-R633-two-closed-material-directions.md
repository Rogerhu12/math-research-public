# Two closed C² material directions in the original Gauss, gauge and phase rows

At the [R607 rotation lock](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), let the columns of $V$ be the exact C² directions numbered 1 and 3 from [R602](../results/R602-exact-c2-reconstruction-of-the-eight-material-test-waves.md). Use the original degree-six meridians of the same indices as the two unnormalized tests $Q$. All 355 cosine orders, every radial element and both physical outer cuts enter. Write $A$ for the [meridional system with the original compact control and phase](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md). The input $Vb$ has zero metric, auxiliary and pulse coordinates. The operator on general inputs retains those three columns. Define $Tz=(A z)(Q)$, with zero scalar test coordinates. Then $K=TV$ has least singular value **greater than $9.99695\,10^{-6}$** in these unnormalized two-dimensional Euclidean coordinates. The corresponding two rows of the physical raw differential have least singular value **greater than $9.98940\,10^{-6}$**.

| Row, column | Center | Radius, type-fixed | Radius, raw |
|---|---:|---:|---:|
| 1,1 | $1.059548609304\,10^{-5}$ | $5.916597\,10^{-7}$ | $5.990380\,10^{-7}$ |
| 1,3 | $1.107295\,10^{-14}$ | $5.778612\,10^{-7}$ | $5.851059\,10^{-7}$ |
| 3,1 | $1.107559\,10^{-14}$ | $5.778626\,10^{-7}$ | $5.850366\,10^{-7}$ |
| 3,3 | $5.914286312540\,10^{-5}$ | $5.649539\,10^{-7}$ | $5.720137\,10^{-7}$ |

The polar centering difference is precisely zero on both columns. Their original amplitude-gauge values are $-1.72260261177550\,10^{-11}$ and $+2.24521982557845\,10^{-12}$, within $4\,10^{-26}$ of the displayed values. The scalar phase in cycles, including both roots and the four real-label arcs, has centers $-9.298520\,10^{-9}$ and $-2.170632\,10^{-9}$, with respective radii .035491 and .034298. The phase uncertainty of this observation permits zero on both columns.

## The closed directions and reference form

Regenerate just the R602 endpoint-jet choices from the 4120 × 355 × 8 dyadic values and the original eight complete five-bubble arrays. Both full C-order target digests must agree with the [defining receipt](2026-12-08-e68bc6c3-R602-c2-meridian-frames-receipt.json), with prefixes 13ceb2ea960d and 018bec8353e1. The derivative of each exact added Hermite polynomial has degree four in the local unit coordinate. Its Legendre coefficient of order $m\ge1$, divided by two, is the increment of shape $m+1$. The increment in shape six is zero. This constructs the seven coordinates of the correction $d_j=V_j-q_j$ as intervals around exact rationals. The outer values and the first two time jets of $V_j$ are identically zero, including every angular derivative of the traces. Extension by zero over both regular disks therefore incurs exactly zero polar action on these columns at the fixed metric. All interior node values remain equal to the original trace.

Evaluate the signed reference form $B_b(q_i,q_j)+B_b(q_i,d_j)$ directly on the four complete original cubics $D,S,G,V_0$. Its body is the negative of

$
D r_\tau s_\tau+S(r_\tau s_\theta+r_\theta s_\tau)+G r_\theta s_\theta+V_0rs.
$

Each material/front intersection uses its exact dyadic endpoints. The positive twelve-point Gauss formula integrates degrees at most fifteen. All 2048 angular grid nodes act on a trigonometric polynomial of degree at most $708+354+354=1416$ in $X=3\theta$; its constant integral is exact before rounding. The [native cubic evaluator](r508_physical_material_integral/r623_native_reference_material_defects.py) uses a fixed butterfly order and rigorously isolated Gauss nodes. The scalar products use three slots with a bound $3\,10^{-11}$ times their native amplitude and both interval-wide component norms. This covers the two binary64 syntheses, standard finite reductions and extended radial accumulations. The original Fourier coefficient model radii act on the joint product of the two fields in the 355-mode span. The true $(q_i,q_j)$ field comparison uses the three signed [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md) uncertainties plus the additional [R608](../results/R608-the-complete-355-mode-meridional-inverse-at-the-explicit-rotation-lock.md) signed prices. They total $5.8989046,5.7617856,5.6333960$ in units of $10^{-7}$. The actual-minus-reference coefficients on $(q_i,d_j)$ use the elementwise six-jet changes and complete components of the Hermite increments. The subtracted cap comparison on the original traces costs at most twice .226 and .144, respectively, times their two full $H^{1/2}$ norms. The largest charge is $2.151\,10^{-22}$.

For fixed metric the [raw/type identity](2026-12-09-e68bc6c3-R628-actual-raw-to-type-linear-response.md) reduces to the physical raw datum acting on $\chi (V_j)_\theta(q_i)_\theta/(w^2 C)$, up to its common orientation. This test vanishes at both exterior cuts. Use the smaller of the positive local direct price and $1.220\,10^{-15}$ times its full material $H^1$ norm. For the latter, on the support of $\chi$ the true estimates give $|1/C|<1/.242$, $|(1/C)_\theta|<1/(.005\cdot.242)$, and $C_\tau=M_\theta+u(X-C)-Kp$. Evaluate the $V_j$ terms with their own finite Legendre/Fourier ranges. Evaluate $q_{i,\theta},q_{i,\tau\theta},q_{i,\theta\theta}$ with their exact Legendre mass. The resulting four additional prices are less than $(7.378277,7.244660;7.173968,7.059799)10^{-9}$. Both gauges and both polar maps agree for this fixed-metric comparison.

For the amplitude gauge sum $(1-b^2)\sum_{j=1}^{354}j b^{j-1}q_{i,j}(\tau_{2032})$ with the original exact traces; both the literal binary64 .43 and $43/100$ are enclosed. For the phase use the [full physical P6 phase functional](r508_physical_material_integral/r623_material_probe_phase.py). Contract each signed row with the actual seven shape coordinates, add each arithmetic rectangle and all three refined, continuous four-arc model terms. No other normalization of $q_1,q_3$ enters.

## Coordinates for the two actual right-hand sides

If $a,d$ are lower bounds on the two diagonals and $b,c$ upper bounds on the absolute off-diagonals, the symmetric part is bounded from below by the smaller eigenvalue of the two by two matrix with diagonal $a,d$ and off-diagonal $-(b+c)/2$. This yields both singular-value figures above without assuming the two directed measurements agree. For $|K\alpha|\le(f_1,f_3)$ componentwise, use the positive inverse comparison

$
 |\alpha_1|\le {d f_1+b f_3\over ad-bc},\qquad
 |\alpha_3|\le {c f_1+a f_3\over ad-bc}.
$

Indeed the inequalities $a|\alpha_1|-b|\alpha_3|\le f_1$, $-c|\alpha_1|+d|\alpha_3|\le f_3$ have a comparison matrix with nonnegative inverse. Thus every augmented material direction $z$ decomposes uniquely as $V\alpha+z_c$, with $Tz_c=0$, $\alpha=K^{-1}Tz$. The correction $z_c$ retains the full material field, both physical parameters and the original compact control. In the remaining equations the two measured gauge and phase entries of $V\alpha$ must be returned with their signs.

For the [original unaugmented Gauss source](2026-12-08-e68bc6c3-R607-two-complete-material-wave-sources.md), $(f_1,f_3)=(2.086742,2.039984)10^{-17}$. For the full [R633](../results/R633-the-two-physical-waves-after-the-full-meridian-and-phase-elimination.md) source, eliminate the two high coefficients from the material row as $f_L-F_H y$. Use the four [actual high-to-material observations](2026-12-09-e68bc6c3-R633-two-signed-meridian-tests-and-the-darboux-frequency-bands.md) and the actual Euclidean $|y|<6.48860\,10^{-11}$; this gives $f_1<1.671559\,10^{-14}$, $f_3<1.442639\,10^{-14}$. These upper bounds apply to the low component in the original two-wave decomposition.

| Material direction | $\lvert\alpha_1\rvert$ | $\lvert\alpha_3\rvert$ | Real eight-jet maximum of just $V\alpha$ |
|---|---:|---:|---:|
| Original R628 linear response | $2.10727\,10^{-12}$ | $3.69040\,10^{-13}$ | $1.861\,10^{-7}$ |
| Material component of the complete R633 linear response | $1.68612\,10^{-9}$ | $2.62911\,10^{-10}$ | .000146678 |

These estimates are in the splitting defined by the two actual weak rows. They leave the $H^1$ energy and strong jets of $z_c$ to be measured independently. The two additional R633 wave components also enter the nonlinear Gauss equation.

## A radius for the pure two-variable Taylor expansion

For fixed metric, set $s=\alpha_1V_1+\alpha_3V_3$ and $t=|\alpha_1|+|\alpha_3|$. The R602 real bounds on each direction give height below .429, orthonormal radial derivative below 64.395, angular derivative below 153.451, and the three unit Hessians below 56688,42826,76405 on this same geometry. The metric factors in the R602 margins include the R607 log perturbation and retain $|u|<1.002$. On a complex line of coefficients of radius $r=.00065$ in any such unit direction, the change in $W=2v-|\nabla v|^2$ is at most

$
 2r(.429+1.54\cdot64.395+.72\cdot153.451)
        +r^2(64.395^2+153.451^2)<.284808.
$

Use the [full physical rectangle](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md), $W_A>.612$, $|X|<8.217, |M|<1.476, |C|<12.252$, $w^2<4.01, w^2|K|<14.65$. The constant, linear and quadratic coefficients in $w^2 F$ have absolute bounds 15.512, 5815780, 24723310520. Consequently the holomorphic positive-density function $w^2F W^{-3/2}$ has modulus below 76100 on that circle. Since $\int |q_i|\le\sqrt{11.97}\,8.039$, the total paired Taylor remainder after degree three is bounded by $1.20\,10^{19}t^4/(1-t/r)$, for $0\le t<r$. This is below $4.513\,10^{-28}$ on the two R628 coefficients in the table, and $1.733\,10^{-16}$ on the two indicated R633 coefficients. Changes of the metric, other field directions and the nonlinear phase equation have separate Taylor contributions. This expansion does not assert a zero of the full nonlinear system.

## Reproducible data

[Consumer](r508_physical_material_integral/r633_c2_meridian_rows.py), initial 8b7d91fd and endpoint-radius broadcasting correction 9d40583b. The first invocation stopped on its first element while packing an exact zero radius. The two input jet digests had already matched. Only that failed job was retried. Run 48329414754, job 148397066034, performed the actual pull at 14:58:40.252098988 UTC, HEAD d8873900398213e5a01af381a9d00db0f6bd2edd. Both full rule blobs were unchanged. Artifact 16298696818 ZIP SHA256 393956312a53c2d45b87df8c1b078323cef44a267ac4a392bd6474e900a34e49, member c2-meridian-signed-linear-data.npz SHA256 f8e72853f5335e2410e90aacab8a0c8825e9693e60b61bdca08f2a37bdc79694. Its JSON includes the complete four-arc input hashes, the native arithmetic and Hermite prices, the two raw/type prices, both trace charges and all scalar border observations.
