# One hyperbolic metric through both complete crossing geodesics and all four moving walls

**Proved.** On the [sphere with the whole moving middle annulus](R940-the-entire-middle-cylinder-is-one-moving-hyperbolic-annulus-on-the-raised-wall-sphere.md) one can use the **same constant** $K=-\mu^2$ without gaps on a neighborhood of all of the following sets simultaneously.

* The entire equatorial strip $|v|\le.10$, including the passage around both terminal caps.
* The entire inner wall on each arm through $|v|\le1$, from the middle to the terminal cut.
* The whole middle cylinder $|x|\le.10$, including the complete transverse annulus of Fermi half-width $.10$ and circumference greater than $13.94$.

In particular there is one connected common region of constant negative curvature of area greater than $32.8$. The two closed material geodesics intersect orthogonally twice. The independent open pose neighborhoods and longitudinal curvature windows $[4.96\mu,5.04\mu]$ at the two crossings and the positive-area large curvature changes on the transverse annulus can all be retained. The two complete terminal caps outside the indicated strip are still rigid pieces with their own common metrics. Only four disks are left for the common metric.

The full smooth spheres have
$$
  D_0<9.982,\qquad\inf\operatorname{reach}>1,\qquad
  \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.509
$$
with the two displacements at the same last pose. Both arm clocks are available independently. The exact two-end projection test on all initial paths between the marked points and the area form, volume and integrated mean curvature properties are retained. No uniform metric error is asserted on the four remaining interiors.

The two extra difficulties are that a positive longitudinal second form at the middle must turn negative on the outer bend, and the positive longitudinal second form on the inner bend must turn negative before going around the end. We give an exact signed closure along the entire equator and keep the full width at its meetings with the other closed geodesic.

## 1. Coordinates, entry bounds and placement of the sign changes

Use the [two-turn dimensions and smoothing](R940-two-positive-turns-swap-through-a-thick-marked-sphere-with-both-whole-ends.md), Sections 1 and 6, and the [two raised heights](R940-a-unit-height-on-the-moving-inner-walls-of-the-two-turn-sphere.md). On either arm write $m,n$ for the separate outer and inner arclengths measured from the middle outwards, and $d$ for the distance on either final straight measured **back** from the terminal cut. We use the smoothed lengths, which are constant under the arm clocks and arbitrarily close to the respective ideal ones. Their limiting values from the middle to the cut are $T=10.2078$ outside and $M_i=6.2922$ inside. The rounded part of the equatorial curve around the end beyond the cut has limiting length $Q=\pi(1.004)$. The straight leads have lengths $P=.97$ and $L=.78$ before smoothing. Keep the symmetric section smoothing with true vertical products through at least absolute height $1.89$.

On the equator let $u$ be the indicated arclength, changing its orientation when needed. Write the moving frame data in the outward convention as
$$
       C'=T_1,\quad T_1'=p N,\quad E'=\beta N,\quad
                   N'=-pT_1-\beta E .                               \tag{1}
$$
Here $E$ points up in the planar parts. When $u$ is reversed the tangent and the mixed entry $\beta$ both reverse. We use the metric
$$
                 dv^2+\cosh^2(\mu v)\,du^2                           \tag{2}
$$
on the whole equator. We shall specify real data on a closed curve and solve through the indicated heights, with end germs agreeing exactly.

Use the analytic middle preparation of Sections 1–2 of the whole middle annulus proof, for the same small $\mu$ that will be used throughout. Use the extracted horizontal data through absolute axial label $.355$ on both sides of each meeting. Taper the first entry to $5\mu$ by $.36$ as there. These initial geodesics are planar with $\beta=0$. With our choice of accuracy take $4.9999\mu<p<5.0001\mu$. The actual position and frame are the ones extracted at the meeting. The two horizontal arcs are independent pieces of the future closed perimeter.

For the rest of the ordinary arcs use a small positive preparation size $\delta$, fixed before choosing $\mu$. We shall take a short length $w>0$ after $\delta$, then a finite $k>1000(1+2/w)$ and then $\mu$ sufficiently small. Take $w<.001$. Each sign change uses the [exact change of sign on a fixed-height wall](R940-an-exact-change-of-sign-on-a-fixed-height-hyperbolic-wall.md) with $V=2$. Its coordinate interval is $[-w,2w]$ relative to the stated location.

1. On the outer lead place it at $m=.75$, with left curvature $k\mu$ and right curvature $-k\mu$.
2. On the final inner straight place it at $d=.45$, in the direction of increasing $d$, with left curvature $-k\mu$ and right curvature $k\mu$.

Here and below the left and right constant values apply on full end collars of the sign change. Use the same construction on each reflected arm. Along the central leads keep $5\mu$ through $.54$ and join it to $\delta$ between $.54$ and $.56$. Away from these joins and the short sign changes use constant absolute entry $\delta$ on straight parts away from the bend smoothing, using the signs just given. Join it to $k\mu$ next to a sign change by a smooth interpolation in absolute value, constant near each end. For instance use adjoining intervals of length $w$ on either side. This leaves ordinary constant collars of total length greater than $.02w$ at both ends of the sign patch, including the collars of the patch itself. Outside the sign patches and specific pose corrections below, $\beta=0$.

On the rigid terminal curve keep the whole horizontal planar tangent development close to the smoothed original one as follows. Use the original negative signed curvature on its rounded part, modified smoothly near zero so it is at most $-\delta$ and equals $-\delta$ on the two straight portions. This can be done with an $O(\delta)$ change and preserving the upper magnitude bound $.998$, for instance by modifying only where the magnitude is below $2\delta$. Integrate from the original midpoint of the terminal arc with its original frame, into **both** leads through $d=.24$, continuing the same constant data until the next specified change. The whole result has a fixed placement relative to the rigid end, tending to the old one with $\delta$. The original plane of the equator is unchanged.

## 2. Returning to the plane and matching both arm poses

On entering either sign change we must allow for the mixed entry of its true equatorial trace. We put three mixed-entry controls **before** the patch in the chosen integration direction. Use a subinterval of $.58<m<.65$ on the outer central lead and $.26<d<.34$ on the terminal inner lead. The prescribed first entries there are $\delta$ and $-\delta$ respectively. The poses prescribed earlier come from the center on the outer lead and the terminal midpoint on the inner lead. The initial planes are horizontal in both cases. The sign patch can be rigidly placed in the incoming pose by (1).

We arrange that the exiting point is in the old horizontal plane and the exiting $E$ is again vertical. These are three scalar constraints, taking the horizontal components of $E$ and using its upward orientation. Let $\beta=\mu\sum_{j=1}^3 c_j\varphi_j$ on the control interval, with smooth bumps $\varphi_j$ supported at three distinct sites. As in Section 3 of the [negative-wall proof](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), divide the residuals by $\mu$. The linear response at $\mu=0$ consists of the two components of infinitesimal rotations about the tangents and the vertical translation moment. Three distinct tangents to the circle of nonzero fixed curvature $\pm\delta$ give rank three. Indeed an affine dependence would make their three lines concurrent in the projective plane, which is impossible on a nondegenerate circle. Narrow smooth bumps retain the rank.

For precision on smallness, use the incoming planar frame at the control interval to measure all three errors. Their divided limit at $\mu=0$ is affine in the $c_j$, since all mixed entries are $O(\mu)$ and the first entries outside them alone keep the curve planar. The constant term is bounded by $Cw$ independently of $k$ and small $w$. The sign change has length $3w$, mixed-entry magnitude at most $2\mu$, and all downstream lever arms in the residual have bounded length. The rank and inverse bound for the response of the three fixed bumps are uniform for small $w$ with $\delta$ fixed. Changing the exit origin only adds linear combinations of the two rotational rows to the translation row. In particular the same bound applies as $w\to0$ in the planar limit. Choose $w$ so small that the limiting solution has $|\sum c_j\varphi_j|<.01$. Fix $k$ and use the implicit function theorem at small $\mu$ to return all three errors to zero with $|\beta|<.02\mu$ on the control intervals. Smooth extension of the divided equations here follows from (1) and the smooth scaled sign-change data. In the incoming frame the equations do not involve the absolute pose of the analytic central preparation. All these choices are static in their respective end frames.

The remaining outer and inner joins are planar, with positive inward turning of the planar tangent between the two straights. On the moving arcs use the signed curvatures from Section 6 of the two-turn proof, with the small constant magnitudes continued on the straights and a smooth lower bound $\delta$ in magnitude near the joins. The signs relative to the outward normal are negative on the outer bend and positive on the inner bend. Both end poses of each arc differ from their smoothed originals by $O(\delta)+o(1)$ as $\mu\to0$, for the fixed short intervals. The two positional and one angular errors can be removed by the three planar controls of that proof. They have uniform rank by the noncollinearity of the three limiting join positions, with supports just inside the two turns near their start, mutual join and end. Their corrections can be taken small enough to preserve the signs, the curvature bound $.998$ and the lower bound $\delta$ there, since the supports are inside the bends. Indeed the limiting largest magnitude on an inner bend is $1/(3.25/1.605-1.004)<.981$, and the terminal rounded part is below $.997$. Use supports within $.015$ of the joins in parallel arclength and a sufficiently close fixed smoothing. The correction depends smoothly on the arm clock.

This closes both ends of both arms at the level of full equatorial frame and position, including the germs by ordinary integration from the matches. The two terminal curves remain rigid and the central portion remains stationary at this stage. The full equator is a true closed material geodesic once the strips are attached.

## 3. A single value of the Gaussian curvature

On each ordinary signed arc solve (2) from the data just prescribed, reversing the normal if necessary so the first entry is positive. At its ends in the sign patches use the constant germs. In the notation of [the fixed-width proof](R940-fixed-width-for-oscillating-curvatures-on-the-intersecting-closed-annuli.md) put $z_\pm=\mu W_\pm$. For the initial ordinary data
$$
                 z_+>0>z_-,\qquad
              \mu/.998\le |z_\pm|<.203 .
$$
Indeed $|z_\pm|=|\beta\pm\mu|/|p|$ up to interchange of the signs. The smallest magnitudes of $p$ away from the sign patches are near $5\mu$ at the middle, or at least $k\mu$ in the joins to the patches. The mixed corrections are on parts with $|p|=\delta$ so that $.98\mu/\delta$ is well above the lower threshold. All ordinary initial data can be extended by constants at the ends. Through $|v|\le2$ the scaled quantities change by $O(\mu^2)$ along their respective characteristics. Section 1 there therefore gives smooth solutions with
$$
            \mu/.999<|z_\pm|<.204,\qquad |\text{speed}|<.204 .
                                                                    \tag{3}
$$
The first signed magnitude is at most $.999$, the mixed magnitude below $\mu$ and the third entry has magnitude at most $.204\mu$, everywhere on these ordinary solutions. In particular the shape margin is strict with room uniform as $\mu$ decreases. The full solution on each sign patch has strict margin too by its $O(\mu)$ estimate.

At a constant end germ with $|p|=k\mu$, the explicit constant solution has speeds below $2/k$ for small $\mu$. The ordinary solution agrees there on a smaller interval through the full height by uniqueness, since $4/k<.002w$. For this comparison the speeds of the explicit solution suffice. In the difference equations use those speeds on the left, with the speed differences multiplying bounded derivatives of the ordinary solution for each fixed $\mu$. This is the same comparison as for the exact sign-change proof. We thus attach (2) with **no** metric change or jump. The initial geodesic and full frames agree, so the immersions agree on the overlaps by vertical integration. This proves a periodic solution on the entire equatorial strip. In particular the mixed entry on a sign patch never has to be divided by the first entry at its zero.

The new ordinary solutions at the two crossings still agree with the stationary transverse annulus as in Section 2 of its proof. The domains for extraction and return fit within the old initial interval $|x|\le.355$ by (5) there. For later use they also retain the strict absence of straight segments on $|x|\le.31$, $|v|\le1.075$. In fact
$$
                     .31+.204(1.075)<.54 .
$$
Thus the stationary horizontal solution there is exactly the solution of the local extension by $5\mu$ used in that proof. Its analytic approximation was chosen close enough at fixed $\mu$ for the local straight-segment test.

The equatorial solution is stationary through the necessary part of the central leads in the baseline, and rigid through the terminal cuts and a fixed buffer. The variable controls and the moving turns are separated from $|x|\le.48$ on approach to the middle and from $d\le.12$ on approach to the terminals by more than $.204(2)$. The incoming data including poses are fixed in the stated frames, the sign changes themselves have fixed poses in those frames, and ordinary finite propagation suffices. The same reasoning applies on the actual rounded terminal pieces. At the fixed buffers one can make the equalities on open neighborhoods.

## 4. Placement, controls and the tests

First insert these stationary-center solutions in place of the two-turn products, keeping the real equatorial chart on both walls and caps through $|v|\le1.075$. Retain also the straight equality wedges of Section 4 of the raised-wall proof. These use the two heights $h_o=.10,h_i=1$ and the same heights $H-h_o,H-h_i$ left on the vertical portions until the shoulders. Near a rigid cut one can use its full fixed neighborhood as in that proof. More explicitly the limiting heights required at the nonrigid edge of the rigid buffer, for example at distance $.12$ into a lead from the terminal cut, are no greater than
$$
          \max_{h=.10,1}\big(h+(1.91-h)(.78-.12)/.78\big)<1.78 .
$$
At the middle one can use the stationary portion through $.48$ including the full central cylinder. The limiting wedge heights at $.48$ are at most
$$
                   1+.91(.97-.48)/(.97-.10)<1.52 .
$$
Hence there is space to keep the chart through open neighborhoods of all the needed wedge portions, tapering back to the smooth two-turn surface before absolute height $1.89$. Use smooth cutoffs with fixed buffers for positions. For the real annulus and its interpolation use the whole middle construction through $|x|\le.107$ and taper back by $.114$, inside the stationary center, with the original chart change there. In particular the equatorial solution and the annulus coincide on the entire part needed through $|v|\le1.075$. This is one metric of curvature $-\mu^2$ in both descriptions. Only commonality, without that curvature requirement, is needed for the higher parts of the rigid terminal caps and of the stationary buffers.

For completeness, the closeness needed for this placement and the integral corrections follows without any estimates on large derivatives of the second form. For each fixed section smoothing let $\delta$ be small, choose $w,k$, then take $\mu$ sufficiently small. On the equatorial initial curves the frame and position converge uniformly to the intended ones in this successive choice. This follows from the integral form of (1), since the changes on the straights and the pose corrections have vanishing size, and the short sign changes have $O(\mu)$ entries for fixed $w,k$. Throughout the vertical charts the derivatives of the frame in $v$ are bounded by a constant times the mixed and third entry magnitudes, which tend uniformly to zero. The position and first jets hence approach the original products. The second derivatives are uniformly bounded by the fixed chart metrics and the shape bounds. The central annulus converges in two derivatives as proved in Section 2 of its construction. In all cutoffs the second form is a convex combination up to $o(1)$, since first jet differences multiply the cutoff derivatives. Together with compact separation on longer chords this retains reach strictly above one by the short graph argument of the whole middle proof.

The original three corrections per disk remain available. In particular the outer lead site at distance $.36$ from the terminal cut and absolute height $1.60$ can be left unchanged. The required outer wedge there reaches only $.10+1.81(.78-.36)/.78<1.08$, and the two other sites are on the rounded part of the bend. With fixed cutoffs away from those sites one again gets convergence of all three integrals, including integrated mean curvature by integration by parts with coefficients frozen at the original first jets. This argument is made for a fixed smoothing before taking the accuracy needed for that smoothing. The small corrections and relative area registration therefore work just as in the raised-wall proof. The strict diameter and displacement margins remain.

The baseline comparison on the actual initial paths is obtained in exactly the same manner as for the raised heights. The ideal equality paths have larger neighborhoods with a common metric. The changes here retain them, including the rigid and stationary buffers. First jet convergence and the shape bounds suffice to fix a sufficiently close baseline with the exact projection inequality and all equality paths straight in the target inside those neighborhoods. No displacement or angular price is modified in the limiting test. In particular the cutoffs between distinct metrics at greater height cannot introduce new equality paths in the limit.

Now take the active crossing controls of Sections 3–4 of the whole middle proof, including, if desired, the oscillations on the four short intervals in its transverse profile. The horizontal changes start within $|x|<.014$ and return the full exterior poses there. At fixed sufficiently small $\mu$ the same speed bound $.204$ holds for these data and solutions by (6) and the estimates there. The active horizontal changes through $|v|\le1.14$ are confined to $|x|<.25$. They do not meet the new mixed corrections or the sign patches. Thus we may keep those changes through $|v|\le1.075$ and taper only the active position changes back to the baseline before $1.14$. Use the full active transverse annulus and its cutoff through $.107$ and $.114$ as before. The two solutions agree on the whole required overlap by Section 3 there. The joint limit of small pose neighborhoods and large frequencies gives first jet convergence to the fixed stationary baseline and strict shape bounds by the same weak convergence proof. The true annular width and the assigned wall heights do not depend on frequency.

The support argument of Section 5 of that proof still applies. In detail no nonconstant straight equality path can have a central endpoint or a low endpoint with absolute axial world coordinate at most $.28$, by the absence of straight segments in the true annulus and in the actual horizontal neighborhood verified above. The other endpoints must be on the same side of the middle plane and their straight segment stays beyond $.28$ in absolute axial coordinate. Thus it misses the moving support through $.25$ and the remote corrections are already outside the baseline common neighborhoods. A constant limit path has the fixed larger common neighborhood of its endpoint. This proves the same exact two-normal inequality for all initial paths by the compactness and transport argument before final relative registration. Integral corrections on the free disks preserve all the properties stated in the theorem.

## 5. Area and the remaining boundary data

The equatorial coordinate has limiting period $2(T+M_i+Q)$. Count the whole width $.20$ there and both extra heights $.90$ on each inner wall. Add the transverse annulus on the middle cylinder, subtracting the part already counted. On $|x|\le.10$ the overlap has limiting area $.20(2+.20)=.44$. Indeed it uses the same wall coordinates $x,v$ on those vertical parts. Both densities in the Fermi charts approach one. The lower limit obtained from these assigned subsets is at least
$$
       .40(T+M_i+Q)+3.60 M_i+.20(13.94)-.44>32.8 .
$$
All widths have open buffers. The true area is therefore greater than $32.8$ for the stated sufficiently close choices. It is constant under every motion because the metric is common.

In particular the two actual geodesics on the sphere bound four regions, each with two right-angle corners. Gauss–Bonnet gives signed Gaussian curvature integral $\pi$ in each such region at every phase. In order to complete a common metric the unassigned disk in each region must account for $\pi$ minus the signed integral on its assigned portion, including the negative area just obtained and the rigid terminal data. Neither this identity nor the common negative metric around both generators supplies the four missing fillings.
