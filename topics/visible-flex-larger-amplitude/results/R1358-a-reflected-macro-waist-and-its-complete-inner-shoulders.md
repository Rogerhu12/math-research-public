# R1358 · A reflected macroscopic waist and its two complete inner shoulders

Let \(g=ds^2+r(|s|)^2dq^2\) on \([-L,L]\times S^1\), with \(L\) the stored binary64 value \(0.4930950927251548\). The physical archive
44a35df529002c0a34c9662b9893a095805b4fb6cc726c55dc2dafe1dd8e5c55
defines a \(C^2\) embedding \(X\). Its entire relative Gram error is strictly below \(10^{-6}\), both principal curvature moduli are below \(3.84\), and \(|X|<1.27\). Its normal map \(X+hN\) embeds the whole closed product for \(|h|\le .255\).

Writing \(D=\operatorname{diam}X\), the movie \(F_t(s,q)=X(s,q+\pi t/2)\) has \(\delta_{\rm mat}>.5199>.2D\). Its image is constant and its angular shifts preserve \(g\). The two exterior continuations, a genuine image change and fixed-input convergence to the original solver tolerance remain open.

## Physical map and frozen target

On \(s\ge0\) read the knots, the three radial position jets and all 257 real-FFT coefficient pairs from the archive. Each component is its quintic radial Hermite interpolant and real trigonometric polynomial of degree at most 256, with unit weights at the zero and Nyquist frequencies and weight two in between. On \(s<0\) reflect the axial coordinate through \(x=0\) and retain the same \(q\). At the waist the stored axial position, transverse first derivative and axial second derivative vanish coefficient by coefficient. These identities match the reflected two-jets, including the mixed derivative.

The same archive fixes \(r(0)=0.8590125446526646\), \(r_s(0)=0\), a constant-radius initial interval, and the knots and coefficients of the subsequent cubic acceleration \(r_{ss}\). Integrating twice with rational endpoint propagation defines \(r\). Interpret every defining binary64 coefficient as an exact dyadic rational.

The planar seed uses a positive degree-24 Bernstein polynomial in \(\cos^2\phi\) for its radius of curvature; two moments prescribe perimeter and cardinal-axis difference. Its radial field has 40 spline spans and stretch 1.22 beyond the hard cylinder. The meridional frame integration uses 40 even angular modes and \(m(0)=0\). All checks below act on the actual archived Cartesian map. At the old material latitude .224 its new terminal radius and signed slope are \(0.9892330290939548,-0.48436841172697104\). The latter differs from the old value \(-0.4843684117269706\); this result makes no seam identification with an exterior donor.

## Continuous Gram bound

Intersect all 897 Hermite cells with every radial metric break. On each of 937 intersections restrict the exact Bernstein controls of \(X_s,X_q\) and calculate the degree-ten controls of \(r^2\). Let \(b\) lower-bound \(r\) on that piece. Bound the matrix with entries
\[
 E=|X_s|^2-1,\qquad F=X_s\cdot X_q/b,\qquad
 G=(|X_q|^2-r^2)/b^2.
\]
Conjugation by \(\operatorname{diag}(1,b/r)\) is a contraction.

At 4096 angular nodes both signs of every matrix control pass the outward leading-minor test at \(10^{-6}[1-20(512/4096)^2]\). Cartesian coefficient absolute sums are below 31, component magnitudes at the nodes below 3.999, and there are fewer than 513 Fourier terms. The R1348 dyadic-root and accumulation bounds with \(\gamma_{2\cdot513+4}<2.4\cdot10^{-13}\) give component errors below \(8\cdot10^{-12}\). After Bernstein products and \(b>.8\) normalization the entry allowance is \(2\cdot10^{-9}\). For every radial point and unit polarization the residual has trigonometric degree at most 512. The R1348 second-derivative and nearest-node inequality gives the full-circle bound. Reflection preserves both metrics.

The actual public calculation passed all 937 intersections with zero unresolved cells. Its auxiliary control envelope was \(2.109021803084292\,10^{-7}\); the conclusion uses the directed PSD tests and full-circle inequality, not this auxiliary diagnostic alone.

## Normal coordinates

For \(V=X_s,U=X_q,n=V\times U\), the nine R1351 rows test both signed curvature matrices by leading minors, the radius-square margin, angular orientation, the axial-angle projection determinant, \(|n|\), and
\(-X_\perp\cdot n_\perp-.255|n|\). The respective outward lower bounds on all 897 radial cells and all angles exceeded
\[
 .40163,\ 1.46301,\ 2.96216,\ .20692,\ .03972,\ .50964,\ .37609,\ .85710,\ .12896.
\]
The Taylor enclosures use every radial Bernstein control and every stored angular mode. Reflection preserves the bounds for the joined surface and its continuous normal \(N=n/|n|\). The last row keeps the transverse projection nonzero throughout the offset range. The exact R1351 determinant/Frobenius comparison of the fundamental ellipse with the higher waist harmonics gives winding one.

At the positive end write \(Y=X+hN\) and
\(\omega=Y_yY_{qz}-Y_zY_{qy}\). The 256 offset subintervals gave
\[
 \omega>.17028,\quad
 \omega(\partial_h x)_{\arg Y_\perp}>.02591,\quad
 .17983<x<.62441.
\]
The reflected end has negative \(x\) and the opposite derivative sign. For each fixed \(h\), the two ends are disjoint winding-one graphs in the \((x,\arg Y_\perp)\) cylinder. The projection of the interior has positive Jacobian by the last geometric row and \(\det(I-hS)>0\), where \(S\) is the shape operator. Its degree between the two graphs is one, and outside is zero. Every interior preimage contributes \(+1\), giving one sheet including the simple edges.

At fixed projected coordinates the allowable \(h\) form an interval by the edge derivative signs. The spatial normal Jacobian remains nonzero since \(.255(3.84)<1\). The transverse radius therefore varies strictly monotonically on that interval, proving injectivity between different offsets. Compactness yields the asserted embedding.

## Material displacement and scope

The exact waist cardinal Fourier coefficients give half the long antipodal \(z\)-coordinate difference less half the sum of the absolute coordinate differences of the short antipodal pair, greater than \(.5199\). The final material phase exchanges these chords. A rigid motion, including a reflection, preserves the initial chord length, and a maximum alignment error \(e\) can change it by at most \(2e\). This proves the material bound.

Since \(D<2.54\), the certified normal half-width also exceeds \(.1D\). Reach of a surface with boundary additionally involves its boundary normal cones. The result supplies an annulus, not a closed surface. A closed movie requires both exterior continuations, their global geometry and a genuine image change. Fixed-input refinement of the physical Gram error remains distinct from this finite-tolerance certificate.

## Public reproduction

The main push 7d2adb63fc3605f1689a780390d9a2e750d2754f and [Actions run47592711458, job145902532589](https://github.com/Rogerhu12/math-research-public/actions/runs/47592711458/job/145902532589) reconstructed the authenticated inputs, the parent radial design
806062c05054b26a5e8a9776a671ba8a6bbf031e22f48398291f79b513548376,
and the exact physical archive. Both SHA gates, 937 Gram intersections, 897 geometric cells and both reflected ends passed. The complete actual scientific output was read.

The job used computations/199e704e_normal_waist_sleeve.py (SHA01687560a5ec0afd0acfcf84047b2decea73b3b9ef4f79530d30814f97ad0ea7) and computations/199e704e_normal_waist_sleeve_check.py (SHAa5e42bc5442930961961843563420528dfb6e534ac211a4ba7ef7d3e0abf614e) under visible-larger-199e704e-waist-sleeve.yml. Artifact15963757168 has 12,999,188 bytes and ZIP SHA-256
f29ef65316295d4e0f83afd45396e1076d6faaaab7b5cb9c101dc9fe629005b8.
The archive is a derived output, retained as an Actions artifact; the public source chain does not depend on the older private GC continuation arrays.
