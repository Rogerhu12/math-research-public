# Two terminal sectors through both shoulders and exact projection bounds on smooth spheres

**Proved.** Use the [four-disk sphere with a full middle cylinder](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md). On each arm we can add a terminal strip of circumferential width at least $1.26$ running the full height of the end cylinder, through the upper and lower transitions and into open spherical regions. Both of the extra strips together add more than $9.73$ units of true area to the set with a common metric. Each contains the radial line used for the marked displacement. The high pieces on the two arms undergo their actual, independently timed translations.

Moreover, the full initial-distance tests with **both** end-normal terms hold with **zero loss on a single smooth family**. This includes all directions, all initial paths on the closed surface and all marked points on the old and new pieces, also at different heights. The geometric inequalities remain
$$
 D_0<9.990,\qquad \inf\operatorname{reach}>1,\qquad
             \delta_{\rm mat}>3.384,\qquad\delta_{\rm E}>1.397
$$
with fixed area form, volume and integrated mean curvature. The central cylinder can still bend. These tests alone do not produce a common metric on the four remaining disks.

## 1. Statement and notation

Write $X_1,X_2$ and $N_1,N_2$ for the actual target locations and unit normals at the two ends of an initial path of length $l$. For any unit vector $e$ set $\phi_i=\arcsin|e\cdot N_i|$. The test is
$$
 |e\cdot(X_2-X_1)|\le
    \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds .           \tag{1}
$$
Use the two sufficient comparisons from Section 1 of the linked proof. One is a curve traversed within time $l$ at speed at most one, with matching endpoint positions and normal lines, and a perpendicular normal line moving at angular speed at most one. The other is the full charge
$$
 \sup_{|e|=1}\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}
 \le l,\qquad \lambda(\phi)=\phi-\sin\phi .                          \tag{2}
$$
We will use the latter with a strict gap. As there, the comparisons are made on each of the four disks before concatenation with the travel on the marked material.

Recall the ideal dimensions
$$
 B=2.005,\quad b=1.002,\quad F=2.01,\quad G=1.26,\quad
 L=2.946,\quad P=1.444,\quad H=1.9817,\quad h=.05,\quad a=.24,
$$
$$
 D=BF,\quad S=P+D+L,\quad T=S+bF,\quad M_i=S-bF,\quad
 Q=\pi b,\quad H_0=H-h,\quad U=2H_0+Q,\quad R=B+b .
$$
On each side the planar axis runs straight for length $P$, turns through $t\in[G,F]$ over length $D$ and goes straight for $L$. The initial clock is $F$. The right endpoint is
$$
 E(t)=(P+D\sin(t)/t+L\cos t,\ D(1-\cos t)/t+L\sin t).
$$
Use the reflected formulas on the left. Use height relative to the upper rim of the band $|y|\le h$, so the upper boundary of this band is at relative height zero. The right upper disk has marks $M(d)$ on the central cut at $x=a$ and outer, cap and inner rim labels $O(m), C(u), I(n)$ as defined in the linked proof. Their true perimeter labels are $m,T+u,2S+Q-n$ for the three rim types, with $a\le m\le T$, $0\le u\le Q$, $a\le n\le M_i$. The parameter $0\le d\le U$ is transverse arclength from the upper outer rim.

The new labels in this disk are
$$
 \begin{split}
 C_*(u,z)&=(E(t)+b(\sin\alpha,-\cos\alpha),z),\qquad
             \alpha=F+u/b,\\
 1.13&\le u\le2.39,\qquad 0\le z\le H_0 .
 \end{split}                                                       \tag{3}
$$
Their normal is $(\sin\alpha,-\cos\alpha,0)$. These points stay on the translating terminal cap because
$$
          2.39<Q-b(F-G)=2.3963758\ldots .
$$
The same is true on a slightly larger angular interval. At (3) the cylinder has an exact extension by translation into the upper hemisphere. We first keep the new hard set up to $z=H_0$ for the ideal test and return to the extra spherical material in Section 5.

## 2. Cap contacts and the same wall

The far meridian $V$ has outer and inner halves $V_o(j),V_i(j)$ at transverse coordinates $j,U-j$, where $0\le j\le U/2$. A trip from $V$ to the side and back pays the intervening meridian arc by transverse variation. Thus when both ends are on the cap we can use a cap path between them. When one end is on the side it suffices to handle one leg from the other end to the cap edge following a side path. These replacements, including repeated contacts, are justified as in Section 3 of [the changing-turn calculation](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md).

Two labels of (3) are covered by the translated initial cap path. For one label of (3) and any original cap label $C(v)$ at relative height zero, the cap leg costs at least
$$
                Z(v-u,z),\qquad Z(c,j)=\sqrt{c^2+j^2}.
$$
Indeed any excursion above the equator of the hemisphere between two of its points pays their angular distance. Thus the entire path length pays the unrolled cylindrical distance. Use the product of true target perimeter arclength and height, even when the mark $C(v)$ has left the cap. More generally, if the longitudinal spacing of two perimeter labels is $p$ and the height difference is $z$, the cost $Z(p,z)$ always suffices for a curve comparison by taking the straight segment in those coordinates. The normal line along this segment has speed at most $1/b<1$.

For a final leg between $C_*(u,z)$ and $V_o(j)$ or $V_i(j)$ put $w=u$ or $Q-u$, respectively. Its cost is at least $Z(w,j-z)$ when $j\le H_0$. When $j\ge H_0$ its cost is at least
$$
  b\arccos\big(\cos((j-H_0)/b)\cos(w/b)\big)
       \ \ge\ w-\tau(w)(j-H_0),\qquad
        \tau(w)=(2w/Q-1)_+.                                        \tag{4}
$$
The first inequality comes from collapsing the cylinder onto the equator. For $w\le Q/2$ the first expression is at least $w$. Otherwise as a function of $(j-H_0)/b$ it is concave between 0 and $\pi/2$, by twice differentiating with $\cos(w/b)<0$. Its endpoint chord gives (4).

Consider a side path from a rim point up to $V$ costing at least $Z(c,j)$ where $c$ is its initial longitudinal distance along the **same** rim to that meridian. After adding the cap leg, the cylindrical case gives $Z(c+w,z)$ by the triangle inequality. For an upper hemisphere contact the same lower bound follows if
$$
                    H_0/Z(c,H_0)\ge\tau(w).                         \tag{5}
$$
Indeed the derivative in $j$ of $Z(c,j)$ is then at least $\tau(w)$ and $z\le H_0$. This covers the following ranges.

* From $I(n)$ to $V_i(j)$, $c=M_i-n$, by inner product coordinates. Here $\tau(Q-u)<.283$ and $H_0/Z(M_i-a,H_0)>.298$.
* From $O(m)$ with $m\ge T-L$ to $V_o(j)$, $c=T-m$, by the final straight. Here $\tau(u)<.519$ and $H_0/Z(L,H_0)>.548$.
* From an earlier $O(m)$ to $V_o(j)$ use $c=T-m$ if the selected initial turn has maximum transverse value $q\le H_0$, as in the earlier proof. All cylinder contacts work. For hemisphere contacts use this argument if $u\le1.85$, since $\tau(1.85)<.176$ and $H_0/Z(T-a,H_0)>.186$.

## 3. All remaining routes to the high labels

Use the [verification program](../scripts/r940_attach_two_full_height_terminal_sectors_to_the_four_disk_projection_test.js). The table lists every route for which it verifies the strict bound (2).

| Starting label | $V_o$ half | $V_i$ half |
|---|---|---|
| $M(d)$ | All | All |
| $I(n)$ | All | Covered by Section 2 |
| $O(m)$ up to $T-L$ | $q\ge H_0$, also $q\le H_0$ when $j\ge H_0$ and $u\ge1.85$ | All |
| $O(m)$ from $T-L$ | Covered by Section 2 | All |

Write $v\in[0,U]$ for the transverse coordinate at $V$. Divide this interval and the starting label interval into 128 cells each, and the $u$ interval into 48. For a middle point divide the height interval into five cells, using one cell for a rim point.

For an inner label the side cost is at least $Z(M_i-n,U-v)$. For a last-straight outer label use $Z(T-m,v)$. For earlier outer labels use this same expression if $q\le H_0$. Include that low-turn alternative in the minimum for every $V_i$ contact, and for $V_o$ whenever the row requires it. The other outer and middle cases use the turn table below.

For a turn crossing write $\omega,c,d_*$ for its angle, preceding straight length and starting transverse coordinate. At a middle label these are $F,P-a,d$. At an earlier outer label they are
$$
       \min(F,(T-L-m)/R),\qquad (P-m)_+,\qquad 0.
$$
The last straight has length $L$. As in Section 2 of the middle-cylinder calculation, clamping longitudinal motion before or after the selected traversal gives the two product leg bounds. With zero first leg one can include preparatory transverse travel in the turn, starting at 0. The transverse maximum is $q$. For $q_-\le q\le q_+$ use the two lower bounds of that calculation, Section 4, in the form
$$
 \begin{split}
 &Z\big(c+L+\omega\rho(q_+),\max(|d_*-v|,2q_- -d_*-v)\big),\\
 &p\omega-2G_p(q_-)+{\cal L}(c,d_*)+{\cal L}(L,v).
 \end{split}
$$
Here $\rho,G_p,{\cal L}$ are exactly as there. The program uses 256 cells in $q$, and the same grid of 2048 for primitives and leg search. The eight $p/\rho(q_+)$ are $1,.97,.915,.87,.82,.75,.70,.60$. Minimize the larger lower bound over $q$ cells, with the outer ranges restricted as indicated. All starting and ending intervals are covered using least longitudinal lengths, least allowed transverse variation and interval distance in the leg search. When $c$ is rounded down to zero one may use $G_p(0)$ at a starting outer point even if its actual $c$ is positive, since this primitive is 1-Lipschitz.

For the cap leg, a cylindrical contact uses the product bound. For a hemisphere contact with $j\ge H_0$ use the stronger expression
$$
 \min_{0\le s\le w}\left[
       Z(s,H_0-z)+b\arccos\big(
           \cos((j-H_0)/b)\cos((w-s)/b)\big)\right].                  \tag{6}
$$
This follows by the first arrival at the hemispherical equator starting from the new label. A first arrival outside the intervening longitude interval only increases one or both costs relative to clamping to that interval. Subsequent cylinder travel can be projected to the equator. Formula (6) is nondecreasing in $w$ since each of the two summands is nondecreasing in its share of angular travel. Thus we take the least $w$ on each interval. Divide $[0,w]$ into 64 intervals, using the lower endpoint in the norm and the upper endpoint in the spherical term. Use the largest allowed $z$ for the norm, and the better of the two $j$ endpoints for the cosine product. If the $V$ cell includes the join, use both the cylinder and hemisphere tests and take the lesser.

### Projection price and rounding

Use the one-end formula, nine splits, label costs and clock interpolation of the middle-cylinder calculation, Section 4. The point of (3) has fixed normal at fixed $u$. The other endpoint is a wall label or $M(d)$. For the extra height $z$ the full price (2) is convex, being a supremum of affine functions. With both normals horizontal it is even in height difference, so only the largest $z$ is needed. For a middle point take the larger estimate at the two height endpoints on each of the five intervals. Evaluate the two other labels at cell centers, adding their full cell widths since the true price is 2-Lipschitz per arclength variable.

For clock interpolation use $130(\Delta t)^2/8$, with 24 clock intervals augmented by the transitions of the old mark. Indeed the new position has first and second derivatives bounded by $D/2+L$ and $D/3+L$. The old position bounds are $D/2+L$ and $D/3+L+b$, except on turns where the first bound improves to $D/2$ and the second is below $4.74$. The angle derivative bounds are those of the previous calculation. For the displacement vector $D_*$ we have $|D_*|<14.4$, since both first coordinates lie between 0 and $S+b$, second coordinates between $-b$ and $S+b$, and the absolute height difference is below 3. Thus the quantity
$$
     |D_*''|+2|\alpha'||D_*'|+
                   (|\alpha''|+|\alpha'|^2)|D_*|
$$
for the rotating direction of the old mark is below 130. In particular on the inner turn the bounds are $9.1+2(2.02)(D+L)+(2.02+2.02^2)14.4<130$. On all other pieces both angular derivatives are at most one. This proves the interpolation allowance even across changes of maximizing direction, since one transports the directions, separately for each summand of the chosen split.

Run the linked script without arguments. The V8 output is

~~~text
{"tests":[[54605,135631,1143125,2766167,4,55],[562940,637362,1143125,1998281,0,63],[327551,410427,1851875,6666999,0,35],[1224396,1273661,1930625,7499577,0,64]],"packets":2048}
~~~

SHA-256 with one LF is `c7ff4d6914a354e392b4d5b862c4a75c5a31b95a5443e067a6e75b389d744ee4`. In the four rows of the table the first two numbers give the least retained margin and the least before charging for the two label half-widths. The next two are the central $u$ and starting label for a worst cell. These four quantities are rounded down after multiplication by $10^6$. Then come its height and contact cell indices starting at zero. The final count is for turn primitives.

The binary64 estimates in Section 5 of the middle-cylinder calculation apply directly to the price and primitives. All nonzero first straight lengths used for the outer leg search are above $.014$. For the additional spherical cost compute $\arccos x=2\arg(\sqrt{1+x}+i\sqrt{1-x})$, reducing to the same half-angle series through degree 23. Even $10^{-9}$ absolute error on the cosine product plus clipping gives errors below $.000034$ on the two roots, including the checked squared residual. The unperturbed vector length is $\sqrt2$, so $.0002$ suffices on this angle. The remaining compact operations have the same $10^{-4}$ allowance as before. Together with $.0012$ for the turn sums, $.002$ suffices for the margins above. Every row has strictly positive room.

## 4. Where the ideal test can be an equality

We now classify enough of the equality set to remove the smoothing loss. Let $K$ be the union of the low band, entire middle cylinder, both end sectors of (3) with their height reflections, and the following **closed triangles** in the central straight walls. In right upper coordinates they are on either vertical wall $z_{\rm plane}=\pm b$ at
$$
             a\le x\le P,\qquad
          0\le y-h\le H_0\,\frac{P-x}{P-a}.                         \tag{7}
$$
Include their reflections as well. Here $z_{\rm plane}$ refers to the second planar coordinate, distinct from the relative height $z$ of (3).

**Claim.** If an initial ideal path between the prescribed hard labels gives equality in (1) for any clock pair and direction, the whole initial path lies in $K$.

Recall the curve and full-charge alternatives in Section 1 of the middle-cylinder proof. Every full-charge use in the disk tests can be taken with strict inequality. In fact the direct and turn checks have positive margins, as do the crude transfers in Section 3 there. For pairs on the original rim the reduction is Section 4 of [the common central assignment](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md). The strict alternatives there are its direct estimates and the mixed transfer with early outer label. The others use a perimeter route. The new checks above have strict margins and the remaining new cases all use curves. Thus if any strict full charge occurs on an excursion, the concatenation proof is strict, with its positive excess preserved through the first and last end costs. For this purpose all strictly charged excursions have length at least $\pi/2$. In the new table a middle contact costs at least $M_i-a$, a cross-wall contact at least $U/2$, and the same-wall outer contacts in row three cost at least $L$.

Otherwise there is a concatenated curve comparison with a common normal speed bound strictly below one. For the old product comparisons the bound follows from $1/b,1/r<1$, including the possibly singular auxiliary strip. For new labels the same bound holds by translation of a cap path or by the perimeter product. The bound persists through countably many intervals by the length argument in Section 1 of the middle-cylinder proof. If either end angle in (1) is positive and the path has positive length, using this strict speed bound improves the integral strictly. With both angles zero equality requires a unit-speed straight comparison segment parallel to the test direction. In particular no excess time can have been spent. We check where the **original** path can then lie.

* For old rim pairs using a perimeter comparison, the perimeter route must be straight in the target. For two outer labels, if the selected turn reaches $q\ge H_0$, the side lower bound for the longest outer interval is strictly greater than its perimeter length by the first wall check in the common central assignment. Append the two missing rim intervals to use this check. Equivalently, clamp to the selected interval and use its straight extensions to the full turn, preserving the visit to $q$. Portions outside the selected interval can be retained as transverse travel at the cut stations. If the entire selected interval lies on a straight, product projection already forces constant transverse coordinate at equality. With $q\le H_0$ the outer product projection also forces constant transverse coordinate. Two inner labels have the same conclusion by the inner product bound.
* For clarity, the other rim alternatives follow from Section 3 of [the two-end calculation](R940-all-projections-with-both-terminal-normal-costs-on-the-half-diameter-equator.md). A cap transfer costing $Q$ between like walls is strictly longer than their perimeter separation, since either one terminal loss is zero and the other at most $2.30<Q$, or both outer labels are earlier than $1.83$. Between different walls the transfer either has a strict price bound or uses a perimeter route containing the terminal turn and hence a curved subarc. For $O(m)$ to $C(u)$ by the same wall the perimeter route can be straight only when $u=0$ and the cap start is still at $T$. This is the outer-pair case. For $I(n)$ to $C(u)$ by the same wall the longitudinal lower bound plus $Q-u$ must be sharp. The side projection then forces $j=0$ and constant transverse value. For a capsule leg between two rim points equality in the angular cost forces constant height, by unrolling below the hemisphere and the positive vertical travel needed to visit it. This also handles two cap points. Any intervening meridian replacements here or in the preceding item have constant transverse value at equality, so the replaced portions have length zero.
* Between two middle-cut labels, equality in transverse variation forces the initial path onto the cut. From $M(d)$ to either wall the only remaining possibilities are the two product curves of Section 2 of the middle-cylinder proof. To be straight, their height component must have constant derivative. A changing transverse coordinate crossing any part of the round shoulder makes that impossible. Thus either the transverse change is zero or the whole transverse motion stays on the adjacent vertical part. The planar component is now the rim arc at constant rate. Any mark beyond $P$ would include positive turning in this arc. Hence the initial endpoints are in the same planar central wall with the cut point on its adjacent vertical segment. Their product distance equals the ambient chord. Equality forces the initial path itself to be the straight segment in (7).
* For two new labels the translated cap comparison can be straight only on a vertical generator, with the original path on this same generator by equality in chord length. Between (3) and a cap rim point, the product curve is straight only for the same longitude, since (3) is in the interior of the target circular arc. The same argument with the ambient initial chord applies. Between (3) and a wall mark every perimeter product comparison traverses a nonempty curved subarc at the end sector, in either angular direction.

These arguments prove the claim, including the cases of a constant path or of infinitely many excursions.

## 5. Keeping equality paths in a genuine common neighborhood

We describe a fixed open neighborhood of $K$ on which the smooth carriers have identical metrics in suitable material labels. Its existence, together with the claim, is the reason there is no loss in (1).

Use the smoothing in Section 6 of the middle-cylinder proof. Keep the middle product through $|x|\le a+\sigma$ for some small fixed $\sigma>0$. Keep exact vertical translation invariance of the low rim collar, and use a slightly larger angular sector than (3) through the cap join and onto a fixed short spherical arc. At these angles the terminal smoothing of the two side seams stays away by the strict angular gap after (3). The remaining meridian smoothing there can be chosen rotationally symmetric, the same in all end frames. Thus the sector uses true translation. Its product registration agrees exactly with the low rim registration. To see this, let $b'$ be the smoothed horizontal half-width on the vertical portion. The outer parallel length up to the end is $S+b't$, before the fixed seam smoothing. To angle $\alpha$ in the interior of the terminal circle one adds $b'(\alpha-t)$ and the constant change at the smoothed outer seam. Their sum is independent of $t$. The same argument by reflection holds on the other arm.

The closed triangles (7) have a common neighborhood as follows. Those parts with $x\ge a+\sigma/2$ have height below $H$ by a fixed positive amount. Those with $y\ge h+\sigma/2$ stop a fixed positive distance before $x=P$. Away from the central and rim collars the relevant compact set is therefore strictly inside the straight, vertical, unchanged portions of the smoothed surfaces. Use the planar product coordinates there. These agree with the central product and along the low rim. The independent bending controls on the round parts of the central profile can be supported away from the vertical walls and extruded through the full central collar. Their cutoffs do not affect the required planar regions.

The three integral corrections in each disk may all be made outside these enlarged neighborhoods. For the flat bump use, for example, $x=.8$ on the straight wall at height $H-.1$, strictly beyond the triangle in (7), with a sufficiently small support. Use the two tilted section angles over the bend as in Section 6 there. Their independence and the separate area, volume and mean corrections are unchanged. The two added strips have fixed area contributions, since their registrations are exact. The extra area beyond the low band tends to at least
$$
                     4(H-h)(2.39-1.13)=9.735768
$$
from the cylinder alone. The corner roundings may be taken sufficiently small and the angular sectors slightly enlarged within the common region, so the stated width and area bounds hold on the smooth carriers. Their ends can be rounded inside their enlarged angular and spherical buffers, keeping the indicated cylinders. Removing each such protrusion from the adjacent free disk still leaves a disk.

To justify using these common labels with any other interior coordinates, take the low and terminal collars, central product and the planar neighborhoods just described before the final area registration. Along the straight walls the product labels agree with true rim arclength and height. Near a cap, the relative angular coordinate differs from the rotating cap frame by a clock-dependent shift, matched to the low arclength labels. One can work directly on these open sets, with all path lengths independent of how the remaining labels are assigned. Equivalently extend the local motion to global surface labels by a tangential flow. Start with a smooth parametrization of the changing smoothed surfaces, pull the prescribed velocities on the common neighborhoods back to time-dependent tangential velocities there, and multiply by cutoffs supported on slightly larger such neighborhoods. They agree on all overlaps. Integrate on the compact initial surface along the straight clock segment to each clock pair. This gives a smooth labeling with the prescribed local motions on smaller collars by uniqueness, also for independent bending controls in a small parameter ball. The four area registrations can be performed relative to the actual marked set. Even if the final registration relabels part of the unmarked triangles, a test of initial paths between marked points is unaffected. Use the preliminary labels to compare paths inside the common neighborhood.

Finally take a sequence of these smoothings tending to the ideal data, with the central controls and their corrections tending to zero in first jets uniformly on their parameter ranges. First shrink the added **marked** angular and spherical buffers to zero while keeping larger operative neighborhoods of $K$ fixed as above. This allows the marked sector to extend a positive distance into a true spherical region after choosing the smoothing scale still smaller. If there were violations of (1) arbitrarily far down the sequence, there would be bounded-length violating paths since the right side is at least $l-\pi+2$. Extract limits of the endpoints, clock pairs, directions and constant-speed initial paths. The limiting path lies in the initial ideal sphere, and the endpoint positions and normal lines converge to their prescribed data. By lower semicontinuity of length and monotonicity of the allowance the limit must give equality in (1). In particular its entire image lies in $K$.

By uniform convergence, the violating paths must then lie in the common neighborhoods on the initial smooth carriers. These contain a uniform relative neighborhood of $K$ by the fixed collar choices, including at the planar corners. More explicitly, in the initial graph charts any sequence of points outside the operative neighborhoods has no limit in $K$. The paths can now be transported with no length change and with normal angular speed below one per unit arclength by the strict rolling bound. Integration proves (1) on each path, a contradiction. The same reasoning handles coalescing endpoints and paths whose lengths tend to zero.

Thus a sufficiently advanced **single** smooth choice has the claimed zero-loss test, an angular margin for the stated widths and a positive open portion beyond each end shoulder. Only this existence and the hard metric are established by the shrinking comparison. There is no assertion of diminishing metric error on the four free disks as the smoothing varies.
