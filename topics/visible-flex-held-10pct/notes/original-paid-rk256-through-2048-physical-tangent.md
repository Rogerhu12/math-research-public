# Complete physical tangent differences for original RK256, 512, 1024 and 2048

**Finite numerical evidence.** At the fixed f51939c9 annular input and metric 7dbece97, compare the four independently recomputed nonlinear 1152-stage roots and their complete physical tangent matrices. All four original source receipts identify the same material input. The 98 by 32 matrices are the assembled long-double outputs with binary128 transfer computation at each mesh. The original finite native root and tangent calculations were not repeated.

The original RK2048 receipt compares against RK256, not RK1024. Run [46993326360](https://github.com/Rogerhu12/math-research-public/actions/runs/46993326360), job 143865918294, recovered all four actual matrices and computed the missing adjacent differences. It uses `paid_rk_physical_ranges.py` from commit 6bd2ac0c8c22093174c9627608d3bb2fbae1cfbf, authenticates the four complete.json receipts and the four original binary matrix hashes, and applies the original `native_graph_physical.py::blocks` projection to each difference. ZIP HTTP range requests fetched 49,694, 50,332, 52,987, and 52,540 bytes respectively. No other archived state was required. The small receipt is in artifact 15667296449, ZIP SHA-256 731f45f1ccf51d7ffa3ec8964333d8a8eb058b3baecdc39d819a4e2b36e732a7.

| Original steps | Artifact | SHA-256 of complete physical.npz |
|---:|---:|---|
| 256 | 15598999782 | 16560ba7f4c4c0c1cb04e2ba5aa1b75891512f7bf5897d4c511a1f3b2a4bfe25 |
| 512 | 15622250119 | 2efd15384d77a3e5e5a2db1ac8e993ee42f0db6d250d49a6335c7e8eeeed9fb7 |
| 1024 | 15632830389 | 8a0034ab897f3b0e8347d5c4c66450ff86ada98a64b60467d9252c7fd1eea0bf |
| 2048 | 15659862836 | c327f2d36c18072a7bb0293147e894cc5f1836f326e5ac13211b218951d1a34b |

| Old minus new | Maximum normalized slope | Zero-based peak | Maximum nonconstant second | Maximum mean second | Maximum of all 98 rows |
|---|---:|---:|---:|---:|---:|
| 256 minus 512 | $3.631643633039694\,10^{-8}$ | $(32,31)$ | $1.7412788062571433\,10^{-11}$ | $1.624407026175149\,10^{-17}$ | $1.2310656383185403\,10^{-7}$ |
| 512 minus 1024 | $2.1234386171631315\,10^{-9}$ | $(32,31)$ | $8.96581026864573\,10^{-12}$ | $2.2595612021844992\,10^{-17}$ | $7.198097007332649\,10^{-9}$ |
| 1024 minus 2048 | $2.728308734489815\,10^{-10}$ | $(31,30)$ | $2.4655978238775743\,10^{-11}$ | $2.4002551997337432\,10^{-20}$ | $9.248504184711237\,10^{-10}$ |

The 32 identity rows agree in all three comparisons. The last slope maximum changes location. The $(32,31)$ signed component alone is about $-1.23449\,10^{-10}$ there. The nonconstant second block is nonmonotone at these scales; the RK2048 physical re-evaluation reports a $1.56902\,10^{-11}$ difference between the stored-graph and higher-precision-graph reconstructions in that block. These data establish finite time refinement of the complete physical projections. They supply neither an ODE truncation proof nor radial or angular convergence for the entire closed family.
