# Physical ellipse sections on the complete contact torus

In each oriented spine-normal plane choose the boundary of an ellipse plus a disk of radius \(R\). For semiaxes \(a,b\), rotation \(\beta\), register its material origin at the true support point with prescribed normal. Its elliptic parameter is \(t_0=\operatorname{atan2}(-b\sin\beta,a\cos\beta)\). The physical arclength primitive is
\[
{\cal L}(t)=a\{E(t-\pi/2\mid 1-b^2/a^2)+E(1-b^2/a^2)\}
 +R\arg(b\cos t+ia\sin t)
\]
with the continuous argument. Thus \(t(q)={\cal L}^{-1}({\cal L}(t_0)+Pq)\), \(2\pi P=4aE(1-b^2/a^2)+2\pi R\). Evaluate each true world point by subtracting the contact support point, rotating the resulting planar vector, and adding the real contact position. Both the direction and the physical center may change between phases. The exact native component \(G_{qq}=P(s)^2\) holds whenever the physical circumference at every longitude is time independent. This registration refers to a physical arclength, not an imposed shift of soft marks. The separate positive-width splice into a matching hard field still requires checking on each actual surface.

Run **47999761635**, job **147251756405**, tested 432 whole profiles and restored five at seven times. One gave actual sampled chord displacement divided by initial diameter **.374297** and half the diameter change **.370475**. The same object had a near-singular sweep, curvature times the requested radius about **11877**, and opposite-center residual **−.88603**. It cannot be used as a thick completion. Artifact **16140274528**, 9,033,616 bytes, SHA-256 `8969db7acbd97f2076bbae3e4e2458ef9e4d3f3eb319e71a6f59dd1702f32304`.

## Directional allowances

At spine foot \(s\) and any other foot \(s'\), a displacement \(z\) in the normal plane of \(s\) is on the nearer side of the bisecting plane precisely when
\[
2z\cdot(\Gamma(s')-\Gamma(s))<|\Gamma(s')-\Gamma(s)|^2 .
\]
For an entire convex section the left-hand maximum is its planar support function at the projected spine chord. This is a linear constraint on that support function. Taking all feet controls nearest-spine registration. It does not by itself control the two principal curvatures of a section varying from one plane to another. The next input imposed these allowances at all stations of five times to select one smooth longitude-dependent width function. Eighty full designs were evaluated; three independently refined cases used nine times and \(128\times144\) surface stations.

The first inversion implementation sometimes missed the physical arclength by **.293**. Its large strain and curvature diagnostics, run **48000621534**, are withdrawn. The repaired source brackets the entire lifted arclength and rejects any pointwise equation residual above \(10^{-9}\). Run **48001044849**, job **147255935486**, bounds the measured inverse residual by \(2.76\,10^{-14}\) in the three nine-phase fields. The independent native circumferential metric agrees to \(1.81\,10^{-12}\). The other components are significant: the best reference-relative log is **1.03892**. The three true focal ratios span **4.912 to 16.027**, the opposite-ball residuals range from **−.116 to −.060**, and the largest marked fraction is **.08545**. These physical candidates fail before accepting a common-metric step. Artifact **16140183948**, 9,938,333 bytes, SHA-256 `b8f7487cf4ff8135fc0f31f3d50dd390443c766aa182058c091361f02a2f27f4`. The residual-checked source is commit `242300d6892c22b4947a668c2acf65460fa46a74`.

The global scalar equations for \(G_{sq},G_{ss}\), the periodic Euclidean frame and the material restriction of rolling a fixed centrally symmetric noncircular section are in [the whole-section reduction](../results/R940-the-entire-signed-bour-branch-and-a-short-return-route-exclude-the-artificial-chord-while-registering-all-genuine-planar-sections.md). Freeing the underlying hard metric, the two pitches and their entire signed return changes both the initial surface and its intrinsic metric.
