# The actual eighteenth material chart is a global C2 disk diffeomorphism

**可信度：全域结论已由精确系数包络与解析逆定理证明；不包含物理管或共同度量完成证明。**

The actual chart is exactly the chart in [the eighteenth coupled C2 sphere](2026-12-08-two-actual-coupled-chart-and-physical-steps-retain-the-eighteenth-C2-sphere.md). No coefficient, cutoff, physical point or density parameter was changed. Its parent run is 48020305227, artifact 16159966329, and its exact parameter-file SHA256 is **67bcbcfd67d4433d6e771afcac23b9f8f037d9dc2b6a43c684cd79522f9431a1**.

The new native proof [48044176694](https://github.com/Rogerhu12/math-research-public/actions/runs/48044176694), job **147400920691**, trigger **97a6fb1d0de35d2b201acd4365119a965e9ddab4**, source **5cf83201edead57e77aa340e7febfc235fde4fc8**, applies [the exact Bernstein subdivision theorem](../results/R940-exact-Bernstein-subdivision-sharpens-the-whole-C2-material-chart-inverse-certificate.md). Configuration SHA256 is **a3217639e4c3b77d3dec0933ba7adebc900dfcbaf29a30d1eeefdb7e3e92378b**. Scientific enclosure time is .210132064 s and complete certificate time .248779843 s.

At 192-bit precision, all 856 original disk-intersecting cells are covered. Twelve exact de Casteljau subdivisions produce 892 terminal rectangles; the maximum depth is one. All 904 evaluated rectangles belong to the same original coefficient field, with no unresolved leaf.

The directed uniform estimate is

$$
\sup_{z\in\overline{\mathbb D}}\|DQ(z)-I\|_{\mathrm{op}}
\le 0.8722407412246782<1.
$$

The cutoff makes $Q-I$ identically zero on an open collar of the circle. Extending this displacement by zero to the plane, the proven derivative bound makes it a strict global Lipschitz contraction. The contraction equation for each inverse image, together with the positive Jacobian homotopy, proves that $Q$ is a global orientation-preserving $C^2$ diffeomorphism of the disk. The directed quantitative consequences are:

| Whole-domain quantity | Proven bound |
|---|---:|
| Minimum singular value of $DQ$ | at least .12775925877532177 |
| Jacobian determinant | at least .016322428202819636 |
| Inverse Lipschitz constant | at most 7.827221366074189 |
| Fixed-point inverse contraction factor | at most .8722407412246782 |

The radial scale interval [.3327772899456533,.3327772899456535] encloses both mathematical $2\pi/P$ and the retained binary implementation. All spline coefficients, dyadic rectangle endpoints, polynomial conversion and subdivision are enclosed directly.

The previous sufficient bound 2.525280500982498 from run 48028648359 was inconclusive. This new result tightens that proof enclosure; it is not a rerun of the previous certificate or of any construction step, PDE or optimization.

Native certificate artifact **16159313451**, **2157 bytes**, SHA256 **b4490407ee2c1a1a89eab1e19746a3e90f0aa783450a504ab153bb5988bcfd7b**, name actual-eighteenth-c2-chart-bernstein-certificate-48044176694-1, retains the exact-parent provenance, bound and native receipt.

The active pure material-map successor keeps these exact base chart coefficients. Its complete chart is the composition of this certified base and the separately certified global finite interior maps; each saved composition retains invertibility. The source's earlier boolean flag was initialized from the coarse, inconclusive certificate, so a false inherited flag in that output does not supersede this later proof. The actual base coefficient identity and every map parameter must be verified when attaching the new proof.

If a later physical solve changes base chart coefficients, this certificate must not be inherited as a proof of the changed base. The finite-map factors remain certified, but the changed base requires a newly evaluated coefficient enclosure. The physical sphere's full normal tube, a frozen common metric to $10^{-6}$, and fixed-input refinement remain open.
