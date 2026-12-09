# Initial diameters of the two endpoint-changing tori

The seven- and fourteen-step physical families in the [secant construction](R940-bounded-secants-to-actual-material-points-release-both-torus-images-with-an-exact-initial-diameter-bound.md) satisfy the following independent bounds for the diameters of their new initial surfaces.

| Physical family | Directed lower chord | Directed upper bound |
|---|---:|---:|
| First seven steps | $2.6345546110379082$ | $2897004439384729435027279/1099511627776000000000000<2.634810188634$ |
| Fourteen steps | $2.6344548359149123$ | $724255760999517136588851/274877906944000000000000<2.634827109431$ |

The upper bounds improve the previous common convex-hull cap $D=2.634864521179$. Every subsequent material diffeomorphism preserves them. The reported lower bounds use actual world chords between specified raw material parameters.

## Coupling the masses at two arbitrary points

At an initial material point $p$ the new position is the barycenter of the probability measure
$$
 \mu_p=(1-\sigma_p)\delta_{X(p)}+\sum_i \alpha_i(p)\delta_{A_i},
 \qquad
 \alpha_i(p)=\frac{w_i(p)}{\sqrt{1+|A_i-X(p)|^2}},\quad \sigma_p=\sum_i\alpha_i(p).
$$
Here $A_i$ are ten actual material points on the previous initial surface, the quintic coefficients $w_i$ are nonnegative, and $\sigma_p\le1$. For any two such measures, Jensen's inequality bounds the distance between their barycenters by the expected distance of any coupling. If a chosen flow transports $f_{ij}$ units from fixed atom $A_i$ to fixed atom $A_j$, all remaining masses can be coupled at cost at most $D$ per unit. Consequently
$$
 |Y(p)-Y(q)|\le D-\sum_{ij}f_{ij}(D-|A_i-A_j|).
$$
A feasible flow gives a valid upper bound regardless of optimality.

The computation subdivided each material coordinate into 48 and 60 intervals, respectively. All 2,880 rectangles respect the original spline knots. For each anchor, the code converts the active one-dimensional polynomials to degree-five Bernstein form over each subinterval and rounds all nonnegative controls downward. Tensor products and the original nonnegative physical coefficients then give directed lower bounds for $w_i$ on every complete rectangle. Dividing by $2.81839>\sqrt{1+D^2}$ gives valid lower bounds for $\alpha_i$. All 45 distinct distances between the true anchor positions are enclosed by 192-bit interval evaluation. For every rectangle pair the calculation first matches the shared mass at identical atoms, then assigns residual mass in decreasing order of certified savings. Nonnegative masses, integer rounding and the remaining flow constraints are checked directly.

An independent directional estimate used 1,728 boxes covering unoriented normals. With $K=\mathrm{conv}\,X(M)$, $B=\mathrm{conv}\{A_i\}$, and lower masses $\ell_{ci}$ on cell $c$, set $\sigma_*=\min_c\sum_i \ell_{ci}$, $m(n)=\min_c\sum_i\ell_{ci}(h_B(n)-n\cdot A_i)$. The resulting width bound is
$$
 w_Y(n)\le D-\sigma_*(D-w_B(n))-m(n)-m(-n).
$$
Indeed $h_K(n)-n\cdot Y(p)$ is at least $\sigma_*(h_K(n)-h_B(n))+\sum_i\ell_{ci}(h_B(n)-n\cdot A_i)$, and $w_K\le D$. The coupling estimate gave the larger guaranteed savings for both physical families, exceeding $.00005433254$ and $.00003741174$.

For the lower bound, a numerical search selected a pair of material parameters. At the selected binary parameters the full nineteen-layer inverse lift and physical spline inverse were enclosed before evaluating all ten anchor corrections and the resulting chord. On the fourteen-step surface the chosen pair was $(.9412871573603779,.9286930764249608)$ and $(.44992244826207917,.4160847461559407)$. The directed chord interval has radius below $6.82\times10^{-47}$. This suffices for the lower bound without any maximum-point assumption.

[Source for the complete mass coupling, directional bound and true endpoint chords](../scripts/r940_enclose_the_new_actual_initial_diameter_of_both_endpoint_released_tori_by_matching_their_positive_anchor_masses_and_certifying_real_chords.py). Run [48222728649](https://github.com/Rogerhu12/math-research-public/actions/runs/48222728649), job 148026719082, artifact 16245314118, SHA-256 a2fa8e5fafa4984fbd82bb038e7a732a98d5583edff6a884974b641908773a91.
