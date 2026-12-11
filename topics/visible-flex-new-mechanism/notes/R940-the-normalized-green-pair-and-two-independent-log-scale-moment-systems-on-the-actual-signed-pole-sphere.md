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
