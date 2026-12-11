# A same-boundary test for the developed normal and mixed derivative of a positive cap

The cap is the material disk of R1878, with the fixed Dirichlet height prescribed there. Its true upper-graph height is denoted by $Z$. This page gives scalar and two-by-two inequalities involving an approximate height $z$, the original metric $g$ and the boundary data. When verified they enclose the actual transverse derivative, its angular derivative, and the developed boundary shape operator. No assumption on the unknown largest eigenvalue of the true Hessian enters the test.

## Concave branch and the first comparison

On the disk put $Hf=\nabla^2_g f$. In a given frame let $J=K\det g>0$ and let
$$
 \mathcal F(f)=\det Hf+J(|df|_g^2-1).
$$
The negative Hessian of the exact solution is positive definite and $\mathcal F(Z)=0$. Work in any smooth interior chart or, off the pole, the material frame $(\partial_r,r^{-1}\partial_q)$, relative to the material radius $r=1/G_{\rm meridian}$. The determinant and $J$ must use the same frame. All functions and comparison inequalities extend in regular Cartesian coordinates to the center. Impose $z=Z$ on the entire boundary, $-Hz>0$, and write $\epsilon=\|\mathcal F(z)/J\|_\infty$. Set
$$
 E(v)=\det Hv/J+|dv|_g^2,\qquad
 E'_z(v)=\operatorname{cof}(Hz):Hv/J+2\langle dz,dv\rangle_g.
$$
In dimension two $E(z+av)=E(z)+a E'_z(v)+a^2 E(v)$ exactly. Choose $B\ge0$ with $B=0$ on the circle. If $E'_z(B)\ge l>0$, $|E(B)|\le M$, $a l-a^2M>\epsilon$, and $-H(z\pm aB)>0$, then
$$
 z-aB\le Z\le z+aB,\qquad |D(Z-z)|\le a\,DB\quad\text{on the boundary}.
$$
Here $D$ is the inward unit conormal regarded as a tangent vector. At a positive interior maximum of a proposed lower comparison minus $Z$, the gradients agree and the negative Hessian of the lower comparison dominates that of $Z$. This gives $E\ge1$ at the maximum, contradicting its strict upper bound below one. The upper comparison follows at an interior minimum with the inequalities reversed. Dividing the two inequalities along an inward curve gives the boundary derivative estimate, with equality of the tangential derivatives from the Dirichlet condition.

For a constructive choice, use $B=B_\eta=(1-\exp(-\eta(1-\rho^2)))/\eta$, $\rho=r/r_{\rm rim}$, with the continuous value at $\eta=0$. At the pole $d(1-\rho^2)=0$ and $H(1-\rho^2)$ is negative definite. Off the pole its gradient never vanishes. In $H B_\eta=e^{-\eta(1-\rho^2)}[H(1-\rho^2)-\eta\,d(1-\rho^2)^{\otimes2}]$ the last term makes a strictly positive contribution to $E'_z B_\eta$, since the cofactor of $Hz$ is negative definite. The center has a fixed neighborhood of positivity for the term after the positive exponential is factored out. Compactness away from it gives some finite $\eta$ with $l>0$. All constants in an actual calculation must be evaluated on its input.

Write $\delta=a\sup B$ and $\delta_b=a\sup_{\partial}DB$. If $L=\sup\|Hz\|_g$, then for every length $s>0$ the gradient satisfies
$$
 |dZ-dz|_g\le e_*=\max(2\delta/s+Ls/2,\ \delta_b+Ls)
$$
on the whole disk. Follow a unit geodesic in either sign for length $s$ or until it first hits the boundary. For a full segment use concavity of $Z$ and its two endpoint error bounds to compare its initial derivative to the secant of $z$. If it first meets the circle, use the derivative of $Z$ there, known to within $\delta_b$ in every tangent direction, and monotonicity of the geodesic derivative of $Z$. Parallel transport permits comparison of the derivative of $z$ with its derivative at the starting point at cost at most $Ls$. These two alternatives give both sides of the displayed bound in each unit direction. A second bound follows from $\nabla |dZ|^2=2HZ(\nabla Z,\cdot)$. Its maximum occurs on the circle, since the negative-definite Hessian makes every interior critical point of this squared norm have zero gradient of $Z$.

## Boundary mixed derivative without an a priori true Hessian bound

In the normalized polar frame let $T=\partial_q$. It commutes with both frame vectors and with the flat polar connection. Write $Hf=H^{\rm flat}f-\Gamma(df)$ and $\Gamma_q=T\Gamma$ for the true connection correction in this frame. The polar rotation field is smooth and tangential to the disk boundary. Put
$$
 w=Z-z,\quad v=Tw,\quad p=dZ,\quad p_0=dz,\quad
 X_0=-Hz,\quad C=\operatorname{cof}(-HZ),\quad d=\det C=J(1-|p|_g^2).
$$
Both $v$ and $w$ vanish on the entire boundary. The linearized operator at $Z$ is $L_Z f=-C:Hf+2J\langle p,df\rangle_g$. Differentiating the equation along $T$ gives
$$
 L_Z v=C:M(p)+r(p),\qquad
 M(p)=H(Tz)-\Gamma_q(p),\qquad
 r(p)=(TJ)(1-|p|_g^2)-J(Tg^{-1})(p,p)-2J\langle p,d(Tz)\rangle_g .
$$
Indeed $H(TZ)=T(HZ)+\Gamma_q(p)$. The following further exact identity prevents an order-one loss from an unknown trace-free part of $HZ$:
$$
 L_Z(-w)=C:X_0-2J(1-\langle p,p_0\rangle_g).
$$
It uses $C:(-HZ)=2d$ and the true equation.

Choose $\mu>0$, $b>0$. Check the following inequalities at each point for all covectors $p$ in the enclosure above, and for both signs:
$$
 A_\pm=\mu X_0-bHB\pm M(p)>0 ,
$$
$$
 2\sqrt{J(1-|p|_g^2)\det A_\pm}
 +2bJ\langle p,dB\rangle_g
 -2\mu J(1-\langle p,p_0\rangle_g)\pm r(p)>0 .
$$
Restrict the covectors also by the proved upper bound for $|p|_g$ from the circle. Since $C:A_\pm\ge 2\sqrt{\det C\,\det A_\pm}$, these conditions imply $L_Z(bB-\mu w\pm v)>0$. A negative interior minimum contradicts the negative-definite principal coefficients after the gradient term vanishes. The two comparison functions therefore have nonnegative inward derivative:
$$
 |D(Tw)|\le b\,DB+\mu |Dw|\quad\text{on the circle}.
$$
Although $HZ$ has been eliminated from the verification, this calculation applies to the actual solution, not to a linearized approximation. On the circle $D=-(\partial_r-(g_{rv}/g_{vv})r^{-1}\partial_q)/a_0$, $a_0=\sqrt{g_{rr}-g_{rv}^2/g_{vv}}$. Since $Tw=0$ there, $[T,D]w=-(T\log a_0)Dw$. With boundary arclength derivative $\partial_s=T/(r_{\rm rim}\sqrt{g_{vv}})$ this gives
$$
 |(Dw)_s|\le
 \frac{b\,DB+(\mu+|T\log a_0|)|Dw|}{r_{\rm rim}\sqrt{g_{vv}}}.
$$

Here is why the sufficient test can improve as the residual decreases. Suppose a family of approximate heights has uniform positive margins for $X_0$, $J$, $1-|p_0|^2$, and $E'_zB$, with a fixed smooth $B$ and bounded third-order quantities appearing above. Taking $a=O(\epsilon)$ and $s=\sqrt{\epsilon}$ gives $|p-p_0|_g=O(\sqrt{\epsilon})$. Write $u=\sqrt{1-|p|^2}$ and $u_0=\sqrt{1-|p_0|^2}$. The order-$\mu$ difference between twice the square root above and the negative drift term is
$$
 2\mu\sqrt{d\,\det X_0}-2\mu J(1-\langle p,p_0\rangle_g)
 =-\mu J\bigl(|p-p_0|_g^2+(u-u_0)^2\bigr)+O(\mu\epsilon).
$$
This follows by replacing $\det X_0/J$ by $u_0^2$ at a bounded cost and expanding the squared distance of two unit lifts. For a matrix $H$ with bounded entries,
$$
 2\sqrt{\det(\mu X_0+H)}
 =2\mu\sqrt{\det X_0}+\sqrt{\det X_0}\operatorname{tr}(X_0^{-1}H)+O(\mu^{-1})
$$
uniformly on that compact set of positive $X_0$. At $p=p_0$ the bounded trace contribution plus the bounded drift equals $bJ E'_z B\mp T\mathcal F(z)$; this follows by differentiating $\mathcal F(z)$, including $TJ$. The errors at $p$ are $O(\sqrt{\epsilon})$ for bounded $b$. Thus $\mu=\epsilon^{-1/2}$ and $b=C_1(\sqrt{\epsilon}+\|T\mathcal F(z)\|_\infty)$ with a sufficiently large fixed $C_1$ satisfy the inequalities for small positive residual and small tangential residual derivative. This is a consistency statement; the finite pointwise checks above avoid choosing an unstated numerical constant.

## Developed rim

Let $k_g$ denote the geodesic curvature with inward conormal $D$. The boundary function, its unit arclength derivative $Z_s$ and its ordinary second arclength derivative $Z_{ss}$ are fixed exactly. Write $A=1-Z_s^2$, $p_z=\sqrt{A-Z_D^2}>0$. If $\theta$ is the horizontal tangent angle then
$$
 \theta_s=\frac{k_g A-Z_{ss} Z_D}{p_z A},
 \qquad \frac{\partial\theta_s}{\partial Z_D}=
 \frac{k_g Z_D-Z_{ss}}{(A-Z_D^2)^{3/2}} .
$$
Integrating the angle and horizontal speed $\sqrt A$ bounds the actual planar trace in any one common rigid normalization. For $N$ the upward unit normal and $II=N\cdot\nabla dF$, its tangent and mixed coefficients in the orthonormal frame $(\partial_s,D)$ are
$$
 II_{ss}=(Z_{ss}-k_g Z_D)/p_z,\qquad
 II_{sD}=((Z_D)_s+k_g Z_s)/p_z .
$$
The second formula uses $\nabla_{\partial_s}D=-k_g\partial_s$. On the definite patch $II_{ss}<0$ and $II_{DD}=(K+II_{sD}^2)/II_{ss}$. The two scalar comparison tests therefore control the entire true second form on the rim. The actual sphere still requires the inner annulus to match this developed boundary through its full fixed material metric.
