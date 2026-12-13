# An unflattened material crossing with a fixed six-unit compressing loop

**Proved.** The [true radius-offset return](./R940-a-variable-axis-return-through-an-entire-old-arc-with-all-mixed-rolling-tests.md) admits a joint material construction. Keep the entire old meridian **exactly**, with all its prescribed labels, positions and normals, and add a second material loop of length exactly 6 intersecting it once at right angles. They lie on a single moving once-punctured torus continuous in $C^2$. It has all the opposite and ordinary surface-normal rolling inequalities at $.87$, initial diameter below $8.655$, the two strict endpoint marked bounds over $.30D_0$, and one smooth fixed metric with relative Gram error below one ppm on the entire patch at all pitches. The second loop bounds an embedded compression disk varying continuously with the surface.

In the common crossing chart the rectangle $|x|\le .110$, $|q|\le .0028$ has error below $.87$ ppm. The lengths here are measured along the two central parameter lines. No straightening or disappearing planar joint occurs at the crossing. The loop moves on the physical tube and leaves the family of planar anchor circles, which cannot carry the two sets of fixed labels. Free edges still need a thick filling. The compression disk lies on the interior side and is not that filling.

## Normal development of the old curve

Use the notation and the two directed jet windows of the offset return. Let $s$ be the tube-axis arc coordinate, $\theta_0$ the normal angle in a parallel frame, $T$ the unit axis tangent and $P$ the positive unit angular tangent. Let $q$ be signed arc length on the old curve, with zero at the anchor. Take $c(q)$ to be its signed geodesic curvature with transverse direction toward increasing angle. It is independent of pitch and $|c|<.381$ on the relevant interval by the preceding calculation.

Through the anchor draw the unit-speed surface geodesic $L(x)$ perpendicular to the old curve with positive angular component. At every point of this geodesic, start a unit-speed curve in $q$ perpendicular to $L'$ toward increasing $s$ and give it the prescribed signed geodesic curvature $c(q)$ with the same orientation. Write $Z(x,q)$ for the result, $V=Z_q$ for its unit tangent and $W$ for its unit transverse field with $W(x,0)=L'(x)$. Then $Z(0,q)=X(w(q))$ by uniqueness for the initial value problem. This construction only uses smooth ODEs on the tube.

The tube coefficient $\lambda=1-.90D$ is at least $.7336$. In the tangent frame $(T,P)$ the connection rotates a parallel unit field at speed at most $.296/.7336<.404$ on any unit-speed curve, since $T$ only varies with $s$. At zero, $X_s=(1-.90U)T+.90\tau P$, so $|L'(0)\cdot T|<.118$ by the narrow estimates. Consequently the geodesic exists through $|x|\le .115$, with
$$
 |s(x,0)|\le (.118|x|+.202x^2)/.7336<.02215,\qquad
 L'\cdot P>.986 .
$$
The axis length available in either direction exceeds $.02501$. For $|x|\le .1102$, $|q|\le .00281$ we have
$$
  |s|\le (.118|x|+.202x^2+|q|)/.7336<.02491,\qquad
  |\theta|\le (|x|+|q|)/.90+.126|s|<.129 ,
$$
where $\theta$ is the rotating angle relative to the old normal. These estimates apply up to first exit and preclude it. Hence $D\ge .1929\cos(.129)-.1125\sin(.129)>.1768$, giving
$$
                         -.449<K<-.230 .
$$

## The first form including the shear

Write $Z_x=A V+H W$ and $\nabla_x V=B W$. Commuting the first derivatives, and then using curvature to commute $\nabla_q,\nabla_x$ on $V$, gives
$$
       A_q=cH,\qquad H_q=B-cA,\qquad B_q=-K H,\qquad
                   (A,H,B)(x,0)=(0,1,0).
$$
Here $c_x=0$ and $B(x,0)=0$ since $L$ is geodesic. The metric is $(dq+A\,dx)^2+H^2dx^2$. Define $g$ by exactly this system with $K$ replaced by $-.3395$, and use stars for its solutions.

Let $l=.00281$. Twice integrating gives for both solutions
$$
 \sup|H|\le(1-(.449+.381^2)l^2/2)^{-1}<1.000003,\quad
 |H-1|<.000003,\qquad |A|<.001072 .
$$
Subtract the equations. With $\Delta$ denoting the largest difference in $H$ from its model,
$$
 \Delta\le \frac{.1095\cdot1.000003\cdot l^2}{2-(.3395+.381^2)l^2},
 \qquad |A-A_*|\le .381l\Delta .
$$
In the model orthonormal coframe the true coframe differs from identity by an operator of norm at most $\epsilon=\Delta\sqrt{1+(.381l)^2}/.999997$. Thus $2\epsilon+\epsilon^2<.87\cdot10^{-6}$. This compares every direction, including at the intersection.

For injectivity use the ordinary coordinate plane $(s,.90\theta_0)$ in that order, with variables $(q,x)$. The angle between $V$ and $T$ is at most $\arcsin(.118)+.404|x|+(.404+.381)|q|<.166$. Thus the derivative matrix has positive diagonal entries greater than $.77$ and $.98$ respectively, and off-diagonal entries of absolute value below $.23$. Its symmetric part is positive definite. Integration along segments proves injectivity on the rectangle, and the angle never wraps there. Moreover $\theta_x>0$ throughout, since $.90(\theta_0)_x>.98$, $|s_x|<.23$ and $|\tau|<.126$. This identifies the entire intersection with the old curve as $x=0$. All other old feet are disjoint by the mixed test.

## A closed loop of the same length in every position

Write $L$ as a graph $s=f(\theta_0)$ for $|x|\le .115$ and multiply its height by a smooth cutoff in $x$, equal to one through $|x|=.112$ and decreasing to zero before $|x|=.115$ on either end. Continue the graph by zero on the rest of the angle circle. Its total variation is below $.10$. Indeed the integral of $|s_x|$ before cutoff is at most $2(.118\cdot.115+.202\cdot.115^2)/.7336$ and the cutoff adds at most $2(.02215)$. Its length is then below $2\pi(.90)+1.2664(.10)<5.79$.

This curve meets the old line only at the marked crossing. On the geodesic the rotating angle increases through zero. At the cutoff the parallel angle has magnitude at least $.112(.986)/.90$ whereas the correction to the rotating angle is below $.0032$. The cutoff and all the subsequent modifications stay clear of the crossing rectangle. For detail, from $|x|=.1102$ to $.112$ the parallel angle increases in absolute value by at least $.0018(.986)/.90$, while varying $q$ at fixed $x$ in the rectangle changes it by at most $.00281\cdot.166/.90$. The continuation of the uncut geodesic from either end of the rectangle cannot run back into the rectangle either. The positive symmetric derivative argument applies to the segment from any rectangle point to such a point on the $x$ axis. On this convex hull the same angle and Jacobi bounds apply with $|x|\le .112$ and angle allowance $.168$ in place of $.166$. One may work in the wide tube for that argument. Even at $.168$ the off-diagonal bound $.23$ remains valid.

Choose a fixed smooth bump $0\le b\le1$ in $2<\theta_0<4$, equal to one on an interval of length one. Replace the zero height there by
$$
              s=(u/m)b(\theta_0)\sin(m\theta_0)
$$
with a single sufficiently large integer $m$. For $0\le u\le20$ this stays within $.01$ in axis length. The integrand for length on this support is
$$
      \sqrt{.90^2+\lambda(s,\theta_0)^2 u^2
          (b\cos(m\theta_0)+b'\sin(m\theta_0)/m)^2} .
$$
For large $m$ it increases strictly in the integral for $u>0$, because $\lambda+s\lambda_s>0$ uniformly by compact smoothness near the anchor. At $u=20$ even the contribution on the unit plateau is at least $20(.7336)\int_{\rm plateau}|\cos(m\theta_0)|\,d\theta_0>6$ for large $m$. There is a unique smooth choice of $u$ giving total length exactly 6. Hence arc length from the crossing defines a common material coordinate $x\bmod 6$ that extends the coordinates already used. The graph is embedded regardless of the slope. Its surface normal is still the tube radial field.

This loop bounds an embedded disk. In the normal disks of the axis, with polar coordinates $(r,\theta_0)$, set the axis coordinate equal to the final height graph times a smooth function of $r$, zero through $.30$ and one from $.50$ to $.90$. This gives a smooth embedding including the center by normal-disk injection and the regularity of these coordinates. On the annulus $.50\le r<.90$ each point lies strictly in the inward $.87$ ball of its boundary foot at the same angle. For $r\le .50$, the distance to the center of that ball is at most $.50+2(.02215)+.03<.87$. Thus the disk interior misses every foot satisfying the ordinary tests from the loop. It meets the tube transversely at its boundary.

## Thickening both material lines on one domain

Use two abstract strips along the two marked circles with the same $(q,x)$ crossing chart. Away from the fixed rectangle, their widths may be as small as needed, uniformly positive once chosen. The following details ensure compatibility of the material jets.

* Extend the strip in the $x$ direction within the true tube. Along $q=0$ take the unit conormal to the loop in the surface, toward increasing $q$. Continue each of these directions as a unit-speed curve of curvature $c(q)$ for small $q$. This agrees literally with the crossing where the central curve is $L$. Continue the model form at the seam, where it has Euclidean coefficients. Compactness and strict margin give the desired Gram test on the sufficiently thin extension. One can simply use the same model formula with $K_*=-.3395$ on this entire strip. The derivatives at $q=0$ of the actual first form need not be the same outside the crossing.

* Extend the strip in the $q$ direction using the original screw with a change of surface near the crossing. On $x=0$ keep position $X(q)$ throughout. At first use the developed chart slightly past $|q|=.0028$ for sufficiently small $x$. Then taper its transverse jet
$$
                Z_x=A V+H W
$$
to $W$, replacing $(A,H)$ there by $(\beta A,1+\beta(H-1))$ with $0\le\beta\le1$ a smooth cutoff depending on $q$. Do the same to the starred pair. Complete the taper before $|q|=.00281$. These are honest charts on the same tube. Locally compose $Z$ with
$$
 (x,q)\mapsto (d(q)x,q+e(q)x),\quad
 d=\frac{1+\beta(H-1)}{H},\quad e=\beta A-dA
$$
using the old values at $x=0$. Apply the starred version to the model metric. At the seam $d>0$, and the two coframe differences are multiplied by $\beta$ so the same strict estimate holds. Where the starred jet is orthonormal the metric can be interpolated smoothly to $dq^2+dx^2$ off the seam, using a partition in $q$, since they agree on the seam and the width can decrease.

* With the new orthonormal jet, blend the tube chart into a normal geodesic strip along the old curve on the original screw. Do this on two short fixed $q$ intervals just outside the taper, within the latitude range of the tube. Use a smooth convex combination of the two ambient position maps with weight depending only on $q$. The tube chart with the orthonormal jet extends locally that far by the same ODE and reparametrization. On the seam the position and both first derivatives coincide for the two maps. Hence the second form there is their convex combination. Both have strict focal margin at $.87$ by the earlier screw estimates and the tube formula, whose principal magnitudes are $1/.90$ and $|D|/\lambda$. Both the focal margin and the strict one-ppm test persist on a sufficiently thin strip by compactness. Elsewhere the old normal geodesic strip has the original common metric, which agrees to order zero at $x=0$ with the Euclidean form used for the transition. Keep a nonempty open piece of the exact old screw.

The model can thus be chosen smooth. To specify the domain, use a slightly larger closed rectangle within the strict chart estimates, together with thin extensions through the middle of its four sides, joining up according to the two circles. Round the free corners smoothly, keeping the claimed rectangle. All changes of transverse jets and all of the ambient blend can be made strictly past the enlarged rectangle. The thin common domain exists because the margins on the remaining seam curves are uniform. This is an orientable regular neighborhood of two circles crossing once, with alternating branches, hence a once-punctured torus.

For the global tests take the limit as the extension widths decrease, keeping the enlarged rectangle fixed. The limiting set consists of that rectangle and the two labeled lines. Distinct points have strict opposite center inequalities by the [old strict tests](./R940-a-positive-width-material-arm-with-six-terminal-rigid-motion-controls-attaches-to-the-revised-screw.md#the-complete-original-rolling-test-has-returned), the tube projection and the all-latitude mixed test. The preceding intersection checks leave only the intended identifications. For points converging to the same foot there is a common smooth local surface extension with strict focal margin, uniformly by the fixed choices of charts and compact time interval. In orthonormal tangent coordinates at the first point with normal derivative $S$, the squared opposite center distance minus $4R^2$ has quadratic part $|v|^2-R^2|Sv|^2$ for either order, positive uniformly. This follows by expanding the position to second order and using the unit normal identity for its normal component. Thus no violating sequence exists. This proves embedding and the two ordered tests on the actual positive-width object, hence ordinary rolling. It also finishes the disjointness assertion for the disk.

The limiting initial diameter bound is $8.654943$ by the same mixed calculation. The tiny extensions preserve the relaxed strict bound. All old centerline marks retain their actual positions. The [two signed endpoint estimates](./R940-both-entire-endpoint-material-circles-of-the-revised-screw-band-pass-the-ordinary-and-opposite-ball-conditions.md) therefore survive, and the [pitch-packing argument](./R940-an-area-packing-rule-for-unmarked-motion-with-arbitrarily-thin-screw-data.md) is available for any closed completion keeping the open screw part. Nothing here bounds reach against outward conormals of the free edge. A closed completion must still meet the rolling inequalities for all of its added material and the fixed-input refinement requirement.
