# One free open patch anywhere on the actual limiting surface suffices for descent

**Proved.** Fix the [smoothed initial sphere, its metric, six material axis points throughout time and both displacement witnesses](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). Keep that entire class of motions. In particular the initial diameter is less than $2.98825$. Use one fixed objective, specified below, within a factor $1+\eta$ of the unweighted maximum absolute log error, for arbitrary prescribed $0<\eta<1/4$. Let $E(R)$ denote its infimum among the smooth conformally registered three-mirror motions with minimum reach strictly greater than $R$.

For **almost every** $R\in(.298826,.298830)$, if $E(R)>0$, every minimizing sequence has a subsequence of individual poses converging to a maximizing embedded $C^{1,1}$ limit $X$ on which **there is no free open patch anywhere**. The exclusion uses the actual limit. More precisely the following two conditions cannot hold together at any material point:

1. On a neighborhood the absolute principal curvatures have essential supremum strictly less than $1/R$.
2. There is no distinct partner giving equality $1/R$ in the two-point normal-chord quotient, with that point in either position.

It suffices that the upper left slope in (1) of the [actual-limit argument](./R940-recovering-a-free-region-of-the-actual-limit-despite-curvature-peaks-in-the-approximants.md) be finite for the present infimum. The new proof includes planar and spherical patches, without charging any material point on them or requiring control of a second variation. The new objective is chosen **once** across all motions and tube thresholds. It has the same zero-infimum question as the unweighted fixed metric cost. The minimizing sequences in its conclusion are for this objective.

## A bounded scalar depending on the image

Let $\mathcal D_X(y)$ be the signed distance to the image, positive on the exterior and negative in the bounded component. Let $z_j$ enumerate a dense subset of $\mathbb R^3$ such as the rational triples. Fix a smooth nondecreasing function $0\le H\le1$ with $H'>0$ on $(-.02,.02)$ and $H'=0$ off $[-.04,.04]$. Define
$$
              S(X)=\sum_{j\ge1}2^{-j}H(\mathcal D_X(z_j)).
$$
Use the weight $W_0(x)$ of the nested round nets in the fixed initial metric proof with parameter $\eta/2$. Set
$$
       \mathcal E(X)=\max_x\frac{|w_X(x)-u(x)|}
                                 {W_0(x)+(\eta/2)S(X)},             \tag{1}
$$
where $X^*e=e^{2w_X}\sigma$, $g=e^{2u}\sigma$. The motion cost is the maximum of (1) over the entire time interval. Since $S$ is constant in the label variable, the same net difference inequality holds. Common log and tube bounds imply a common Lipschitz constant on $w_X-u$ by the [Gauss estimate](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md). Hence for any fixed positive lower cutoff on the cost there is one finite round net capturing all maximizers above that cutoff in that window. These two facts use no modulus of the second forms.

For a physical velocity $V$ along $X$ the differential of the image functional is
$$
             D S_X[V]=-\sum_j2^{-j}H'(\mathcal D_X(z_j))
                         N_X(p_j)\cdot V(p_j),                    \tag{2}
$$
with $p_j$ the nearest label in the indicated band and $N_X$ the outward normal. Terms outside the band are taken to be zero. There is no material velocity contribution from restoration of conformal coordinates. To justify the use of (2) along smooth paths, differentiate
$z_j=X(p_j)+\mathcal D_X(z_j)N_X(p_j)$ and pair with $N_X$. Uniqueness and nonfocality follow from the tube, also when the signed distance is zero. This gives (2) for the actual inputs.

The values and linear functionals in (2) on convergent fields extend continuously to the compact normalized limits with the common tube bound, in $C^1$ for maps and $C^0$ for fields. Distances converge by uniform convergence; the sign away from the image is stable by the degree of the radial projection about the test point, or by the intervening small graph isotopy. In the band the nearest labels converge by compactness and uniqueness, and the outward normals by $C^1$ convergence. The same reasoning holds for a summand crossing the band boundary since $H'$ vanishes there. The omitted derivative tail is bounded by $2^{-n}\|H'\|_\infty\|V\|_\infty$ after $n$ terms. Thus for the uniformly $C^2$ bounded short steps of the actual-limit argument the expansions have uniform $o(s)$ remainder on the compact class. Indeed the intermediate straight steps keep a common tube of at least $R/2$ by the uniform short- and long-chord estimates there, and integration of the continuously varying derivatives gives the assertion. The limit functional in (2) only needs to be a continuous limit of these derivatives.

## A localized field with an order-one response and vanishing influence on every active label

Suppose the cost of a limiting pose is $e_*>0$ and the two conditions of the theorem hold somewhere. The free region is open by the actual-limit proof. Choose a smaller open patch with closure in that region, avoiding all net points, coordinate mirrors and axes, with distinct reflected copies. There is some $z_j$ at signed distance in $(-.02,.02)$ whose nearest point is in this patch: a neighborhood of any one of its image points has this property by uniqueness and continuity in the tube. Fix this one $j$ and write $a=X(p_j)$, $n=N_X(p_j)$.

Take a smooth ambient field equal to $-n$ at $a$, cut off by a nonnegative bump of scale $h$ in the ball about $a$, and reflect it to the other copies. Its first spatial derivatives are bounded by $C/h$. For small enough $h$ all its support on the surface stays in the patch and its copies, and the normal component is nonpositive everywhere by continuity. Thus
$$
               D S_X[V_h]\ge 2^{-j} H'(\mathcal D_X(z_j))>0        \tag{3}
$$
independently of further shrinking. Neither mirror averaging nor another measurement at the same nearest label can cancel this gain.

On the other hand each prescribed net log derivative tends to zero as $h\to0$. Indeed the local metric term in (2) of the [conformal derivative calculation](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) vanishes at every net label, and the infinitesimal Beltrami term is supported on material area $O(h^2)$ with magnitude $O(1/h)$. The area estimate follows from the lower distance comparison and the common metric bounds. Take stereographic infinity off the small patches and the net. The Cauchy kernel and its first derivative are bounded from these patches to any net point. Averaging the solution over the mirrors still has value and derivative $O(h)$ there; there are only finitely many points in the invariant net. The old log derivatives are bounded. This proves the assertion.

Let $D(x)=W_0(x)+(\eta/2)S(X)$. At an active label the derivative of the signed quotient, with the active sign chosen, is
$$
          \frac{\operatorname{sign}(w_X-u)\dot w_X
                         - e_* (\eta/2) D S_X[V_h]}{D(x)} .
$$
It is strictly negative at **all** active labels for sufficiently small $h$ by (3). Fix that $h$ before taking a step. In particular the large higher derivatives of the chosen field are finite constants. No derivative estimate uniform as $h\to0$ is needed.

## Uniform passage through the time interval

Assume $E(R)=e_*>0$ and take any minimizing sequence. Use the compact closure of the normalized poses and the nested intersection of its tails, in $C^{1,\alpha}$ for immersion and log as before. By continuity of (1) no limit has cost greater than $e_*$. Suppose every maximizing limit has a free patch. At each, multiply the preceding field by a fixed constant so the active weighted derivatives are below $-4$. Use the local velocity
$$
                  A\circ Y+C\chi(Z-Y)
$$
of the actual-limit proof to transfer to nearby smooth poses with upper derivative at most $\varepsilon$ on near-active normal-chord quotients. Here $Z$ is a smooth approximation of that limiting pose on the free patch, and the correction is small in $C^{1,\alpha}$ after $C$ is fixed. By (2) its extra contribution to the new scalar can be made arbitrarily small as well. Thus these signed objective derivatives are still below $-3$ on a neighborhood. The use of the neighborhood is essential because nearby actual poses might have almost saturated curvature inside the selected patch.

At a strictly submaximal limit take zero. Take a finite subcover, preserving the inactive gaps on the fixed net in each neighborhood. Apply the same time partition as in the actual-limit proof. The new scalar derivative is linear in the velocity and its expansion is uniform, so on the original motion all near-maximal net values improve by at least $2s$ for sufficiently small common $s>0$, with all other net values remaining below $e_*$ by a fixed gap. Initial time and the six marks are preserved; the larger normalization bounds and net property hold throughout. Thus again
$$
                        E(R-3R^2\varepsilon s)\le E(R)-s.
$$
This contradicts the finite upper left slope by taking $\varepsilon$ small enough before choosing the finite cover and step size. Hence a maximizing limit with empty free region exists.

Finally the cost in (1) lies between $1/(1+\eta)$ times the unweighted log error and that error itself. Thus zero infimum is unchanged. The preceding argument does not show that a closed sphere with no free patch is geometrically impossible. In particular dense essential curvature saturation and open sheets of distinct contacts must still be addressed.