# The actual conjugate field in canonical conformal coordinates

**Numerical evidence.** The [full computation](https://github.com/Rogerhu12/math-research-public/blob/86d70b9fa4cabffef89de5f631d7ff9fd68c37ea/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/86d70b9fa4cabffef89de5f631d7ff9fd68c37ea/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48807110807 use the actual final field after [54 steps of the conjugate continuation](./R940-actual-half-turn-physical-disks-changed-by-the-four-marked-harmonic-measures-and-the-full-registered-spectrum.md#actual-conjugates-and-the-signed-boundary-test-on-the-changed-disks). Coordinates are $(x,y)$, with $x$ of period eight, the physical half-turn acting by a shift of four and $y$ increasing to one at the pole. The old tensor is not used to solve for the coordinate change. The Cartesian family still has its earlier regular signed polar determinant and the literal analytic waist. At $t=\sqrt{.2}$ the unrounded phase reproduces the prescribed waist two-jet to $5.33\cdot10^{-15}$.

## Coordinate equations

Write $r=1-y$, $\omega=\pi/4$. With the physical metric conductivity $\sigma$ in these coordinates, take
$$
 s=\log r+v,\qquad \theta=\omega x+q-q(0,0),\qquad z=e^{s+i\theta}.
$$
The log correction $v$ has zero waist value and a single free pole value. The periodic angle correction $q$ is free at the waist and zero at the pole before the constant shift. The regular weak equations for tests $B,C$ in the two corresponding spaces are
$$
 \int dB\cdot(\sigma\,ds+(0,\omega))=0,\qquad
 \int dC\cdot(\sigma\,d\theta-(1/r,0))=0.
$$
Indeed the subtracted fluxes are the conjugate flat singular pair. In the exact conjugacy $d\theta=J\sigma\,ds$ for the positive quarter-turn $J$, the remaining pairings vanish by integration by parts and the boundary conditions. The two linear solves use the physical conductivities, including both off-diagonal terms. Quintic splines in $y$ use the union of the physical profile and correction knots. Periodic quintic splines in $x$ use the counts in the table. Log radius and angle are solved separately.

Set $D=e^{2s}(s_x\theta_y-s_y\theta_x)$. Compute real disk Zernike moments of
$$
       \ell=\tfrac12\log\big(\sqrt{\det g}/D\big)
$$
against flat disk area divided by $\pi$, pulled back by $z$. Independently compute physical Gaussian curvature from the two-jets and evaluate the same moments by [(7) of the signed Gaussian formula](../results/R940-one-signed-gaussian-measure-gives-uniform-whole-sphere-control-from-weak-moments-under-a-thickness-bound.md#a-second-finite-evaluation-without-a-kernel-expansion), adding the boundary mean to the constant coefficient. That mean is integrated using the literal waist speed divided by the computed $\theta_x$ before taking its logarithm. The basis is normalized in flat probability area. The two moment systems share the approximate $z$ fields. They need not agree on arbitrary charts.

## Actual tests through degree eight

The first two rows use thirteen clocks including $\sqrt{.2}$, and the tight row uses only $0,3/16,\sqrt{.2},1/2,1$. The peak is the largest difference from time zero over all tested modes and times. The last two columns are single-chart tests, namely the maximum discrepancy between the two methods and the maximum log singular-value ratio of the coordinate change relative to the physical metric.

| angular splines | angular sites per half | radial quadrature | direct peak | curvature peak | method discrepancy | log ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 24 | 128 | 6 | .00501809 | .00501973 | .000017004 | .01525608 |
| 40 | 256 | 7 | .00501766 | .00501776 | .000003063 | .01008507 |
| 64 | 512 | 9 | .00436279 | .00436279 | .00000006438 | .00364989 |

The real degree-six, frequency-six test dominates in all three rows. The first two peaks occur at $t=3/8$, which is absent in the last row. The endpoint alone gives direct peak .00428407, .00428336 and .00428342 respectively, so fewer clocks account for the apparent jump in the full peak. The changes from the second to third method resolutions on the same five clocks are at most $4.524\cdot10^{-7}$ for direct moments and $2.229\cdot10^{-6}$ for curvature moments. Total signed curvature errors relative to $2\pi$ are at most .00011846, .00001181 and .000001072. In the tight terminal chart the absolute curvature mass is about 16.77719. The independent endpoint measurements agree far more closely than the endpoint agrees with its initial disk.

The direct log moments include the physical area derivative and both implicit coordinate responses. In the gradient the scale terms enter through $\delta\ell=\tfrac12(\delta\log\sqrt{\det g}-\delta\log D)$ and the integration measure contributes $\delta\log D$. Use the transposed log and angle equations including the derivative of the anchor subtraction. At $t=\sqrt{.2}$ two independent full physical directions give relative derivative errors below $3.85\cdot10^{-9}$ and $9.53\cdot10^{-9}$ at step $10^{-5}$ in the degree-four response space. We use these derivatives for changing the physical shapes. The residual coordinate distortion, focal overshoots and the nonzero low modes preclude any claim of numerical completion.

Archive 16532424150 SHA-256 baf989f47b75d20a101f31d5cb96394ad8864ed214098cc5a67f3f5ee5889db3. `shifted.json` SHA-256 64d34a1b6de6814d676d57bc298ccc57ac73b60e8320c82d2390527179f6b691, `refined.json` SHA-256 a9c8dcaac9a77f6cd40a74b14afada191d5d3d8d5ecf833d482ef8cac83132fd, `tight.json` SHA-256 145829eff383548d96b5c5585ac0df3a0ad19d6649a557ee407735f5ff344551.

## One frozen scalar field with two-jet seam and pole conditions

The [registered evaluation](https://github.com/Rogerhu12/math-research-public/blob/c580261415320550ea36b307a870b876b9e59516/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c580261415320550ea36b307a870b876b9e59516/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48815718069 return to the same 54-step physical sphere. Now the discrete coordinates themselves have a mirror-compatible two-jet. The zero-trace radial correction for $s=\log(1-y)+v$ contains $\frac12 y^2(1-y)^3$, with every other term having zero second derivative at zero. Thus $s_{yy}=0$ at the waist. We impose $q_y=0$ there on the angular correction. Both corrections have constant value and zero radial derivative at the pole. These constraints allow the reflected coordinates to be $C^2$ even before reaching a conformal solution. A positive Jacobian and global invertibility are still needed for use as a registration.

In the target disk the scalar comparison field is $(1-|z|^2)/2$ plus 349 spline and Fourier coefficients. All corrections have zero radial derivative at the boundary. At zero the constant angular term has vanishing first derivative. Frequency two starts at order two, and higher even modes start at order three. Fit on nine clocks with normalized flat disk quadrature to the direct logarithmic scale. The normal matrix has numerical extrema .00106441 and .898005 before adding a diagonal $1.20\cdot10^{-11}$. **The comparison coefficients are frozen thereafter.** On each test chart with log scale $\ell$ and log singular-value ratio $d$, both relative eigenvalues are $\exp(2(\ell-\ell_{\rm fixed})\pm d)$. The derivatives of the trial coordinates enter $d$ itself.

| resolution | clocks | maximum relative Gram error | maximum $d$ | initial sampled radius | focal ratio |
|---|---:|---:|---:|---:|---:|
| 32 angular controls, 128 sites per half | 9 | .06040787 | .01338177 | 1.485000 | 1.057444 |
| 48, 256 | 17 | .05989742 | .00769389 | 1.485031 | 1.049262 |
| 68, 512 | 7 | .05892275 | .00328192 | 1.485029 | 1.056228 |

In all rows the peak is on the initial disk near radius .51 and angle zero. The finest row uses seven clocks including $7/8$, with a distinct angular shift and quadrature order nine. The peak scalar error in the exponent there is .05998337. Reducing the coordinate defect alone cannot suffice for this estimate of the physical discrepancy.

The [arbitrary-interior test](../results/R940-the-canonical-log-scale-error-in-any-interior-registration-is-controlled-linearly-by-the-relative-gram-tolerance.md) uses a common rotation for the entire degree-eight coefficient vector. We minimize its squared discrepancy over 32768 equally spaced phases by FFT and subtract the half-cell size times an upper bound on the norm of its derivative, also retaining the separate mode length differences. At $t=7/8$ the finest row gives .00854684 for the fixed phase and a lower estimate .00851394 allowing phases. The curvature calculation gives .00854686 and .00851395. The sampled estimate of the one-ppm allowance for the latter is .00051850, corresponding to necessary relative tolerance about .00001642. Here the density maximum in the bound for $|\nabla u|$ is sampled and the charts are approximate. Thus this discrepancy motivates changing the physical fields, without certifying a no-go result.

Archive 16538900846 SHA-256 d5d5fc3b8d2a2450b55821f9d74cc62d07f5176d7da97b5eb5af6fc0be731619. `frozen-log-metric.npz` SHA-256 fb1f84412d268e195fbb7889ef9cfa751b602123860b6f422f86a2b17d3c72f3. `fitted.json` SHA-256 c26c732a9ec1ec6e22f4337d5e7c39bd39e4a57ddb74155bfde1dc303d77f83b, `new.json` SHA-256 03cd3fe969caea6ab73b9c59cbd04bfa6d01491199f105d90aa02b3d6375ff6f, `tight.json` SHA-256 2f22373fade113acac8a7eec5c4c8b223366b396c7ec2125da138cb1de73c7be.

## Actual normal displacements driven by the canonical scale

The [six-control normal solve](https://github.com/Rogerhu12/math-research-public/blob/067ab5f3280d887b388843b031fe631d3971b5bf/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/067ab5f3280d887b388843b031fe631d3971b5bf/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48808616052 continue the 54-step conjugate shape. The Cartesian coefficients are displaced along physical normals evaluated at their Greville points on the input of each stage. Account for the horizontal sign of the half-turn when the shifted spline longitude wraps. The three polar coordinates at each time control and the single signed determinant are also free. This gives 1339 real parameters. No common tensor coefficients are in this solve. The gauge term is a quadratic model of the first-form change with zero linear force. The objective compares the moments of $\ell$ after the two actual chart solves against their instantaneous-list mean. It also prices the two principal curvatures, weighted inner support, mirror separation and initial diameter. The two objective derivative tests have relative errors below $1.65\cdot10^{-10}$ and $3.46\cdot10^{-8}$.

Independent 13-clock tests through degree eight give the following changes, using the same normalization and 40 angular controls throughout.

| additional steps | active degree | peak through degree 4 | peak through degree 8 | max coefficient vector length | terminal peak |
|---|---:|---:|---:|---:|---:|
| input | — | .00322442 | .00501766 | .00890185 | .00428336 |
| 20 | 6 | .00076874 | .00848519 | .01022798 | .00718043 |
| 54 | 8 | .00056172 | .00117010 | .00215389 | .00093276 |

The first update moved the largest discrepancy into the real frequency-eight test at $1/4$. Activating the next degree and continuing the physical shape brings the peak down, now in the real frequency-six test at the same clock. The corresponding curvature value is .00116898. The tighter seven-clock grid does not include $1/4$. There the largest difference between direct and curvature evaluations on any single disk is $1.11\cdot10^{-7}$ and the terminal peak is .00093264. The largest tested log singular-value ratio on that grid is .00399874.

| updates | determinant | peak focal | weighted margin | initial sampled radius |
|---|---:|---:|---:|---:|
| 20 | −.22230419 | 1.120470 | .129340 | 1.482238 |
| 54 | −.43962030 | 1.149679 | .080019 | 1.482707 |

The change in the measured moments is physical, with a deterioration of the focal ratio. The scale components through degree eight do not control the unmeasured components at this accuracy. The output needs both a complete spectral price and physical correction.

Archive 16540068682 SHA-256 a8568297d0c771eb86662211e190018725f8dc01cff9ec5cf510a786c7df20b6. `normal-0.npz` SHA-256 483cd7a745449b799561379eb3938c63f298f23e0bc9c33c74206559b0b4f684, `normal-1.npz` SHA-256 bf80162ab84cad342a9c6a037bdf24c49f57031c1d6dfba48d9aff1d4080916c, `normal-0-ref.json` SHA-256 bb7f277c5fb351411acbbaf084a983cd06ca8a55772bdfecae21028bdf87454c, `normal-0-tight.json` SHA-256 867ab919f4947c371bc49a876a8945a4a686cc0dfa51b3b441703693df794b35, `normal-1-ref.json` SHA-256 b30350f7080b239bf687e98803659d061eb994bf50eb9be92eb9d40dd080ccee, `normal-1-tight.json` SHA-256 e2ebe2e23a9cce7b2d21bce0fb1691b52024cabdc2c84eb73e4fd3b2593ce4c8.

## The high-frequency cost of the 54 normal steps

The [frozen physical retest](https://github.com/Rogerhu12/math-research-public/blob/1c214520c1a37155e7fc8f92d57bd495d41c4187/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1c214520c1a37155e7fc8f92d57bd495d41c4187/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48819293397 use the actual 1339-variable normal continuation output. This time the target has 439 coefficients and 14 even angular mode pairs. Its normal matrix before regularization has sampled eigenvalue extrema .00106441 and .898005. The input is the six-control family with determinant −.43962030. This is a different physical family from the 349-coefficient comparison.

| angular controls | clocks | peak relative Gram error | terminal peak | peak log singular ratio | peak focal |
|---|---:|---:|---:|---:|---:|
| 32 | 9 | .39677042 | .21571132 | .02269333 | 1.132258 |
| 48 | 17 | .39616068 | .21212944 | .01023532 | 1.138271 |
| 68 | 11 | .39695110 | .21219364 | .00350864 | 1.149679 |

The tight peak occurs on the initial image at registered $(|z|,\arg z)=(.4142614,1.5758026)$. The scale exponent is .33346356 there and the log singular ratio only .00082851. The relative error is large despite the lower moments through degree eight being much closer. The method has shifted a large discrepancy outside the priced degrees. A simultaneous pointwise comparison in the physical updates is required. At the same time the low-mode discrepancy still gives a numerical necessary error about .00000374 by the free-phase test on the tight grid.

The test also evaluates the [two-jet connection](../results/R940-a-two-jet-correction-to-the-signed-gaussian-measure-for-actual-nonconformal-registrations.md). In the frame from the first unit physical tangent take the triangular physical coframe $(H,T;0,B)$. Write $s=\log|z|$, $p=\arg z$. Relative to that frame the canonical orthonormal frame rotates by
$$
 \arg\big(Hp_y-Tp_x+Bs_x+i(-Bp_x+Hs_y-Ts_x)\big)-p .
$$
This is the polar factor of the physical coframe times the inverse of the Cartesian disk differential. The code differentiates it and the area quotient using the physical and chart second derivatives, then integrates the signed correction against both monomial derivatives. The sampled maximum norm of the connection remainder drops from 1.62126 to .93562 and .18097. However on the tight grid the corrected moment disagreement reaches .0000054681 versus .0000001184 before correction. A quadrature or implementation discrepancy remains to be isolated. The direct relative eigenvalues above are computed separately from first derivatives.

Archive 16538853419 SHA-256 45223b41e321b1086ca559a0cd550e6e21bc8811d34d78dfdd84c807dcd8f4b1. `frozen-log-metric.npz` SHA-256 37c7143f9dce7b0e251342946780d3372a37261bd45e3cae5c3ae043ebb4a86b, `fitted.json` SHA-256 a7ebb91a686f2e7308efefdc2ca2cafa831cb1e714f2a42d33825b3e2708dd7c, `new.json` SHA-256 e104d02e7befb408e37deedac0979332a4d6558b9306e2298122000664bced31, `tight.json` SHA-256 007b410d3b925612f6f95b450b860d8c38ca771fd9c86c2599977e945491e855.

## Fixed-coordinate isolation of the zero-mode discrepancy

The [separate physical integrations](https://github.com/Rogerhu12/math-research-public/blob/6b9b89ce7e360c24818e8fe7db9c3a5a5d112608/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6b9b89ce7e360c24818e8fe7db9c3a5a5d112608/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48821028620 hold the 54-step normal field, the 439-coefficient target and the actual computed registration of each disk fixed. At $t=0,1/4,1$ the 68-direction chart systems are solved only at the first quadrature. Subsequent quadratures vary the angular shift, radial order and the splits at both the literal correction radius and the collar end without recomputing any chart coefficients.

Separate the physical frame from the scale as follows. Write $E=\omega-Jdu$ in the disk. For a test $f=z^m|z|^{2k}$ the corrected integral is
$$
   \int f\,d\mu-\int df\wedge\omega+\int df\wedge Jdu
        = 2\pi\,{\bf 1}_{m=0}+\int df\wedge Jdu .
$$
Here $d\omega=-d\mu$ and the trace of $\omega$ is $-d\arg z$. The numerical right side tests just the differentiated area scale. In the physical frame the derivative of the polar rotation angle before subtracting $\arg z$ can also be omitted from the integrated correction: its trace angle is constant on the boundary. Its angle lift over the annulus exists by zero winding there, and in these regular polar charts it has bounded limit at the center. Integrate $df$ against its exact differential and send the inner radius to zero.

On the last 1024-site, order-twelve check, differences between the two displayed forms in recovered moments are below $2.34\cdot10^{-9}$ at all three times. Omitting the polar rotation derivative changes them by less than $2.68\cdot10^{-10}$. But both forms have absolute constant-mode errors approximately $4.46,4.79,5.37$ times $10^{-6}$ respectively, already present with the initial quadrature.

**Correction to the comparison convention above.** The earlier indirect comparisons set the boundary mean using tangential speed alone. That substitution is valid in the exact conformal chart, and need not hold in a finite trial chart. For $s=0$ on the waist, angular speed $p_x>0$, physical speed $l(x)$, radial parameter speed $L$, and $s_y<0$, the needed value is
$$
        u_b=\tfrac12\log\frac{l(x)L}{p_x(-s_y)}.
$$
The difference from $\log(l(x)/p_x)$ is $\frac12\log[Lp_x/(l(x)(-s_y))]$. The mean is formed using $p_x\,dx$. This changes only the constant in the indirect recovery. The direct logarithmic scale integrals, all nonconstant coefficients, the physical steps, and the two relative eigenvalues in the frozen comparison were computed without this substitution. The old indirect differences are diagnostics for the old convention only.

Archive 16542781055 SHA-256 57bb01e3da8128e141448063cde34c07cc3d2c830c5ddd91f49d3e7e8a1d91ad. `equations.json` SHA-256 f1ddf8265656add573db93bfb4998e0c6e81338f31f9dee01d298fa999d7c92e, `charts.npz` SHA-256 c8060ad46af127d8bf589c21cbe0c19dbda101a320ff5401421c4df9866fe95c.

## Exact trial boundary area reinstated on the same fields

The [corrected seam evaluation](https://github.com/Rogerhu12/math-research-public/blob/48aab680deed5b693ecb74999c2d2246fd4d1697/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/48aab680deed5b693ecb74999c2d2246fd4d1697/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48821650867 use both physical and coordinate speeds. The same chart coefficients are held fixed while changing quadrature. Here are the largest absolute moment differences against direct logarithmic area on the shifted 1024-site order-twelve check. All degrees through eight are included.

| time | change of boundary mean | curvature without connection | with connection | differentiated scale alone |
|---|---:|---:|---:|---:|
| 0 | .000004463549 | .00000439143 | $2.336\cdot10^{-9}$ | $1.372\cdot10^{-10}$ |
| 1/4 | .000004792255 | .00000478501 | $2.009\cdot10^{-9}$ | $1.528\cdot10^{-10}$ |
| 1 | .000005372477 | .00000532875 | $1.643\cdot10^{-9}$ | $1.280\cdot10^{-10}$ |

The previously unexplained discrepancy is removed. In particular ignoring the connection is now detectably inconsistent on these nonconformal charts even when the correct scalar boundary average is used. The terminal log ratio of the two boundary length factors reaches about .00011770 on this quadrature. None of the moment checks is an estimate of pointwise isometry error.

Archive 16543341601 SHA-256 a82b74a32c45c50decef4b2fa98ed4477ddfdebcbd85f0d518e3a4487b43c974. `equations.json` SHA-256 8bddc397e5a388d6b0517d2e563a8bde42456e073a1f6ff04f908b049549291b, `charts.npz` SHA-256 c8060ad46af127d8bf589c21cbe0c19dbda101a320ff5401421c4df9866fe95c.

## The entire relative spectrum in the physical Newton equations

Starting with the fixed metric and Cartesian fields of the two-jet run, I used the full spectrum for **both** signs in the objective. [Actual program](https://github.com/Rogerhu12/math-research-public/blob/8d3b03fa6d2cee27ae63c261263d3cf4ba8e0991/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8d3b03fa6d2cee27ae63c261263d3cf4ba8e0991/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48817590442.

For a time control, the physical degrees are the independent height and two pole parameters, the 220 true normal directions at the Greville sites and nine support coefficients. The six time controls share the Gaussian determinant. The static 349 coefficients have no time dependence. Write $h=(a,b;b,c)$ for the rescaled physical Gram form, $A=\sqrt{\det h}$, $Z=(ds,d\theta)$ with rows in the same coordinates, $j=\det Z$, $P=Z\,\mathrm{adj}(h) Z^T$, and $\lambda=\lambda_{\max}(P)$. At each evaluation point include both

$$
 e_\pm=\log(A/j)-2s-2m(s,\theta)\ \pm\log(\lambda/(Aj)).
$$

I differentiated both sparse elliptic systems with the same physical Gram variation, then contracted with the differential of $\lambda$ at its maximizing unit vector. This includes the change of the argument of $m$ and the angular offset of the mark. At coincidence the derivative of the sum of the two even losses exists and the choice of unit vector only affects the local quadratic model. Attached is a reciprocal two-sided wall on the principal curvatures and the anisotropic support test on actual positions. The first-stage directional discrepancy was $5.06\,10^{-10}$ or less and the second-stage discrepancy below $2.04\,10^{-10}$.

After 15 and 23 further accepted steps respectively, re-evaluate the same output fields and metric at each level without refitting. The charts themselves are still recomputed, so this tests discretization of the chart and does not certify a frozen registration.

| cumulative steps | angular panels | clocks | peak relative eigenvalue error | peak log singular ratio | largest $R|\kappa|$ | minimum support test | initial maximum radius |
|---:|---:|---:|---:|---:|---:|---:|---:|
|15|256|13|.05491761|.00712060|1.096174|.136556|1.483637|
|15|512|7|.05176624|.00318914|1.113340|.136531|1.483654|
|38|256|13|.04890429|.00783170|1.144378|.128983|1.483518|
|38|512|7|.04891647|.00325996|1.167627|.128920|1.483532|

The last tight peak occurs at $t=0$, disk radius .82917932 and angle 2.82644896. The log scalar part is −.05009955 and the log singular ratio there is .00005383. The signed pole determinant went to −.39233317. Sampled waist radii of curvature stay above .3088187 and the two half-chords differ by .895, but the interior focal test fails on the independent grids. These checks use the full Gram spectrum, independent of the earlier boundary constant issue. The old auxiliary Gaussian constant in this run still used only tangential speed and is discarded. Low order necessary tests here also do not certify the result.

Archive 16541962290 SHA-256 e833b2a93d096132bf090022a6258a86908695f5a063f14b7ffd6a470a62feff. `normal-0.npz` SHA-256 8c17bdce7c52574140ce61a80410838793e6037133832110dff53dcdb0ae5ca9, `normal-1.npz` SHA-256 54b3e45126838f785af8cd33a7da9f70bd0a9c93b705f881cb18b11bdee706fa, `normal-0-ref.json` SHA-256 0854c5ef2f96bf5673bb30f273bf1f191c8ed51e8ba77806aee480f3ac68eb59, `normal-0-tight.json` SHA-256 8b504855cc56eaa4e413c43b4954c854d9aa131a41ce1aeba52356856ec456d1, `normal-1-ref.json` SHA-256 49a66871059a9d958720640a6c01a3f402ae61760d94afda34ef8b879a2dafed, `normal-1-tight.json` SHA-256 14b2b663265f8dbff450c90d7a4402f8167aedcdd51c180bbb4ee0157ec57127.

## Nine active supports and the eleven-frequency signed input

The [actual support and normal calculations](https://github.com/Rogerhu12/math-research-public/blob/1f9379e58b42ee6c7e5269546ad287902bb82758/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1f9379e58b42ee6c7e5269546ad287902bb82758/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48813832147 transfer the last signed-pole control field with three inserted radial knots and release the waist in the old marked chart. No frozen comparison metric was optimized here. In the two stages the objective uses degrees six and eight respectively. I give the independent **direct** log-scale measurements only, to avoid the old boundary-mean convention.

| accepted steps | panels and clocks | peak direct coefficient spread from time zero through degree 8 | largest scaled principal curvature on both independent grids | minimum weighted offset support |
|---:|---:|---:|---:|---:|
|17|256, 13|.0090741045|1.217801|.135206|
|17|512, 7|.0070716991| | |
|46|256, 13|.0006191832|1.140899|.0866917|
|46|512, 7|.0005872184| | |

The maximum in the last seven-time comparison is the real mode $(6,6)$ at $t=.5$. At the end the largest displacement of the planar support field is .00286581, the minimum sampled waist radius of curvature .30903612 and the two witness radii differ by .895. The maximum scaled principal curvature in the last stage occurs at time zero, $y=.2189209041$, $x=2.1650390625$. The time-zero maximum radius on the finer grid is 1.483398. Random-direction relative checks of the two objectives gave discrepancies below $3.63\cdot10^{-9}$. These are individual moment improvements with a failed focal test, not a bound for the relative spectrum. The different chart approximations also still move final direct coefficients by as much as $2.32\cdot10^{-6}$.

Archive 16544907517 SHA-256 72972960cf0d219b105f4b4e5c2ae0adab08067ab0c67870ee8b935863a448bc. `normal-0.npz` SHA-256 980605b99e747704d9ea2e3a858815bdc5c075944ba733c5b7cd01a0e844eeec, `normal-1.npz` SHA-256 cc9e857f4b3455a05eb2012fbf711d2fc0c53e661247812ebae0e6cb72c9e4c5, `normal-0-ref.json` SHA-256 219bbc8360e24968a6badf40ba02797c90df051fe286d45641a145e4f6752df1, `normal-0-tight.json` SHA-256 f4ead05f75ffa086e24d19f3ba2fb015d6e4c9771b81cd91f1743a6358dd6c70, `normal-1-ref.json` SHA-256 c6edab9f421db5b654b9eb6ddc09d917ebb99ed8a2490b9b4c35e7090d0b3b5f, `normal-1-tight.json` SHA-256 e5c5d26da09ee54daa7f552f0a9ae500c8dc7fbfe1c2daaa9fdeb08fcef0d622.

## Real boundary values, four further supports and independent focal sites

The [joint edge and chart calculations](https://github.com/Rogerhu12/math-research-public/blob/cfc1d59ac3533223bf9d72ab3fc28a2ec9e3095b/topics/visible-flex-new-mechanism/scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/cfc1d59ac3533223bf9d72ab3fc28a2ec9e3095b/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) in run 48825519751 continue the actual 38-step fields. The two boundary log eigenvalues are $2(\log(l/p)-m)$ and $2(\log(L/f)-m)$ in the notation of the corrected seam mean, with $f=-s_y$ and $p=\theta_x$. At the pole both limits are $2(\log L-V_{\rm pole}-m(0))$ where $V$ is the radial Green correction. These three limits, including the chart response in $p,f,\theta$, enter the optimization directly. Each six steps an independent physical search adds radial and angular maximizers of the scaled absolute principal curvatures to the training grids.

In addition to the [nine supports](../results/R940-nine-physical-waist-directions-with-fixed-macroscopic-chords-and-a-protected-image-invariant.md), use the following functions divided by 17, where $c=\cos\pi t$ and $s=\sin\pi t$:
$$
 \cos2\alpha-c\cos4\alpha,\quad
 \sin2\alpha-\tfrac12 c\sin4\alpha,\quad
 s\cos4\alpha,\quad s\sin4\alpha.
$$
Their values and first angular derivatives vanish at $(t,\alpha)=(0,0),(1,\pi/2)$ and their half-turn translates. Their means are zero and they leave the protected frequencies 12, 18, 20 untouched. Thus the two endpoint marks and the unmarked separation argument are retained even though the other two axis marks are free. Use exactly the same second-order collar extension.

Two objective derivative checks gave discrepancies below $4.21\cdot10^{-8}$ and $2.19\cdot10^{-9}$. The larger set of supports displaces the waist by up to .094196 in the audit, while the minimum sampled radius of curvature is .30868899 and the two end half-chords still differ by .895. The final determinant at the poles is −1.49941174.

| additional steps | angular panels | full peak | two boundary peaks | pole peak | largest scaled curvature |
|---:|---:|---:|---:|---:|---:|
|18|256|.05190506|.027671, .024611|.002621|1.139156|
|18|512|.04987307|.024781, .024485|.002621|1.139214|
|52|256|.04945099|.024285, .021371|.005440|1.080182|
|52|512|.04844061|.022877, .021417|.004414|1.089594|

At the last independent 512-panel check the curvature peak has moved to $t=.1875$, $y=.21082560$, $x=1.79003906$. The support margin exceeds .13291 on that sample but the focal test still fails. The present canonical registration and common log scale do not give a competitive route on these shapes.

Archive 16551898038 SHA-256 22a162036492a7305451a0b4f87005f7e26547979ff44fcb8186bf9cb3856f53. `normal-0.npz` SHA-256 ae7e6b731ab69bc99a6067cd5498d2b58767dc124d7e8cee30b341fa58be7557, `normal-1.npz` SHA-256 2e95b6b228b6ab4dce6b313291e91af9e70d3f4c23c249237eb7d8ae73aeee9c, `normal-0-ref.json` SHA-256 e7543f671b0e96ed49e708e648c14d24fb6d26ec6d07be0a08232423d83907ca, `normal-0-tight.json` SHA-256 f376941771f22d204d8613baf0fcb1a2f5d240ffd1cef29114726d60f20e0fa9, `normal-1-ref.json` SHA-256 fb7b421202c5ba302f7092b8d82e15188c611c1578e4a3272d51be2ea6d9df2e, `normal-1-tight.json` SHA-256 b25bf418fc1e9de01473e8d4fcca4508bfd676bbb9275e7f5b0ac5299bbc2a7a.
