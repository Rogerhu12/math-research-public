# Whole-time nonlinear descent and the loss of second-derivative compactness required for a positive limiting error

**Proved.** Fix the single polynomial middle position $H$, $g=dH^t dH$, the time interval, marked and unmarked thresholds and all symmetries of [the fixed polynomial search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md). They can be chosen once using the [142-piece motion](./R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md). Let $e_\infty$ be the infimum there over all finite degrees.

Suppose a sequence of admissible movies with errors tending to $e_\infty$ has uniform strict margins for the geometric inequalities. Assume **only for near-maximizing individual poses** that every such sequence has a subsequence converging in $C^2$ to an embedding. Then
$$
                               e_\infty=0 .                             \tag{1}
$$
No time modulus or restriction on the limiting contact sets, topology of the peak sets, analyticity or star centers is needed. Thus even a nonanalytic limiting equilibrium would not account for a positive floor under these compactness and margin assumptions. Equivalently, at a positive limiting error and with uniform strict geometric slack there is a sequence of near-maximizing poses with **no** $C^2$ convergent subsequence. The uniform metric and reach bounds ensure any $C^2$ limit would be an embedding by the local normal argument of the fixed search.

For a single $C^2$-continuous movie of embeddings with arbitrary strictly positive error below one, a strict decrease by an arbitrarily small $C^2$-continuous change is always possible, retaining the mirrors, the time exchange and an exact middle if imposed as here. Low-error poses can be left unchanged in this continuous construction. For fixed polynomial $H$ one can also approximate the improved movie by a finite polynomial movie retaining the middle, symmetries and strict estimates. These assertions on single movies do not imply (1) without further input.

## Cover in the space of positions

For contradiction take $e_*=e_\infty>0$. Use the first half of each movie, since the other half is obtained by exchange. Let $K$ be the set of all limiting positions of subsequences with pose error tending to $e_*$. It is nonempty and compact in $C^2$ by diagonal selection and the hypothesis. For any neighborhood $\mathcal U$ of $K$ there is some $\eta>0$ such that all poses with error at least $e_*-\eta$ of all sufficiently late movies lie in $\mathcal U$. Otherwise one can choose a sequence outside that neighborhood with errors tending to $e_*$.

At each member take the data in the [release lemma](./R940-releasing-every-equilibrium-by-rank-one-additions-off-the-mirrors.md). They include a smooth displacement and finitely many localized squares. Use finitely many neighborhoods $\mathcal U_j$ covering $K$, with closures small enough that the phase conditions and simplicity on the fixed compact supports hold with uniform positive margins. There are common numbers $\delta,\eta_0>0$ such that for every $Y\in\mathcal U_j$,
$$
 \sigma\left(\mathcal L_Y W_j+\sum_i b_{ji}^2\,d\phi_{ji}^2\right)(v,v)
 \le-\delta
 \quad\text{if } |v|_g=1,\quad
                   \sigma(A_Y-g)(v,v)\ge e_*-\eta_0 .                 \tag{2}
$$
This follows by continuity and compactness of the unit tests at each center. Take continuous nonnegative weights $w_j(Y)$ with supports inside these neighborhoods, summing to one on a neighborhood of $K$. One can use normalized distances to complements of a shrunken finite cover. We will use them only sufficiently close to $K$.

Use an additional scalar $0\le u\le1$ and take
$$
       W=u\sum_j w_j W_j,\qquad b_i=\sqrt{u w_j}\,b_{ji}
$$
with the latter terms listed separately. On $u=1$ the tensor in (2) retains that inequality. On $u=0$ the construction gives the original pose. Choose all phase multipliers for the **whole finite list** at once. In particular the frequencies used for different neighborhoods are separated on their overlaps as well. One can choose these constants by the global upper bounds for the phase derivatives and the uniform lower bounds on the active supports.

## A uniform neighborhood before choosing the error cutoff

Use formulas (2)–(7) of the [physical construction](./R940-a-strict-peak-decrease-by-actual-arbitrarily-small-C2-changes-of-the-surface.md), with normals and auxiliary vectors computed at the **current** pose $Y$. Denote the result by $Z_n(Y,u)$. It depends continuously on $Y,u$ in $C^2$ for each sufficiently large fixed $n$. Local frame signs cancel in the coefficient formulas. Smoothing is only in material variables and the time-dependent weights are constant in those variables. At reflected copies use the same multipliers and the invariant correction described there.

We give details of the uniformity step. Compactness has not been assumed on a whole error band of poses. First fix a $C^2$ closeness tolerance sufficiently small to retain all geometric margins. For the two distance tests and initial diameter this follows directly by uniform closeness. For reach and embeddedness choose the tolerance near $K$ by openness and compactness: all members of $K$ retain the uniform higher reach bound, so there is a uniform neighborhood satisfying the required lower bound strictly. Elsewhere we will make no change. Also allow any smaller prescribed closeness. Next fix $r>0$ so small that the $C\sqrt r$ bound of the construction is strictly within this tolerance on $K$.

There is a fixed neighborhood $\mathcal U$ of $K$, a number $\eta_1>0$, a constant $B<\infty$ and an integer $n_0$ giving the following estimates for $Y\in\mathcal U$, **every** $n\ge n_0$ and $0\le u\le1$. Write $\Delta_n=A_{Z_n(Y,u)}-A_Y$. The closeness tolerance holds, and
$$
 \begin{split}
       \|n^2\Delta_n\|_{g,\infty}&\le B,\\
       \sigma n^2\Delta_n(v,v)&\le-r\delta/2
       \quad\text{if }u=1,\quad |v|_g=1,\quad
                   \sigma(A_Y-g)(v,v)\ge e_*-\eta_1 .                  \tag{3}
 \end{split}
$$
Indeed if these uniform conclusions were impossible, shrink the neighborhood to distance $1/j$ from $K$, take $n\ge j$ and $\eta_1\le1/j$, and in the boundedness test let the candidate $B$ grow to infinity. Choose failures and pass to convergent subsequences of the poses and weights, and of the failing unit tests when relevant. The resulting convergent sequence together with its limit **is** compact in $C^2$. All the small remainders of the physical construction then tend to zero on it. In particular the normal approximations have error $o(1/n)$ and the smoothed tangential coefficients have error $o(1)$. The $C\sqrt r$ estimate for the limsup uses the bounds at the limiting pose and the already fixed phases. For the last test in (3) the limiting direction is extremal. On overlapping phase supports it lies on a simple eigenline, so all bounded off-diagonal remainders evaluated there tend to zero. Terms vanishing in the limit have vanishing coefficients. Equation (2) gives a contradiction. This proves (3) without assigning a compact closure to an open neighborhood in a function space.

## Using a single frequency and keeping the exact middle

Now choose $\eta<\min(\eta_1,e_*/3)$ small enough that the old poses of error $\ge e_*-\eta$ belong to $\mathcal U$ for all late movies. Set $u=1$ for error $\ge e_*-\eta/2$, $u=0$ for error $\le e_*-\eta$, and interpolate linearly in error between these levels. Outside the band of possible modification use the identity. Finally fix one $n\ge n_0$ with $B/n^2<\eta/4$.

At any signed test above $e_*-\eta/2$ the error decreases by at least $r\delta/(2n^2)$. At any other test it stays below $e_*-\eta/4$. Since the old whole-movie errors tend to $e_*$, the modified movies have errors below $e_*$ by a fixed positive amount for all sufficiently late indices. These changes are continuous in time in $C^2$. There is no change near the exact middle. Reflect the first halves by the prescribed time exchange to get the full movies.

Each resulting movie can be approximated uniformly in time in $C^2$ by polynomials in material coordinates and time. One can first approximate by time Bernstein polynomials with $C^2$ spatial coefficients, then approximate the finitely many coefficients in $C^2$ on the sphere by polynomials after smooth approximation and extension to a box. Average over the finite symmetries and subtract the discrepancy from $H$ at time $1/2$ as a constant-in-time polynomial. The latter discrepancy has the exchange symmetry, so this subtraction preserves all symmetries. The geometric and error inequalities survive sufficiently good approximation for each individual movie. This contradicts the definition of $e_*$ and proves (1). For the single-movie assertion use its compact set of peak poses in exactly the same argument, omitting the contradiction and taking any desired strict geometric margins. The cutoff may also preserve any specified closed collection of poses uniformly below the peak.

No estimate proves that a near-minimizing sequence with these margins and this compactness exists for the chosen $H$. In particular a decrease of every single positive peak does not yet certify one ppm, and a zero infimum alone would still need control in time and a demonstrated refinement for the numerical construction.
