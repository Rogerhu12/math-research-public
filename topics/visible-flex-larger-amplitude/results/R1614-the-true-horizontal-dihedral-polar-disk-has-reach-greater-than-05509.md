# R1614. The true horizontal dihedral polar disk has reach greater than .5509

**Status: proved.** On the fixed material disk $x\ge4$ of R1600, every strictly convex isometric realization attains the maximum of its principal-curvature sum on the material rim. This includes the full two-parameter family of R1610. For its horizontal boundary datum (zero parameters), the entire true embedded closed disk, including its boundary, has principal curvatures below $1.815053$ and reach greater than $.5509$. Since the reference closed sphere has initial diameter $D_0<3.28$, this disk clears $.1D_0$. The quantitative reach bound here applies to the horizontal datum. Nonzero rim heights, the joining annulus and pairs crossing from the cap into that annulus still require estimates.

## An intrinsic maximum principle on the entire disk

Let $h>0$ be the second fundamental form in its definite orientation and $T=\operatorname{tr}_gh$. All covariant operators in this result refer to the actual R1600 metric $g=g_e$. Codazzi and commutation of two covariant derivatives in dimension two give
$$
 \Delta h=\nabla^2T+2Kh-KTg.
$$
Equivalently the curvature terms in Euclidean Simons' identity are $Th^2-|h|^2h$. The Cayley–Hamilton identity gives the displayed expression. In a geodesic orthonormal frame,
$$
 \Delta\log K=h^{-1}:\Delta h-
 \sum_i\operatorname{tr}\big[(h^{-1/2}\nabla_i h\,h^{-1/2})^2\big].
$$
At an interior maximum of $T$, positive definiteness and $\operatorname{tr}(h^{-1})=T/K$ imply
$$
 T^2\le4K-\Delta\log K .
$$
The certified intrinsic right-hand side is strictly negative everywhere on $x\ge4$. Thus the maximum is on the rim. Interior elliptic regularity applies to the true convex Darboux graphs. At the pole the normalized Cartesian formulas below have continuous fourth derivatives for the reference surface and $C^{2,\gamma}$ curvature for some $\gamma>0$; the true strictly elliptic height equation therefore gives the four interior derivatives needed here. In particular the pole is an ordinary interior point. The same argument works for any positive $C^2$ shape tensor for this metric.

Here are the independent enclosures used for the sign. On $4\le x\le6$ set $v=\cos^2(2q)$, $s_c=\sin(2q)\cos(2q)$. With $a,b$ in the next formulas already multiplied by the physical $e=.332$, use the actual
$$
 F=(r\cos q+a\cos^3q,\ r\sin q-a\sin^3q,\ z+b\cos2q).
$$
Write $g_{xx}=A=A_0+A_1v$, $g_{qq}=C=C_0+C_1v$, $g_{xq}=\beta s_c$. Direct dot products, using the original infinitesimal isometry, give $A_0=r'^2+z'^2+a'^2/4$, $A_1=3a'^2/4+b'^2$, $C_1=-9a^2/4-4b^2$, $C_0=r^2-C_1$, $\beta=-3aa'/2-2bb'$. Put $d=AC-\beta^2v(1-v)$. The unnormalized Gauss numerator
$$
 P=[(F_x\times F_q)\cdot F_{xx}][(F_x\times F_q)\cdot F_{qq}]
      -[(F_x\times F_q)\cdot F_{xq}]^2
$$
becomes a polynomial in $c=\cos2q$ after replacing even powers of $\sin2q$ by $(1-c^2)^j$. Its odd part vanishes identically since $P=Kd^2$ and the full metric is quarter-turn invariant. The verifier constructs the even coefficients exactly, then takes $f=\log P-2\log d$. With $w=v(1-v)$ the divergence formula gives
$$
\begin{aligned}
d\Delta f={}&C f_{xx}+8\beta w f_{xv}
 +A[16w f_{vv}+(8-16v)f_v]\\
 &+[C_x-Cd_x/(2d)-2\beta(2v-1)-2\beta w d_v/d] f_x\\
 &+[4w(\beta_x-\beta d_x/(2d))+16w(A_v-Ad_v/(2d))] f_v .
\end{aligned}
$$
The compact kernel covers respectively $[4,4.25]$, $[4.25,4.5]$, $[4.5,5]$, $[5,6]$ and all $0\le v\le1$ by directed arithmetic. Every accepted box has $4K-\Delta f<0$.

On $6\le x\le7$, $7\le x\le8$, and $8\le x\le\infty$ the joint Cartesian verifier gives upper bounds $-1.7589$, $-1.8850$, $-1.7904$. It uses the actual horizontal material coordinates $(y_1,y_2)=r(\cos q,\sin q)$ and regular coefficients
$$
 s=r^2,\quad u=G'/G,\quad k=h_0G^2,\quad
 j=G'^2-B^2G^2,\quad a_*=(1-\tanh x)/s,\quad
 v_* = k(u+P_0/2)/L .
$$
Here $P_0=B\phi(\tanh x)$ and $h_0$ is the original latitude field. Thus the actual physical map is $(y_1+ek y_1^3,\ y_2-eky_2^3,\ z+ev_*(y_1^2-y_2^2))$. Expand each radial coefficient in $\xi=s_{\rm new}/s-1$. In derivatives of order $m\le4$ the horizontal constant-$k$ and varying-$k$ terms carry $r^{3-m}$ (only $m\le3$) and $r^{5-m}$. The constant quadratic vertical terms and the remaining terms carry $r^{2-m}$ (only $m\le2$) and $r^{4-m}$. No negative power is evaluated at the pole. For the infinite ray the interval for $u$ is invariant under $u'=G''/G-u^2$. With $t=\tanh x$, $a_*'/a_*=2u-(1+t)$, so $a_*$ decays exponentially there. The code bounds $j'=2u a_*[(G''/G-B^2)/(1-t)]$ and integrates this bound through infinity. The bound on $k$ follows by integrating $(\log k)'=2(u-P_0)$ with $u-B=r^2j/(u+B)$ and $\int_{x_0}^\infty r^2 dx\le r(x_0)^2/(2\inf u)$. This covers the complete disk at the pole without truncating $x$. In particular $1-t=O(r^\delta)$ for some $3<\delta<4$ there. Integration of the equation for $j$ gives $j=j_\infty+O(r^{\delta-2})$, so $u=B+c_2r^2+O(r^\delta)$. The logarithmic equation for $k$ gives $k=k_\infty+c_3r^2+O(r^\delta)$, and $dz/d(r^2)=-L/(2u)$ gives $z=z_\infty+c_4r^2+c_5r^4+O(r^{2+\delta})$. Applying $r\partial_r$ repeatedly preserves these remainder orders by the same differential equations and analyticity of $\phi(t)$ at one. Thus the spatial Cartesian remainder after the quartic jet has order greater than five, with its differentiated bounds, which gives the needed Hölder control through four derivatives. First and second derivatives of $K$ are computed directly from $P/d^2$ in these regular coordinates, and the Hessian of $\log K$ is traced with the actual metric.

## The boundary angular derivative, with no upper bound assumed on the solution Hessian

Write $H=-z$, let $H_b$ be its boundary value, and let $w$ be the R1610 solution with $w|_{\partial}=H_b$. Its positive Hessian $A_w=\nabla^2w$, $p=dw$, and $Z=\sqrt{1-|p|^2}$ satisfy $\det_g A_w=K Z^2$. Both $|p|^2<.438086$ and $|dH|^2<.44$ here. These gradient bounds use the definite comparison barriers in R1604; a noncritical maximum of gradient length is impossible in the interior for a positive Hessian. Put $C_w=\operatorname{cof}_g A_w$ and
$$
 \mathcal L f=C_w:\nabla^2 f+2K\langle p,df\rangle .
$$
Let $V=\partial_q$ be the smooth rotation generator, including its zero at the pole. Set $u=Vw$, $h_V=\mathcal L_Vg$, $D_V=\mathcal L_V\nabla$, $b_0=\operatorname{tr}_g h_V+V(\log K)$. Differentiation by pullback of the scalar equation gives
$$
 \mathcal L u
 =C_w:(D_V p)+K[(1-|p|^2)b_0+h_V(p^\#,p^\#)],
 \qquad (D_Vp)_{ij}=p_k(D_V)^k{}_{ij}.
$$
The derivative of the covariant Hessian is $\nabla^2 u-D_Vp$. The determinant normalization contributes $-\det_g A_w\,\operatorname{tr}_g h_V$, and differentiating the squared gradient contributes $-h_V(p^\#,p^\#)$.

Two whole-disk physical inequalities hold for *every* covector $p$ with $|p|^2\le s_0=.438086$ and every tangent $t$:
$$
 |(1-|p|^2)b_0+h_V(p^\#,p^\#)|<.12,\qquad
 |p((D_V)(t,t))|\le .22\,\nabla^2H(t,t).
$$
The first maximization uses the interval between the two eigenvalues of $g^{-1}h_V$ and checks squared gradient $0$ and $s_0$. For the second, normalize $t$ in the positive metric $\nabla^2H$, enclose the vector $(D_V)(t,t)$ over complete intervals of its angle, and use $\sqrt{s_0}|(D_V)(t,t)|_g$. In $(x,q)$ the tensors are simply $g_{ij,q}$ and $\Gamma^k_{ij,q}$. In the Cartesian chart $V=Jy$ with constant quarter rotation $J$. The computation uses
$$
 (D_V)^k{}_{ij}
 =V^\ell\partial_\ell\Gamma^k_{ij}
 -J^k{}_\ell\Gamma^\ell_{ij}
 +J^\ell{}_i\Gamma^k_{\ell j}+J^\ell{}_j\Gamma^k_{i\ell}.
$$
The verifier covers $[4,5]$, $[5,6]$, $[6,7]$, $[7,8]$ and $[8,\infty]$. The first two parts only check the angular forcing. Their $-1$ placeholder is never used as a curvature estimate.

Since $\mathcal L w=2K$, the barrier
$$
 B_*=.22(H-H_b)+(.06+.22\sqrt{.438086\cdot .44})(w-H_b)
$$
satisfies $\mathcal L B_*\ge|\mathcal L u|$. Both $u$ and $B_*$ vanish on the rim. Comparison for $\pm u+B_*$ gives $|u|\le-B_*$. Thus for the outward unit conormal $\nu$, with $N=w_\nu>0$,
$$
 |u_\nu|\le .22|H_\nu|+(.06+.22\sqrt{.438086\cdot .44})N.
$$
In the actual $(x,q)$ chart $\nu=\mu(-\partial_x+g_{xq}\partial_q/C)$, $\mu=\sqrt{C/d}$. Since $w_q=0$ on the rim,
$$
 N_q=u_\nu+(\log\mu)_q N .
$$
Let $s$ now denote material rim arclength and $\kappa_g>0$ its inward geodesic curvature. The upward positive shape entries are
$$
 h_{ss}=\kappa_gN/Z,\qquad h_{s\nu}=N_s/Z,\qquad
 T=h_{ss}+(K+h_{s\nu}^2)/h_{ss}.
$$
These follow from $\nabla^2w=Zh$ and the tangential and conormal differentiation formulas on the boundary. R1606 and R1610 use the inward conormal. Thus the outward normal enclosure is the negative of their retained rational center, plus or minus $.022 e^2|H_\nu|$. In the polar $(x,q)$ chart the center equals $H_\nu-2e^2r(-r')\mu\sum v_{ji}\cos(jq)$ with the original word. Directed evaluation on 64 closed angular intervals gives $h_{ss}>.5685046$, $|h_{s\nu}|<.274123$, $N<.567509$, and $T<1.815053$ everywhere on the rim. The entire rim turning interval computed with this same outward normal contains $2\pi$. The original verification used the inward polynomial correction with the outward radial derivative. Its former numerical bounds are superseded by these signed figures. The intrinsic maximum principle supplies this trace bound on the complete exact disk.

## Reach of the closed disk, including its free edge

We first record a direct two-point check on the horizontal cap. R1604 gives a convex planar projection domain with upward surface normal of vertical component $Z>\sqrt{.561914}$. The positive shape makes the physical graph height convex. The vertical plane through the projections of any two distinct points cuts out a convex graph arc with total turning less than $\pi$: its tangent angle is the arctangent of its nondecreasing finite slope along the projected line segment. Its plane curvature is at most $1.815053/\sqrt{.561914}$, since normal curvature is plane curvature times the length of the projected surface normal, which is at least $Z$. Put $\rho=\sqrt{.561914}/1.815053>.412$. For a unit-speed section arc $\gamma$ with positively turning tangent $T$ and corresponding plane normal $n^P$, the center $M=\gamma+\rho n^P$ has $M'=(1-\rho\kappa)T$. For $q$ later than $p$, all intervening tangents have $T\cdot n^P_q\le0$ and $T\cdot n^P_p\ge0$. The first inequality gives $(\gamma(q)-M(p))\cdot(-n_q^P)\ge\rho$; the second gives $(\gamma(p)-M(q))\cdot(-n_p^P)\ge\rho$. Both ordered pairs therefore stay outside the other's interior tangent disk. Multiplying the plane-normal chord bound by the projected surface-normal length, at most one, gives the corresponding spatial bound. At a horizontal rim the outward conormal has outward horizontal component and nonnegative vertical component, and every point is horizontally inside the convex boundary and below the rim. Thus the outward conormal has nonpositive scalar product with every outgoing chord. This includes all edge normal directions in the same bound.

One can recover the full curvature radius, and remove the horizontal-rim condition from this last geometric step. Suppose a compact embedded graph disk of class at least $C^2$, with a smooth material metric near its rim, has convex planar projection, vertical normal component bounded below by $z_*>2/\pi$, strictly positive inward geodesic curvature of its rim, and absolute principal curvatures at most $C>0$. Then its reach as a closed set is at least $1/C$.

Indeed every two points $P,Q$ are joined by a length-minimizing curve on the compact disk. It is a material geodesic except for its endpoints. To see this near the edge, extend the metric smoothly across the rim, take signed boundary distance $v$ positive inside, and use $v-Mv^2$ for large $M$. Its Hessian on the tangent line at the rim is $-\kappa_g<0$, its mixed entry there vanishes and its normal Hessian is $-2M$. Thus it is strictly concave in a collar. In sufficiently small convex normal neighborhoods the disk side is locally geodesically convex. Local minimizing pieces are genuine geodesics, and strict concavity precludes intermediate contact with the rim. In our application the metric is smooth near the rim. The same argument for a general $C^2$ embedded graph uses its local convex boundary in the induced connection whenever the metric admits these convex normal neighborhoods; only the smooth-rim case is needed below.

The lift of the straight projected segment has length at most $|P-Q|/z_*$, so the minimizing geodesic has length $\ell\le |P-Q|/z_*$. Its space tangent has angular speed at most $C$. If $C|P-Q|<2$, then $C\ell<\pi$. Put $\theta=C\ell/2$. Projection onto its midpoint tangent gives
$$
 |P-Q|\ge \int_0^\ell\cos(C|t-\ell/2|)\,dt=2\sin\theta/C.
$$
The chord direction makes angle at most $\theta$ with the initial unit tangent $T_0$. Indeed for any unit $n\perp T_0$, the vector $b=n\cos\theta-T_0\sin\theta$ makes angle $\pi/2+\theta$ with $T_0$. Hence $b\cdot T(t)\le\sin(Ct-\theta)$ throughout this short arc. The right side integrates to zero. Applying the inequality for all $n$ gives the claimed cone.

If $P$ is a nearest point of some exterior point, its unit direction $\eta$ toward that exterior point satisfies $\eta\cdot T_0\le0$ by the one-sided first derivative test on this very geodesic, even if $P$ is on the rim. The cone and midpoint inequalities give
$$
 \eta\cdot(Q-P)\le |Q-P|\sin\theta\le C|Q-P|^2/2 .
$$
For $C|P-Q|\ge2$ the same inequality follows from $|\eta|=1$. Two distinct nearest points at distance $d_*<1/C$ would give equality with $1/(2d_*)$ in place of $C/2$, a contradiction. Compactness provides existence of the nearest point.

The material rim here has positive inward $\kappa_g$ by the R1604 comparison (also by the positive R1610 turning margin at the zero datum). The horizontal cap has $z_*>\sqrt{.561914}>2/\pi$, and we have proved the full-disk principal-curvature bound. Consequently its actual reach is at least $1/1.815053>.5509$. The larger R1610 two-parameter $X=4$ family also satisfies the projection and slope hypotheses, with $Z\ge\sqrt{1-.477697}>2/\pi$. Each of these caps may therefore use its own maximum principal curvature in the same reach estimate once that curvature is bounded. No disk-exterior pairs on a joined sphere enter this disk calculation.

The [retained inputs and run ledger](../notes/2026-12-10-r1614-polar-trace-and-physical-cap-reach.md) include the early insufficient compact enclosure, its replacement, the two operator-coordinate implementations and the true boundary test. The original two longer compact-only slabs remain independently charged to their original output obligations. None is needed to substitute for the joint enclosure on $x\ge6$.
