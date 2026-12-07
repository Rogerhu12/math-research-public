# Sixteen nonlinear radial modes with the physical rotation and the signed phase fixed together

For each prescribed real number $b_{\rm tar}$ there is a physical radial metric, a scalar field and two genuine nonlinear polar caps such that all sixteen material rows of the annular Gauss equation vanish identically, all sixteen raw slope-primitive rows at each cap and both gauge rows vanish, and the physical two-leg return has
$$
 \rho=\alpha_{1693}=\frac{-1114+3\sqrt3}{1693},\qquad b=b_{\rm tar}.
$$
Here $b$ is the complete two-end material finite part in R515 with normalization $1/(3\pi)$. The exterior auxiliary column remains frozen at the R497 reference; its coefficient is a component of this projected solution. In particular one may take $b_{\rm tar}=7/10$. At this same field, for every integer $j\ge1$,
$$
 j\big|1+\exp(2\pi i[j\alpha_{1693}+(7/10)/j])\big|>.61948073 .
$$
The complete real weak residual of this solution can be kept below $1.354\cdot10^{-8}$ and its sixteen-mode bordered radial derivative can be kept invertible with norm below $2420.841$. These claims allow the compensating annulus to be sufficiently thin. They give neither a numerical starting frequency for the complete wave inverse nor a zero of the remaining angular equations.

## A real radial solution surface with its moving center

Let $I=[-2.5\cdot10^{-6},2.5\cdot10^{-6}]$. The [R567 graph](../notes/2026-12-07-e68bc6c3-R567-same-lock-raw-inverse.md) gives the genuine radial zero $Y_0(\xi)$ on each slice of $I$. Coordinates are the sixteen initial values and slopes and the two original parameters $(\eta,\kappa)$, with the center and amplitude constraints in the boundary equations. The smooth baseline metric for these coordinates is $w_{\xi,\eta}=w_b\exp(\xi d+g\eta)$. Let $R(\xi,\eta)$ be its true northern simple root, defined before adding any new perturbation. This root depends on the shooting data through the actual value of $\eta$. The [crossing inequalities](../notes/2026-12-07-e68bc6c3-R562-crossing-turn-lock.md) place it in the constant part $d''=1$, uniformly away from both transition edges and inside a smooth reference time panel. The southern simple root is also interior to its smooth panel. These properties hold in a neighborhood of the compact graph.

Fix one nonnegative nonzero real $\psi\in C^\infty_c((1,2))$. For instance choose a translated and rescaled standard smooth bump supported in $[5/4,7/4]$. For $|s|\le M$ and $\delta>0$ set
$$
 \gamma_{\delta,s}(\tau)=s\delta^{9/2}\psi((R(\xi,\eta)-\tau)/\delta),\qquad
 w=w_{\xi,\eta}\exp(\gamma_{\delta,s}).
$$
The value of $M$ will be fixed before choosing $\delta$. Both cuts have an open neighborhood where this added metric vanishes. For each shooting input, the perturbed and baseline metrics have exactly the same two roots and germs. Indeed on the new support their baseline $q=-k$ is bounded below by $c\delta$ and the change in $q$ is $O_M(\delta^{5/2})$. The new support is inside the constant-curvature-increment part of the broad shell.

Write the projected equations as the regular initial-value system for sixteen values and their sixteen derivatives on the fixed cut-to-cut clock. The compressed highest matrix stays uniformly signed on a compact neighborhood of the existing trajectories. The fixed gauges and the two full R484 exterior maps are smooth there. State derivatives of the radial vector field depend on the metric through its log radius and its first two time derivatives. For $0\le r\le2$, $\|\partial_\tau^r\gamma\|_\infty=O_M(\delta^{9/2-r})$. One derivative with respect to $\xi$ or $\eta$ acting on the center costs at most one more factor $\delta^{-1}$, since $R_\xi,R_\eta$ are uniformly bounded. Thus both the vector field and its first derivatives in the shooting variables converge uniformly on the trajectory neighborhood; the slowest bound from the shifted second time derivative is $O_M(\delta^{3/2})$. The same conclusion for the finite shooting map follows by its variational ODE on the fixed compact time interval. Each reference shooting derivative is invertible and the compact graph has finitely many implicit-function neighborhoods. Uniform contraction on a smaller ball in each neighborhood gives a solution $Y_\delta(\xi,s)$, continuous on $I\times[-M,M]$, tending uniformly to $Y_0(\xi)$. Local uniqueness identifies overlaps. This argument solves the nonlinear radial and cap rows again at each $(\xi,s)$.

On the fixed root collars the full scalar fields converge to their baseline graph in $C^3_\tau C^l_\theta$ for every fixed $l$. To see the third derivative, solve the signed finite mass system explicitly for the sixteen accelerations. Its coefficients involve at most two metric derivatives; differentiating once in material time uses at most $\gamma'''=O_M(\delta^{3/2})$. Uniform convergence of values and slopes first gives convergence of accelerations, and this differentiated equation gives convergence of their first derivatives. The varying scalar part has finite material angular degree; the fixed analytic R497 reference is common. This argument also gives $C^2$ convergence on the rest of the annulus with the one-sided endpoint conventions. The cap traces and the actual polar solutions vary continuously in their stated R484 charts.

## The finite part after solving the radial equations

Write $v_\delta$ for the actually solved field, $\eta_\delta$ for its amplitude, and $g_\delta^0$ for the metric $w_{\xi,\eta_\delta}$ *with the thin bump removed*. First evaluate the signed mean at $(v_\delta,g_\delta^0)$ and at $(v_\delta,g_\delta^0 e^{2\gamma})$ (the exponent in this notation multiplies the metric tensor). These two evaluations use exactly the same scalar, roots and finite-part counterterms. Their difference is the ordinary integral of a compactly supported density. The material formula is
$$
 \frac{Q(L+h)^2}{8\sqrt q}-\frac{w^3WV}{2\sqrt q}
       -\frac{\sqrt q}{8Q}(\partial_\theta\log W)^2,\quad
 L=-q_t/(2q),\quad Q=-wB_{\theta\theta}/\sqrt W,
$$
where $t=R-\tau$ near the northern root and $h,V$ have their R529 definitions. Put $\beta=q_t(0)>0$ for the unbumped comparison. For $d_\delta=\delta^2\psi(t/\delta)$ the leading derivative of the mean in the log-radius direction $d_\delta$ is
$$
 \delta^{-5/2}K(v_\delta,g_\delta^0)+O_M(\delta^{-3/2}),\qquad
 K(v,g)=\frac{105\langle Q_N\rangle_\theta}{256\pi\beta^{3/2}}
              \int_1^2y^{-11/2}\psi(y)\,dy .
$$
Indeed $Qq_t^2/(32q^{5/2})$ supplies this leading term by three compact integrations by parts as in [R529](R529-two-physical-annuli-prescribe-the-rotation-and-the-complete-signed-phase.md). Its coefficient errors are uniform: $Q-Q_N=O(t)$, $q/(\beta t)=1+O(t)$, and $q_t=\beta+O(t)$ in the **unbumped** metric. The lower-order terms have the uniform bounds of the same calculation since $v_\delta$ has uniform collar jets, $W>0$ and $-B_{\theta\theta}>0$. On $|\sigma|\le M\delta^{5/2}$ the integral second derivative with respect to the coefficient $\sigma$ of $d_\delta$ is $O_M(\delta^{-7/2})$: the leading density has two $q$-variations of size $O(1)$ or $q_t$-variations of size $O(\delta^{-1})$ on an interval of length $\delta$, with $q\asymp\delta$. Every other term has the same or lower cost. Consequently multiplying the first variation by $s\delta^{5/2}$ gives $sK(v_\delta,g_\delta^0)+O_M(\delta)$, including the $O_M(\delta^{3/2})$ quadratic error.

The remaining comparison changes both the solved scalar and the slow amplitude. Perform it between $(v_\delta,g_\delta^0)$ and $(v_0(\xi),g_{\xi,\eta_0(\xi)})$. At each end use its **own** true-root inward distance $t$, on the same interval $[0,T]$ in that distance. The baseline coefficient $q(t)/t$ has a uniform positive lower bound and converges in $C^2[0,T]$: it is the integral of the corresponding smooth baseline $q'$ along the aligned interval. This step never differentiates the third or fourth derivative of the thin bump. The aligned scalar collar values converge through three time derivatives with the required angular derivatives. The singular density has the form
$$ t^{-5/2}A(t)+t^{-3/2}B(t)+t^{-1/2}D(t)+t^{1/2}G(t). $$
The coefficient $A$ uses $Q$ and smooth baseline metric jets; $Q$ uses only $v,v_\tau,v_\theta,v_{\theta\theta}$. Thus $A$ converges in $C^2$. The coefficient $B$ uses the two-jet in $h$ and converges in $C^1$; $D,G$ converge uniformly. For example the leading finite part is precisely
$$
 \int_0^T\frac{A(t)-A(0)-tA'(0)}{t^{5/2}}\,dt
       -\frac23A(0)T^{-3/2}-2A'(0)T^{-1/2}.
$$
The first integral in the difference of two such expressions is bounded by $\sqrt T\|\Delta A''\|_\infty$. For the next density subtract $B(0)$ and retain $-2 B(0)T^{-1/2}$; the integral difference costs at most $2\sqrt T\|\Delta B'\|_\infty$. The remaining collar terms are integrable with a common majorant, including angular averaging. On the middle interval move the two slightly varying endpoints by a smooth change of variable that is the identity away from the collars. Ordinary uniform convergence applies there. This proves uniformly in the entire rectangle that
$$
 b_\delta(\xi,s)=b_0(\xi)+s K(v_0(\xi),g_{\xi,\eta_0(\xi)})+o_M(1).
$$
It proves continuity of $b_0$ as well. For each positive fixed $\delta$ the same separated-root formula gives continuity of $b_\delta$. Rapid oscillation of the thin metric in a high radial norm has not been assigned a vanishing finite-part cost; its finite contribution is the displayed $sK$.

## The two signs on each pair of faces

The positive continuous coefficient $K$ has a positive minimum on the compact reference graph. Choose $M>(1+\max_I|b_0-b_{\rm tar}|)/\min_I K$. For all sufficiently small $\delta$, the two $s$ faces then have strict opposite signs for $b_\delta-b_{\rm tar}$. On the two $\xi$ faces the original solved graph has strict opposite signs for $\rho_0-\alpha_{1693}$ by R567. Both physical feet converge uniformly, including their inverse maps: on a translated or linearly rescaled common turn-to-turn interval use the true square-root speeds, their uniform angular Lipschitz bounds, convergence of the simple roots, and continuity of the square root down to zero. Composition with the odd endpoint charts preserves convergence. The rotation number of the consistently lifted increasing circle map is continuous in this topology. Hence the same strict signs hold on the two $\xi$ faces uniformly for $|s|\le M$. The rectangle theorem of Poincaré and Miranda gives an interior point with both rows zero. Every point of this rectangle already solves the full radial, true cap and gauge projections.

Uniform convergence of the density, cap trace and slope primitives gives convergence of the complete weak source. The full finite-angular radial derivative at fixed $(\xi,s)$ converges in operator norm to the corresponding graph derivative: its bulk coefficients converge uniformly; the extra amplitude derivative of $\gamma''$ costs $O_M(\delta^{3/2})$; the finite-input R484 raw derivatives vary continuously. The original strict estimates $1.353920932\cdot10^{-8}$ and $2420.840826$ have slack at the two bounds in the theorem. Decreasing $\delta$ therefore preserves both displayed bounds before applying Miranda. The actual polar boundary traces may vary along this solution surface.

At the selected field the return is real analytic in material angle. The two-jet of the genuine annular field is a finite sum in the angular variable plus the fixed analytic reference, with uniform positive real $W,-B_{\theta\theta}$ on the compact negative band. Complex angular continuation of the characteristic ODE on a sufficiently narrow strip gives analytic feet with positive real derivatives. The time square root is continuous up to a turn. Since $\alpha_{1693}$ is a quadratic irrational it has bounded partial quotients and belongs to Herman's class. Yoccoz's global theorem gives an analytic orientation-preserving conjugacy. Choose its constant so that the southern reflection is $x\mapsto-x$; a reversing involution for an irrational rigid rotation must be a reflection. With $f_+$ the positive foot, define $H_N=H_S\circ f_+^{-1}+\omega/2$ in angle units with signed rotation increment $\omega$. From $R=I_S f_+^{-1}I_N f_+$ it follows that $H_N I_N=-H_N$. These are actual odd analytic endpoint labels. This qualitative construction supplies no numerical strip or derivative constants. [J.-C. Yoccoz, *Analytic linearization of circle diffeomorphisms*, Theorem 1.4 and §2.5](https://doi.org/10.1007/978-3-540-47928-4_3)

For the arithmetic assertion write $H=j(j\alpha-t/2)$ for odd $t$. As in R515,
$$ 1693t^2+4456jt+2932j^2=-24\sqrt3\,H+6772H^2/j^2.$$
If $j\ge200$ and $|H+.7|\le.09859346$, the right side lies strictly between 25 and 37. The form is $1\bmod4$ and its residue modulo 9 is a square, excluding all integers in that open range. For $j<200$ check $|t|\le2j+3$ by integer interval arithmetic. The cubic lower sine estimate gives a weighted chord above $.67968047$ for those modes, with limiting index seven. For $j\ge200$, monotonicity of $j\sin(\pi d/j)$ in $j$ gives the uniform bound in the theorem. These are arithmetic prices for the signed diagonal model. The full off-diagonal wave operator, the auxiliary-coordinate elimination at a full solution, and the remaining nonlinear angular equations still require their own analysis.

[Directed arithmetic](../notes/2026-12-07-e68bc6c3-R568-exact-phase-arithmetic.mjs) · [Short receipt](../notes/2026-12-07-e68bc6c3-R568-exact-phase-arithmetic-receipt.json)
