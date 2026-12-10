# Finite convex rolling tests for an arbitrary three-component displacement

Let $F:M\to\mathbb R^3$ be a $C^2$ embedding of a compact closed surface, with $T=dF$, $G=T^TT$, and any local unit normal $n$. Consider the new position $F'=F+Z$ for an arbitrary $C^2$ vector field along $F$. Fix $r>0$ and $\alpha>0$. The following tests are convex in the position, first derivatives and second derivatives of $Z$. If $Z$ depends linearly on coefficients, each individual test is a second-order cone on those coefficients.

## Distinct ordered material points

For $p\ne q$ put $d=F(q)-F(p)$, $w=Z(q)-Z(p)$, $a=G_p^{-1}T_p^Td$, and $d_\perp=d-T_pa$. Impose
$$
 2r\,|d_\perp+w-dZ_p(a)|\ \le\ \alpha\bigl(|d|^2+2d\cdot w\bigr). \tag{1}
$$
The right side being nonnegative gives $d\cdot(d+w)\ge |d|^2/2$. In particular the new chord has length at least half the old length. At any regular new foot, its normal annihilates $(T_p+dZ_p)a$, so
$$
 2r\,|n'_p\cdot(d+w)|\le\alpha |d+w|^2.
$$
The two squared lengths on the right differ by the nonnegative $|w|^2$ before multiplication by $\alpha$. The reversed ordered pair has its own test.

If (1) holds for every distinct ordered pair, the chord lower bound gives global injectivity and, by a limit along each material tangent, $G'\succeq G/4$. The new position is therefore an embedding. At a nearest point $F'(p)$ to a point in space with positive distance below $r/\alpha$, write that point as $F'(p)+sn'_p$. For any other $q$ the difference of squared distances is at least
$$
 (1-|s|\alpha/r)|F'(q)-F'(p)|^2>0.
$$
Thus the reach is at least $r/\alpha$. This conclusion requires the complete pair set. A finite set proves exactly the tested chord inequalities.

## The limiting curvature cone

Use the Levi–Civita connection of the original $G$ and its original second fundamental form $II$. For a material direction $v$ write $T_v=dF(v)$, $Z_v=dZ(v)$ and impose
$$
 r\,|II(v,v)n+\nabla^2_G Z(v,v)|
 \ \le\ \alpha\bigl(G(v,v)+2T_v\cdot Z_v\bigr). \tag{2}
$$
The vector inside the norm is the old covariant Hessian of $F'$. Its new normal component is $II'(v,v)$. Hence (2) bounds $r|II'(v,v)|$ by $\alpha G'(v,v)$. If it holds in all directions it gives both focal bounds, and $|T_v+Z_v|\ge |T_v|/2$ gives regularity. Along a $G$-geodesic from $p$ with initial velocity $v$, divide (1) by the squared material parameter and take its limit. The original chord projection and the displaced residual give precisely (2). At zero displacement, both (1) and (2) evaluate the original normal magnitudes exactly. The vector norm introduces excess at a finite displaced state when its residual has a component in the new tangent plane.

An optional smaller bound is available if $\|dZ_pG_p^{-1/2}\|_{\rm op}\le\tau<1$ is already enforced. The identity $n'^T(T_p+dZ_p)=0$ gives $|(T_pG_p^{-1/2})^T n'|\le\tau$. For either residual vector $h$ in (1) or (2), one may therefore replace $|h|$ by $|n\cdot h|+\tau|(I-nn^T)h|$. With fixed $\tau$ this is convex. Another convex representation minimizes $|h-T_pb|+\tau |b|_{G_p}$ over a free material vector $b$. Indeed $n'\cdot T_pb=-n'\cdot dZ_pb$. Taking $b=0$ recovers the original norm, so this latter bound can only improve either test. At zero displacement the original residual is normal and both values agree.

A fixed comparison metric $H$ gives another sufficient construction. If $G'\succeq (1-\epsilon)H$, the condition $r|\nabla^2_H F'(v,v)|\le(1-\epsilon)H(v,v)$ implies both true focal bounds, because its new normal projection is still $II'(v,v)$. The left side is a norm of a linear operation on $F'$. At an exact isometry the vector is already normal, and the same condition at $\epsilon=0$ is the true focal test. At a merely approximate metric match its tangential part may be large. For a comparison induced by a $C^2$ initial immersion $X_0$, the needed connection follows from $\Gamma_{ij}=H^{-1}(dX_0)^T\partial_{ij}X_0$ in the shared material chart.

## All material directions at a fixed foot

Set $D=\alpha(G+2\,\mathrm{sym}(T^TdZ))$ and let the three real quadratic forms $Q_j$ be the components of $r(II\,n+\nabla^2_G Z)$. For $v$ define
$$
 P(v)=
 \begin{pmatrix}
 D(v)+Q_3(v)&Q_1(v)-iQ_2(v)\\
 Q_1(v)+iQ_2(v)&D(v)-Q_3(v)
 \end{pmatrix}.
$$
Here each form is evaluated twice on $v$. Its two eigenvalues are $D(v)\pm|Q(v)|$. Write $P(v)=P_{11}v_1^2+2P_{12}v_1v_2+P_{22}v_2^2$. With $C=(P_{11}+P_{22})/2$ and $B=(P_{11}-P_{22})/4-iP_{12}/2$, condition (2) in every direction is equivalent to existence of a $2\times2$ Hermitian $X$ such that
$$
 \begin{pmatrix}X&B\\B^*&C-X\end{pmatrix}\succeq0. \tag{3}
$$
Indeed the trigonometric matrix at $v=(\cos\theta,\sin\theta)$ is $C+e^{2i\theta}B+e^{-2i\theta} B^*$. A block Gram matrix in (3) gives its positivity by evaluation. Conversely the cone represented in (3) is closed: if $(C,B)$ converge, the possible $0\preceq X\preceq C$ remain bounded. Its dual consists of positive block matrices with equal diagonal blocks $H$ and off-diagonal block $A$. On the support of $H$, $H^{-1/2}AH^{-1/2}$ is a contraction. Extend it to a finite-dimensional unitary dilation and compress its spectral projections back to that support, multiplying on both sides by $H^{1/2}$. This writes $H=\sum_j M_j$ and $A=\sum_j z_jM_j$ with $M_j\succeq0$ and $|z_j|=1$. Every dual test is consequently a sum of traces of the pointwise nonnegative trigonometric matrix against positive weights. Finite-dimensional separation proves (3).

A numerical exchange can use the binary quartic $D^2-\sum_j Q_j^2$ once $D$ is positive semidefinite. Put $p(x)=D(1,x)^2-\sum_j Q_j(1,x)^2$. Extreme values on the material unit circle occur at $(0,1)$ or at real roots of $(1+x^2)p'(x)-4xp(x)$, a polynomial of degree at most four. The identically zero derivative gives a constant normalized value. A floating root calculation supplies candidate directions. A directed polynomial check is required to certify a strict margin.

## Interpolating actual physical coefficients

At a fixed intermediate time, freeze its actual base position, material map and basis. If the new displacement is a convex combination of two coefficient increments and both **full** endpoint increments satisfy (1) or (2) on these same intermediate-time data, the interpolated displacement satisfies that test by convexity. If only the endpoint times were tested, the assertion need not follow. The same argument applies to multiplying a displacement by a scalar between zero and one when the zero displacement satisfies that instance.

The [registered fifth-waist cap construction](R940-the-attained-fifth-waist-and-the-terminal-marked-waist-give-a-complete-embedded-reference-movie-for-one-fixed-initial-metric.md) uses these conditions together with its fixed material chord windows. Its finite work stations still require independent searches and continuous geometric certification.
