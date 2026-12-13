# Common shortest paths along the entire inner wall and around both ends

**Proved.** Take the [wide-wall inward U](R940-a-2478-thousandths-wide-inner-wall-with-the-entire-closed-initial-chord-test.md) with $H=1.30$. Keep its two low equatorial wall passages, with the inner one extended as there, and reserve the following vertical portions of each terminal cap. Measure cap azimuth $\alpha$ from the inner edge, so $\alpha=\pi/2$ is the forward tip and $\pi$ is the outer edge. Use heights $|y|\le1.235$ through azimuth $1.81$, and $|y|\le.08$ around the entire end. Allow a small open margin on the retained pieces. High terminal rim marks on the curved roof need no prescription in the comparisons below.

* On the whole inner wall and both end sectors $0\le\alpha\le\pi/2$, take $|y|\le1.23$. This single set has area **above $42.87$**, and every distance between its points on the complete smooth closed surface is **exactly constant** through the motion. Every shortest path between these points stays inside the common metric region. The set contains the two material tips with displacement above $3.014$ after removal of ambient motions.
* From any inner wall point of that height within inner arclength $13.20$ of an end, the same result holds to cap marks at that end with $\alpha\le1.80$, $|y|\le.05$.
* On the **entire initial terminal straight** of length $3.44$, take points on either wall at $|y|\le.05$ and pair with any mark of that height anywhere around the terminal azimuth $[0,\pi]$. Every initial shortest path is carried by the motion as an equal-length geodesic at every clock. It remains globally shortest for an inner start, or for an outer start at most $1.24$ from the end. The same global conclusion holds for two such marks on the cap.

In particular these are actual unit-speed geodesics satisfying the endpoint tangent and normal requirements under a rolling radius greater than one. They handle a family of constraints which would be missed by comparing chords alone. The original high rim can be released when designing the next roof. This proof concerns the specified carriers and their shortest paths. Changes to the roof must still respect the distance requirements. The four remaining roof disks do not have a common metric here.

## A two-coordinate contraction on the closed surface

Use the limiting straight and circular geometry of the [rigid saddle](R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md). Write
$$
 B=2.24,\quad b=1.01,\quad r=B-b,\quad P=1.29,\quad
 L=2.20,\quad E=1.24,\quad T=1.95.
$$
At any pair of independent clocks the inner longitudinal arclength $x$ measured from the left terminal section increases from zero to
$$
                 M=2(P+L+E+rT)=14.257.
$$
On each straight or bend the surface is the product of axial station and the stadium profile of transverse arclength $v$, with metric $dv^2+J^2dx^2$. Here $J=1$ on either straight, and in each bend $J$ is the actual radius divided by $r$, hence $J\ge1$. At the outer vertical wall in a bend $J=(B+b)/r>1$.

Use $Y=\operatorname{clip}(y,-H,H)$. On the entire side take $X=x$. To extend across the ends write $w\ge0$ for the forward axial coordinate beyond the terminal section at the end concerned. Use
$$
  X=-b\arcsin(w/b)\quad\text{at the left},\qquad
  X=M+b\arcsin(w/b)\quad\text{at the right}.
$$
The map $(X,Y)$ to the plane contracts lengths. On the vertical semicylinder the extension in $X$ is the folded azimuthal arclength $b\min(\alpha,\pi-\alpha)$ with the indicated origin and sign, perpendicular to height. On either spherical part $Y$ is constant and $b\arcsin(w/b)$ is latitude arclength from the section great circle. This is 1-Lipschitz including at the pole. On the side use $J\ge1$ and the 1-Lipschitz height as a function of transverse arclength. All formulas match at the seams. One may split lengths in the piecewise smooth charts, using the common tangential formula on seam portions.

On the inner wall and the two inner half-cylinders, the plane rectangle
$$
             [-\pi b/2,\,M+\pi b/2]\times[-1.23,1.23]
$$
is realized isometrically in these coordinates. Straight segments attain the global lower bound. Every minimizing path projects to such a segment, so stays at $|y|\le1.23$ and cannot cross between the inner and outer branches except at a tip. At a tip $X$ is extremal, so the segment could only change branch there at an endpoint. The only additional lift to consider is between the two forward tips by the outer branch. It pays strict extra cost across the bends since $J>1$. For a segment at constant extremal $X$ there is only the vertical tip generator. This proves the first comparison, including containment of all minimizing paths in the limiting geometry. The limiting area is $2.46(M+\pi b)>42.8778$.

## A straight terminal model for the other comparisons

Orient the axis toward the end in question and give its terminal section coordinate zero. Use the longitudinal coordinate equal to minus the remaining inner arclength. The map from the side to a **straight** semi-infinite stadium cylinder with that coordinate and the identical transverse label contracts lengths, again by $J\ge1$. Keep the actual capped end at zero. The other end does not interfere. A detour to its cap must pay at least $2M-u$ in longitudinal motion if the start is $u$ from the chosen end in this coordinate. Even at $u=13.20$ this exceeds
$$
                  \sqrt{(u+1.80 b)^2+1.28^2}
$$
by more than $.24$. For $u\le3.44$ the same comparison is immediate even with azimuth $\pi$.

On the straight model unfold the vertical band between heights $\pm H$. Its length coordinate is negative on the starting side of the axis, goes from zero to $\pi b$ around the end and increases along the opposite side beyond $\pi b$. Call the start $(-u,y_A)$ and the cap target $(b\alpha,y_B)$ in this band, exchanging inner and outer if needed. Test the two ranges below, with $|y_A|\le h_A$ and $|y_B|\le h_B$.

| range | $U$ bounding $u$ | $\alpha_{\max}$ | $h_A$ | $h_B$ |
| --- | --- | --- | --- | --- |
| inner start | $13.20$ | $1.80$ | $1.23$ | $.05$ |
| final straight | $3.44$ | $\pi$ | $.05$ | $.05$ |

We claim that in these ranges every minimizer stays in the band and therefore follows its unfolded straight segment. This also handles two cap points at the lower heights. For those points clamp the longitudinal cylinder coordinate to zero, preserving the cap. This projection only decreases length. On the remaining cap, excursions into either spherical top or bottom cannot shorten the corresponding boundary arc since the arc belongs to a great circle and has length at most $\pi b$. Equality in the full comparison requires staying on the interior straight segment of the vertical band.

### Reducing to one excursion

Write $K_A=H-h_A$, $K_B=H-h_B$, $J_0=h_A+h_B$ and $W=\pi b$. Here $K_A+K_B>J_0$. An excursion above or below the band is considered from first to last contact at the corresponding boundary height. A minimizing path with contacts at just one of these heights lies beyond or on it between those contacts. Any intervening path strictly inside the band would be straight in the unfolding and could not return to the same height.

A shortest path among the two choices of target height $y_B$ and $-y_B$ cannot hit both boundary heights. Indeed, on any passage across the band from one to the other, replace the straight crossing by a horizontal segment and reflect the remaining path in height. The saving is at least $(2H)^2/(2D)$ when the whole length is at most $D$. We may take $D=16.5$ throughout. This saving exceeds $2h_B$. Once the single-height comparison is proved, the same replacement rules out a path touching both heights even for a fixed choice of the target sign. The two unfolded distances differ by at most $2h_B$.

Consider then the upper excursion. The upper side consists of a flat rectangle in longitudinal and transverse arclength, with transverse range $[0,W]$, and a spherical piece. A path across the spherical piece between two points on the rectangular rim cannot shorten the intervening rim since it lies on a great circle. More generally radial projection to the sphere of radius $b$ about the upper terminal center contracts the whole upper surface. Thus from a hit on that rim at transverse coordinate $b\beta$ to an equatorial end contact of azimuth $\gamma$ one pays at least
$$
                    bA,\qquad A=\arccos(\cos\beta\cos\gamma).
$$

### Easy contact orders

If both contacts occur on the end semicircle, the great-circle lower bound suffices. For two contacts on the same lateral edge of the rectangle use the straight edge length. In both cases the horizontal travel pays the horizontal difference and the vertical variation exceeds $J_0$. A first contact on the opposite lateral edge already costs at least $u+W$ horizontally before the excursion, and the two vertical costs suffice as well.

For contacts from the starting lateral edge to the opposite edge, use rectangular unfolding between them, replacing any spherical detour by the rim. Including the two band legs, the cost is at least
$$
                    \sqrt{(u+b(\pi-\alpha))^2+(W+K_A+K_B)^2}.
$$
In fact if the contacts have longitudinal coordinates $x_1,x_2\le0$, the signed horizontal contributions can be taken as $u+x_1,x_2-x_1,b(\pi-\alpha)-x_2$. This bound exceeds $\sqrt{(u+b\alpha)^2+J_0^2}$ in both rows. The squared difference is smallest at $\alpha=\alpha_{\max}$, $u=U$, by expansion. There the length margins exceed $.16$ and $.020$ respectively.

If the first contact is on the semicircle at $\gamma$ and the last on a lateral edge, use the last rim hit before leaving the rectangle for the band. On the starting side, $A+\beta\ge\gamma$, and on the opposite side $A+\pi-\beta\ge\pi-\gamma$, by the sphere triangle inequality. Thus the horizontal costs including the two band legs pay at least $u+b\alpha$ and the vertical costs again exceed $J_0$.

### From the starting lateral edge to the semicircle

Use the first rim hit after entry from that edge, then the radial projection bound. Combining the first band leg with the rectangular segment gives the following lower bound for the entire path,
$$
       \sqrt{u^2+m^2}+bA+\sqrt{K_B^2+b^2(\alpha-\gamma)^2},
                   \qquad m=K_A+b\beta .                              \tag{1}
$$
We compare this with $\sqrt{(u+b\alpha)^2+J_0^2}$.

In the first row, if $m\ge J_0$, the last two terms in (1) exceed $b\alpha$. Indeed $A\ge\min(\gamma,\pi-\gamma)$, so together they are at least
$$
                  \sqrt{K_B^2+b^2\min(\alpha,\pi-\alpha)^2}.
$$
Even at $\alpha=1.80$ the difference from $b\alpha$ exceeds $.025$. If $m<J_0$, then $\beta<\pi/2$ and $J_0-m\le1.21<K_B$. For $\gamma\le\pi/2$, $A\ge\gamma$ and the last two terms exceed $\sqrt{(b\alpha)^2+(J_0-m)^2}$. For $\gamma\ge\pi/2$ the same follows from $A\ge\pi/2$ and $b\pi/2+K_B>2.83$. The triangle inequality concludes the first row.

In the second row one may even take $K_A,K_B\ge1.24$ and $J_0\le.20$. The difference between the first term in (1) and the comparison distance is nonincreasing in $u$ since $m>J_0$. Use $u=U=3.44$ and
$$
                     Z(\beta)=\sqrt{U^2+(1.24+b\beta)^2}-U.
$$
The comparison distance is below $U+b\alpha+.006$. For $\gamma\le\pi/2$, $A\ge\gamma$ already suffices. For $\gamma\ge\pi/2$ use these three estimates.

* When $\beta\le .5$, $A\ge\gamma-\beta$. The excess over $U+b\alpha$ is at least $Z(.5)-.5b+\sqrt{1.24^2+W^2}-W>.14$, since $Z'(\beta)\le b$.
* For $.5\le\beta\le\pi/2$, $A\ge\pi/2$. The excess is at least $Z(.5)+W/2+1.24-W>.07$.
* For $\beta\ge\pi/2$, $A\ge\pi-\beta$. The excess is at least $Z(\pi)+1.24-W>.21$, again by $Z'\le b$.

This proves the single-height comparison in all cases.

## Lifting and smoothing

For an inner start, the unfolded band segment lifts back to the original moving U with no length change, including across bends. On a straight portion measured from the end the same holds from the outer side. Thus the projected shortest-path lower bound is attained by a true band path. Every minimizing path projects onto the unfolded segment, and its height and side there specify its actual lift. In particular any such path is contained in the open exact region. The outer length remaining straight is $E+L$ initially and at least $E$ at every clock. These facts give precisely the initial and all-clock cases stated above.

Use the smooth approximation in the linked construction. The stated labels on the inner wall may be specified by offset arclength, and the terminal labels by the corresponding vertical and azimuthal coordinates converging to those of the limiting cap. The common material region has room in every instance, since the old common metric covers both entire caps and the walls over $|v|\le1.239$ and $|v|\le.10$ respectively. The larger terminal vertical sectors used here are strictly below $H$. The continuous family of limiting comparisons has compact endpoint and clock ranges. If initial or all-clock minimizing paths as appropriate escaped a fixed smaller open exact neighborhood, take a sequence tending to the ideal geometry. Uniform upper bounds follow by the competing unfolded segments, in their common charts with converging lengths. This convergence on the inner wall follows from the nearly vertical profile and the uniform splice estimates, or directly from the common wall metric in offset coordinates. The cap and outer-wall segments use the same vertical limit. Constant-speed paths have uniform subsequential limits, and lower semicontinuity gives an ideal minimizing path. A limiting point of escape would be outside the reserved neighborhood, contrary to containment just proved. The same argument covers coalescence since the upper bound then tends to zero. Thus the smooth paths are in the exact open region for sufficiently small changes. Its area on the selected rectangle converges to the displayed limit as well.

Between any two clocks in an all-clock case, carry a minimizing path from one placement to the other on this common metric region. It preserves length, and interchanging clocks proves equality of the two closed distances. In the initial-only case the same transfer carries each initial geodesic as a geodesic in the open common metric region, with its genuine tangents and speed, without asserting global minimality at the later clock.

One can alternatively use $H=1.345$ to take $h_A=h_B=.10$ in the second row, reserving both walls and the end band to a strictly larger width, for instance $.11$. In this case $K_A=K_B=1.245$, the opposite-edge comparison has length margin above $.009$, and the saving for traversing the entire strip exceeds $.20$ with $D=16.5$. This geometric variant has limiting diameter bounded above by $\sqrt{7.501^2+2.69^2}+2.02<9.99$ and the same displacement and normal margins. The wall construction allows those widths before the height plateau ends. This last choice only concerns the indicated shortest paths and geometric bounds, without transferring other tests on the unpaid roof.
