# A closed low saddle sphere whose entire image misses every open unit normal ball based on the hard pieces

**Status.** Proved for the low aligned disk motion of R1811. One closed strong spatial-$C^2$ sphere retains all three prescribed pieces and both boundary jets. Every signed unit ball based on the belt or either disk avoids the **whole** surface in its interior. The initial diameter is at most $9.962$. For a full reach certificate it suffices to control pairs with both points in the free part. The common metric on the free part is still open.

## The radial interval from the two sets of hard centers

Use the zero-yaw low placement of [R1805](R1805-the-low-aligned-saddle-disks-clear-every-opposite-side-unit-ball-of-the-moving-belt.md) and the material sphere and disk shape clock of [R1811](R1811-a-positive-radial-graph-on-the-entire-registered-low-saddle-shoulder.md). We retain $|Y|\le1.04$ on the belt and material radius $6/5$ on each disk. At a hard point $P$ with outward normal $n$ put $U=P-n$, $V=P+n$. All the open unit balls of the first class are disjoint from all of the second class, for every time, by R1805. A positive radial graph imposes the additional ordering that interior balls precede exterior balls along any common ray.

For a center $Z$ and unit direction $\omega$, intersections with its closed unit ball on the nonnegative ray form a closed interval, possibly empty. Its unconstrained endpoints are
$$
 Z\cdot\omega\ \pm\sqrt{1-|Z\times\omega|^2},
$$
when real. Intersect the resulting interval with $[0,\infty)$. Let $l(t,\omega)$ be the supremum of the far endpoints of all nonempty inner intervals, including zero as a default. Let $u(t,\omega)$ be the infimum of the near endpoints of the exterior intervals, with default $+\infty$. All quantities refer to the actual moving hard pieces.

For two disjoint open balls of equal radius with centers $U,V$, if $|U|<|V|$ then on every nonnegative ray meeting both closed balls the $U$ interval comes first. Indeed the entire $U$ ball is in its nearest-center half-space and the entire $V$ ball is in the opposite closed half-space. The origin is strictly on the $U$ side of the perpendicular bisector. A ray reaching the opposite side passes the plane just once. Tangencies and one-point intervals obey the same weak order.

## All pairs have the required order

Write $h=\cos\gamma$, $\alpha=|\sin\gamma|$, and $H=1.22+h(S/\sqrt2+1.044)+m_0$ with the notation of R1805. In either disk the inside center obeys
$$
 |U_D|^2\le 1.473^2+(H-.802)^2
       \le 1.473^2+(.4182+2.156h)^2 .
$$
This uses $0<H-1.16\le |(U_D)_z|\le H-.802$, $S<1.571$ and $m_0\le.0001$. Any outside disk center has norm at least $H+.802$. The square difference is positive since $3.208H>1.473^2$. This compares every disk inside center with every disk outside center, including the reflected disk.

For inside disk and outside belt, every exterior belt center has horizontal radius greater than
$$
 R_*(h)=2.227+2h-1.111h^2 .
$$
For panels this follows from R1805 equations (4)--(5) and $\alpha\le1$. For a turn its horizontal coordinate along its $p$ axis is at least $3.053+\sqrt2h>R_*(h)$. The difference of the squared bounds is
$$
 R_*^2-\{1.473^2+(.4182+2.156h)^2\}
 =2.61490876+7.1047216h-5.59673h^2-4.444h^3+1.234321h^4 .
$$
The second derivative is negative on $[0,1]$ since $h^2\le h$. Its endpoint values are $2.61490876$ and $.91322136$, so the square difference exceeds $.91$ at every phase. The disk inside center is nearer the origin than the belt outside center. R1805 supplies disjointness, including strict separation for this mixed pair, and the bisector argument applies.

For inside belt and outside upper disk, every point of the latter closed ball is strictly higher than every point of the former closed ball by the center-height difference greater than $2.022$ in R1805. The disk outside ball lies in the positive upper half-space. On a ray meeting it the height increases, so the belt inside ball is encountered first. Reflect for the lower disk.

For pairs within the belt the convex body $K+\overline B_1$ used in R1777 contains the origin and all the belt inside balls. Its interior misses the belt outside balls by the supporting half-space condition. Every ray exits this body once, giving the required order. These cases prove $l\le u$ at every time and direction.

## Strict room away from the original hard directions

For the same disk, two different hard points $P,Q$ cannot give tangent opposite unit balls. The disk is a graph over a convex domain with Hessian norm at most $L=9/32$. Taylor's formula on a horizontal segment gives $|(P-Q)\cdot n_P|,|(P-Q)\cdot n_Q|\le L|P-Q|^2/2$. The map from the graph gradient to its upward unit normal is $1$-Lipschitz, since the normalizing vectors $(-\nabla f,1)$ have norm at least one. Thus $|n_P-n_Q|\le L|P-Q|$. Expansion gives
$$
 |(P-n_P)-(Q+n_Q)|^2-4
 \ge (1-2L-L^2)|P-Q|^2>0 .
$$
The reflected graph has the same bounds. All pairs on distinct hard pieces have strictly separated opposite centers by R1805.

In the belt let $U_Q=Q-n_Q$. The supporting inequality $n_Q\cdot(U_P-U_Q)\le0$ gives
$$
 |(Q+n_Q)-U_P|^2\ge4+|U_P-U_Q|^2.
$$
If two opposite unit balls touch, their contact is consequently $Q$, even if different material points have the same inside center. For the same disk the only possible contacts are likewise the original points. Compactness of the two center sets implies that equality at a finite, positive value $l=u$ requires such an actual ball contact. It can therefore occur only in a hard direction. No exterior ball meets the origin. On a hard ray the ball pair attached to its own point touches there: positive outward support, proved in R1811, puts that hard point at the far end of the inner interval and the near end of the outer interval. Hence the envelopes agree precisely with the actual hard radius there. On the open angular complement $l<u$.

The lower obstacle $l$ is upper semicontinuous in $(t,\omega)$, and the upper obstacle $u$ is lower semicontinuous. For the first statement take a subsequence of maximizing centers and ray points; boundedness gives a limiting point in a limiting closed inner ball. The second statement is the same compactness argument applied to minimizing exterior points when their limiting distances are finite. These one-sided properties include rays tangent to a hard ball.

At the initial time every belt inside center has norm at most $3.98$. The polar inside centers and their unit balls also lie in the $4.98$ ball by the bounds above. Thus $l(0,\omega)\le4.98$. Use an additional smooth ceiling $c(t)=4.981+C t$ with $C$ large enough that $l<c$ throughout. Such a finite $C$ exists because the hard centers on fixed compact material sets are smooth in time with bounded velocity. The same ceiling can dominate the actual hard *positions* and a sufficiently small true collar extension: the enlarged initial belt lies inside $4.98$ and the extended low disks strictly inside it. Replace $u$ by $\min(u,c)$ on the angular complement. The strict gap there persists.

## Smooth material completion inside all the intervals

Use the genuine belt extension from $1.04$ towards $1.043$ and the Cartesian disk formula on radii slightly above $6/5$. For a sufficiently small fixed enlargement all cross-piece strict inequalities used above persist by compactness. The belt's own supporting comparison is valid throughout the enlarged belt. The disk Hessian bound stays strictly below the value needed for $1-2L-L^2>0$. Its positive outward support and all azimuth inverses persist. Applying the ray-order argument to the enlarged pieces shows that their true graph radii on the added collars lie between the *original* $l$ and $u$. The small collars are disjoint as direction graphs by the slope separation in R1811.

On the open complement of the original hard directions choose at each point a positive real number strictly between the obstacles with the ceiling imposed. Semicontinuity leaves that same number strictly admissible on an open neighborhood. A smooth locally finite partition of unity on this space-time region combines these constants to make a smooth strictly admissible positive graph radius. Use smooth cutoffs across the true enlarged collars to blend it with the genuine collar radii, keeping those radii on a smaller neighborhood of the hard pieces. Every blend stays in the original closed interval by convexity, also when the collar itself touches one original inner ball. A finite-group average retains the quarter-turn reflection symmetry because the hard data and the obstacles have it. These cutoffs are performed away from the edge of any angular coordinate chart, or equivalently on the direction sphere. They work up to the ends of the time interval.

Use the registered direction maps of R1811, choosing their collar parametrization to equal the true one on a smaller collar, or using their already matching two boundary jets. The radial graph just constructed supplies the physical radius in those directions. The complete result is a strong spatial-$C^2$ family of embedded spheres on one material domain, with the original hard data and with $D_0\le 2c(0)=9.962$. No point enters any open hard inside or outside unit ball. The original opposite belt labels give $\delta_{\rm mat}>2.04$ at the terminal time. The varying isolated saddle center from R1811 ensures some time arbitrarily near that endpoint with both $\delta_{\rm mat}>.2D_0$ and positive whole-image discrepancy.

For every hard $P$ and every point $Q$ of the full closed image we have now obtained
$$
 |n_P\cdot(Q-P)|\le |Q-P|^2/2 .
$$
If, for a desired radius $r\le1$, the analogous bound $|n_P\cdot(Q-P)|\le|Q-P|^2/(2r)$ holds for every pair with *both* points free, then the full image has reach at least $r$. Indeed a point at distance $d<r$ has a nearest point by compactness, and the connecting segment is normal there. If one of two putative nearest points is hard, its already established bound excludes the other by expanding the squared distances. If both are free, use the free-pair bound. No separate reverse estimate from each free point to each hard point is needed for this implication.

This supplies the full hard-based rolling inequalities for an actual geometrical completion. The free-pair estimate and the common first form on the shoulder must hold for the **same** completed motion. The radial obstacle alone supplies neither condition.
