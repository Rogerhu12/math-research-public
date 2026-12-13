# An exactly equal-area thick sphere motion below 163.649 ppm

The [sphere on 64 short cubics](R940-one-complete-motion-at-161-ppm-after-joint-in-time-focal-repair-on-the-short-cubics.md) admits an exactly equal-area physical correction on the whole time interval. Put \(Y_t=d_tX_t\), \(d_t=\sqrt{A_0/A_t}\), using the common center of the three mirrors. Then \(Y_0=X_0\), \(D_0<2.986448\), and
\[
 \operatorname{reach}(Y_t)>.29864705989>D_0/10,\qquad
 (1-.00017065)g_*<Y_t^*e<(1+.00017065)g_* .
\]
There is one fixed metric \(g_*\) for all material points and times. At \(t=1-.029598/72\), the same two signed material displacement bounds are \(>.30001696D_0\), and the discrepancy after forgetting the labels is \(>.00003000D_0\). The [area obstruction above 1.2037671 ppm for the original positions](R940-areas-of-the-physical-seventeen-nodes-rule-out-one-ppm-on-the-161-ppm-motion-under-arbitrary-registration.md) is removed by changing these actual positions. A construction at one ppm still requires additional improvement.

## Integral on each real cubic

Use the repaired short arrays of the original verifier at 2ae295ce22ee74aa7e5a85495323b78b65333fd9. The middle physical position induces the center \(W=G_{18}\). The world position is cubic on each real time span, hence \(G_t-W\) is a degree-six matrix polynomial there. Spatial integrations of its seven Bernstein coefficients were archived in [run 49057818719](https://github.com/Rogerhu12/math-research-public/actions/runs/49057818719), job 150902064957, artifact 16661360097. This uses the repaired first file and the original other seven, each with its own fixed member digest. The four angular sections cover all 240 panels, including all radial cells. The physical/material exchange gives the other 32 spans.

For the exact conductivity \(B=\sqrt{\det W}\,W^{-1}\), the half-trace integral \(Q_t=A_{18}+\tfrac12\int B:(G_t-W)\) satisfies
\[
 0\le Q_t-A_t\le A_{18}\frac{e^2}{2(1-e)},\qquad e=.000161.
\]
This follows by squaring the difference between the two singular stretches relative to \(W\). The spatially integrated polynomial used the frozen conductivity on each material cell. Its error against the exact half-trace difference is bounded by \(eM\), with \(M<.586923\) after all symmetry and scale factors. Indeed, in the \(W\)-orthonormal frame the spread between the two eigenvalues of the frozen conductivity is the trace norm of its difference from the actual conductivity, including the common density. Integration gives \(M\) with the half-trace factor. For differences from a distinct endpoint instead of from \(W\), pay twice this bound.

The [directed replay](https://github.com/Rogerhu12/math-research-public/actions/runs/49078326430), job 150967382403 at 7d814f1ae244ac19b80f0e20626ab43f00aa1625, intersects the interval obtained from the middle position with the intervals from both certified physical section endpoints. Six time bisections price each of the 32 Bernstein rows. Artifact 16663902970 has SHA-256 99a12e06786c709bd113fb88a75c7f25d7bdecbbb69f7db117c961ebb200a73d. It gives
\[
 -.000299573475<A_t-A_0<.000144906554,\qquad
 .99999685212<d_t<1.00000650064 .
\]
The intervals include every interpolated time. The exact scalar is continuous since the true area is continuous and positive.

## Metric, rolling radius and both discrepancies

The replay bounds \(d_t^2(1-e)\) from below and \(d_t^2(1+e)\) from above. Use the outward constants \(L=.99983271179,\ U=1.00017399870\). With \(g_*=(L+U)W/2\), the relative error is at most \((U-L)/(U+L)<.00017065\). The original radius multiplies by \(d_t\), and the outward lower product before reporting the scale rounded to decimal is \(>.2986470598948\).

For either displacement functional, uniformly scaling both positions scales the functional, and moving each initial point by at most \(b\) changes it by at most \(b\). The initial image is centrally symmetric, so \(\max |X_0|=D_0/2\). Consequently the corrected displacement is at least \(d_t\) times its original value minus \(|d_t-1|D_0/2\). Apply this at the indicated time to the original signed material bounds \(>.30002116121D_0\) and the unmarked bound \(>.0000332548178D_0\). The centered positive scale preserves the same material marking, the symmetries and \(C^2\) continuity in time (with values in spatial \(C^2\)).

## The 154 ppm certificate on the same positions

The [degree-nine certificate](R940-the-entire-sixty-four-piece-path-at-154-ppm-by-a-degree-nine-time-test.md) proves the undilated inequalities with \(e=.000154\) on the identical positions and with the identical central \(W\). The full radius is at least .298655. Retain the previously directed area computations and their scalar window above. Multiplication gives
\[
 L=.99983970521<.99999685212^2(1-.000154),\qquad
 U=1.00016700333>1.00000650064^2(1+.000154).
\]
The equal-area sphere now has one fixed material metric \((L+U)W/2\) and relative error less than .00016364852 on the whole material and time domain. Its radius exceeds \(.298655\cdot .99999685212>.29865405986\). Its actual normalized positions are precisely those in the preceding sections, so the two displacement tests above apply at the same stated time. These bounds use the existing directed scalar window with its conservative 161 ppm integral remainder.
