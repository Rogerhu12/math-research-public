# Both complete inner walls with over 60 units of negative metric and full spatial tests

**Proved.** In the [four tall leads construction](R940-full-two-end-tests-on-all-four-tall-negative-walls-of-the-same-sphere.md), extend **each inner lead through the whole initial bend and the entire last straight**, still from height $-1.97$ to $1.97$. All the labels on the extended walls can be included simultaneously in the common metric and the two-end tests. In this statement the end of an inner wall is a fixed material label at the initial end meridian. The meridian in the moving geometry need not have that label.

* The common **strictly negative** region included in the tests has area greater than $60.15$. Counting additional common neighborhoods used for the proof gives negative area over $65.92$.
* The full middle cylinder, the low band, the two tall outer leads and all the new labels pass the spatial projection tests, including both normal charges, every initial path on the closed surface and every clock. The tests have zero loss on the smooth carriers.
* The same family has $D_0<9.990$, reach above 1, $\delta_{\rm mat}>3.384$ and $\delta_{\rm E}>1.397$, two independent arm clocks and four independent bending controls on the leads. It preserves the area form, volume and integrated mean curvature.

Four free disks still require a common metric. In particular there is no claim here about a prescribed upper cap sector at the outer end of an arm.

## 1. Coordinates and comparisons

Use the notation of the [middle-cylinder calculation](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md),
$$
 \begin{gathered}
 B=2.005,\qquad b=1.002,\qquad P=1.444,\qquad L=2.946,\qquad
 F=2.01,\qquad G=1.26,\\
 D=BF,\qquad S=P+D+L,\qquad R=B+b,\qquad r=B-b,\\
 Q=\pi b,\qquad T=S+bF,\qquad M_i=S-bF=6.40603,\\
 H=1.9817,\qquad h=.05,\qquad H_0=H-h,\qquad U=2H_0+Q,\qquad a=.24 .
 \end{gathered}
$$
Work first in the ideal upper right disk. Subtract $h$ from height. Write $Z(l,y)=\sqrt{l^2+y^2}$. The middle cut is $M(d)$ with transverse arclength $0\le d\le U$ starting on the outer wall. A side section with the same transverse profile moves along the axis, up to the terminal meridian $V$. Its two halves $V_o(j),V_i(j)$ have $d=j,U-j$ for $0\le j\le U/2$. The rim consists of the outer $O(m)$, the end arc $C(w)$ of length $Q$, and the inner $I(n)$, with perimeter arclength $m,T+w,2S+Q-n$ respectively. At clock $t\in[G,F]$ these use the planar positions of the linked calculation. Full-height labels on a vertical wall have the same planar positions and horizontal normal lines as the corresponding rim points.

In addition to the marks of the four-lead construction take
$$
       I(n,y),\qquad P\le n\le M_i,\qquad 0\le y\le E=1.92,
       \qquad d=U-y .
$$
Thus $I(n,0)=I(n)$. Include the reflections in height and arm, with independent arm clocks. We prove the test
$$
 |e\cdot(X_2-X_1)|\le
 \int_0^l\cos\big(\max(0,\phi_1-s,\phi_2-l+s)\big)\,ds,\qquad
                  \phi_i=\arcsin|e\cdot N_i|,                       \tag{1}
$$
where $l$ is any initial length between the marks, $e$ any unit direction, and the positions $X_i$ and normal lines $N_i$ are in the target. Use the two sufficient comparisons from the linked proofs. A curve comparison uses actual positions and normal lines at both ends and allows speed and normal angular speed at most one. A strict price comparison uses
$$
 {\cal P}=\sup_{|e|=1}\{e\cdot(X_2-X_1)+\lambda(\phi_1)+\lambda(\phi_2)\}
               <l,\qquad \lambda(s)=s-\sin s .                      \tag{2}
$$
For a pair consisting of a new mark and a rim mark, (2) is convex and even in $y$, so it suffices to use $E$ for an upper bound. The same holds with either penalty replaced by its absolute maximum $\pi/2-1$.

## 2. A side comparison across both moving joins

Here is the principal reason why the extended height is possible on the inner wall. Use longitudinal coordinate $z$ equal to **inner arclength** at the station of the side section. For the target clock put
$$
 r_t=D/t-b,\qquad \theta_t(z)=\min(t,(z-P)_+/r_t),\qquad
 f(d)=b\big(1+\cos(\min(\pi,(d-H_0)_+/b))\big).
$$
Then the side metric is
$$
                 dd^2+(dz+f(d)\,d\theta_t)^2 .                      \tag{3}
$$
In this formula $dd$ denotes the differential of $d$. Indeed the turn at transverse level $d$ has radius $r_t+f(d)$. The function $f$ is nonnegative, nonincreasing, and zero on the inner vertical part. The initial turn ends at $P+rF$ and the target turn ends at $P+r_t t\ge P+rF$. Thus directly keeping $z$ and $d$ need not shorten a path after the initial turn.

Start at a middle-cut or central lead mark, so $z_0\le P$. End at $I(n,y)$. Any initial path on the side admits a curve comparison on the actual target side, as follows. If the starting $d$ exceeds $U-y$, both ends are on the inner vertical part and the product lower bound in $z,d$ suffices. Otherwise make both coordinates nondecreasing by running maxima capped at the final values. To justify the step, first clamp the longitudinal excursions to the starting and ending coordinates and erase backtracking by the running maximum. The longitudinal speed either vanishes or is retained at the old position. Next do this for $d$. An increase in $d$ lowers $f$, and wherever the cap lowers $d$ the new $f$ is zero. Neither speed cost increases.

Write $z_i$ for this nondecreasing initial coordinate, $\theta_i=\theta_F(z_i)$. Keep $d$ and solve sequentially for the target coordinate $z_*$, starting at $z_0$, by
$$
            dz_*+f\,d\theta_*=dz_i+f\,d\theta_i,
                  \qquad \theta_*=\theta_t(z_*) .
$$
This just divides the known nonnegative right-hand speed by 1 or $1+f/r_t$ until a join is reached. One may extend the last straight for this calculation. Both angles start together. While both turn,
$$
              d\theta_*=\frac{r+f}{r_t+f}\,d\theta_i\le d\theta_i .
$$
If the target finishes its turn first, its angle then stays constant. If the initial curve finishes first, its angle stays at $F\ge t$. Hence $\theta_i-\theta_*\ge0$ throughout. Integration by parts gives
$$
 z_*-z_i=f(\theta_i-\theta_*)-\int(\theta_i-\theta_*)\,df\ge0 .      \tag{4}
$$
The target reaches longitudinal coordinate $n$ in time. Clamp there and finish any remaining change of $d$. This is an actual curve comparison by (3), with angular speed strictly below one by the curvature bounds. For $n>P$ it traverses a nonempty open part of the bend. No such comparison can be straight. The vertical pieces are circular cylinders, whose straight segments have constant longitude. The round transverse part belongs to a torus and cannot contain a line segment, by the quartic equation whose restriction to a line has nonzero leading coefficient. These facts also exclude straight travel along the join circles.

Two inner wall marks pay the product comparison by (3), including marks on the new and old portions in any combination. The corresponding target route uses inner perimeter arclength and height. In general a product route on the target perimeter is a straight segment in perimeter arclength and height, with normal from the perimeter. Its angular speed is bounded by $\max(1/b,1/r)<1$.

## 3. The terminal alternatives

We use the cap reduction of Section 3 of the [changing-turn calculation](R940-over-half-diameter-travel-with-all-equatorial-chords-and-a-fixed-width-negative-metric-almost-around-the-sphere.md). Between side points an excursion through the cap can be replaced by side travel or by a single opposite-edge transfer costing at least $Q$. The side from the new mark to either half of $V$ costs at least $c=M_i-n$ by (3). To a cap mark one final cap leg suffices.

### Transferring to the cut or lead marks

For two inner labels a transfer pays at least $|n-n'|+Q$, enough for the product route since $Q>E$. For an outer lead to a new inner label, the transfer bound of Section 3 of the four-lead proof still works. Its estimate at $I(M_i)$ already used the entire height difference $E$, the maximum here, and the whole possible charge of the inner normal. The displacement from $I(M_i)$ to $I(n)$ costs at most the available $c$.

For the middle cut use the transfer estimate of Section 3 of the middle-cylinder calculation. Its inner chord from $I(a)$ to $I(n)$ is at most $6.085$, with second coordinate gain at most $4.390$. The squared distance of the cut mark to $I(a,y)$ remains at most $3b^2+(H_0+b)^2$. Indeed if the cut height is at least $E/2$ its difference from $y$ is bounded by the cut height itself. Otherwise use $4b^2+E^2<3b^2+(H_0+b)^2$. Thus the full price is at most
$$
 \sqrt{6.085^2+4b(4.390)+3b^2+(H_0+b)^2}+\pi-2
                      <9.282<M_i-a+Q .
$$

### Transfers to an outer rim mark

Write $p=T-m$. For $m<1.83$ the side from $O(m)$ to any point of $V$ costs more than $T-2.02$ by Section 4 of the [central assignment proof](R940-simultaneous-prices-at-all-junctions-in-both-central-rectangles-of-a-half-diameter-sphere.md). The full price is bounded by $Z(M_i-a+2b+1.83-a,E)+\pi-2<T-2.02+Q$. For $m\ge1.83$ the same side bound is at least $p$. For $p\ge .7$ it is enough to check
$$
 \sup_e\{e\cdot(O(T-.7)-I(n,y))+\lambda(\phi_I)\}
                +\pi/2-1 < c+Q+.7.                                 \tag{5}
$$
The remaining length $p-.7$ pays the displacement to the actual outer label.

For $0\le p\le .7$ we use either the strict price against $c+U/2$ or a product route of cost $Z(c+Q+p,y)$. Here are the details ensuring that one suffices.

* If the transfer ends at $V_i$ on the outer mark's side, the transverse cost after the transfer is at least $U/2$.
* Otherwise write $V_i(j),V_o(k)$ in the order from the inner mark. If both $j,k\le H_0$ the cap pays $Z(Q,j-k)$. Indeed excursions above the cylinder pay the equatorial angular length and can be collapsed onto its top circle. The adjacent side costs are at least $Z(c,j-y)$ and $Z(p,k)$. For the latter clamp the longitudinal coordinate to the last straight. The triangle inequality pays the product route. It always includes a curved part of the target perimeter. In perimeter coordinates the interval contains at least the portion of the target cap from $T$ to $T+Q-b(F-G)$.
* If $k\ge H_0$, the charge $Q+k$ alone exceeds $U/2$. In the remaining case $j\ge H_0,\ k\le H_0$, start at $V_o(k)$ and consider the first contact with the top equator. If the angular separation left there is at most $\pi/2$, the sphere pays at least that angular separation times $b$. The cap thus pays $Z(Q,H_0-k)$. Otherwise it pays at least $H_0-k+Q/2$. This follows from the spherical cosine formula even with further cylindrical excursions, by collapsing them to the top equator. Add $k$ in either case to obtain at least $U/2$, using $Z(Q,H_0)>U/2$.

### Last cap leg

To $C(w)$ through $V_i(j)$ set $w'=Q-w$. On the cylinder the lower bound $Z(w',j)$ combines with $Z(c,j-y)$ to give the product comparison $Z(c+w',y)$. Above the cylinder use
$$
           \max\{j,\min(Z(w',H_0),U/2)\}
$$
as in the middle-cylinder calculation. The $Z(w',H_0)$ branch together with $c$ pays the same product route, since $H_0>E$. The $U/2$ branch uses a strict test against $c+U/2$.

Through $V_o(j)$ with $j\ge H_0$, retain $H_0$ from the cap and use $j-H_0$ to put the side endpoint at $d=H_0$. This gives the lower bound $Z(c,U-E-H_0)+H_0$. For $j\le H_0$ combine the cylindrical $Z(w,j)$ with the final straight of the side approach. The lower bounds for this case are given next.

## 4. Direct side routes and computation

Put $m_*=P+RF$. For a side route to $O(m)$ with $P\le m\le m_*$ the lower bound is
$$
              Z(P+r(m-P)/R-n,U-E)
$$
by (3). For $m_*\le m\le T+Q$ interpret $m>T$ as the cylinder approach to $C(m-T)$ through $V_o$ just described. Put $f_*=m-m_*$.

When $n\ge P+rF$, projection to the final straight gives $Z(f_*-(n-P-rF),U-E)$. Otherwise use the remaining turn of inner length $c-L$ and the final straight of length $f_*$. The simple product lower bound is $Z(c-L+f_*,U-E)$. Strengthen it using any $\alpha\in[0,r]$ and the primitive
$$
      G_\alpha(z)=\int_z^U
        \sqrt{1-\alpha^2/(r+f(d))^2}\,dd .
$$
For a contact with the final straight at transverse value $v$ one also has the lower bound
$$
        (c-L)\alpha/r+G_\alpha(v)-G_\alpha(U-E)+Z(f_*,v).           \tag{6}
$$
Indeed the turn pays the angular term and the change in primitive, since the corresponding covector has norm one. Clamp any initial retreat to the starting station, retaining transverse travel. Use the first contact with the last straight and project the remaining side leg to that product. For a cylindrical cap leg its final $Z(w,j)$ continues the product length from $L$ to $L+w$. This proves (6), including arbitrary backtracking.

The [verification program](../scripts/r940_certify_the_full_inner_walls_with_the_moving_cap_and_both_end_normal_charges.js) checks the following table. Each row uses the price (2) except for the last row which uses the left side of (5). The $C$ labels in the table have perimeter coordinate $m=T+w$.

| Row | Second label | Range of $n$ | Lower bound or test |
|---|---|---|---|
| 0 | $O(m)$ from $P$ to $m_*$ | all | inner projection |
| 1 | $O(m)$ from $m_*$ and all $C$ | through $P+rF$ | product and (6) |
| 2 | same as row 1 | from $P+rF$ | final straight projection |
| 3 | all $C$ | all | minimum of $Z(c,U-E-H_0)+H_0$ and $c+U/2$ |
| 4 | $O(m)$ from $T-.7$ to $T$ | all | $c+U/2$ |
| 5 | $O(T-.7)$ | all | (5) |

Here are the details of the finite certification.

1. For (6) take $\alpha/r=.4,.5,.6,.66,.70,.75,.8,.84$. Use 2048 equal transverse cells. Freeze the slope in the displayed primitive at the right endpoint of each cell, where it is smallest. The resulting primitive still gives an admissible signed change in (6), since its slope magnitude is small enough everywhere. Round $U-E$ down inside the subtracted primitive. The sum $G_\alpha(v)+Z(f_*,v)$ is convex. Search the grid as in Section 4 of the middle-cylinder calculation and subtract one grid spacing for the continuous minimum.
2. Use the nine price splits of that calculation. Cover the clock by 24 equal intervals, inserting the possible changes of pieces for **both** labels. On each interval use the larger nodal result for the same split, then minimize among splits. The clock correction here is $256((F-G)/24)^2/8$. To see this rotate each optimizing direction with its own normal, so both angular charges remain fixed. With $D_*$ the displacement and $\alpha_*$ the angle at either end the second derivative cost is at most
$$
       |D_*''|+2|\alpha_*'||D_*'|+
                    (|\alpha_*''|+|\alpha_*'|^2)|D_*| .
$$
The split weights sum to one. For either end the angle derivatives have magnitudes below $2.02$. On turns this follows from $\alpha_*=s t/(D\pm bt)$, $0\le s\le D\pm bt$, with both bounds at most 1 on the outer piece. Integrating the tangent gives position derivatives of magnitudes below 5 and 10. In detail, on turns the first bound uses arc length times the end derivative bound divided by 2. The second uses arc length times the sum of the squared first bound for angle divided by 3 and the second angle bound divided by 2. Use arc length at most $D-bG$ on the inner and $D+bF$ on the outer. On straights use the axis integral to the end of the turn plus the tangent remainder and the parallel offset. Differentiation cancels the derivative of the length of that remainder against the derivative of the offset. This gives first and second bounds $D/2+L$ and $D/3+L+b$ on both straights, since the remaining straight length for a side point is at most $L$. On a cap the radial angle is fixed. Thus $|D_*'|\le10$ and $|D_*''|\le20$. Even $|D_*|\le20$ suffices, by perimeter distance and height. The claimed correction follows by linear interpolation.
3. The cost side is 1-Lipschitz in each label on each listed range. For (6) this follows directly with $v$ fixed and is preserved by minimization, then maximization with the other bounds. The two-end price is 2-Lipschitz per label by unit speed and unit normal angular speed. Hence subtract $1.5$ times the sum of both cell widths from the central margin. The program bisects both widths on cells with margin at most $.004$, up to depth five, and checks all leaves. Use the binary64 bounds of Section 5 of the middle-cylinder calculation. Here positive searched lengths $f_*$ are at least $(L+Q)/(160\cdot64)$, and the primitive error is incurred at only two entries. The same $.0012$ for the integral bounds and $10^{-4}$ for the spatial price are sufficient. The extra moving label uses the same trigonometric calculation and harmless changes of branch at the knots, with position and line agreeing at the join. The clock derivative bounds absorb the last-bit knot errors within these allowances.

Run the script with no arguments. The V8 rows are visits and minimum retained margins multiplied by $10^6$ and rounded down.

~~~text
[[6888,4096],[20480,38796],[3200,296575],[7680,106086],[2560,108616],[128,215078]]
~~~

SHA-256 with LF is `0235bbfd3fc4e34c50e4d91126578cd8f8dd698da3cdb8924e46ca735faaaf86`. Every retained margin remains positive. All strict-price cases have length above $\pi/2$ by the transverse change, the cap charge or the transfer. The excursion decomposition of the middle-cylinder proof now proves (1) on the whole ideal body.

## 5. The common metric on the moving inner walls

Use the [balanced negative-curvature construction](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), including its fixed sign-reversal saddle on the inner straight and its four independent lead controls. The two Gauss–Codazzi solutions and the saddle there were constructed through transverse parameter $|v|\le2$, with $v$ now the original height parameter. We need only change where the common charts are retained on the closed surface. Keep the central cylinder and the low and tall leads with the margins of Section 5 of the four-lead proof. On the inner side continue the tall substitution through
$$
                 n=M_i+b(F-G)+.01
$$
and taper in $n$ to the old low-band prescription during the next $.04$. Use the same height cutoffs, retaining the substituted chart through $|v|\le H-.000020$ and tapering out before $H-.000010$, with the reference product through $H-.000005$. Thus even the entire saddle is retained over the tall width. These choices are possible by the fixed-width estimates on both sign intervals and their common end collars. In the smooth case use inner arclength measured from the inner center. All stated material labels have open buffers inside the exact charts.

The changes can be taken arbitrarily small in two derivatives for each smoothed reference by the same order of parameter choices as there. This retains all strict geometric and displacement estimates. For the integral corrections one may use a planar patch on the outer last straight, well above the low band, together with the two opposite round-profile offsets on the bend. These are free in each of the four disks and give the same independent derivative columns. The remaining disk in each component stays connected. The relative area registration is again supported off the enlarged common regions and their required neighborhoods.

Let $L_*$ be the true smoothed half perimeter. For the negative area in the tested region the limiting coordinate count is
$$
   2(.10)(2S+Q-.52)
        +2(3.94-.10)\big(1.44-.26+M_i-.26\big)>60.1575 .
$$
Here $L_*\to 2S+Q$. The first term counts the two low negative strips and the second the extra widths on each arm. The area density is at least one on the constant negative charts and tends uniformly to one on the saddle. Extending the counted inner interval by $b(F-G)$ gives a limiting area above $65.929$. The stated strict area bounds follow.

## 6. Exact tests on smooth carriers

It remains to check possible equality paths before applying compactness. Old-label equality paths are covered by the same true common neighborhoods as in the four-lead proof. For the new comparisons every strict price excludes equality. In a curve comparison equality in (1) forces straight travel with no unused length since the normal angular speed is strictly below one. This is the equality argument of Section 4 of the [sector proof](R940-two-terminal-sectors-through-both-shoulders-and-exact-projection-bounds-on-smooth-spheres.md).

The actual side comparison (4) across a nonzero part of the bend cannot be straight. For an inner product comparison between side marks equality requires the original initial path to have the minimum product length in inner arclength and $d$. Hence it is in the inner vertical product at heights at most $E$ above the rim. More explicitly the projected segment is straight and remains in $U-E\le d\le U$, where the coefficient in (3) is exactly one. Replacement of a cap excursion by the side meridian at equality cannot remove a path leaving that region. Both replacement endpoints in this transverse range are on the inner cylinder, and a cap path of length equal to the height difference is vertical there. A transfer to an inner label has strict excess by $Q>E$.

For the last cap leg through $V_i$, equality is possible only on the cylinder. In that case the projected side part and the unrolled cap part must form a straight segment in the combined product. Its heights are at most $E$, so in particular the cap leg does not reach the hemisphere. To see this even before projection, a detour reaching the equator at $H_0>E$ would have transverse variation strictly above that of the product segment and hence excess length. In the target the corresponding perimeter interval must be straight. Its far cap mark must therefore still be on the inner side or at its endpoint, requiring
$$
                         Q-w\le b(F-t)\le b(F-G).
$$
This is the reason for the additional exact width past $M_i$. All other new curve comparisons involving a cap transfer traverse a curved perimeter portion. Any side excursions collapsed onto $V$ in these reductions are also harmless at equality. Traversing between two such contacts with cost just their transverse change requires the longitudinal coordinate to stay constant by (3).

Thus every possible ideal equality path has an open neighborhood retained in the enlarged common metric. If violations occurred along a sequence of smoothings and sufficiently small changes tending to the ideal first jets, bounded lengths, compactness and lower semicontinuity would give an ideal equality path. The violating paths would eventually lie in its common neighborhood. There the actual transported path has the initial length and normal angular speed below one, giving (1) directly. As before this can be argued before the last relative registration since it fixes the tested labels. This proves the simultaneous smooth result. An extension of the common metric over the four remaining disks is still open.
