# Simultaneous prices at all junctions in both central rectangles of a half-diameter sphere

**Proved.** There are changed smooth closed carriers with a common equatorial band of width $.10$, two independent arm clocks and
$$
       D_0<9.990,\qquad \inf\operatorname{reach}>1,\qquad
             \delta_{\rm mat}>5.001,\qquad\delta_{\rm E}>3.014 .
$$
In particular the two latter figures exceed $.5006D_0$ and $.3017D_0$ in the same last pose. The [three-path obstruction](R940-three-initial-paths-exclude-the-half-diameter-input-even-after-every-pair-pays-both-normal-costs.md) used an unmarked central junction to defeat the previous input even though all pairs passed the end-normal tests. Here a single assignment to **every point** of two central rectangles, of total area greater than $40.49$ in the limiting comparison, works for every projection of every path between the indicated labels. This includes arbitrarily many junctions, all spatial directions, and band labels of different heights.

The assignments to the free rectangles are auxiliary comparison values. They do not prescribe the corresponding images of the carrier. There is no claim that this map is immersive or that it has a normal field on those rectangles. The global common metric on the two disks is still needed.

## 1. Dimensions and statement

Use the [changing-turn geometry](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md) and the notation of the [all-direction calculation](R940-all-projections-with-both-terminal-normal-costs-on-the-half-diameter-equator.md), with
$$
 B=2.005,\quad b=1.002,\quad F=2.01,\quad G=.8325,\quad
 P=1.444,\quad L=2.946,\quad H=1.9817,\quad h=.05.
$$
Thus $D=BF$, $S=P+D+L$, $R=B+b$, $r=B-b$, $T=S+bF$, $M_i=S-bF$, $Q=\pi b$, $W=2H+Q$, $U=W-2h$. We have $T=10.43407$, $M_i=6.40603$, $U\in(7.01127,7.01128)$. For $t\in[G,F]$ the right endpoint of the planar axis is
$$
                E(t)=(P+D\sin t/t+L\cos t,D(1-\cos t)/t+L\sin t).
$$
At $F$ it lies in $(2.0060118,2.0060119)\times(5.5239605,5.5239607)$, at $G$ in $(7.0071518,7.0071520)\times(3.7617444,3.7617447)$. The left arm may have its own angle through the whole interval. The planar radius argument there applies through $2.004$, using $B,E_1(F)>2.004$. The ideal spatial tube therefore has the strict margin at $1.001$ since $b+1.001<2.004$, $b>1.001$. The initial hull estimate is
$$
 D_0\le\sqrt{4H^2+\max(2(P+B),2E_1(F),B+|E(F)+(P,-B)|)^2}+2b
      <9.98998.
$$
The same material witnesses with radial angle $\pi$ give displacement at least $E_1(G)-E_1(F)>5.00113$, and the final diameter is at least $2(E_1(G)+b)>16.0183$. This proves the strict displacement claims with room to smooth.

We state the comparison first on the ideal input. The marked set is the entire band of heights in $[-h,h]$, with the actual target positions and normal lines given by perimeter arclength registration. In the upper disk take the **full** central product rectangle
$$
               -P\le x\le P,\qquad h\le v\le W-h.
$$
Here $x$ is the first axis coordinate, $v$ the upper transverse arclength from the outer equatorial mark. In the lower disk take its height reflection. Write
$$
 \Phi(d)=
 \begin{cases}
 1-\cos d,&0\le d\le\pi/2,\\
 d-\pi/2+1,&d\ge\pi/2.
 \end{cases}
$$
Assign to both rectangles the comparison positions
$$
  Y(x,v)=(x,z(v),\pm h),\qquad
  z(v)=\min\{-b+\Phi(v-h),\ b+\Phi(W-h-v),\ 2.7\}.                    \tag{1}
$$
The sign agrees with the disk. These values agree with the markings at both rims. Use $Y$ also to denote the true target position at a marked label. Every rectangle interior point is permitted as an unmarked junction.

For **any** initial path of length $l$ between two such labels and any unit $e\in\mathbb R^3$, set $\phi_i=\arcsin|e\cdot N_i|$ at a marked endpoint and $\phi_i=0$ at an unmarked one. Then
$$
 |e\cdot(Y_2-Y_1)|
       \le\int_0^l\cos\left(\max(0,\phi_1-s,\phi_2-l+s)\right)\,ds.    \tag{2}
$$
When $l\ge\phi_1+\phi_2$ this requires the two full end costs $\lambda(\phi_i)=\phi_i-\sin\phi_i$ in addition to the projection. With a single marked endpoint it is precisely the one-end inequality of the three-path obstruction, including its short-path portion. With both unmarked it is the chord test. Apply (2) edge by edge to use the same assignment on any network with these endpoints and junctions.

## 2. The product comparison towards the central rectangle

First consider the upper disk and marked labels on its height-$h$ rim. We suppress the common height. It suffices to prove (2) in planar directions since normalizing a nonzero planar projection of $e$ increases both the tested component and the marked angles.

The terminal and side path reductions in Section 1 of the all-direction calculation apply unchanged, now with $H-h>\pi b/2$ and $2(M_i-P)>U$. In particular an excursion beyond either cut $x=\pm P$ returning to that cut can be replaced by travel on its meridian. This follows from the transverse lower bound unless the path reaches the terminal meridian $V$, in which case the cost is at least $2(M_i-P)$. Hence two unmarked endpoints in the central rectangle satisfy (2) by the unit Lipschitz constant of (1).

Consider a path to the right arm from $(x,v)$ with $|x|\le P$. On the side the mark is $O(m)$ on the outer wall or $I(n)$ on the inner wall, with longitudinal lengths $m,n$ measured outwards from the middle on their respective parallels. The cap mark $C(u)$ has perimeter label $T+u$, $0\le u\le Q$, as in the earlier calculation. Consider first a wall endpoint and put $a=m-x$ or $n-x$ when the label is beyond the rectangle. For a label in the rectangle use the absolute longitudinal difference. Write $d=v-h$ on the outer side or $d=W-h-v$ on the inner side. The starting height in the horizontal plane is $z_*= -b$ or $b$ at the corresponding rim. Set $\delta=z(v)-z_*$ and $Z(c,d)=\sqrt{c^2+d^2}$.

We claim that the product lower bound $Z(a,d)$, whenever available on an initial path, suffices for (2). The target rim arc of length $a$ starts at $(x,z_*)$. In the central rectangle it is straight. Beyond it the tangent angle is increasing weakly from zero, with speed at most one and total at most $F$. This includes an outer label that has moved onto the cap.

For $0\le\delta\le2$, put $d_0\ge0$ such that $\Phi(d_0)=\delta$. We have $d_0\le d$. Use the following auxiliary strip in space along that planar rim arc $C(w)$, $0\le w\le a$. Write $N$ for its planar transverse unit vector, pointing initially up in the plane, and $V$ for the unit height direction. Then $N'=-kC'$ with $0\le k\le1$, also for a backwards central straight when $k=0$. On $0\le j\le d_0$ use
$$
   Z_*(w,j)= C(w)+\Phi(j)N(w)+\sin(\min(j,\pi/2))V,\qquad
   \nu=\cos(\min(j,\pi/2))N(w)-\sin(\min(j,\pi/2))V .
$$
The two partial derivatives of $Z_*$ are orthogonal and have lengths $|1-k\Phi(j)|\le1$ and 1. The unit vector $\nu$ is perpendicular to both, and its own derivatives are orthogonal with lengths at most one. These facts hold piecewise and the fields are continuous. Along the straight parameter segment from $(a,0)$ to $(0,d_0)$ both speeds are at most one in parameter arclength. Integration of the projected speed using the rotation bound on $\nu$ proves (2), since the projected endpoint at $w=0$ is precisely $(x,z(v))$. This proof allows the differential of $Z_*$ to drop rank. The same construction with $d_0=0$ suffices if $\delta=0$.

If $\delta<0$ the endpoint is inner, $\sigma=-\delta\le2b$ and $d\ge U-2b-.571+\sigma>4.436+\sigma$. For $a\le M_i+P$ this gives $Z(a,d)\ge a+\sigma$. For $a\ge\pi/2$ the rim arc already pays the full one-end cost, and the shift costs at most $\sigma$. For $a<\pi/2$ simply use $a+\sigma+.571<4.436$.

If $\delta>2$ the endpoint is outer and $d\ge\delta+\pi/2-1$. For $a<\pi/2$ the auxiliary strip proof still works, since the only nonzero curvatures on such a short outer arc are at most $1/R$ and $\delta\le3.702<2R$. For $a\ge\pi/2$ use the product argument of Section 4 of the all-direction calculation. In detail let $\eta$ be the smaller angle of the tested line to the first axis. In the forward direction with negative second component the projected rim displacement plus the end cost is at most
$$
 a\cos\eta+\pi/2-\sin\eta-(\pi/2-\eta)\cos\eta.
$$
This follows by charging the extra projection deficit through the first $\min(\alpha,\pi/2-\eta)$ radians of turning up to the endpoint angle $\alpha$, as there. The term after $a\cos\eta$ is at most $(\pi/2-1)\sin\eta$. Adding $\delta\sin\eta$ gives at most $Z(a,d)$. With both components negative the unshifted projection is nonpositive, so the same bound follows since $a\cos\eta+\pi/2-\sin\eta-(\pi/2-\eta)\cos\eta\ge\pi/2-1$. With nonnegative second component the shift helps. This completes the product claim.

This product lower bound holds on the side for every inner mark, by projecting onto the initial inner longitudinal coordinate and $v$. For outer marks it holds on a central straight or when the transverse maximum on the selected initial turn portion is at most $H$, by projecting onto the outer longitudinal coordinate there. The intervening straights contribute their own longitudinal lengths. Excursions outside the selected portion can be clamped to the end stations, using only transverse variation there.

## 3. From the bend foot to the outer marks

For all other routes we can first work from the particular cut $x=P$. The travel between an interior central label and this cut pays the chord of (1). We will obtain the **full** one-end price for the rest of each such route, so this splitting is valid.

Use the initial turn profile $\rho(v)=B+b\cos(\min(\pi,\max(0,(v-H)/b)))$. Write $d=v-h$ at the cut and suppose $m\ge P$. Consider an outer side route whose selected turn has transverse maximum $q\ge H$. Its length is at least $H-h>\pi/2$. The target is therefore the supremum of the projection plus the single $\lambda$ term, measured from $(P,z(v))$.

### Short remaining argument at the start of the bend

Write $w=m-P$ and first take $0\le w\le1$. The target displacement in coordinates based at the cut is
$$
             (J\sin\alpha,\ J(1-\cos\alpha)-\delta),\qquad
   J=D/t+b,\quad\alpha=w/J,\quad \delta=z(v)+b .
$$
For $d<\pi/2$ the length is at least $2(H-h)-d>2.29$. This dominates the chord plus $.571$, since $\delta\le1$, the unshifted chord has length at most one and its second coordinate is nonnegative.

For $d\ge\pi/2$ we have $\delta\ge1$. In the frame of the final normal line and tangent the absolute components of the displacement are
$$
       A=\delta+(J-\delta)(1-\cos\alpha)\ge1,\qquad
       V=|(J-\delta)\sin\alpha|\le1.
$$
Indeed $J\ge R$ and $0\le\delta<2R$. At angle $\phi$ from the tangent the cost is at most $V\cos\phi+(A-1)\sin\phi+\phi$, increasing on $[0,\pi/2]$. The resulting bound is
$$
           A+\pi/2-1\le\delta+\pi/2-1+\frac{w^2}{8\delta},            \tag{3}
$$
since $(J-\delta)_+/(2J^2)\le1/(8\delta)$. For $d\ge4.31$ this is at most $4.307<d$ using $\delta\le3.702$ and monotonicity in $\delta$.

For the remaining interval $\pi/2\le d\le4.31$ we have $\delta=\min(d-\pi/2+1,3.702)$. A path clamped to the partial turn pays
$$
   p w/R+\int_h^{h+d}\sqrt{1-p^2/\rho(v')^2}\,dv',\qquad p=.45w .
$$
This follows by integrating the longitudinal and transverse components of a unit covector. Since $p/\rho\le.45$, this is at least
$$
   d+w^2\left(\frac{.45}{R}-.54(.45)^2
                     \int_h^{h+d}\rho(v')^{-2}\,dv'\right).
$$
Split at $1.92,2.7,3.5$. The four upper bounds for the integral are $.213,.306,.450,.772$. The coefficients in parentheses exceed $1/(8\delta)$ evaluated at each left endpoint. This proves (3) is paid, including the zero-slack case $w=0$.

### Longer turns and cap labels

Use the [verification program](../scripts/r940_test_one_position_per_junction_for_the_full_central_rectangles_on_a_half_diameter_sphere.js). For $w\ge1$ the routine `box` compares the full one-end cost directly with the turn and straight lower bounds of the all-direction calculation, now ending at $x=P$. In its formula (2) the first straight has length $(m-P-RF)_+$, the second zero, and the angle is $\min(F,(m-P)/R)$. The extra product bound has longitudinal coordinate $(m-P-RF)_++\rho(q)\min(F,(m-P)/R)$ and transverse variation at least $\max(d,2(q-h)-d)$. When $m=T$ we separately verify the stronger terminal bound
$$
                     B(v)=|E(G)-(P,z(v))|+b+\pi/2-1 .
$$
For $q\le H$ this stronger bound also follows from $T-P=8.99007$ since $B(v)<8.897$.

The terminal bound suffices for all cap labels. To see this, $|E(t)-(P,z)|$ is decreasing in $t$ for $-b\le z\le2.7$, checked below. Cap labels remaining on the cap are within $b$ of $E(t)$. A label migrated to the inner straight is a displacement of length $\xi\le b(F-G)<L$ back along the tangent from the inner-edge point. The projection of $E(t)-(P,z)$ on that tangent is at least $B\sin F+L-2.7>2.06>\xi/2$, so this displacement only decreases the distance. A final approach through $V_o$ can be continued to $O(T)$ by spending the radial lower bound of the last leg. Through $V_i$ use the eighth row of `direct`, with lower bound
$$
                 Z(M_i-P,(W-h-v-Q+u)_+)+Q-u
$$
for $C(u)$, compared with the one-end price from $(P,z(v))$.

There are also side routes using an opposite-edge cap transfer. For $I$ the cost from the cut is at least $M_i-P+Q$, more than the upper $M_i-P+2b+.571$. For $O(m)$ with $P\le m<1.83$ that same lower bound suffices by $1.83-P+b+2.7+.571$. For $m\ge1.83$ the side from $O(m)$ to $V_o$ pays $T-m$ by Section 4 below. After transfer to $V_i$ and travel to the cut, one has the additional
$$
               Q+Z(M_i-P,(U/2-d)_+)\ \ge\ B(v) ,
$$
checked below. This covers the full cost since $B(v)$ already includes the largest normal penalty, and $T-m$ pays travel from the terminal label to $m$. For the reverse order the cost is at least $U/2+Q+M_i-P>11.61$, enough by $S-P+b+2.7+.571$. This finishes (2) with one upper rim mark and one arbitrary upper central junction.

## 4. Both endpoints marked

First consider paths in the upper disk. As in the all-direction calculation treat each arm with the central straight extended backwards by $P$, so one of the labels on it may instead be on that extension. Use its Section 2 with exactly the same numerical formulas and thresholds for the outer pair bound, terminal loss $\Delta$ and supplement $J(a,u)$ on crossing to the extended inner wall. The symbol $J$ here has the meaning of that supplement. The program recomputes all three bounds at the new dimensions using `first` and `stiffen`. The new threshold for zero loss is at most $P+R(F-1.93)<1.69$, so the old split at $1.83$ still works. When $m<1.83$ we have $m+\Delta(m)<2.02$ by that formula. The lower bound for the mixed cap transfer is at least $T-2.02+Q>11.56$, more than $1.83+2b+M_i+2(.571)<11.39$. For every other transfer the previous inequalities are unchanged since $Q>2.30$ and $T-1.83>8$. The first seven rows of `direct` are the seven comparisons of Section 3 there with just the new dimensions.

This proves the full two-end price when the lower bounds are used outside the perimeter-route cases. All those bounds exceed $\pi$ by $Q>\pi$, $U>\pi$ or $T-1.83>\pi$. Whenever one of the reductions pays a perimeter route, the implication for (2) follows by traversing that route at speed at most one in the available time. In particular a path shorter than $\pi$ can always be replaced by hard travel of length at most the path length in these cases.

For labels beyond the central rectangle in opposite arms split at $x=0$. If the travel to either rim label meets $V$, it has length at least $M_i>\pi$. If it is an outer side route with $q\ge H$, it costs at least $P+H-h>\pi$. In these cases the corresponding one-end bound is already the full one. For the other endpoint, or both endpoints when applicable, use the product case with $a\ge P$. That comparison pays the full one-end cost even if $Z(a,d)<\phi$. Indeed in this exceptional case $a<\pi/2$, $d<.62$ and $\delta\le\Phi(.62)<.187$, with $\delta\ge0$. Every rim tangent on the arc has projected speed in absolute value less than $.26$ since the total turn there is at most $a-P$ and the final angle to the line exceeds $P$. Thus $.26a+.187+.571<P$. This proves both full charges at the common middle cut. For a path shorter than $\pi$ the two marks are necessarily of the same wall kind by transverse variation. In this case the two product bounds together pay the rim route through the middle.

### Paths meeting the full band

Use the identical lower-disk argument by reflection. A path with hard endpoints may visit either disk repeatedly. Replace every complementary excursion of length below $\pi$ by its hard route at speed at most one, preserving the time interval. There are only finitely many longer excursions. The replacement remains Lipschitz also for infinitely many short ones, by the interval-by-interval bound and agreement at all retained parameters. For instance points on different replaced intervals can be compared through their intervening endpoints using the original length bound. If all travel is now hard, the actual target path has speed at most one and its normal rotates at speed at most one. Integration from both ends proves (2) as stated, even with overlapping end intervals.

If there is a long excursion, it already pays the full prices from both of its own ends. Each adjacent hard path of length $l'$ transports the end bound. Indeed it pays $\lambda(\phi)-\lambda((\phi-l')_+)$ from the original marked end, and the angle at its far end is at least $(\phi-l')_+$. The remaining charges suffice by monotonicity of $\lambda$. This argument at the first and last long excursions proves (2), using ordinary chords in between.

For a hard endpoint and a junction, cut at the last hard contact before the junction. The last leg pays the single-end bound from that contact by Sections 2–3. If all preceding travel has been replaced by hard travel, the same transport identity works with a truncated final charge, since $\lambda(t)-\lambda((t-l)_+)$ is increasing in $t$ for $0\le t\le\pi/2$. If a long excursion already intervened then the original end charge was fully paid. For two junctions use chords via the first and last hard contacts, or the central product comparison when the path never meets the band. These arguments prove (2) in every spatial direction.

## 5. Reproduction

Run the linked program with no arguments. The V8 output is

```
{"links":[[212405,304666,448220,770740],478335,95460],"walls":[257239,154364,94145],"extra":[[144545,3000],[330825,3000]],"checks":[[5769,2146,341498,21],[1811,3143,506924,16],[4339,2147,260698,18],[50009,2001,59601,25],[5955,2138,728623,16],[2123,2428,453543,17],[1029,3334,497703,15],[38963,2004,144309,21]],"boxes":186455,"leaves":160477,"profiles":526,"packets":10770,"minimum":2000}
```

SHA-256 including one LF is `ab7468fa9e0b04b3ef416cad01fdad09534399c0dc3cae56cfe80d0060f1c7f2`. The fields after `links` have the meanings in Section 5 of the all-direction calculation. In particular the 186455 box visits cover the long outer and terminal tests, with 160477 retained leaves. Subboxes wholly inside $w<1$ on the first turn are left to the analytic argument in (3). The three `walls` tests, two `extra` comparisons and eight `checks` rows all have positive margins after rounding.

For `links` the first four entries are upper sums times $10^6$, rounded up, using right rectangles on the 4096 transverse cells up to the first grid value above each break. The other two are lower gaps times $10^6$, rounded down. For the derivative use $-(E(t)-(P,z))\cdot E'(t)$ at $z=-b,2.7$, on 256 intervals of $[G,F]$. This covers every intermediate $z$ by affinity. Its derivative in $t$ has absolute value below 67 since $|E'|\le D/2+L<4.962$, $|E''|\le D/3+L<4.30$ and $|E-(P,z)|\le D+L+2.7$. Thus rounding to the grid loses less than $.155$. The last entry bounds the cap transfer to the cut at $P$ against $B(v)$ on 256 transverse intervals, losing at most $U/256<.028$ by unit Lipschitz bounds on the two terms.

The remaining enclosures are those of the all-direction calculation, Section 5, with these changes.

* At $x=P$ the terminal target and the eighth direct test use the single shift (1). It is 1-Lipschitz. The two longitudinal costs are reduced by $P$ in the cut comparisons. The auxiliary split projection in `box` is omitted.
* At a sample clock the two signs of the projected displacement plus the normal penalty are affine in $z$, so one interpolates the maximum from above using 128 shift intervals on $[-b,U/2]$. There is no angular correction to the shift. The clock and direction grids and the extra normal samples retain the previous interpolation allowances $46(\Delta t)^2/8$ and $17(\Delta\theta)^2/8$. To check the clock step, $|X-(P,z)|<11.3$ at the outer samples, $|X'|\le D/2+L<4.962$, $|X''|<8$ on each clock piece and $|\alpha'|\le1$, $|\alpha''|\le .5$ for the outer tangent angle. Transporting the direction with that angle therefore still has the indicated second-derivative bound. At a horizontal endpoint of a transport interval the price is maximized at $G$ by the horizontal calculation of [Section 4](R940-an-end-normal-obstruction-and-a-different-half-diameter-equator-passing-it-on-all-pairs.md#4-the-minimum-initial-distance-to-the-whole-middle-cut). Its derivative proof uses $D/t>2$ and the positivity of the first coordinate after subtracting $P$, both valid here. The direction estimate keeps all absolute maxima of the endpoint penalty as extra samples.
* For the direct tests $D/(D-bF)<2.01$, so the same $7.16$ per label for the clock speed remains available. The turn primitives now have $r>1$ and $L/4096>.00071$. At the cut with zero straight length the nonzero transverse grid distances are larger still. The old binary64 bounds of $10^{-4}$ in the compact tests and $.0012$ for lower sums with leg searches therefore still apply. For the new upper sums the radii use angles in $[0,\pi]$ with sine and cosine error below $10^{-10}$, so $10^{-6}$ on each integral suffices. The displayed endpoint coordinate intervals can be checked with the same elementary series, using $G>.83$.

## 6. Smooth placements

Apply the axis and section smoothing, area adjustment and relative registration of the changing-turn construction, keeping the terminal angle interval common near $\pi$. The ideal principal curvature magnitudes are bounded by $1/b<.9981$, so graph smoothings with bound $.999$ and a strict normal margin are available. The marked band and first jets converge in the common arclength labels.

One may also retain the [eighteen independent placements and six transverse geodesic controls](R940-eighteen-independently-positioned-patches-and-six-controlled-transverse-geodesics-on-one-thick-sphere.md) with the same individual patch widths and $[-.98,.98]$ curvature prescriptions. Here the common terminal straight has length $L-b(F-G)>1.766$. Use six intervals of length $1.75$, inclination $a=7.25$ through $|s|\le.50$, tapering to zero before $|s|=.875$ with $|a'|\le19.6$. A linear taper of length $.371$ smoothed within the $.375$ interval works. The chart condition still holds through $|v|\le.0508$. The three preimage intervals are now $[.22075,.4825]$, $[-.130875,.130875]$ and $[-.4825,-.22075]$. Enlarge each by $.01$ at either end for the same pose preparations. The middle transverse geodesic stays in $|s|<.38$ and functions on it can be extended through $|s|<.40$. Use $|p|\le .01865$ in the constant-inclination region. At zero ruling twist the principal curvature bound is $53.5625(.01865)=.998940625$ while the transverse range extends to $52.5625(.01865)=.980290625$. The two strict margins persist at sufficiently small positive twist. Thus the same pose and normal corrections preserve the geometric conclusions and the three integral conditions.

In the smooth version, (2) holds with any prescribed additive loss on each edge using actual marked data. Use the initial first-order chart identification to choose the free labels and transport (1) as comparison values, composing on the free disks with the inverse registration of the initial surface. At coincident boundary labels use the actual marking. The initial areas of the two chosen rectangles tend to $4PU>40.497$ before registration or with the corresponding transported domains. For the comparison, any violating sequence with a fixed excess would give limiting endpoints, directions, clock pairs and bounded-speed initial paths. The ideal assignment agrees on the rims, and the allowance in (2) is continuous and nondecreasing in length. Lower semicontinuity of length and (2) rule out the sequence. The ordinary chord estimate between marked labels can again use arbitrarily small relative loss, since the common band extends through a fixed buffer and the later changes are arbitrarily small in first jets. This leaves the extension of the common metric across the free disks as the unresolved step.
