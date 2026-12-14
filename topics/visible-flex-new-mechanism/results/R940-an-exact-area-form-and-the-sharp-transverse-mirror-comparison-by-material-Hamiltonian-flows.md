# An exact area form and the sharp transverse mirror comparison by material Hamiltonian flows

## A simultaneous prescription

**Proved.** Suppose $g_t$ are metrics on the round material sphere invariant under the three coordinate reflections, continuous in spatial $C^{1,\alpha}$ over a compact time interval for some $0<\alpha<1$. Let their total area be a common number $A$. Write
$$
            \omega=\frac{A}{4\pi}\,dA_{\rm round}.
$$
As in the [mirror comparison](./R940-sharp-common-spectrum-on-all-three-mirrors-and-physical-arc-lengths-after-arbitrary-material-changes.md), let $E$ be the union of the three fixed circles, cut at their six crossings into twelve edges of lengths $L_e(t)$ with maxima $A_e$ and minima $B_e$.

One can choose equivariant material diffeomorphisms $\Phi_t$ fixing the six crossings, continuous in spatial $C^2$, and one smooth metric $h$ so that
$$
         dA_{\Phi_t^*g_t}=dA_h=\omega
$$
everywhere, at all times. Subject to this condition, the **infimum** of the worst full two-dimensional relative spectral error on the network $E$ is
$$
                          \epsilon_*=\max_e(A_e/B_e-1).                 \tag{1}
$$
If the twelve lengths are constant in time then the infimum zero is attained. The same area form works for the entire sphere, while the tensor statement concerns $E$. By compactness a strict spectral bound on $E$ persists on some uniform open neighborhood.

This gives tests and variables for changing actual physical positions. For exact matching of the area form everywhere and of the full tensor on the mirrors, the necessary and sufficient scalar conditions on the images with their designated mirror curves are equality of total area and constancy of the twelve edge lengths. With the reflection symmetry there are only three length orbits. No common shear control inside a complementary disk follows from these scalar conditions.

### Lower bound

For two-dimensional positive forms of equal determinant, the relative eigenvalues are reciprocal. Thus a relative spectral bound $\epsilon$ forces both eigenvalues to lie in $[1/(1+\epsilon),1+\epsilon]$. Length comparison on the same edge at two times gives $A_e/B_e\le1+\epsilon$. The argument allows a nonsymmetric $h$.

### Obtaining a common area form with the required regularity

Write $dA_{g_t}=f_t\omega$ with $f_t>0$. The following construction details the regularity of the area transport. It uses a smooth preliminary flow and a small elliptic correction. In particular differentiating a rough density twice in a transport field is unnecessary.

Fix $0<\beta<\alpha$. Approximate the family by smooth positive functions $b_t$, invariant under the same reflections, preserving each integral and continuous in time in all smooth norms. Use one common round heat smoothing time. The $C^{1,\alpha}$ bounds and positive lower bound can be taken independent of small smoothing times, and $\|b_t-f_t\|_{C^{0,\beta}}$ tends uniformly to zero.

For a fixed such $b$, solve locally for a mean-zero scalar function $u$ with
$$
 P_u(x)=\exp_x\nabla u(x),\qquad
 P_u^*(b\,\omega)=f\,\omega .                                           \tag{2}
$$
The exponential and gradient here are for the round metric. On a small $C^{2,\beta}$ ball, $P_u$ is a diffeomorphism, since it is a local diffeomorphism homotopic to the identity. The map
$$
     \mathcal F_b(u)=(b\circ P_u)\operatorname{Jac}P_u-b
$$
takes values in mean-zero $C^{0,\beta}$. Its derivative at zero is $L_b u=\operatorname{div}(b\nabla u)$. This has a uniformly bounded inverse on the indicated mean-zero spaces. Indeed coercivity on mean-zero functions and the ordinary elliptic Schauder estimate give existence and the bound. To see uniformity, failure would give normalized solutions with right sides tending to zero, and compactness in $C^2$ and a convergent subsequence of the coefficients in $C^1$ would force a mean-zero constant limit. The uniform Schauder estimate then gives a contradiction.

The norm of $\mathcal F'_b(u)-L_b$ from $C^{2,\beta}$ to $C^{0,\beta}$ tends uniformly to zero with the ball radius. For the only coefficient involving the first derivative of $b$, the difference $db(P_u)-db$ tends to zero in supremum norm and has a uniform $C^{0,\alpha}$ bound in charts, since $P_u$ is uniformly Lipschitz. Interpolate to $C^{0,\beta}$. All other factors are smooth functions of the gradient and Hessian of $u$ or involve $b$ itself. Thus the contraction $u\mapsto u+L_b^{-1}(f-b-\mathcal F_b(u))$ works on a common small ball once the smoothing time is small enough. This gives a unique small solution continuous in $t$ in $C^{2,\beta}$. Uniqueness makes it equivariant at the level of $P_u$.

Equation (2) is uniformly elliptic on this ball. With that smoothing time fixed, its scalar expression is smooth in $x,\nabla u,\nabla^2u$, with right side in $C^{1,\alpha}$. Local first difference quotients of $u$ solve linear uniformly elliptic equations with uniformly bounded $C^{0,\beta}$ coefficients and right sides. This follows by integrating the partial derivatives of the scalar expression between the two jets, with the explicit $x$ difference put on the right. Interior Schauder estimates on nested charts give a uniform $C^{3,\beta}$ bound on $u$. Compactness then gives continuity in spatial $C^3$. This last step upgrades the material diffeomorphism to spatial $C^2$.

Finally solve $\Delta a=1-b$ with mean zero and integrate the smooth vector field $\nabla a/(1+s(b-1))$ from $s=0$ to $1$. Its flow $H$ satisfies $H^*(b\omega)=\omega$ by direct differentiation. Therefore $P_u^{-1}\circ H$ pulls $f\omega$ back to $\omega$. The smooth flow commutes with the reflections. All these maps fix the crossings by equivariance and the isotopies from the identity. Replace $g_t$ by its pullback under this first change.

### Assigning mirror speeds

Write $\kappa=A/(4\pi)$ and $\ell=\pi/2$. Use the round length coordinate $s$ on each edge. Choose a smooth positive speed $D_e(s)$ equal to $\sqrt\kappa$ near both endpoints and with integral $\sqrt{A_e B_e}$. This is possible by using sufficiently short end collars. All choices may be made equivariant. There is a smooth metric $h$ of area form $\omega$ with this tangential speed along the edges. In the round orthonormal tangent and transverse frame assign entries $D_e^2,\kappa^2/D_e^2$. Extend by a cutoff of the trace-free logarithm relative to $\kappa g_{\rm round}$ in thin disjoint open edge strips away from the crossings. Near crossings the metric is simply $\kappa g_{\rm round}$.

If $A_e=B_e$ use $D_{e,t}=D_e$ as the target speed at every time on this edge. Otherwise fix $\epsilon>\epsilon_*$ and set
$$
   D_{e,t}(s)=D_e(s)\big(1+c_t\chi(s)\big),\qquad
   c_t=\frac{L_e(t)-\int D_e}{\int D_e\chi}.
$$
Take $0\le\chi\le1$ smooth, zero near the endpoints and one except on arbitrarily short end collars. The limiting extremes of $1+c_t$ as the collars shrink are $\sqrt{B_e/A_e}$ and $\sqrt{A_e/B_e}$. Hence one can make
$$
     (1+\epsilon)^{-1}< (D_{e,t}/D_e)^2<1+\epsilon
$$
uniform in time on all edges. Each $D_{e,t}$ has the prescribed integral and agrees with $\sqrt\kappa$ near both ends.

Match the accumulated target lengths to the physical lengths exactly. This gives an increasing $C^2$ map $f$ of each edge, fixed at the endpoints. Its derivative there is $\sqrt\kappa$ divided by the original physical speed after area transport, and its second derivative vanishes there by reflection. At every crossing the two endpoint derivatives have product one, since the physical area density is $\kappa$ and the two mirror directions are orthogonal.

### Extending into the disks by an area-preserving flow

A path to these edge maps must respect the derivative product at crossings for the entire path. Take
$$
             f_\lambda'(s)=\exp\big(\lambda\log f'(s)+d_\lambda\zeta(s)\big)
$$
for $0\le\lambda\le1$, with $\zeta$ smooth, strictly positive in the interior and vanishing to second order at both ends. Choose $d_\lambda$ so that the integral is $\ell$ and set $f_\lambda(0)=0$. The integral is strictly increasing from zero to infinity as a function of $d_\lambda$. Both $d_0,d_1$ vanish and the solution is smooth in $\lambda$, continuous with the data. This path retains the endpoint derivative product and the vanishing second derivatives. At each crossing, in signed round coordinates on the two axes, the two Eulerian velocity functions $u,v$ are $C^2$ and odd, with $u'(0)=a$ and $v'(0)=-a$.

Use a Hamiltonian convention $\iota_V\omega=dH$ in oriented charts. Near each crossing use oriented round exponential coordinates $(x,y)$ and the smooth Hamiltonian $\kappa axy$ times a radial cutoff equal to one at the origin. Its velocity is tangent to both axes and has the required first derivatives at the vertex. Subtract these finitely many smooth velocities from the required velocities along $E$. The remaining tangential speeds $w(s)$ vanish with their first two derivatives at each endpoint of each edge.

Use a round normal product coordinate $y$ along the edge so that $\omega=\kappa\cos y\,ds\wedge dy$. Extend $w$ by zero and use
$$
            H(s,y)=\kappa y\int w(s-yz)\psi(z)\,dz
$$
with a smooth even probability density supported in $(-1,1)$. This generates exactly the residual velocity on $y=0$. The same conical cutoff as in the [transverse prescription](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md#exact-transverse-prescription) leaves this unchanged and keeps the edge corrections disjoint. For completeness, $H$ is $C^3$ even though $w$ is only $C^2$. Third derivatives off the axis are integrals of $w''(s-yz)$ against smooth compactly supported functions of $z$, after integration by parts in the terms containing $y w'''$. Their traces in the order $sss,ssy,syy,yyy$ are
$$
        0,\quad\kappa w''(s),\quad0,\quad 3\kappa w''(s)\int z^2\psi(z)\,dz .
$$
They agree with differentiation on the axis. Near an endpoint, with $d$ the distance to the endpoint in the edge coordinate, derivatives of order $j\le3$ on the cutoff support are $o(d^{3-j})$ before cutoff. The cutoff derivatives cost at most $O(d^{-j})$. Thus the extension by zero at the vertices remains $C^3$. These estimates are uniform and continuous for the compact time family and the path parameter.

The sum of the Hamiltonian velocities is spatially $C^2$ and preserves $\omega$. Average the vector field over the reflection group if necessary. Even orientation-reversing reflections preserve zero divergence, and the prescribed trace on the network remains unchanged. The flow in $\lambda$ therefore gives the desired $C^2$ material maps with unchanged area form. Along the network the relative eigenvalues are $(D_{e,t}/D_e)^2$ and its reciprocal, giving (1) and attainment for constant edge lengths.

## Application to two whole-sphere families

Apply the result first to the [forty-span family](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time), then to its [three-axis calibration](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) **before** the latter's material correction. Both inputs have the required metric regularity. The fixed finite piecewise splines have bounded third derivatives on their spatial pieces away from the polar charts. At a pole the shared second-order Cartesian jet leaves a remainder of order three in polar radius, with the same order after up to three angle derivatives and one order lost for each radial derivative. This follows directly from the finite radial quintics and the piecewise smooth angular coefficients. The third Cartesian derivatives are bounded on the punctured pieces. Matching second derivatives gives spatial $C^{2,1}$ across the pieces and continuity in $C^{2,\alpha}$ for every $0<\alpha<1$. The continuous diagonal maps preserve this regularity.

Write $S_t$ for the unnormalized area of an input and use the physical dilation $\lambda_t=\sqrt{S_0/S_t}$. For an input relative bound $\eta$ on the whole sphere,
$$
       \frac{\max\lambda_t}{\min\lambda_t}
                     \le \sqrt{(1+\eta)/(1-\eta)}=:K .
$$
Indeed each area ratio with respect to its own fixed comparison lies between $1-\eta$ and $1+\eta$. Axis exchange between the endpoints gives $\lambda_0=\lambda_1=1$ in normalized time. Dilation divides the lower reach bound by at most $K$ and leaves the initial diameter unchanged. It multiplies the ratio of largest to smallest length of each edge by at most $K$.

For the first family take $\eta=.000079$ and use the [certified length ranges](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md#interval-computation-of-lengths-and-gradients), including exchange. On every meridian the ratio is at most $2.28673920/2.28666916$ before dilation. On the waist the upper ratio is $1.53440358/1.53437646$. For the second family the lengths before dilation are constant and $\eta=.000146$ suffices. Formula (1) therefore supplies the following bounds after area normalization and area-preserving mirror adjustment. Each row uses its own one fixed smooth metric. The comparison is strict.

| Starting family | Reach on the full sphere | Marked displacement | Full spectrum on $E$ |
|---|---:|---:|---:|
| Forty spans | $>.100026D$ | $>.30018D$ | $<110$ ppm |
| Three-axis calibration | $>.100006D$ | $>.30015D$ | $<147$ ppm |

Both rows have exact pointwise equality of the area forms on the whole sphere and at every time. The same positive image displacement test applies at the marked time. Indeed the penultimate half-chord can gain less than $.0002$ through dilation in either case, and the original gaps to the terminal half-chords exceed $.00070$. The same final interval of width $.0000005$ in the critical-value test remains available. No material change moves the six marked axes. Each family remains continuous in spatial $C^2$.

The time-dependent dilation can change the formerly equal edge lengths of the second input. Thus the second row does not by itself give exact tensor matching on $E$. For that stronger conclusion with a global area form, one can instead try a physical correction fixing every point of $E$ and arranging equal total area. Neither row asserts an improved global spectral bound after the two material corrections.