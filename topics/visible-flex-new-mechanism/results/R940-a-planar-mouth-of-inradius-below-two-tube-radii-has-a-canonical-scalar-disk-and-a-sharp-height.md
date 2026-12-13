# A planar mouth smaller than two tube radii has a canonical scalar disk and a sharp height bound

Let \(\Sigma\subset\mathbb R^3\) be a connected closed embedded \(C^2\) surface of reach at least \(r>0\). An embedded planar Jordan rim \(\Gamma\) has bounded plane disk \(B\), plane normal \(e\), and true surface normal \(N=e\) along the whole rim. Choose this global coorientation on \(\Sigma\). Let \(d(x)=\operatorname{dist}(x,\Gamma)\) and \(a=\max_{\overline B}d\). With \(P=\mathbb R^2\times\{0\}\) and \(a<2r\), the true material on the **bounded projected side** of the rim is an entire disk. This holds at every genus. Writing \(\zeta\) for a scalar on the plane disk gives a canonical physical parametrization, including in regions where the surface itself may cease to be a vertical graph. Its maximum absolute height satisfies
\[
                       H\le 2r-\sqrt{4r^2-a^2}.                         \tag{1}
\]
The height bound is sharp. A smoothed example with \(a<2r\) gives two exactly isometric closed endpoint spheres, a continuous thickness-preserving motion between them, initial diameter \(<6.496r\), marked displacement \(>.303D_0\) and positive unmarked displacement at the same endpoint.

## A signed-distance equation on each vertical line

Write \(s\) for signed distance to the **whole** surface with positive normal \(N\). At \(x\in B\) solve
\[
                        s(x+\zeta e)+\zeta=0.                           \tag{2}
\]
The left side as a function of \(\zeta\) is nondecreasing by the global 1-Lipschitz bound. For \(b=d(x)/2<r\), a nearest rim point \(q\) has \(s(q\pm be)=\pm b\). At the two respective ends of \([-b,b]\) the left side is therefore nonpositive and nonnegative in increasing order. All roots in this interval lie in the open normal tube. If the derivative \(1+N(p)\cdot e\) vanished at such a root, its nearest surface foot would be \(p=x\) with \(N(p)=-e\). The two oppositely signed centers \(p-r e\) and \(q-r e\) would then have separation \(d(x)<2r\). These centers belong to opposite sides of the same closed embedded surface and have distance at least \(2r\). Thus the root is transversal and unique, also among all real roots by monotonicity. At the rim it is zero. The implicit function theorem yields a \(C^2\) scalar up to the rim with
\[
 |\zeta(x)|\le d(x)/2,\qquad t=N(p)\cdot e>-1,\qquad
 p=x+\zeta(x)(e+N(p)).
\]
Here the signed-distance function is \(C^2\) on the open tube of a \(C^2\) surface.

The graph \(x+\zeta e\) has normal parallel to \(e+N\), transverse to the true normal \(N\). Nearest-point projection therefore immerses this graph in \(\Sigma\). A foot \(p\) determines \(\zeta=(p\cdot e)/(1+t)\) and then \(x\), giving injectivity. An interior foot cannot lie on \(\Gamma\), since a normal at the rim is vertical. At the rim the differential in the plane is the identity. The interior image is relatively open and relatively closed in its component of \(\Sigma\setminus\Gamma\), by the inverse function theorem and compactness of the closed source disk. It exhausts this component. The image is an embedded closed disk, and the local two sides at its boundary give the asserted choice of material side.

## Normal, metric and curvature in the plane coordinates

Set \(v=\nabla\zeta\), \(c=2/(1+|v|^2)\) and \(S_\zeta=D^2\zeta\). Differentiating (2) gives \(N_h=-(1+t)v\), hence \(1+t=c\) and
\[
  N=(-cv,c-1),\qquad p=(x-c\zeta v,c\zeta).
\]
Let \(\mathcal R=I-(e+N)\otimes(e+N)/(1+t)\) be the orthogonal reflection carrying \(e\) to \(-N\). Identify plane vectors with their horizontal three-dimensional lifts. Direct differentiation gives
\[
 dp=\mathcal R(I-c\zeta S_\zeta)\,dx,\qquad
 dN=-c\mathcal R S_\zeta\,dx,\qquad
 G=(I-c\zeta S_\zeta)^2.                                               \tag{3}
\]
The sign of each eigenvalue of \(I-c\zeta S_\zeta\) is positive by continuity from the rim and the immersion already proved. More generally \(I-c(\zeta+\lambda)S_\zeta\) is positive definite for every \(|\lambda|<r\), by the true nonsingular normal tube and continuation in \(\lambda\). These give local focal tests for a design in scalar coordinates. Interactions with every other foot of a proposed closed surface still require global control. A comparison of (3) between poses in these coordinates is a material comparison when the canonical plane coordinates have been registered as the common labels.

For either \(\sigma=\pm1\), compare the true centers \(p+\sigma rN\) and \(q-\sigma re\). Their separation vector is \(x-q+(\zeta+\sigma r)(e+N)\). Average the two squared inequalities with weights \((r-\sigma\zeta)/(2r)\). The mixed term vanishes, and the squared coefficient averages to \(r^2-\zeta^2\). Thus
\[
    d(x)^2+2(1+t)(r^2-\zeta^2)\ge4r^2,\qquad
    (4r^2-d(x)^2)|v|^2+4\zeta^2\le d(x)^2.                            \tag{4}
\]
In particular the actual world height is at most \(2|\zeta|\le a<2r\). At either positive or negative extremum of the height the normal is vertical and, since \(t>-1\), equals \(e\). Its horizontal projection is exactly its own scalar coordinate \(x\). Choose the opposite signs of the two ball centers at this point and at a nearest \(q\) so their vertical separation is \(2r-|p\cdot e|\). The squared center separation gives (1).

For \(a<\sqrt3\,r\), the world surface is also an ordinary vertical graph. Indeed \(x\in B\) has \(|s(x)|\le\sqrt{r^2+d(x)^2}-r<r\) by the two rim centers. Its foot cannot have horizontal normal. Otherwise that foot and its two centers would lie in \(P\), with each center at planar distance at least \(\sqrt3\,r\) from every rim point. The segment between these centers contains \(x\), and every point of it is within \(r\) of an endpoint, so it cannot cross the rim. Both centers would lie in \(B\), contradicting its inradius. The foot normal therefore has strictly positive vertical component throughout. The projection of \(B\) to \(\Sigma\) is an embedding by transversality and uniqueness on each normal line. It exhausts the same real disk. Orthogonal projection of this disk back to \(P\) is locally orientation preserving, with Jordan boundary of degree one, so it is a single graph over \(B\).

## Approaching equality inside a closed surface with a full tube

Normalize \(r=1\). In a disk of radius \(a<2\), take a radial cap with two successive meridional arcs of equal radius \(R>1\). Its outward downward slope angle increases from zero to \(\theta\in(0,\pi/2)\) and decreases to zero. Then \(a=2R\sin\theta\) and the rise above its planar mouth is \(H=2R(1-\cos\theta)\). Keeping \(a\) fixed and taking \(R\downarrow1\) tends to (1).

For a smooth realization let \(u\) approximate the tent \(\min(t,2-t)\) on \([0,2]\), stay linear near zero, vanish on a small terminal interval, and have \(0\le u\le1\) and \(\|u'\|_\infty\le1+o(1)\). One can shorten the tent by a small amount at its right end and smooth its corners to obtain this. Use angle \(\gamma u(t)\), \(-\theta\le\gamma\le\theta\), and constant arclength element \(L_\gamma dt\), where
\[
     L_\gamma=a\bigg/\int_0^2\cos(\gamma u(t))\,dt.
\]
The radial coordinate increases strictly from 0 to \(a\). Integrate the signed height derivative \(-\sin(\gamma u)\) with height zero at the rim. The initial arc is spherical at the regular pole, and the terminal collar is exactly planar. For the tent the maximum curvature bound uniformly in \(\gamma\) is \(2\sin\theta/a=1/R\). Sufficiently small smoothing leaves a uniform strict bound below 1. The circular principal curvature is also bounded by the meridional supremum because \(|d(\sin\alpha)|\le\|\alpha'\|_\infty d\rho\) in arclength and \(\sin\alpha(0)=0\). Opposite values of \(\gamma\) give reflected height graphs with identical marked first fundamental forms using the same horizontal material coordinates. The complete intermediate family is \(C^2\)-continuous.

On a normal layer \(|\lambda|<1\) of the cap, the radius is \(\rho+\lambda\sin\alpha\). It increases strictly from 0 to \(a\), with arclength derivative \((1+\lambda\alpha')\cos\alpha>0\). At fixed radius the layer height increases with \(\lambda\) at rate \(1/\cos\alpha\). Thus all cap layers are single-valued and ordered, inside the cylinder of radius \(a\).

For the true macroscopic pair use
\[
 R=1.00001,\quad \theta=\pi/2-.015,\quad
 a=1.9997950019\ldots,\quad H=1.9700208249\ldots.
\]
Round the edges of a solid circular cylinder of core radius \(C=2.01\) and core height \(k=2.005\) smoothly and convexly from the inside, leaving its flat end disks of radius \(2.005\) and its extreme heights intact. Such a rounding can be made by a monotone tangent-angle interpolation at each corner of its meridian before revolution. Take the parallel body at distance \(b=1.001\). Its boundary layers at signed distances \(|\lambda|<1\) are the boundaries of the nested convex sets given by the same core plus \((b+\lambda)\) times the unit ball. At horizontal radii \(\le a\) only the two flat end disks occur on any such layer. Replace the upper one on \(\rho<a\) by the smooth cap. The new upper layers fill exactly radii up to \(a\) and join their own flat collars. Even for the downward cap the height separation between its surface and the old flat bottom exceeds \(k+2b-1.971>2.036\). Thus the two entire normal-layer families over these radii are disjoint. Away from the cap the original convex parallel layers give global injectivity. Every pose is a closed embedded sphere with reach at least 1, since two nearest feet at distance less than 1 would contradict this normal injectivity.

For clarity the positive initial cap pays the following full diameter. Two old feet cost at most \(2b+\sqrt{4C^2+k^2}<6.49427\). Two cap feet cost at most \(\sqrt{4a^2+H^2}<4.459\) before the small smoothing. To an old foot, add \(b\) to the largest distance to the old core. On the first arc this is bounded in total by \(b+R+\sqrt{C^2+(k+b+H-R)^2}<6.457\). On the second arc the square before adding \(b\) is bounded by
\[
      (a+C-R\sin\alpha)^2+(k+b+R-R\cos\alpha)^2.
\]
Its maximum on \([0,\theta]\) is at an endpoint by concavity of the positive linear combination of \(\sin\alpha,\cos\alpha\) in its expansion. The common arc endpoint was covered by the first bound. At the rim the total is \(b+\sqrt{(C+a)^2+(k+b)^2}<6.013\). Small smoothing therefore keeps \(D_0<6.496\) and \(H>1.969\). The fixed bottom center and moving cap apex have a change in their marked chord length of \(2H\). After any rigid alignment this gives \(\delta_{\rm mat}\ge H>.303D_0\). The enclosed volumes of the two end graphs differ by twice the positive integral of the cap height over \(B\). Compactness of rigid alignments after bounding translations gives positive unmarked Hausdorff separation at the same endpoint.

The exact common metric here applies to the two endpoints. Their central spherical open disk has opposite signed mean curvature at positive intrinsic Gauss curvature. That sign prevents a continuous exactly isometric path at the given endpoint labels. The displayed intermediate motion instead supplies the full tube and a continuous change of the true metric. The [same-signed hard disk endpoint construction](R940-two-exactly-isometric-thick-spheres-have-two-same-signed-hard-disks-and-more-than-sixty-six-percent-marked-displacement.md) has a different return geometry and a larger amplitude. The [two-cap planar piercing test](R940-two-inward-rigid-caps-must-pierce-a-planar-mouth-and-the-real-tube-limits-where-they-can-cross.md) puts additional constraints on independently rigid caps attached to an improperly moving carrier.
