# R3085 — Horizontal first-level detection on almost every projective frame at one short inert reduction for many different study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-horizontal-first-level-detection-on-almost-every-projective-frame-at-one-short-inert-reduction-for-many-different-study-primes.md)。以下保留全部证明正文。

# Horizontal first-level detection on almost every projective frame at one short inert reduction for many different study primes

Fix $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the marked maximal-order CM point on the Shimura curve for $(-3,10)$ and the full old toric elliptic map $\Phi$ of the [all-prime conductor-one calculation](../notes/2026-12-10-the-full-inert-and-split-conductor-one-field-in-one-elliptic-coordinate-and-its-integral-index.md). For a study prime $p$ write $P(t)$ for the actual elliptic values at the $p+1$ cyclic quotient lines in $\mathbf P^1(\mathbf F_p)$, with the marking and coefficient convention of that calculation. In particular at inert primes the whole map and the old marking are transported together. We use the fixed old sum of morphisms, before applying a new angular test. All fixed denominators are cleared once.

For all large $X$ there are $\gg X/\log X$ inert rational primes $q\le X$, giving $\gg X^{667/1000}/\log X$ different study primes $p$, such that
$$
       q\equiv-1\bmod M,\qquad p=P^+(q+1)>X^{667/1000},
                         \qquad k=(q+1)/p .
$$
Here $M$ is a fixed sufficiently divisible old modulus. At the same $q$ form the table
$$
                 F(t)=[k]\operatorname{red}_q P(t)\in A[p] .
$$
One may always take differences from a common base value. All conclusions below refer to this **first** sphere, with no continuation at a child.

* Each fiber has size $O(X^{666/1000})$. There are $\gg X^{1/1000}$ distinct values.
* For split $p$, on a proportion $1-O(X^{-1/1000})$ of the projective frames over $\mathbf F_p$ the complete inverse-slope moment is nonzero in $A[p]$. For all but $O(X^{666/1000})$ pole directions, at most **one** choice of the distinct zero direction can fail.
* For inert $p$, on a proportion at least $1-1/p$ of the projective frames the complete norm-one angular moment is nonzero in $A[p]$. The exception set in the space of oriented nonsplit poles has at most $p-1$ members out of $p^2-p$.

These tests use the original complete first angular weight for the given Cartan type, with a variable full frame. In each success the corresponding global point combination is nonzero modulo $p$ even over $K^{\rm ab}$. For the split inverse slope we measure the ordinary elliptic point, with both CM components available after a change of frame. At inert $p$ the CM action gives the indicated $\mathbf F_{p^2}$ coefficients. No splitting type of the large factor is assumed. The result gives many different study primes **in the union** of the two cases.

## First-sphere multiplicities

Use the [fixed-progression large factor bound](../notes/2026-11-12-fixed-progression-large-factors-and-two-local-signs.md), §1, with the corrected Fouvry exponent $667/1000$ and the fixed progression $-1\bmod M$. Increase $M$ in advance to include $6$ and the old markings. The count of distinct $p$ follows since one $p$ accounts for $O(X^{333/1000})$ possible $q$. In particular $p^2>q+1$. Unlike a restriction on $q$, a prescribed residue of $p$ would not follow from this estimate.

Use the [marked centralizer count](../notes/2026-12-13-six-actual-supersingular-returns-on-the-fixed-quaternionic-curve-give-a-nonzero-original-angular-digit-at-every-depth.md). The total number $C$ of ordered pairs of distinct first directions with equal marked endpoint is
$$
                       C\ll_{\eta,M}(1+p^2/q)p^\eta
$$
for every $\eta>0$. To check this without imposing $p\equiv1\bmod M$, the dual of the second isogeny composed with the first acts by the scalar $p$ on the starting old frame. If the endomorphism is $p$ times a unit the unit preserves the full marking and must be trivial; then the two kernels coincide. Otherwise the norm-$p^2$ endomorphism is cyclic in the Morita factor and its unique middle subgroup and the image of the dual recover the two directions. Bounding by **all** elements of that norm removes the scalar marking restriction. Their equation is $N(u)+10q N(v)=3p^2$ with $u,v\in\mathcal O_K$, giving the count by the Eisenstein divisor bound. This argument is independent of how $K$ acts on the flag set.

The degree of the map on the target component is bounded by a fixed $D$ and the map is nonconstant there. Indeed the fixed conductor-one calculation uses the actual degree-seven nonzero germ at the corresponding center for either type, including the simultaneous conjugate marking at the inert type. There are only finitely many old components and maps, so after fixed exclusions the nonconstant maps remain finite of bounded degree in the reductions. The scalar $-q$ supersingular model over $\mathbf F_{q^2}$ preserves the full old marking. Equivalently the ideal $(q)$ acts trivially on the projective flags by its rational generator $-q$ and trivially at the old level. The old elliptic map and differences are defined there as in the [two-step reduction bound](../notes/2026-12-13-almost-every-ordinary-study-prime-has-a-short-inert-reduction-with-many-actual-kummer-values-in-every-large-set-of-first-directions.md). Since $A(\mathbf F_{q^2})=A[q+1]$, multiplication by $k$ gives the quotient by $p$ with fibers of cardinality $k^2$.

For a single output at most $J=Dk^2$ marked endpoints contribute. If their total number of input lines is $n$, the sum of the squared endpoint multiplicities on them is at most $n+C$. Consequently
$$
          n^2\le J(n+C),\qquad
          n\le J+\sqrt{JC}\ll_M k^2+(k+\sqrt q)p^{\eta/2}.
$$
Taking for example $\eta=1/10$ proves the claimed bound. Keeping the square root on the collision error is important when $p$ itself can be comparable to $q$. The distinct-value assertion follows by counting all input lines.

## Two types of moving frames

First suppose $p$ splits. Put $S=\sum_x F(x)$, summing over the projective line. The weight in the native coordinates is $1/t$ on units, zero at $0,\infty$. After a frame change the weight is a fractional linear function with value at its pole reset to zero. Up to a nonzero common factor it is determined by its ordered pole and zero. For each pole $a$ choose one fractional linear coordinate $z$ with pole $a$. For zero $b\ne a$ the reading is
$$
               \sum_{x\ne a} z(x)F(x) - z(b)(S-F(a)).
$$
When $S-F(a)\ne0$ this misses zero for all but at most one of the $p$ choices of $b$. The exceptional poles are in one fiber, proving the estimate. Equal numbers of projective frames give each ordered pair.

For inert $p$ the two eigenlines are conjugate over $\mathbf F_{p^2}$. With one orientation the projective angular weight, up to a nonzero scalar, is
$$
              x\longmapsto \frac{x-u^p}{x-u},
                \qquad u\in\mathbf F_{p^2}\setminus\mathbf F_p ,
$$
with value one at infinity. This is the ratio in the conjugate eigenbasis; the inverse convention exchanges $u,u^p$. The CM torsion is one-dimensional over $\mathbf F_{p^2}$. Write the resulting moment as the value of the single polynomial
$$
       B(Z)= S + \sum_{x\in\mathbf F_p}
                          \frac{Z-Z^p}{x-Z} F(x).
$$
Every denominator divides the numerator and $\deg B\le p-1$. At $a\in\mathbf F_p$ its value is $S-F(a)$. If it vanished identically, all finite entries would equal $S$ and then $F(\infty)=S$ as well. This contradicts the first-sphere fiber bound. Thus at most $p-1$ oriented poles fail, proving the second estimate by transitivity with equal stabilizers. Both frame counts also apply to the determinant-one action: the ordered split-pair stabilizer in the projective group contains elements of nonsquare determinant, and in the nonsplit stabilizer the determinant is a norm, likewise taking nonsquares.

The total of each weight is zero in its coefficient field, so base point translation is immaterial. Lift the weights to integers in the split case and CM integers in the inert case. Nonzero readings exclude divisibility in the marked abelian field of the points, since it has residue degree one over $K$ at $(q)$. They exclude it over $K^{\rm ab}$ too: the old and projective marking field is fixed by an element acting by $-1$ on $A[p]$, using principal generators one on the old modulus and scalar $-1$ at $p$. For a division point in $K^{\rm ab}$, adding its translate under this element descends a division of twice the original point, which suffices since $p$ is odd.

Both estimates allow failure on the specific frame prescribed by CM reciprocity. In particular neither a high success proportion nor a small set of exceptional poles proves success at that prescribed frame for infinitely many primes.
