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
