# Two physical contact steps on the wide annulus with both normal-ball endpoints moving

The two accepted Cartesian shape changes lowered the peak found on the supplementary fixed-world grids from 13.021922 to 11.835814 (coarser) and from 13.016326 to 11.833801 (finer). The finer ordinary material check returned relative Gram error 0.7423032, ordered phase discrepancy 3.0310315 and maximum absolute principal curvature 11.781371. The remaining fine fixed-world negative and positive normal-ball penetrations are 0.00842772 and 0.01356200. The negative side increased from 0.00739560 and the positive side decreased from 0.01497304. These finite violations still prevent a thickness claim for this position.

The incoming world control is `e871b3a7b22740e28ecce09bd1e29f478dbbcc5fe68b7bc8a18c06c5914d7130` from run 47281688292. The low-penetration underlying world is `4617d3c68af42a56b00f7387d2bddacb7eeab95705726402361342da3cd4d145`. The current material labels are `9b3c27fcb76fb29ef5ed6dca22c156f18b953f8a3e8de245ec398f71e20314c1`. Both independent source arrays, the complete ancestry of the selected world and the frozen metric were verified before the two new proposals. The output file `selected-wide-world-with-finite-moving-contact-cones.npz` has 9970 bytes and SHA-256 `cf656b22615b636f9247051079bd2ac538ffbe4705aa7cc84cfef2ba41dc7ef1`.

## The ten master solutions and eight shape evaluations

Each stage used both moving ends of 128 distinct signed pairs on each of two working grids. The finite convex bound includes the squared radius-graph remainder, both reflected point displacements and the source tangent variation. The independent fixed-source interval for each retained radius site and the six physical derivative trust bounds also stayed active. The incoming penetration is allowed with a 0.00048 allowance on each chosen two-point constraint. Thus a passing constraint can retain a positive penetration.

| Stage / solve | Rows | Excess on the full linear row family | Full six-derivative trust ratio | Retained step after rescaling | Additional moving-pair separating cuts |
|---|---:|---:|---:|---:|---:|
| 1 / 1 | 40338 | 4.482854 | 11.63025 | 0.08598264 | 0 |
| 1 / 2 | 40824 | 3.031803 | 7.562074 | 0.1322389 | 0 |
| 1 / 3 | 41310 | 2.007831 | 7.435318 | 0.1344932 | 0 |
| 1 / 4 | 41796 | 3.364490 | 7.803887 | 0.1281413 | 0 |
| 1 / 5 | 42282 | 0.7470643 | 6.157305 | 0.1624087 | 0 |
| 2 / 1 | 40338 | 5.709021 | 11.73210 | 0.08523623 | 0 |
| 2 / 2 | 40824 | 6.813595 | 12.92998 | 0.07733966 | 0 |
| 2 / 3 | 41310 | 0.8674880 | 5.661384 | 0.1766352 | 0 |
| 2 / 4 | 41796 | 4.143027 | 10.28460 | 0.09723280 | 0 |
| 2 / 5 | 42282 | 0.7458320 | 5.094102 | 0.1963055 | 0 |

All ten master solves returned optimal. The full linear family retained excess after the restricted solve. At each solve, rescaling against the full six-derivative trust rows already placed the proposal inside all selected finite two-point constraints. Their subsequent allowed fractions were 1 on both layouts for all ten proposals. No extra moving-pair separating cuts were inserted after the initial supporting rows. The two-point model supplied an independently checked bound for the chosen pairs. Its separate contribution to the improvement in curvature was not measured.

| Stage | Fraction | Guard | Curvature divided by the design bound | Negative ball cost | Positive ball cost | Working Gram | Working phase | Score |
|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | reject | 3.767135 | 0.05603911 | 0.04221511 | 0.7433368 | 3.050416 | 13.69561 |
| 1 | 0.67 | reject | 3.832634 | 0.03965972 | 0.04448073 | 0.7456621 | 3.098983 | 13.66742 |
| 1 | 0.36 | pass | 3.900717 | 0.02492130 | 0.04658400 | 0.7478086 | 3.153555 | 13.65483 |
| 1 | 0.16 | pass | 3.947628 | 0.02397404 | 0.04792792 | 0.7491737 | 3.189034 | 13.73443 |
| 2 | 1 | reject | 3.499341 | 0.03505637 | 0.04878166 | 0.7385889 | 2.976906 | 13.14665 |
| 2 | 0.67 | pass | 3.624513 | 0.02564690 | 0.04414564 | 0.7416838 | 3.026038 | 13.20479 |
| 2 | 0.36 | pass | 3.748729 | 0.02362196 | 0.04363105 | 0.7445448 | 3.072657 | 13.37311 |
| 2 | 0.16 | pass | 3.832121 | 0.02422358 | 0.04526929 | 0.7463659 | 3.112132 | 13.52643 |

The accepted fractions were 0.36 and 0.67. Each row represents a distinct evaluated world. The reported working costs use the solver's normalization. The independent spatial penetrations below use Euclidean length. The stage directions are `d3b42ac217dd591ce8c7305e68ac9218180740a3af8c8a9750a3c832b799f761` and `3302cfd2d1d5e0b102c948a648e302d1ee90226e45469290fce9fa69e45fcc83`.

## Independent full positions

| Layout | Ordinary Gram / phase / curvature | Supplementary material curvature | Fixed-world curvature | Fixed-world negative / positive penetration | Fixed-source negative / positive penetration |
|---|---|---:|---:|---|---|
| coarse | 0.7423470 / 3.030686 / 11.80313 | 11.81566 | 11.83581 | 0.008332791 / 0.01327423 | 0.004796267 / 0.0008547534 |
| fine | 0.7423032 / 3.031031 / 11.78137 | 11.82260 | 11.83380 | 0.008427720 / 0.01356200 | 0.004797377 / 0.0008547534 |

On the finer fixed-world layout, the negative contact runs from $(0.325356,0.447134)$ to $(0.137277,0.565527)$ with chord 0.2586173. The positive contact runs from $(0.607473,0.311829)$ to $(0.520151,0.125783)$ with chord 0.1446891. All four labels are in the positive world chart. Two fixed hard-source peaks still come from the right rim at original angular indices 240 and 520. The former targets the positive mirror near radial label 0.956762 and the latter the label pair $(0.9,0.42)$ in its reflected quadrant.

The five continuous numerical curvature searches returned 11.83606, 6.775268, 5.637019, 3.266457, 11.83708. The finest staircase of contacts and the numerical curvature searches are diagnostics. Finite direction tests and bounds on selected pairs leave all other pairs and the complete continuous curvature extrema unresolved. The supplementary finer radius-root read retained a 0.16827334 incompatibility with the current design ball at $(0.282,0.245)$ under the current two material labels.

The ordinary minimum area and minimum relative metric eigenvalue were 0.3355501 and 0.2576968 on the finer grid. The continuous radial control bounds and the prior monotone chart remain applicable to the accepted control net. The two finite primary rim fields are clamped. The largest sampled original-donor six-jet discrepancy on the left was about $3.7411\,10^{-5}$ in the second angular derivative. The raw donor and finite Fourier primary therefore keep their separate endpoint comparisons.

## Reproducible data

| Item | Bytes | SHA-256 |
|---|---:|---|
| selected-wide-world-with-finite-moving-contact-cones.npz | 9970 | `cf656b22615b636f9247051079bd2ac538ffbe4705aa7cc84cfef2ba41dc7ef1` |
| moving-contact-world-and-material-0.npz | 2054637 | `135cbb480ba7ea74cfe6fae926297314dd14c6c6b4c1754ba65e81c773f10761` |
| moving-contact-world-and-material-1.npz | 4357100 | `79b82338252a2ebe68852fb25730fd9403544610e52bb83686ddb7e50c6f5487` |
| summary.json | 164664 | `60d577fc11232cec99e3c70fcf43e4393d37982fe3711e366b33a65caa74630a` |
| Artifact 15817739463 | 6578485 | `2aa3feadc514bfc3033eb0fc01a3eada043eea2d8215a01b07a747bff224ff0b` |

The official job completed the two new stages in 458054957837 scientific nanoseconds and 458575322934 outer nanoseconds. No previous discrete path solve or spatial trust master was repeated. The five publication commits, in code, configuration and workflow order, are `cf28360ef3d7db205775a9678f28c6b21f51aedb`, `620e5372fd47fdff2ee5ef5f681e9c739e4c7416`, `be3324c42b596cee0a92ed78f6440b2d8c74dcb8`, `72d642ffb85bda8ed07fed16bc9c96e0874d9351`, `1818a3fd7ce96e4dc7872605bf06484dc91fddb9`. The corresponding five blobs are `836a902fe4128f52708b4a4e7217a26e864a1edb`, `a7480bc04b97f9e3fa344e0ddad8a9531b9267b6`, `551b33e51b9cfcf0907419491e8fc69f932f781e`, `f978bb9aadf1f22e38de4b31a207d83a321be1b8`, `88c520b8748685822d8a990c0f118bf4bd98b19a`. The configuration SHA-256 is `d423acc078dfb5b0db42259804d42c4ca3d2ace2c618a578091303ca9f3e3812`. [Official run and job](https://github.com/Rogerhu12/math-research-public/actions/runs/47286551674/job/144884489464)
