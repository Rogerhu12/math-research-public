# A positive-width material ribbon joins the real polar elbow to a replacement pole

The common polar frame now contains a continuous piece of surface from the old bent elbow to the relocated unit sphere centered at \(P=(-1.6,.2,4.2)\). The opening is a true two-degree sector of material. The moving screw and its variable-width extension remain exact on the original metric, and the entire added material has one stationary first fundamental form. The two-sided radius is .87 on and between these prescribed pieces. The original negative pole and the replacement positive pole are present together. The original north pole was retained in the [separate two-pole construction with an entire additional disk](R940-a-whole-second-material-disk-is-stationary-in-the-two-pole-frame-and-has-a-fixed-half-cylinder-of-access.md).

## Ribbon and normal coordinates

Write \(O=(2,0,2)\), \(a=|P-O|/2\), \(b=.8a\), \(u=(P-O)/(2a)\), \(Q=(P+O)/2\). Project \(e_y\) orthogonally to \(u^\perp\) and normalize the result to \(v_0\). Set
\[
 v=\cos(.23)v_0+\sin(.23)(v_0\times u),\qquad B=v\times u .
\]
For \(s\in[0,\pi]\), take
\[
 c=Q-au\cos s+bv\sin s,\quad T=c'/|c'|,\quad W=T\times B,
 \quad N=B\cos\theta+W\sin\theta,\quad X=c+N,
 \qquad 339^\circ\le\theta\le341^\circ .
\]
The normal is \(N\). The area element is \(|c'|(1+\kappa\sin\theta)\,ds\,d\theta\), where \(\kappa=ab/|c'|^3\). The principal curvatures in the outward convention are \(1\) and \(\kappa\sin\theta/(1+\kappa\sin\theta)\). They both have absolute value below \(1/.87\).

For \(l\in[.13,1.87]\), the centerline distance of \(c(s)+lN\) equals \(l\). Indeed, with \(\Delta=c(t)-c(s)\),
\[
 |\Delta|^2\ge2b^2(1-\cos(t-s)),\qquad
 \Delta\cdot W=-ab(1-\cos(t-s))/|c'(s)|.
\]
Here \(l\sin\theta>-b^2/a\). This gives a strictly unique nearest station. At either end the same assertion holds for a unit spherical direction \(m\) with \(m\cdot v\le0\) and \(l\,m\cdot W_{\rm end}>-b^2/a\). At the old end the squared-distance difference from that endpoint is
\[
 (1-\cos t)[a^2(1-\cos t)+b^2(1+\cos t)+2al\,m\cdot W(0)]
 -2lb(m\cdot v)\sin t .
\]
Use \(t\mapsto\pi-t\) at the other end. Distances to one compact centerline are 1-Lipschitz. The level \(l=1\) and levels \(1\pm.87\) therefore satisfy the two ordinary rolling-ball bounds and the opposite-center bound. Equality at different levels but at a common nearest station requires the same radial direction; distinct feet on the retained sector cannot realize it.

## Which spherical footprints fit

At the old end \(W(0)=-u\) and at the new end \(W(\pi)=u\). Keep \(m\cdot v\le0\) on both spheres, \(m\cdot u<.69\) on the old one and \(m\cdot u>-.69\) on the new one. The signed radius has slack since \(1.87\cdot.69<1.291<b^2/a\).

The old seam lies between azimuths 219 and 225 degrees and tilts 73 and 76 degrees in the actual polar chart \(m=(-\sin\phi\cos\beta,\cos\phi\cos\beta,\sin\beta)\). At fixed azimuth decreasing \(\beta\) from the seam to zero stays on the \(m\cdot v\le0\) side: \(v_z>0\) and \(m\cdot v=0\) on the seam. The azimuthal unit direction has negative scalar product with \(u\), and \(u_z<.521\). The whole meridional band thus has \(m\cdot u<.69\) and connects to the certified bent elbow at \(\beta=0\). A trim of the earlier north cap suffices. The entire old negative neck and spherical sectors can be kept.

At the new end take \(n=(-3,-7,1)/\sqrt{59}\). The seam has \(m\cdot n>-.02\) and \(m\cdot u>-.36\), while \(n\cdot u>.35\) and \(n\cdot v<-.925\). Normalized positive linear interpolation to \(n\) remains in the three required open bounds \(m\cdot u>-.69\), \(m\cdot n>-.21\) and \(m\cdot v<0\) away from the seam. The minimum denominator on each interpolating chord exceeds .70. Around \(n\) the **whole spherical disk of angular radius \(\pi/3\)** fits, contributing area \(\pi\) before counting any ribbon or transitional sector. This follows by extremizing the two scalar products on that disk: \(m\cdot v<-.12\) and \(m\cdot u>-.64\). Use a small smooth corridor to the disk, keeping the seam's full interior. These are the outward signs of the two actual spheres.

Both spherical ends have tangent plane and normal matching the ribbon along the opening. At the seam their shape operators agree on the circular tangent direction (eigenvalue 1), and their mixed entries vanish. In a common tangent chart the transverse second derivative can be matched by smoothing on a narrow strip. To see the curvature budget, subtract the common value and first derivative on the seam. The piecewise graph is \(C^{1,1}\); on sufficiently small charts its principal-curvature quadratic forms are contained with uniform slack between the same two positive and negative bounds. Convolution by a positive kernel averages its Hessian in that chart. Localize with a cutoff in the transverse variable on a larger scale; its derivative terms times the \(C^1\) approximation error can be made arbitrarily small. A partition along the compact seam adds terms tending to zero in the same way. The result retains the original pieces away from this strip. Nearby feet have the genuine ball inequality by the uniform shape-operator bound in small-slope charts. For separated feet strict uniqueness of station and radial direction gives uniform slack on compact subsets. All changes to the material here occur in the fixed rigid frame, so the resulting metric is exactly independent of pitch.

## All-time mixed certificates

[The directed verifier](../scripts/r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js) checks the entire material sector, with 360 longitudinal boxes and four transverse boxes, against the original moving screw and its variable-width tongue. It uses the actual normal derivatives and the original \(.92\) focal bound. Both coordinate signs of the separation in all three axes are included. All costs use new signed centers from the displayed ellipse.

| Compared pieces | Number of signed material enclosures | Opposite-center distance lower bounds |
| --- | ---: | --- |
| Moving screw and widening over every pitch | 820,800 | 1.74200053 and 1.74200366 |
| Original rigid waist, full retained elbow, negative neck and cap | 56,708 per sign | 1.784046 and 1.74206103 |

The moving comparison takes 124,752 integer bounding-tree visits with zero unresolved pairs. The old and new spherical parts on the same side of an ellipse endpoint use the analytic proof above. The existing certificate for the full relocated spherical disk gives its mixed comparisons with the old material. For the initial inward-center diameter the upper bounds are 6.916804 against the screw, 4.80150 against the widened strip, 6.90268 against the fixed pieces, and 4.51858 within the ribbon. The relocated spherical piece is contained in the earlier unit cap. For a ribbon inward center and a relocated sphere inward center, their distances to their stations are .13 each; the half-ellipse has diameter \(2a<4.224\). This also bounds comparisons with the retained original sphere at \(O\). The old global upper bound 6.91771 therefore remains valid. The protected half-unit ball is a distance greater than 3.15734 from the new ribbon's surface at every pitch. Sufficiently small smoothing preserves the diameter bound 8.6578, the two original marked motions and the protected ball.

For a closed topological realization preserving the protected ball, parametrize the attached flap by a half-disk with its attaching arc as diameter. Shorten the arc slightly near its endpoints. Compress the transverse coordinate by a smooth increasing function equal to the identity near zero. This places the whole flap in a narrow outward collar while remaining inside the original embedded disk. Isotopy extension fixes the old handle and the protected ball. In the narrow collar the old free disk and the compressed flap are graphs over the same tangent strip with matching boundary data. Interpolation to the old free disk outside a slightly larger collar preserves embeddedness and realizes the compressed flap exactly. The inverse ambient isotopy recovers the full flap. Compactness makes these choices uniform in pitch. At the initial time the convex-neighborhood compression keeps the diameter below 8.6578 and fixes the prescribed material and protected ball; taper its time support within the strict neighborhood. The previous packing argument gives one time with both marked and unmarked motion on the closed torus.

The retained handle with this attached extension has one boundary component. The ribbon and the connected piece of the new sphere form a disk attached along one boundary arc of the old meridional band. Thus the free material needed to close the genus-one surface is now a single disk. This construction certifies the prescribed handle and its new extension. A closing disk realizing the full thickness, fixed metric and the required boundary jets remains to be constructed.

Source commit: `9b3fafa870291458ac6758f95ef40c27e2a7219c`.