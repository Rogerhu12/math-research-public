# Negative Gauss curvature prices the area error of the convex hull even for immersed spheres

Let $X:S^2\to\mathbb R^3$ be a closed $C^2$ immersion, $C=\operatorname{conv}X(S^2)$, and let $B$ be the radius of any ball containing the image. Counting the material area of the immersed surface, one has
$$
 \left|A(X)-A(\partial C)\right|
      \le \frac32\, B^2 \int_{S^2}\max(0,-K)\,dA .                          \tag{1}
$$
Moreover, if the absolute principal curvatures of the immersion are at most $1/r$, then $C=C_0+r\overline B_1$ for a nonempty compact convex set $C_0$. The second assertion uses a local support comparison before taking the convex hull and requires neither embeddedness nor an a priori normal tube for $X$.

## A Gauss-area formula for the material area

Take the center $o$ of the containing ball and let $h=(X-o)\cdot N$, $v=(X-o)-hN$, with $S=dN$ in the tangent frame and $H=\frac12\operatorname{tr}S$. The first Minkowski identity and the Codazzi divergence of $\operatorname{cof} S$ give
$$
 \begin{aligned}
 \operatorname{div}v &=2-2hH,\qquad \nabla h=S v,\\
 \operatorname{div}(h\,\operatorname{cof} S\,v)
           &= K|v|^2+2hH-2h^2K .
 \end{aligned}
$$
Integrating on the closed surface eliminates $hH$:
$$
                        A(X)=\int K\left(h^2-\tfrac12|v|^2\right)\,dA.       \tag{2}
$$
For $C^2$ maps the identities in integrated form follow by $C^2$ smooth approximation, preserving immersion and all integrals in the limit.

For a compact convex body with support function $g$ relative to $o$, equation (2) in Gauss coordinates reads
$$
                      A(\partial C)=\int_{S^2}
                         \left(g^2-\tfrac12|\nabla g|^2\right)\,d\omega.    \tag{3}
$$
For a general convex body, approximate its support function by smooth rotational convolutions plus a small round support. Uniform convergence and the local convexity of the homogeneous extensions give convergence of the first derivatives at almost every differentiability point of the limit, with a common Lipschitz bound. The areas converge by the projection formula. This proves (3) including flat faces and edges.

For almost every unoriented direction $\{n,-n\}$, both signs are regular values of the Gauss map and have finite fibers; the support functions at both signs are differentiable. In these fibers reserve the two distinct global extremal points of the height $n\cdot X$. They have positive Gauss curvature, because their Hessians are semidefinite and nonsingular. At a supporting location the tangential coordinate is $\nabla g(\pm n)$. The weight $h^2-|v|^2/2$ is unchanged on reversing the normal. The two reserved weights thus contribute exactly the pair of weights in (3). If a supporting world point has several material preimages, only one is reserved for that extremum. Pairing the two directions is important because the actual chosen normal at a supporting foot of a self-intersecting immersion need not be the convex hull's exterior normal.

Each of the two oriented Gauss directions has total signed multiplicity one by Gauss–Bonnet and degree. After the reservation, the number of remaining positive feet at the pair equals the number of negative feet. Each weight lies in $[-B^2/2,B^2]$. The difference between their two sums is therefore bounded in absolute value by $3B^2/2$ times the number of negative feet. Integrating over one representative hemisphere of the unordered pairs, and applying the area formula to the two fibers together, yields (1).

## A tangent inner ball in the hull

Let $n$ be any supporting direction of the hull, and choose a foot $p=X(q)$ maximizing that height. The tangent plane of the immersed surface at $q$ is orthogonal to $n$. For a unit $e$ at angle $0<\phi\le\pi/2$ to $n$, start a unit-speed surface geodesic at $q$ in the direction of the tangential component of $e$. Its Euclidean tangent rotates at speed at most $1/r$. For $0\le s\le r\phi$, its component along $e$ is at least $\sin(\phi-s/r)$. The endpoint therefore satisfies
$$
               g(e)\ge e\cdot (p-o)+r(1-\cos\phi)
                       =e\cdot(p-o-rn)+r .                                 \tag{4}
$$
In $C^2$ regularity geodesic existence suffices and follows from the intrinsic equations with continuous coefficients on the compact surface; uniqueness is unnecessary.

Consequently the degree-one homogeneous extension of $g-r$ has at every nonzero direction a local lower supporting linear function with equality there. On an open hemisphere the supports furnished by (4) actually compare between all sufficiently close pairs. Locally the extension is the supremum of such linear functions and is convex. Away from the origin this proves convexity along every segment avoiding zero. Segments meeting zero follow by parallel displacement and continuity. The homogeneous function is therefore the support function of a nonempty compact convex set; adding the round support $r$ proves the assertion.
