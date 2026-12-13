# Both complete meridians pass the signed-center tests on two positive pitch windows

On the [three-pole handle](R940-the-second-convex-meridian-clears-all-three-poles-and-its-compression-disk-stays-on-one-side-of-the-first.md), compare every point on the old \(s=0\) material screw to every point of the second length-8.55 convex meridian. For both orders of interior and exterior centers, the distance is at least \(2R\), \(R=.866\), simultaneously on the two closed pitch windows
\[
 [-.245,-.245+1.802/(24\cdot32)],\qquad
 [1.557-1.802/(24\cdot8192),1.557].
\]
Equality at the prescribed common point is necessary. All noncoincident pairs have strict separation. Both windows belong to the same material family with the same six perimeter-normalized cores. The [wide swept tongue](R940-the-closed-convex-meridian-clears-the-entire-sweeping-tongue-of-the-three-pole-handle.md) and the three polar components already have their separate all-time tests. The old central screw through the interval between the two windows remains to be checked.

## Coordinates relative to the actual contact

Put \(u=w-w_0\), \(T=X_w\), \(M=N_w\), \(Q_\sigma=X+\sigma RN\), \(V_\sigma=T+\sigma RM\). In this section functions of \(t\) and \(v\) are evaluated at \(w_0+tu\) and \(w_0+vu\). Since \(N(t)\cdot V_\sigma(t)=0\),
\[
 d=\frac{N_0\cdot (Q_\sigma(w)-Q_\sigma(w_0))}{u^2}
   =-\int_0^1\!\int_0^t V_\sigma(t)\cdot M(v)\,dv\,dt .
\]
Let \(e,E,N_0\) be the unit top-face tangent, cylinder axis, and anchor normal. Write \(b=.9+\sigma R,\ l=.9-\sigma R,\ p=e\cdot\int_0^1 V_\sigma,\ q=E\cdot\int_0^1 V_\sigma\). The old center has planar coordinates \(x=up,\ y=b+u^2d\) and axial coordinate \(z=uq\). The exact squared distance to the opposite centers of the new meridian is
\[
 z^2+\big(\operatorname{sd}_{K_t}(x,y)-l\big)^2 .
\]
Here the subscript on the core refers to its global pose. For these coordinates the intervals for \(u\) are obtained from either side of the anchor.

Several lower bounds remain accurate even for very small \(u\).

* The core is below the support line \(y=0\). When \(x\) belongs to its actual top segment and \(y\ge0\), its signed distance is \(y\). For the positive old center the same line gives a lower bound whenever \(y>l\), including points whose horizontal projections are beyond the top segment. Thus the squared-distance excess over \(4R^2\), divided by \(u^2\), is bounded below by \(q^2+4\sigma R d+u^2d^2\) in the corresponding cases.
* For the negative old center let \(d_x\) be the horizontal distance to the true top segment, obtained from the exact zero-height vertices of both profiles with their positive clock weights. The distance to its closest top point is \(A=\sqrt{y^2+d_x^2}\). If \(A<l\), a sufficient lower bound for the normalized excess is \(q^2-4R(A-b)/u^2\). It is evaluated using \((A-b)/u^2=(2bd+u^2d^2+(d_x/|u|)^2)/(A+b)\) with a positive enclosed denominator.
* An independent bound on the same line uses the two-order double integral from the [contact proof](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md). Divide \(0\le t\le1\) into twelve intervals. On each diagonal square the absolute oscillation allowance is one half the width of \(T(t)\cdot M(v)\) times the square's area. On each unordered pair of different squares bound the difference \(T(t)\cdot M(v)-T(v)\cdot M(t)\) before summation. This gives a lower bound for either order after subtracting the square of \(e\cdot\int V_\sigma\). At the first latitude cells one may use the already certified width \(1/256\) at radius .87. For a fixed ordered pair the squared center-distance excess is concave in \(R\) and positive at \(R=0\) for different material points, so that result also supplies the required lower-radius margin.

## The rest of the old circle

For the remaining true latitude cells the checker computes the signed distance to the complete projected convex polygon by the integer-grid method used on the material tongue. It also tests an individual unit support direction \(\nu\) where useful. If \(\nu\cdot(x,y)-h_K(\nu)>l\), the corresponding positive difference gives a direct lower bound for the planar term. A numerical choice of direction only selects a witness. Its normalization, the support over the entire vertex list, and the resulting bound are all recomputed with interval operations.

The old meridian table is enclosed from its actual anchor. When a cell is within the indicated fraction of the period, a second integration uses the midpoint remainder for the physical vertical derivative \(\gamma=(1-h^2/j^2)\zeta'\) and the rotation primitive \(U'=-h\gamma/(j^2-h^2)\), with the derivative bounds from the polar checker. In coordinates relative to the anchor the radial term \(r(\cos\phi-1)\) is evaluated as \(-2r\sin^2(\phi/2)\). The normal component uses \(N_0\cdot(N-N_0)=-|N-N_0|^2/2\). Each enclosure is intersected with the existing relative-center table. Passing from the latitude midpoint to the whole latitude cell uses the true derivative \(T+\sigma R M\). The tests of the two windows below needed only value inequalities and the normalized contact inequalities.

## Reproduction

Run the [same directed checker](../scripts/r940_compare_complete_clocked_convex_profiles_to_the_original_screw_and_the_wide_sweeping_material_tongue.js) with argument \(\texttt{initial}\) or \(\texttt{terminal}\). The initial window uses 6,144 true latitude cells with eight integration subcells each. Across the two signs, 1,277 cases passed the normalized contact tests and 11,011 passed the remaining distance tests. The terminal window uses 12,288 latitude cells, with 2,323 contact cases and 22,253 remaining distance cases. Both have zero unresolved cases. The full circle of new meridian points is covered analytically in every test.
