# R2417. Curvature and a transverse transition impose opposite finite wavelength constraints

Fix a genuine asymptotic chart $(u,v)$ on a $C^3$ negative-curvature carrier $F$, with carrier metric $g$, reference metric $G$, and mixed second-form coefficient $b\ne0$. In the R2238 physical wave write $r_1=hA,r_2=hB$ for the square roots of its ideal physical energies. Take the positive-Jacobian branch. The following tests concern the whole two-phase torus at each slow material point. They give independent necessary conditions from the actual curvature and the cubic odd metric price in R2413. Finite curvature and fifth-order debts are included explicitly.

**Curvature.** Suppose throughout the fast torus at a slow point that $\|g_Y-g\|_g\le\delta$, $\max|\kappa(Y)|\le\kappa$, and that the error between the leading second form $B+D_y^2W$ and the true normal numerator $J_Y\mathrm{II}_Y$ is at most $E_{\rm II}$ in the $g$-spectral norm. Here $J_Y=\sqrt{\det(g_Y)/\det(g)}$, with consistent normal orientation. Define $k=\kappa(1+\delta)^2+E_{\rm II}$, $\gamma=g^{-1}(du,du)$, $e=(du)^\sharp/\sqrt\gamma$, $k_0=B(e,e)$, and $a=\sqrt2|r_1|/h$. Then
$$
 h\ \ge\ { |r_1|\over\sqrt2\,k}\left(\gamma+\sqrt{\gamma^2+k^2/b^2}\right).
$$
When $k>|k_0|$ the sharper one-direction bound is
$$
 h\ \ge\ \sqrt2 |r_1|\max\left\{ {\gamma\over k+k_0}-{1\over2b},
                       {\gamma\over k-k_0}+{1\over2b}\right\}.
$$
The test for $r_2$ uses $dv$. The true two-wave nonfolding condition independently gives $h>(|r_1|+|r_2|)/(\sqrt2 |b|)$.

Indeed, $J_Y\le 1+\delta$ and $g_Y\le(1+\delta)g$, so the leading second form has $g$-spectral norm at most $k$. Choose the second phase with slope derivative zero and the first with slope derivatives $x=+a,-a$. The R2238 Hessian formula gives respectively
$$
 B-{2bx\over 2b+x}\,du^2.
$$
Half the norm of their difference is exactly $\gamma a/(1-a^2/(4b^2))$. This proves the first bound. Evaluating both forms on $e$ and retaining the signed carrier curvature proves the second. If $k=|k_0|$ and $r_1\ne0$, the two forms straddle $k_0$ strictly, which is already infeasible.

**Transition through several observations.** Let $p_i$ lie on a connected $u$-level segment, in increasing $v$. Let $H$ be the tensor to be supplied by the two ideal positive energies and an arbitrary signed multiple of $B$. Suppose their relative spectral fitting error is at most $\eta$ at the observations, and take a nonnegative root $r_1$. Set
$$
 T_i=\sqrt{|K_i|}H_{11}(p_i),\quad w_i=\sqrt{|K_i|}G_{11}(p_i),\quad
 L_i=\sqrt{\max(0,T_i-\eta w_i)},\quad U_i=\sqrt{T_i+\eta w_i}.
$$
A negative upper radicand makes the observations infeasible. Testing $\partial_u$ gives $|K_i|^{1/4}r_1(p_i)\in[L_i,U_i]$, independently of the chosen slow normal height. A prescribed zero, for example the actual outer edge of a taper, may be imposed by setting $L_i=U_i=0$.

Let $M(v)>0$ bound the dual norm of the first R2413 tent stress for the admissible fast amplitudes, with the reference $G(v)$ at that point. Define
$$
 d_{ij}=\left|\int_{v_i}^{v_j} M(v){|K(v)|^{1/4}\over |b(v)|}\,dv\right|,
 \quad \Lambda=\max_{i\ne j}{(L_i-U_j)_+\over d_{ij}}.
$$
If the odd metric residual after any frozen periodic linearized correction is at most $\epsilon$ throughout the segment, and $h^5\|R_5\|_G\le Q_5$, then
$$
 4\sqrt2\,h^2\Lambda\ \le\ \epsilon+Q_5 .
$$
For fixed $M,\eta$ and root intervals, this is the sharp one-dimensional cost. With $s(v)=\int^v M|K|^{1/4}/|b|$, the R2378 Codazzi formula and R2413 give $|d(|K|^{1/4}r_1)/ds|\le(\epsilon+Q_5)/(4\sqrt2 h^2)$. Conversely the nonnegative function $\max(0,\max_i[L_i-\Lambda |s-s_i|])$ is $\Lambda$-Lipschitz and satisfies every interval. Smooth functions realize the same infimum with arbitrarily small relaxation of the interval endpoints. This proves sharpness only for these scalar necessary observations. The full metric and the other stress can impose additional costs.

The interval test also allows an amplitude of either sign by using its absolute value in the necessary bound. For a prescribed uniform $M$ and $Q_5$, any $\Lambda>0$ gives $h\le\sqrt{(\epsilon+Q_5)/(4\sqrt2\Lambda)}$; combine this with the curvature lower bound at every observed point. When the allowed stress norm or the fifth-order remainder varies with $h$, the unrearranged inequality applies at each candidate $h$. In the numerical use of these conditions the ideal fitting error $\eta$, actual odd residual, metric distortion, normal-numerator error, and fifth-order term require their own budgets. Finite observations or a failed frozen wave template cannot by themselves rule out other physical deformations.
