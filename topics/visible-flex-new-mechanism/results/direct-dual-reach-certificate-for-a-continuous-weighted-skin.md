# A three-dimensional dual cover for the reach of an entire continuous weighted skin

Consider a nonempty compact family $J$ of generators $(c,w)\in\mathbb R^3\times[0,\infty)$, where $w=2q^2$ and $q$ is the physical singleton radius. At half shrink the entire body is the sublevel $\{S\le0\}$ of
$$
 S(x)=\min_\lambda\left\{|x-y|^2+\tfrac12\operatorname{Var}_\lambda c-\tfrac12\operatorname{mean}_\lambda w\right\},\qquad y=\operatorname{mean}_\lambda c.
$$
The minimization may use probability measures or finite convex combinations. They give the same means and objective since the convex hull of $(c,|c|^2-w)$ is compact in finite-dimensional space. We treat the distance from the full regular boundary to its medial axis.

## Exact dual criterion

On the convex hull of all centers set $\phi(y)=\min_{\operatorname{mean} c=y}\operatorname{mean}(|c|^2-w)$, extended by $+\infty$ elsewhere. It is closed convex by compactness. In the identity
$$
 S(x)=|x|^2+\min_y\{\tfrac12|y|^2-2x\cdot y+\tfrac12\phi(y)\}
$$
the unique minimizer is $y=\operatorname{prox}_{\phi/2}(2x)$. Thus $\nabla S=2(x-y)$ is globally 2-Lipschitz: the reflected proximal map is nonexpansive by monotonicity of the subdifferential. Explicitly, the two optimality inclusions give $(\Delta(2x)-\Delta y)\cdot\Delta y\ge0$, and subtracting $2\Delta y$ from $\Delta(2x)$ therefore does not increase its norm.

Put $a=2x-y$, $\theta(a)=\min_{(c,w)\in J}(|a-c|^2-w)$ and $J_a=\{(c,w): |a-c|^2-w=\theta(a)\}$. Optimality says $2a\in\partial\phi(y)$, equivalently $y$ lies in the convex hull of centers in $J_a$. To see the second statement, minimize $\phi(y')-2a\cdot y'$ over all means. The minimum is $\theta(a)-|a|^2$, and every minimizing combination is supported on the attaining generators. Conversely any such combination is optimal. Since $x=(a+y)/2$,
$$
 S(x)=\theta(a)/2-|a-y|^2/4,\qquad \nabla S(x)=a-y .
$$
Therefore every zero has $\theta(a)\ge0$ and gradient length $\sqrt{2\theta(a)}$.

For a target $\rho>0$, exclude $|a-y|^2=2\theta(a)$ for every $0\le\theta(a)\le2\rho^2$ and $y\in\operatorname{conv} J_a$ (here $\operatorname{conv}$ uses the centers). Then the full zero level is compact regular $C^{1,1}$ and has reach at least $\rho$. Indeed outside a large ball $S>0$, because the centers and weights are bounded; if some $w>0$, the sublevel has nonempty interior. At its zero level, Taylor's formula gives
$$
 |\nabla S(x)\cdot(z-x)|\le |z-x|^2 \qquad (S(z)=S(x)=0).
$$
Every boundary normal hence has both open tangent balls of radius $\rho$ free of other boundary points. Equivalently, if an ambient point at distance $d<\rho$ had two different nearest points $x,z$, the equation for equal distance would contradict this Taylor inequality at $x$, since the nearest vector there is a multiple of the normal. Thus the full level set, including all components, has the claimed reach.

## Four boxwise rational exclusions

In a Cartesian dual box $A$ enclosing a possible $a$, keep all generator panels that can contain an active generator when $0\le\theta\le2\rho^2$. Each panel has a coordinate box containing every true center and a second box containing at least one actual generator of that panel. Each has lower and upper bounds for $w$. The minimum of the squared box-to-panel distances minus upper weights is a lower bound for any possible $\theta$. The minimum of the largest squared distances to the single actual-site boxes minus lower weights is an upper bound. Intersect the resulting interval with $[0,2\rho^2]$, giving $[l,t]$. Empty intersections are discarded. A panel whose lower distance-power exceeds $t$ can be forgotten by all descendants. Lost panels from parents cannot contain an active site under the target condition.

1. If every remaining upper weight is less than $l$, convexity of squared distance gives $|a-y|^2\le\theta+\max w<2\theta$.
2. If the distance from $A$ to the box hull of all remaining centers exceeds $\sqrt{2t}$, every candidate mean gives $|a-y|^2>2\theta$.
3. Pick any auxiliary witness $b\in\mathbb R^3$. For an active combination,
$$
 |a-y|^2-2\theta=\operatorname{mean}w-\operatorname{Var}c-\theta
 \ \ge\ -\theta-\max_{J_a}(|c-b|^2-w).
$$
The inequality uses $\operatorname{Var}c=\min_v\operatorname{mean}|c-v|^2$. If the largest squared distance from $b$ to every remaining panel box minus its **lower** weight is strictly less than $-t$, the right hand side is positive.
4. Pick a nonzero integer vector $v$. Let $d=\min_{a\in A}v\cdot a-\max_{\rm panels,\,c}v\cdot c$. If $d>0$ and $d^2>2t|v|^2$, every candidate mean is too far by Cauchy–Schwarz.

Every final exclusion uses integer inequalities. The floating weighted miniball is used only to propose an integer $b$, which is checked against all candidate boxes. A search that exhausts its visit or depth allowance writes every unresolved box and reports an inconclusive result. Its frontier can be addressed by digest and resumed with tighter panels or a larger search. A completed chain covers the original full domain only if all its stages have matching family, coordinate scale, target and frontier. Every $a$ of concern lies in the initial rectangular hull of the generator centers expanded in every coordinate by $\sqrt{2\rho^2+\max w}$, by selecting one true active generator. Thus no unbounded exterior region remains.

## Addressed continuous input

The generator family is the complete exact closed Frenet ribbon center $c=P-rn$, together with twelve fixed additional centers. Each original panel is the box hull of all four rounded corners expanded in each axis by the certified Euclidean node error plus the coarser panel's pure-second-derivative interpolation bound. Its true reference generator is the first corner enlarged only by the node error. The periodic last-to-first strip and both transverse edges are included. Auxiliary center coordinates are exact dyadics. In each of the three four-site orbits the new common squared radius is the minimum of the original four weights $q_j^2$ and the four downward-rounded certified continuum cap bounds. The corrected weights define the exact new **continuous** family in the return.

Integer coordinates are in units $K^{-1}$ and powers in $K^{-2}$. Center and single-site boxes are rounded outwards, all weights use both rounded endpoints, and $2\rho^2K^2$ is rounded up. Signed 64-bit products are used only after verifying $|c_i|,|a_i|<2^{29}$ and $w,2\rho^2K^2<2^{58}$ in the scaled units. Squared projections use signed 128-bit products. A finer resume may retain a larger parent root domain. Roots lost by replacing an earlier over-enclosure contain no possible active generator under the power hypothesis; keeping the union of the boxes is an additional convenience for exact resumption.

This calculation concerns the entire new skin. Showing that its marked ribbon occurs with the specified normal also uses the distinct original-to-original and auxiliary interpolation conditions. Connectedness, topology, relative $C^2$ smoothing, and a common closed material metric need their own arguments even if the dual cover succeeds.


## Exact BVH and covering local frontier ancestors

A tree node stores the box hull of every descendant panel and the largest descendant upper weight. Its box distance squared minus that largest weight bounds every descendant's possible power from below. Discard it only when this bound exceeds the target power upper bound or a retained uniform upper bound from a genuine generator. The latter upper bound is obtained from the maximum distance to a panel's enclosed true sample and its lower weight. Searching for a better sample may also prune nodes whose lower bound cannot improve the incumbent upper bound. Always keep the actual sample realizing that incumbent. Thus every active generator under the target hypothesis remains available; the four final exclusions are unchanged exact integer comparisons.

On resumption an old unresolved box can be enlarged to a containing ancestor in the original aligned binary subdivision, and identical ancestors can be deduplicated. If an old box crosses a cut, the implementation keeps that old box itself. Every old unresolved box is therefore covered by at least one new root. Previously decided areas are not needed, although enlarging an unresolved region may harmlessly recheck part of a neighboring decided region. Retaining the old full root as part of the domain prevents an enclosure change from losing any frontier. A zero child frontier together with the addressed successful parent exclusions still proves the entire original domain; no disjointness of the new local roots is required.
