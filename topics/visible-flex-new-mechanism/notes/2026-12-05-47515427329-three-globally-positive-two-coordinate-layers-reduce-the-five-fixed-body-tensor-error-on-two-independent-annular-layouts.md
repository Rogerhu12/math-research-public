# Three full two-coordinate material compositions improve all four moving area-shaped bodies against one unchanged actual initial metric

The physical bodies are the five supports retained by [475127](2026-12-05-47512733808-five-moving-spatial-sections-share-a-working-area-and-their-area-coordinates-expose-residual-shear.md). They use the earlier [475117 positive meridian maps and free two-coordinate labels](2026-12-05-47511735711-positive-meridian-transports-and-eleven-physical-updates-lower-the-five-frame-metric-error-while-the-area-and-one-curvature-peak-still-fail.md). The much worse final two-CDF/phase labels of 475127 are not used. Their area-shaped coefficients are reconstructed from the saved parent, physical direction and amplitude. No physical, area-root or meridian equation is solved again.

The reference is the actual induced metric of this fixed registered frame zero. It stays unchanged throughout every iteration and every validation. Its definition SHA-256 is `4a0b254ef4af52f0eb3389f4047652cb9859207a6ee99324ce93124b1aaf1a52`. New material maps are the identity on both hard open collars.

## Full tensor variation at actual physical points

Let the already accepted registered surface be \(Y\), a new material layer be \(\phi\), and \(J=D\phi\), with input-index rows. Its actual tangent matrix is
\[
 T_r=J_{ra}\,Y_a(\phi).
\]
For a scalar basis coefficient in target direction \(b\),
\[
 \delta T_r=(\delta J_{ra})Y_a+
             J_{ra}Y_{ab}\,\delta\phi_b.
\]
The second term uses the complete physical two-jet of the already composed surface, including all earlier material layers. It is not a frozen-target approximation. Both coordinates vary independently. The physical metric compared to the fixed reference is \(I=TT^T\).

If \(G=LL^T\) and \(U=L^{-T}V\), where \(V\) diagonalizes \(L^{-1}IL^{-T}\), the derivative of the soft maximum of both signed relative eigenvalue errors is
\[
 W=U\operatorname{diag}(w_+-w_-)U^T,\qquad
 \frac{\partial\Phi}{\partial T}=2WT.
\]
The preceding chain rule supplies the coefficient gradient. One new check at a nonzero two-coordinate field has analytic directional derivative .6145318983623431 and central difference .6145318717754034, using step \(10^{-4}\) in the scaled controls. Their relative difference is \(4.3264\times10^{-8}\).

Each moving frame receives three new compact graded cubic by periodic cubic layers, using inverse temperatures 32, 64 and 128. Every layer performs 24 L-BFGS-B iterations; there are 288 iterations and 313 optimizer function evaluations in total. Each ends at its registered iteration limit, rather than a convergence certificate. Selection uses the actual maximum over both working layouts.

## Global coordinate regularity, including all interpolation times

Write \(v=u/(2\pi)\). Each displacement has the tensor spline form
\[
 d(x,v)=\sum_{i,j} C_{ij} B_i(x)Q_j(v),
\]
with the first and last three radial control rows zero. The derivative with respect to \(x\) is a convex combination of radial derivative controls \(3(C_{i+1,j}-C_{ij})/(k_{i+4}-k_{i+1})\). The derivative with respect to \(v\) is a convex combination of the periodic differences \(n_a(C_{ij}-C_{i,j-1})\). Taking the maximum absolute value for each of the four derivative entries therefore bounds the squared Frobenius norm by their four squared maxima.

The program computes those maxima and their squared sum as exact fractions of the saved binary coefficients and knots. All twelve selected layers satisfy the strict rational bound
\[
 \|Dd\|_{\rm op}\le\|Dd\|_F<69/100.
\]
Consequently \(I+Dd\) is nonsingular throughout the cylinder, its determinant is positive by continuation from the identity, and
\[
 \det D\phi> (31/100)^2=961/10000.
\]
Compact support, degree one and periodicity make every layer a global diffeomorphism. The measured global Frobenius bounds range from .103469 to .323627, but the exact rational .69 ceiling is the bound used here.

At each stage, interpolate the five nodal control arrays between adjacent times by \(10s^3-15s^4+6s^5\). The first and second time derivatives vanish at the joins, and the coefficients are convex combinations. The same derivative-norm ball therefore contains the entire time family. Each of the three layers is globally regular at every time; their composition has determinant greater than \(887503681/10^{12}\). This proves a whole-time coordinate statement. It does not establish a continuously validated physical family between the five supplied bodies or a whole-time relative metric bound.

## Actual working and independent tensors

The two working layouts are [31,67,.283] and [43,89,.619], using the existing graded material layout definition. The two independent layouts [51,107,.457] and [61,127,.731] contain 8,132 and 10,922 points respectively. Both cover the registered annulus; the prescribed hard pieces retain their original markings.

| Time | Native working peak | After three layers, working peak | First independent peak | Second independent peak |
| --- | ---: | ---: | ---: | ---: |
| 0.25 | 0.938054383 | 0.165584630 | 0.169673492 | 0.175637203 |
| 0.5 | 1.165996227 | 0.247027914 | 0.247789867 | 0.247158034 |
| 0.75 | 1.047646818 | 0.227207504 | 0.230103966 | 0.229670565 |
| 1 | 0.779459582 | 0.261623376 | 0.283920515 | 0.285473902 |

The largest native errors on the two independent layouts are 1.166330057 and 1.164793059. After the three layers they are .283920515 and .285473902; the largest remaining error is at the terminal frame. The smallest independent sampled determinant of the composed new map is .7148573912841263. Frame zero remains exactly unchanged, up to the reported floating-point eigensolver roundoff.

This is a substantial change in registration on the same five bodies and one actual \(G\). It remains far from the required \(10^{-6}\). Their physical principal curvatures, area differences, diameters and ball tests remain exactly those of their input images. The independent arrays are each below 3 MB, but they are annular data with two-jets; they are not the complete closed validation meshes required for finishing the topic.

The [moving-reflection restriction](../results/R939-moving-spatial-reflections-force-a-circle-of-intrinsic-isometries-and-test-the-initial-nonrotational-metric-on-both-hard-circles.md) applies to this symmetry-preserving input even when its free labels are arbitrary. Its two initial mirror arcs have different measured lengths. A separate calculation of boundary energy under the forced hard-circle rotations tests the finite-tolerance version. Repeating the same registration iterations does not by itself remove that geometric restriction.

## Output and recovery

Public run [47515427329](https://github.com/Rogerhu12/math-research-public/actions/runs/47515427329), job 145659780832, attempt 1, trigger `cd13aff09315207007f5c5c4d779c7be8300769f`. Source blob `b52319733af147e719e507152be8430a74d619f5`; input SHA-256 `fdea069a814ebff1692de63627d6c57f2d6c4101a7e7878c7e2a0a6ed882cb9c`.

There are 351 new actual six-jet evaluations, 3,435,110 material points, including the three derivative-check evaluations and the independent checks. Zero old physical directions, area roots or meridian solves are repeated. Scientific time is 449,761,632,603 ns and total time including imports is 450,216,071,286 ns. The summary SHA-256 is `20072457d8c5499a095f24e4dcb70769f58fd32739a5d124bad06fc65f125b35`.

Artifact 15931350931 contains 34,335,286 bytes with SHA-256 `9605f44506832a488ccc898fbf7c91b6b91925ea405196f468358aaedd6cc319`. The entire new five-frame material family is in `five-frame-material-family.npz`, 71,997 bytes, and the twelve `accepted-layer-{frame}-{stage}.npz` files. These controls restore the chosen maps without any old optimizer iteration. The archived native fields, exact fractional certificates, reference definition and independent physical tensors must accompany their interpretation. Applying the maps to a newly changed body requires a new actual tensor comparison and an explicit choice of its common reference.
