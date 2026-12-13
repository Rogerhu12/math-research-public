# R3168. A common descent rate under dense spline subdivision of the actual 197 and 393 positions

The R3132 obstruction survives a compact limit in which **no open radial interval need remain a polynomial piece**. The method uses high order expansion along typical radii, including a separate argument for limiting times at zero. It allows arbitrary angular dependence with the stated regularity. It also applies with R3140's nonaffine disk coordinate.

## Budget and conclusion

Keep $g_*=F_0^*e$ fixed. Take one background from $F,A,P_0,P$ of R3128. On each chart fix nested radial partitions at levels $n\ge0$ with at most $C2^n$ knots and mesh tending to zero, including seams, or use a fixed finite union of such families. On the main version of the disk use the physical radius. The variant below also allows the R3140 common coordinate $s$. Use one fixed regular material atlas, including Cartesian pole coordinates and the matching collar. Write $\|V\|_{2,1}$ for the sum of its spatial $C^2$ norm and the Lipschitz seminorms of the second derivatives there.

Use static increments $V=\sum_{n\ge0} V_n$ with cost
$$
 \sum_{n\ge0}2^{pn}\|V_n\|_{2,1},\qquad p>496.
$$
Each $V_n$ is a global field satisfying the matching and pole conditions. On each radial interval at its level it is polynomial of degree at most 24 on the shoulder, 46 on the disk. The coefficients can depend on longitude. Every finite tensor refinement of R3124 has finite cost with suitable starting partitions. Include the disk variant below with a larger $p$ to cover the R3140 fields. The movie increments must be continuous in spatial $C^2$, zero initially, and have static costs bounded by $b$ at all times. Costs are on the chosen representations. No time modulus on these representations is imposed.

Use ordinary relative squared-length units. For example, take embedded movies with
$$
 E\le10^{-6},\qquad
 \operatorname{reach}\ge .3306555,\qquad
 \delta_{\rm mat}\ge .663,\qquad \delta_E\ge .065 .
$$
For every finite $R>0$ there are positive $c_R,h_R$ and a finite list of finite spline fields of cost at most one, independent of the movie with $b\le R$, with the following property. For any $0<h\le h_R$ add $h$ times a continuous convex combination of the list and zero, vanishing initially. The combination can be chosen so the new movie is embedded and
$$
 b_{\rm new}\le b+h,\qquad E_{\rm new}\le E-c_Rh,\qquad
 \operatorname{reach}>.330655>D_0/10,\quad
 \delta_{\rm mat}>.6629,\qquad \delta_E>.0649 .
$$
Here $D_0<3.30655$ by R2194. The same conclusion holds with other strict nested geometric margins, or in the reflection-equivariant class. Piecewise linear time weights on refinements of the native clock suffice. There is no claim of a numerical size of $c_R$, or that a given budget will achieve $.01$ ppb.

## Typical radii give polynomial identities

The static ball is compact in spatial $C^2$. Extract each layer by compactness of bounded $C^{2,1}$ families in the regular atlas. The finite piecewise radial identities persist by interpolation at fixed interior radii. Lower semicontinuity on finite sums and the uniform tails give the assertion.

Fix $1<a<p/496$. Outside a null set a radius $r_0$ is eventually farther than $2^{-an}$ from all level-$n$ knots, by summability of $O(2^{(1-a)n})$. Exclude also the countable set of knots themselves. For small $|u|$, choose $n$ with $2^{-a(n+1)}\le |u|<2^{-an}$. All layers through $n$ use their pieces at $r_0$ also at $r_0+u$. Thus to error $O(2^{-pn})=o(|u|^{496})$ the value and both first partials there equal those of the finite sum of these pieces.

One can use a **single** polynomial for that entire expansion at $r_0$. Indeed the piece of layer $j$ about $r_0$ has coefficient of $u^k$ bounded by $C'R2^{-pj+ajk}$, by rescaling the knot-free interval and using the fixed degree. This holds also for the angular derivative. The finitely many early layers do not affect the tail. Sum these coefficients and differentiate the resulting polynomial to represent the radial derivative. At $|u|\le 2^{-an}$ the omitted polynomial tails through order one cost at most $O(2^{-(p-a)n})$ for radial differentiation if only value estimates are used. For the sharper bound apply the same rescaling to the **radial derivative itself**, bounded by $C''R2^{-pj}$ on the patch. Its coefficients are the differentiated coefficients, giving $O(2^{-pn})$ for that tail too. Consequently one polynomial of degree at most 24 or 46 represents the added position and its first partials to $o(|u|^{496})$, uniformly on a smaller angular interval. This is a pointwise expansion. No high classical derivatives of the infinite sum on the patch are needed.

Suppose a relative eigenvalue $\lambda$ is constant on an open patch of the moving frame $Z$. Choose such a typical $r_0$ on one ordinary background piece. At fixed longitude replace the increment by the representing polynomial in
$$
 \det(Z^*e-\lambda g_*)=0,
$$
using the ordinary radial and angular derivatives. The result has degree at most $4\cdot124=496$ and is $o(|u|^{496})$. It is therefore a polynomial identity, for every longitude on an interval. At positive time the high coefficients in R3132 now exclude it. This argument applies separately at each time, irrespective of any temporal behavior of the active fields.

## Why time zero in the compact closure is harmless

Even a limit with arbitrary cost-bounded increment at time zero cannot have an open constant eigenvalue $\lambda\ne1$. Put $I=25$ on the shoulder and $47$ on the disk. In the initial map $X=F_0$ let $E(q)$ be the coefficient of radial degree $I$ on the patch. Both horizontal components of $E$ are nonzero trigonometric polynomials. Indeed [R2966, job 150716548712](https://github.com/Rogerhu12/math-research-public/actions/runs/49000714698/job/150716548712) gives transverse pivots with zero-based offsets $19,41$ from degree six **at both mirrors**. Thus the angular derivative in the second component at zero and that in the first component at $\pi/2$ have the stated degrees. Quintic seam and piece terms do not enter. The first horizontal component uses cosines and the second sines, so they are linearly independent. Their Wronskian cannot vanish on an open interval by analyticity.

Both $X$ and the polynomial replacement for $Z$ at this time have the same coefficient $E$. In the determinant identity the coefficient at $4I-2$ is
$$
 (1-\lambda)^2 I^2 |E\times E_q|^2 .
$$
This follows by taking the top two derivatives, with radial powers $I-1,I$ respectively. It excludes $\lambda\ne1$. This check is needed because temporal continuity for each separate path need not give a common modulus at zero.

## Allowing the nonaffine meridian and both radial families together

On the disk take the R3140 meridian $s$ with physical radius $r(s)$. In the case $b=0$ of R3140 this is affine and the ordinary proof suffices. Otherwise it is transcendental over $\mathbb R(s)$ as in R3132. Allow the following additions, charging the sum of the separate costs.

* In each layer also allow a polynomial in $s$ of degree at most five on a partition with the same growth condition in $s$, with the same spatial norm bound and compatibility requirements. This family can use $s=x$ on the shoulder.
* Allow also the fixed finite span of the five R3140 polar terms with cutoff, charging the sum of absolute coefficients. These terms vanish before the join.

Take $p>13000$. At a typical interior $s_0$ the two layer sums admit expansions to $o(|s-s_0|^{13000})$ for the position and first partials, respectively using polynomials in $r$ and in $s$. Indeed $|r'|$ is bounded above and away from zero so the two full-measure properties apply simultaneously, and one uses the preceding argument with $1<a<p/13000$. The polar terms are exact on the chosen piece.

In the determinant identity written with $s,q$ the replacements lie in the span
$$
 s^i r(s)^j,\qquad 0\le i\le24,\quad 0\le j\le496 .
$$
In fact $r'(s)$ is affine in $r(s)$ with coefficients of degree at most two in $s$, with leading coefficient in $r$ equal to $-2(s-X)/\ell^2$ in the notation of R3140. Differentiating a term $s^5r^2$ can therefore reach degree seven in $s$. For clarity, a bound of 24 for the determinant uses its structure. There are exactly two $s$ derivatives and two $q$ derivatives in each product, hence $2\cdot7+2\cdot5=24$. Radial degree cannot increase.

The $25\cdot497$ functions displayed are analytic and linearly independent by transcendence. Their Wronskian is nonzero except at isolated points. Indeed at an interior center analytic germs can be reduced by constant linear combinations to distinct finite orders, whose leading Wronskian coefficient contains a nonzero Vandermonde determinant. Choose $s_0$ outside those zeros as well. The expansion now gives a zero of order at least 13000 for a function in this span, forcing every coefficient to vanish. Thus there is again a formal polynomial identity in $s,r$. At positive times apply the meridian argument of R3132. At time zero use the coefficient of $r^{4I}$, now equal to
$$
 (1-\lambda)^2 I^2 \big(-2(s-X)/\ell^2\big)^2 |E\times E_q|^2 .
$$
In particular there is no loss from allowing infinitely many refinements of the physical-radius splines together with refinements of the nonaffine meridian splines.

## Uniform decrease

Use the compact-frame argument of R3122, with the following details for this metric. At time one the static cost ball has a positive minimum $m_R$ of the relative price because exact equality would violate the positive-time obstruction. Every allowed movie has peak at least $m_R$. Close the set of individual frames together with their times and the stated inner geometric bounds. The closure is compact by the static result and continuity of the background. The metric bound gives immersions, the positive reach bound prevents separated sheets from collapsing, and the two-point normal inequality passes to the limit. In detail, any collapse of separated labels would produce short minimizing normal chords by minimizing over pairs separated by at least half a uniform local injectivity radius. Local immersion with uniform $C^2$ bounds supplies that radius.

At every such limiting frame with price at least $m_R/2$, R2942 gives a static descending field. Both obstruction alternatives require an open constant eigenvalue different from one. By the R2966 interpolation argument the fields can be taken in the finite layers. Approximate in $C^1$ by finite longitude sums and quintic Hermite interpolation on sufficiently fine partitions, matching the seam and polar jets. Such finite fields have Lipschitz second derivatives in regular coordinates. For example, the finite angular sum after removal of its Cartesian pole two-jet has remainder starting at radial order three with bounded third Cartesian derivatives away from the center and continuous second derivatives through the center. Reflect and average if required. Normalize each field by a constant so that its cost is at most one.

Compactness gives a finite list of these fields and common $\eta,c>0$ such that at every indicated frame one of them has signed first variation below $-2c$ on every signed unit direction within $\eta$ of the frame maximum in price. The same inequalities hold throughout the corresponding open neighborhoods, by continuity and compactness of the directions. Shrink $\eta$ below $m_R/4$. Add the zero field on the open set of local price below $3m_R/4$. Pull back the cover to the time interval and take a partition of unity. Equivalently subdivide until each closed star of a vertex lies in a member of the cover, then use the linear hat weights there. At the initial map choose zero. The resulting weighted field gives the same variation bound on all directions within $\eta$ of the movie maximum. The exact quadratic remainder and all first variations are bounded uniformly on the list and the compact frames. Thus sufficiently small $h$ gives the claimed gain, including directions outside the near-maximum set.

The outer geometric margins hold uniformly for small $h$. Otherwise a subsequence in the compact frame set violates openness of embedding, continuity of endpoint displacement or the two-point bound for reach. In the last case a limiting separated pair violates the inner two-point inequality, while coalescing labels contradict the inner curvature bound by uniform $C^2$ Taylor expansion. This proves the assertion. Iteration gives at least $c_R\sum h_i$ gain while the cost and stronger geometric conditions hold at the start of each step. Arbitrary spatial refinement under these hypotheses cannot by itself force this rate down to zero.

