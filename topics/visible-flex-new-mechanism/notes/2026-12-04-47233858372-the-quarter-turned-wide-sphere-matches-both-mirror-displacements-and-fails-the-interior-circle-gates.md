# The two fitted mirror curves close to numerical precision while their common radius fails three positive-curvature circle tests

The first calculation with the quarter-turned Smyth cap finished on 2026-12-04 UTC, in public Actions run 47233858372, job 144707680218, commit `2175d25da15d4ceb1c3a50e4b408424700a88cce`. The program used the full original cut-68 shoulder, rotated the entire positive cap through the indicated spatial and material quarter turns, and fitted two independent signed turning functions and a shared intrinsic radius. It reused the registered state `1aec9b74608bb1d34c99a89eebe4f8f51e883e602ff1c73374e160118f2089ec`. All twelve new least-squares stages and both whole position reads finished. The outer 11,249,779,211 ns includes the inner 10,533,275,484 ns.

The four fixed ports satisfy the working shape budget 3.22. The maximum absolute meridional or angular entry is 3.1410277372. The four independently measured Gaussian endpoint product mismatches appear in the archive. The original cut-68 potential and the analytic Gauss–Codazzi development are distinct objects.

| Initial turn | Smoothing | Evaluations | Largest endpoint residual | Sampled sign violation | Score |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.012 | 75 | 0.0117286 | 0.0506633 | 0.0506633 |
| 0 | 0.001 | 140 | 0.000123339 | 0.00400161 | 0.00400161 |
| 0 | 0.00005 | 140 | 0.0000150778 | 0.000694528 | 0.000694528 |
| 0 | 0.000001 | 140 | 5.61166e-8 | 0.00000255435 | 0.00000255435 |
| 2 | 0.012 | 80 | 0.0117286 | 0.0506633 | 0.0506633 |
| 2 | 0.001 | 140 | 0.000123858 | 0.00405062 | 0.00405062 |
| 2 | 0.00005 | 140 | 0.00000913888 | 0.000604719 | 0.000604719 |
| 2 | 0.000001 | 116 | 1.73010e-10 | 2.81661e-8 | 2.81661e-8 |
| -2 | 0.012 | 52 | 0.0117287 | 0.0506633 | 0.0506633 |
| -2 | 0.001 | 140 | 0.000123113 | 0.00403808 | 0.00403808 |
| -2 | 0.00005 | 140 | 3.89659e-7 | 0.0000680163 | 0.0000680163 |
| -2 | 0.000001 | 140 | 1.71171e-9 | 7.25429e-8 | 7.25429e-8 |

The adopted candidate has initial turn 2, smoothing $10^{-6}$, common length 1.60086336 and vertical cap displacement −0.0000107343313. The independent 26-point quadrature reads all eight endpoint residuals below $1.731\times10^{-10}$. The rational radius closes both endpoint values and slopes exactly for the frozen dyadic data, stays above 0.47216037, and has $|K|<6.615$ on all eight spans. The positive-Gaussian-curvature sign requirement fails on spans 0, 5 and 6. The reported minimum Bernstein coefficient for the angular curvature budget is −0.29317398. A negative coefficient alone does not establish that a point violates that separate inequality. The three sign violations do certify incompatible definite second forms on complete parallels for the given mirror data. The small residual from the independent endpoint integral is a numerical reading. This radius cannot be used as an admissible full-mirror target.

| Complete bridge diagnostic | 160 angular sites | 256 angular sites |
|---|---:|---:|
| Maximum relative Gram error | 22.7043 | 22.6810 |
| Largest ordered phase comparison | 32596.5 | 36973.9 |
| Maximum principal curvature magnitude | 60806.1 | 15289.0 |
| Minimum sampled area | .0188947 | .0163347 |
| Minimum weighted transverse quantity | −1.26664 | −1.34688 |
| Largest actual radial diameter witness before compression | 3.102644 | 3.102774 |
| Largest actual radial diameter witness after compression | 3.05038114 | 3.05038114 |
| Compressed points | 3194 | 6042 |
| Inward / outward ball margins | −.30305 / −.29485 | −.30068 / −.29965 |

The spatial curvature peaks occur at $(s,u)=(.77723,.62832)$ and $(.65178,.46633)$ respectively, away from both mirrors and their radial seams. On the fine layout the raw first and second axis Gram errors are $2.994\times10^{-7}$ and $5.746\times10^{-8}$. The compression raises the second axis error to .004136. The disk radial clip is inactive at every disk site on both layouts. Its largest fine regular curvature is 3.00878111; its Cartesian pole curvatures are −2.89092646 and −.27974713. The retained shoulder has sampled curvature 3.26243752 here. The two fixed poles lie at heights $\pm1.40998926566868$, hence give an actual diameter lower bound $2.81997853133735$. The whole waist independently gives $D>2.7536$ from the wider-waist support formula: $A>.31+4.45(.2434-.2436^3/6)-.00553>1.3768$. The retained symmetric shoulder gives the separate sampled radius witness $2.84781913$, and the two fixed disks give a $2.92402155$ diameter witness with their actual chosen displacement. The global radius compression supplies an upper bound $D\le6868847718148713/2251799813685248$. The signed balls and shape readings contradict the required thickness for this finite trial.

The bridge differentiates one set of three angular Fourier traces for $X,X_s,X_{ss}$. At the left seam the maximum differences in $X_u,X_{su},X_{uu}$ from the independently stored original fields are $2.933\times10^{-7},2.648\times10^{-5},3.742\times10^{-5}$. On the right they are below $3.12\times10^{-13},3.12\times10^{-13},1.34\times10^{-10}$ respectively. The finite representation and true-donor matching have these distinct error budgets.

The ZIP is artifact 15787229459, 22,175,420 bytes, SHA-256 `da0c875995150180bf53f44f0abe33e1e170d9e6f3ca91d7f6bd663d4b62f363`. The 15,556-byte summary is `6d595e480f3098a3828a7a95b312d3a785ba07270caad1af2c3a88ffaea65290`. The selected 30,059-byte mirror controls are `771968177787c0fe446eb7610766fa2dbae512dce8223c39cbf3c2ad119b0a86`. The coarse and fine position files are respectively 7,707,668 and 14,720,829 bytes, SHA-256 `d5358d42bcaed7d85ab82f176c802bfa5f0d2afa23fd3a14dc7a22090ecf2d71` and `83b3cddc674e73284c2d293d0c589b806e290b93b93719cd1e9bc6413891df6e`. The scientific entry is blob `2a3aa3530116aa5b6871cd8453c129d4d2f8fc6e`, SHA-256 `43d0d68f9602c234daf07251dd95243d467441d989a27e3f392b4ffdc51ea5a2`; the configuration is SHA-256 `363b485f61ccfde04fd3bef530302bfb8b39a55629103a9d3d9142321310799a`.
