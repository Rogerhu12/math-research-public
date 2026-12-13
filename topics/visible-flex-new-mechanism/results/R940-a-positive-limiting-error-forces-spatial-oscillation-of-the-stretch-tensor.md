# A positive limiting error with strict geometric margins forces spatial oscillation of the stretch tensor

**Proved.** In the [fixed polynomial middle problem](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) fix $H,g$, time interval, time tests, symmetries, diameter and tube constraints once. In particular the initial data of this variational problem can be taken from the complete 142-piece construction. For every pose $Y$ write
$$
                   C_Y(Y(p))=dY_p\,g_p^{-1}\,dY_p^t                     \tag{1}
$$
as a symmetric three-by-three matrix with Euclidean spatial indices. Its two positive eigenvalues are the relative metric eigenvalues, not their square roots. Its kernel is the spatial normal. Write $E(Y)$ for the maximum absolute deviation of the positive eigenvalues from one.

Suppose admissible polynomial movies have errors tending to the infimum $e_\infty$ over all finite degrees and **uniform strict geometric margins**. If $e_\infty>0$, then along a subsequence there are near-maximizing times $t_j$, two material points $p_j,q_j$ in that same pose $Y_j$, and $a>0$ such that
$$
 \begin{split}
  E(Y_j)&\longrightarrow e_\infty,\qquad
            |Y_j(p_j)-Y_j(q_j)|\longrightarrow0,\\
   |C_{Y_j}(Y_j(p_j))-C_{Y_j}(Y_j(q_j))|&\ge a .                        \tag{2}
 \end{split}
$$
One can require in addition that at least one of these two points has a relative eigenvalue with absolute deviation tending to $e_\infty$.

Consequently **$C^1$ subsequential compactness of near-maximizing individual poses suffices for zero infimum**. It also suffices to control the spatial modulus of the tensors (1) near the extremal slots as specified by the negation of (2). In particular the bound on $\nabla^g(Y^*g_{\rm Eucl})$ in the [earlier compactness test](./R940-the-saturated-chord-alternative-with-only-bounded-first-derivatives-of-the-material-tensors.md) alone suffices under the strict margins, with no star, chord or curvature-sign tests. No hypothesis of $C^2$ compactness, time modulus or analyticity of a limiting pose is needed.

## Compact limits retaining only the spatial data

Argue by contradiction with $e_*=e_\infty>0$, assuming (2) with the additional near-extremal point requirement fails. Take all subsequential Hausdorff limits of the compact graphs
$$
                  \mathcal G_Y=\{(Y(p),C_Y(Y(p))):p\in M\}
$$
for near-maximizing individual poses along the sequence, using only the first half of the time interval by exchange. The graphs are uniformly bounded by the fixed metric bound and opposite-label centering. Compactness of the space of nonempty closed subsets of a compact box follows by successive finite nets, or by uniform convergence of a subsequence of the distance functions. Thus the set $K$ of such limits is nonempty compact by diagonal selection. Every open neighborhood of $K$ contains all graphs of error at least $e_*-\eta$ for some $\eta>0$ and all sufficiently late movies. The graphs of each individual movie depend continuously on time.

Every projected limit $S$ is a compact connected $C^{1,1}$ embedded surface. Here are details independent of any material compactness. From the actual reach bound $R>0$, extend the signed distance of each pose by constants on the two sides outside its tube of width $R/2$, using instead of distance a smooth increasing truncation equal to distance on $[-R/4,R/4]$ and constant near the outer edges, with the same sign away from zero. Use outward orientation. The functions have uniformly Lipschitz gradients by the parallel surface formula and $|k_i|\le1/R$ as in the [normal perturbation proof](./R940-normal-perturbations-with-short-line-control-and-a-bounded-spatial-Hessian.md). Pass to a $C^1$ limit on a fixed large ball. Its zero set is exactly the projected Hausdorff limit since near zero the functions are true signed distances. Its gradient there has unit length. The implicit function theorem gives the asserted regularity. The tangent planes of approaching poses converge to these planes. Connectedness follows from Hausdorff convergence, and the imposed spatial symmetries pass to the limit. Thus the kernel of each matrix above a given point is precisely the normal line of $S$.

The limiting graph can be multivalued over space. At **every point with an extremal matrix**, meaning that a positive eigenvalue has deviation $e_*$ in absolute value, the fiber is a singleton. Indeed choose approximating graph points along the very same subsequence for two different matrices in this fiber. They would satisfy (2) with the additional requirement. We use no uniqueness elsewhere. The extremal base set $A$ is compact, the matrix field restricted to $A$ is continuous by the closed graph property, and its two positive eigenvalues lie in $[1-e_*,1+e_*]$ everywhere on $A$.

## A strict inequality on the limiting slots

To apply the [spatial release lemma](./R940-spatial-rank-one-release-for-a-merely-C1-limiting-parametrization.md), use material surface $S$ and its inclusion as embedding. On $A$ the comparison metric is the inverse of the matrix restricted to the tangent plane. One can extend it continuously without adding any new extremal slots. In fact on $A$ write the ambient matrix as $P+T$ with $P$ the tangent projection and $\|T\|_{\rm op}\le e_*$. Extend the entries of $T$ continuously, symmetrize and average over the mirrors, project onto the tangent planes and apply radial truncation to the operator norm ball of radius $e_*$. Finally multiply the result by $1/(1+\operatorname{dist}(\,\cdot\,,A))$ and add $P$. On each tangent plane this is positive and strictly within the error bounds off $A$. Use its inverse there as the metric. Continuous entry extension, for instance, follows by interpolating values at nearby points of the compact set using a partition of unity on its complement with neighborhood radii smaller than half the distance to the set.

The mirror argument of the release lemma uses only the $C^1$ charts of the surface, not a preferred spherical parametrization. A spatial mirror meets $S$ transversely: if a tangent plane coincided with the mirror, the local graph by reflection would be in the plane, and the set of such coincidences would be open and closed in $S$, impossible on a compact connected closed surface. The mirror circles locally are therefore fixed curves, with the transverse tangent direction normal to the spatial mirror. Two different mirrors through a surface point give transverse fixed curves, and three through one point would force an invariant tangent plane equal to a mirror. The local proof with two measures, a transverse coordinate and a projected flux consequently applies without change. Equivalently, all its tests here can be taken directly in spatial coordinates on the $C^1$ surface.

For matrices $C$ above $z$, use unit spatial tangent vectors $u$ with signed value $\sigma(u^t C u-1)$ and let $w=C^{1/2}u$. These represent precisely the old signed unit tests and their spatial differentials up to the natural isometry of the two unit circles, by polar decomposition. The release lemma gives a smooth world field $W$ and localized spatial squares $Q$ such that
$$
             \sigma(2w\cdot DW(z)w+Q(z)(w,w))<0                       \tag{3}
$$
on the extremal slots of the full graph, since the extension agrees on $A$. Choose the compact amplitude supports in small world balls around **two-sign points**, disjoint from the fixed mirrors. This is possible in the following precise sense. At each two-sign point all matrices in a sufficiently small world neighborhood have a uniform gap between their two positive eigenvalues, by singleton fibers there and compactness. Take finitely many such neighborhoods covering the two-sign set before applying the release lemma, and localize amplitudes within that union. If the two-sign set is empty no amplitudes are needed.

## A fixed finite cover and realization

There is a nuance in freezing directions away from an extremal point. At a nonextremal base point in a support the graph need not be single valued. Only directions of **near-extremal tests** need to be frozen. We spell out how to use the [short primitive theorem](./R940-pointwise-metric-control-from-short-primitives-near-a-C1-compact-set.md) in this situation.

First take a finite cover of $K$ in graph space with fixed data $W_j,Q_j$ from (3). Take continuous weights supported on smaller closed subsets of these neighborhoods, summing to one near $K$. There are constants $\delta,\eta_0>0$ such that each active list gives the left side of (3) at most $-\delta$ on all tests with old signed value $\ge e_*-\eta_0$ in the corresponding graph neighborhood. The simplicity gap holds there on each active compact support. These facts follow by taking limits of failing tests and using the compactness of graph points and unit directions with a uniform gap from the zero normal eigenvalue. Use the convex combination of the lists with the weights, multiplying amplitudes by square roots of weights. Also allow a taper $v\in[0,1]$ multiplying the vector field and all squares, using $\sqrt v$ on amplitudes. The full strict estimate is used for $v=1$.

Choose $\rho>0$ sufficiently small for the desired reach margin in (2) of the short primitive theorem, then $\epsilon>0$ with $(1+e_*)\epsilon<\rho\delta/8$. Obtain $L$ and the directional tolerance in (6) of that theorem using the fixed list. In its freezing step replace the compact set of poses by $K$ in graph space and use only the compact set of pairs
$$
  (\mathcal G,z),\quad \mathcal G\in K,\quad
     z\text{ extremal for }\mathcal G,\quad
     z\in\operatorname{supp}b_i,\quad
     \mathcal G\text{ in the closed allowed set for }i .
$$
Here the pair of ordered eigenlines is continuous, by singleton fibers at extremal points and the gap. Small products of a graph neighborhood and a world ball therefore give the desired angular tolerance. In fact by shrinking a product all matrices from those nearby graphs above the ball have lines within the tolerance of that product's fixed pair: otherwise a subsequence would yield a second matrix at the center point or violate simplicity there. Use finitely many smaller products and the same partition. Their union covers all near-extremal image points in active supports of all graphs close enough to $K$, with a fixed smaller near-extremal threshold. Failure would again give a convergent sequence to a missed extremal point with a closed support incidence. This supplies the partition sum one exactly where required. On other image points no cancellation is needed and the uniform bound on the tensor remainders still holds. This is the only use of the original $C^1$ pose topology in the freezing step.

The remaining construction takes place entirely in ambient space using the actual poses and their reach. The primitive correction and any reflected copy are supported on the larger products with uniform simplicity and the prescribed line approximation whenever used. On near-extremal tests in active supports the pointwise estimate (4) of the short primitive theorem holds on both lines. On near-extremal tests outside those supports the fluctuation vanishes, so the partial partition and zero extra weight work as in that theorem. A sufficiently near-extremal unit direction is uniformly close to one of the two lines in these simple regions, by the spectral gap and the upper bound $e_*+o(1)$ on the old movie errors. The normalized $w$ direction has the same property since $1-e_*>0$. By the fixed uniform tensor bound we may shrink the test band again and pass to sufficiently late movies to get, for full weight $v=1$,
$$
 \sigma \bigl(|(I+DB_t)w|^2-|w|^2\bigr)\le -h^2\rho\delta/2            \tag{4}
$$
throughout the final high band. Here $B_t$ is the total spatial displacement of that theorem. All signed tests change by at most $C_2 h^2$. The neighborhoods and widths are fixed before choosing $h$ small, since the length ratio $L$ and all frame tolerances were chosen independently of $h$.

## Contradiction

Use the neighborhood property of $K$ to choose $\eta>0$ small enough for all graphs with pose error $\ge e_*-\eta$ to be in the chosen neighborhood for late movies. Also take $\eta<e_*/3$ inside all the required bands. Taper by pose error from zero at $e_*-\eta$ to one at $e_*-\eta/2$. Use the identity elsewhere. This gives continuous spatial fields and weights on the entire first half. Use the time interpolation of the normal perturbation theorem and extend the result by the time exchange, with the exact middle unchanged.

Take one sufficiently small $h$ so $C_2h^2<\eta/4$ and all estimates including (4) hold. These are genuine embedded poses. The change in reach is uniformly small by the world bound
$$
         \operatorname{reach}((I+B_t)Y)
             \ \ge\ \frac{(1-\|DB_t\|)^2}
                 {(1+\|DB_t\|)/R+\|D^2B_t\|} ,
$$
where $R$ is the uniform old lower bound including its strict margin. This follows by transforming the normal ball inequality as in the fixed search. The derivative norms here are sup norms on a containing ball. The coefficient multiplying $\sqrt\rho$ in the Hessian bound is independent of the later accuracy choices, so the prior choice of $\rho$ is valid. The other strict geometric inequalities persist by uniform $C^0$ closeness. Each signed test above $e_*-\eta/2$ improves by (4) and the rest stay below $e_*-\eta/4$. Thus all late movies are improved below $e_*$ by a fixed amount. Approximate each of these continuous movies in spatial $C^2$ uniformly in time by finite polynomials, symmetrizing and restoring the exact middle as in the [whole-time argument](./R940-whole-time-nonlinear-descent-and-loss-of-C2-compactness-at-a-positive-floor.md). The strict margins persist for each individual movie. This contradicts the definition of the infimum.

If individual near-maximizers are $C^1$ precompact with embedded limits, the two points in (2) have coincident material limits on a subsequence and (1) converges uniformly, impossible. The asserted sufficient derivative condition gives just this compactness by the Gauss formula and reach, as in the bounded derivative test. The new conclusion eliminates every stationary $C^{1,1}$ limit that could occur under that hypothesis. What remains is uniform strict geometric slack and control of fine-scale stretch oscillations in an actual near-minimizing sequence. The proof supplies neither such a sequence nor a numerical degree bound or time compactness.
