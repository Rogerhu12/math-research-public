# A continuous moving closed sphere with a complete normal tube and positive unmarked endpoint distance

For the finite space–time model in run 47589422162, the entire family consists of embedded \(C^2\) spheres, each with reach at least \(603/1250=0.4824\). The starting diameter satisfies \(D_0\le4.823785856\), so the same radius covers \(0.1D_0\) at every time. The initial and terminal images have Hausdorff distance greater than \(0.00337919611004\) after every Euclidean rigid alignment, including reflections. This example leaves the terminal common-metric and marked-displacement targets open. Its independent terminal metric error was 17.204221 ppm.

## The actual surfaces

Take the complete initial sphere of revolution with binary64 parameters \(\lambda=.72,\tau=1.5727236884449778,x=.44972636233747915,\epsilon=.018\), bulge \(-.33\), skew \(-1\). Its waist is \(R(z)=\tau\sqrt{1+z^2}\). Put \(c=(1+(\lambda\tau)^2)x,\ S=\tau\sqrt{1+(1+(\lambda\tau)^2)x^2}, H=\lambda S,T=c+H\). The polar ellipse has \(R_e=\lambda^{-1}\sqrt{(T-z)(H+z-c)}\). Join the waist at \(x-\epsilon\) to that ellipse at \(x+\epsilon\) by the quintic Hermite polynomial with both one-sided values and first two derivatives. Between \(z_0=x+\epsilon\) and \(z_1=c+.68H\) add to the ellipse the term
\[
 -.33 (z_1-z_0)^2\,\frac{64}{12}\xi^3(1-\xi)^3[1-(2\xi-1)],\qquad
 \xi=\frac{z-z_0}{z_1-z_0}.
\]
The bump has two zero derivatives at either end. The authoritative initial definition and independent full initial tube certificate are in commit `909c2b0ffba92638456106d0848cafe5c552c6d4`. The verifier also encloses the written decimal versions of the geometric parameters.

Let \(t=\sin q=z/T\) and \(w=\cos q\) on the upper half. For each of the three material coefficient arrays and each even mode \(n=2,\ldots,12\), write its three stored quintic splines of \(t^2\) as \(a,b,h\). Their Cartesian position contribution is
\[
 w^{n-1}a(\cos((n-1)\phi),-\sin((n-1)\phi),0)
 +w^{n+1}b(\cos((n+1)\phi),\sin((n+1)\phi),0)
 +(0,0,t\, w^n h\cos(n\phi)).
\]
The zero mode is \((wa\cos\phi,wa\sin\phi,th)\). Multiply the \(j\)-th array by the Lagrange coefficient in squared physical time from the linked motion definition, with its prescribed odd or even prefactor. This defines every intermediate surface. All knots and nodal times of the finite motion are read as their exact binary values. Interior knot multiplicity is at most three. Near either pole, horizontal harmonics \(w^m e^{im\phi}\) are Cartesian polynomials in the horizontal unit-disk coordinates, and \(t=\pm\sqrt{1-w^2}\) there. At the waist the horizontal coordinates are even in \(t\) and the vertical coordinate is odd. These facts give both the spatial \(C^2\) joins and continuity into the spatial \(C^2\) topology through time.

## Regular equations through the poles

In the orthonormal frame of the unit sphere use \(P=Y_q,\ U=Y_\phi/w\). Compute the round covariant Hessian entries
\[
 V=Y_{qq},\qquad M=(Y_{q\phi}+\tan(q)Y_\phi)/w,\qquad
 W=(Y_{\phi\phi}-wtY_q)/w^2 .
\]
For one Cartesian harmonic \(w^m f(t)E(m\phi)\), the factors of \(E\) in \(V,W\) are respectively
\[
 w^{m+2}f''-(2m+1)t w^m f'+m(m-1)t^2w^{m-2}f-mw^m f,\qquad
 -t w^m f'-m(m-1)w^{m-2}f-mw^m f .
\]
The factor of the unit angular derivative of \(E\) in \(M\) is \(m[w^m f'-(m-1)t w^{m-2} f]\). Terms with zero prefactors are omitted before evaluating powers. Thus all tested quantities have finite one-sided limits at both poles, for every approaching frame orientation. Rotating the Cartesian components back to the horizontal radial and tangential frame after differentiation leaves only the even harmonics \(n\). In the final ellipse the initial radial factor \(R(Tt)/w=\lambda^{-1}\sqrt{T(H+Tt-c)/(1+t)}\) also has regular derivatives at \(t=1\).

Write \(C=U\times P,\ G=(P,U)^T(P,U)\), and \(J=\left(\begin{smallmatrix}C\cdot V&C\cdot M\\C\cdot M&C\cdot W\end{smallmatrix}\right)\). For the signed second-form convention \(II=N\cdot d^2Y\), the form is \(J/|C|\). Round-connection corrections are tangent to \(Y\) and vanish after normal contraction. The verifier establishes everywhere
\[
 |C|>0,\qquad C\cdot Y>r|C|,\qquad
 |C|G/r+J\succ0,\qquad |C|G/r-J\succ0 .
\]
The three reflections reduce the computation to the upper hemisphere and its first quadrant. The polar tangent plane follows by continuity of the nonsingular Cartesian polar charts.

For each signed normal distance \(-r\le d\le r\), \(Y_d=Y+dN\) is an immersion by the two strict curvature bounds. Also \(N\cdot Y_d>0\). Radial projection of \(Y_d\) is therefore a local diffeomorphism of the compact sphere onto the unit sphere. It is a one-sheeted cover. At each fixed spatial direction \(\omega\), the intersection \(Y_d=R_d(\omega)\omega\) has \(\partial_dR_d=1/(N\cdot\omega)>0\). Thus the leaves are individually embedded and mutually disjoint. Every point at distance less than \(r\) from \(Y\) has a normal nearest segment on the compact surface, and the normal strip gives uniqueness. This proves the claimed whole-surface reach at every time.

## Directed coverage

On each of the 65 original knot intervals, exact blossoms give the six spatial Bernstein controls and the two derivative-control arrays. Exact rational time interpolation gives degree-six Bernstein controls. Arb enclosures are converted to binary64 with exterior nextafter rounding; array addition, multiplication and square roots then carry outward intervals. Physical reference seams falling inside the rounding enclosure of a knot are evaluated from both analytic pieces. Each initial parameter box can be split in all three directions at exact dyadic midpoints. Only unproved boxes are subdivided.

| Refinement | Boxes tested | Boxes established | Smallest strict scalar margin on established boxes |
| --- | ---: | ---: | ---: |
| 0 | 520 | 366 | .59979972 |
| 1 | 1,232 | 979 | .02742291 |
| 2 | 2,024 | 1,778 | .10120211 |
| 3 | 1,968 | 1,811 | .00233193 |
| 4 | 1,256 | 1,256 | .71092083 |

The 6,190 accepted leaves have exact combined normalized parameter volume one. Zero leaves remain unresolved. Each leaf is closed, and the splitting tree includes both children at each face.

## Endpoint image distance

At \(t=7626810815080559/9007199254740992,\phi=0\), a directed evaluation at terminal time gives \(|Y|>2.41527212411004\). The three reflections include central inversion, so the terminal image contains its opposite point. Its diameter is at least \(2|Y|\). For every rigid motion \(Q\), twice \(d_H(Y_1,QY_0)\) is at least the diameter difference. Using the certified initial diameter upper bound and the unrounded outward endpoints gives \(d_H>0.00337919611004\). The estimate concerns unmarked point sets.

Run 47590606195, job 145895846945, trigger `fce6543262fc83c1abe6eb2b2196d6627d4d926c`. The input is the frozen model member `complete-fixed-metric-spacetime-polynomial.npz` from artifact 15961209675, SHA-256 `9a515a789d5b8acb82d14b2966488cd65ad22f704724c5457378b5facb62ca10`. New artifact 15962900268 has 2323 bytes, SHA-256 `6d94eb86ab2838e05bbd00c8e69d2049098906c7ea7080a909b70f974537f375`. It contains the rational volume ledger, complete list of unresolved boxes and the directed endpoint witness.

[Original motion and metric observations](../notes/2026-12-06-47589422162-one-spacetime-polynomial-on-the-extended-ellipsoidal-spindle-preserves-the-sampled-curvature-margin-and-misses-the-terminal-metric.md) · [Polar and interval formulae](../scripts/r940_bound_the_pole_regular_cartesian_two_jets_of_a_spindle_movie_in_its_rotating_horizontal_frame.py) · [Whole-domain coverage and endpoint witness](../scripts/r940_certify_the_normal_tube_over_every_material_latitude_azimuth_and_time_of_the_actual_extended_capped_spindle_motion.py) · [Reproducible input](../computations/closed-spacetime-rolling-certificate-on-the-actual-extended-cap-spindle-20261206.json) · [Run](https://github.com/Rogerhu12/math-research-public/actions/runs/47590606195)
