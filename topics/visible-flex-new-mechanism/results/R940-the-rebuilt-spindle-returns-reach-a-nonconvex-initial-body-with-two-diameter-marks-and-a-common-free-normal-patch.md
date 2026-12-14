# A complete rebuilt spindle motion with a nonconvex initial body

The second [moving-core path](R940-two-moving-convex-cores-can-rebuild-the-entire-free-spindle-disk-with-a-certified-rolling-fillet.md) extends to the full physical interval from $a=1$ to $.66$. The initial closed sphere has diameter exactly $2$ and is nonconvex. Every unsmoothed surface has reach at least $.202$. The prescribed disk, including both marks, has the same first form throughout. At the terminal time the marked displacement is greater than $.63782$ and the two closed images have positive distance modulo rigid motions. Spatial smoothing gives a $C^2$ motion with reach $>.201$, initial diameter $<2.002$ and both strict displacement bounds at the same time. There is one explicit free open patch on the physical return at every time. The induced metric on the entire return is still unconstrained.

## The two solids on the upper interval

For $a=.83+.17t$, $0\le t\le1$, keep $R=.202$, $R_2=.225$, and set $d_1=.60$, $L_1=.802$, $L_2=.427$. Use the original capped spindle $O_a$ of the preceding construction. Define
\[
 K_1=(O_a\ominus B_{.60})\cap
 \{p_x\ge q+b|p_z|,\quad |p_z|\le z_c\},\qquad
 q=-.26+.1952t,\quad b=.29t,\quad z_c=.57-.225t.
\]
The first solid is $\Omega_1=K_1+B_{.60}$. The second solid is $\Omega_2=K_2+B_{.225}$ with the same box-plus-planar-disk construction as on the lower interval. Its exact $(c,d,w_x,w_y,w_z)$ entries interpolate linearly between
\[
 (-.17097910,.32454166,.13724855,.08396036,.09668917),\qquad
 (-.28,.29,.12,0,.10).
\]
As before, inflate the two solids by $R$, take their union and erode it by $R$. All operations refer to world positions.

At $.83$ the original spindle's smallest principal radius is $>.60$. Its inward core has $x\ge-.23$, and its maximal $z$ is $Z(1.03)+d_a(1-a\sin(1.03))-.60<.52$. The last inequality follows by integrating $\sqrt{1-u}\le1-u/2$ in the definition of $Z$. All three extra cuts miss the core there, so the two entire solids coincide exactly at the join. At every $a\in[.83,1]$, $O_a$ contains $B_a$. Indeed $Z(v)\ge\sin v$ and $Z'(v)\ge\cos v$ imply that $a^2\cos^2v+Z^2$ increases from $a^2$ up to the cap. On the cap the center height $Z(1.03)-d_a a\sin(1.03)$ is nonnegative and the distance to the origin continues to increase. Thus $p_0=(-.04,0,0)$ belongs to the uncut inward core and satisfies the three cuts strictly.

For either endpoint the second core is contained in the ball about $p_0$ of radius
\[
 d+\sqrt{(|c+.04|+w_x)^2+w_y^2+w_z^2}\ < .664 .
\]
Convexity of this expression gives the same inclusion throughout the linear interpolation. When $Y$ is a point on the boundary of the first inflated body, its outward normal $n_1$ has $n_1\cdot(Y-p_0)\ge L_1$. Consequently, for the second core nearest point,
\[
 n_1\cdot(Y-\pi_{K_2}Y)\ge L_1-.664>.138-.000001 .
\]
The double-contact threshold in (1) of the preceding rolling proof is less than $.084084$. This proves the strict contact-angle bound simultaneously on all curved portions, plane cuts, rounded edges and vertices of the complete first solid. Both solids contain the centered $.225$ ball. The rolling proof therefore yields a single closed star-shaped $C^{1,1}$ sphere with reach at least $.202$ throughout the upper interval.

## Keeping the entire moving disk

For a point $X$ of the registered spindle with outward normal $N$, check the three strict inequalities
\[
 (X-.60N)_x>q+b|(X-.60N)_z|,\quad
 |(X-.60N)_z|<z_c,\quad
 \operatorname{dist}(X+.202N,K_2)>.427 .
\]
They ensure the inward foot remains in the clipped core and the original exterior center remains outside the second inflated solid. All original positive-disk positions survive on an open neighborhood. On $0\le v\le1.025$ use $\cos v\cos(a\varphi)+.157-.29\sin v\ge0$ for the full hard angular sector. The derivatives of $P=X-.60N$ in $(t,v,\varphi)$ have norm at most $(.51,1.61,1.01)$; the corresponding bounds for $Y=X+.202N$ are $(.40,1.21,1.21)$. Here $\partial_v X$ is unit, $\|\partial_v N\|\le1$ and $\|\partial_t N\|=.17\sin v/\sqrt{1-a^2\sin^2v}<.283$. Direct bounds on $\partial_t X$ follow from differentiating $a\cos v$ and the height integral. In the meridian height computation the absolute second derivative of the integrand is below four on this larger interval, giving error below $.00005$ for 64 midpoint panels. The previously justified $2\cdot10^{-8}$ arithmetic allowances remain additional.

The full check visited 734,168 closed parameter boxes with 642,901 terminal boxes and depth at most eight. The final lower bounds on the three positive margins were respectively $2.05\cdot10^{-8}$, $.00001916$ and $.1569085$. All boxes are accounted for. Compactness gives a uniform open collar for preserving the hard disk under spatial smoothing. Shape continuity follows from the continuous compact convex cores, uniform centered kernels and the same regular offset on both sides of $.83$. Smoothing the signed distances away from that collar as in the preceding result gives continuous spatial $C^2$ families. One may use a time clock flat at the join. [Complete hard-foot check](../scripts/r940_join_the_rebuilt_spindle_returns_to_a_nonconvex_initial_unit_diameter_guard.py) · [Native run 49260588110](https://github.com/Rogerhu12/math-research-public/actions/runs/49260588110).

At $a=1$, $\Omega_1\subset B_1$, and $\Omega_2$ lies in the centered ball of radius $\sqrt{.40^2+.10^2}+.29+.225<.928$. Their rolling union is also contained in $B_1$. The two antipodal points $\pm e_y$ belong to the retained disk. To see nonconvexity directly, put $q=-.0648$ and $Y=(q-.802,\sqrt{.427^2-.1768^2},0)$. The $y$-coordinate is between $.3886$ and $.3888$, strictly less than $\sqrt{.40^2-q^2}$. The two inclined cuts meet here at their core foot $(q,Y_y,0)$. Their normal cone contains $-e_x$; the first inflated boundary thus has normal $-e_x$ at $Y$. The projected second residual is $(-.1768,Y_y,0)$ of length $.427$. The active normals differ. For two interior unit normals $n,n'$ in their angular cone, $X=Y-Rn$ and $X'=Y-Rn'$ lie on the surface, with $n\cdot(X'-X)=R(1-n\cdot n')>0$. A convex boundary cannot have this pair.

The half-chord for the registered equatorial marks changes by $\sin(1.70)-.66\sin(1.70/.66)>.6378249$. The initial sphere contains an open piece of a unit sphere. The terminal boundary contains no such open piece. On the open spindle its two positive principal radii differ, and its tangent polar cap has radius $d_{.66}<1$. On the rounded planar core at the terminal time, a nonplanar face contains a direction of normal curvature $1/.225$ along an outer normal circle. On a true fillet the corresponding signed curvature is $-1/.202$. More directly, along one such normal arc $X=Y-Rn$ a unit sphere center would have to equal $X\pm n=Y+(\pm1-R)n$ for all $n$. The pure pieces and the closed fillet cover the surface; an open spherical patch would meet the relative interior of one of these finitely many pieces. A fillet contact with an endpoint normal belongs to a pure piece, and a strict intermediate normal comes with an interval of the same normal circle. Thus the terminal body is not congruent to the initial body. Compactness modulo translations and orthogonal transformations gives a positive image gap for this pair. Sufficiently small smoothing preserves the gap. A common material parametrization with the given hard disk follows, for example, by extending its registered angular map to the complementary disk along the interval and using the world's single radial surface point. The deformation of the two marked positions is unchanged.

## A uniform physical control on the free disk

Take normals $n=(-\sqrt{1-y^2-z^2},y,z)$ with $.035<y,z<.045$. All three support coordinates of the box have a fixed sign. The support foot of the planar disk is $d(n_x,0,n_z)/\sqrt{n_x^2+n_z^2}$. Thus the $x$-coordinate of the second inflated foot is at most
\[
 c-w_x-.9989d-.9979(.427).
\]
On the lower interval this lies to the left of $-a-R$ by at least $.0265$, as is seen at its two endpoints. On the upper interval it lies to the left of $\max(-a-R,q-.802)$ by more than $.01725$; test the endpoints and the only crossing $t=.0300/.3652$. This entire normal chart on $\Omega_2$ is a free physical patch unaffected by the fillet. Its two positive principal curvatures there are
\[
 k_1=1/.225,\qquad k_2=1/\bigl(.225+d/\sqrt{1-y^2}\bigr).
\]
These follow by differentiating its support function, which here is linear plus $d\sqrt{n_x^2+n_z^2}+.225$. Both principal radii exceed $.202$ uniformly.

Smooth support-function variations compactly supported within the chart give genuine deformations there while preserving the hard patch and the rolling margin at radius $.201$. Indeed one may allocate a small part of the $.225$ parallel radius to the core, then perturb its strictly convex support by a smaller $C^2$ amount. Its inflated normals in the changed chart stay strictly outside the first component by the displayed separation. All other support data and the contact fillet stay fixed. Such variations may depend continuously on time. For example, choose two nonnegative smooth bumps in disjoint ordered $y$-windows. Their first variations of volume and area are $\int\psi\,dA$ and $\int(k_1+k_2)\psi\,dA$. The two weighted averages of $k_1+k_2$ are strictly ordered and uniformly separated over the compact parameter interval, since $d\ge.29$ and $k_2$ strictly decreases in $y$. The implicit function theorem therefore realizes any sufficiently small continuous perturbations of both totals relative to their baseline values on this complete motion. No equality of complete induced metrics follows from these two controls.


## A family in which the actual initial metric can change

On the upper interval let the first inner parallel vary linearly from $.60$ to $d_0\in[.24,.60]$. Keep the old second core at $.83$ and interpolate its five support parameters to a new initial core. Sufficient initial conditions are inclusion of the new second core in the old initial second core, $0\in K_2$, and
\[
 d+\sqrt{(|c+.04|+w_x)^2+w_y^2+w_z^2}<B(L),\qquad
 B(L)=L-T^2/L+\sqrt{L_2^2-T^2}\sqrt{1-T^2/L^2},
\]
where $L=d_0+.202$, $L_2=.427$ and $T=.404$. The same inequality at $.83$ holds from the earlier proof. The left-hand side is convex in the linearly interpolated parameters, while both $-1/L$ and $\sqrt{1-T^2/L^2}$ are concave on $L>T$. Thus the strict inequality holds through the whole interval. It is exactly the sufficient double-contact bound above, using $p_0$ as the first core reference point. Minkowski linearity preserves the inclusion in the original second core at every time, so its previously checked clearance from the whole moving disk remains available.

For the first core write $P=X-d(t)N$. Keep $b\ge0$ linear from zero, and clip the linearly interpolated plane intercept $q$ downward to at most $\min_{\mathcal D}(P_x-b|P_z|)-.0006$. Clip $z_c$ upward to at least $\max_{\mathcal D}|P_z|+.0006$. Both operations depend continuously on time. The first minimum is attained at one of the two side longitudes for some $0\le v\le1.025$ and the second maximum is at $v=1.025$: the parallel curve's tangent scale is positive, and its height derivative is nonnegative. Take initial parameters with strict slack in both cuts, $q<-.04$, and positive $z_c$. Then the formulas keep $p_0$ inside, agree with the original full sphere at $.83$, and preserve the hard points and their entire first form. At the initial end require both solids to lie in the unit ball and require a transverse equatorial intersection of their inflated boundaries with the first foot in the relative interior of the straight core edge where the two sloping planes meet. The first condition follows here from the second-core inclusion. The second is checked directly on the horizontal circle of radius $.427$ about the leftmost point of the second core at $z=0$. The initial sphere again has a nonconvex part, a unit-sphere open patch, and two points at distance exactly $2$. The terminal surface and the hard-pair displacement are unchanged. The lower interval keeps the previously certified construction. This gives a family of complete geometrically admissible motions with different true initial disk metrics. The independent area and volume control described for the original normal window is not needed for this statement.

For example, round the eight initial parameters $(d_0,q,b,z_c,c,d,w_x,w_z)$ to
\[
 (.588261,-.091663,.290128,.382692,-.209253,.247268,.072215,.048412),\qquad w_y=0 .
\]
The second-core inclusion follows from $d+\sqrt{[(|c+.28|+w_x-.12)_+]^2+[(w_z-.10)_+]^2}<.271<.29$. The ball bound is below $.494$, whereas $B(d_0+.202)>.69$. The first hard-foot plane bound has slack above $.026$, and the vertical cap bound has slack above $.030$. The inflated plane is at $x=q-d_0-.202$; the required positive $y$ on the second contact circle is strictly below $\sqrt{(1-d_0)^2-q^2}$. These open inequalities cover the unrounded parameters used in the computation.

Two native banks each tested 55 physical initial choices. Comparing their actual returns to five lower-interval shapes with twelve boundary modes selects the example above. At 37 radial rings the nine-pose massless Dirichlet comparison with the new initial metric has worst discrepancy .18732, against about .1915 for the original geometry. The middle and terminal values are .12758 and .18732. At the terminal time the two screened discrepancies are .13649 and .07451. These finite-mesh measurements do not certify the metric of the free disk. [Initial-shape and full-continuation solver](../scripts/r940_choose_the_true_initial_return_and_its_whole_spindle_continuation_against_massless_and_screened_disk_forms.py) · [Both native banks](https://github.com/Rogerhu12/math-research-public/actions/runs/49262607388).

The complete metric on these particular unchanged receiver paths has a [positive free-registration error floor](R940-the-intrinsic-metric-recovers-the-cross-circle-directions-and-excludes-the-rebuilt-rolling-spindle-motions.md).
