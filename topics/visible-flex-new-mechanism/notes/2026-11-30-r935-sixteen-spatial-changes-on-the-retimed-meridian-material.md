# Sixteen spatial changes on the retimed meridian material

The public run fixed the new metric `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. The central arclength is $6/5$ and the node-table identifier of the 96-panel shoulder is `19eb02798edf8105aafda74501b12224ef8a5b0bb185c407e72ec1731081de99`. All five rational checks on the central clock, comparison surface and preceding waist inequality passed. The largest relative Gram error on the independent mesh fell from 0.9594972178742383 to 0.9477312736796346. The new target remains unresolved.

| Independent full-body reading | Selected initial body | After 16 changes |
|---|---:|---:|
| Maximum radial Gram component error | 0.9594430453742867 | 0.9461986876549406 |
| Maximum mixed component error | 0.6056478328809061 | 0.6089383849730031 |
| Maximum angular component error | 0.20513036128729123 | 0.20675019631346847 |
| Whole phase-zero diameter $D$ | 3.1844458843225536 | 3.184678096732234 |
| Curvature times $0.1D$ | 3.1887988699488035 | 2.8147474580352596 |
| Minimum squared ordered-ball clearance | −0.05648911839197299 | −0.05051966244594263 |
| Whole-image half-turn separation | 0.7508539080215259 | 0.7943500106915397 |
| Compact weak-measure row | 1.4004607272110698 | 0.3278192652833711 |

The largest radial component changed sign. Initially the metric was compressed at $(y,p,\beta)=(0.5217391304,3.1402558057,\pi)$, with relative radial error −0.9594430454. At the last state it was stretched at $(0.5571739130,0.06550554895,\pi)$, with error +0.9461986877. The last mixed peak was −0.6089383850 at $(0.2826086957,3.6749949807,1.1623892818)$. The last angular peak was −0.2067501963 at $(0.5354347826,5.1455277122,1.1623892818)$. The seam peak was $2.28\times10^{-13}$ or smaller and the mesh reported zero coincident vertices. The final image separation was below $0.30D$.

Full-amplitude three-moment seeds demonstrate the tradeoffs in this material. On the first training mesh, the source-tangent projection had radial component error 0.0839423210 and angular error 3.04532120, with curvature-radius product 20.23071303. The two full helical choices gave radial errors 0.0622326600 and 0.0626711358. Their curvature-radius products exceeded 2,490 and 10,877, respectively. Closing meridians alone does not solve the registered circumference, shear, or reach conditions.

The two independent signed derivative checks on the fixed vector Laplacian, tangential and weak integral rows had maximum errors $2.25\times10^{-9}$ and $6.53\times10^{-9}$. The complete schedule recorded 224 finite Cartesian trials, 16 new spatial acceptances and 9,703 scientific operations costing 626,454,500,053 exclusive nanoseconds. The earlier seven spatial changes provided the initial shape on this new metric. The official artifact holds the original selected seed, controls and final scene digest.

Run `46408006661`, job `141811268332`, commit `7b9705f254a6726fd0539a9165e835132d79982f`, completed successfully at 11:28:59 UTC on 2026-11-30. Artifact `15374067903`, 1,409,711 bytes, SHA-256 `71e02d31a43e7cbc7edbe5feadc8cb33f1bbefc069af446841b88678a7e0890e`. [Public run](https://github.com/Rogerhu12/math-research-public/actions/runs/46408006661)
