# Full geometric bounds after locking the actual characteristic rotation

The [spatial and characteristic lock](R634-the-prescribed-characteristic-rotation-on-a-spatially-closed-true-body.md) uses the old middle and only changes $k=u'$ on the far northern end. For this one **true** isometric annulus including its two turning circles, the radial projection is one-to-one, the diameter is below $4.212$, the reach including the outward boundary cones is at least $.127$, and the same rotation about the threefold axis as in the [whole-image bound](R634-visible-rotation-of-the-actual-closed-angle-band.md) gives Hausdorff distance greater than $.2107588$. These assertions hold simultaneously, for the full short-to-long interpolation used to obtain this lock. They apply to the compact bands, without imposing a boundary equation on a hypothetical regular polar cap.

## Uniform change of the northern spatial data

Use the increasing-time frame of the [boundary computation and normal-cone proof](R634-all-proximal-normals-of-the-physical-two-turn-annulus.md) and its fixed vector $a$. All the mirror planes and their axis are unchanged by the new evolution. Below the splice the position and frame have not changed. The old remaining length in time is below $.000921$, the new one below $.00131$ (take the two taper lengths sufficiently small). Throughout both parts $1.44<w<1.728$. Indeed the old root has $w>1.4464$ from the value of $A$ at $h=y=0$ in the cited table, the old upper bound is $1.726$, and $0<u<.392$.

At fixed angle the skew generator in time has norm $\sqrt{P^2+S^2}$, with $P=-c/d$ and $S=s_+s_-/d$. On the old end use $|s_i|<.826$ and $d>.1913$ from the two-leg and spatial estimates. On the new end use $|s_i|<.298$ and $d>.835$ from the simultaneous lock. The respective generator bounds are $5.61$ and $.373$. By integrating from the unchanged cut, the frame at any new point differs from the old terminal frame at the same angle in operator norm by less than $.0058$. The position differs from the old terminal position $X_o$ by less than $.0039$, by integrating the two speeds $w$. In the estimates which follow these two differences also bound the straight comparison of endpoint positions and vectors. At the splice use the [R489 radius bound](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md) and the actual whole-image comparison, giving radius below $2.103375+.000039$. Thus everywhere the radius is below $2.103414+1.728(.00131)<2.106$, as required for the diameter.

In particular the old bound $z_3<-.7809$ gives $z_3<-.764$ everywhere on the new piece, by adding $.0039+2.104(.0058)$. Also $|P|<.357$, $Q<1.198$ and $|S|<.107$ there, giving shape operator norm below $1.1$ after division by the lower $w$. Thus all interior normal layers for $|h|\le.127$ are regular and retain the sign of the support.

## Boundary cones for every new rim

Put $Y=X+yU+hN$ at the new northern turn with $0\le y\le .127$, $|h|\le.127$, and $A=w+yu-hQ$. Then
$$
 A>1.287,\quad |Y-X_o|<.184,\quad
 |Y_\theta-A V|\le\sqrt2(.127)(.357)<.065,\quad
 B=-(z_3+h)A+z_2yP>.72 .
$$
For $B$ we used $|z_2|\le 2.106$. From the old northern row at $y=h=0$ we have
$$
 a\cdot X_o>.4954,\qquad
 a\cdot(X_o\times V_o)>1.7501/1.726>1,\qquad
 X_o\cdot U_o>1.6851/1.726>.976 .
$$
For the last comparison use column eight of the same LF-verified `subdivided full skirt` row. Its exact lower output was $1.6851734545837016$ for the vertical sweep, the expression $(z_1+y)A+hPz_2$, which at $y=h=0$ is precisely $w X_o\cdot U_o$.

These inequalities imply $a\cdot Y>0$, $z_1>.959$ and
$$
 J=a\cdot(Y\times Y_\theta)
 >1.287(1-.184-2.104(.0058))-2.29(.065)>.87 .
$$
The bound $|Y|<2.29$ follows from the radius bound and the two perpendicular displacements. The new circle has the old azimuthal winding one. Indeed the straight segment between $X_o$ and $Y$ at the same parameter stays off the axis by the old lower bound on $a\cdot(X_o\times V_o)$ and $|Y-X_o|<.184$. Strict azimuthal monotonicity now makes it a simple graph throughout. On the unchanged southern side use the original inequalities. The two projected boundaries again lie in disjoint hemispheres. As in the normal-cone proof the signs of $A,B$ and the projected orientation on the intervening annulus prove injectivity at each fixed level.

For the outer northern boundary the height on the sphere at fixed azimuth increases strictly with $h$. Indeed the signed spherical area of the angular and level derivatives has the sign of
$$
 \det(Y,Y_\theta,N)=(z_1+y)A+hPz_2
 >.959(1.287)-.127(.357)(2.106)>0 .
$$
Azimuth followed by axial height is an oriented coordinate system on the nonaxial sphere. This excludes any gap of levels along a fixed direction bounded at both ends by the northern boundary. A gap with both endpoints on the southern boundary is covered by the old decreasing-radius argument on that boundary. The two endpoints cannot belong to different boundaries by their strict hemisphere separation. The unchanged signs of the radial derivatives inside the belt therefore prove disjointness of different levels. Every nearest point at distance below $.127$ on the compact annulus is accounted for in this enlarged normal parametrization, proving the reach bound and the claimed radial injectivity.

Finally, the meridians, latitude comparison, test points and the entire displacement rectangle of the cited whole-image proof are all south of the splice. Their exact data are unchanged. Radial injectivity excludes every new point from the interior of the rectangle's direction image. Applying the same first-exit bound gives the claimed Hausdorff displacement. This is a rigid rotation test. The family of terminal metrics used to find the lock does not furnish a bending at one fixed metric.
