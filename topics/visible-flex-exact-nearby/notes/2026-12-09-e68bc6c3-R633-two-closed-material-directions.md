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

Each material/front intersection uses its exact dyadic endpoints. The positive twelve-point Gauss formula integrates degrees at most fifteen. All 2048 angular grid nodes act on a trigonometric polynomial of degree at most $708+354+354=1416$ in $X=3\theta$; its constant integral is exact before rounding. The [native cubic evaluator](r508_physical_material_integral/r623_native_reference_material_defects.py) uses a fixed butterfly order and rigorously isolated Gauss nodes. The scalar products use three slots with a bound $3\,10^{-11}$ times their native amplitude and both interval-wide component norms. This covers the two binary64 syntheses, standard finite reductions and extended radial accumulations. The original Fourier coefficient model radii act on the joint product of the two fields in the 355-mode span. The true $(q_i,q_j)$ field comparison uses the three signed [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md) uncertainties plus the additional [R608](../results/R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) signed prices. They total $5.8989046,5.7617856,5.6333960$ in units of $10^{-7}$. The actual-minus-reference coefficients on $(q_i,d_j)$ use the elementwise six-jet changes and complete components of the Hermite increments. The subtracted cap comparison on the original traces costs at most twice .226 and .144, respectively, times their two full $H^{1/2}$ norms. The largest charge is $2.151\,10^{-22}$.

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


## The measured quadratic and cubic terms on the whole closed annulus

Fix the R607 metric and both physical parameters at their selected values. Take the raw positive Gauss density \(w^2F W^{-3/2}\), perturb its scalar argument by \(s=aV_1+bV_3\), and pair it against each original, unnormalized \(P_6\) field \(q_i\) using \(d\tau\,d\theta/(2\pi)\). Both smoothed directions have zero value, first derivatives and second derivatives at the two original cuts. The corresponding fixed-metric Dirichlet cap fields are unchanged along this two-parameter plane. Each entry below is a Taylor coefficient multiplying the indicated monomial, with its full mixed multiplicity already included.

| Test and coefficient | Signed center | Radius |
|---|---:|---:|
| \(q_1,a^2\) | .571107 | 157.748610 |
| \(q_1,ab\) | −7.845429 | 193.014230 |
| \(q_1,b^2\) | −1.223083 | 111.637693 |
| \(q_1,a^3\) | −332.963319 | 1192.560803 |
| \(q_1,a^2 b\) | 107.414445 | 2598.143221 |
| \(q_1,ab^2\) | −255.061982 | 2291.640518 |
| \(q_1,b^3\) | 17.487699 | 858.301272 |
| \(q_3,a^2\) | −3.923224 | 138.288465 |
| \(q_3,ab\) | −2.445211 | 203.795743 |
| \(q_3,b^2\) | −3.140176 | 143.321613 |
| \(q_3,a^3\) | 35.783316 | 1082.976871 |
| \(q_3,a^2 b\) | −255.132217 | 2584.595776 |
| \(q_3,ab^2\) | 52.696341 | 2590.593045 |
| \(q_3,b^3\) | −275.608544 | 1072.562256 |

All fourteen intervals contain zero. The unrounded measurements imply componentwise
\[
 |N_2(a,b)|\le (158.320,146.462)(|a|+|b|)^2,\qquad
 |N_3(a,b)|\le (1525.525,1348.171)(|a|+|b|)^3 .
\]
For the second inequality the two interior coefficients have binomial weight three. Applying the actual rectangular bounds for \(a,b\) directly to the unrounded coefficients gives the following upper bounds.

| Measured source and test | Quadratic | Cubic | All orders from four |
|---|---:|---:|---:|
| Original R628, \(q_1\) | \(8.74606\,10^{-22}\) | \(1.94839\,10^{-32}\) | \(4.513\,10^{-28}\) |
| Original R628, \(q_3\) | \(8.11838\,10^{-22}\) | \(1.59489\,10^{-32}\) | \(4.513\,10^{-28}\) |
| R633 material component, \(q_1\) | \(5.46946\,10^{-16}\) | \(9.64784\,10^{-24}\) | \(1.733\,10^{-16}\) |
| R633 material component, \(q_3\) | \(5.05859\,10^{-16}\) | \(7.81809\,10^{-24}\) | \(1.733\,10^{-16}\) |

These bounds apply to \(V_1a+V_3b\) inside each response from the preceding table. A nonlinear equation for that response also contains \(z_c\), the mixed terms involving \(z_c\), the original metric and phase controls, and, for R633, the two high fields. Their contribution requires separate control.

### Physical polynomial and integration

Write \(T=s-\langle\nabla v_A,\nabla s\rangle\), \(U=|\nabla s|^2\), \(D_s=\nabla^2s\), \(f_1=C(D_A):D_s-2KT\), \(f_2=\det D_s+KU\), where \(C(D_A)\) is the physical cofactor already used in the first variation. On this fixed metric \(W(v_A+s)=W_A+2T-U\) and \(F(v_A+s)=F_A+f_1+f_2\). Put \(J=W_A^{-3/2}\), \(S=J/W_A\), \(D=S/W_A\), \(E=D/W_A\). Multiplication of these two expansions gives, before pairing,
\[
 \begin{split}
 N_2/w^2&=Jf_2-3S f_1 T+
 F_A(3S U/2+15D T^2/2),\\
 N_3/w^2&=-3S f_2T+f_1(3S U/2+15D T^2/2)
 -F_A(15D TU/2+35E T^3/2).
 \end{split}
\]
In the material conformal chart the three components of \(D_s\) are \(w^{-2}(s_{\tau\tau}-u s_\tau,s_{\tau\theta}-u s_\theta,s_{\theta\theta}+u s_\tau)\). The test \(q_i\) uses its original two endpoints and five bubble coefficients. \(V_i\) uses the prescribed Cauchy jets of R602 on those same parent elements. Expanding the displayed bilinear products as polynomials in both \(a,b\) includes the cross factors before angular integration.

Each component of a direction is a polynomial of degree at most six in time on its parent element. At fixed values of the physical coefficient symbols, each integrand has time degree at most twenty-four including its test. On each subdivision at the original field and metric knots the physical coefficients have a common interval for all times. With their centers the 25-point Gauss sum is exact. To see the variable-coefficient charge, at an arbitrary time \(t\) keep the actual coefficient vector there fixed while interpolating the direction polynomial through all Gauss nodes. Every nodal error is enclosed by the interval evaluated with the common rectangle; the integral of the absolute cardinal polynomial on \([0,1]\) is at most \(\sqrt{w_j}\) by Cauchy–Schwarz and exactness for its square. The consumer uses this larger factor on every nodal coefficient uncertainty. It uses the Gauss weights on the signed center. The Gauss nodes are isolated by rational brackets and the evaluation includes the floating-point, Legendre reconstruction, Hermite and angular synthesis surcharges. This avoids differentiating the true coefficient boxes in time.

The angular grid has 8192 points in \(X=3\theta\). Each product with \(q_i\) is even in \(X\), so the two endpoints of the 4097-node half grid have half weight. The entire true mean is enclosed using the original width .015 in \(X\) and the coefficient bound times \(2/(\exp(8192\cdot .015)-1)\). The true physical coefficient boxes include the R607 changes in the scalar, held pulse, metric and curvature relative to the original signed Hermite field. The negative-band true roots lie inside this annular integration. The basis of each test remains physical through both turns. In 2121 elements the signed calculation used 7373 physical time intervals, with no unsigned fallback inside these intervals. The other 1998 elements retain the full coefficientwise absolute integral from their exact element basis and R607 box.

### The two full material Riesz covectors

The same physical \(P_6\) fields define the covectors \(u\mapsto(q_i,u)_{H^1}\) using the flat material norm in R606. The Riesz loads have both signed endpoint shapes and all five interior shapes at every mode. The full field Gram matrix, in order \(1,3\), has diagonal entries \(64.62291186114655\pm2.675\,10^{-9}\) and \(61.39305524950136\pm2.541\,10^{-9}\), and off-diagonal \(-5.585914324582497\pm2.788\,10^{-10}\).

For \(z\) zero at both endpoints with \(z' \perp P_5\), the radial derivative of the trial has zero pairing with \(z'\). Integrating its value and angular mass against \(z\) once leaves two signed Legendre terms in the pairing with \(z'\). On a cell of width \(h\), with physical Legendre coefficients \(q_k\) in angular mode \(j\), their coefficients are
\[
 -m_j(1+9j^2)\frac{h q_5}{22},\qquad
 -m_j(1+9j^2)\frac{h q_6}{26}
\]
at \(P_6,P_7\). Removing the mass factor before taking the modal inner product gives denominators 13 and 15 in the corresponding Legendre squared norms. The resulting full Gram in the derivative dual is
\[
 \begin{pmatrix}
 4.752385816071934\,10^{-14} & 3.1983705861263492\,10^{-15}\\
 3.1983705861263492\,10^{-15} & 3.760163890339671\,10^{-14}
 \end{pmatrix},
\]
with respective radii \(1.966\,10^{-24},2.294\,10^{-25},1.556\,10^{-24}\). The two-dimensional eigenvalue formula gives \(\lambda_{\min}(G)>57.19330967\) and \(\lambda_{\max}(G^{-1/2}Z G^{-1/2})<8.473978\,10^{-16}\). The original material projection and these two radial coefficients are retained in each packet for testing the full complementary operator.

[Interval kernel](r508_physical_material_integral/r633_c2_gauss_taylor.cpp) · [Physical integration and Riesz loads](r508_physical_material_integral/r633_c2_gauss_taylor.py). The three commits are 4fb009ab340ba122ac30cfdfa44e201df46cd3cd, c0027e467c958352c708f7541a4271232b5c552a and d3e2c5c7a9afefaf4e068eb79b9da26163bdf415. Run 48338167897, preparation 148424878831, join 148431122060, combined artifact 16303221268, ZIP d7982c25c488e4283c2c8ab88c6cd6bbc9902433b572e01452b5b23ef97b85b7, member physical-two-variable-gauss.npz b58a959d7eb4be58376f2789a77c9d71f10157c6d50040a926582a4646ab5b56. The combined JSON gives all 24 member and reconstructed direction hashes. Preparation artifact 16302186496, ZIP 00b58d83ddecd63ad712130cb4b470ba22b110c8c273bc21ac5eb36ecd15e8de, contains the signed Riesz packet manifest and both Gram intervals. The individual prepared artifacts contain the actual covectors.

The table records the actual pull for each of the 26 jobs. Each row checked the root README b9484a599d60e395cafa7258690df32bca330fc2 and problem README 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 against its own checkout. All times are UTC, December 9.

| Job | GitHub job | Time | HEAD |
|---|---:|---|---|
| prepare | 148424878831 | 15:35:17.075638 | d3e2c5c7a9afefaf4e068eb79b9da26163bdf415 |
| 0 | 148426714999 | 15:37:40.372949 | c6c8e45cca31f43eb5e8812bb7c8dc83ca88da4f |
| 1 | 148426714971 | 15:37:48.895034 | 93153412c1b314b1a0a83380660d7c558067d3b0 |
| 2 | 148426715029 | 15:37:46.771771 | 074316e0fa55adef59d1a804340feeb7311b5268 |
| 3 | 148426715066 | 15:37:45.686346 | 074316e0fa55adef59d1a804340feeb7311b5268 |
| 4 | 148426714953 | 15:37:41.190553 | c6c8e45cca31f43eb5e8812bb7c8dc83ca88da4f |
| 5 | 148426714810 | 15:37:47.374806 | 074316e0fa55adef59d1a804340feeb7311b5268 |
| 6 | 148426714912 | 15:38:12.752720 | cd11be73823b13ebf60dadc227dc745b6b506664 |
| 7 | 148426715074 | 15:38:12.594514 | cd11be73823b13ebf60dadc227dc745b6b506664 |
| 8 | 148426715060 | 15:38:15.156162 | cd11be73823b13ebf60dadc227dc745b6b506664 |
| 9 | 148426714989 | 15:38:24.979948 | cd11be73823b13ebf60dadc227dc745b6b506664 |
| 10 | 148426714939 | 15:38:26.987213 | cd11be73823b13ebf60dadc227dc745b6b506664 |
| 11 | 148426715318 | 15:38:35.646441 | 1177ce1093f037c2343941bd5bd9042c2da6f8ab |
| 12 | 148426715089 | 15:39:05.887249 | a82e4153e813c3610822540414a5c4043a0221f6 |
| 13 | 148426715079 | 15:39:11.022835 | 1ac00cd86eeef4ad1858a914cd5da8aa7f7fb75c |
| 14 | 148426715162 | 15:39:33.406805 | 8017d8f5297929108f9090c1c1ea9999e058800e |
| 15 | 148426715067 | 15:39:41.372133 | 8017d8f5297929108f9090c1c1ea9999e058800e |
| 16 | 148426719094 | 15:40:09.439941 | 8017d8f5297929108f9090c1c1ea9999e058800e |
| 17 | 148426719234 | 15:40:17.572007 | c13ed843f2274fc899b6782f37c23b6160b9eb71 |
| 18 | 148426719198 | 15:40:43.944397 | 6c7e3fef937b6bef5264dbf14ab60fbb361347af |
| 19 | 148426719531 | 15:40:53.129202 | f22abf6ce8f063cf2b3a2eb91a15cf1f2a945349 |
| 20 | 148426719349 | 15:41:08.487324 | f22abf6ce8f063cf2b3a2eb91a15cf1f2a945349 |
| 21 | 148426719379 | 15:41:24.055274 | 3502cc7dd06b30a34911ea5dd4e394132a024cea |
| 22 | 148426719540 | 15:41:39.671954 | f83476778f92a123055f81e532f638085857ce8c |
| 23 | 148426719627 | 15:41:44.750032 | a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2 |
| join | 148431122060 | 15:43:29.276490 | 95fa0a53089d01953cc8d7d3efdbe423830e5cf2 |
