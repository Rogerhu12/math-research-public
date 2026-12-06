# R497. A continuous complete-angular residual for the final physical scalar

Let \(v_c\) be the single balanced C4 scalar of the final physical refit, with the exact metric of [R487](R487-an-exact-smooth-threefold-metric-with-exactly-two-simple-turning-circles.md).
The angular degree is 96 in the Möbius coordinate \(y\), the warp is the binary64 dyadic represented by .43, and the radial clock has 7232 nodes.
Both physical controls are the dyadics represented by
\[
 \eta=4.061398403453756\,10^{-6},\qquad
 \lambda_{\rm metric}=6.581255954053919\,10^{-7}.
\]
The finite scalar multiplier \(-4.361545677185582\,10^{-14}\) is a different quantity. It is not set to zero in defining the candidate and is not subtracted from the residual below.

**Proved.** On the entire closed annulus between its two finite polar cuts,
\[
 \sup_\tau\sum_{n=0}^{194}|F_n(\tau)|<1.884828\,10^{-9},
 \qquad
 \int\sum_{n=0}^{194}|F_n(\tau)|\,d\tau<1.004317\,10^{-9},       \tag{1}
\]
where
\[
 F=\det_g(\nabla_g^2v_c-g)-K_g(2v_c-|\nabla_gv_c|^2)
   =\sum_{n=0}^{194}F_n(\tau)\cos(ny).
\]
In particular \(|F|<1.885\,10^{-9}\) at every radial and angular point.
No radial sampling remainder or omitted angular mode remains in (1).

The full radial coefficient envelope \(B_n\ge\sup_\tau|F_n(\tau)|\) is recorded in the short receipt. It also proves the following distinct weighted bounds:

| \(s\) | \(\sup_\tau\sum_n(1+n)^s|F_n(\tau)|\) | \(\sum_n(1+n)^s\sup_\tau|F_n(\tau)|\) |
|---:|---:|---:|
| 0 | \(1.884828\,10^{-9}\) | \(2.303963\,10^{-9}\) |
| 1 | \(2.549344\,10^{-8}\) | \(3.898289\,10^{-8}\) |
| 2 | \(2.507110\,10^{-6}\) | \(3.347163\,10^{-6}\) |
| 3 | \(2.479664\,10^{-4}\) | \(3.138679\,10^{-4}\) |
| 4 | .024631888 | .029946951 |
| 5 | 2.455697 | 2.891776 |
| 6 | 245.613394 | 281.876971 |

Every entry is an upper bound, rounded upwards. The supremum and the sum have deliberately not been interchanged. These weights refer to \(y\), not to unpriced physical-angle derivatives.

The same whole-radial envelope gives genuine complex-angle bounds:
\[
 \sup_{\tau,\ |\operatorname{Im}y|\le\sigma}|F(\tau,y)|
 \le\sum_{n=0}^{194}e^{\sigma n}B_n.
\]
Directed summation of the published envelope gives:

| \(\sigma\) | Whole-radial complex residual upper bound |
|---:|---:|
| .035 | \(1.198767\,10^{-8}\) |
| .045 | \(2.792641\,10^{-8}\) |
| .065 | \(1.804539\,10^{-7}\) |
| .10 | \(5.582312\,10^{-6}\) |

This is a complete residual certificate for a specified candidate. It supplies neither a zero of the nonlinear equation nor the full mixed Jacobi inverse.

## The exact candidate and its identity

The [physical reproducer](../notes/2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs), source commit
0919cd7f8ddc95004dd079db531d8c28d0a0c299, generates this numerical state from the retained original input and then freezes all its nodal data as dyadics.
The final state, interpreted as consecutive little-endian binary64 rows, has SHA256
\[
 \texttt{27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203}.
\]
The SHA256 of \(\texttt{JSON.stringify(times)}\) is
\[
 \texttt{86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8}.
\]
These are different serialization conventions; the clock hash is not a binary64 byte hash.
The certificate checks both before performing the new observation.

For each angular mode, the acceleration is the quintic Hermite polynomial determined by the frozen values \(q,q_\tau,q_{\tau\tau}\) at consecutive true material-clock nodes. Integrating it twice gives a degree-seven scalar and a degree-six first derivative. The two central acceleration bubbles on \([5.05,6]\) make both final value and final first derivative agree exactly with the frozen northern traces. Their acceleration degree is at most seven, so the scalar degree in that interval is at most nine. The acceleration and its first two derivatives are continuous at every knot and bubble endpoint. Thus this is a C4 scalar.

The [bidirectional Bernstein evaluator](../notes/2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs), commit
2c7fcb5bc464cabca4cd45d389e144ee268255fb, integrates from the southern trace to the left bubble edge and backwards from the northern trace to the right bubble edge. The central two coefficients are determined by the exact two endpoint discrepancies. This represents the same two-moment-balanced field without accumulating a long northern interval uncertainty.

Its primitive \(\texttt{originals}\) encloses both the exact Hermite controls and the frozen floating power evaluator in one interval hull. In particular the exact C4 Hermite definition is enclosed; the proof does not infer C4 regularity from rounded power coefficients. Restriction to the common clock uses exact dyadic de Casteljau operations. The two bubble controls and their moments are rational. The final interval check confirms agreement with the backward northern trace.

## The metric is enclosed between all radial nodes

The material variable \(\tau\) has zero at the southern finite cut. The 61-knot metric uses \(T=\tau-S\), where the genuine southern shift is
\[
 S=\log\frac{e^4+\sqrt{e^8-.998^2}}{1+\sqrt{1-.998^2}}.
\]
The shift is enclosed, rather than replaced by the floating value used by the design evaluator. The metric is defined by \(u=w_\tau/w\), \(k=-u_\tau=w^2K_g\), its original three smooth charts, the exact amplitude secant, the compact thin-island repair, and the physical logarithmic bump.

The [metric model](../notes/2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs), commit
e5a4ea48cf040c9bedbbf9782cb0a6e06c10441d, evaluates these exact definitions using directed \(2^{-160}\) intervals and normalized Taylor jets.
On each closed cell, the model retains time powers zero through eight. Its ninth derivative range supplies the uniform Taylor remainder. Both physical controls are passed explicitly.

At a flat logistic tail, the function and first derivative errors are paid uniformly. For normalized switch variable \(x\le1/64\), the function is below \(10^{-27}\) and its derivative below \(10^{-23}\); the latter is divided by the actual switch width. The symmetric upper tail is treated at \(x\ge63/64\). For the compact bump at \(|z|\ge.995\), its value, first derivative and second derivative are bounded respectively by \(10^{-42}\), \(10^{-37}/r\) and \(10^{-32}/r^2\). The stronger fourth-power bump obeys the same conservative bounds. All these errors are propagated through products. They are not assertions about arbitrarily many derivatives of a flattened replacement.

The [primitive enclosure](../notes/2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs), commit
12e23296d4e78320a54025bceb8ea328bd9402b0, starts from the exact \(\log w=-4\) at \(\tau=0\). It adds all scalar nodes, metric transitions, flat-tail boundaries and bubble endpoints. It integrates the Taylor polynomial exactly, encloses the integrated remainder, and propagates the accumulated interval for \(\log w\). A second Taylor enclosure gives \(w^{-2}\), including the flat-logarithm error.

The actual successful computation used 11,906 common cells. There were 4,003 metric subdivision decisions; no scalar residual subdivision was needed after this common refinement. The largest local primitive width was below \(1.387\,10^{-20}\); the final accumulated logarithm width was below \(3.132\,10^{-18}\). These are interval widths, not residual estimates inferred from a small floating quadrature difference.

## Complete angular arithmetic

Writing \(a=.43\) as its frozen dyadic, the physical derivative is exactly
\[
 \partial_\theta=J(y)\partial_y,\qquad
 J(y)=3\frac{1+a^2+2a\cos y}{1-a^2}.
\]
Consequently
\[
 \begin{aligned}
 B_{ss}&=(v_{\tau\tau}-uv_\tau)w^{-2}-1,\\
 B_{tt}&=(v_{\theta\theta}+uv_\tau)w^{-2}-1,\\
 B_{st}&=(v_{\tau\theta}-uv_\theta)w^{-2},\\
 W&=2v-(v_\tau^2+v_\theta^2)w^{-2},\\
 F&=B_{ss}B_{tt}-B_{st}^2-kw^{-2}W .
 \end{aligned}
\]
Every product is a complete cosine/sine convolution. Since \(v\) has \(y\)-degree 96 and \(J\) has degree one, the resulting residual has degree at most \(2\cdot96+2=194\). There is no FFT aliasing and no unknown tail past this degree in \(y\).

The [angular and time algebra](../notes/2026-12-06-e68bc6c3-R487-angular-time-model.mjs), commit
83424a49dc6992969b8e0ac3502aa25a1fb7e4ee, first converts the directed Bernstein controls to normalized time powers by exact integer/rational operations. Its retained time order is six. Every higher time power is charged to the corresponding angular error coefficient. Products include both input-error terms and their product. Any deliberately omitted tiny coefficient or tiny product is likewise added to its error coefficient; none is discarded as numerically irrelevant.

The real coefficient arithmetic encloses each elementary binary64 operation using a relative buffer \(2^{-50}|x|+10^{-300}\), beyond the rounding error of the finite operations in this run. Exact zero insertions need no artificial error. The \(2^{-160}\) interval endpoints are converted outwards. All positive sums, products, coefficient bounds and weighted sums retain outward buffers.

For every cell the final model provides numbers \(b_{n,I}\) satisfying
\[
 |F_n(\tau)|\le b_{n,I}\quad(\tau\in I).
\]
The first bound in (1) is the maximum of \(\sum_n b_{n,I}\); the integral bound is the outward sum of the exact dyadic cell lengths times these bounds. The whole-radial envelope is \(B_n=\max_I b_{n,I}\). This explains both columns of the table and the complex-angle estimate. It also explains why a value sampled at the center of a radial cell is never used as a certificate for that cell.

The largest residual cell is
\([6.248220412663782,6.248226190723334]\), on the northern side. Its bound is
\(1.8848278601488234\,10^{-9}\) before the displayed upward rounding.

## Reproducible receipt and scope

The [complete observation program](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual.mjs), commit
f7a22fc1c8dc8adf825006a9e0c24cc8a320efb6, and its [entry point](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-run.mjs), commit
174e4a69e422b40564798ebaabcca7b4c4234329, produced the
[short successful receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json), blob
b41f7a62f9d789ecb7581208cd2df6ce656cb2d3.
The owned workflow is
\(\texttt{visible-exact-r487-continuous-residual-e68-20261206.yml}\),
trigger commit cf375cb47e65d2d8accccaaef332a6a3551ff020,
run 47661161077, job 146118795838, conclusion success, Node v24.22.3.
Its source entry is frozen at job startup; later changes to another cap wrapper are not silently imported into this completed calculation.

The true polar Dirichlet charts are exact solutions on their own domains. The two trial-to-cap first-derivative mismatches remain separate boundary residuals. Therefore (1) is not a statement that an arbitrarily glued whole sphere already has this smooth residual. Its finite annulus, exact scalar identity, exact metric and all angular modes are the stated objects.

The same run independently produced the conditional complete-positive-cap comparison in [R495](R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md). Its hypothesis \(|F|\le1/600\) is now satisfied by (1) on the same scalar. R495 records the resulting unconditional whole-positive-cap Robin bounds and its true polar interface terms. The original wrapper did not pass the physical bump parameter into its cap metric routine; this is valid here because that bump is exactly supported in the negative band, away from both entire positive caps and the end cells used in that observation. It would not be valid for a middle-band calculation.

Together with [R494](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md), this places a rigorously small continuous residual at the center of a quantified full-image and reach tube. [R496](R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) supplies an invertible infinite radial part. The remaining nodal/angular Schur operator, true phase and border constraints, nonlinear correction, common post-grip closed solution and the required noncongruent isometric family are still to be constructed.
