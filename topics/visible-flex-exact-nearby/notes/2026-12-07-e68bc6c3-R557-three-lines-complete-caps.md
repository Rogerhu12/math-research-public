# Three-lines potential derivatives in the complete same-point cap bounds

**Proved for the same R556 P3/alpha field.** The [directed calculator](2026-12-07-e68bc6c3-R557-three-lines-complete-caps.mjs) combines the actual weighted continuation, the [whole finite Riccati envelope](2026-12-07-e68bc6c3-R557-direct-finite-riccati.md), disjoint finite Sturm annuli and the following analytic improvement. Both full raw/designed caps and both mixed-block orientations retain all their other physical, potential, label and nonlinear terms.

## A smaller rigorous derivative sequence

The [existing complex-potential proof](2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.md) establishes, in normalized curvature coordinate x,
\[
 |V|_{\lvert\Im x\rvert<r}<2\cdot10^{11},\quad r=.001,
 \qquad |V_x|_{\mathbb R}<9 .
\]
No new field evaluation is needed. Cauchy on the smaller strip
\(r'=31r/32\) gives
\[
 |V_x|_{\lvert\Im x\rvert\le r'}<
 \frac{2\cdot10^{11}}{r-r'}=6.4\cdot10^{15}<9e^{35}.
\]
Apply the three-lines theorem to \(V_x\) on each of the upper and lower half-strips. The lifted functions are periodic and bounded, so no condition at horizontal infinity is missing. For \(0\le y\le r'\),
\[
 |V_x(x\pm iy)|\le9\exp(35y/r').
\]
For p=1,...,13, apply Cauchy on the real-centered circle of radius
\(\rho=pr'/35<r'\). It follows that
\[
 \boxed{\quad
 |V^{(p+1)}|_{\mathbb R}
 \le9p!\,e^p\left(\frac{1120000}{31p}\right)^p .
 \quad} \tag{1}
\]
In particular the second derivative is below 883880.026803, whereas the previous available coarse Cauchy upper bound was \(4\cdot10^{17}\). The real bounds \(V_0=v\), \(V_1=9\) remain as before. The implementation intersects (1) with each old proved derivative bound; it changes no actual coefficient.

## Complete finite and infinite assembly

Insert these derivative bounds into the existing Sturm identity
\[
 D_{n+2,k}\le D_{n,k+1}
  +\frac19\sum_{j=0}^n{n\choose j}V_jD_{n-j,k}.
\]
The exact Bell-polynomial column formula and all original actual-label derivative bounds are unchanged. Every finite index interval is retained; the positive disjoint-annulus estimate also remains available. The direct Riccati comparison improves only finite radial factors. For every infinite cut \(K\ge65536\), \(\lambda_K>2048\), so the already proved complete scaled-tail comparison applies without alteration.

Finally replace only the identical factored radial summand in each old positive whole-cap sum. For a mixed block use the two actual radial column factors. No geometric mean of the entire cap norms is substituted. All other costs, both complete endpoint conditions and the northern adjoint remain.

The resulting strict upward decimal upper bounds are:

| material cut J | complete south | complete north | south to/from H=2^50 | north to/from H=2^50 |
|---:|---:|---:|---:|---:|
|16384|12.414845737|682.539516224|.039004861027|.495157297418|
|24576|7.033758344|348.334507039|.028994601487|.354047306866|
|26624|6.285729842|305.096328078|.027380951113|.331420993991|
|28672|5.671659849|269.888551219|.025969985809|.311781591586|
|32768|4.731663850|216.418614549|.023648496507|.279317363679|
|65536|1.985422750|12.441099441|.015124591445|.066944688280|
|131072|.951490278|2.088698685|.010551620415|.023712803137|

The unequal-block columns bound each orientation separately in the same conventions as the preceding complete-cap lemmas. These bounds improve the original P3 angular-band argument. They are not transferred to the fixed-width R571 two-phase field.

## Source, inputs and first execution

Source commit fcaf624d137886398cd7cf4c6e2b91f3f24786ac calls the existing input files and takes the retained weighted-Langer and direct-Riccati JSON outputs as arguments. The actual computation used these already retained outputs in a live V8 cell; no old physical-field producer, old successful job or Gram assembly was replayed.

The complete new JSON(result)+one LF is 13594 bytes and has SHA-256
**8c02ee182968a83ce5c5a0ff6f198bb7a26f0a673095e326d70b2c986ca669c6**.
It contains the directed derivative bounds, all selected finite spectral partitions, all radial prices and the exact Q160 whole/mixed upper integers. This regenerable output is not committed; the source, parameters, identity and digest are retained.

The remaining finite angular inverse, all nonlinear equations and the final closed fixed-metric family are still required.


## The same additive radial and nonradial factors

For use in arbitrary intermediate unequal cuts, the identical positive summands in the complete calculation are given separately below. Each entry is a strict upper bound. For H>=L in this table, each orientation has the valid bound sqrt(radial(H) radial(L))+nonradial(L), with the usual identical halfweights; the more precise H=2^50 bounds above remain available.

| J | south radial | south nonradial | north radial | north nonradial |
|---:|---:|---:|---:|---:|
|16384|0.173298982063|12.241546754889|669.954734377378|12.584781846051|
|24576|0.150878574931|6.882879768602|341.269434862728|7.065072175476|
|26624|0.143760718940|6.141969123033|298.765039796023|6.331288281972|
|28672|0.135211223146|5.536448625526|264.158442686586|5.730108531869|
|32768|0.121511054059|4.610152795390|211.609346430876|4.809268117179|
|65536|0.069066376244|1.916356373446|10.303955795071|2.137143645622|
|131072|0.040636339822|0.910853937576|0.944675629213|1.144023055089|
|1125899906842624|0.000019105759|0.000157477183|0.000337941411|0.000056756530|
