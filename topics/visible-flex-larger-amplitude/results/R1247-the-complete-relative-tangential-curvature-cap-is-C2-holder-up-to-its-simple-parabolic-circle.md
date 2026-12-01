# R1247. The complete positive cap with prescribed relative tangential curvature is $C^{2,\beta}$ up to its simple parabolic circle

**Proved.** Use the single radial metric of R1246 §4. It equals the material unit-sphere spindle metric on the old disk, and its positive collar ends at $s=b$ with $K(b)=0$, $K'(b)<0$, $r(b)>0$, $v=r'(b)>0$. Let $W(q)>0$ be smooth and $\pi$-periodic. A subsequence of the positive-cut immersions with $C=L_cW$ converges to an actual isometric immersion of the entire disk through the terminal circle. Every R1246 limit so obtained is $C^{2,\beta}$ from that side for all $0<\beta<2/3$. In particular the whole shape tensor, position and frame have continuous traces, the terminal tangential normal curvature is $LW>0$, and
$$
 A(b,q)=M(b,q)^2/(LW(q)).
$$
Here $A=S(U,U)$, $M=S(U,T)$, $C=S(T,T)$ for outward radial $U$ and unit angular $T$. We use $S_{ij}=\langle F_{ij}-\Gamma_{ij}^{k}F_k,N\rangle$ with normal chosen positive on the cap. The result supplies a genuine entire one-sided Cartesian second jet at a zero reached in a fixed smooth metric, for each full allowed angular datum. It does not independently prescribe $M$ or give the continued metric on the far side.

### 1. What passes to the rim before elliptic regularity

R1246 gives uniformly bounded principal curvatures on the positive cuts $c\uparrow b$, and $L_c$ bounded above and bounded away from zero. After one frame normalization, take $L_c\to L>0$ and the $C^1$ limit of the material immersions on the whole disk with the boundary radii identified as there. Its derivative in regular coordinates is Lipschitz by the exact Gauss formula. On any compact subset of the open disk $K$ has a positive lower bound. The **interior** distortion, energy and Schauder argument of R1246 §3 on slightly larger compact sets therefore gives local smooth convergence after further subselection, including at the regular pole. One can equivalently pass to the convex graph equation by weak determinant continuity as detailed below. The limiting $F$ induces exactly $g$ since the first derivatives converge uniformly.

On the terminal circle the cut identity passes uniformly to
$$
 \Gamma'(q)=r(b)T(q),\qquad
 \Gamma''(q)=-r(b)v U(q)+r(b)^2 L W(q)N(q),\qquad \Gamma(q)=F(b,q).            \tag{1}
$$
The frame on the right is Lipschitz, as follows from $C^{1,1}$ of $F$ and the smooth nondegenerate metric on this annulus. Thus the actual space rim is $C^{2,1}$, one derivative more than one can infer just by restricting a $C^{1,1}$ immersion. Equation (1) is essential: a weak normal derivative at a rough edge would not give the boundary regularity used next.

### 2. Constructing a convex planar domain at every rim point

Fix a point $p$ of the rim. Project a small material half-neighborhood by the orthogonal projection $\pi_p$ onto its actual tangent plane. The derivative of $G=\pi_p F$ at $p$ is invertible: $U,T$ are the orthonormal basis of this plane. Shrinking the neighborhood gives a $C^{1,1}$ local diffeomorphism up to the boundary, with $C^{1,1}$ inverse. For example, extend the map across the straightened material boundary by a linear combination of reflected values matching first derivatives and use the interior inverse theorem. Its boundary arc $\pi_p\Gamma$ has nonzero speed and is $C^{2,1}$. At $p$ its curvature toward the material interior is $v/r(b)>0$ by (1). This curvature remains positive near $p$ on the projected arc. In planar coordinates with inward tangent-plane conormal as the vertical direction, the domain near zero is above a strictly convex $C^{2,1}$ function of the horizontal coordinate. Intersect its epigraph with a small round ball centered at the origin. This gives a bounded convex domain in the upper half-space with an interior tangent disk at the origin. The extra circular boundary stays outside a smaller ball in which the argument is made; distances there are to the true projected rim.

Take the third coordinate in direction $N(p)$ and write the immersion locally as a graph of $u$ over this convex domain, with $u(0)=0$, $\nabla u(0)=0$. It is $C^{1,1}$ and convex. In the interior this follows from positivity of $S$ and $N\cdot N(p)>0$, and it extends to the closed domain by continuity. Its boundary data are $C^{2,1}$ as functions on the planar boundary, since both the full space arc and its regular projection have this regularity. Moreover the separation from the tangent plane at $p$ along the true boundary is quadratic with positive coefficient. At $p$, differentiating in $q$ gives exactly
$$
 \big\langle\Gamma''(q_p),N(p)\big\rangle=r(b)^2 LW(q_p)>0 .
$$
There is an upper quadratic bound by $C^{1,1}$ regularity. Positivity and bounds hold on sufficiently small neighboring arcs with the tangent plane based at their own points; all the relevant coordinates are uniformly regular on a finite cover of the compact rim. The ratio to the squared projected tangential distance is then bounded above and away from zero. On the artificial part of the boundary there is a strictly positive separation from the supporting plane at the origin: a segment of equality reaching any interior point would contradict strict interior convexity, and the ends on the true arc already have strict separation. Compactness gives the positive lower bound away from the origin required in a localized version of the estimate. Corners of the artificial boundary are outside the neighborhood where boundary regularity is asserted.

### 3. The actual degenerate graph equation and its coefficient

Let $s=s(x)$ be the radial material coordinate of the inverse of the planar projection. It is $C^{1,1}$ through this one-sided chart, has nonzero gradient, and has the constant value $b$ on its true boundary. In the interior the Euclidean graph formula is
$$
 \det D^2u=K(s(x))(1+|\nabla u|^2)^2.                                          \tag{2}
$$
No new intrinsic coordinates or target curvature have been fitted. For a direct weak passage, on compact subsets of the projected interior the positive cut graphs have the same orientation, converge in $C^1$, and have uniformly bounded Hessians where the projection is invertible. Their inverse material coordinates converge uniformly. In two dimensions
$$
 \det D^2u=\partial_1(u_1u_{22})-\partial_2(u_1u_{12})
$$
in distributions. Strong convergence of $u_1$ and weak-star convergence of the Hessians pass this identity to the limit. The same limit is its Alexandrov Monge–Ampère measure: the limit is convex and $C^{1,1}$, so the area formula for its Lipschitz gradient gives the a.e. determinant density (or use locally uniform convergence of the convex graphs and weak convergence of their Alexandrov measures). Thus (2) holds in the sense needed for boundary regularity even without invoking the interior smooth subsequence.

For $x$ near the true projected arc, let $x_0$ be its nearest boundary point, $n_0$ its inward planar unit normal, $d=|x-x_0|$. The $C^{2,1}$ arc has a Lipschitz nearest-point map in a neighborhood and $x=x_0+d n_0$. As $K(s)$ vanishes along the whole arc and is $C^{1,1}$ in this planar chart,
$$
 \frac{K(s(x))}{d}=\int_0^1
       \nabla(K\circ s)(x_0+t d n_0)\cdot n_0\,dt .                           \tag{3}
$$
The right side is Lipschitz up to the boundary. Its boundary value is strictly positive: $K'(b)<0$, while $s$ is constant on the rim and has nonzero inward derivative of negative sign. Shrinking the patch gives a positive lower bound. Since $\nabla u$ is Lipschitz, (2) now has precisely the form $\det D^2u=G(x)d_{\partial\Omega}$ with $G$ positive and Lipschitz near the origin. Comparability with distance alone would not justify the next step.

### 4. Full one-sided second derivatives

Apply N. Q. Le and O. Savin, *Schauder estimates for degenerate Monge–Ampère equations and smoothness of the eigenfunctions*, Theorem 1.2, preprint arXiv:1504.00912 (2015; revised 2016), p. 2. The theorem assumes a bounded convex domain locally as in (1.2) of that paper, a convex solution of $\det D^2u=Gd_{\partial\Omega}^{\alpha}$, $C^{2,\beta}$ boundary and Dirichlet trace, quadratic separation from the supporting plane, and $G\in C^\gamma$, $\gamma=\beta(2+\alpha)/2$, with $\beta\le\alpha$, $0<\beta<2/(2+\alpha)$. Sections 2–3 verify these properties with $\alpha=1$ and $\gamma=3\beta/2<1$. This is their neighborhood estimate, so it gives $u\in C^{2,\beta}$ on a smaller **closed** half-neighborhood and controls the mixed and normal Hessian entries there. It is stronger than a quadratic expansion only at its center. [Primary text, Theorem 1.2](https://arxiv.org/html/1504.00912v2)

To return to material coordinates, the graph second form is $C^\beta$, and its pullback by the projected material map, initially $C^{1,1}$, is $C^\beta$ up to the rim. On the interior
$$
 F_{ij}=\Gamma_{ij}^k(g)F_k+S_{ij}N.
$$
The right side extends $C^\beta$ to the closed half-chart. Integrating on interior line segments and taking their limits gives the claimed $C^{2,\beta}$ material regularity. The original period and the single-valued immersion came from the full cut disks before any choice of projection. Changing projection from point to point introduces no gluing of independent shapes. By continuity, $\det_g S=0$ on the rim. As $C=LW>0$, the real rank-one shape there has $A=M^2/C$ and a unique null line spanned by $U-(M/C)T$.

The argument controls the positive side through its entire parabolic circle with a free full relative tangential-curvature trace. It does not assert uniqueness among limits of different subsequences, strong convergence of all second derivatives of the **cut sequence** at its moving rims, or global embeddedness for arbitrary $W$. In particular a $C^\beta$ trace of $M/C$ gives no Lipschitz bound on its angular derivative. The characteristic Cauchy problem on the negative side and the remote second boundary condition are separate tasks; no finite negative shoulder or closed movie is being deduced here.
