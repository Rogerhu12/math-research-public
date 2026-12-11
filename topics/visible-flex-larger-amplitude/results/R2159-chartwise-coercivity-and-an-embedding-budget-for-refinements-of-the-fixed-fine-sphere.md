# R2159. Chartwise coercivity and an embedding budget for refinements of the fixed fine sphere

**Computer-assisted proof.** For the exact R2151/R2155 physical movie \(F\), in the regular material frames of the shoulder and disk, respectively,
\[
 .22777<\sigma_{\min}(DF)\le \sigma_{\max}(DF)<1.554,\qquad
 .86250<\sigma_{\min}(DF)\le \sigma_{\max}(DF)<3.084 .
\]
These hold at every time and material point. In particular the exact comparison metric \(g'_0=(DF_0)^T DF_0\) has minimum eigenvalue greater than .05187 on the shoulder and .74390 on the disk. An absolute operator bound on a Gram discrepancy can be divided by these constants, chart by chart, to bound its relative spectral error. The objects, regular frames and exact seam convention are those of [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) and [R2155](R2155-the-full-time-tangent-rank-and-focal-test-on-the-fine-physical-sphere.md).

## Enclosure on the original initial material charts

Use the rational Bernstein representation of the original R2118 motion \(P\). On the first temporal slab retain the first of its 26 Bernstein controls, which gives exactly the initial surface. There are 4,224 original shoulder rectangles and 2,688 disk rectangles in the two material variables. Subdivide each twice by longitude, giving 27,648 subrectangles. For each let \(A\) have the two tangent vectors as columns, and select the midpoint reference matrix \(C\) from the corner controls as in the run. For any \(A\),
\[
 A^TA \succeq L_C(A):=C^TA+A^TC-C^TC .
\]
The tangent matrices are positive rational Bézier averages of the control matrices, and \(L_C\) is affine. Thus a lower eigenvalue bound checked on every enclosed control gives a lower bound throughout the box. Likewise, convexity of \(\operatorname{tr}(A^TA)\) bounds the trace above by its largest control-wise upper bound. At the pole use the continuous limiting polar frames. The actual columns are \(\partial_x P,\partial_qP\) on the shoulder and \(\partial_r P,r^{-1}\partial_qP\) on the disk.

Write \(L_C=\left(\begin{smallmatrix}l&a\\a&z\end{smallmatrix}\right)\). Subtract the directed upper bound for \(\sqrt{(l-z)^2+4a^2}\) from the lower bound for \(l+z\), then divide by two. The inherited tangent enclosure allows \(5\cdot10^{-8}\) in each Cartesian component. The calculation enlarges each off-diagonal or diagonal-difference absolute bound by \(10^{-12}\), subtracts \(10^{-9}\) from the final lower eigenvalue, and adds \(10^{-10}\) to the trace upper bound. It requires all enclosed centers entering this square-root estimate below 100 in absolute value. All four runs finished with zero uncovered cells.

| Old initial material chart | Lower bound \(L\) for \(\lambda_{\min}(g_0)\) | Upper bound \(T\) for \(\operatorname{tr}g_0\) |
|---|---:|---:|
| Shoulder | .05296996746 | 2.406249185 |
| Disk | .75868165510 | 9.456117557 |

With \(\eta=.99999\cdot10^{-6}\), the original R2118 full-domain relative spectral bound gives \((1-\eta)g_0\preceq (DP_t)^TDP_t\preceq(1+\eta)g_0\). Taking the chartwise square roots, then applying the R2155 tangent perturbation bound \(E=.002372073\) or \(.008519443\), yields
\[
 \sigma_{\min}(DF_t)>\sqrt{(1-\eta)L}-E,\qquad
 \sigma_{\max}(DF_t)<\sqrt{(1+\eta)T}+E.
\]
At the initial time the same inequalities hold with \(\eta=0\). For the associated material normal, R2155's sine estimate with \(E/\sqrt{(1-\eta)L}\) bounds the whole-sphere Euclidean normal difference from the old normal at the *same* point by .0104. [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md)

## Stability under a further fixed-initial position correction

Let \(\widetilde F=F+V\) be any spatially \(C^2\), time-continuous in \(C^2\) material correction with \(V_0=0\). Suppose \(\sup |V|\le .001\) and \(\sup\|DV\|_{\rm op}\le .008\) in the regular charts above. R2159's lower bounds give immersion of \(\widetilde F\). For its consistently oriented normal \(\tilde n\), R2155's plane argument gives \(|\tilde n-n|<.0353\) everywhere. For \(W=\operatorname{diag}(1,1,.12)\), R2151 gives \(\sup|WF|<1.987947\). Hence at \(\rho=.3308\) the strictly positive signed support surplus for the corrected movie obeys
\[
 \tilde n\cdot W\widetilde F-\rho\tilde n\cdot W\tilde n
 >.11476-.001-(1.987947+2\rho)\,.0353>.020 .
\]
The weighted-flow proof in R2155 now gives embeddedness of all slices and
\(\min(\operatorname{reach}(\widetilde F_t),.3308)=\min(1/\max_i|\kappa_i(\widetilde F_t)|,.3308)\), where the curvature maximum is over the entire slice. For either quotient displacement the fixed initial condition makes the loss at most .001. Thus \(\delta_{\rm mat}>.6626545>.2D'_0\), and \(\delta_{\rm E}>.0643545\). This is an explicit perturbation budget for further fits on the *same* initial metric. Their actual curvatures and relative Gram errors must still be enclosed.

## Reproduction

[Complete workflow, commit 7c36ad69](https://github.com/Rogerhu12/math-research-public/blob/7c36ad69368e77c1db15e8f012b525d28746766f/.github/workflows/larger-6b811939-fine-sphere-singular-value.yml) · [public run 48873000540](https://github.com/Rogerhu12/math-research-public/actions/runs/48873000540)

| Section | Job | Artifact | SHA-256 of JSON report |
|---|---:|---:|---|
| 0 | 150294197725 | 16567243806 | b8c208b30f7145260f22dd6a878596734d9bb19e2545242fbfd50faeefa5ab51 |
| 1 | 150294198003 | 16568700738 | e900876e775f991d4015e6fa481d4cfa7a5332dee9ab1f0ac14d2a36a80253b7 |
| 2 | 150294197601 | 16568830662 | 75ad88d4b29f6d5f46c4845d82c656737bf86cfc5f02c3ba33d765aabbd24d8f |
| 3 | 150294197964 | 16568606026 | 6546f27df8d6aefa62ff9c4497ec65fe5244637d6811ec97b9fa0a5739a7a5bb |
