# Two rigid elbows slide on one closed sphere while the area distribution of its pointed metric balls stays fixed

There is a continuous motion of closed embedded \(C^2\) spheres with \(D_0<2.679025147\), two-sided reach at least .270259, marked displacement greater than \(.30570120D_0\) for both signs of rigid motion, and Hausdorff displacement greater than \(.19535831D_0\) after all rigid motions. For **every** \(0<d\le .002\), the distribution of the embedded, pointed intrinsic \(d\)-balls, with the intrinsic distances inherited from the entire surface and the surface area measure, is exactly constant. In particular, this fixes the joint law of both principal curvatures and every local integral obtained by testing these balls. The registered construction has a uniform static-metric error below .463722. Its global negative-curvature regions give a separate obstruction above sixteen ppm under arbitrary re-registration.

## The moving surface

Take the complete \(B_8\) Hu meridian \(\beta(v)=(x(v),z(v))\), parametrized by arclength. Its width is \(w\), its horizontal midpoint is \(b=-w/2\), and its curvature is at most \(25/7\). Use the same two rounded end caps as in the [initial closed Hu sphere](R940-both-ends-of-the-warped-Hu-annulus-admit-a-closed-initial-sphere-with-the-required-diameter-relative-reach.md). Choose
\[
 k=1.39,\quad \phi=1.54,\quad h=.002,\quad B=\phi/k+h,\quad
 a_t=.015+.845t,\quad l_t=.86-.845t .
\]
The right-hand planar neutral axis starts at \((0,b)\) with horizontal unit tangent. It goes straight for \(a_t\), bends for \(B\) and goes straight for \(l_t\). During the bend the curvature rises from zero to \(k\) on an interval of length \(h\) by \(10u^3-15u^4+6u^5\), stays at \(k\), then declines by the reversed ramp. Its angle increases by exactly \(\phi\). The left arm is its mirror. At neutral arclength \(s\) the sweep is
\[
 X_t(s,v)=C_t(s)+(x(v)-b)n_t(s)+z(v)e_z .
\]
The material coordinate runs over the same interval at every time. Each cap attaches in its actual end frame. Each junction has vanishing bend curvature and derivative on the joining side. The unchanged cap's first and second jets agree with the straight tube. These formulas give a continuous family in the \(C^2\) topology, including the middle mirror and the cap charts. All pieces have positive width even at both time endpoints.

## A positive-radius metric law

There are four rigid pieces carrying the two nonstraight bends and the two rounded caps. Between them are three straight cylinders of lengths \(l_t,2a_t,l_t\). Their sum is constant and their shortest is at least .015. For every piece, include in its set of centers the first \(2d\) of each incident straight cylinder. These sets are disjoint when \(4d<.015\). For a center in such a set, the rigid piece enlarged by \(4d\) contains its whole \(d\)-ball as well as the minimizing curves that determine all distances between points of that ball. Indeed a path leaving the enlarged piece through a straight cylinder must cross its axial levels, and unit axial distance is a lower bound for its intrinsic length. A minimizing path between two points of a \(d\)-ball stays in the \(2d\)-ball about its center by considering its nearer endpoint. The same argument applies to the other member of the motion. This gives an actual ambient rigid motion carrying the pointed ball with its inherited distances and area.

Each remaining center lies in a straight product cylinder and is at least \(2d\) from its ends. Its \(d\)-ball, including inherited distances, depends only on its cross-sectional arclength \(v\). All three cylinders have the same cross section and the sum of their remaining lengths is constant. Integrating any bounded Borel test of pointed balls first in \(v\), then in axial length, proves the claimed equality of distributions. It also gives equality for the whole nested family \(0<d\le .002\) at once.

## Global tube, diameter and marked motion

Throughout the enlarged normal strip \(1-\kappa(x-b)>.22963336\) after allowing transverse offsets of size .270259. All tangents of the extended axis share an open half-plane since \(\phi<\pi/2\). At fixed transverse offset its horizontal projection is strictly increasing. At a fixed projected position the perpendicular coordinate of the parallel curve varies strictly with its offset, with derivative \(1/\cos\theta\). For a finite axis the allowed offsets at a given projection form an interval by the two affine endpoint inequalities. Thus the whole extended strip is embedded. The convex sectional offsets are single and the rigid caps close the whole tube by the end-plane inequalities in the [initial cap construction](R940-both-ends-of-the-warped-Hu-annulus-admit-a-closed-initial-sphere-with-the-required-diameter-relative-reach.md), with \(R=.270259<.2704\). This proves the global rolling bound for all times.

For the initial diameter use the ball centered at \((0,.749,0)\). Write \(\rho=1/k\), \(\xi=x-b\), and \(v_0=.749-b-\rho\). Compare the bend with its turning-angle circular arc of radius \(\rho\). The positive measure \(ds-d\theta/k\) has total mass \(h\), so at every point the spatial comparison error is at most \(h\). On the circular piece the squared distance to the proposed center is bounded by
\[
 (\rho-\xi)^2+v_0^2+a_0^2+2(\rho-\xi)\sqrt{a_0^2+v_0^2}+z^2.
\]
This includes the incoming straight portion by convexity of its squared distance in the axial parameter and the corresponding bound at its first endpoint. For the outgoing leg, include its cap through axial extension \(T=l_0+.2704+.0002\). Every transversal cross section of the rounded cap and its flat disk lies in the convex hull of the original meridian. Convexity in the axial parameter and in the transversal coordinates reduces the bound to the end of the circular piece and to the points
\[
 \big(a_0+(\rho-\xi)\sin\phi+T\cos\phi,\
 b+\rho-(\rho-\xi)\cos\phi+T\sin\phi,\ z\big).
\]
The outward 4000-cell computation adds back \(h\) to the resulting ball radius.

Use the two mirrored material points \(x=-w\) on the end rings. Each cap moves by translation with its rotation fixed. The increase in horizontal half-chord is exactly \(.845(1-\cos\phi)>.818981217\). The final half-chord exceeds \(a_1+(\rho+w/2)\sin\phi+l_1\cos\phi>1.862882416\), because the bend's excess advance over the circular comparison has nonnegative horizontal projection. For either sign of rigid motion the largest of the two marked errors is at least the change in half-chord. The final chord and initial diameter give the independent Hausdorff lower bound.

The two principal entries of the material metric on the tube are \((1-\kappa_t\xi)^2,1\). Use their endpoint midrange \(g_{ss}=[1+(1-k\xi)^2]/2\), \(g_{vv}=1\), \(g_{sv}=0\). Taper the correction to the longitudinal entry back to one on the common straight end collars and take the rigid cap metric beyond them. This gives the stated global error by maximizing \(|1-(1-k\xi)^2|/[1+(1-k\xi)^2]\) over the enclosed meridian width. The construction and the outward scalar verifier are in [the rigid-elbow source](../scripts/r940_slide_two_complete_rigid_Hu_elbows_between_straight_sections_and_match_every_pointed_ball_below_a_positive_radius.js).

## Two curvature regions obstruct a single global material registration

Let \(r=.02\). On each bend use two closed axial lines of centers with local bend coordinate \(.043\le s-a_t\le B-.043\), and with transverse \(v=.49\) or \(v=P+.064-.49\), where \(P\) is the complete meridian circumference. Every intrinsic \(r\)-ball centered on these lines is contained in the constant-curvature part of the bend. Its longitudinal distance to the ramps is at least \((.043-.002)(1-1.39w/2)>.0247\), and its transverse arclength varies by at most \(r\). On the first meridian window \(v\in[.47,.51]\), the meridian curvature is \(25/7\). Its normal has horizontal component
\[
 n_x=\cos\big[(v-.064-.15L)/.28\big]>.60,\qquad L=.4\pi .
\]
The second window is its reflection. The meridian angle formula uses the integral of the symmetric \(B_8\) rising ramp, exactly half its width. With \(J=1-k(x-b)<1.395\), the Gaussian curvature on each of these balls is \(K=-k\kappa_\beta n_x/J<-2\).

Intrinsic injectivity extends past \(r\). One may use the injectivity-radius bound \(\pi R\) for closed surfaces with two-sided reach \(R\), from the conjugate radius bound and the shortest geodesic loop alternative with Fenchel's inequality. It also follows here directly on the smooth neighborhood of each line: \(r\) stays inside the unwrapped negative-curvature rectangle, with a convex smaller neighborhood, and no path of length at most \(2r\) can return by winding around the meridian. Thus the intrinsic Jacobi comparison with curvature \(-2\) gives
\[
 |B_r|\ \ge\ \pi r^2(1+2r^2/12).
\]
A ball of radius \(L_0r\) contained in \(K\ge0\) has area at most \(\pi (L_0r)^2\). Only the upper area bound is needed for the latter ball, so a cut locus would decrease its estimate. The comparison continues across the finitely many \(C^2\) joining curves by smooth approximation in \(C^2\), using a smaller radius first to stay in the stated region.

Suppose the two end metrics have a length-bilipschitz correspondence with constant \(L_0\) and \(L_0^4<1+2r^2/12\). The image of every line center then lies within \(L_0r\) of the open negative-curvature set in the opposite surface. Otherwise its \(r\)-ball would map into a ball of area at most \(\pi(L_0r)^2\), even though area can decrease by at most \(L_0^2\). The same assertion holds in reverse.

Only the two bends have negative curvature. Every point with \(K<0\) on a bend has \(v\) within .426 of one of the two selected meridian values: on the rising half the open range with \(\kappa_\beta n_x>0\) is \((.064,.064+L/2)\), and the other half is its reflection. Moving along that cross section at unit speed, then clamping to the selected axial interval with \(J<1.395\), places every negative point within \(.426+.043(1.395)<.487\) of the four lines.

At the initial time the four lines can be chained with jumps below .93. The cross-sectional path between the two lines on a single bend has length .916. The two closest axial endpoints across the central straight are at distance at most \(.03+2(.043)(1.395)<.151\). Each single line is connected. At the final time the two negative bends are separated by the full 1.72 length of the central straight cylinder. Every path from one to the other crosses that cylinder. Since \(.93L_0+2L_0r<1.72\), images of all four initial lines are within \(L_0r\) of one and the same terminal bend. Take a line center on the other terminal bend. Its inverse image is within \(L_0r\) of an initial negative point and hence within \(.487+L_0r\) of an initial line. This gives a path between the two terminal negative bends of length at most \(L_0(.487+L_0r)+L_0r<.54\), a contradiction.

Consequently for any common static metric and any endpoint re-registrations with two-sided spectral error \(\epsilon\),
\[
 \left(\frac{1+\epsilon}{1-\epsilon}\right)^2 \ge 1+\frac{2(.02)^2}{12},
 \qquad \epsilon\ \ge\
 \frac{\sqrt{1+2(.02)^2/12}-1}{\sqrt{1+2(.02)^2/12}+1}>16.66\,10^{-6}.
\]
The negative-ball test is intrinsic and uses the same two physical endpoint images as the rolling and displacement proof. The obstruction concerns their global arrangement even though every pointed embedded ball at the smaller fixed radius has the same law at both times.
