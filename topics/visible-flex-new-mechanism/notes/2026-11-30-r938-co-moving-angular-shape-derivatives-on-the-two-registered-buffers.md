# R938. A shape derivative at co-moving raw angles and a complete two-bridge descent

Work on the two R938 buffered Cartesian rings, with the same $D$, embedded-boundary data, stationary shell and all original control bounds. Let $u=s$ on the first shoulder or the original $u=t$ on the second. Write $m\,du=ds$. On a normalized core let $\widetilde X_q(u,\theta)$ be its actual finite vector position, and $P_q(u,\theta)$ its increasing angular clock, $\phi=P_q(u,\theta)$. All integrals below use the stored Fourier primitive anchored at $\theta=0$. Differentiating $P_q(u,\Theta)=\phi$ at fixed $\phi$ gives precisely the two dimensionless material tangent vectors evaluated at that raw label:
$$
 A={1\over m}\left(\widetilde X_u-\widetilde X_\theta {P_u\over P_\theta}\right),
 \qquad B={\widetilde X_\theta\over D P_\theta}.
$$
This is the finite entity being fitted, including its angle projection error. Since $m,D$ depend only on the radial material label and the clock covers the circle, the maximum over all $\theta$ of the operator norm of the relative Gram error is the actual maximum over all $\phi$ at that $u$. Finite uniform grids in these coordinates need not have equal maxima. RMS comparisons in a common material measure require the positive Jacobian $P_\theta$. In particular even the weight has a shape derivative.

For a control direction $j$, differentiate the displayed formulas at fixed raw $\theta$. Put $h=P_\theta$ and $b=\widetilde X_\theta/h$. Then
$$
 b_j={\widetilde X_{\theta j}-b h_j\over h},\qquad
 A_j={\widetilde X_{uj}-P_{uj}b-P_u b_j\over m},\quad
 B_j=b_j/D.
$$
The directional Gram column is $(2A\cdot A_j,\;A_j\cdot B+A\cdot B_j,\;2B\cdot B_j)$. Write the three signed residuals as $r$. The variation of $\sqrt h\,r$ equals $\sqrt h(r_j+r h_j/(2h))$. The solver uses fixed radial quadrature with target area factor $mD$ and this complete angular weight on each net. These are derivatives of the residual at the moving physical evaluation points $P_q(u,\theta)$. A fixed original material label needs the inverse-map variation and stays in the independent acceptance test.

The numerical core batches all 36 three-dimensional raw shape directions and nine center directions on each shoulder. It differentiates the represented fourth root of $H=|p|^2+\epsilon^2$ before the degree-20 projection: the mixed radial/shape derivative is $H_{uj}/(4H^{3/4})-3H_uH_j/(16H^{7/4})$. The positive squared approximation, mean, reciprocal, degree-40 clock and degree-42 vector primitive are differentiated as the same functions used to build the position. On the first shoulder the actual centered axis and moving frame contribute their radial derivatives. On the second the additional modes enter a single raw position. A center translation adds its actual anchor displacement and radial velocity while leaving the angle derivative unchanged. The raw computation on this second shoulder is restricted to the region with unit blending weight, after the held left collar and before the right transition. No single-clock identity is imposed on a blend of two differently registered positions. The original radial, angular and mixed traces are still used across both transitions, at the four physical chart tests and at the outer shell.

The public entry compares co-moving columns to two centered steps, and the corresponding primal positions and three residuals to the original fixed-material physical evaluator at $\phi=P_q(u,\theta)$. It then tries bounded joint steps on two different raw nets and records the actual controls and signed changes. A retained decrease there is a raw-operator step. A second report evaluates both original registered core grids. Only a subsequent actual improvement under the two-model by two-mesh complete-shell criteria enters the whole-shell acceptance list. Neither a localized step nor a finite-shell step certifies the continuum isometry, held amplitude, reach or convergence.


## The measured macro witness in this run

The operated history has $\gamma=.08$ at both endpoints and insertion one, with original materials, marked stationary shell, both physical meshes, and full angular period. Public run 46352953237 supplied both actual initial meshes, full coordinates, every original target face, the exact best rational yaw and target barycentric point, and the selected two diameter labels. They are read directly from its 569590-byte official artifact. The original sweep is retained.

For a fixed chosen yaw $R$, moving source $p$, target vertices $q_i$ and its winning barycentric weights $w_i$, set $e=Rp-\sum_iw_iq_i$ and set $d=P_a-P_b$ at the selected diameter pair. The ratio derivative used to propose a step is
$$
 \delta(|e|/|d|)=\frac{\hat e\cdot(R\,\delta p-\sum_iw_i\,\delta q_i)}{|d|}
 -\frac{|e|\,\hat d\cdot(\delta P_a-\delta P_b)}{|d|^2}.
$$
This formula uses the original fixed material labels. In the normalized region the fixed-label position variation is $\widetilde X_j-\widetilde X_\theta P_j/P_\theta$, evaluated after the actual angular inversion. At the second shoulder's two transitions, the 36 shape columns carry the actual blending weight; the center translation is shared by the two summands, with its genuine left hard-collar cutoff. The first public derivative check evaluates two centered spatial steps at these very material addresses. Ties and a change of minimizing face prevent a single frozen ratio derivative from certifying the new lower bound.

A bounded direction is sought jointly on the two complete raw Gram objectives, their worst relative eigenvalues and the two actual frozen ratio rows. Reduction of the two overly long attaining diameters is included when compatible. Every line-search trial that passes the signed raw objective is then measured against **every target triangle** on both registered orbit meshes and the diameters are redetermined. Until both sampled ratios reach $.3$, at least one complete ratio lower bound must increase and neither may fall below its prior lower bound capped at $.3$. Full-shell acceptance retains the independent fixed-material geometry and all original checks. The two endpoints of the older variable-amplitude path are not substituted for this constant history.