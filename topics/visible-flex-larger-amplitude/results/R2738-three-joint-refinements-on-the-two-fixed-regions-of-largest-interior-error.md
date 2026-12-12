# R2738. Three joint refinements on the two fixed regions of largest interior error

**A fixed comparison set for all three physical resolutions.** Take
$$
 J=[1/3,3/8]\ \cup\ [5/8,2/3]
$$
in the original clock, using the stored binary64 endpoints. This contains both degree-eight peaks of R2586 and R2714. Keep the initial embedding and its metric fixed as in R2530 B. Refine the angular frequencies, both radial meshes, the positive-clock grid and the validation of the Cartesian positions. The following are **measured spectral peaks in ppm** in $J$, rounded up. Each column decreases along both mesh changes.

Mesh|Positive clocks|Linear|Quadratic|Quartic|Degree eight
---|---:|---:|---:|---:|---:
$(164,107,62)$|26|18.507814|7.619780|1.376577|.566449
$(244,142,69)$|38|8.236378|2.848373|1.270764|.321786
$(434,284,83)$|62|5.708480|.716701|.059483|.000782

Use the original R2586 and R2714 probes in the first two rows. For the first row the complete intervals 8 and 13 extend beyond $J$. The maxima on these two intervals occur inside $J$ in all four columns, at the stored clocks $.375$, $.350296875$, $.6366757916666667$, $.6394674583333333$ respectively. See also the physical lower tests of R2726 and R2730. For the second row use intervals 12 and 21 exactly. For the third row the two regions split at the stored $17/48$ and $31/48$. The degree-eight measured peak and the largest RMS in **ppb** over the four full intervals are as follows.

Interval|Time of peak|Spectral peak|Largest RMS
---:|---:|---:|---:
20|.3420510417|.528374|.081249
21|.359759375|.037729|.013268
36|.637884375|.781931|.182211
37|.6458333333|.308611|.086693

**Third mesh.** Use R2606 endpoint positions, keeping all three background layers and the exact displacement secants. On each subinterval use the seven R2586 internal corrections with the mesh of its own endpoints, solving each independently from zero with the three penalty fractions $8\cdot10^{-11},4\cdot10^{-13},4\cdot10^{-14}$. The time polynomial is interpolated in the *position increment*, with the same auxiliary endpoint tensor interpolation and quadratic retraction as R2714. The working rule has five probes per span at shift .5. Audit on seven probes at shift .671, the two angular axes and the independent angular grid of the program. For each interval use all nine Lobatto parameters and twenty uniform probes shifted by .369. Reconstruct the actual Gram against the initial metric. Comparisons involve different audit grids. Establishing the decrease of true maxima needs additional continuous enclosures. These four intervals do not estimate the rest of the third mesh.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/9b8448dfa08ed94c50ae624b443aa699c044dc8e/.github/workflows/larger-6b811939-all-material-third-grid-physical-corrections-on-the-first-thirty-two-intervals.yml) · [Public run 48966847092](https://github.com/Rogerhu12/math-research-public/actions/runs/48966847092) parts 0 and 1. Part 0 contains 36 and 37. Part 1 contains 20 and 21. The other two meshes and hashes are in R2586 and R2714. Rows give part, SHA-256 of coupled-state.npz, artifact ID and archive SHA-256 followed by SHA-256 of coupled-report.json in part order.

```
0 de3815a4728f7ba8ba6a7802494f3611cc6ef3fcbf0bbf7b366026c75cb20dc2 16615491506 9be3ddc2b54cae5ce7409e753e22a63ec4880241e31703441b8526a58e2d10a5
1 c95f49460cef898a4eb012c964eebef2c5aebd272367f39d02fff8b95aa18a63 16614589178 ccddf67fd1dd4170f42a95a72588ecae3909f13cd01e33440499454a4f2fbf02
6778cdc1337e16152432ed5dcc72c6a6940e0db9b73008c587349f320d552c95
490c82309c9fb380b385e400b8840705e4d0d76e836204b0d6ec4e5207d75614
```
