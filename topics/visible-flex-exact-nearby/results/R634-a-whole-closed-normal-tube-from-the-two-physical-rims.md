# A whole normal tube from the two physical rims

**Proved conditional geometric criterion.** Let a connected closed oriented $C^2$ immersion $X:M\to\mathbb R^3$ consist of a middle annulus, two collars and two smooth positive Gaussian curvature disks. Use a common center $O$, continuous normal $N$, shape operator $S=-dN$ in the tangent space identified by $dX$, and support $j=(X-O)\cdot N$. The criterion controls the entire eventual closed image, including contacts involving different caps. It concerns already matched immersions.

## The closed parallel surfaces

If $j>\rho>0$ and $\|S\|_{\rm op}<1/\rho$ everywhere, then $X$ is an embedded sphere and its image has reach at least $\rho$. Indeed $X_s=X+sN$ has differential $dX(I-sS)$ and support $j+s>0$ for $|s|\le\rho$. Its radial projection about $O$ is a local diffeomorphism onto the sphere. Compactness gives a covering, and simple connectivity and connectedness give exactly one sheet. Write its radius in direction $e$ as $R(s,e)$. At fixed $e$ differentiating, the change of material label is tangential and the normal component of the velocity is one. Thus
$$
 \partial_s R(s,e)=1/(e\cdot N)>0 .
$$
Different signed layers are disjoint. The normal map on the whole product with $[-\rho,\rho]$ is injective. A nearest point of a compact boundaryless immersion lies on a normal fiber; this gives unique nearest points at distance less than $\rho$. Strict inequalities for every $\rho'<\rho$ suffice by taking the limit.

More generally, if each whole signed parallel $X_s$ is shown embedded by a separate argument, then all nearest points at distances less than $\rho$ are unique without a radial center. Indeed $X_0$ itself is then an embedded closed surface. The open segment from a point $y$ off $X_0$ to any of its nearest points stays on the same side of $X_0$ as $y$, since any crossing would be closer. All nearest-point normals thus have the same sign and the same length $\delta={\rm dist}(y,X_0)$. Two different nearest points would give a repeated point on the *same* layer $X_{+\delta}$ or $X_{-\delta}$. This argument permits other certificates for embeddedness of each signed layer if the center test is too expensive.

For comparison, a complete $C^2$ graph over the entire horizontal plane with $\|S\|_\infty<1/\rho$ has reach at least $\rho$, without an upper bound on its slope. For $|s|\le\rho$ the parallel projection $x\mapsto x+s\Pi N(x)$ is locally invertible since $p\cdot N>0$ and $I-sS$ is invertible. It differs from the identity by at most $\rho$, hence is proper and covers the simply connected plane once. At fixed horizontal coordinate the parallel height has $s$-derivative $1/(p\cdot N)>0$, proving injectivity of the entire normal family. The graph is closed as a subset so nearest points exist. The same proof applies to a graph over a disk with a flat horizontal outer collar after continuing it by the plane.

## Each cap pays its support bound at the physical rim

Suppose $K>0$ inside a compact immersed disk $C$, and there is a unit vector $p$, allowed to depend on which cap is used, such that $z=p\cdot N>0$ on the closed disk. Write $h=p\cdot(X-O)$. If
$$
 \min_{\partial C}j>\rho,\qquad \min_{\partial C}h>\rho,                 \tag{1}
$$
then $j>\rho$ throughout the cap. If $S>0$ inside, the first bound alone suffices. The result allows $K=0$ at the boundary.

When $S<0$, ${\rm Hess}_g h=z\,{\rm II}$ is negative definite in the interior. Thus $\min h=\min_{\partial C}h$. Since $\nabla j=-S(X-O)^\top$, at an interior minimum of $j$ one has $X-O=jN$, and $j=h/z\ge h>\rho$. When $S>0$, translate the center to $O-tp$, giving $j_t=j+tz$. For large $t$ this exceeds $\rho$ everywhere by compactness; its boundary stays above $\rho$ throughout $t\ge0$. At the first contact on sliding back, an interior minimum with $j_t=\rho$ has $X-O+tp=\rho N$. Differentiating the gradient identity there gives ${\rm Hess}\,j_t=-S(I+\rho S)<0$, contradicting a minimum. This argument uses neither convexity of the Gauss domain nor a simple physical projected boundary.

For the strict new rotational rims the closed-disk hemisphere input itself follows from the physical boundary. If the boundary has $p\cdot N>0$ and $\int_C K\,dA<2\pi$, then $\min_C p\cdot N=\min_{\partial C}p\cdot N>0$. Indeed a target strictly inside the opposite hemisphere hit by the Gauss map would have positive sheet number there, constant on that connected hemisphere by properness away from the rim and the local diffeomorphism property. An interior preimage of the equator also gives such a hit by openness. The area formula would charge the full hemisphere, at least $2\pi$, a contradiction. With all normals in the positive hemisphere the function $p\cdot N$ has no interior minimum below its boundary minimum since its only possible interior critical value is the spherical maximum $1$. For $g=dr^2+w(r)^2d\theta^2$ with smooth pole and boundary derivative $u_b=w_r$, direct integration gives $\int_C K\,dA=2\pi(1-u_b)$. In particular both $u_b=.46,.59$ satisfy the strict area bound. No simplicity of the normal boundary is used.

## Intrinsic profiles compatible with a prescribed curvature budget

Use the orientation giving positive shape tensor on a closed disk with $K>0$, and put $H={\rm tr}\,S$. The Codazzi cofactor identity of R371 §I is
$$
 {\rm cof}(S):\nabla^2 H=\Delta K-4K^2+KH^2-2\sum_i\det(\nabla_i S).
$$
At an interior maximum the $\nabla_i S$ are trace-free with nonpositive determinants and the left side is nonpositive. Consequently $H$ on the disk is bounded by the larger of its rim supremum and $\sqrt{\max(0,\sup(4K-\Delta K/K))}$. On a physical rim set $Q=wC>0,\ P=wB$ using the positive second form $(A,B,C)$ in an orthonormal meridian/parallel frame. The actual rim trace is $(Q+(w^2K+P^2)/Q)/w$.

For constant $K=k>0$, the sharp statement is $\max_C\|S\|_{\rm op}=\max_{\partial C}\|S\|_{\rm op}$. An interior global maximum of $H$ forces $H\le2\sqrt{k}$ there and $H\ge2\sqrt{k}$ everywhere, hence umbilicity throughout. Otherwise $H$ attains its maximum at the rim. The larger eigenvalue $(H+\sqrt{H^2-4k})/2$ increases in $H$.

Conversely a positive shoulder with intrinsic radial arclength $r$, radius $w$ and $u=w_r$ satisfies $-u_r=Kw=(AC-B^2)w$. A curvature budget $\|S\|_{\rm op}\le1/\rho$ implies $\int Q\,dr\ge\rho|\Delta u|$, regardless of the construction of the shoulder. Arbitrary shortening at fixed slope change requires unbounded $Q$ or loss of the prescribed curvature budget.

For threefold data with invariant support tests, the search for $O$ may be restricted to the spatial symmetry axis. Every tested inequality in $O$ is affine and the feasible set is convex and rotation-invariant; average the three rotated centers. Writing $O=O_0+\lambda a$ on the axis reduces all tests to scalar half-lines, for example $j_0-\lambda\,a\cdot N>\rho$. This allows one common recentering of the assembled shell before checking all of (1).

## A boundary enclosure for the final diameter

Suppose the physical projection $\gamma=\Pi_p(\Gamma-O)$ of a cap rim bounds a strictly convex domain $E$ simply once, and $p\cdot N>0$ on the cap. The horizontal projection has positive or negative local degree with constant sign, boundary winding one in modulus over $E$, and zero winding outside. All preimages therefore give one sheet over $E$ and none outside. No interior point can map to the boundary since its projection is open. Thus the whole cap is a graph $h=f(x)$, $x\in\overline E$. Its Hessian is definite throughout the interior. Write $x_b=\gamma(\theta)$, $h_b=p\cdot(\Gamma-O)$, $g_b=-\Pi_p N/(p\cdot N)$. For a concave graph,
$$
 \min_{\partial C}h_b\ \le f(x)\ \le\inf_\theta
     (h_b+g_b\cdot(x-x_b)).                                            \tag{2}
$$
Convexity of $E$ keeps the whole supporting line segment in the disk. For a convex graph reverse both inequalities and replace minimum/infimum by maximum/supremum. Finitely many measured supporting planes, a bounded planar enclosure and the opposite horizontal height bound already give a bounded outer enclosure. If $L$ is the union of both such enclosures and enclosures of the band and shoulders, then $D\le\sup_{e\in S^2}(h_L(e)+h_L(-e))$.

In the convention $U\times V=N,\ \Gamma_\theta=wV,\ V_\theta=-uU+QN$, the physical rim's projected signed curvature numerator is $w^2(u\,p\cdot N+Q\,p\cdot U)$. Strict constant sign and winding one of the projected tangent imply a simple strictly convex curve: its tangent angle makes one monotone turn, and each directional height has a unique maximizer and a supporting line there. This check uses the physical curve $\Pi_p X$; the curve $\Pi_p X_\theta$ in the height Dirichlet chart is different.

The existence of two exact caps of one selected metric with the actual full normal derivatives, a common grip family, and the required finite displacement are independent obligations. The measured band, both actual shoulders and chosen rims must satisfy the advertised bounds for the same $\rho$ and $D$.
