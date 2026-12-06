# Changing the actual centered scalar's return by a compact radial metric perturbation

All returns in this note are for the principal component between conformal times about 4.671419 and 6.230928. A separate thin negative island was found near southern join time .02735 in the uncorrected 34-mode metric. A continuous sign certificate and a compactly supported southern positive-side repair are separate from the principal return. The original full-sphere count cannot be inferred from the sampled rings.

Keep the [frozen 34-mode scalar](2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-nodes.md) fixed in the conformal material coordinate. For a smooth compactly supported $h$ in the negative band set
$$
 w_\lambda=w\exp(\lambda h),\qquad
 u_\lambda=u+\lambda h',\qquad k_\lambda=k-\lambda h'' .
$$
This gives another actual radial metric: $u=(\log w)_\tau$ and $k=-u_\tau$. Both true polar metrics and both original turning germs are unchanged. Preservation of the sign of $k_\lambda$ elsewhere in the supported region must still be checked at each chosen amplitude.

Write $p=v_\tau$, $C=v_{\theta\theta}+up-w^2$, $M=v_{\tau\theta}-u v_\theta$, $T=2w^2v-p^2-v_\theta^2$ and $R=\sqrt{-kT}$. The two corrected scalar velocities for $C<0$ are $c_\sigma=(-M+\sigma R)/C$. At zero parameter,
$$
 \dot C=ph'-2w^2h,\quad \dot M=-v_\theta h',\quad \dot T=4w^2v h,\quad
 \dot c_\sigma=\frac{-\dot M+\sigma R(-h''/k+\dot T/T)/2-c_\sigma\dot C}{C}.
$$
Use these in the two transported angular densities of R479. This varies the physical $Q,P,W$ and lower-order potential wherever the material metric changes. Direct finite observations use the actual finite-$\lambda$ formulas at every selected collar point.

The common bump is $h(\tau)=\exp(1-1/(1-x^2))$ for $|x|<1$ and zero outside, with $x=(\tau-5.482363676240343)/.717374442700289$. Among eight broad and narrow fixed bumps on the 128-angle grid, this one had sector rotation derivative $-2.71132$ and sampled $\|\partial_\lambda F\|_\infty=64.84$. The complete 256-angle, 1962-time-entry calculations below use the fresh finite return and an independent 64-harmonic conjugacy fit for each parameter.

| $\lambda$ | Sector rotation | Maximum sampled $\lvert F\rvert$ |
|---:|---:|---:|
|−.0000875|−.6546686945|.009663|
|−.0000700|−.6547275670|.008735|
|−.0000450|−.6548069553|.007596|
|−.0000360|−.6548342355|.007496|
|−.0000120|−.6549037746|.007450|
|−.0000100|−.6549093646|.007452|
|0|−.6549368551|.007474|

The first pair straddles the discriminant-five quadratic irrational $-(769+\sqrt5)/(2\cdot589)$. The next pairs straddle $-(4947+\sqrt5)/(2\cdot3779)$ and $-(11329+\sqrt5)/(2\cdot8651)$ at the sampled resolutions. The latter two pairs include an endpoint separated from the target by less than the fitted conjugacy's residual before error propagation. The first pair has larger angular separation. Numerical sampling does not establish any of the three exact rotations. The metric changes also do not solve the nonlinear curvature equation. The pointwise observations come from the [computational source](2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-metric-control.mjs); the [receipt](2026-12-06-e68bc6c3-bidirectional-threefold-34-scalar-metric-control-receipt.json) retains all eight initial columns and nine finite metrics.

The additional metric control itself has a short analytic bound. For $y=(1-x^2)^{-1}$, the second derivative in $x$ is $e^{1-y}y^2(4y^2-12y+6)$. Its two stationary values for $y\ge1$ occur at the roots of $2y^3-14y^2+21y-6$ in $[1.59,1.60]$ and $[5.03,5.032]$. The third cubic root lies in $(0,1)$, as follows by opposite endpoint signs on the three disjoint intervals. On the first interval the absolute polynomial factor is below 8. On the second it is below 1188 and $e^4>54$ by its positive Taylor series. The limit at infinity is zero and the value at 1 is $-2$. Hence the absolute second derivative in $\tau$ is below $22/.717^2<43$. Throughout $|\lambda|\le.000103$, this changes $k$ by less than .004429. A continuous base bound $k<-.004429$ on the support consequently preserves the negative sign on this full parameter interval.
