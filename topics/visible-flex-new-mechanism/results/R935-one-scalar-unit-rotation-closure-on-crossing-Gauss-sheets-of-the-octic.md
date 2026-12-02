# R935. One global scalar closing equation on a mixed sphere without dividing by Gauss curvature

Write $\Omega$ for the outward unit-sphere area form, $n$ for the oriented initial Gauss map of an immersion $X:S^2\to\mathbb R^3$, and $\nu_t$ for a proposed family of normal maps starting at $n$. Maps may cover one target normal on several material sheets. All statements below use the signed area form.

## The parallel tangent-plane isometry

Suppose $\nu_t^*\Omega=n^*\Omega$. The oriented isometries $U:n^*TS^2\to\nu_t^*TS^2$ form a circle bundle carrying the difference of the two pullback Levi-Civita connections. Its curvature is the difference of the two signed area forms, up to an immaterial common sign, because the round target has curvature one and $SO(2)$ is abelian. The connection is flat. On the simply connected material sphere, choosing an oriented fiber isometry at one point gives a unique global parallel $U_t$ by path-independent transport. Choosing the base isometry smoothly in $t$ gives smooth dependence. Extend $U_t$ to $R_t\in SO(3)$ by $R_t n=\nu_t$ and start at $R_0=I$.

For a tangent section $Y$ along $n$, parallelism says that the tangential component of $d(R_tY)-R_t dY$ vanishes along $\nu_t$. Therefore the axial vector $w$ of $R_t^{-1}dR_t$ has zero component in the $n$ direction at each material tangent argument. From $R_t^{-1}d\nu_t=w\times n+dn$, one gets $w=n\times(R_t^{-1}d\nu_t-dn)$. Consequently $d(R_t dX)=0$ is equivalent to the **single scalar equation**
$$
 \langle U_t^{-1}d\nu_t(v),dX(u)\rangle-
 \langle U_t^{-1}d\nu_t(u),dX(v)\rangle=0. \tag{1}
$$
Indeed $dn$ paired with $dX$ is symmetric and both tangent cross products in $R_t^{-1}d(R_t dX)$ are normal. If (1) holds, integrate $dF_t=R_t dX$ on the sphere to obtain the common-metric path. Conversely the rotation of any oriented isometric path intertwines the tangent connections of the common metric. It gives the parallel $U_t$ above and equality of the two signed Gauss areas. No convexity, nonvanishing curvature, or injectivity of the Gauss map occurs in this reduction.

## An explicit area chart on the octic reference

Use coordinates $(q,s)$ on the material sphere away from its two poles, where $-1<s<1$ is the original height and $q$ is the longitude of the original normal. For the actual octic
$$
 X=(\rho(s)\cos\phi/\sqrt{P_x},\rho(s)\sin\phi/\sqrt{P_y},s),\quad
 \rho=\sqrt{1-s^2}\,V(s),\quad P_x,P_y>0.
$$
Here $q=\arg(\sqrt{P_x}\cos\phi+i\sqrt{P_y}\sin\phi)$ is a global circle coordinate. Set
$$
 h=(\cos^2q/P_x+\sin^2q/P_y)^{-1/2},\quad
 A=sV-(1-s^2)V',\qquad
 p_0(q,s)=\frac{A}{\sqrt{A^2+(1-s^2)h^2}}.
$$
In the target longitude and vertical-height chart the round area is $dq\wedge dp$. The original normal has coordinates $(q,p_0(q,s))$, with
$$
 p_{0,s}=\frac{h^2((1-s^2)A'+sA)}{(A^2+(1-s^2)h^2)^{3/2}} .
$$
This can change sign in the interior. At either pole its limit is positive uniformly in $q$, since $V(\pm1)>0$. There exists a closed interior latitude band with $p_{0,s}>c>0$ for all longitudes. Select one such band once. Choose a smooth function $b(s)$ compactly supported in its interior with $\int b(s)\,ds=1$.

Prescribe a smooth seed normal map $\bar\nu_t$ fixing the two poles, whose horizontal component is nonzero in the open cylinder and whose longitude $Q$ increases strictly once around every material latitude. Near each pole require it to be a smooth orientation-preserving local diffeomorphism, as the old normal is. Let $q=\chi_t^0(Q,s)$ be the inverse circle-coordinate lift. Its dependence on $s$ is arbitrary, including across parabolic circles and across repeated values of the normal. Let $G_q(q,s)=p_{0,s}(q,s)$ be a primitive on the universal angular cover; changes of additive integration constant have no effect. Define the periodic flux and its mean by
$$
 J_t(Q)=\int_{-1}^1[G(\chi_t^0(Q,s),s)-G(Q,s)]\,ds,\qquad \bar J_t=\frac1{2\pi}\int J_t .
$$
Off the chosen band set $\chi_t=\chi_t^0$. In the band solve the strictly monotone scalar equation
$$
 G(\chi_t,s)=G(\chi_t^0,s)-b(s)(J_t-\bar J_t).
$$
Its lift is uniquely defined and agrees near the edges with the uncorrected map. Require the resulting $\chi_{t,Q}>0$; this is automatic sufficiently close to the reference. Finally define
$$
 P_t(Q,s)=-1+\int_{-1}^s p_{0,s}(\chi_t(Q,v),v)\,\chi_{t,Q}(Q,v)\,dv . \tag{2}
$$
Subtracting the reference expression and integrating at the top gives
$P_t(Q,1)-1=\partial_Q(J_t-(J_t-\bar J_t))=0$. The bottom value is $-1$. Where $|P_t|<1$ in the open cylinder, $(Q,P_t)$ defines the desired target normal. Its area is $dQ\wedge dP_t=p_{0,s}(\chi_t,s)\chi_{t,Q}\,dQ\wedge ds$, exactly the pullback area of $n=(\chi_t,p_0(\chi_t,s))$. The correction inverts $G$ only in the fixed strictly positive band. Formula (2) passes through every zero of $p_{0,s}$ without a division. On a compact interior region the strict height inequalities persist for sufficiently small regular perturbations.

### Regularity at the poles

Outside the correction band the constructed map has the same longitude as the smooth seed. Near a pole use target polar plane coordinates of radius $\sqrt{2(1\mp p)}$ and angle $Q$, with the orientation chosen consistently. The round area agrees up to sign with planar area. Push the old normal area forward by the seed, obtaining a smooth positive density $\lambda(y)$ in this disk. To retain the seed longitude and recover precisely that density, compose the seed with
$$
 y\longmapsto y\sqrt{2\int_0^1 r\,\lambda(ry)\,dr}.
$$
The map is smooth at zero. Its Jacobian determinant is $\lambda(y)$ by differentiating the radial area integral. Its squared radius is uniquely determined by the density and its vanishing at the pole. Thus it is exactly the map (2) locally: at the south pole the integral runs forward from $-1$, and at the north pole the proved top value gives the equivalent integral backward from $+1$. Smooth sufficiently small seeds satisfy all required conditions near both poles as well. Local smoothness in time follows from this formula and the smooth inversions on the compact middle cylinder.

### Retaining an existing infinitesimal bending

If an existing smooth infinitesimal bending has angular field $\zeta$ with $d\dot F=\zeta\times dX$, take a smooth seed with $\dot{\bar\nu}=\zeta\times n$ which fixes the poles; the simple exponential seed works when that vector vanishes at both poles. Equality of mixed derivatives in the bending identity gives $n\cdot d\zeta=0$. Hence the first variation of signed Gauss area vanishes: the contracted target area pulled back by $n$ is, up to the orientation sign, $\zeta\cdot dn=d(\zeta\cdot n)$, and its exterior derivative is zero. This statement also holds at parabolic points.

In mixed coordinates the true first-order height perturbation therefore satisfies the linearization of (2) and the zero bottom boundary variation. At the top its variation is zero as well. The uncorrected first-order flux must consequently satisfy $\partial_Q\dot J_0=0$. The correction $b(J_t-\bar J_t)$ has zero first variation. Formula (2) therefore retains the full seed normal velocity. Parallel $U_t$ recovers the given angular field by fixing its single spatially constant spin at a base point, since two compatible lifts of the same first variation differ by a constant multiple of $n$. Thus the chart can retain a sheet-dependent first-order bending; descent to a single Hamiltonian on the target normal sphere is unnecessary.

Explicitly, in the ordinary target colatitude and azimuth unit frames the relative tangent rotation angle $\alpha$ satisfies
$$
 d\alpha=p_0(\chi_t,s)\,d\chi_t-P_t\,dQ .
$$
The right side is closed by (2), and its angular period vanishes by taking its limit at a regular pole: both angular coordinates have degree one and both heights tend to the same signed unit value. Integrating this one-form and prescribing the base spin constructs the unit rotation using ordinary quadratures. Equations (1) and (2) give an operator on one free longitude function on the material sphere and one scalar spin per time for the **original, fixed** $X$. Solving the area equation alone still leaves (1), the nonzero-load continuation, and the geometric inequalities.


## A path-free angle formula and its true first derivative

In the same mixed coordinates put
$$
 H(Q,s)=\int_{-1}^{s}\int_Q^{\chi(Q,v)}p_{0,v}(r,v)\,dr\,dv.
$$
Then
$$
 P=p_0(Q,s)+\partial_QH,\qquad
 \alpha=\int_Q^{\chi(Q,s)}p_0(r,s)\,dr-H+\alpha_{\mathrm{spin}}.
$$
Direct differentiation gives exactly $d\alpha=p_0(\chi,s)d\chi-P\,dQ$, including all angular periods. With $X,p_0$ fixed, the actual variation is
$$
 \delta H=\int_{-1}^{s}p_{0,v}(\chi(Q,v),v)\delta\chi(Q,v)\,dv,\quad
 \delta P=\partial_Q\delta H,\quad
 \delta\alpha=p_0(\chi,s)\delta\chi-\delta H+\delta\alpha_{\mathrm{spin}}.
$$
These formulas supply a direct derivative of the rotation operator. The variation of the flux correction is included in $\delta\chi$. They do not remove the remaining scalar equation (1).
