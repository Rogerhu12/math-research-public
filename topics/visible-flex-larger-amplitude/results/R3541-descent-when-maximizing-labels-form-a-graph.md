# R3541. Descent when the maximizing labels form a graph

Fix a $C^2$ immersion $X$ of a closed material surface and a continuous positive definite reference $g$. Write $E=(dX)^TdX-g$ and
$$
 M=\max_{g(u,u)=1}|E(u,u)|>0 .
$$
Use dimensionless units. Suppose the material labels where this value is attained form a finite graph with smooth open edges of finite length and finitely many vertices, allowing isolated points and loops. Then a $C^2$ field $V$ along $X$ strictly decreases every active signed value to first order. Edges may be straight in space. Tangencies at vertices are allowed.

**Dual alternative.** Let $K$ be the compact set of triples $(p,u,\sigma)$ with $\sigma=\pm1$, $g_p(u,u)=1$ and $\sigma E_p(u,u)=M$. The map
$$
 V\longmapsto \sigma\,dX_p(u)\cdot dV_p(u)
$$
has linear image in $C(K)$. If its image misses the open cone of strictly negative functions, separation gives a nonzero positive functional annihilating the image. Indeed linearity forces zero on the image, and testing strict negatives then taking limits gives the sign. By the representation theorem normalize to a probability $\mu$ on $K$. The projected tensor measure
$$
 S=\pi_*(\sigma u\otimes u\,\mu)
$$
then satisfies
$$
 \int dX^T dV:S=0
$$
for every $C^2$ field. The colon denotes contraction in the two material indices. The positive and negative contributions $S_+,S_-$ before subtraction are positive semidefinite. With respect to $\pi_*\mu$ their densities are supported in the $+M,-M$ eigenspaces of $g^{-1}E$ respectively, by equality in the Rayleigh bound. The two spaces are $g$-orthogonal. Thus no cancellation is possible where $S=0$ since $\operatorname{tr}_g(S_++S_-)=\pi_*\mu$.

**No point masses.** At any material point take a local linear field with arbitrary derivative $A$ and zero value there. Multiply by a cutoff equal to one near the point and supported in a ball of radius $\epsilon$, with derivative bounded by a constant times $1/\epsilon$. The resulting first derivatives are uniformly bounded. Taking $\epsilon$ to zero gives $dX^TA:S(\{p\})=0$ for every $A$. Since $dX$ has rank two the atom vanishes. This also excludes any probability at isolated points and junctions.

**On the open edges.** On a short subarc use coordinates $(s,r)$ in which the arc is $r=0$, with $s$ the length parameter of its space image $\gamma$. Test fields vanishing on the arc with arbitrary transverse derivative supported inside this chart. Such fields are obtained by multiplying that derivative by $r$ and a cutoff. The equilibrium identity gives
$$
 X_s S^{sr}+X_r S^{rr}=0
$$
as a vector measure, so both entries vanish. Only $S^{ss}$ can remain. These tests are also valid in $C^1$ charts by $C^1$ approximation with $C^2$ fields. The eigenspace decomposition above shows that wherever this density is nonzero it has one sign only, and the tangent is active with that sign. Indeed orthogonal positive and negative parts of a rank-one symmetric form cannot both be nonzero.

Arbitrary traces of test fields now imply
$$
 (\gamma'(s) S^{ss})'=0
$$
in distributions inside the edge. Hence $\gamma'S^{ss}=F\,ds$ for a constant vector $F$, consistent along the edge in any chosen orientation. If nonzero, $\gamma'$ is everywhere parallel to $F$ by continuity. Since $|\gamma'|=1$, the edge is straight and $S^{ss}=c\,ds$ with a single nonzero signed constant $c$. The tangent is active with sign $\operatorname{sign}(c)$ all the way to its ends by continuity. In particular the limiting material tangent exists there by local inversion of $dX$ on its image.

**Separate equilibrium.** End the straight edges at the vertices and integrate the identity along them. At each vertex, since test values are arbitrary, the endpoint vectors $\pm c\gamma'$ sum to zero with the signs of the boundary orientation. For edges of the two different pressure signs these vectors belong to orthogonal subspaces even in space. Indeed $g$ and $g+E$ both make the two active eigenspaces orthogonal. Thus the endpoint sums vanish separately for $c>0$ and $c<0$. Test each separate sum with the vertex positions $X$. This gives $\sum c\,\operatorname{length}(\gamma)=0$ separately in the two sign classes. Both are empty, contradicting the probability normalization. This proves descent.

**A whole path.** Let $X_t$ be continuous into spatial $C^2$ on a compact time interval, and now take $M$ over all times. Suppose the graph condition holds at each time attaining $M$. A closed collection of fixed times, including the initial and final times, may be preserved if its prices are strictly smaller. At each maximizing time the field just constructed works with a strictly negative margin on all active triples at nearby times, by compactness. A finite covering and partition of unity give a continuous field $V_t$ in a finite span of spatial fields. Use supports disjoint from the fixed times and use the zero field away from the maximizing times. With finite reflection symmetries preserving the reference and the path, average equivariantly over the group. Every active signed derivative remains strictly negative.

If the W13 marked half-distance $h(t)$ decreases strictly, use $h$ as the parameter of the partition and take smooth weights in that parameter. At the marked pair the symmetries keep the points opposite on the first coordinate axis. The new half-distance is $h+s w(h)$ for small $s$, with $w$ smooth and zero near the endpoints. It remains strictly ordered for $s\|w'\|_\infty<1$. This needs no derivative lower bound on the original clock.

For $0\le s\le s_0$ take actual positions $X_t+sV_t$. By compactness there are $\eta,\delta>0$ such that wherever $\sigma E(u,u)\ge M-\delta$, the derivative at zero is at most $-2\eta$. The derivative along the step changes by at most $2s\sup|dV(u)|^2$. Choose $s_0>0$ so this is below $\eta$ and all signed values change by less than $\delta/3$. Every maximum throughout the step is therefore from the selected near-maximum set. Testing a maximizing triple and time at $b$ back to $a$ gives
$$
 M_b\le M_a-\eta(b-a),\qquad 0\le a<b\le s_0 .
$$
Any strict uniform spatial two-jet and support margins of the W13 type persist for small enough $s_0$ by compactness. The statement gives no uniform lower bound on the step length for successive fields.
