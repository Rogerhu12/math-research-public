# R825. Two failed waist heights, the actual initial diameter, and a full macroscopic four-shoulder waist section

Keep the R808 and R809 closed material spheres, their respective fixed initial metrics, their two prescribed finite cap motions and the original full phase interval. All distances in this note are in the source units. Write \(\rho=.205,\ B=.24,\ L_0=\pi\rho/2+10^{-6},\ T=L_0+.006\), and let \(Y\) and \(d_T\) be the original axial cap coordinate and the inward parallel offset at \(T\). Thus \(.445\le Y\le .445001\) and \(.211\le d_T\le .211001\). The initial radius and diameter here refer to the entire embedded sphere.

## A sharper initial diameter on all thirteen charts

Put \(v=(x/3)^2\). On the original section,
\[
 |q|^2=9v+.49(1+3v)^2(1-v),\qquad
 (|q|^2)'=9+.49(1+3v)(5-9v)\ge9-.49(16)>0.
\]
The entire boundary therefore lies in the disk of radius 3. So does its closed Jordan region, since the norm attains no strict maximum in an open subset of the plane. More directly every point outside that disk is in the unbounded component of the complement of the boundary. By the positive regular inward parallels and nesting proved in R808, each actual quarter projects into that region. Each lip, each normal collar in a cap and each of the two full terminal Jordan regions projects there as well. The axial coordinates on the entire initial surface satisfy \(|y|\le Y\). This gives \(6\le D_{808}\le2\sqrt{9+.445001^2}<6.067\), the lower bound following from the central section tips. On the entire R809 solid the actual initial map \(\Psi_0\) has \(\|D\Psi_0-I\|\le 3\epsilon,\ \epsilon=2^{-32}\). Hence
\[
 6(1-3\epsilon)\le D_{809}\le(1+3\epsilon)2\sqrt{9+.445001^2}<6.067 .
\]
In particular \(r_-=.1799<.03D\) and \(r_+=.1821>.03D\) in both geometries. The earlier experimental radius .1971 is a stronger target.

## The R822 integral height violates the two-sided reach requirement independently of its Gram

On the real upper transverse waist set \(u=(\cos\varphi,-\sin\varphi,0),\ n=(\sin\varphi,\cos\varphi,0)\). Let \(\bar P\) be the horizontal midpoint of the two opposite true waist cap endpoints, \(J\) their half-separation, and \(d=J-B\). The midpoint reflection and true endpoint closure put those endpoints at \(\bar P\pm Jn+z_b e_z,\ z_b=.70-d_T\). For R808 exactly \(J=Y\cos\varphi\), by the two equal and opposite sine lobes. For R809 the actual separation is still along \(n\) and \(|J-Y\cos\varphi|<.00024\), from the two actual R809 cap point bounds relative to R808. At all phases \(.187<d<.20525\), and at the last phase \(d<.1881\). The R822 true central waist boundary points have horizontal position \(\bar P\pm Bn\) and outward normal \(e_z\). At the corresponding upper or lower axial cap the outward normal is respectively \(+n\) or \(-n\). These orientations continue the original ones through any closed embedded family. They also follow directly from the oriented tangents on the prescribed patches.

For a closed embedded surface of reach at least \(r\), the open radius-\(r\) balls centered at \(p+r\nu_p\) and \(q-r\nu_q\) lie on opposite sides. Their interiors are disjoint, including at the limiting permitted radius by continuity. Interchanging inside and outside gives, for these waist points and \(v=z_c-z_b\),
\[
 (d-r)^2+(v+r)^2\ \ge4r^2,\qquad (d+r)^2+(v-r)^2\ \ge4r^2. \tag{1}
\]
This argument uses the spatially prescribed positions and normals alone.

For the R822 cap-average integral directrix, its last-phase height satisfies \(z_c<.638\). Here are details bounding the actual input. Since the cap ramp differs from its linear model by less than .006, the two plateaus and four .25 ramps satisfy \(\int_0^Z p^2\le .10+1(1/3+.0121)<.446\). Using \(1-\cos(Ap)\le A^2p^2/2\), and allowing the R809 difference in the amplitude equation of \(4.5\epsilon\), gives \(A>1.04\) at \(\varphi=.28\). The original \(f'\) is between 0 and .37 on \([0,1.18]\), since \(f''>0\) there and direct substitution bounds the endpoint. On half of each ramp \(|p|\ge.5\) by symmetry and monotonicity, and on the plateaus \(|p|=1\). The angle half-difference satisfies \(\delta=Ap/2\); hence \(|\sin\delta|>.25\) and \(>.49\) on these two sets, respectively. The R822 square-root estimate, allowing the pre-bent correction, gives
\[
 .70-z_c\ge
 .50(\sqrt{.37^2+.25^2}-.37)+.10(\sqrt{.37^2+.49^2}-.37)
 -\tfrac12(1.18)^2\sqrt{392\epsilon}>.062.
\]
Together with the earlier \(z_c>.3307\), this puts \(-.159<v<.150\). Even at \(r=.155\), the left side of the first inequality of (1) is at most \(.034^2+.305^2<(.310)^2\). Thus any closed family with this actual waist and the two caps has final reach below .155. The same failure at \(r_-\) has more than .028 in ball-center distance deficit, since \(|d-r_-|<.009,\ |v+r_-|<.330\). It persists, for example, if the sum of the two position changes is at most .017 and the sum of the corresponding outward unit-normal changes is at most .05. No assumption on the Gram or its derivatives enters this obstruction. The ordinary upper bounds for the two endpoint chords in R822 continue to hold.

## A constant replacement height of .70 still fails the whole shoulder at relative Gram tolerance

Suppose a compact embedded surface has reach at least \(r\), let \(p,q\) be points of ambient chord \(a<2r\), and use \(h(x)=|x-p|\). The two tangent balls at \(x\) imply \(|(x-p)\cdot\nu_x|\le h(x)^2/(2r)\), so that
\[
 |\nabla_M h(x)|\ge\sqrt{1-h(x)^2/(4r^2)}\quad(0<h(x)<2r).
\]
Follow negative unit gradient from \(q\). On every compact subannulus it reaches the inner level in finite time. The resulting path has length at most \(\int_0^a(1-s^2/(4r^2))^{-1/2}ds=2r\arcsin(a/(2r))\); its limit lies at \(p\). This proves the requisite intrinsic chord--arc inequality directly.

On the entire R808 material define \(w=y\) on the center, \(w=\sigma(B+u)\) on each signed shoulder and lip, and \(w=\sigma(B+T)\) on the corresponding full terminal disk. This is continuous, including in the overlapping cap collars. It is 1-Lipschitz for the intrinsic R808 metric, because the exact meridional coefficient is one with zero mixed term and it is constant in the disks. Under the R809 ambient initial deformation and a full relative Gram tolerance \(10^{-6}\), every actual intrinsic distance is thus at least \(c|w(p)-w(q)|\), with \(c=(1-3\epsilon)\sqrt{1-10^{-6}}\) valid in either branch. Straight comparison of coordinate derivatives of the perturbed metric is unnecessary. Every such embedding of reach at least \(r\) obeys
\[
 |F(p)-F(q)|\ \ge\ 2r\sin\!\left(\min\left\{\pi/2,\frac{c|w(p)-w(q)|}{2r}\right\}\right). \tag{2}
\]
For the two waist points \(|\Delta w|=T\). At \(r=r_-\), (2) requires a chord exceeding .2837, since \(cT>.32799\). The fixed height \(z_c=.70\) would give a final chord below \(\sqrt{.1881^2+.211001^2}<.283\). Thus the constant-height successor, although it avoids the specific (1) failure at the target radius, is also excluded even with the permitted metric tolerance. A total position perturbation of .0006 still leaves this obstruction. Both old inputs were superseded before any scientific execution.

## An actual complete waist meridian, including all four finite shoulders

The symmetric waist has a material rectifying plane spanned spatially by \(n,e_z\). On the positive-axial upper quarter prescribe its true outgoing meridian tangent as \(n\cos\alpha-e_z\sin\alpha\). We keep its entire original length, both end tangents, the original start and end order of the curvature zeros, a free height, and the full original flat lip. The same construction by the two reflections gives all four signed meridians.

Let \(\alpha_0(u)\) be the actual original R808 softened turn on \([0,L_0]\), strictly increasing in its interior from 0 to \(\ell=\pi/2\) and with \(0<\alpha'_0\le1/\rho\) there. Set \(d_0=Y-B=\int_0^{L_0}\cos\alpha_0\,du\); the original vertical drop including its lip is \(d_T\). For \(d\le d_0\) choose \(H(\alpha)=33(\alpha/\ell)^{32}\); for \(d>d_0\) use its reflection \(33(1-\alpha/\ell)^{32}\). Define
\[
 W=H-1,\quad C=\int_0^\ell W\cos\alpha\,d\alpha,\quad
 S=\int_0^\ell W\sin\alpha\,d\alpha,\quad a=(d-d_0)/C .
\]
Both \(H\)'s integrate to \(\ell\), so \(W\) has integral zero. For the first choice,
\(\int H\cos\alpha\le\int H(\ell-\alpha)=\ell^2/34\), and \(C<-.927\). For the reflected choice \(\cos\alpha\ge1-\alpha\) gives \(C\ge\ell-\ell^2/34-1>.498\). Consequently \(0\le a<.020\) in the first case, and \(0\le a<.0005\) in the second. In fact the first has \(a<.0195\) since \(d>.187,\ d_0\le.205001\). These choices agree continuously through \(a=0\) for the required spatial \(C^2\) topology.

Use the original meridian coordinate \(v\) temporarily to define the actual changed angle at material length \(u\) by the strictly increasing map
\[
 u=v+a\int_0^{\alpha_0(v)}W(\beta)d\beta,\qquad
 \alpha_t(u)=\alpha_0(v),\qquad
 k_t(u)=\frac{\alpha'_0(v)}{1+aW(\alpha_0(v))\alpha'_0(v)}. \tag{3}
\]
It fixes both \(0,L_0\). Since \(W\ge-1\), its derivative is bounded below by \(1-a/\rho\), and throughout the true shoulder \(0<k_t\le1/(\rho-a)<1/.185\). It vanishes with the original third-order soft clock at both ends. Set \(\alpha_t=\ell\) on the entire original straight terminal lip. Integrating the actual unit tangent gives total horizontal displacement \(d_0+aC=d\), and vertical drop \(V=d_T+aS\). **Use the true phase-dependent upper waist height \(z_c=z_b+V=.70+aS\)** and its negative on the lower copy. The cap heights and locations have not moved from their prescribed finite R808/R809 motions.

More explicitly, on signed axial side \(\sigma\), upper/lower sign \(h=\pm1\), the entire true meridian is
\[
 F(u)=\bar P+\sigma\left(B+\int_0^u\cos\alpha_t\,d\lambda\right)n
       +h\left(z_c-\int_0^u\sin\alpha_t\,d\lambda\right)e_z ,
 \quad 0\le u\le T .
\]
At \(T\) this is precisely the true signed cap endpoint. Its unit outward normal is \(\sigma n\sin\alpha_t+h e_z\cos\alpha_t\). The two central straight segments across the full width, four such meridians including the complete lips, and the two true cap lines from \(-z_b\) to \(z_b\), form a single closed convex planar \(C^2\) curve of the exact original material lengths. At zero phase \(a=0\) and all the curves are their actual original R808/R809 spatial curves. The R809 axis at this waist also includes its original horizontal translation, through the actual \(\bar P\).

This closed plane curve has reach at least .185. For completeness, each inward parallel by \(b<.185\) traverses the same ordered angles and its speed along the curved portions is \(1-bk_t>0\); along the straight portions the speed is one. Each quadrant stays in its original signed half-planes relative to the symmetry axes: the first abscissa measured in the axial direction is \(B>0\), the last height is \(z_b>0\), and between them the axial displacement is strictly increasing and the height decreases, with the indicated straight ends. The parallel corners join the inward-offset horizontal and vertical segments with their unchanged positive lengths. Thus these are simple closed convex curves. Their support functions in each normal direction equal the original support minus \(b\), as follows from positive oriented speed and the same normal angle. They are strictly nested for distinct offsets. The same argument, or convexity, works for outer offsets. Their normal maps are therefore injective in the plane for \(|b|<.185\). For points outside the plane, nearest points on the curve are exactly those of the orthogonal planar projection, so the same bound holds for this plane curve as a subset of three-space. This proves both ordered ball exclusions, the actual arc bounds and all pair costs on the entire physical waist curve, including the terminal straight cap portions and opposite shoulder pairs.

## Gauss and the spatial two-jet on the through-shoulder waist

The longitudinal material reflection fixes this waist. On each initial shoulder its signed \(w\)-curve is a geodesic, \(g_{ww}=1,\ g_{sw}=0,\ |\partial_s|=A=1-d_0(u)\kappa\), where here \(d_0(u)\) is the original inward roll offset and \(\kappa=-.70(5)/9\) at the upper waist and has the same inward sign on the lower. The R809 two-jet agrees after the waist translation, since \(b_0=b_0'=0\) at the center of the cap clock. The original \(K=\kappa\alpha'_0(u)\cos\alpha_0(u)/A\) is strictly negative throughout \(0<u<L_0\). Put the angular unit tangent equal to \(hu\!_{\rm hor}\), with \(u\!_{\rm hor}=(\cos\varphi,-\sin\varphi,0)\) perpendicular to the waist plane. In the true oriented orthonormal \((s,w)\) frame the prescribed data are
\[
 b_{ww}=-k_t,\qquad b_{sw}=0,\qquad b_{ss}^{\rm orth}=-K/k_t . \tag{4}
\]
Indeed the spatial normal derivative in the meridional direction has zero angular component, the meridian has precisely the normal acceleration above, and (4) enforces the actual fixed-metric Gauss equation. The tangent part of each spatial second derivative is given by the fixed original Christoffel symbols and these chosen first derivatives. In particular differentiating the angular tangent \(Ahu\!_{\rm hor}\) in \(w\) gives precisely its required tangent part. This supplies compatible spatial two-jets along the whole true meridian, not only end frames.

Here is a bound on the other principal curvature including the small original softening intervals. Write \(k_0=\alpha'_0\). On the original inverse label \(e\le v\le L_0-e\), where \(e=10^{-6}\), one has \(k_0(v)=1/\rho\) and \(k_0(u)/k_t(u)\le 1+32a/\rho<4.1\). Thus \(|K/k_t|<.39(4.1)<1.60\) there. Near \(v=0\) on the first clock choice \(W\le0\), \(u\le v\) and increasing \(k_0\) gives ratio at most one. For the reflected choice put \(b=32a/\rho<.079\). Then \(u\le(1+b)v\) and \(k_0(u)/k_t(u)\le(1+b)^4\), since the original clipped quintic \(S_5(t)\) obeys \(S_5(ht)\le h^3 S_5(t)\) for \(h\ge1\) on its increasing clipped branch. This follows by differentiating \(S_5(t)/t^3=10-15t+6t^2\) on \(0<t<1\), and continuing by its plateau. At the other end use \(L_0-u\le(1+b)(L_0-v)\) with \(b=32a/\rho<3.05\) for either clock. The ratio is at most \((1+b)^4\) and is multiplied in \(K\) by \(\cos\alpha_0(u)\le(1+b)e/\rho\). This contributes less than .003 to \(|K/k_t|\). The true two principal curvatures along the waist germs thus both have magnitude below \(1/.185\). At the ends the signed inverse clock differs from identity by fourth order in the distance to the endpoint, so \(k_0(u)/k_t(u)\to1\). Formula (4) gives the actual initial central angular curvature at \(u=0\) and zero at \(L_0\), as prescribed by the actual waist traces on the two cap cylinders at the center of their terminal clocks. The original flat lip belongs to the genuine cap extension on this meridian.

All these results apply to the stated finite curve and spatial Cauchy data. The whole-surface problem still requires the nonlinear angular continuation to all labels, both Euclidean monodromies, and all adjoining patch and global reach bounds. The full-shoulder construction removes a fixed impossible waist and pays its intrinsic length, both end positions and orientations, the sign of Gauss and the curvature budget on that entire set of material labels. It supplies real data for a coupled solve with the separately bounded variable-axis middle. It does not certify that the actual sewn field of that solve coincides with those data or satisfies any tolerance.
