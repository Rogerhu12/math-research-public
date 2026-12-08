# A semiconcave core gives a complete signed-curvature cap with a two-sided radius .90

Use the strictly convex core footprint \(\Omega\) bounded by \(\Gamma-.900n\), the .0035 rounded meridian, and the fixed true cylindrical material seats from the [two-unit roof construction](R940-a-two-unit-concave-core-lift-preserves-the-whole-normal-tube-of-four-large-registered-hemispherical-carriers.md). The original upper core roof \(G(x,z)\) is concave, equals the rounded cap graph up to the vertical boundary, and satisfies \(1.36\le G<1.365\). Its lower mirror is \(-G\). For \(X=3.252,\ Z=.195,\ H_0=1.365,\ -5\le b\le .55\) put
\[
 f_b(x,z)=\sqrt{X^2+H_0^2-x^2}-H_0+\tfrac12 b z^2-\tfrac12\max(b,0)Z^2 .
\]
The new solid \(K\) has support footprint \(\Omega\), upper and lower bounding graphs \(\pm(G+f_b)\), and the connecting vertical wall. The upper graph can have positive transverse Hessian. The original bounds \(|x|\le X,\ |z|\le Z\) give \(f_b\ge-.096\); the two graphs stay separated. Their wall therefore keeps the genuine \(|y|\le1.08\) seats. The upper graph is semiconcave with constant \(B=.55\): the meridional roof is concave, the square-root term has negative second derivative in \(x\), and the transverse term has second derivative \(b\).

We use a global one-sided normal inequality for **every** point \(q\) of the solid. At an upper point \(p\) off the vertical tangent, take \(U=G+f_b\) and \(N=(-U_x,1,-U_z)/\sqrt{1+|\nabla U|^2}\). Because \(\Omega\) is convex, semiconcavity along the full segment in \(\Omega\) gives
\[
 (q-p)\cdot N\le
 \frac{ U(q_x,q_z)-U(p_x,p_z)-\nabla U(p)\cdot(q_x-p_x,q_z-p_z)}
 {\sqrt{1+|\nabla U(p)|^2}}
 \le \frac{B}{2}|q-p|^2 .
\]
It applies just as well when \(q\) is on the other graph or the wall, since its height is below the upper graph. The lower argument is its mirror. At the vertical wall its horizontal normal supports the full footprint, giving a nonpositive left side. The upper and lower joins to that wall share the same unique horizontal outward normal: the unsheared meridional normal tends to horizontal, and its sheared correction is proportional to its vanishing vertical component. At the flat/rounded roof seam the two tangent planes likewise coincide. The core boundary is \(C^2\) throughout and has no corners. At each boundary point the proximal outward normal cone of this solid is a subset of the outward ray (the tangent cone is the inner closed half-space); every nonnegative scalar multiple on that ray is accounted for. Interior points have no nonzero outward proximal normal.

In particular, for every \(0<t<1/B\) and \(q\in K\),
\[
 |p+tN-q|^2\ge t^2+(1-Bt)|q-p|^2 .
\]
Thus \(p\) is the unique nearest core point on its entire outward ray of these lengths. Every point outside the core at distance \(<1/B\) has a nearest core point by compactness, and its difference vector is outward normal by boundary regularity. This proves exterior uniqueness for the full solid without assuming that \(K\) is convex. The local second fundamental lower bound in the convex convention is \(\kappa\ge-B\) by the same graph inequality, so \(p\mapsto p+tN\) is regular. The actual sphere \(S=\partial(K+.900B^3)\) is the .900 level. Its normal layers of signed distance \(\tau\), \(-.900<\tau<.900\), are the nonoverlapping core levels \(.900+\tau\) in \((0,1.8)\subset(0,1/B)\). Recovering the core distance and nearest core point determines the layer and material point. The compact regular sphere consequently has full two-sided reach at least .900. No synthetic negative strip is imposed. At \(b>0\), the flat core roof near the origin acquires Hessian with strictly opposite signs in \(x,z\); the regular parallel-surface factors preserve this sign of Gaussian curvature, giving a genuine polar saddle. A closed embedded sphere has positive curvature elsewhere.

For every parameter, \(G+f_b\le\sqrt{X^2+H_0^2-x^2}\). Thus \(|q|^2\le X^2+H_0^2+Z^2\) for the whole core and
\[
 D(S)\le 2(.900+\sqrt{3.252^2+1.365^2+.195^2})<8.864490 .
\]
This proves the entire geometric window independently of numerical normal samples. The physical projection of a lifted roof point is \((x,z)-.900\,\nabla f_b/\sqrt{1+|\nabla f_b|^2}\) on the originally flat core part. The two Cartesian disk two-jets are computed through the genuine sheared normal on the whole roll and through this full expression on the core roof. The material shear on the vertical wall is zero up to height 1.085 and becomes one by 1.36. Its vertical derivative is positive, since the quintic blend has derivative at most \(1.875/(1.36-1.085)\) and \(f_b\ge-.096\).

These are complete candidate initial shapes and can be tested with the single Green functional. Variable material height at the first nonzero Gaussian curvature can obstruct an exact clock of a particular one of these shapes: the equatorial normal geodesics are the original straight vertical lines while they remain on the cylinder, so the first departure of their intrinsic curvature from zero must be simultaneous in arclength on an exactly circle-invariant collar. The family here supplies a controlled shape change in both polar principal curvatures and keeps the rest of the cap available for genuine variations. A common metric of the full moving surface remains to be constructed.

## Diameter and tube refer to the assembled panel surface as well

The actual registered moving patch is the inward indentation on the weak circular cylindrical seat. It deletes the positive-volume piece previously denoted by \(E\), with unchanged open rim. For each frame of this construction the entire unchanged circumference and the full open seat collar occur on the same physical cylinder. Every altered panel point is on the inside of the bare solid, along its true inward seat normal at depth at most .055; these segments are in the solid by the bare tube. Thus the bounded region after installing the panel is a subset of the bare region. The diameter of a compact solid with nonempty interior is the diameter of its boundary: an interior endpoint of a maximizing segment could be continued a little farther. It follows in particular that the **actual assembled initial** \(D_0\) obeys the very same \(D_0<8.864490\). This gives \(D_0/10<.886449\), on the same assembled input where the smaller-radius protected-seat theorem applies with \(r=r_0=.900\): the genuine section has halfwidth \(b_{\rm seat}<1.04<2r_0\), the unchanged full cylinder extends to \(|y|=1.08\), and \(r\le .943\). Its comparison with the two old rolling balls beyond the slab boundaries therefore gives assembled reach at least .900 at every phase. The separate .965 theorem has the additional hypothesis \(r_0\ge .943\); no numerical bound from that larger-radius theorem is used here. The two previously registered material marks and the two close terminal times giving a strictly distinct unmarked image keep their same original seat trajectories. These geometric and marked checks do not assert an isometric soft-cap clock. [Full protected seat with radius .965](R940-the-unchanged-circular-seat-carries-the-moving-panel-through-radius-0965-on-a-convex-periodic-waist.md) · [Actual deleted body and its central volume moment](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md).


## Five actual complete signed roofs

| Transverse parameter | Pole \(K\) | Positive Green price on 18719 nodes | Positive Green price on 66492 nodes | Direct area-minus-length price on 66492 nodes |
|---:|---:|---:|---:|---:|
| −5 | .205358 | 11.501639 | 10.804421 | 10.616394 |
| −1 | .118891 | 11.720714 | 11.217246 | 10.927140 |
| 0 | 0 | 11.789861 | 10.931723 | 11.101956 |
| .25 | −.072869 | 11.864373 | 10.964655 | 11.167430 |
| .55 | −.246023 | 11.982779 | 11.079993 | 11.261805 |

The numerical positive price integrates \(F_h(t)A'_h(t)-L_h(t)^2\). The independent raw column uses \(2\pi A_h-\int L_h^2\). Each uses 256 midlevels between 0 and 8. A level beyond the discrete pole has zero length and zero contribution. At the six highest levels of the first coarse mesh the discrete level set was empty. After that case was caught, the physical field was restored from artifact 16128022990 and each following Green state was saved before level integration. The coarse and fine physical areas at \(b=.55\) were 76.849719 and 76.854329. On the fine mesh between levels .1 and 3 the maximum flux discrepancy from \(2\pi\) ranged from .06058 to .21313. These values still require a continuous PDE and quadrature enclosure for use as rigorous prices.

The five genuine fields had 55553 physical two-jets on each upper disk and their reflected lower jets. On the last signed cap the sample curvature magnitude was at most 1.110241 and the diameter price from the inward centers at radius .900 was 8.848699. The continuous normal tube and assembled diameter follow from the proof above.

The five-state run 47972941831, job 147163282059, preserved artifact 16128787025, 57836212 bytes, SHA-256 544698e413e9ef499967f2a09598460eac6c26bf6cc971b226c906320d261526. It includes the actual physical fields, original registration, discrete Green functions and level traces. [Native result](https://github.com/Rogerhu12/math-research-public/actions/runs/47972941831) · [The same physical Green criterion on the two retained joint-solve branches](R940-one-real-Green-function-compares-two-complete-physical-hemispheres-through-every-piecewise-linear-level.md).
