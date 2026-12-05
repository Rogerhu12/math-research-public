# A screw pitch changes the second form of an entire marked spherical spindle cap

Let the material point be a unit sphere vector ω after any one fixed rotation of the complete marked cap. In the hemisphere under consideration put \(x=\arcsin\omega_1,\ v=\operatorname{atan2}(\omega_2,\omega_3)\). The marked metric is \(S^2dx^2+S^2\cos^2x\,dv^2\). Let \(h>0\), \(\kappa=1/h\), and let \(p\) be a length. Set \(A=S\cos x,\ r=\sqrt{A^2-p^2}/\kappa,\ j=\sqrt{S^2-r'^2}\). Assume \(A>|p|,\ j>0\) on an interval containing all values of \(x\) and zero. Define primitives vanishing at zero by
\[
 Z'=\frac{\kappa rj}{A},\qquad
 \varphi'=-\frac{pZ'}{\kappa r^2}.
\]
The map on the marked cap is
\[
 Y(x,v)=(Z(x)+pv,\ r(x)\sin(\kappa v+\varphi(x)),\
                r(x)\cos(\kappa v+\varphi(x))-r(0)).
\]
These formulas give a smooth family for any smooth motions of \(h,p\) in the strict parameter domain. Subtract the image of the actual material pole and apply any single spatial rigid motion to prescribe both its position and its oriented tangent frame. These operations preserve the same metric on the full disk. At zero pitch the resulting formula recovers the original meridian integral \(Z(x)=S\int_0^x\sqrt{1-h^2\sin^2s}\,ds\).

Indeed the squared speed in \(v\) is \(p^2+\kappa^2r^2=A^2\), the cross term is \(pZ'+\kappa r^2\varphi'=0\), and the squared speed in \(x\) is \(r'^2+Z'^2(1+p^2/(\kappa^2r^2))=S^2\). If all azimuth values \(\kappa v+\varphi(x)\) of this disk lie inside one interval of length less than \(2\pi\), the disk is embedded. Equality of two position vectors first gives equality of the azimuths in this branch. Subtract \(p/\kappa\) times that common azimuth from their axial positions. The resulting scalar \(Z-p\varphi/\kappa\) has strictly positive derivative. This recovers \(x\) and then \(v\). The proof also applies to the compact disk with its boundary.

Let \(a\) be the positive axial direction and \(e_r,e_\theta\) the radial and increasing-azimuth directions about the screw axis. With the unit normal of positive radial component,
\[
 N=\frac jS e_r+\frac{p r'}{SA}e_\theta-\frac{\kappa r r'}{SA}a.
\]
In the same oriented transverse material frame \((\partial_x/S,\partial_v/A)\), the second fundamental form has entries
\[
 b_{22}=-\frac{\kappa^2 rj}{SA^2},\qquad
 b_{12}=\frac{\kappa p}{A^2},\qquad
 b_{11}=\frac{S^{-2}+b_{12}^2}{b_{22}}.
\]
The first two equalities follow by projecting \(Y_{vv}\) and \(Y_{xv}\). The third follows from the Gauss identity for the displayed spherical metric. In particular a nonzero pitch changes the marked second form after aligning the tangent frames and the material poles. This releases a mixed component kept zero by all earlier variations of \(h\) in these coordinates. The two ends of the closed physical trial can use different pitches.

For implementation write \(d=\cos^2 x,\ l=p/S\). The absolute trace satisfies
\[
 S|\operatorname{tr} b|=\frac{1+h^2(2d-1)}
 {h\sqrt{d-l^2-h^2d(1-d)}}.
\]
The numerator is positive on the regular domain, since the trace has the sign of \(b_{22}\) and \(\det b=S^{-2}\). For \(B\ge1/S\), both unsigned principal curvatures are at most \(B\) exactly when the displayed quotient is at most \(SB+1/(SB)\). Rational outer boxes in \(h,d,|l|\) therefore give whole-disk bounds without differentiating a numerical primitive. If the entire marked cap lies at spherical angle at most \(a_0<\pi/2\) from the local material origin then \(|x|,|v|\le a_0\). The estimate \(Z'\le S\) yields
\[
 |\kappa v+\varphi(x)|\le
 a_0\kappa_{\max}(1+|l|_{\max}/(d_{\min}-|l|_{\max}^2)).
\]
A bound strictly below \(\pi\) certifies the required azimuth branch.

The result covers the two actual open disks and their prescribed material fields. The free region joining the disks must separately meet the metric and global thickness requirements. The nonzero pitch formula uses a single branch of \(v\) through each disk; on a parameter annulus wrapping the screw axis a complete turn would advance the axial position.

The local two-parameter helicoidal isometry is Bour's classical family in Euclidean space. The specialization above chooses the spherical coefficient, keeps the physical material poles fixed, and provides the signed second form and direct whole-disk tests needed for the two-ended computation. [Bour's theorem, Theorem 2 in the Euclidean specialization](https://doi.org/10.1007/s10231-021-01143-0)

## Two endpoint tests for a full parameter box

There is a sharper closed form for the cap curvature. Write \(H=h^2\), \(l=p/S\), \(I(d)=Hd^2+(1-H)d-l^2\). On the regular component \(I(d)>0,\ d>0\), the derivative \(I'(d)>0\). Indeed \(I(0)\le0\), \(I\) is strictly convex and a positive value at positive \(d\) occurs to the right of its largest nonnegative zero (with the same conclusion if the only zero is 0). The trace numerator above is \(I'(d)\), and
\[
 I'(d)^2-4H I(d)=(1-H)^2+4Hl^2.
\]
If \(\lambda_+\ge\lambda_->0\) denote the two absolute principal curvatures then
\[
 S^2(\lambda_+-\lambda_-)^2
 =\frac{H+H^{-1}+4l^2-2}{d-l^2-Hd(1-d)} .
\]
This expression decreases as \(d\) increases on its regular branch and increases with \(l^2\). Thus take \(d\) at its minimum and \(|l|\) at its maximum. For any curvature budget \(B\ge1/S\) put \(C=SB-1/(SB)\). Requiring \(\lambda_+\le B\) is equivalent to requiring the displayed quotient to be at most \(C^2\). At fixed \(d,l\) its sublevel in \(H\) satisfies
\[
 H+H^{-1}+4l^2-2-C^2[d-l^2-Hd(1-d)]\le0 .
\]
The left side is convex for \(H>0\). It suffices, and for a rectangular parameter box is necessary, to check both endpoints of \(H\). Positivity of the denominator must also hold throughout the tested box. For a rotated true spherical disk of angular radius \(\beta\) centered at material latitude \(x_c\), \(\max|x|=|x_c|+\beta\) provided this is less than \(\pi/2\). The cap contribution is then one evaluation at that latitude for each of two endpoint parameters. A correlated time path can have more slack than the containing box.

The discriminant simplification and its use for the wide moving cap were supplied by the parallel cap construction. The endpoint test in \(H\) follows from the convex sublevel above. The previously archived finite-interval estimates remain sufficient bounds for their original five-layout experiment.

## The sharp extremal latitude and a closed whole-disk rolling bound

**已证明。** For one actual cap write $d=\cos^2x$, $H=h^2$, $l=p/S$, and $J(d)=H d^2+(1-H)d-l^2$. The positive axial branch requires $J>0$. On that branch $J'>0$: for $l\ne0$ the positive root of the convex quadratic is greater than its minimum location, and for $l=0$ the same holds directly on its positive branch in $d>0$. The trace numerator in the preceding section equals $J'$. Therefore
\[
 S^2\bigl(|\kappa_{\rm large}|-|\kappa_{\rm small}|\bigr)^2
 =\frac{(J')^2-4H J}{HJ}
 =\frac{(1-H)^2+4H l^2}{HJ(d)}.
\]
The two curvature magnitudes have constant product $S^{-2}$. Their larger magnitude consequently attains its maximum at the smallest $d$ in the retained disk. If the disk is centered at signed latitude $x_c$ and has material angular radius $a$, then $d_{\min}=\cos^2(|x_c|+a)$ when $|x_c|+a<\pi/2$. A disk reaching the chart axis has $d_{\min}=0$ and must be analyzed on a regular chart separately.

For $B\ge S^{-1}$ set $C=SB-1/(SB)$. At fixed $h$ the exact closed curvature window on the regular disk is
\[
 l^2\le
 \frac{C^2 H d_{\min}[1-H(1-d_{\min})]-(1-H)^2}{H(C^2+4)} .
\]
On a box in $H$ and $l$, use the largest $l^2$ and the smallest eligible $d$. At that $d$, the sublevel inequality is
\[
 H[1+C^2 d(1-d)]+H^{-1}+(4+C^2)l^2-2-C^2d\le0.
\]
It is convex in $H>0$, so both endpoints suffice. Regularity and the angular sheet condition are separate requirements.

There is also a direct two-signed rolling test throughout the cap, useful when the intrinsic disk is small enough. Suppose its geodesic diameter is $D_g$, $B D_g\le\pi$, and $rB\le1/\sqrt2$. Join any two cap points by a minimizing unit-speed geodesic of length $L\le D_g$ inside the disk. A spherical disk of angular radius $a<\pi/2$ has this property with $D_g=2Sa$. Write $T$ for the spatial tangent and $D=\int_0^L T$. Its turning bound is $|T'|\le B$, so
\[
 |D|^2\ge\int_0^L\!\int_0^L\cos(B|s-u|)\,ds\,du
       =\frac{2(1-\cos(BL))}{B^2}.
\]
If $BL\le\pi/2$, either unit surface normal $N$ at the start satisfies $|N\cdot T(s)|\le\sin(Bs)$. Hence $2r|N\cdot D|\le2r(1-\cos(BL))/B\le|D|^2$. If $BL\ge\pi/2$, the chord bound gives $|D|\ge\sqrt2/B\ge2r$ and the same ordered inequality follows. This applies to every ordered pair of the continuous disk, including its boundary. It does not involve a neighboring shoulder or a second disk. For the wide-spindle trials with $S=1.10$, $a=.832$, $B=1.68$, $r=.29628$, both scalar hypotheses hold strictly.
