# An exact middle cylinder and all spatial end-normal inequalities on four free disks

**Proved.** Shorten the terminal angle excursion of the [sphere with a common central assignment](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md). On the resulting physical carriers one can include the **actual full central cylinder** of width $.48$, in addition to the moving equator of width $.10$, in the set with a common metric. This cuts the two free disks into four. All points on both strips now use their actual images and normal lines, including all the high labels. There is a two-end projection inequality on every initial path between them, for every direction in space. It holds exactly in the limiting test and to any specified additive accuracy on smooth carriers.

These are smooth embedded spheres with two independently moving arms and
$$
 D_0<9.990,\qquad \inf\operatorname{reach}>1,\qquad
            \delta_{\rm mat}>3.384,\qquad\delta_{\rm E}>1.397 .
$$
In particular both displacements exceed $.3387D_0$ and $.1398D_0$, respectively, in the same last pose. They allow independent nonrigid motion in the central strip as well. The area form, volume and integrated mean curvature can all be fixed. The common metric still has to be extended over the four free disks.

## 1. Marks and projection prices

Keep the dimensions of the linked sphere except for the lower clock limit $G$. In the notation of [the changing-turn arm](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) use
$$
 B=2.005,\ b=1.002,\ F=2.01,\ G=1.26,\ L=2.946,\ P=1.444,\
 H=1.9817,\ h=.05,\ a=.24 .
$$
Use $(x,z,y)$ with height $y$. Each clock decreases independently from $F$ to $G$. The right planar axis starts with a straight $P$, turns by $t$ at radius $D/t$ where $D=BF$, then goes straight for $L$. Reflect for the other arm. Thicken by the height segment of half-length $H$ and the ball of radius $b$. Write
$$
 S=P+D+L,\ R=B+b,\ r=B-b,\ T=S+bF,\ M_i=S-bF,\ Q=\pi b,\
 H_0=H-h,\ U=2H_0+Q .
$$
The old initial diameter and rolling calculations on the larger angle square apply. The first coordinate $P+D\sin(t)/t+L\cos t$ of the axis endpoint changes from $(2.0060118,2.0060119)$ to $(5.3901521,5.3901524)$. The pair of marks with fixed world radial angle $\pi$ proves the material estimate even allowing reflection. Half the final diameter gain is at least $5.3901521+b-9.990/2>1.397$.

Mark the height band $|y|\le h$ by the right and left perimeter arclengths at fixed height. Mark also the entire **central product cylinder** $|x|\le a$ by product coordinates, stationary for the ideal calculation. On the right upper disk there are four boundary pieces.

* $O(m)$ follows the outer rim from $a$ to $T$ in outer arclength measured from $x=0$.
* $C(u)$ runs along the initial terminal cap, $0\le u\le Q$.
* $I(n)$ has inner arclength $a\le n\le M_i$ measured from the middle.
* $M(d)$ lies on the cut $x=a$ at transverse arclength $0\le d\le U$ measured from the outer rim at height $h$.

For the first three marks the common perimeter labels are $m,T+u,2S+Q-n$ in (2)–(3) of the changing-turn arm. Throughout this test subtract $h$ from the height. Set $\theta(d)=\min(\pi,(d-H_0)_+/b)$. The fourth piece has position and normal
$$
 M(d)=(a,-b\cos\theta,\min(d,H_0,U-d)+b\sin\theta),
 \qquad N_M=(0,-\cos\theta,\sin\theta).
$$
This meridian extends through both corners in a full hard neighborhood.

For any initial path of length $l$ with endpoints in the marked set, write $X_1,X_2$ and $N_1,N_2$ for the target positions and unit normals. Put $\phi_i=\arcsin|e\cdot N_i|$ for a unit direction $e$. We prove
$$
 |e\cdot(X_2-X_1)|\le
     \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds .          \tag{1}
$$
Two sufficient comparisons will be used. First, a curve traversed at speed at most one with a perpendicular unit normal line moving at angular speed at most one, joining the assigned data in time $l$, implies (1) by integration. This applies to entire hard portions. Second, with $\lambda(u)=u-\sin u$, the stronger inequality
$$
 {\cal P}(X_2-X_1,N_1,N_2):=
 \sup_e\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}\le l       \tag{2}
$$
also suffices, including when the charged ends would overlap.

Decompose into hard travel and excursions through individual free disks. Each excursion will use one of these two comparisons, with length at least $\pi/2$ whenever only (2) is supplied. This proves (1) for the whole path. In fact the first comparisons concatenate, since their endpoint line data agree. Countably many replacements still give unit Lipschitz bounds on the curve and its normal line by summation on the intervals and the same speed bound on the retained hard set. More explicitly one can first replace a finite subcollection and bound lengths on the unprocessed tail using bounded smooth or piecewise smooth extensions of the hard maps and lines in the initial charts. The tail lengths tend to zero. When a comparison of type (2) intervenes, apply the two full charges at that excursion, or at the first and last such excursions if different. A preceding length $s$ of curve comparisons pays at least $\lambda(\phi_1)-\lambda((\phi_1-s)_+)$ and leaves angle at least $(\phi_1-s)_+$. The same applies at the other end. Ordinary chord bounds suffice in between.

For two rim endpoints the proof of Section 4 of the common central assignment already gives these alternatives for an upper-disk path on the same arm. In particular all paths shorter than $\pi$ there pay a perimeter route. Between two cut points the $d$ difference is paid by transverse variation on the side. A trip to the far meridian and back costs at least $2(M_i-a)>U$. Thus the cut meridian itself works. Only cut to rim paths remain.

## 2. Two curve comparisons on the side

The initial side has two product straights of lengths $P-a,L$ separated by a turn with metric
$$
       (\mathrm d d)^2+\rho(d)^2\,d\alpha^2,\qquad \rho(d)=B+b\cos\theta(d),
       \qquad 0\le\alpha\le F .
$$
Use $Z(l,v)=\sqrt{l^2+v^2}$. For routes up to a prescribed longitudinal station one can clamp all other portions to the endpoint stations, retaining transverse travel. On the selected turn let $q$ be the maximum transverse value. One may take the portion from the last visit to the start of the turn before first reaching the desired turn endpoint, and clamp any omitted longitudinal backtracking to transverse travel at the ends. For a destination on the final straight, take the first full traversal in this sense. To interpret this reduction precisely, the part preceding that traversal pays at least the product norm on the first straight from the cut to its actual start, by clipping the longitudinal coordinate at the start of the turn. The part after the traversal pays the corresponding product norm on the final straight, or the transverse difference for a partial turn. We retain the endpoint transverse variable of the traversal in either case. In particular a partial turn ending at an outer mark may have a transverse return at the terminal station.

A route to $I(n)$ pays $Z(n-a,U-d)$, by projection onto the inner length coordinate and transverse arclength. Follow a straight parameter segment from $(n,0)$ to $(a,U-d)$, mapping it by the sum of the target inner arc and the displacement from $I(a)$ along the cut meridian towards the outside. During the initial part, the meridian motion is purely vertical. During the last part, the planar arc is straight along the first coordinate. These two ranges cover the segment if $n\le P$ or
$$
                   (n-P)(U-d-H_0)\le (P-a)H_0 .                      \tag{3}
$$
The planar and meridian velocities are then perpendicular throughout. On the initial part use the planar normal, and on the last part use the meridian normal. Their lines agree during the transition, and their angular speeds are at most one. This proves the curve comparison. In the complementary case the length exceeds $H_0>\pi/2$ and the first direct test below gives (2).

A route to $O(m)$ pays $Z(m-a,d)$ when $m\le P$ or $q\le H_0$. The same product price works for the continuation by a terminal cylindrical length $u$, with $m=T+u$, when that continued product lower bound is available. The entire corresponding target rim arc $C_*(w)$ from $x=a$ has planar curvature $0\le k\le1/b$ with the left normal $N$ pointing initially in the positive second coordinate. Indeed a cap label can migrate onto the inner straight only by $b(F-G)<L$. With $E_y$ the unit height vector set
$$
 \begin{split}
  A(w,j)&=C_*(w)+b(1-\cos\theta(j))N(w)
            +(\min(j,H_0,U-j)+b\sin\theta(j))E_y ,\\
  \nu(w,j)&=\cos\theta(j)N(w)-\sin\theta(j)E_y .
 \end{split}
$$
Travel on the segment $(m-a,0)$ to $(0,d)$. The two derivatives of $A$ are orthogonal of lengths $|1-kb(1-\cos\theta)|\le1$ and 1, both perpendicular to $\nu$. Those of $\nu$ are orthogonal of lengths at most one. The endpoint positions and lines are the true data. This works even at a rank drop of the auxiliary map.

## 3. The terminal alternatives

Use the cap reductions of Section 3 of the changing-turn arm. Its two half meridians are $V_o(j),V_i(j)$ at transverse values $j,U-j$, with $0\le j\le U/2$. All cap contact can be put into one terminal leg or one excursion. Between opposite half meridians either the side meridian route is paid, or the cap excursion costs at least $Q$. For a last leg to $C(u)$ the angular length from the chosen half is $w=u$ or $Q-u$. For $j\le H_0$ the cap cost is at least $Z(w,j)$ by unrolling the cylinder, since each round-top excursion between equator points pays their angular separation. For $j\ge H_0$ it is at least
$$
                     \max\{j,\min(Z(H_0,w),U/2)\}.                  \tag{4}
$$
The first term is the radial lower bound. For the second use the first contact with the hemispherical equator starting at $C(u)$. If the remaining angular separation is at most $\pi/2$ radians the sphere pays at least that separation times $b$, by the spherical cosine formula with one endpoint on the equator. The triangle inequality on the unrolled cylinder gives $Z(H_0,w)$. Otherwise the sphere pays at least $Q/2$ in addition to the cylinder height $H_0$. Any intervening cylindrical excursions can be projected onto the equator.

For use on the side up to either half meridian we have the improved lower bound
$$
       M_i-a+J(d),\qquad J(d)=\max(0,\min(.82,.58(4-d)-.23)).         \tag{5}
$$
The base is the inner length projection. If $q\le4$, $(\rho(4)-r)F>1.05$ pays the supplement. Otherwise up to the first visit to transverse value 4 on the turn use the covector with angular coefficient $r$ and transverse coefficient $.58$. It has norm below one since $\rho(4)>1.53$. After that retain just the angular coefficient. On the preceding straight use the unit covector with transverse coefficient $.58$ and positive longitudinal coefficient. The longitudinal loss $(P-a)(1-\sqrt{1-.58^2})<.23$ gives (5). This reasoning permits any amount of transverse backtracking on the straight.

**Opposite-edge transfer.** For $I(n)$ the base $M_i-a+Q$ already suffices. Here is a uniform check. From $I(a)$ the terminal inner arc up to initial label $M_i$ includes the full new bend since $L>b(F-G)$. Its chord length is at most
$$
        M_i-a-r(G-2\sin(G/2))<6.085
$$
by replacing that bend by its chord. The same bound holds at every earlier label, using the same replacement if the bend is finished, and the length bound $P-a+D-bG<4$ otherwise. The second coordinate gain is nonnegative and at most $M_i-P-r(\pi/2-1)<4.390$. To see this use the angle bound $s/r$ over the first $r\pi/2$ units after $P$, then unit speed. If the path ends earlier its length after $P$ suffices. The cut displacement from $I(a)$ has squared norm at most $3b^2+(H_0+b)^2$, since $|M(d)-(a,0,0)|\le H_0+b$. Hence the total price is below
$$
 \sqrt{6.085^2+4b(4.390)+3b^2+(H_0+b)^2}+\pi-2<9.282<M_i-a+Q .
$$

For $O(m)$ with $m<1.83$, the same base suffices by the crude bound $1.83-a+2b+H_0+b+\pi-2$. If the half meridian on the $O$ side is $V_i$, the extra cost is at least $U/2$ by transverse variation. The price of any outer mark or cap mark is at most
$$
      Z(S-a+2b,H_0+b)+\pi-2<11.75 .                                 \tag{6}
$$
In fact its horizontal position is within $b$ of a planar axis point at longitudinal distance at most $S-a$ from $(a,0)$. The remaining case is $m\ge1.83$ with $V_o$ on the $O$ side. That side leg costs at least $T-m$ by Section 4 of the common central assignment. The second direct test verifies
$$
 \sup_e\{e\cdot(O(T)-M(d))+\lambda(\phi_M)\}+\pi/2-1
                     \le M_i-a+Q+J(d).
$$
Here and below rim symbols in prices denote their target positions. Thus $T-m$ handles the chord adjustment along the target perimeter, with the full possible normal penalty already included.

**Final cap leg.** Through $V_i(j)$ on the cylinder, combine $Z(w,j)$ with the inner product projection by the triangle inequality to obtain $Z(M_i-a+Q-u,U-d)$. Above the cylinder use (4) and (5). These are direct tests three and four. Through $V_o(j)$ on the cylinder, the last straight and the leg costing $Z(u,j)$ similarly combine into a straight of length $L+u$ ending at transverse value 0. Through $V_o(j)$ above the cylinder, spend $j-H_0$ of (4) to continue the last straight endpoint to transverse value $H_0$, retaining a separate lower bound $H_0$. If $q\le H_0$ this pays at least $T-a+H_0>12.12$ and (6) suffices. The remaining cases with $q\ge H_0$ are handled next.

## 4. Full directional checks on the turn and the clock

The [verification program](../scripts/r940_price_every_projection_between_the_full_central_cylinder_and_the_moving_equator.js) proves all the numerical comparisons used here. In addition to the four direct tests, its three box tests have the parameters below. The straight from the cut always has length $P-a$. The other straight has length $f$, end transverse value $z_*$, and an extra $z_*$ is added to the length lower bound. All rows here require $q\ge H_0$.

| Test | Rim label | Turn angle $\omega$ | $f$ | $z_*$ |
|---|---|---:|---:|---:|
| 0 | $P\le m\le P+RF$ | $(m-P)/R$ | $0$ | $0$ |
| 1 | $P+RF\le m\le T+Q$ | $F$ | $m-P-RF$ | $0$ |
| 2 | $T+u$, $0\le u\le Q$ | $F$ | $L$ | $H_0$ |

For the first row take the final transverse return at the chosen turn station as part of the turn. Its terminal transverse value is zero, so it does not raise $q$. The full price (2) is required in every row. These paths cost at least $H_0$.

For the length test use $n=2048$, grid step $\Delta=U/n$, and intervals $q_-\le q\le q_+$ with grid endpoints. A first lower bound, before adding $z_*$, is
$$
 Z\left(P-a+f+\omega\rho(q_+),
         \max(|d-z_*|,2q_- -d-z_*)\right).
$$
For a second take $0\le p\le\rho(q_+)$ and
$$
      G_p(s)=\int_s^{q_+}\sqrt{1-p^2/\rho(v)^2}\,dv .
$$
Use angular coefficient $p$ and the indicated transverse coefficient up to $q$, with its negative back from $q$. Thus a lower bound is
$$
 p\omega-2G_p(q_-)+{\cal L}(P-a,d)+{\cal L}(f,z_*),\qquad
 {\cal L}(c,y)=\min_{0\le s\le q_+}\{Z(c,s-y)+G_p(s)\}.
$$
For $f=z_*=0$ the corresponding term is exactly $G_p(0)$. In this formula lower rectangular sums at the right ends may replace the primitive **throughout**, since the same smaller transverse coefficient was admissible everywhere and the two integrals actually used have upper end $q$. The weights are nonincreasing, giving a convex primitive. For grid search enlarge each endpoint interval to grid endpoints, take the distance to that interval inside the norm, and subtract one $\Delta$ since the sum is 2-Lipschitz. This is the convex leg search of the changing-turn calculation. The reported boxes use the smallest $f,\omega$ and the least allowed transverse variation in each box.

### Computing a spatial price

For one end normal $N$, let $V=|D_*\times N|$, $A_*=|D_*\cdot N|$ for a displacement $D_*$. The optimal one-end price $P_1(D_*,N)$ is the maximum on $0\le u\le\pi/2$ of
$$
                V\cos u+(A_*-1)\sin u+u .
$$
The endpoint at $\pi/2$ contributes $A_*+\pi/2-1$. At zero the derivative is $A_*\ge0$. Any other maximizing candidate has
$$
 z=\sqrt{V^2+A_*(A_*-2)},\qquad
      (\cos u,\sin u)=\frac{(1-A_*+Vz,V-(1-A_*)z)}{1+z^2},
 \qquad P_{\rm cand}=z+u .
$$
These follow by setting the derivative to zero and using the nonpositive second derivative. A negative radicand, or $V<1,A_*>1$, leaves just the endpoint. The program allows extra candidates near these tests. The angle is computed from the two components by reducing to an arctangent of a number in $[0,1]$, then by half angle and the alternating series.

For the displacement from $M$ to the rim, (2) is bounded above by
$$
          P_1(f_*D_*,N_{\rm rim})+
                      P_1((1-f_*)D_*,N_M)
$$
for every split $0\le f_*\le1$. The code takes nine choices. For the transfer use the separate bound in Section 3. To cover the clock, insert every possible piece change into 24 equal subintervals. On each interval, for each split, take the larger of the two endpoint answers for that **same split**, then minimize over the splits. Add $64((F-G)/24)^2/8$. Here is a verification of the interpolation margin.

Rotate the optimizing direction of the first summand with the rim normal, and hold that of the second fixed. The angular penalties are then constant. For planar tangent angle $\alpha$ and displacement $D_*$ the second-derivative cost is bounded by
$$
        |D_*''|+2|\alpha'||D_*'|+
                           (|\alpha''|+|\alpha'|^2)|D_*|.
$$
On straights and the terminal cap $|\alpha'|\le1,\alpha''=0$, $|D_*'|\le D/2+L$ and $|D_*''|\le D/3+L+b$ by the axis integral and cancellation of the moving parallel endpoint. On the turn the angle at parallel distance $s$ after $P$ is $\alpha=st/(D\pm bt)$. Hence $|\alpha'|,|\alpha''|<2.02$ on either parallel, and on the outer both are at most 1. Integrating the tangent derivatives gives $|D_*'|\le D/2$ and
$$
           |D_*''|\le 2.02D/3+Db/(D-bF)<4.74 .
$$
On an inner turn $|D_*|\le Z(P-a+D-bG+2b,H_0+b)<6.67$. On the remaining pieces (6) gives the required displacement bound or the sum of the corresponding lengths does. Thus 64 suffices in every case. At seams the normal line is continuous, including the change by $\pi$ in the angle representative. The maximum of functions with second derivative at least $-64$ has the same upper interpolation estimate, by adding $32t^2$ before interpolation.

Finally the price changes by at most twice the label change in either argument. The positions and the angular distances of the lines have speed at most one and $0\le\lambda'\le1$. The direct costs are also 1-Lipschitz in each label. This explains the expansion by three half-widths per variable in the direct tests and by two for box prices, where the length was already rounded down.

## 5. Reproduction and arithmetic

Run the linked program with no arguments. The V8 result is

~~~text
{"checks":[[4639,2014,72266,17],[85,11620,104266,7],[3513,2012,115393,15],[855,3159,321045,11]],"tests":[[104681,90727,13141,3000],[139049,121666,7337,3000],[1977,1728,409,3373]],"profiles":1098,"packets":2235}
~~~

The SHA-256 of this line with one LF is `7b01eca43d004d7b4c02fbed3e5f7220fc1f4ce8876ead9141efd08236e003e3`. The four direct rows give visits, minimum retained margin and minimum center margin on retained cells times $10^6$ rounded down, and depth. Box rows give visits, retained leaves, centers requiring clock evaluations, and minimum margin times $10^6$ rounded down. The last two counts refer to stored longitudinal profiles and primitive computations.

Here are error allowances for binary64. As in Section 6 of the changing-turn calculation, the trigonometric polynomials through degrees 36 and 37 for arguments through $5.17$ with absolute term sum below 176 have error below $10^{-10}$ including argument formation. All geometric divisors $D/t\pm b$ exceed 1. At a label seam the positions and lines agree. Thus a last-bit branch change is harmless, and the components in the one-end price have errors below $10^{-6}$, including the checked root residual $2.1\cdot10^{-14}(1+x)$ for a radicand $x$. The price is 1-Lipschitz in its two components in the Euclidean norm.

For the formula for the candidate price, now treat these rounded components as exact. The discriminant error is under $10^{-12}$, and an admissible critical point is never skipped by the guards. With the checked root error the error in $z$ at a true candidate is under $3\cdot10^{-6}$. The angle of the listed unnormalized pair depends on $z$ by rotating the vector $(1-A_*,V)$ through $-\arctan z$. Thus this root uncertainty costs at most the same amount in angle. Projection back onto the positive quadrant before taking the angle cannot worsen the angular error at a true candidate. The vector length at a candidate is at least 1, and the half-angle series uses argument at most $\sqrt2-1$, so the series through degree 23 costs under $10^{-9}$ after multiplying by two. These bounds allow $10^{-4}$ on the price test including label and box arithmetic. The regular clock knots and the inserted transition knots are accurate to $10^{-12}$, negligible here by the clock speed bounds.

For the turn sums, squared slope uncertainty below $10^{-9}$ gives slope uncertainty below $3.3\cdot10^{-5}$, preserved by the monotone maximum. The four primitive quantities over lengths at most $U$ cost less than $.00093$ together. For the convex surrogate with these frozen weights, sum error is below $10^{-11}$. Each searched leg norm has positive length parameter at least $(L+Q)/2048$ or $P-a$ or $L$. Thus each cost has error below $4\cdot10^{-10}$ by the checked residual. The immediate neighbor tests give possible improvement below $3\cdot10^{-9}$, so the missed minimum is at most $2048$ times this by convexity. Even $.0012$ for the lower bounds leaves room within the box threshold $.003$. The direct thresholds $.002$ also remain positive. This completes (1).

## 6. Genuine smooth carriers

Apply Section 7 of the changing-turn construction with the present curvatures as in the common central assignment. The ideal principal curvature magnitudes are below $.9981$, so one can keep the smoothed bounds below $.999$ with the original strict global margin. Keep a straight central neighborhood through $|x|\le a$ and a fixed extra width. Mark its smoothed cross section by arclength. Along the equator register by true perimeter arclength from the central outer point. The perimeter length of **each** half is constant since its two parallel changes cancel and its terminal smoothing occurs in a rigid frame. The inner and outer central labels thus agree with the product registration, through open collars. Each upper and lower unmarked disk area is constant separately. Indeed the transverse offset term in its side area integrates to zero by reflection of the upper or lower section in the axis, the two rim portions have a constant length sum, and the removed central product and terminal pieces have fixed areas. The same symmetry argument as there gives constant total volume and integrated mean curvature.

Here is an optional additional exact motion on the central cylinder. Take a short open curved portion of its upper profile away from the vertical rims and away from the smoothing regions. Use a smooth tangent angle change of compact support with three coefficients on disjoint subarcs. Its two endpoint displacement equations have rank two, since narrow positive bumps centered at two nonparallel normals give independent derivatives of the tangent integral. Keep the third coefficient as a free small function of the clocks and solve for the first two by the implicit function theorem. Unit speed is automatic. The changed arc rejoins with the same entire germs, and its curvature varies when the free coefficient changes. Extrude over the full central strip and a buffer, then cut the change back to zero inside the longer central straight. This gives one true product metric for all clocks, including both overlaps. The lower arc can be varied independently in the same way. In particular the bridge can bend while the arms move.

The cutoffs are arbitrarily small in two derivatives. To retain the three integral properties place three normal variations in each free disk as in Section 7 there, using an unchanged planar portion above or below the band on the straight beyond the central cutoff, and two opposite profile offsets on the bend. The derivative columns are narrow positive averages of $(1,2H_{\rm mean},K)$, up to fixed signs and nonzero factors. Their limiting values are uniformly independent since one point has both curvatures zero and the other two have equal nonzero transverse curvature and opposite signs of longitudinal curvature. Assign each disk its area change and any smooth allocation of the two other total changes among the disks. The uniform implicit function theorem corrects them with arbitrarily small smooth changes, preserving strict reach. The area form can then be registered separately relative to the hard collars. The four complementary disks may be trimmed inside these collars to use smooth boundaries at their corners, since all density differences have support away from the collars. Absolute distances and the marked data are unchanged by this registration.

For any desired positive additive loss in (1), first take the smoothing sufficiently close, then the independent control neighborhoods sufficiently small. Otherwise limiting marked points, directions, clocks and bounded-speed paths of a sequence of violations give a violation on the ideal input by lower semicontinuity of length and monotonicity of the allowance. The ordinary chord inequality holds with arbitrarily small **relative** loss by the same compactness away from coincident marks and the common metric on larger collars near coincident marks. This last argument uses the genuine extra widths at both central and rim boundaries. These tests use the full initial body as the source of lengths. They leave open the extension of the common metric and the required refinement on the four remaining disks.
