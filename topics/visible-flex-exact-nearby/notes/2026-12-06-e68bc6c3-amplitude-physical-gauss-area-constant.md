# An exact scalar-constant elimination for the physical Gauss area row

Let $F(v)=\det_g(\nabla^2v-g)-K(2v-|\nabla v|_g^2)$ on an oriented R487 annulus with the fixed metric $g=w^2(d\tau^2+d\theta^2)$, $u=w_\tau/w$ and $k=-u_\tau=w^2K$. Let $p=v_\tau$ and $a=v_\theta$. Angular brackets denote the full material-circle average. For the R497 input all functions have threefold periodicity and are integrated over a circle of length $2\pi$ in $\theta$.

The unique physical constant giving **zero signed annular Gauss area residual** is
$$ c_F(v)=\frac{\int_{\rm ann}F(v)\,dA}{4\pi(u_S-u_N)}.$$
This follows from $F(v+c)=F(v)-2Kc$ and $\int K\,dA=2\pi(u_S-u_N)$. The two exact positive caps selected by the Dirichlet traces $v+c$ contribute zero Gauss residual even when the cut normal-time derivatives do not match. Equality of the rotation-shooting constant and this area constant is a further coupled condition on the field and metric. Vanishing of this one area row alone gives no pointwise Gauss equation.

For the [final 7232-node state](../results/R497-a-continuous-complete-angular-residual-for-the-final-physical-scalar.md), the true outward slopes of the two end cuts exceed $.9997$. Hence $u_S-u_N>1.9994$. The $w<1.722$ bound on the defining metric bridge and monotonicity on each exterior positive polar branch give the same global upper bound. Using $\int\sup_\theta|F|\,d\tau<1.004316869\,10^{-9}$ gives
$$ |c_F| < {1.722^2\over2(1.9994)}\,1.004316869\,10^{-9} < 7.44745\,10^{-10}. $$
If the physical angular average is computed from the true Möbius coefficients $F_0+\sum_{j=1}^{194}F_j\cos(jy)$, its exact value is $F_0+\sum_j(-a_{\rm warp})^j F_j$. In fact the analytic automorphism $(z-a_{\rm warp})/(1-a_{\rm warp}z)$ has value $-a_{\rm warp}$ at zero, where $z=e^{3i\theta}$. There is no alias or unmeasured high angular harmonic in this row.

## A first-derivative volume identity

For a smooth field on any surface of dimension two,
$$
 {\rm div}\{(\Delta v)\nabla v-\nabla^2v(\nabla v,\cdot)^\sharp\}
 =(\Delta v)^2-|\nabla^2 v|^2-K|\nabla v|^2
 =2\det_g(\nabla^2v)-K|\nabla v|^2.
$$
The first identity follows by differentiating in an orthonormal normal frame and commuting the two covariant derivatives of $\nabla v$. Also $\det_g(\nabla^2v-g)=1-\Delta v+\det_g(\nabla^2v)$. Integrating and using the boundary normal and tangent in the conformal metric gives
$$
 \frac1{2\pi}\int_{\rm ann}F(v)\,dA
  =\int_S^N\left[w^2-2k\langle v\rangle+\tfrac32 K\langle p^2+a^2\rangle\right]d\tau
          +\Phi(N)-\Phi(S),
$$
$$
 \Phi(t)=\left\langle\frac{p\,v_{\theta\theta}}{w^2}
                   +\frac{u(p^2+a^2)}{2w^2}-p\right\rangle .
$$
Indeed the outward boundary integrand before its angular integration by parts is $\pm[(p v_{\theta\theta}-a p_\theta+u(p^2+a^2))/(2w^2)-p]$. The sign follows the orientation of the terminal minus the initial boundary. All volume terms involve at most first scalar derivatives.

At a cut take the same outward or global material clock for both the annular and the cap derivative, with values $p,P$. If the two scalar Dirichlet traces agree, then the signed interface formula is exactly
$$ \Phi_{\rm ann}-\Phi_{\rm cap}
 =\left\langle (p-P)\frac{C_{\rm ann}+C_{\rm cap}}{2}\right\rangle,\qquad
 C=\frac{v_{\theta\theta}+u v_\tau}{w^2}-1 .$$
It includes the angular mean and every nonconstant normal-time discrepancy. For a genuine closed common trace both interfaces cancel. The caps at their regular poles have zero limiting flux by smoothness, or directly by integrating the bounded divergence over the vanishing geodesic disk.

Consequently on a fixed smooth closed sphere
$$
 \int F(v)\,dA={\rm area}-2\int K v\,dA+\tfrac32\int K|\nabla v|^2\,dA .
$$
The operator that sends $v$ to $v+\int F(v)dA/(2\int KdA)$ is an exact projection onto the single zero-area row, and it is invariant under adding constants to its input. Its scalar differential uses only $\int K[-2\zeta+3\langle\nabla v,\nabla\zeta\rangle]\,dA$. After division by $2\int KdA$, the exact remainder is $3\int K|\nabla\zeta|^2dA/(4\int KdA)$. On an annulus the explicit cut fluxes must be retained. The closed identity gives no permission to insert false common normal data into a trial.

The finite change in the two true caps under $v\mapsto v+c$ is priced over the whole physical shooting interval in the [two-cap trace calculation](2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md).

For a compact real metric parameter $\lambda$ with $\log w_\lambda=\log w+\lambda h$, neither the two cut fluxes nor $u_S-u_N$ change at fixed $v$. In the volume integral simply replace $w^2$ by $e^{2\lambda h}w^2$ and $k$ by $k-\lambda h''$. With $T=\langle p^2+a^2\rangle$ this gives the exact derivative
$$ c_F'(0)=\frac1{2(u_S-u_N)}\int_S^N\{ h(2w^2-3kT/w^2)+h''(2\langle v\rangle-3T/(2w^2))\}\,d\tau.$$
This supplies the mean component of a physical two-control system if the phase component is solved in the same variables. Its sign has not been assumed. [Rational area price and elementary checks](2026-12-06-e68bc6c3-amplitude-physical-gauss-area-constant.mjs) · [Calculated bound](2026-12-06-e68bc6c3-amplitude-physical-gauss-area-constant-receipt.json)

The original [whole-annulus operator receipt](2026-12-06-e68bc6c3-R487-low-schur-bidirectional-operator-receipt.json) gives the physical curvature upper price $9.550000000000038+.030109176640969213<9.582$. The [complete residual forcing estimate](2026-12-06-e68bc6c3-R497-complete-physical-forcing-norms.md) uses the same bound. Thus on every point of both-cut annulus
$$ |F(v+c)|<1.884828\,10^{-9}+19.164|c|. $$
In particular it is below $1.936\,10^{-7}$ throughout the full physical shooting window and below $1.617\,10^{-8}$ at $c_F$. These statements follow from the directed R497 residual and the exact constant column; they require no repetition of that residual computation.