# Simultaneous ambient affine fits and a single material metric

**Proved.** On a finite collection of $m$ immersed poses with the three common coordinate reflections, one can optimize a free comparison metric and all $m$ independent invertible affine transformations in three-space by a dual problem involving at most $3m$ material tests. The tests also bound the non-affine derivative correction needed on the original poses. There is a continuous-time version with prescribed bounds on the axis squares. A convex choice of these bounds preserves the tube on the 142-link construction.

The transformations here act on the physical positions. In particular they change first derivatives at the poles, which the cubic correction fields vanishing to second order at the poles leave fixed.

## A finite test

Let $X_i:M\to\mathbb R^3$ be $C^1$ immersions of a compact smooth material surface. Assume a smooth action of the eight diagonal sign matrices on $M$ with
$$
                 X_i(Rp)=R X_i(p).
$$
Translations of the world origin have no effect on the statement. Let $p_*$ be the infimum of the worst relative spectral error over smooth comparison metrics and independent maps $Y_i=L_i X_i+b_i$ for invertible $L_i$. The material labels are fixed.

Use the directions, weights and times of a [matching test](./R940-two-matching-directions-or-four-crossing-directions-determine-the-optimal-common-metric.md) $C$. Thus there are two groups of one or two terms each at one material point. Each group's weights sum to one, the directions have unit auxiliary length, and the averages of $v\otimes v$ agree. Write $U_C,V_C\in\mathbb R^{3m}$ for the nonnegative arrays given by
$$
 U_{C,ir}=\sum_{+,\,\text{pose }i} a\, |dX_i^r(v)|^2,
 \qquad
 V_{C,ir}=\sum_{-,\,\text{pose }i} b\, |dX_i^r(v)|^2 ,
$$
where $r$ is the Cartesian coordinate. Use either a matched single direction or two crossing chords as in the linked result. Degenerate limits with repeated directions can be included.

Take a convex combination of such tests, with the same combination coefficients for $U$ and $V$. Then
$$
 \boxed{\displaystyle
 p_*=\max_{\text{mixtures of at most }3m\text{ tests}}\;
       \min_{j:\ U_j+V_j>0}\frac{U_j-V_j}{U_j+V_j}.}                 \tag{1}
$$
Different tests in the mixture can use different material points. For a lower bound at a specified tolerance $q$, it suffices to find a nonzero nonnegative mixture with
$$
                     (1-q)U-(1+q)V\ge0                              \tag{2}
$$
entry by entry. If all $3m$ entries are strictly positive the resulting lower bound is strictly greater than $q$.

### Proof

Set $S_i=L_i^\top L_i$. For each relative tolerance the constraints on $S_i$ and the common metric are jointly linear matrix inequalities. Pull them back by each reflection and average. This replaces $S_i$ by its positive diagonal part and the common metric by its average. Strictness is preserved. Conversely every positive diagonal choice comes from an affine transformation. We may therefore optimize over the $3m$ diagonal entries $s_j>0$ and normalize $\sum s_j=1$ since an overall scaling also scales the comparison metric.

By the matching theorem, a strict fit below $q$ exists exactly if some such $s$ gives
$$
                s\cdot W_C(q)<0 \quad\text{for every } C,\qquad
                W_C(q)=(1-q)U_C-(1+q)V_C .
$$
Here the tests can be taken compact, including the degenerate limits. A degenerate matched test on at most two directions per group either has two distinct chords crossing in their interiors or splits into matched single directions, by the circle representation in the linked proof.

The convex hull of the $W_C(q)$ is compact in $\mathbb R^{3m}$. If disjoint from the closed nonnegative orthant, strict separation gives a nonzero separating vector $s\ge0$ whose maximum pairing with the hull is strictly negative. Add a small positive constant to all entries and normalize. Conversely any such strictly positive separator rules out an intersection. Thus at $q=p_*$ there is a convex combination satisfying (2). Also, taking normalized positive fits at tolerances decreasing to $p_*$ and passing to a subsequence gives $s_*\ge0$ with sum one and $s_*\cdot W_C(p_*)\le0$ for all $C$. Every test of positive weight in that combination must lie in the hyperplane perpendicular to $s_*$. Eliminating affine dependences within the hyperplane leaves at most $3m$ tests. Since the immersion makes the total of $U+V$ positive, the minimum in (1) is defined. For every mixture the claimed lower bound follows by pairing with an arbitrary strictly positive $s$. This proves (1), including possible approach to a singular limit.

## Quantitative requirement on further changes

For a mixture giving (2), expand each term over the eight reflected labels and directions, dividing its weight by eight. At any chosen $L_i$ form the two weighted Euclidean norms $P,N$ of $L_i dX_i(v)$ on the positive and negative groups. Take the same norms $D_+,D_-$ for the differentials of additional position changes $Z_i$ at these labels. No symmetry is imposed on $L_i$ or $Z_i$. If $L_i X_i+b_i+Z_i$ have one common metric within $\epsilon<q$, then
$$
 \frac{\sqrt{D_+^2+D_-^2}}{\sqrt{P^2+N^2}}
       \ \ge\ \sin\!\left(\frac{\arcsin q-\arcsin\epsilon}{2}\right).
                                                                        \tag{3}
$$

Indeed the reflection average cancels the off-diagonals of $L_i^\top L_i$, so (2) implies $(1-q)P^2\ge(1+q)N^2$. For the changed derivatives the corresponding norms $P',N'$ satisfy $(1-\epsilon)P'^2\le(1+\epsilon)N'^2$, by matching and comparison with their common metric. The polar angle of the first pair in the plane of the two norms is at most $\pi/4-\tfrac12\arcsin q$. That of the second pair is at least $\pi/4-\tfrac12\arcsin\epsilon$. The distance to this second sector is at least the right side of (3) times the length of the first pair. The reverse triangle inequality controls that distance by $\sqrt{D_+^2+D_-^2}$.

## Bounded continuous-time changes

Suppose $t\mapsto X_t$ is continuous in $C^1$ on a compact interval. For the squared axis factors prescribe a compact convex set $K\subset(0,\infty)^3$. The infimum of the global relative error over continuous squared factors in $K$ and a common smooth metric equals the supremum of the analogous finite-time infima. One can prescribe the endpoint factors by including both endpoints in every finite set. One can also impose the second-half exchange on the factors by using exchange-invariant time meshes and the corresponding finite equalities. In that case assume $K$ is invariant under the exchange of the first two axes.

Restriction gives one inequality. For the other, let $q_0$ exceed the finite-time supremum and choose $q_0<q<1$. Such choices are available since one continuous allowed choice has a bounded metric ratio on the compact family and one can rescale the common metric. Fit a sufficiently fine finite partition strictly below $q_0$. The fitted metric has a positive lower bound in any fixed auxiliary metric, uniformly in the partition, from the uniform lower bounds on $dX_t$ and on $K$. Linearly interpolate the squared factors. At an intermediate time the new Gram matrix differs from the linear interpolation of the two endpoint Grams by a quantity tending uniformly to zero with the mesh. This follows by linearity in the squared factors and uniform continuity of $dX_t$. Thus the same fitted metric works below $q$ everywhere. This also proves the assertion with the stated endpoint and exchange constraints whenever they admit a continuous choice.

For example take $K$ cut out by
$$
         1\le s_r\le 1+34\cdot10^{-6},\qquad
                  2s_r\ge 1+s_\ell\quad (1\le r,\ell\le3).             \tag{4}
$$
Prescribe identity at the two endpoints. For $L=\operatorname{diag}(\sqrt{s_r})$ this gives $\sigma_{\min}(L)^2/\sigma_{\max}(L)\ge1$ since $(\min s_r)^2\ge2\min s_r-1$. If a surface has reach at least $b$, its transformed reach is at least $b\,\sigma_{\min}^2/\sigma_{\max}$. To see this, transform the old normal by $L^{-\top}$ and renormalize it. For each transformed chord its absolute normal component is at most $\sigma_{\max}$ times the old absolute normal component, and its squared length is at least $\sigma_{\min}^2$ times the old squared length. The global two-sided normal chord inequality therefore holds at the stated radius.

For the [40-span trajectory](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), (4) preserves the initial diameter and the exact endpoint half-chord gain. Also $\sqrt{1+34\cdot10^{-6}}\,X_1<X_0-.0007$ in the notation of the endpoint test. Consequently the same positive last-link interval used to distinguish the unmarked images survives. Whenever the initial family passes the stated geometry bounds, this entire class of physical changes preserves those bounds. The [numerical optimization](../scripts/r940_three_independent_ambient_axis_squares_and_the_full_priced_motion.py) uses half-step nodes for the squared factors and treats each matching constraint at a trial tolerance as an affine row. Its finite sampling does not prove a whole-time error bound.

## Actual nine positions of the 40-span motion

**Proved by interval arithmetic.** Even allowing an arbitrary invertible affine transformation independently at each time, the [40-span positions](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) require an error strictly above **74.93 ppm** for a common metric. Only nine times are needed. Any further position corrections achieving one ppm must satisfy
$$
          \sqrt{D_+^2+D_-^2}
          >36.965\cdot10^{-6}\sqrt{P^2+N^2}                         \tag{5}
$$
for the particular nine-time test below, whatever the chosen affine transformations. In particular some marked material direction in this test must change by more than that fraction of its length after the affine transformations. These are statements about the indicated positions with their material labels, allowing arbitrary further changes in (5).

The [stress verifier](../scripts/r940_true_directional_stresses_against_arbitrary_three_dimensional_affine_changes.py) at df87dcaa864077b8d19cc4cd95aff680b243f31b uses the same complete physical array and compact terms as the marked-pair proof. Each row is a single direction at a single material point, priced at two times. It searches angular cells
$$
 110,48,4,0,18,31,60,78,95,103,107,109,111,113,115,119,122,128,137,162,186,210,229,239
$$
and radial spans
$$
 0,5,13,18,26,32,39,50,66,71,74,76,78,80,87,94,100.
$$
For angular coordinate $x\in[-1,1]$ within the cell and radial coordinate $u\in[0,1]$ within the span it uses
$$
                 (x,u)=(-5/9,1/4), (1/3,1/2),(-1,0),(0,3/4).
$$
The two world vectors for a material label are the derivatives in the frame $\partial_v/L,\partial_\phi/C$ before the common spatial scaling. Read them by first evaluating the original degree-one or degree-three time Bernstein controls of the corrected positions at the indicated hundredth-link time, then evaluating their derivative polynomials at the label. For times in the second half use the reflected panel, reverse the angular argument and the angular derivative, and exchange the first two Cartesian components. The common spatial factor drops out of every sign and of (5).

Each proposed dual term uses angle $a\pi/2^{22}$ with integer $a$ and a positive weight treated as its exact binary rational. For a direction $v$ in the stated material basis, positive pose $i$ and negative pose $j$, add
$$
    w(1-q)|dX_i^r(v)|^2\quad\text{to component }(i,r),
    \qquad
   -w(1+q)|dX_j^r(v)|^2\quad\text{to component }(j,r)
$$
for $r=1,2,3$. Here $q$ is the displayed threshold divided by one million. The label basis can be regarded as orthonormal in an auxiliary metric at that point, or the row can be renormalized with an appropriate adjustment of $w$. The actual two sides use the identical vector. The linear program is only a search for weights and directions. The use of Arb for the directions, physical derivatives, weights and final sums tests strict positivity of **every** component of (2) independently of the optimization.

[Run 49254596725](https://github.com/Rogerhu12/math-research-public/actions/runs/49254596725), job 151532935098, gives four successful tests. The hashes describe the regenerated lists of label identifiers, positive and negative times in hundredths of a link, direction integers and hexadecimal weights.

| Physical times | Terms | Strict lower bound in ppm | Test list SHA-256 |
|---|---:|---:|---|
| $3,97.14$ | 6 | 70.58 | 64a1f85027913f0bf098ef817e89ff3a3fb1b953f1ef1b2d37bd3c7666608a11 |
| $0,44.86$ | 6 | 72.75 | 3b78ed6a27b5d85b798437e8ef6648f00010817662b5c6a3b7a2c1f9f44f9e6b |
| $3,9,97.14,140$ | 12 | 74.06 | 290be798c708ac38f49f63731cce162c03e67f8e1baf5de8217784de50382963 |
| $0,2,3,9,37.5,44.86,97.14,140,142$ | 26 | 74.93 | 69d1e6da0461bc7782d6376ef9f5761f1e1a602ad1c4befa0c1d202040683ed3 |

Equation (1) gives the lower bounds. For $q=74.93\cdot10^{-6}$ and $\epsilon=10^{-6}$, the sine in (3) is strictly larger than $(q-\epsilon)/2$ by the difference-of-sines identity. This proves (5). The measurements show why a change of the initial position and late cubic positions needs genuinely non-affine degrees of freedom for a one-ppm fit.