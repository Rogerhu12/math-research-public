# Two compact supports can be incompatible at both endpoints of every long chord

Let $Y$ be one time slice of the closed surface. Consider the actual update $Y' = sY + \sum_j a_j V_j(Y)$, where $s>0$, $V_j$ is supported in the world ball $B(c_j,r_j)$ and $|a_j V_j|\le w_j$. All centers, support radii, scales and coefficients at a time knot are fixed. For the twelve supported layers evaluated here the magnitudes use the rational upper bounds already used in the endpoint proof.

Fix a parent chord of length at least $L>2\max_j r_j$. Each support acts at most at one of its two ends. Join supports $i,j$ by an edge when

$$r_i+r_j<|c_i-c_j|<L-r_i-r_j.$$

The first inequality excludes their both acting at one end. The second excludes their acting at opposite ends, by the triangle inequality along the two radii and the line of centers. The active supports therefore form an independent set. Their displacement of the chord vector has norm at most the largest weight of such a set. All edge decisions can be made by strict comparisons of rational squares. Coincident centers may be combined by adding the weights and retaining the larger radius.

A partial enumeration also produces a valid upper bound $U(L)$. Branch on a vertex $v$. A set either excludes $v$, or includes $v$ and excludes its neighbors. At the enumeration limit, partition the remaining graph into cliques and sum the largest weight in each clique. The partition covers every remaining vertex and an independent set uses at most one vertex in each clique. If $L\le2\max r_j$ the elementary bound $2\sum_j w_j$ applies. These alternatives keep the conversion directed even when the exact maximum combinatorial cost is unnecessary.

For a genuine diameter upper bound $D$ set $L=D-2\sum_j w_j/s$. A shorter parent chord has image length at most $sD$. A longer one has length at most $sD+U(L)$. Conversely, an existing chord of length at least $d$ has new length at least $sd-U(d)$. Propagate the latter inequality separately at initial and terminal time. If the new terminal diameter lower bound is $d_1$ and the new initial diameter upper bound is $D_0$, the image motion modulo all rigid motions is at least $(d_1-D_0)/2$. The two original registered material witnesses retain their independently calculated motion lower bound. The support sets concern only the two image diameters.

[Endpoint diameter and its derivative](R940-compact-world-supports-reduce-the-endpoint-diameter-budget-and-differentiate-the-required-torus-radius-under-physical-steps.md). [Transport of the actual middle-phase curvature data](R940-both-monotone-inverse-shears-transfer-complete-directed-physical-torus-jets-through-all-later-world-layers.md).
