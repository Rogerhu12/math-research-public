# R1118. Fixed world radius and two marked Gram entries preserve the entire spherical curvature of a material ring

Let \(F(r,q)\) be an actual \(C^2\) immersion of a band, with \(q\) a marked \(2\pi\)-periodic longitude. Suppose all its sections lie on spheres about the **same fixed world origin**, of radius \(R(r)>0\). Suppose their angular lengths on the unit sphere are constant in \(r\), with the material parameter having constant speed there on every circle, and the mixed entry \(F_r\cdot F_q\) depends only on \(r\). After an explicit uniform rotation of the material labels, the entire signed geodesic curvature of each unit-sphere section is independent of \(r\). A great-circle boundary forces great circles throughout the band. If the initial spherical loop has a genuinely curved arc, its entire marked spherical image is independent of \(r\) in this gauge. This classification needs no assumption that the angular loops lie in planes, no radial Gram equation and no normal-tube bound.

For the complete Run134 clamped mast, imposing \(|F|=r\) and its two correct angular and mixed rows therefore places every candidate in the great-circle case. A quantitative lower bound on the remaining radial error follows. With all three rows approximate the positive-reach compactness argument has to be used at its actual \(C^{1,1}\) regularity. That argument gives a positive gap even when the radial constraint itself is approached only in \(C^0\). The gap for this last full-error finite-input assertion has no numerical value here.

## Transport on the unit sphere

Set \(Y=F/R\) and choose \(\ell>0\) such that \(G_{qq}=\ell^2R(r)^2\). Use spherical arclength \(\sigma=\ell q\) on a circle of fixed length \(2\pi\ell\). Thus \(|Y|=1\) and \(T=Y_\sigma\) is unit. Put \(B=Y\times T\). For each \(r\) the physical signed geodesic curvature \(k\) is the continuous scalar in
\[
 T_\sigma=-Y+kB,\qquad B_\sigma=-kT.
\]
The first identity follows from \(Y\cdot Y_{\sigma\sigma}=-1\) and \(T\cdot T_\sigma=0\). The second follows by differentiating the cross product. A fixed phase is understood throughout this spatial calculation.

Since \(Y_r\cdot Y=0\), it splits as \(Y_r=w(r)T+s(r,\sigma)B\), where
\[
 w(r)=\frac{G_{rq}(r)}{\ell R(r)^2}.
\]
The derivative of the world radius contributes no mixed component. With \(\lambda(r)=\int_{r_-}^r w(u)\,du\), set \(\widetilde Y(r,\sigma)=Y(r,\sigma-\lambda(r))\), using the genuine lift modulo \(2\pi\ell\). This changes the material label by the same angle on the given ring. The facing boundaries in the original marking must still use the resulting \(\lambda\); it is fixed by the true metric. For the tilded curve, with corresponding \(T,B,s,k\), one has \(\widetilde Y_r=sB\). Differentiating the true angular speed now gives
\[
 0=T\cdot\partial_\sigma(sB)=-sk.                                     \tag{1}
\]
In particular a nonzero curvature at \((r_0,\sigma_0)\) persists on an open rectangle around that point. On the rectangle \(s=0\), so \(\widetilde Y\) as a function of every one of those angular labels is independent of \(r\). Its first and second angular derivatives there are also independent of \(r\), hence so is \(k\). No third mixed derivative has been used.

At each fixed \(\sigma\), \(k(\,\cdot\,,\sigma)\) is a continuous function locally constant on its nonzero set. On an interval such a function is constant: any component with a nonzero value is open and cannot meet an interior endpoint at value zero, by continuity. Hence it fills the interval when it is nonempty. If there is no such component the function is zero. The same reasoning includes the endpoints by limits. This proves
\[
 \widetilde k(r,\sigma)=k(r_-,\sigma)
\quad\hbox{at every marked longitude and every radius.}                 \tag{2}
\]
In particular there is no unexamined moving interface at a zero of the curvature. Formula (2) allows zero-curvature plateaus of arbitrary width.

At any \(r\), the spatial trihedron \((Y,T,B)\) satisfies a linear ODE in \(\sigma\) with the now fixed coefficient \(k(r_-,\sigma)\). Its physical initial trihedron at one longitude differs from that of the first ring by an \(A(r)\in SO(3)\). Uniqueness implies \(\widetilde Y(r,\sigma)=A(r)Y(r_-,\sigma)\) on the whole period. Here \(A\) is \(C^1\), as can also be seen from the two trihedra at that longitude. When \(k(r_-,\sigma)\ne0\) on any open arc, (1) gives \(\widetilde Y_r=0\) on that arc for all radii. Two nonparallel radial vectors of that unit-speed arc then lie in the kernel of the skew angular velocity of \(A\), which must vanish. Thus \(A\) is constant on the whole band. If \(k(r_-,\cdot)=0\), the solution instead runs along a great circle. A simple closed once-covered great circle has \(\ell=1\). Its marked plane may vary with \(r\), and the remaining radial equation controls that motion.

## Three-dimensional Run134 boundary conditions

For the actual finite Run134 annulus, \(R(r)=r,\ \ell=1,\ G^0_{rq}=r^2\omega_z^0(r)\), with \(\omega^0\) the angular velocity of the single original normalized finite quaternion frame \(S(r)\). The inner boundary is the marked full great circle \(Z_\alpha S(a)Z_{-\alpha} e(q)\) on its unit sphere, and the outside has the original marked frame. Consequently an arbitrary \(C^2\) spatial annulus satisfying \(|F|=r\) and these two true rows has the form \(F=rA(r)e(q)\) with \(A^tA'=[\omega]_\times\) and \(\omega_z=\omega_z^0\). The origin is the actual world center, and no extra unknown displacement of the great-circle center appears.

Writing \(d(q)=(\sin q,-\cos q)\), \(u=r(\omega_x^0,\omega_y^0)\), \(v=r(\omega_x,\omega_y)\), direct differentiation gives the remaining radial error
\[
 G_{rr}-G^0_{rr}=(v\cdot d)^2-(u\cdot d)^2.                          \tag{3}
\]
In particular the two-row restriction alone already rules out a changing nonplanar angular shape at fixed world radius. If \(\epsilon\) bounds the full relative metric operator error through a strongly \(C^2\)-continuous family starting at the native input, R1115's elementary two-dimensional eigenvalue argument applies to (3). For clarity, the oscillation in \(q\) bounds the difference of the two eigenvalues of \(vv^t-uu^t\) by \(2\epsilon(1+r^2|\omega^0|^2)\). In complex notation this difference is \(|V-U||V+U|\). A phase-continuous path starting at \(U\) stays on the positive branch when \(|U|\) is above the square root of that product bound. For smaller \(|U|\), a triangle bound controls either branch. Integrating the resulting bound on \(|\omega-\omega^0|\) from the fixed outer frame gives
\[
 \epsilon \ \ge\
 \left[\frac{2\min(\vartheta,\pi-\vartheta)}
 {(2+\sqrt2)\displaystyle\int_a^b\sqrt{1+r^2|\omega^0(r)|^2}\,dr/r}\right]^2,
 \qquad \vartheta=\angle(S(a)e_z,e_z).                               \tag{4}
\]
The numerator follows from the normal of the truly opposite-phase inner cap. Formula (4) refers to the same finite frame as the two corrected rows. The original normal-reserve receipt recorded the finite tilt \(0.1995826952238873\) radians, as identified in R1115; an upper enclosure of the finite integral is a separate matter. For the smooth R1067 reference alone the original bounds \(r|\omega^0|<.510\), \(.151<\vartheta<.318\), and \(\log(b/a)<1.518\) give \(\epsilon>.0026\) in the fixed-radius, two-correct-row class. The phase-dependent Cartesian work of Run134 does not impose that world radius: a correction is allowed to leave it.

## All three rows and world radius approaching their targets

Suppose a sequence of candidate **closed** surfaces at all phases has the fixed \(g^0\), uniform positive global reach \(\rho\), a common anchored point, uniform marked relative Gram error tending to zero, and
\[
 \sup_{\alpha,r,q}\big|\,|F_j(r,q,\alpha)|-r\,\big|\longrightarrow0 .
\]
On each fixed phase, the short-chord projection bound of R1115 gives a subsequential uniform limit \(F\) that is an injective \(C^{1,1}\) exact isometry of the fixed material sphere. In particular it has \(|F|=r\) on the annulus, with the same two physically marked rim frames. The preceding open-rectangle proof assumed continuity of \(k\); an \(L^\infty\) curvature of a \(C^{1,1}\) limit need not have a nonzero open set. We instead use the third **exact limiting** row here.

For \(\ell=1\), with the original material angle, the limit satisfies
\[
 Y_r=\omega_z^0T+sB,\qquad
 s^2=(\omega_x^0\sin q-\omega_y^0\cos q)^2,\qquad sk=0\ {\rm a.e.}    \tag{5}
\]
The decomposition uses the continuous first derivatives of \(Y\), and the last equality follows by commuting the weak mixed derivatives of a \(C^{1,1}\) field. On any open radial component where \(\omega_h^0\ne0\), the middle expression vanishes on just two angular labels on each ring. Fubini and the last equality give \(k=0\) almost everywhere on the component. Thus \(Y_{qq}=-Y\) distributionally there. Integrating in angle, using continuity to pass from almost all to every radius, gives a complete great circle \(Y(r,q)=Y(r,0)\cos q+T(r,0)\sin q\) at every such radius, with the same conclusion at component endpoints. An open interval where \(\omega_h^0=0\) has \(s=0\) identically there and therefore \(Y_r=\omega_z^0Y_q\). Its rings are obtained by the uniform angular transport above; a great circle at either end continues through the interval. If the entire band has zero horizontal velocity, transport from the fixed inner great circle suffices. In the actual finite input there are only finitely many components, since on each knot interval the horizontal numerators \(2\operatorname{Im}(\overline Q Q')_h\) are polynomials and \(|Q|>0\). These alternatives cover the entire annulus, including nodes and finite interior flat intervals.

For the limiting great circles (3) now vanishes. Each nonzero component of the original horizontal velocity allows only its two constant signs, and each zero interval gives one velocity. The axial component is fixed throughout. The outer marked frame and the linear rotation ODE thus leave a finite set of exact inner orientations across all phases. The actual inner normal path \(Z_\alpha S(a)e_z\) takes infinitely many distinct values for nonzero nonstraight tilt. Choose one fixed phase outside that finite set and apply the preceding compactness argument there. This proves the contradiction. In particular, for the stated finite reference and each fixed reach bound, there is a positive lower bound on the sum of the worst true relative Gram error and the worst absolute radial-position error divided by a fixed positive length such as \(b\). This qualitative bound is distinct from (4) and has no claimed numerical relation to \(10^{-6}\).

The material condition \(|F|=r\) and the fixed phases of the two marked hard rims enter at different points of the proof. A construction with another intrinsic angular length on the unit sphere is covered by (2) only at its own fixed phase and with its own ring data. In particular a conical family with a non-great spherical directrix which changes between phases but is constant along each radial ray is compatible with (2); its angular change between different phases is not the radial evolution considered in (1). No Run134 obstruction is thereby transferred to the changed spherical cone or mouth of R1116.

The original finite Run134 data are the normalized-frame donor b8102fd109cab50faa1e7a6537fc957ca1d1dc68 and the true native world 954e64f7923ac69f1af4a80ec83d702c0e82a268 with parameters d2a681ead30d4a26c40f815b6de24fe3a4b3e2d2. R1115 gives the reach-to-material-regularity proof and full finite-source scope. No fresh numerical experiment is used here.
