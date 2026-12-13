# Two ball openings at zero first-order distance under local one-sided room

**Proved.** Consider smooth or $C^{1,1}$ embedded closed connected surfaces $S_i$ in a common bounded region with reach $\ge r_i\to r>0$, bounding their closed domains $U_i$. For a pair of different points $p,y$ of an oriented boundary use the two signed prices
$$
         \pm 2r_i N(p)\cdot(y-p)/|y-p|^2
$$
with $N$ the outward normal. Assume:

1. Every sequence of pairs whose absolute prices tend to one has chord length tending to zero, including on subsequences.
2. There is no subsequence with a positive price tending to one and a negative signed contact (the opposite choice of sign tending to one) with the two base sites tending to each other.

In the second condition the two chords can be of arbitrarily different lengths and directions. Equivalently there are a fixed $\rho>0$ and $L>r$ so that near every site, on the whole boundary within $\rho$ of it, one chosen side has rolling balls of radius $L$, for all late $i$. Indeed if both signs cannot be found near their thresholds in the same small ball, one sign has a fixed gap on all chords based there. This gives the stated rolling balls by expanding squared lengths and using connectedness of the open ball on the chosen side. Conversely the ball estimate gives that gap. The first condition also follows if all limiting images have no ball of radius $r$ with two distinct contacts, by the normal ball inequality.

For arbitrary $h_i\downarrow0$ let $q_i=r_i+h_i$. There is a canonical modification $\widehat S_i$ with
$$
      \operatorname{reach}(\widehat S_i)\ge q_i,\qquad
                        d_H(\widehat S_i,S_i)=o(h_i).                 \tag{1}
$$
In fact the same distance estimate holds for the signed distances uniformly in space. The output is a connected embedded $C^{1,1}$ surface for late $i$. The construction uses sets only, makes no choices among feet and commutes with all Euclidean isometries, including reflections. It leaves a surface of reach at least $q_i$ unchanged.

## One side

Suppress the index. In the closed domain $U$ let
$$
     E=\{a:\overline B(a,q)\subset U\},\qquad
     V=E+\overline B(0,q).
$$
The construction also applies to the closure of the exterior, exchanging inward and outward. We prove the following more detailed assertions about $V$.

* It is inside $U$ and changes the boundary and signed distance by $o(h)$.
* Near every region with the stronger **inner** balls it leaves the set unchanged.
* Near every region with the stronger **outer** balls, its boundary has inner balls of radius $q$ and outer balls of radius at least a fixed $L'$ between $r$ and $L$.
* Everywhere its boundary has reach at least $r_i$. The new surfaces still satisfy both sequential hypotheses and have the same limits.

To check distance, fix any small $\epsilon>0$. For every old foot $p$, the point $a=p-(q+\epsilon h)N(p)$ belongs to $E$ for late indices. Indeed for all sufficiently short chords $b=y-p$,
$$
 |a-y|^2\ge (q+\epsilon h)^2-(1+\epsilon)h |b|^2/r_i\ \ge q^2
$$
if the fixed chord threshold is chosen small relative to $\epsilon,r$. For longer chords the first hypothesis gives a fixed strict price gap, proving the same inequality. The center is inside since the segment from distances below $r_i$ to $q+\epsilon h$ along this normal cannot cross the old boundary, by the same estimates (or by distance at $r_i$ and the small increase). Thus $V$ contains every old inside point with boundary distance at least $\epsilon h$. For distances in $[\epsilon h,q]$ use a nearest boundary point and its inward normal segment inside the displayed ball, and for larger distances use the point itself as center. This proves the assertions about distance, since the new boundary lies in the old strip and every $p$ has an inward segment of length $\epsilon h$ meeting the new boundary. An extra factor two in the strip suffices for the signed estimate. The same argument using actual inner balls of radius $L$ shows exact agreement on smaller neighborhoods of a region with the stronger inner balls: points of the strip there have local old feet and lie in the corresponding radius-$q$ balls.

## The outer ball after an inner opening

Let $x$ be on the new boundary in a region with the stronger outer balls. Write $x=a+q u$ with $a$ a nearest point of $E$, $|u|=1$. The distance is exactly $q$, and $a$ is at distance $q$ from the old boundary. For its compact set of old nearest points $p$ write
$$
                     v_p=(p-a)/q=N(p).
$$
Their diameters tend uniformly to zero by the first hypothesis: two separated feet would have $2qN(p)\cdot(p-y)=|y-p|^2$ for another foot $y$, giving prices tending to one. The normals then cluster by the common reach bound. For instance the nearest projection of a short spatial segment provides a short intrinsic path, on which normal variation is bounded by length divided by $r_i$ (or use the two rolling balls).

The vector $u$ is a positive linear combination of these $v_p$. To verify this, the cone generated by these closely aligned unit vectors is closed, since their convex hull is compact and stays away from zero. A separating vector if $u$ were outside could be made to have negative dot product with all $v_p$ and positive dot product with $u$, by a small change against their common direction. Moving $a$ a little along this vector would strictly increase distances to all active feet, and preserve all constraints by compactness (strict derivative on a neighborhood, fixed gap outside). It would decrease distance to $x$, impossible. Write $u=\sum c_p v_p$ in a finite such representation. The sum of the coefficients is between one and $1+o(1)$ uniformly by clustering. Thus $|x-p|=o(1)$ for every active foot, and the stronger exterior balls apply at all of them when working in the smaller neighborhood.

For any $b\in E$, disjointness of the old outer ball of radius $L$ at $p$ and the inner ball of radius $q$ about $b$ gives
$$
          |b-(a+(q+L)v_p)|\ge q+L,\qquad
          2(q+L)v_p\cdot(b-a)\le |b-a|^2 .
$$
Adding with the coefficients gives an open ball about $a+K u$ of radius $K=(q+L)/\sum c_p$ missing $E$. Consequently the ball of radius $K-q$ about this same point misses $V$ in its interior and touches at $x$. Since $K-q\ge L-o(1)$, the claimed $L'$ works. The inner radius-$q$ ball is supplied by $a$ itself. All estimates hold uniformly using, for example, a quarter of the neighborhood radius in the assumptions.

## Global boundary and second side

At every new boundary site there are now opposing inner and outer balls, both of at least radius $r_i$. On the unchanged patches use the original balls. These conclusions hold in the ambient space for the entire balls. They give a unique outward normal direction (opposing balls must be tangent). With radius $r_i$ denoted by $s$, comparing opposite balls at two sites $x,y$ in both orders gives
$$
                |N_x-N_y|\le |x-y|/s
$$
by adding the two squared inequalities. Locally the boundary is a graph over the plane normal to $N_x$ through $x$: on a small cylinder the two caps lie on opposite sides in the two balls, and a vertical line has at most one boundary site by the ball inequality and normal continuity. The same inequality yields a Lipschitz graph, since for short chords the component in direction $N_x$ is at most a small fraction of their length. Its deviation from each tangent plane is quadratic, so it is $C^{1,1}$ by the normal bound. This proves the claimed regularity, and reach follows from the global ball inequalities.

The new boundary is connected. To see this, its normals as unoriented lines approach those of the corresponding old nearby sites uniformly: otherwise take converging sites on a Hausdorff convergent subsequence. The limiting image is a $C^{1,1}$ surface by the [signed-distance argument](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md); both normal lines must be its normal line there by passage of the ball inequalities. Each short old normal fiber meets the new boundary by the strip argument and does so uniquely by the new ball inequality and normal closeness. Projection onto the old surface is thus a homeomorphism. The same limiting argument shows the first sequential hypothesis persists: a separated limiting tight chord on the new boundary would give a separated limiting tight chord on the old boundary by taking approximating feet and the appropriate normal sign. The second hypothesis persists by the local stronger balls proved above with reduced uniform neighborhood sizes. In regions where the original inner side had extra room that side still has it, and where the original outer side had extra room it now has at least $L'$.

Apply the identical opening with the same $q$ to the closure of the exterior of $V$, then take the closure of the complementary domain. This is the claimed modification. On the original stronger-outer patches the second operation leaves $V$ unchanged with its inner balls of radius $q$ and stronger outer balls. On the original stronger-inner patches it supplies outer balls of radius $q$ and keeps stronger inner balls. As all statements hold on fixed reduced neighborhoods and the displacements tend uniformly to zero, this covers the entire final boundary. This proves (1). If already both ball radii are at least $q$, the fiber argument for the exact inner patches on both steps gives no change.

## Continuous movies

The assertions apply uniformly over additional compact time parameters under the same sequential hypotheses for arbitrary choices of one time at each index, since otherwise one could choose offending times. If the old boundaries and oriented signed distances depend continuously on time in the uniform topology, so do the new ones, for every sufficiently late index. To check this at either opening, the sets of centers are superlevel sets of inside distance at level $q$. Each site of equality is a limit of strict sites, by moving the center a little opposite the clustered directions to its feet, using the derivative argument above. Consequently these closed sets vary continuously in local Hausdorff distance: limits belong by continuity of the inequality and each strict site persists. For the exterior all changes take place in a fixed ball, so this local assertion suffices. The dilated sets are the sublevel sets of distance to the centers at level $q$. All sites of equality are genuine boundary sites. In the outer-ball region this follows from the very same cone and exterior-ball proof, which only used the distance being $q$. Elsewhere, in the unchanged region any inside point strictly inside an old inner ball of radius $q$ has distance strictly less than $q$ to the centers. Any point with old boundary distance at least $q$ is itself a center. These facts also cover interior sites away from the strip. Hence limits of boundary sites are boundary sites, and every boundary site is approximated by boundary sites since there are strict sites on both sides arbitrarily close. This proves the asserted continuity including the signs.

This is a geometric construction of $C^{1,1}$ images. Parametrization and smooth recovery are additional steps before using it to bound metric error in a polynomial movie.
