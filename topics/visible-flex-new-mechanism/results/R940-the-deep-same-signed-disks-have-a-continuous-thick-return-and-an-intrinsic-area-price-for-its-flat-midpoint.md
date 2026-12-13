# A continuous thick path between the two deep signed disks, with exact directional lengths and a registration-independent area price

The [two exactly isometric endpoints](R940-two-exactly-isometric-thick-spheres-have-two-same-signed-hard-disks-and-more-than-sixty-six-percent-marked-displacement.md) admit a continuous family of actual closed \(C^2\) embeddings with the **same full two-sided radius \(1.001>D_0/10\) at every time**. The same outward-curved hard disks move rigidly on the two physical caps. The endpoint displacements remain \(>.66500068D_0\) on the labels and \(>.2687488D_0\) in Hausdorff distance modulo rigid motions. In fact every pair of distinct times has positive displacement in both senses.

There is a registration in which the two directional material line elements along meridians and parallels agree exactly throughout the movie. The cross term changes. Even with arbitrary time-dependent registrations and arbitrary static target metric, the midpoint and an endpoint require relative tensor error \(>.0846029\). Moreover the two endpoint images themselves cannot be the ends of **any** exactly isometric \(C^2\)-continuous closed path, even if the registrations of both endpoints are free. The latter follows from an outward elliptic curvature mass and does not use the particular connecting path.

The [world generator](../scripts/r940_move_the_two_deep_hard_disks_continuously_with_an_ordered_full_normal_tube.js) uses the same material rows and angular labels for all requested times, including both endpoints. Run it with e.g. \(\mathtt{0.5\ midpoint.obj}\) for a marked midpoint mesh. Mesh integration is numerical. All tube, displacement and area bounds below follow from the continuous profiles.

## The physical family

Use the radius \(r\), polar angle \(\theta\), bend radius \(b=1.003\), floor radius \(p=.10\), tilt \(T=\pi/2-10^{-5}\), outer cylinder radius \(B=3.139\), blind depth \(h=6.57\) and total depth \(H=8.62\) of the endpoint construction. Write \(a=B-b\), let \(A\) be the true outer radius of the blind branch, and \(L=\sin T\). On \(p\le r\le A\) let \(f\) be the initial inward height; \(f(p)=-h,\ f(A)=0\). Set \(P=f'/\sqrt{1+f'^2}\), so \(0\le P\le L<1\), and extend \(P\) by zero across the two edges. For \(t\in[0,1]\) put \(k=1-2t\) and
\[
 Z_k(r)=-\int_r^A \frac{kP(v)}{\sqrt{1-k^2P(v)^2}}\,dv .
\]
Continue the unchanged little cap graph above height \(Z_k(p)\) on the upper disk. Keep the entire outer shell and lower hard disk fixed. At \(k=1,-1\) the heights coincide with the original two embeddings. At \(k=0\) the annulus is exactly horizontal. The fixed strict inequality \(L<1\) and \(P=P'=0\) at the two seams give continuity into spatial \(C^2\), including the flat collars. The axis and the two genuine hard patches have their original smooth radial graphs.

For an upward graph let \(P_k=kP\) be its signed slope divided by the material meridional stretch. The signed principal curvatures for \(dN\) are \(-P_k'\) and \(-P_k/r\). Both rates on this real annulus equal \(k\) times their initial values. For every \(|u|\le1.001\) its radial normal offset is \(r-uP_k(r)\), increasing strictly because \(|P_k'|\le1/b\). At fixed offset radius the offset height increases with \(u\) at rate \(1/\sqrt{1-P_k^2}\). The unchanged floor bump has the same ordered layers and agrees across its flat collar. Every offset of this cropped top graph is confined to radii at most \(A\). At those radii the other sheet is the bottom plate, separated by \(H-h-2(1.001)>0\); the outer shoulder starts beyond \(A\) and is unchanged on each parallel layer. This proves whole normal injectivity and reach at every time. In particular a curvature bound was not substituted for the cross-sheet check.

For the two exact directional line elements choose an angle change \(\theta\mapsto\theta+\phi_k(r)\), with \(\phi_k(A)=0\) and, up to one overall sign,
\[
 \phi_k'(r)=\frac{\sqrt{1-k^2}\ P(r)}
 {r\sqrt{1-P(r)^2}\sqrt{1-k^2P(r)^2}} .
\]
On the rigid inner disk use the constant angle \(\phi_k(p)\); both endpoint angles vanish. The map on every parallel is a rotation. Directly,
\[
 1+(Z_k')^2+r^2(\phi_k')^2=\frac1{1-P^2},\qquad
 G_{\theta\theta}=r^2,\qquad G_{r\theta}=r^2\phi_k'.
\]
The two hard material disks therefore keep their whole metrics and signed curvatures, and the blind annulus keeps both diagonal coefficients. Its mixed term is nonzero in the open time interval where \(P>0\). The unsheared alternative \(\phi=0\) has the same physical images and gives a pure translation of the upper hard disk throughout. 

## Every pair of times has marked and unmarked displacement

Increasing \(t\) raises the top at each interior radius. The vertical chord between the hard centers changes by at least \(bL^2|\Delta k|\). Indeed, differentiating its height gives absolute derivative \(\int_p^A P(1-k^2P^2)^{-3/2}\,dr\). In each bend of tangent tilt \(\alpha\), \(dr=\cos\alpha\,ds\), \(P=\sin\alpha\), and \(ds\ge b|d\alpha|\). The two bends alone give \(bL^2\). Every best-rigid marked displacement is thus at least \(bL^2|\Delta t|\).

For enclosed volume \(V(k)\), integrating first over the horizontal disk gives
\[
 |V'(k)|=\pi\int_p^A\frac{r^2P(r)}{(1-k^2P(r)^2)^{3/2}}\,dr
 \ \ge\ \pi b\{(p+bL)^2L^2+b^2L^4/6\}>4.3618 .
\]
The radius in the first bend is at least \(p+b\sin\alpha\); in the returning bend it is at least \(p+2bL-b\sin\alpha\). Integrate the sum of the squared lower bounds against \(b\sin\alpha\cos\alpha\,d\alpha\) to obtain the displayed constant. Hence distinct images remain noncongruent for arbitrary placement.

For example, their Hausdorff distance modulo all rigid motions exceeds \(.0073|\Delta t|\) for unequal times. Their areas are below 530: the crude revolution estimate \(2\pi B\) times the meridian length suffices. The outer part has length below \(2a+H+\pi b+1\) (two core bends of radius .0001, their parallel arcs and the straight parts); the blind part has length at most \(p+2(bT+2\cdot10^{-6})+h/L+.001\). If the boundary Hausdorff distance under a placement is \(d<.5\), the solid of larger volume fits inside the outer \(d\)-offset of the solid of smaller volume: the unbounded exterior of the latter offset is connected, disjoint from the former boundary, and contains infinity. This exterior is connected by normal retraction in the tube. The outer tube Jacobian is at most \((1+d/1.001)^2\), so \(|\Delta V|\le 530(1+.5/1.001)^2d\). For \(d\ge.5\) the claimed bound is immediate. These estimates concern the two physical times, independently of which registration is used on the caps.

## The area loss of this return

The midpoint is the rounded convex cylinder dilated by \(b\), up to the two \(10^{-9}\) cap graphs. The rounded core lies in the unrounded one, so their dilations are nested. Convex surface area is monotone under containment (nearest-point projection from the containing boundary onto the contained convex boundary is onto and 1-Lipschitz). Direct straight and quarter-turn areas of the unrounded parallel cylinder give
\[
 A_{\rm flat}\le 2\pi a^2+2\pi B(H-2b)+2\pi^2ab+4\pi b^2+10^{-7}
 <214.046 .
\]
The two small bump areas in excess of their flat disks are covered by the last term using the explicit derivative of the cap graph.

Relative to that midpoint an endpoint gains \(2\pi\int r(1-\cos\alpha)\,ds\). The two bends contribute at least \(4\pi b(p+bL)(T-L)\), by the radius bounds just used. The straight part starts beyond \(p+bL\) and has length at least \([h-2b(1-\cos T)-8\cdot10^{-6}]/L\), by the endpoint smoothing estimate. Its contribution is at least this length times \(2\pi(p+bL)(1-\cos T)\). Thus \(A_{\rm end}-A_{\rm flat}>39.56513\). If both tensors lie in \((1\pm e)g\) under any registrations, the two-dimensional area elements obey the same bounds. Consequently
\[
 e\ \ge\ \frac{A_{\rm end}-A_{\rm flat}}{A_{\rm end}+A_{\rm flat}}
 >.0846029 .
\]
For the last digits use the upper area expression as displayed (less than 214.045713) and the two unrounded lower expressions for area loss. No sampling of a physical metric enters this price.

## An obstruction independent of the route and the endpoint registrations

For a closed \(C^2\) embedded surface take the exterior normal and let
\[
 \mathcal P_{\rm ext}(X)=
 \int_{\{K>0,\ dN\ {\rm positive\ definite}\}}K\,dA .
\]
In a \(C^2\)-continuous family inducing one fixed metric, every point with intrinsic \(K>0\) keeps the sign of its definite second form. The exterior orientation is continuous along the isotopy. Thus \(\mathcal P_{\rm ext}\) is constant. The definition uses only the image and its bounded side, so arbitrary endpoint registrations or ambient reflections do not change this necessary equality.

In the present pair the only strictly elliptic set to change sign is the first bend going out from the inner floor. Its Gaussian mass is \(2\pi(1-\cos T)\) at each endpoint by \(-2\pi\int r''(s)\,ds\). The exterior-oriented \(dN\) on this bend is negative definite at the inward end and positive definite at the outward end. The outer shell and hard patches are unchanged, the second bend is nonpositive in \(K\), and the long straight wall has \(K=0\). Thus the two physical image values of \(\mathcal P_{\rm ext}\) differ by exactly \(2\pi(1-\cos T)>6.2831\). A future exact connection has to alter some physical endpoint data beyond the two already matching hard disks.
