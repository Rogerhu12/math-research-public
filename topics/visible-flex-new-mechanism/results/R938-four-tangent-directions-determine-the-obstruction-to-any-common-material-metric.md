# Four tangent directions determine the obstruction to any common material metric

Let $X_t:M\to\mathbb R^3$ be a fixed family of immersions of a compact smooth material surface, with $dX_t$ continuous jointly in $t\in[0,1]$ and in the material point. All times use the same material labels. At one point and in any frame put $H_t=(dX_t)^T dX_t$. The objective here is the relative spectral error. [R892, Section 2](R892-whole-cap-three-component-metric-fitting-and-frozen-clock-cones.md) gives its attained pointwise Loewner minimax problem over positive definite forms. This paper gives its dual witnesses for a whole motion, a smooth global selection result with strict tolerance, and a shape correction involving the actual physical frames at up to four times.

## The dual formula

Work at one material point $p$. Temporarily use a Euclidean unit circle of tangent directions in the chosen coordinate frame. Write $q_t(v)=|dX_t(v)|^2$ and $D(v)=vv^T$, so $\operatorname{tr}D(v)=1$. An admissible comparison consists of two positive probability measures, both finitely supported on pairs $(v,t)$, satisfying
$$
  \sum_{+} a_iD(v_i)=\sum_{-} b_iD(w_i).
$$
Put $P=\sum_+ a_i q_{t_i}(v_i)$ and $Q=\sum_- b_i q_{s_i}(w_i)$. There are only two kinds of tests needed.

1. Use one material line on both sides, with any two physical times.
2. Use two directions on each side. In the plane of trace-one matrices, the two line segments joining the corresponding two pairs of matrices $D(v)$ intersect. Use the barycentric weights of this intersection on each segment. For four distinct lines this is exactly the alternating cyclic order on the projective circle. Either assignment of the two signs is allowed.

The infimum of the error over positive definite common metrics at $p$ equals
$$
       E(p)=\sup_{\text{these tests}}\frac{P-Q}{P+Q}.
$$
The zero test is available by comparing one time with itself. The statement is invariant under changing material frame. In a single test one can choose each positive time to maximize its own directional value and each negative time to minimize its own.

For the proof, a target $G$ at tolerance $0\le\eta<1$ must satisfy all scalar half spaces
$$
 \frac{q_t(v)}{1+\eta}\le \langle G,D(v)\rangle
 \le\frac{q_t(v)}{1-\eta}.
$$
Every admissible comparison therefore gives $(1-\eta)P\le(1+\eta)Q$. Conversely, if the intersection is empty, a finite subsystem already has empty intersection. Indeed the six inequalities using one time and $e_1,e_2,(e_1+e_2)/\sqrt2$ bound all three entries of $G$. Their intersection is compact, and it suffices to intersect the other closed half spaces there. Helly's theorem in the three-dimensional space of symmetric matrices gives an infeasible subsystem of at most four scalar inequalities. The finite Farkas alternative gives nonnegative dependence weights on their normal vectors and a strictly inconsistent constant term. Both signs occur since all $D(v)$ have trace one. Taking traces gives equal positive masses, which can be normalized to one. The resulting comparison satisfies $(1-\eta)P>(1+\eta)Q$.

The trace-one direction matrices are the extreme circle of a closed disk, in coordinates $(D_{11}-D_{22},2D_{12})=(\cos 2\theta,\sin 2\theta)$. A single matrix on either side can equal a positive convex combination only of the same material line. In this case selecting the largest value on one side and the smallest on the other gives a single-line witness at least as strong. With two matrices on each side the common matrix lies on their two chords. Coincident chords decompose into single-line comparisons, and a common endpoint has the same reduction. In all other cases the chord intersection gives exactly the second type of witness. This proves the converse for every $\eta$ below the optimum and hence the formula. Uniform immersion on a compact domain supplies an a priori feasible error strictly below one. A change of frame transforms all linear inequalities by congruence and preserves their feasibility.

Single-line tests alone can underestimate the error. Take three forms $H_j=I+\rho(2v_jv_j^T-I)$ with $0<\rho<1$ and axes at angles $0,\pi/3,2\pi/3$. Averaging a feasible target over the rotations by $\pi/3$ gives a scalar target. The best scalar comparison has error $\rho$, attained with $G=I$. Equality at a single line in the dual lower bound would require an eigenvalue $1+\rho$ for one form and $1-\rho$ for another on that same line. None of the three axes is perpendicular to another; compactness of the circle makes the single-line supremum strictly smaller. Joining these three forms by straight positive-definite segments leaves all directional extrema unchanged. This example concerns tangent forms at one point.

## Selection on the whole material surface

The infimum of the uniform relative spectral error over all smooth positive definite material metrics is $\sup_{p\in M}E(p)$. The lower bound follows by restriction. For the upper bound take $e=\sup E<\eta<1$. At each $p$ choose a feasible common form at some tolerance between $e$ and $\eta$. Extend its components as constants in a local smooth chart. At tolerance $\eta$ both matrix inequalities at $p$ have a strict margin, uniformly in time by positivity and compactness. Joint continuity preserves both throughout a neighborhood of $p$. Choose a finite subcover and a smooth partition of unity subordinate to it. The sum of these local target tensors with partition weights is smooth, positive definite, and satisfies both full inequalities at every time and label because both are affine in the target tensor. This argument concerns the infimum and gives no smooth selection guarantee exactly at its endpoint. It permits a general material metric. A target required to be the induced form of a prescribed physical endpoint has the extra endpoint constraint.

## A finite shape step from an actual obstruction

The four physical times can differ, and all their actual spatial positions may move. Fix one admissible test and a desired tolerance $\eta<1$. Denote the moving physical vectors on its two sides by $A_i(c)=dX_{t_i,c}(v_i)$ and $B_i(c)=dX_{s_i,c}(w_i)$. Suppose the chosen physical position step is affine in $c$ on these labels and let $B_i^0=B_i(0)$. The convex finite constraint
$$
 (1-\eta)\sum_+ a_i |A_i(c)|^2
 \ \le\ (1+\eta)\sum_-b_i
 \big(2B_i^0\cdot B_i(c)-|B_i^0|^2\big)
$$
suffices for this true test. It agrees in value and first variation at zero, because the difference between the true and supported right sides is $(1+\eta)\sum b_i|B_i(c)-B_i^0|^2$. Its exact differential at zero uses the columns of all the displayed physical vectors. A violated test can thus drive simultaneous changes of the contributing physical frames without imposing one selected endpoint as the target. Other directions, times, metric selection, amplitudes and both ball orders remain separate conditions.

For certificates, use rational material directions $w\in\mathbb Q^2\setminus\{0\}$ and form the exact rank-one matrices $ww^T/(w^Tw)$. Intersect the two rational chords to obtain rational normalized weights. Directed enclosures of the actual tangent vectors give a lower bound $P^-$ and an upper bound $Q^+$ for their weighted squared lengths in normalized material directions. If $P^->Q^+$, the strict ratio $(P^--Q^+)/(P^-+Q^+)$ is a lower bound against every common target on that same trajectory, independent of other material boxes. Floating-point tests provide a label, times and directions for such an enclosure. They cannot certify the whole error from above.
