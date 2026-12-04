# Two exact positive Smyth disks with negative outer collars supply the material amplitude before the waist is chosen

**Construction.** There are two reflected exact, rotationally parametrized polar disks with a regular pole, a nonround constant-mean-curvature region of physical meridian radius $1$, and an outer open collar of strictly negative Gaussian curvature. The two disks have the same radial metric. Both fit inside $B(1.43)$ and have strictly disjoint signed normal fibers for every offset in $[-.30,.30]$, including fibers from different disks. Four labels inside the hard disks alone give a material displacement greater than $.877$ under one quarter-turn, after minimization over all of $E(3)$. Thus an extension with $D<2.88$ already has the required material amplitude on these labels. The proposed diameter window uses the quarter-turned reflected bottom placement. The aligned placement is excluded by its inward balls, as proved below. The free waist need not supply the macro-displacement witness.

The two disks are separated pieces of a proposed carrier. The theorem leaves their complete isometric connection, an image-changing motion or genuine moving patch, and the tube and diameter of that connection open. It does not transfer the registered wide-waist solution or any old two-rim optimization.

## Choice of positive disk and an effective comparison

Take the regular $m=0$ Smyth pole equation with $W=w(0)=1/1000$, mean curvature $h=99/100$, and $w_q(0)=0$. With $a$ physical radial arclength and $P$ the circumference radius,
$$
 (qw_q)'=-q\sinh w,\qquad
 a_q=e^{w/2}/(2h),\qquad P=q e^{w/2}/(2h).
$$
A first-zero argument gives $0<W-q^2\sinh(W)/4\le w\le W$ through $q=1.98$. Consequently $a=1$ is reached by $q\le1.98$. At every point of the disk both principal curvatures $h(1\pm e^{-w})$ are positive and less than $1.98$. They differ even at the regular pole. The polar mean, Gauss curvature $h^2(1-e^{-2w})$, and radial metric are exact. [Registered Smyth pole equations and moving-frame convention](R938-the-registered-positive-polar-disk-is-embedded-and-transverse-to-the-thickness-flow-through-a-half-unit-of-meridian.md)

The comparison $W=0$ is a circular cylinder. After choosing the orientation of the pole frame and the origin of the material angle, its upper disk in material Cartesian labels $(x,y)$, $x^2+y^2\le1$, is
$$
 X_0(x,y)=(R\sin(x/R),\,y,\,H_0-R(1-\cos(x/R))),\qquad
       R=1/1.98,\qquad H_0=1.02 .
$$
Take the lower disk by horizontal reflection, with the corresponding labels. A different choice of positive or negative normal for the reflected disk does not affect the signed tube.

To compare $X_W$ and $X_0$ use the same $(a,u)$, the same pole, and a common orthonormal initial frame along each material ray. In the normal-curvature and mixed-curvature entries of the radial frame equation the difference is a vector of norm $h|1-e^{-w}|$: its two angular factors are $\cos 2u$ and $\sin 2u$, up to signs. The tangent plane connection vanishes along these unit-speed geodesics in the radial and unit-angular frame. Variation of constants for two orthogonal frame matrices therefore gives, on each meridian, frame operator error at most $ahW$, and position error at most $a^2hW/2$. Also $e^{-W/2}\le P(a)/a\le e^{W/2}$. These bounds on the two normalized polar columns give $\|DX_W-DX_0\|<.003$ in material Cartesian coordinates everywhere, including the limit at the pole. This comparison aligns an entire disk once.

## Four fixed labels

On each disk choose the two labels $(0,\pm1)$. At phase $\pi/2$ the rolled comparison moves them to $(\mp c,0,\pm(H_0-d))$, where the height sign labels the disk and
$$
 c=R\sin(1.98)<.47,\qquad .70< d=R(1-\cos(1.98))<.713 .
$$
These elementary inequalities follow from the alternating sine and cosine series at $1.98$. Before the shift the four points are $\pm e_y\pm H_0e_z$. For a translation $b$ and $O\in O(3)$, averaging the squared registration errors over the two signs on each disk eliminates the cross terms. The result is bounded below by
$$
 |b|^2+\big|H_0Oe_z-(H_0-d)e_z\big|^2+(1-c)^2\ge d^2+(1-c)^2 .
$$
This remains true if the bottom angular chart is oppositely oriented: the horizontal squared terms on the two disks separately have the same lower bound. The largest registration error is greater than $.878$ for every $O,b$. Each of the two positions at a given label moves by at most $hW/2$ on passing to the specified positive disk, so the four-label lower bound is greater than $.877$ for the actual two disks. The small parameter controls the change from a cylinder with large material displacement. The lower bound is of order one for the specified nonzero $W$.

## A true outward continuation through negative curvature

Use the exact Smyth solution slightly beyond $a=1$ and let $\ell_*>0$ be the minimum of its unit-angular normal curvature on the circumference $a=1$. Prescribe a smooth scalar $K_\delta(a)$ to be the exact donor curvature through $1+\delta/4$, to interpolate by a convex combination with the constant $-\ell_*/4$ through $1+\delta/2$, and to equal that negative constant thereafter through $1+\delta$. Solve $P_{aa}=-K_\delta P$ with the two donor traces. This sets the physical radial metric, with $P>0$.

The Codazzi development in $A=1/\ell,\ B=m/\ell$ for the angular and mixed entries uses only $P,P_a,K_\delta$ and angular derivatives. The initial data are analytic in the angle with $\ell>0$ on a fixed narrow complex strip. The uniform analytic-in-angle existence theorem on a shrinking strip therefore gives a strictly positive radial time determined by the strip and bounds on $P,P^{-1},P_a,K_\delta$. These bounds are uniform for small $\delta$. On a narrower strip $A,B$ remain uniformly close to their initial traces as $\delta$ tends to zero. The frame and position reconstructed on the annulus are single valued since they are registered on the complete initial circle and the Gauss–Codazzi connection is flat. This is an existence width. No numerical value of $\delta$ is certified here. [Full-circle Cauchy development without a derivative of the radial curvature](R938-the-real-quarter-turned-equatorial-band-continues-along-two-whole-developable-annuli-to-explicit-registered-rims.md)

It matters that changing $K$ affects the radial shape entry $n=(K+m^2)/\ell$ directly. At the original rim, freeze $\ell,m$. At $K=0$ the symmetric shape matrix equals its original positive matrix minus $(K_D/\ell)e_a\otimes e_a$; it is positive semidefinite of rank one and still has norm at most $1.98$. On the interval $[-\ell_*/4,0]$ the additional radial entry lies between $-.25$ and zero. All the interpolating matrices have spectrum in $[-.25,1.98]$. The reference $K_D(a)$ varies continuously at $a=1$. With $W$ fixed, the true continued $\ell,m$ therefore give $\|S\|<2.01$ on a sufficiently short whole collar. By further decreasing $\delta$, its position stays within $B(1.43)$, its height remains $>.305$, and $\|DX-DX_0\|<.006$ on the whole upper disk of radius $1+\delta$. Indeed at $a\le1$ the rolled model has height $>H_0-.713=.307$ and norm at most $\sqrt{1+H_0^2}<1.429$, with position error below $.0005$. The seam and all continuations have a common positive-radius angular chart at $a=1$. Reflection gives the corresponding lower estimates.

## All hard-disk normal pairs

Let $b$ be the distance in the material label plane between two points of one disk. Take $2\delta<.01$. For the comparison cylinder, the squared chord is $b^2-(\Delta x)^2+4R^2\sin^2(\Delta x/(2R))$, which is minimized at $|\Delta x|=b$ since $2R\sin(|\Delta x|/R)\le2|\Delta x|$. For $b\le1$ its chord length exceeds $.84b$ (with equality at the same point excluded). The actual length exceeds $.834b$. On the straight material segment between the points the true path length is at most $1.01b$. The normals vary along it at speed bounded by $2.01$ per unit physical length. Integrating the normal component of the tangent from the source end gives
$$
 2\,|N_{\rm src}\cdot D|\le 2.01(1.01b)^2,\qquad
 \frac{|D|^2}{2|N_{\rm src}\cdot D|}>.30 .
$$
The zero-denominator case satisfies the corresponding strict normal-ball inequality directly. For $1\le b\le2.01$, the comparison lower bound $2R\sin(b/(2R))$ is $>.84$, by its two endpoint values. The actual chord is still $>.82$, so it misses both radius-$.30$ tangent balls in either order. Between disks the full vertical distance is $>.610$. The same estimates show that each disk is injective. Taking the scalar product with the chord in a hypothetical equality $X_i+d_iN_i=X_j+d_jN_j$ rules it out for different points and all $|d_i|,|d_j|\le.30$. Curvature $<2.01$ prevents focal points there. These are complete bounds on the supplied pieces, including the negative collars.

The reflected pair can now be used with an unknown waist. The previous [ruled-disk construction](R938-two-rolled-flat-polar-disks-carry-the-registered-macro-motion-on-an-explicit-complete-thick-sphere.md) used different placements, included a planar polar marking patch and examined the sharp short-chord obstruction at its initial height. Here each donor remains genuinely nonround and positively curved to radius $1$, followed by an exact negative-curvature collar. A new mark cannot be borrowed from a planar patch at either pole. A cylindrical or other genuinely transported open piece elsewhere would suffice once the whole carrier is constructed. The [two-pole Fourier theorem](R938-finite-angular-mean-curvature-forces-ambient-rotation-on-a-complete-rotational-sphere.md) applies to any exact closure of these two constant-mean-curvature cores: its remaining region must have unbounded angular spectrum in the *true* mean curvature.

## A quarter-shifted seam specified by two scalar shape traces

An exact developed disk needs no prescribed world waist for the following gluing. Use the orthonormal frame $T=X_s$, $e=X_u/P$, $N=T\times e$, and the sign convention $dN=dX\,S$. Suppose a regular terminal circle $s=L$ satisfies $P_s=0$, and for $\alpha=\pi/2$ its shape entries obey
$$
 \ell(u+\alpha)=\ell(u),\qquad m(u+\alpha)=-m(u),\qquad n(u+\alpha)=n(u).
$$
If $\ell$ has no zeros, the third equation follows from $\ell n-m^2=K(L)$. At a single label choose the orthogonal map taking the shifted frame $(T,e,N)$ to $(-T,e,N)$ of the unshifted frame. Its determinant is $-1$. At the seam the angular equations are $T_u=-PmN$, $e_u=-P\ell N$, $N_u=P(mT+\ell e)$. The three shape symmetries imply identical angular ODEs after this constant map and the sign change. Thus the same map acts as prescribed on every frame. Matching one position adds one translation. Since $X_u=Pe$, this gives one rigid transformation $A$ of the entire rim. On the opposite side set $X^-(s,u)=A X(2L-s,u+\alpha)$. The two positions and both first derivatives agree. The angular and mixed second derivatives agree by differentiating these first traces; the radial second derivatives agree by $X_{ss}=-nN$. This is a complete $C^2$ isometric immersion on the double. A nonzero terminal mixed curvature such as a $\sin 2u$ term is eligible.

If the upper disk preserves the pole's spatial half-turn under $u\mapsto u+\pi$ and has a simple rim, $A^2$ equals that half-turn: the two rigid motions agree on a full frame and a point. The orientation-reversing $A$ fixes its rim centroid. It is a quarter-turn about the half-turn axis composed with horizontal reflection about a plane perpendicular to that axis. Its plane height, the resulting pole spacing, and the contacts of the two actual halves still have to be measured. The same four-label lower bound holds for two quarter-turned disks at the stated pole heights: the horizontal pair on the rotated disk is a rotated copy of the two equal-length comparisons and still contributes at least $(1-c)^2$. For an aligned horizontal mirror the simpler conditions $P_s=m=0$ give the earlier reflection criterion. Neither gluing supplies an image-changing mark without additional geometry.

## The inward rolling balls require the quarter-turned bottom placement

For an embedded closed sphere of reach at least $r$, its enclosed solid contains the radius-$r$ inward ball based at every surface point (use radii increasing to $r$ if necessary). The diameter of a bounded solid equals its boundary diameter, by extending a ray to the boundary. Thus every two inward centers satisfy
$$
 |(X_i-rN_i)-(X_j-rN_j)|+2r\le D .                                      \tag{1}
$$
The horizontal reflection without the quarter rotation does not permit the diameter window used above. The two actual opposite long-axis points on opposite disks first imply $D>2.85$ by the frame comparison, so the target reach makes $r=.285$ legitimate. Their two rolled-model inward centers give $2\sqrt{1+(1.02-r)^2}$. Each true center differs by less than $.0005+r\cdot .00099<.00079$. Adding $2r$ in (1) gives $D>3.04$. Choosing the opposite orientation at a hard piece cannot improve its vertical separation on this pair, since the quoted value already moves each center toward the other. Accordingly the simple aligned placement does not give the proposed $D<2.88$ design.

For the quarter-turned reflected bottom disk, all hard inward balls instead satisfy the diameter budget for $r=.29$. In the model their upper centers are
$$
 ((R-r)\sin(x/R),\ y,\ H_0-R+(R-r)\cos(x/R)).
$$
The bottom horizontal coordinates are interchanged up to signs. Here $R-r<.216$, $|y|\le1$ and $|Z|\le H_0-r=.73$. Any cross-disk pair of centers has length at most $\sqrt{2(1.216)^2+1.46^2}<2.257$. On a single disk the three component ranges are at most $.432,2,.303$, giving length $<2.07$. The two true centers add less than $.00157$ to either model bound. These inequalities are strict and extend to sufficiently short outer negative collars by continuity of position and normal. The diameter of the entire union of the hard inward radius-$.29$ balls is therefore below $2.84$. The connecting annulus must preserve (1) for its own centers and all mixed pairs. Its reach, diameter and common metric still require a construction.
