# A fixed regular correction of the polar material chart and its exact Gram error

**Proved.** This note concerns the finite-error material charts for the [area-potential formulations](R940-the-common-cap-metric-follows-from-the-area-potential-norm-and-gaussian-curvature.md). An approximate gradient registration can have a nonuniform limiting angle at its pole. Leaving that angle unchanged can destroy differentiability of the material map.

Write the physical cap as $X(a,u)$ and its potential as $\Phi(a,u)$, with $\Phi_u>0$ away from the pole. Let $f=\Phi$, let $u=U(f,a)$, and put
$$
 E=|X_a|^2,\quad F=X_a\cdot X_u,\quad G=|X_u|^2,\qquad
 Z=G\Phi_a^2-2F\Phi_a\Phi_u+E\Phi_u^2.
$$
Define
$$
 Q=\frac{Z}{EG-F^2},\qquad
 H=\left|X_a-\frac{\Phi_a}{\Phi_u}X_u\right|^2,\qquad
 v=\frac{G\Phi_a-F\Phi_u}{Z}.
$$
Every quantity on the right is evaluated at the actual point $(a,U(f,a))$. The physical gradient registration satisfies
$$
 \frac{\partial a_{\rm flow}}{\partial f}
 =v(f,a_{\rm flow}),\qquad
 a_{\rm flow}(0,\theta)=\theta/w,
$$
where $w=\pi/4$ for the current physical angular coordinate. A time-dependent material phase is included by replacing $\theta$ with $\theta+\gamma(t)$.

## The pole correction

Use the fixed material radius
$$
 r=\sqrt{2(A-f)}.
$$
For the current physical bases, with $\rho=1-u$, the pole expansions have the form
$$
 X_{\rm horizontal}=L\rho\,n(wa)+O(\rho^3),\qquad
 X_{\rm normal}=z_0+\rho^2P_2(a)+O(\rho^3),
$$
$$
 \Phi=A-\tfrac12L^2\rho^2+O(\rho^4).
$$
Here $P_2$ is a quadratic form evaluated on the unit tangent direction. The remainders have the corresponding radial and angular derivative bounds through order two. Finite radial splines and angular trigonometric functions in the present scripts supply these bounds at their prescribed pole jets.

Factoring the powers of $\rho$ from the formula for $v$ gives a bounded function with bounded angular derivatives near the pole. Therefore
$$
 a_{\rm flow}(r,\theta)=a_0(\theta)+O(r^2),
$$
with the corresponding radial and angular derivative bounds. The angle is understood as a lift of its degree-one circle map. Let
$$
 c=\frac{1}{2\pi}\int_0^{2\pi}
       \left(a_0(\theta)-\frac{\theta}{w}\right)d\theta,\qquad
 d_0(\theta)=a_0(\theta)-\frac{\theta}{w}-c.
$$
Take one fixed smooth radial function $\chi$, equal to zero for $r\le r_*/2$ and to one for $r\ge r_*$, with $r_*>0$ fixed throughout refinement. Set
$$
 a(r,\theta)=a_{\rm flow}(r,\theta)
              -(1-\chi(r))d_0(\theta).
$$
Near the pole this is
$$
 a(r,\theta)=\theta/w+c+O(r^2).
$$
Substitution in the physical expansions gives a linear horizontal tangent map, a true quadratic normal term, and a remainder of order three with the required derivative bounds. Hence the material position map is $C^2$ at the pole. Away from the pole it remains a coordinate map whenever $a_\theta>0$. This inequality is checked on the actual corrected chart. It follows for sufficiently small $d_0'$ if the original angular derivative has a positive margin.

The correction leaves the waist registration unchanged. If the exact common-metric equations hold, their pole isometry implies $a_0(\theta)=\theta/w+c$. Thus $d_0=0$ and the correction vanishes identically. It introduces no fixed-radius strain in the exact limit. Uniform two-jet convergence of $d_0$ to zero makes this correction converge to the original exact chart with the same cutoff radius.

The additive constant $c$ is retained because a constant rotation of the pole tangent plane is smooth. Without an imposed mirror or frame normalization, exact isometry need not force $c=0$.

## The exact relative Gram tensor

At the corrected angle define
$$
 b=a_r+r\,v(f,a),\qquad f=A-r^2/2.
$$
Orthogonal decomposition into the gradient direction and the tangent direction to a level set gives
$$
 g^{\rm induced}_{rr}=\frac{r^2}{Q}+Hb^2,\qquad
 g^{\rm induced}_{r\theta}=Ha_\theta b,\qquad
 g^{\rm induced}_{\theta\theta}=Ha_\theta^2.
$$
To verify it, the derivative at fixed angle has normal-to-level component of squared length $r^2/Q$. Its tangential component is cancelled by the angular velocity $-rv$. The remaining tangential velocity is exactly $b$.

The reference metric is
$$
 g^{\rm target}_{rr}=\frac{r^2}{W(f)},\qquad
 g^{\rm target}_{\theta\theta}=W(f),\qquad
 g^{\rm target}_{r\theta}=0.
$$
Consequently the normalized difference is the symmetric matrix
$$
 \begin{pmatrix}
  W/Q+WHb^2/r^2-1 & Ha_\theta b/r\\
  Ha_\theta b/r & Ha_\theta^2/W-1
 \end{pmatrix}.
$$
If its entries are $\alpha,\beta,\gamma$, its exact spectral norm is
$$
 \frac12\left(|\alpha+\gamma|
       +\sqrt{(\alpha-\gamma)^2+4\beta^2}\right).
$$
These formulas include the transition where $\chi$ varies. At the pole they are interpreted through the regular expansions. The resulting first-order metric is Euclidean on both sides, and the normalized difference tends to zero there.

This supplies a direct test of the requested metric error for the actual $C^2$ material maps. A small scalar norm or Gaussian residual alone does not replace it. Whole-domain and whole-time bounds on this expression, positivity of $a_\theta$, and the independent physical embedding and reach checks remain required.
