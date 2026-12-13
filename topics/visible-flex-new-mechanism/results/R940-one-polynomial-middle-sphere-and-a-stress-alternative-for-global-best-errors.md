# One polynomial middle sphere, the large closed movie and a stress alternative for genuine global best errors

**Proved.** There is a polynomial embedding $H:S^2\to\mathbb R^3$ with rational coefficients and a positive rational number $b$ with the following properties. Fix $g=H^*g_{\rm Eucl}$, the central pose $H$, the time interval and all the thresholds below permanently. Include a fixed rational time $t_*$ arbitrarily close to one. Use spatial positions polynomial in the unit material vector and polynomial in time. The two degrees are bounded separately by the same integer $n$. Impose
$$
 \begin{aligned}
 X_{1/2}&=H,\qquad D_0\le2.98768,\qquad
       \operatorname{reach}(X_t)\ge .298772,\\
 d_{\rm mat}(X_0,X_{t_*})&\ge .300060\,D_0,\qquad
       d_{\rm E}(X_0,X_{t_*})\ge b,\qquad E(X)\le .000148 .
 \end{aligned}                                                        \tag{1}
$$
Here $E$ is the whole time and whole material relative error for this single $g$. Require embeddings at all times and the three mirror symmetries of the material sphere represented in the same coordinate planes in space, as well as the material and spatial axis exchange at reversed time. A polynomial is understood by restriction to $S^2\times[0,1]$.

For all sufficiently large $n$ the **global minimum** $e_n$ of $E$ in this class exists and
$$
                        0<e_{n+1}\le e_n<.000148 .
$$
If a minimizer has all the geometric inequalities in (1) strict, some higher degree has strictly smaller minimum. There is a stronger conclusion even without any common time modulus. Consider any sequence of admissible movies of degrees tending to infinity with errors tending to $e_\infty=\inf e_n$. Suppose the geometric inequalities stay uniformly strict. If $e_\infty>0$ then there are individual near-maximizing poses on a subsequence with one of the following outcomes.

* They have no subsequence converging to an embedding in $C^1$.
* They converge in $C^1$ to an embedding of error $e_\infty$ carrying a nonzero symmetric equilibrium measure on its extremal metric directions. Such a limit cannot be real analytic.

In the converse use of this result, a sequence of near-minimizers with uniform strict geometric margins and $C^1$-precompact single poses having only analytic embedded limits forces $e_\infty=0$. For a further exact continuous motion it suffices in addition to have subsequential convergence of the movies uniformly in time in $C^2$ to a family of embeddings. We have no proof of either compactness requirement or of uniform interior margins along best approximants. The theorem does not assert the one-ppm bound.

## Fixing one polynomial seed

Use the [142-piece motion](./R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md). Its reference tensor is induced by its actual middle position. The material sphere can be parameterized by the standard sphere using latitude proportional to meridian parameter from the waist. The polar radii in the two charts differ by a smooth odd reparametrization with nonzero first derivative, so the given smooth structure through order two and the three mirrors are preserved. The common comparison is unchanged by this fixed diffeomorphism. The initial diameter and marked margins in (1) are strict. The tube margin is strict since the old bound is $.298773$. The choice of $t_*$ follows by the two simultaneous strict tests near the endpoint and continuity of both distances. Fix $b$ strictly below the latter positive distance. Also $.298772>.1(2.98768)$.

Here are approximation details that retain the exact symmetries. A continuous $C^2$-valued curve is approximated uniformly in that norm by its Bernstein polynomials in time, by uniform continuity and binomial concentration. Approximate each of their finitely many vector coefficients in $C^2(S^2)$ by polynomials in the three ambient material coordinates. For this step extend radially on an annulus, multiply by a cutoff vanishing near zero and outside a larger annulus, and use tensor Bernstein approximation on a cube. Differentiation to order two uses first and second forward differences of the values. Dividing by the grid steps gives averages of the corresponding derivatives on shrinking intervals or boxes, with the additional factor $(m-1)/m$ for a second derivative in one variable at degree $m$. Uniform continuity and binomial concentration give the required $C^2$ convergence. Round the finitely many coefficients to rationals. Average over the three sign changes and the reverse-time axis exchange. This is a finite group and uses only rational affine operations on the coordinates and time.

The approximations preserve strict geometric margins by compact stability of a slightly smaller normal layer, as in [the fixed-target descent theorem](./R940-strict-physical-descent-on-the-entire-time-interval-at-one-fixed-analytic-metric.md). The errors against their own middle positions converge uniformly to the old error, by compactness and positivity. Choose one such rational polynomial seed with all strict margins and take its middle restriction to be $H$. There is no further variation of the reference tensor.

## Existence and positive minimum at each degree

Centering is automatic from the three sign changes. The upper metric bound controls the Euclidean distance of any two points on each pose by the diameter for the intrinsic distance of $g$ times $\sqrt{1+.000148}$. Opposite labels therefore bound all positions uniformly. The vector space of restricted polynomials at fixed $n$ has finite dimension, so a minimizing sequence has a subsequence converging with all derivatives, after choosing representatives in any fixed linear complement of the kernel of restriction.

The lower metric bound gives immersions in the limit. We spell out closedness of the injectivity and reach conditions in this argument. At every test time take the maps of the normal layers of the approximants, using any continuous orientation. Their absolute principal curvatures are bounded by $1/r$ for $r=.298772$, by the normal ball inequalities. Those inequalities also pass to the limit on the compact parameter domain at each time. For a limit position $F$ with unit normal $N$ they read
$$
            2r\,|N(p)\cdot (F(q)-F(p))|\le |F(q)-F(p)|^2 .
$$
If two different parameters have the same image, take disjoint coordinate neighborhoods of them. The two local normal maps are nonsingular at height zero and for all sufficiently large sequence indices their images both contain a fixed neighborhood of the common image. This contradicts the embedded normal layer of the approximants at any radius strictly between zero and $r$. The uniform neighborhood assertion follows from $C^1$ convergence of the normal maps and the inverse function theorem, or by contracting the equation using the limiting inverse differential on a sufficiently small ball. Thus every limit is embedded. The displayed inequality gives unique nearest point up to every distance less than $r$ by expanding the squared distance from $F(p)+hN(p)$ to $F(q)$, so the reach bound is closed. The other inequalities pass directly by uniform convergence. The same subsequence works for every time, since the convergence is uniform in all variables.

A zero-error polynomial motion would have constant spatial differential in time: the top nonconstant coefficient of the differential would have squared norm zero by taking the top degree of $|dX_t(v)|^2$ for each $v$. Only translation would remain, contradicting (1). This proves positivity. For an interior minimizer apply the fixed-target descent theorem preserving all symmetries and the central pose, which has zero error. Its new polynomial has finite degrees and a strictly smaller error.

## One limiting pose suffices

We give the details of the compactness alternative since a uniform time modulus would be a substantial extra requirement. Pass to a tail on which $E$ tends to $e_\infty>0$. Near-maximizing means that the chosen individual pose errors differ by $o(1)$ from the corresponding whole-movie errors. Suppose first that there is no sequence of near-maximizing poses without a $C^1$ subsequence converging to an embedding. Then the set $K$ of their possible limit poses is a nonempty compact subset of the $C^1$ embeddings by a diagonal choice. Every open neighborhood of $K$ contains all poses of error above $e_\infty-\eta$ for some $\eta>0$ and all sufficiently late indices. Otherwise choose indices diverging and errors above $e_\infty-1/j$ outside that neighborhood. The upper bound on errors eventually approaches $e_\infty$, giving a contradiction.

At a member $X$ of $K$, consider displacement fields $Q(X)$ with $Q$ a polynomial on world space. If no such polynomial has negative derivative on all the signed active directions, separation as in the fixed-target theorem gives a nonzero equilibrium measure there. Equation (3) of that theorem holds also for $C^1$ tests. Indeed every $C^1$ vector function on a compact $C^1$ embedded image extends to a $C^1$ function on space by using local graph projections and a partition of unity, followed by a cutoff. Polynomial approximation in $C^1$ gives the claimed test space. The stress is nonzero since its pairing with $X^*g_{\rm Eucl}-g$ is a positive measure of mass $e_\infty$ after normalizing the separating measure. The analytic theorem excludes such a stress at a real analytic $X$.

Suppose instead there is a strictly descending polynomial at every $X$ in $K$. Each polynomial has a $C^1$ neighborhood of its pose on which its derivative is bounded above by a negative constant on all signed tests whose old value exceeds $e_\infty-\eta_X$, for some $\eta_X>0$. This follows by compactness of the signed unit bundle. Take a finite cover. Shrink the common $\eta$ to be below all the thresholds and below $e_\infty/3$. For every sufficiently late movie, cover its interval by the preimages of these neighborhoods and the open set of poses of error less than $e_\infty-\eta$. Use continuous time weights, summing to one, subordinate to this cover and use zero on the low-error set. Take the weights of the polynomial fields to vanish near the central time, which is possible by removing the closed set of poses of error at most $e_\infty/3$ from the other members of the cover. Average over the symmetries. This gives a uniform negative derivative bound on all tests above $e_\infty-\eta$ with coefficients from a **fixed finite list** and nonnegative time weights.

There is a technical distinction between $C^1$ and $C^2$ here. We have no bound on material second derivatives. Use the new maps in the form
$$
                       (\operatorname{id}+h Q_t)\circ X_t,
$$
where the world fields and their first two **world** derivatives are uniformly bounded on a fixed ball containing all poses. For a world diffeomorphism $\Psi$ with derivative within $u<1$ of the identity there, and second derivative bounded by $v$, one has
$$
              \operatorname{reach}(\Psi(F))\ge
                  \frac{(1-u)^2}{(1+u)/r+v}                             \tag{2}
$$
if the old reach is at least $r$. To see this, take a unit normal of the transformed image. Its pullback by $D\Psi^t$ at the first foot is an old normal vector of length at most $1+u$. Apply the old normal ball inequality and bound the Taylor error by $v$ times half the old squared chord. The transformed chord has length at least $1-u$ times the old one by integration along the segment in the ball. This gives (2), using the same nearest-point argument as above. The small world change is injective on the ball by the same chord estimate.

It follows from uniform strict margins that one fixed sufficiently small $h>0$ works for all late movies, including the diameter and both distance tests. The linear decrease at high tests is uniform, all other tests have a uniform old value gap, and the quadratic coefficient is uniformly bounded by the old metric bound and the derivative bound on the world fields. Thus the new errors are eventually strictly below $e_\infty$ by a fixed amount. Approximate the time coefficients uniformly by their Bernstein polynomials to sufficiently high degree for each movie. To keep the central value exactly zero, subtract each approximating coefficient's value at the center. Symmetrize again. No derivatives in time enter (1), so this preserves the strict estimates regardless of the required time degrees. The new motion is a polynomial of finite degree, contradicting the definition of $e_\infty$. This proves the alternative.
