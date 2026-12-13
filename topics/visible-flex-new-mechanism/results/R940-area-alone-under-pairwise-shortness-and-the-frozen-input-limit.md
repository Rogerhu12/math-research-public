# Total area under pairwise shortness suffices for uniform recovery

**Proved.** Let $F_t$ be a movie of smooth embeddings of a compact connected closed surface, continuous in the smooth topology. Suppose every image has reach at least $R>0$. Let $g_t$ be its induced metrics and $A_t$ the total areas. For each $t$ take *any* positive measurable finite-area quadratic form $H_t$ dominating just $g_0$ and $g_t$. No continuity of these auxiliary choices, and no simultaneous domination of other times, is required. Define
$$
       L=\sup_t\{2\operatorname{area}(H_t)-A_0-A_t\}.
$$
If $L$ is small, there is a new smooth movie, with initial parametrization and **all physical images unchanged**, whose maximum relative metric error against the true initial metric is at most $C_R\sqrt L$. The change of any marked position is at most $C_R\sqrt L$. In particular if the movie is short for one common metric $H$ it suffices to bound the single scalar
$$
          \operatorname{area}(H)-\min_t A_t\le \epsilon ,
$$
since then one can use $L\le 2\epsilon$. Shortness here permits arbitrarily small singular values.

### Exact minimum for each pair

Identify materials by $F_0$ and write $s\ge q>0$ for the singular values of $F_t\circ F_0^{-1}$, $J=sq$. The least possible pointwise area density of $H_t$ relative to $g_0$ is
$$
                 m=\max(1,s)\max(1,q)=\max(1,s,J).
$$
Indeed in an orthonormal frame for $g_0$ diagonalizing $g_t$, the larger eigenvalue of every dominator is at least $\max(1,s^2)$, the smaller at least $\max(1,q^2)$, by the variational characterization. Taking these two diagonal entries attains the product. This prescription across eigenvalue collisions is continuous by matrix functional calculus. It follows that the best $L$ is given by an explicit integral on each actual pair, with no choice of auxiliary field left.

The following inequality on densities has constant one:
$$
          (s-1)_++(1-J)_+ \ \le\ 2m-1-J.
$$
The first term is bounded by $m-1$ and the second by $m-J$. The result follows directly by [uniform recovery on the same movie](./R940-turning-integrated-strain-into-uniform-strain-on-the-identical-physical-movie.md). In particular the area of the pairwise upper form must be computed before integration. Equality of total areas of the individual images does not test shear or migration of the area density.

### Varying the movie, surface and target simultaneously

Normalize the initial diameter to one. Suppose there is a sequence as above with $L\to0$, one $R>.1$, marked displacement at least $\kappa-o(1)$ for a fixed $\kappa>.3$ and unmarked displacement at least $b-o(1)$ for a fixed $b>0$. The two tests may be at different times. Even if *every* input changes with the sequence, there is a **single** smooth closed material surface with a **single** positive Lipschitz metric and a compact connected family of exact $C^{1,1}$ embeddings with these limiting bounds. There are smooth movies on that one surface converging in uniform metric error to zero against this fixed metric, with the required strict geometry. Here are the details needed to pass to the free-input theorem.

Translate each pose continuously so a fixed label is at the origin, a choice preserving both tests. Take $h\to0$ slowly enough that the additive errors in the [two chord bounds](./R940-integrated-one-sided-stretch-and-area-loss-control-every-chord-in-both-directions.md) are at most $h$. Uniform boundedness of all current positions follows already from those bounds. In the initial surface take a maximal $r$-separated set for $r=\min(R/12,1/10)$ in spatial distance. Packing in the fixed ball bounds its cardinality uniformly. Its $2r$ balls cover and their intersections on the connected surface yield a connected graph, with adjacent centers at distance at most $4r<R/2$. Apply the forward chord bound along a simple chain and the two endpoint links.

Use an $h/4$-net in the initial surface. The uniform local graph over each tangent plane provides a point above every tangent vector of length $2h$ with height $O_R(h^2)$. Nearby net sites therefore give the initial spanning test with room. The net is connected by steps of length at most $10h$ by the same cover argument. The exact ball inequalities hold at all current sites, and the two chord tests hold with additive tolerance $h$. The current sites remain $O_R(h)$ dense by the first chord bound. Hence the two marked and unmarked observations on the nets lose at most $O_R(h)$, uniformly over rigid registrations by the triangle inequality. Subdivide the translated movie finely enough to have consecutive movements at most $h$, including both selected times. Now the [free metric and genus theorem](./R940-the-metric-and-genus-can-both-be-free-in-the-finite-component-search.md) applies with $D_*=1$. This proves the assertion.

The conclusion about a connected set of exact embeddings has no hidden exact path assertion. The reduction still requires a sequence of **actual** thick movies with vanishing area cost or another construction of the limiting set. A small fixed positive cost, even on the whole time interval, does not give that sequence.
