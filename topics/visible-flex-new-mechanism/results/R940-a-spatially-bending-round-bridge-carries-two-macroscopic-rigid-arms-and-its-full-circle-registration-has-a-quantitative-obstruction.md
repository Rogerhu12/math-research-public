# A spatially bending round bridge carries two macroscopic rigid arms

A closed \(C^2\) sphere with a genuinely nonplanar moving middle axis has \(D_0<2.687369\), two-sided reach at least .270259, marked motion greater than \(.30732437D_0\) for both rigid signs, and unmarked motion greater than \(.15041819D_0\). Its two capped bent arms move rigidly and their relative directions change. All strain is confined to the middle annulus. One static tensor on the entire sphere gives \(E<.528906\).

There is also a quantitative restriction on **every** round middle annulus joining these two registered rigid arms, even if the new axis, its parametrization, its end directions, every circular material clock, and the radius of each circular section are free. If each original material circle stays a complete normal circle of the new axis, a common one-ppm metric would force the entire registered surface within .00002623 of its original placement after one rigid motion. This leaves changes of the cross-sectional shape or of which material curves form the sections as physical or registration variables for further constructions.

## A concrete spatial axis and both joined arms

The middle is initially a round cylinder of radius \(a=.276\) and length \(L=.71\), with longitudinal axis coordinate \(s\in[-l,l]\), \(l=.355\). On \(0\le s\le l\), let \(f(0)=0,f(l)=1\). Its derivative is constant up to \(l-.006\) and then decreases by a reversed quintic smoothstep to zero. Thus \(0\le f'\le 1/(l-.003)\). The tangent is
\[
 T=(\cos\alpha,\sin\alpha\cos\beta,\sin\alpha\sin\beta),\quad
 \alpha=-.10tf,\quad \beta=.08tf(1-f).
\]
Integrate \(T\) in actual arclength. For any \(t>0\) the full tangent curve lies in no linear plane: it contains \(e_x\) at \(s=0\) and its nonzero transverse projections have different directions. Put \(U=\partial_\alpha T,\ V=(0,-\sin\beta,\cos\beta)\) and \(q=.96tf-\beta\). Rotate the pair \(U,V\) by \(q\) to obtain the actual transverse frame \(n,b\). Each material ring is \(C(s)+a(\cos\theta\,n+\sin\theta\,b)\).

At its far end attach a planar circular bend in the plane of \(T(l),n(l)\). Its curvature rises to \(1/\rho\), \(\rho=.553\), on a .001 quintic ramp, stays constant, and declines on the reversed ramp. The block length is \(1.56\rho+.001\), so its total turn is \(\phi=1.56\). Follow this bend by a straight .92 leg. At the end put a rounded disk of revolution: its meridional turning radius is \(r_c=.2704\), with .0002 easing at each end of the turn, using the straight-to-flat ramps of the earlier Hu cap. This leaves a small flat middle disk. Reflect the right half by \((x,y,z)\mapsto(-x,y,-z)\), simultaneously replacing \(\theta\) by \(-\theta\), to place the opposite arm. At the middle section the position and two-jets match. In fact near zero the transverse tangent component \(T_y\) is odd up to second order and \(T_z=O(s^2)\). The frame's first axial derivatives and its second derivatives have the corresponding mirror parities, as follows by expanding \(\alpha,\beta,q\) with \(f\) linear there. At each other junction the changing curvature and clock speed have both reached zero. The disk is regular in Cartesian face coordinates.

## Complete tube, displacement and a static tensor

Write \(R=.270259\), \(b_*=a+R\). In the middle the axis curvature is at most \((.1+.1\cdot .08)/(l-.003)<.306819\), and any two tangents make an angle at most .2. Two different normal disks of radius \(b_*\) cannot contain the same point \(Y\). Indeed for \(s_1<s_2\), the component of \(C(s_2)-C(s_1)\) along \(T(s_2)\) is at least \((s_2-s_1)\cos(.2)\), whereas \((Y-C(s_1))\cdot [T(s_2)-T(s_1)]\) is at most \((s_2-s_1)b_*\sup|\kappa|\). The first coefficient exceeds the second by .81246. The round middle surface therefore has an embedded normal tube of radius \(R\).

Each arm lies in one plane up to rotation. Fixed offsets in its parallel frame have longitudinal derivative \(J T\), \(J\ge1-b_*/\rho>.01218\), and all tangents lie in a common open half-plane. The ordered planar parallels and the constant binormal coordinate give injective normal disks along that arm, including its straight extension. The rounded cap and flat disk have the two-sided radius \(R\) by their meridional radius \(r_c>R\), the parallel-circle radius condition \(A+R\cos\vartheta<a\), and the end-plane condition \(B\ge R\sin\vartheta\). Here \(A,B\) are the inward and axial advances along the rounding. The latter two inequalities follow by integrating \(0\le\vartheta'\le1/r_c\), with total excess arclength .0002 and \(r_c+.0002<a\). These are the full end-cap tests in the [closed Hu construction](R940-both-ends-of-the-warped-Hu-annulus-admit-a-closed-initial-sphere-with-the-required-diameter-relative-reach.md).

The plane normal to the middle tangent at each junction separates the whole middle normal tube from the attached arm tube. On the middle, take any fixed parallel transverse offset. Its longitudinal derivative has strictly positive component along the junction tangent, and the endpoint disk is precisely in the junction plane. The corresponding derivative on the arm has positive component \(\cos\vartheta\) along the same tangent. At the cap the normal tube stays in the straight-end extension. Also the right junction disk has \(x\ge l\cos(.1)-b_*\sin(.1)>.29869\). On the right bend the horizontal tangent component is \(\cos\vartheta\cos(.1t)+\sin\vartheta\cos(.96t)\sin(.1t)>0\). Thus its whole expanded normal tube stays in \(x>0\); the other arm is in \(x<0\). These separations concern every ordered foot on distinct pieces.

Enclose the initial body about \((0,.924,0)\). For an axis starting at \((l,0)\), replace the eased bend by its angle-parametrized radius-\(\rho\) circular arc, with position error at most .001 since \(ds-\rho\,d\vartheta\) is positive and has that mass. On the arc the squared distance to the proposed center is at most
\[
 l^2+(.924-\rho)^2+\rho^2+2\rho\sqrt{l^2+(.924-\rho)^2}.
\]
The squared norm on the straight extension is convex, so only the far endpoint must also be tested. The full cap lies in a ball of radius \(a+.0002\) around that endpoint: the inward and axial advances satisfy \(A\ge r_c(1-\cos\vartheta)\), \(B\le r_c\sin\vartheta+.0002\), and \(r_c\le a\). This gives the stated initial diameter.

Set \(A_1=\rho\sin\phi+(.92+r_c)\cos\phi,\ B_1=\rho(1-\cos\phi)+(.92+r_c)\sin\phi\). For the same two central polar marks the initial half-chord is at most \(l+A_1+.0012\). At the last time the right mark has
\[
 x\ge(l+A_1)\cos(.1)+B_1\cos(.96)\sin(.1),\qquad
 z\ge B_1\sin(.96)-l(.1)(.08)/4.
\]
The second half is its mirror, so the last half-chord exceeds 1.747913280. Comparing the two marked chords and then comparing the final chord to \(D_0\) gives the two claimed displacements.

In the transverse arclength coordinate, the middle Gram has rows \((J^2+h^2,h)\), \((h,1)\), where \(J=1-a\,\kappa\cdot u\) and \(h=a[q'+\cos\alpha\,\beta']\). On each half, measured in the common signed coordinates, \(0\le h\le H(s)=af'(.96+.08(.1)^2/2)\); the reflection leaves this sign unchanged. Take \(g_{ss}=1+H^2/2,g_{sv}=H/2,g_{vv}=1\). For \(J=1\) the full symmetric relative error of every shear \(0\le h\le H\) is at most \(H/\sqrt{4+H^2}\). To see this, shift the shear origin to \(H/2\); the two endpoint matrices attain the same upper and lower limits, and both determinant inequalities for the intermediate shear are monotone in its squared magnitude. Restoring \(J\) adds at most \(j(2+j)\) to the error, \(j=a\sup|\kappa|\), since the dual squared norm of \(ds\) is at most one. The tensor equals the cylinder metric at both ends, where it extends by the rigid arm metrics.

## An arbitrary spatial middle axis at one ppm

Fix the initial cylinder and rigid arms above. Align the left arm by one rigid motion. Allow the other arm to take any rigid pose. Suppose a proposed joining surface has every complete material circle \(s=\mathrm{const}\) in a plane normal to its own smooth regular centerline \(C(s)\), but with variable radius \(r(s)>0\), arbitrary angular materials \(\varphi(s,\theta)\), and arbitrary center speed \(v=|C'|\). The material clock is positively oriented, after choosing its orientation from the initial or left end. The arms impose exact cylindrical jets at the ends. Suppose both initial and proposed metrics are within \(\epsilon=10^{-6}\) of the same static metric and that the proposed surface has reach at least \(R\). Writing
\[
 \alpha=\sqrt{(1-\epsilon)/(1+\epsilon)},\qquad \beta=1/\alpha ,
\]
the proposed metric lies between \(\alpha^2\) and \(\beta^2\) times the initial metric. Integrating the angular length around a complete section gives \(a\alpha\le r\le a\beta\).

Choose a Bishop-parallel pair on the new axis. For two opposite directions \(u,-u\) held fixed in this frame, let \(\kappa\) denote the curvature vector of the axis per unit center arclength. At the two points set
\[
 V_\pm=v(1\mp r\kappa\cdot u),\qquad S_\pm^2=V_\pm^2+(r')^2.
\]
The last expression is the squared longitudinal speed after subtracting the angular tangent. Equivalently it is the longitudinal Schur complement of the full Gram matrix, so \(\alpha\le S_\pm\le\beta\), independent of the angular clock. On the branch \(V_\pm>0\) let \(\chi_\pm=\arctan(r'/V_\pm)\). The unit tangent and a choice of unit surface normal along the fixed angular direction are \(\cos\chi_\pm T+\sin\chi_\pm(\pm u)\) and \(-\sin\chi_\pm T+\cos\chi_\pm(\pm u)\). Differentiation with respect to \(s\) and the normal-curvature bound give
\[
 |\chi_\pm'\ \pm v\kappa\cdot u|\le S_\pm/R .
\]
The mean \(\chi=(\chi_++\chi_-)/2\) therefore has \(|\chi'|\le\beta/R\). Both angles have the sign of \(r'\), and \(\alpha|\sin\chi|\le|r'|\le\beta|\sin\chi|\). Starting at the left round junction \(\chi=0\). At any station with \(|\chi|=m\), integrate backwards through length \(mR/\beta\), on which the angle has the same sign and absolute value at least \(m-\beta\,(\text{distance})/R\). Since the radius is confined to an interval of length \(a(\beta-\alpha)\), this gives
\[
 1-\cos m\le\frac{a\beta(\beta-\alpha)}{\alpha R},\qquad
 (r')^2\le \frac{2a\beta^3(\beta-\alpha)}{\alpha R}<.000004085 .
\]
This estimate holds up to a hypothetical first zero of \(V\), uniformly in the transported choice of direction. At such a zero the Schur bound would force \(|r'|\ge\alpha\). Thus every \(V\) is positive along the entire bridge. The argument only differentiates the actual tangent to a meridian of fixed Bishop angle; continuous second surface jets along these coordinates suffice, or one may first work with smooth regular axes and clocks.

At any station take \(u\perp\kappa\). Then \(v_{\min}=\sqrt{\alpha^2-\sup(r')^2}\le v\le\beta\), with \(v_{\min}>.9999969575\). Subtract the two Schur entries in the curvature direction. In the material clock coordinates use the off-diagonal entry of the original two-sided window as well. The resulting bounds are
\[
 v|\kappa|\le\frac{\beta^2-\alpha^2}{4a\alpha v_{\min}}<.000003624,\qquad
 |\varphi_s|\le\frac{\beta^2-\alpha^2}{2a\alpha^2}<.000007247.
\]
For the second inequality the mixed entry is \(r^2\varphi_s\varphi_\theta\), while \(r|\varphi_\theta|\ge a\alpha\). These two bounds simultaneously control the rotation of the complete new Bishop frame and the remaining material rotation about its tangent.

Let \(k_0,q_0\) be the two displayed upper bounds before rounding. Integration gives right junction center error at most
\[
 L\max(1-v_{\min},\beta-1)+\tfrac12\beta k_0 L^2<.000003074.
\]
The rigid right arm's rotation angle is at most \(L(k_0+q_0)<.000007718\), by using one material radial direction and the true terminal tangent to determine its entire frame. Every point of the arm lies within three units of its junction center, directly by its fixed length and radius. The middle points have the same partial length bounds, plus radius error at most \(a(\beta-\alpha)\) and angular position error at most \(aL(k_0+q_0)\). All points together therefore move by less than .00002623 in the alignment fixed by the left arm. This contradicts the required macroscopic motion in this entire class. The comparison allows a different space curve at every time and never fixes any end tangent in advance.

The [world and interval source](../scripts/r940_bend_the_whole_middle_axis_of_a_round_bridge_in_space_and_swing_both_complete_rigid_Hu_arms.js) reconstructs all spatial two-jets, both disks, the directed complete bounds above, and finite checks at independent times. [The five physical sections](../computations/20261212-a-spatially-bending-round-bridge-with-two-free-rigid-arms.json) each include 3,332,450 ordered chord comparisons. The largest sampled ratios approach .999479; the geometric inequalities establish the all-time reach.
