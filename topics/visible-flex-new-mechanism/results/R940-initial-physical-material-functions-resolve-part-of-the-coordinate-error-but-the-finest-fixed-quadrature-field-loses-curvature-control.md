# Initial physical material functions resolve part of the remaining coordinate error

A coordinate-only enrichment based on the actual initial Cartesian surface reduces the retained complete cap's metric peak from 0.148550979 to 0.091110810 in its first two new spaces. A third, finer space increases the metric peak to 0.125523863 and the curvature peak to 7.619933969. Thus the physical-coordinate basis is usable, but these three fixed-quadrature solves do not give convergence of the actual geometry. The radius, actual waist, initial metric and all hard traces are held fixed throughout.

## Fixed input and genuinely new spaces

The input is the final actual pair of [the independent R301/H1617 joint solve](R940-separating-the-radius-and-harmonic-spaces-improves-the-complete-physical-objective-but-leaves-the-tilted-cut-metric-error.md), artifact 16021181649. Both sets of old functions are reconstructed in their recorded order. Its coordinate two-jet restores within 1.86413e−10; its metric peak and physical objective agree with the saved result to roundoff. No old H1617 solve, waist PDE march or radial optimization is repeated.

For a fixed center C in initial physical space and length scale h, define on the material cap

    q(p) = max(1 − |F0(p)−C|²/h², 0),
    phi(p) = m(p) q(p)^5.

Here m is the same fixed scalar mask whose complete second trace vanishes at the hard circle. The ambient kernel is C4, and its restriction to the actual C2 initial cap is C2. It is a function of the fixed material point, not of the current moving Cartesian point.

For w=F0−C, the ambient derivatives inside the support are

    D(q^5) = −10 q^4 w/h²,
    D²(q^5) = 80 q³ ww^T/h⁴ − 10 q⁴ I3/h².

The material Hessian uses both the first and second derivatives of F0. In the stable orthonormal initial frame,

    phi0_ij = F0_i^T D²(q^5) F0_j + D(q^5)·F0_ij,

before the ordinary second-order product with m. The implementation uses the real initial normal second fundamental form in geodesic coordinates, so it does not differentiate a discontinuous choice of tangent frame.

An independent polynomial calculation restricts the same physical initial two-jet to three material directions, multiplies the resulting scalar polynomials, and extracts their derivatives. At twelve actual points, including the exact zero hard trace and the original worst metric and curvature points, its maximum normalized six-jet discrepancy is 5.013e−16. The first run stopped because NumPy stores the zero polynomial with only one coefficient; the independent check now evaluates its derivative polynomials directly. No derivative tolerance changed. That earlier failure is retained, with zero new coordinate solves.

## The nested physical refinement

The candidate sites are the 3,495 initial material points in the complete tilted-cut region or an ordinary upper-cap region whose retained metric error exceeds 0.04. This candidate set and its error ranking are fixed before enrichment. Greedy physical covering distances 0.24, 0.12 and 0.06 select 226, 360 and 394 new centers. Every support radius is 2.8 times its declared covering distance. All preceding functions remain in each later space.

None of the three 600-center caps is reached. The actual remaining covering radii are below 0.238834, 0.119970 and 0.059983. The new scalar operator blocks have respectively 305,758, 99,979 and 34,487 stored point–function entries per jet component.

| Space | Functions | Metric peak | Curvature peak | Metric objective | Positive upper B peak |
| --- | ---: | ---: | ---: | ---: | ---: |
| retained coordinate field | 1,617 | 0.148550979 | 1.281036934 | 0.0000990931744 | 0.202457993 |
| physical scale 0.24 | 1,843 | 0.106482375 | 1.242987308 | 0.0000821641142 | 0.198042857 |
| physical scale 0.12 | 2,203 | 0.091110810 | 1.800135695 | 0.0000775450141 | 0.328288847 |
| physical scale 0.06 | 2,597 | 0.125523863 | 7.619933969 | 0.0000973436674 | 6.592013933 |

The first two coordinate enrichments reduce the actual metric error; the finest one fails to improve it and seriously worsens the second derivatives. Every weak linear solve nevertheless has residual below 2e−14. The coordinate Jacobian stays positive and the complete hard six-trace error stays below 1.438e−10. Thus a tiny weak residual and exact hard matching do not certify an accurate whole-cap map.

The largest metric residual in all four fields lies in the tilted-cut part. In the last field its row 137184 has initial position approximately (−2.502513264, 2.874965839, 1.191671957) and initial boundary level 0.44883461. It is not an unresolved point adjacent to the hard boundary. The previous best field's error is also in the inner half of the radial parameter disk. The final return, ordinary-cap and polar metric peaks are respectively 0.037321260, 0.079908648 and 0.008098421.

The spatial sampling and its original Delaunay/lumped weak quadrature remain fixed here: 139,699 true material evaluations, 139,319 distinct quadrature sites and 278,224 initial-coordinate triangles. The smallest factor diagonals are close to the stated regularization scales, ranging from about 6.70e−11 to 1.76e−10. No independent quadrature refinement has been performed for these new spaces, so the observed finest-space behavior is not assigned a proven cause. It is specifically not claimed to be an intrinsic incompatibility of the original metric.

## Records and use in the new initial geometry

Successful run 47730622988, job 146338917793, was uniquely triggered by 9bb8baec318521dff7c3068c52731eeb7dc1267a. Source commit 2205564275aec32354a38f3d0cdd9cd4666771c4 has blob f95d7684c128208608c3a9c97356ff48c5154356. Scientific time was 36.196979445 seconds. The earlier zero-polynomial failure is run 47730229369 and performed no new harmonic solve.

Artifact 16021407107 has 169,629,339 bytes and SHA256 0db1b3b44e4bb3466c640a70c283aca83a5bd6f573bd1ffa24505108e4dbee90. It retains all three actual physical fields, their complete two-jets, coefficients, old coordinate functions, new physical centers and scales, the initial actual six-jet and the independent checks. The full machine record is computations/20261207-fixed-radius-physical-material-basis-summary.json.

The physical function construction can be used on a new closed initial cap without assuming a well-conditioned uniform radial chart. Its quadrature must be refined with its actual spatial resolution. It does not transfer the old strongcut metric, its positive-cap branch constraint, or its artificial support-at-least-tube-radius condition to the independently defined rolling crown. No complete same-metric closed motion has been obtained here.
