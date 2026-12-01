# Optimal physical linear stretching on a closed material surface and a smooth path with prescribed endpoint stretches

The [R935 anisotropy theorem](R935-the-optimal-common-linear-anisotropy-and-an-exact-Euclidean-conformal-realization.md) uses an angular distortion cone that allows a subsequent pointwise scale and then asks whether one Euclidean conformal map realizes those scales. Its [two returned families](R935-two-returned-time-dependent-spatial-transformations.md) test actual time-dependent transforms. The [earlier B11 frame theorem](R940B-moving-positive-spatial-frames-on-a-nonaffine-material-motion.md) gives affine curvature and ball supports and full-time cubic Gram bounds at a fixed material label on an affine segment. The [R938 rolling search](../scripts/r938_positive_space_matrices_on_the_whole_rolling_sphere_and_exact_finite_ordered_contact_supports.py) uses finite ordered-contact and Gram cuts. Here one global matrix per time must realize the full Gram scale on the entire closed material. We characterize its exact continuum optimum, its sparse lower witnesses, and its smooth near-optimal time paths.

Let $M$ be a compact closed surface, $g$ a positive continuous metric, and $X:M\to\mathbb R^3$ a $C^1$ immersion. For each $g$-unit tangent vector $u$ set $v=dX(u)$. Let $V$ be this compact set of **physical vectors at the original material labels** and put $m=\min_V |v|>0,\ L=\max_V|v|$. For a symmetric matrix $H$ define
$$
e(H)=\max_{v\in V}|v^T H v-1|.
$$
For $H>0$ this is exactly the worst relative operator error of all three Gram components of $H^{1/2}X$ against the same $g$. Every invertible linear change of position gives such an $H$; its orthogonal factor is immaterial for the metric. Translations can be chosen freely.

## An exact alternative with at most seven material tangents

The minimum over symmetric $H$ is attained at a positive definite matrix. Its value is
$$
 e_*=\max\left\{\left|\sum_{i=1}^k b_i\right|:\ 
 k\le7,\quad v_i\in V,\quad
 \sum_{i=1}^k b_i v_i v_i^T=0,\quad\sum_{i=1}^k |b_i|=1\right\}.
$$
Repeated test vectors may be used in the zero-error case. When $e_*>0$, the vectors can all be taken from the active unit material directions of a minimizing stretch, with both signs of error represented.

**Proof.** Every ambient line direction occurs among the directions of $V$. Given a unit vector $a$, take $n\perp a$ of unit length. At a maximum of $n\cdot X$, the image of the differential is all of $n^\perp$ by immersion and the absence of boundary. A preimage of $a$ can be normalized in $g$. The scalar trial $H_0=2I/(m^2+L^2)$ gives $\bar e=(L^2-m^2)/(L^2+m^2)<1$. If $e(H)\le\bar e$, testing a vector in every ambient line gives
$$
 (1-\bar e)I/L^2\ \le H\ \le (1+\bar e)I/m^2.
$$
This compact sublevel argument proves existence and positivity, even if the minimization initially allows indefinite matrices.

For any listed relation, evaluation on $H$ gives $|\sum b_i|\le e(H)$. Conversely at a minimizer $H_*$ with positive error consider the signed matrices $s vv^T$ for the active pairs $s=\pm1,\ s(v^T H_* v-1)=e_*$. Their convex hull contains zero. Otherwise a separating matrix gives a direction of strict decrease simultaneously on this compact active set. The strict inequality persists in a neighborhood, and on the compact remainder the objective starts strictly below $e_*$. A sufficiently short step then reduces the maximum, a contradiction. In the six-dimensional symmetric matrix space, any convex combination giving zero reduces to at most seven terms by successively eliminating affine dependence. For their nonnegative weights $\theta_i$, take $b_i=\theta_i s_i$. Multiplying the active value equations by $\theta_i$ and summing gives $e_*=-\sum b_i$. All nonzero dyads are positive semidefinite and have positive trace, so cancellation requires both signs. If $e_*=0$, every relation has sum zero and two copies of one vector with opposite weights suffice. This proves the formula.

## Finite refinements, including imperfect cancellation

On nested finite subsets whose union is dense in $V$, the finite minima over symmetric matrices increase to $e_*$. Indeed the dyads of $V$ span the symmetric matrix space since every physical line direction occurs. Finitely many of the dense sample dyads already span it. From that stage the sampled bound $\bar e$ puts every minimizer in a fixed bounded set, by controlling the six coordinates in a spanning test basis. A convergent subsequence of minimizers then obeys every bound in the dense union and hence on $V$. This proves the limit. Every cluster point is positive definite by the uniform lower bound above, so the finite minimizers are eventually positive definite as well.

With a verified physical-vector cover of radius $d$ by true sample vectors, the sampled error at an assigned $H$ plus $2L\|H\|_{\rm op}d$ bounds the continuum error. This follows by factoring the difference of the two quadratic values. For lower bounds, an approximate dependence can be used with its actual residual $E=\sum_i b_i v_i v_i^T$. At a minimizer, the preceding sublevel bound and $|\operatorname{tr}(H_* E)|\le\|H_*\|_{\rm op}\|E\|_*$ give
$$
 e_*\ \ge\ \frac{|\sum_i b_i|-(1+\bar e)\|E\|_*/m^2}{\sum_i|b_i|}
 \qquad(\sum_i|b_i|>0),
$$
where $\|E\|_*$ sums its absolute eigenvalues. Thus certified intervals for actual tangent data and a true lower speed bound can replace a purported exact floating-point dependence.

## Whole-time realization while preserving measured endpoint geometry

Let $t\mapsto X_t$ be continuous into $C^1$ on $[0,1]$, with all $X_t$ immersions and the material $g$ fixed. Write $e_t(H)$ for the same test. Prescribe any two positive definite endpoint matrices $H_a,H_b$. The minimum $h(t)=\min_H e_t(H)$ is continuous. Indeed the minimum and maximum lengths of the true unit tangents over the full compact time interval give uniform positive $m$ and finite $L$. The same scalar trial and the sublevel bounds above put at least one minimizer for every time in a single compact set of matrices. The function $e_t(H)$ is jointly continuous there by compactness of the material unit tangent bundle, so its minimum on that fixed set is continuous. The infimum of the all-time maximum among smooth positive definite matrix paths having these endpoints equals
$$
 E_*=\max\{e_0(H_a),e_1(H_b),\ \sup_{0\le t\le1}\min_H e_t(H)\},
$$
where the subscripts in the first two terms denote time. The lower bound follows by evaluation. For any $\epsilon>0$, each interior time admits a constant matrix good to $E_*+\epsilon$ throughout a neighborhood, since the unit tangent bundle is compact and $dX_t$ is continuous there. At the endpoints take the prescribed matrices and one-sided neighborhoods. Choose a finite subcover, and a smooth partition of unity with the designated endpoint weight equal to one near each corresponding endpoint. Smaller one-sided intervals can be reserved for these weights before forming smooth bump functions. The weighted sum is positive definite, takes the prescribed endpoint values, and achieves the same uniform bound by convexity in $H$. Its positive square root $A(t)$ is smooth: at a positive root $A$, the derivative of the squaring map is $J\mapsto AJ+JA$, invertible on symmetric matrices since all pairwise eigenvalue sums are positive. This constructs the physical family $A(t)X_t$ at unchanged labels. A source path of embeddings continuous into $C^2$ retains these properties.

There is a quantitative way to keep an existing two-sided normal-ball certificate. If the source at a given time satisfies $|d|^2\ge2r|n\cdot d|$ for every chord $d=X(q)-X(p)$ and every unit normal $n$ at $p$, its image by $A$ satisfies the same inequalities at radius $r\sigma_{\min}(A)^2/\sigma_{\max}(A)$. The transformed normal is $A^{-T}n/|A^{-T}n|$. Substitute it into the inequality and use $|Ad|\ge\sigma_{\min}|d|$ and $|A^{-T}n|\ge1/\sigma_{\max}$. Both physical orders are covered. For a compact boundaryless embedded surface these inequalities guarantee uniqueness of a nearest point at distances below that radius: two nearest points about such a center would give equality for the smaller distance and violate the displayed chord inequality. This argument requires a source ball certificate at that time.

For the [two returned B1 physical endpoint shapes](../notes/2026-12-01-r940b1-two-absolute-physical-endpoints-and-the-certified-wide-image-on-the-original-metric.md), taking $H_a=H_b=s^2I$, $s>0$, preserves both endpoint lower bounds relative to the new full initial diameter by common scaling. Interior stretches may be selected independently by the construction, at the cost of the two prescribed endpoint errors. General endpoint stretches require new material and unlabelled image bounds. The matrix search, its finite cuts, and this theorem address affine physical changes of the specified source paths. No continuum metric or thickness bound for either B1 body follows without its corresponding whole-material and whole-time estimates.
