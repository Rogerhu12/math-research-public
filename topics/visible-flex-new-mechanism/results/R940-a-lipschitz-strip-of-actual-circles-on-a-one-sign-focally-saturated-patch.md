# A Lipschitz strip of actual circles on a one-sign focally saturated patch

**Proved.** Let $X$ be a compact $C^{1,1}$ embedded surface with reach at least $R$ and $C^1$ induced metric $G$. Let $U$ be a nonempty open patch. Suppose for one fixed sign $\sigma$ the operator $dN$ has principal curvature $\sigma/R$ almost everywhere in $U$. If $U$ has no open radius-$R$ spherical piece, it contains a smaller open strip with a bi-Lipschitz parametrization
$$
       Y(s,t)=C(s)+R n(s,t),\quad n(s,t)=u(s)\cos t+v(s)\sin t,
                             \quad N=\sigma n .                    \tag{1}
$$
The three functions $C,u,v$ are Lipschitz, $u,v$ orthonormal. The circles at fixed $s$ are geodesics. Their oriented unit tangent $a$ in material coordinates is Lipschitz. In particular the conclusion applies whenever the other principal curvature has absolute value $\le R^{-1}-d$ almost everywhere on $U$, for some $d>0$.

## Area zero of the center image forces actual arcs

Work in a small graph over a horizontal tangent plane, shrinking within $U$. Put $C(p)=X(p)-\sigma R N(p)$. The horizontal projection of the image of any compact subdisk under $C$ has two-dimensional measure zero. Indeed the map is Lipschitz and has rank at most one almost everywhere, so this follows from the area formula. It also follows from local linear approximation at differentiability points and the Vitali covering theorem.

Take a closed coordinate disk $D$ small enough that for every $p,q\in D$ the vertical component of $C(p)-X(q)$ has constant sign and magnitude $\ge R/2$, and the image diameter is $<R$. At each $p$ in the concentric half disk the ball at $C(p)$ touches a point of $X(\partial D)$. Otherwise the minimum of $|c-X(q)|^2$ on $D$ at $c=C(p)$ is $R^2$ and the boundary has a strict margin. Near this center the minimum varies continuously and strictly monotonically on vertical lines, with vertical difference quotient bounded away from zero, by the uniform component bound for every $q$. Vary the horizontal coordinates of the center in a sufficiently small disk and adjust the vertical coordinate to retain minimum $R^2$. Each minimum is interior, so the adjusted center belongs to the same normal offset $C(D)$, with sign fixed by the vertical component. This contradicts projected area zero.

By [the short contact formula](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md) the whole minor circular arc to this boundary contact is on the surface. Its length is bounded below by a fixed positive constant for base points in the half disk. Keep only a sufficiently small common initial length so the arcs stay in $U$. At any one starting point there is only one **unoriented** tangent line to such arcs. Indeed the center is fixed at that point, and two noncollinear minor arcs from that point force a small spherical triangle by applying the same formula between all their nearby points. This is an open spherical piece, excluded by assumption. Any intersection of two such arcs within the graph also forces the same center (the oriented normals agree), and then the same circle unless there is an open spherical piece.

## A strip and the Lipschitz bounds

Cover the possible oriented unit directions by finitely many small closed caps. The sets of starting points admitting the common small length in a given cap are relatively closed in the half disk, by the explicit circle formula, compactness and the closed surface. Some cap works on an open subdisk. There the oriented initial tangent within that cap is unique and continuous, by the same closed graph argument. Choose horizontal coordinates $(x,y)$ so that the $y$ component is bounded strictly above zero in the sense of a positive lower bound. This is possible on a small-slope graph with a sufficiently narrow cap. Shorten the common length so that the projected arcs are graphs over $y$ with the same transversality.

Start these arcs on a short straight horizontal transversal in the base plane. Their graphs cannot intersect. Indeed a common circle intersects the transversal only once in the relevant small, strictly monotone arc, and noncollinear intersection was excluded. They form an open strip in the interior by continuity and strict ordering of graph abscissas on each of the parallel transversals. Choose one interior horizontal transversal and move its height to $y=0$. Now shorten the strip again so the arcs from that transversal extend in **both** directions to $y=\pm r$ for common $r>0$. Label them by horizontal abscissa $s$ at height zero. Let $w(s)$ be the initial projected slope $dx/dy$.

The projected graphs have the form
$$
             x(s,y)=s+y w(s)+y^2 E(y,N(s),w(s)).
$$
Here $N(s)$ is the surface normal at the new transversal. The remainder is smooth with bounded first derivatives in its arguments on this small domain. Indeed the three-dimensional tangent is determined smoothly by the normal, the projected slope and the positive orientation. Invert the height of the explicit arc by its uniformly positive initial derivative and use Taylor's formula. Also $N(s)$ is Lipschitz. For $s_2>s_1$ choose the sign of $y=\pm r$ opposite to $w(s_2)-w(s_1)$. Ordering gives
$$
  r|\Delta w|\le \Delta s+C r^2(\Delta s+|\Delta w|).
$$
Taking $r$ small proves the Lipschitz bound for $w$. Then, on a smaller interval of heights, the difference of the abscissas at each common height is between $\Delta s/2$ and $2\Delta s$. Together with the uniform slope bound this proves the bi-Lipschitz chart assertion in projected coordinates. Changing to arc angle from the transversal is again bi-Lipschitz by the explicit formula. The center and the radial and tangential vectors there are Lipschitz functions of $s$. This proves (1). The tangent pulled back to material coordinates is Lipschitz by the immersion bounds. The geodesic assertion follows from the short contact proof.

For almost every $s$ the area element of (1) is $J(s,t)\,ds\,dt$ with
$$
           J=R\, |(u\times v)\cdot(C'+R u'\cos t+R v'\sin t)| .     \tag{2}
$$
Indeed the $s$ derivative is tangent, and the angular velocity is $R\partial_t n$. Bi-Lipschitz bounds give a uniform positive lower and finite upper bound for $J$ almost everywhere. For almost every fixed $s$ these bounds hold at all $t$ by continuity of the expression in $t$. In particular all derivatives in $t$ of the area factor are uniformly bounded, even without continuity of any transverse derivative.
