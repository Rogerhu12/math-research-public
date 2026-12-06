# The optical phase and central transport of the frozen threefold scalar trial

## Extent of the observation

The two stated roots delimit the principal negative component investigated here. Angular return on this component does not determine the number of other turning circles of the material metric. In a subsequent 34-mode metric a separate narrow negative component appeared in a southern transition outside the principal interval. The whole-sphere construction needs a separate continuous sign check outside the observed interval.

## Fixed observations

The [input](2026-12-06-e68bc6c3-frozen-threefold-scalar-32-input.json) is the 32 angular harmonic scalar function with common radial jets through order two across 409 nodes. Its two roots occur at material radii 1.001986587575 and 1.592763358263. The [observer](2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs) uses its actual scalar Hessian, $W$, and the full residual term $3F/W^{5/2}$ in the Jacobi potential. The [evaluator](2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs) and scalar input predate these measurements. Run the observer with Node and arguments 128 8 or 256 12. The first argument is the number of angular samples, the second is the base number of radial subdivisions before local refinement.

| Angles | Radial entries | Sector rotation | Conjugacy residual (radians) | Minimum $W$ | Maximum $B_{\theta\theta}$ in the unit frame | Maximum $\lvert F\rvert$ |
|---:|---:|---:|---:|---:|---:|---:|
|128|940|−.654148129|.0000466353|.64733995|−.3471026|.378326|
|256|1281|−.654146911|.0000093693|.64733995|−.3471091|.378246|

The conjugacy corrections use 32 and 64 sine harmonics respectively. At resolution 256 the derivative of the fitted lift ranges from .61523 to 2.55065. At inner radial cutoff fractions .002, .0008 and .00025 of the optical half-width, the signed subphase coefficient $b$ is .705259, .707656 and .708238. These are sector units of physical frequency $3j$ in R479. The rotation differs from the target algebraic rotation in R475.

On the smaller interval $.002\le x/x_c\le .997$ on each negative half, the absolute angular costs are much larger. The integral uses $dx/\sqrt x$ and sampling uniform in $\sqrt x$. At 256 angles, the left and right absolute mean integrals are 22.02 and 257.07. The off-mean Wiener integrals are 335.35 and 3319.48, of which 90.51 and 1106.41 come from the first six nonconstant material harmonics. The corresponding 128-angle off-mean integrals are about 181 and 1786. The second radial derivative of the optical density enters these observations. The frozen trial is only $C^2$ in the radial variable and the absolute costs show substantial resolution dependence. No interval bound or high-frequency cutoff is obtained here.

## First-order propagation in the central negative band

Use conformal time $\tau$ and the material angle $\theta$ so $g=w^2(d\tau^2+d\theta^2)$. Write $D=\widetilde A_{11}$ and $E=\widetilde A_{12}$ for unit-frame coefficients of the corrected scalar Jacobi flux of R476. In the negative band $h=\sqrt{-\det\widetilde A}=\sqrt{-K}/W>0$. For a Jacobi solution $y$, set $z=y_\theta$ and $\pi=Dy_\tau+Ez$. Then
$$
 z_\tau=\partial_\theta((\pi-Ez)/D),\qquad
 \pi_\tau=-\partial_\theta((E\pi-h^2z)/D)+w^2 V y.
$$
For $\sigma=\pm1$ put $c_\sigma=(E-\sigma h)/D$ and $f_\sigma=(\pi+\sigma h z)/(2\sqrt h)$. Combining the flux equations and differentiating $\sqrt h$ gives
$$
 \partial_\tau f_\sigma+\partial_\theta(c_\sigma f_\sigma)
 =-(\partial_\tau+c_{-\sigma}\partial_\theta)\log\sqrt h\, f_{-\sigma}
       +\frac{w^2 V}{2\sqrt h}\,y.
$$
In particular the radial metric contribution to $(\partial_\tau+c_\sigma\partial_\theta)\log\sqrt h$ is $k_\tau/(4k)-u/2$, with $k=w^2K$. The other contribution is $-(\partial_\tau+c_\sigma\partial_\theta)\log\sqrt W$. The system only uses first derivatives here and applies on any compact interval strictly inside the negative band.

For the same 128-angle input the columns below integrate the absolute radial term, $\max_\sigma\|(\partial_\tau+c_\sigma\partial_\theta)\log\sqrt h\|_\infty$, $\max_\sigma\|\partial_\theta c_\sigma\|_\infty/2$, and $\|w^2 V/\sqrt h\|_\infty\|1/\sqrt h\|_\infty$. Discard equally long time collars at both ends, then use the first and last sampled radii inside the requested interval. These are trapezoidal observations. The speed derivative uses centered angular differences.

| Trim at each end | First and last $w$ | Radial metric | Coupling | Speed divergence | Potential coefficient |
|---:|---|---:|---:|---:|---:|
|.01|1.00245 to 1.58655|1.927|2.317|3.416|1.923|
|.02|1.00291 to 1.57868|1.671|2.059|3.383|1.891|
|.04|1.00402 to 1.56625|1.455|1.841|3.311|1.813|
|.08|1.00835 to 1.54357|1.349|1.711|3.097|1.605|

This identifies a central physical propagation with modest sampled coefficients between two short turning collars. The collars, the coupling between all angular modes, the finite Schur complement and the nonlinear inverse still require proof.
