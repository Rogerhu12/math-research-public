# R437. Radius .185 surface-normal balls on the macroscopic gripped disk

**Proved for one fixed choice of the R435 construction.** The exact fourfold disk with a genuine pointwise fixed open grip can be chosen so that its maximum absolute principal curvature is less than \(3.23\), its upward unit normal satisfies \(N_z>.381\), and every ordered pair satisfies
\[
 |\langle F(q)-F(p),N(p)\rangle|
 \le \frac{|F(q)-F(p)|^2}{2(.185)}.                    \tag{1}
\]
Its complete-image displacement between phases \(0\) and \(\pi/4\) still exceeds \(.3208\). These assertions hold on the same disk, and (1) holds at every phase by ambient invariance. The disk has an outer boundary. A closed-surface reach bound, a macroscopic grip diameter, and positive distance modulo all ambient isometries are not asserted here.

## 1. Absolute curvature on the original fourfold disk

Use exactly the bracketed period root, full-angle interval enclosures and radial continuation of [R433](R433-an-exact-macroscopic-fourfold-polar-disk-with-an-umbilic-pole.md). The earlier estimates paid \(k_*/N_z\), where \(k_*=\max(|k_1|,|k_2|)\). The argument below needs the absolute principal curvature itself.

The [additional curvature observer](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-focal.mjs) applies the same interval expressions to the same trajectory and full-angle boxes, dividing the normal-Hessian norm by \(N_z\) once. On the ruled shoulder it similarly removes one surplus factor \(N_z\) from the earlier section-curvature bound. All signs, parameter roots, and metric denominators retain their original enclosures. The completed output gives
\[
 \begin{array}{c|c}
 \text{part of the original disk}& k_*\\ \hline
 .01\le r\le1&\le2.36028190951\\
 0\le r\le .01&<1.04\\
 \text{flat shoulder through }r=1.55&\le3.22893852851 .
 \end{array}                                                    \tag{2}
\]
The polar-tail bound is already in R433. No new root or different surface is selected.

The strictly positive analytic flattening layer can be fixed sufficiently short that the complete original disk has \(k_*<3.2295\) and \(N_z>.38105\). Its incoming metric and height jets converge to the original cut. Within the layer the angular and mixed shape entries converge to their incoming values while \(K\) interpolates from its positive incoming value to zero. Thus \(L=(K+M^2)/C\) lies, up to a vanishing error, on the segment between the two limiting shape matrices. Operator norm is convex on that segment. Both endpoint norms are below the strict bound in (2), and the flat continuation depends continuously on the actual Cauchy traces. The normal bound follows from R433's \(N_z>.38109\) on the positive part and \(N_z>.39429\) on the limiting shoulder.

## 2. Keeping these bounds after the genuine grip insertion

Use [R435](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md), with its fixed gentle positive sleeve and original Hu core. There
\[
 M_H=\max\bigl(|W_H'|,\ |W_H/y|\bigr),\qquad
 \lambda M_H<\min(H_*/2,1/2),
\]
where the maximum is over the entire retained Hu model, including its nonconvex portion and central flat disk. The true small-source Hu core has \(k_*/N_z<1\), and its physical slope tends to zero with its physical radius. On the positive sleeve the two limiting radial shape entries are \(W'\) and \(W/x\), both less than \(2H_*<2.04\). The full nonlinear matching error tends to zero in the scaled \(C^2\) norms of R435. Hence the core, sleeve and switching region have \(k_*<2.1\) and \(N_z>.99\) for a sufficiently small hole.

Away from the shrinking region the actual embedding and second form converge on fixed compact subdisks and on the fixed analytic outer buffer to those of the original disk. The fixed-strip analytic continuation and ruled-shoulder stability in R435 apply to the already fixed flattening layer. Choose one positive hole radius, after that layer and the sleeve are fixed, for which the whole actual gripped disk satisfies
\[
 k_*<3.23,\qquad N_z>.381.                              \tag{3}
\]
The inner region has the separate bounds just established; the overlap and exterior use the uniform scaled estimates and fixed-compact convergence from R435.

The surface remains a graph over a strictly convex planar domain. Its projected outer boundary is a small \(C^2\) perturbation of the strictly convex R433 rim. The positive vertical normal and boundary degree give the global graph property. The intrinsic outer boundary is strictly convex because the unchanged outer rotational metric has \(w'>0\). The strict complete-image support bound \(>.3208\) persists by R435, so all choices can be made simultaneously.

## 3. A short-geodesic lemma

Let an embedded compact \(C^2\) disk be a graph over a convex planar domain. Suppose \(N_z\ge\nu>0\), its outer boundary is intrinsically strictly convex, and \(\|II\|_{\rm op}\le k\). If
\[
 bk\le1,\qquad \frac{2bk}{\nu}<\pi,                    \tag{4}
\]
then every ordered pair satisfies the two-sided surface-normal ball inequality with radius \(b\).

Write \(d=F(q)-F(p)\). If \(|d|\ge2b\), use \(|N(p)\cdot d|\le|d|\). Otherwise, lifting the straight projected segment gives a path of length at most
\[
 |d_{xy}|/\nu\le |d|/\nu<2b/\nu .
\]
A minimizing intrinsic path exists. Strict intrinsic convexity excludes a segment along, or an interior tangency to, the boundary. It is a surface geodesic apart from its possible boundary endpoints. Its length \(\ell\) satisfies \(k\ell<\pi\), and its space curvature is at most \(k\).

Let \(T(s)\) be its unit tangent and \(\phi=k\ell/2<\pi/2\). The curvature bound gives \(T(s)\cdot T(t)\ge\cos(k|s-t|)\). Double integration yields \(|d|\ge2\sin\phi/k\). For each unit \(v\perp T(0)\), the unit vector \(n=v\cos\phi-T(0)\sin\phi\) initially makes angle \(\pi/2+\phi\) with \(T(0)\). Its angle with \(T(s)\) can decrease by at most \(ks\), so
\[
 T(s)\cdot n\le\sin(ks-\phi).
\]
The right side integrates to zero on \([0,\ell]\). Varying \(v\) shows that the chord makes angle at most \(\phi\) with \(T(0)\). Since \(N(p)\perp T(0)\),
\[
 |N(p)\cdot d|\le |d|\sin\phi
 \le k|d|^2/2\le |d|^2/(2b).
\]
Boundary endpoints are included by their one-sided endpoint tangent. The case \(k=0\) is immediate.

## 4. Application to the same gripped disk

Take \(b=.185,\ k=3.23,\ \nu=.381\). Rational arithmetic gives
\[
 bk=.59755<1,\qquad
 \frac{2bk}{\nu}=\frac{1.1951}{.381}<3.137<\pi .
\]
The lemma proves (1) on the entire actual disk, including its nonconvex Hu region and every pair joining that region to the macroscopic exterior. Ambient rotation with the compensating material circle action preserves the fixed metric, the flat pointwise fixed grip and all ordered inequalities.

If a later closed completion has \(D\le6.16\), its old-disk pairs already have more than the required \(.03D\) normal-ball radius. Pairs involving a new bridge and the complete-image support after adding it still need their own proof. The radius .185 is not transferred to R436's additional negative band.

## Reproduction record

The observer's Git blob is 7aefd2e0e434201890e899008b7a8a3191ef666c, committed in be425778a702ee657da6140c20a846bfdcf1c281. It imports the pinned R424 arithmetic and R433 radial/shoulder sources, including the complete interval loops. The successful native standard output has SHA-256 dd5571f8e25f0a75a54ea5d964fe6e859f5b0b7645611499fcd2f965c2b82a79. The successful observer and previous polar/period certificates need not be repeated.

From the topic directory:

~~~sh
node notes/2026-12-06-e68bc6c3-amplitude-fourmode-focal.mjs
~~~
