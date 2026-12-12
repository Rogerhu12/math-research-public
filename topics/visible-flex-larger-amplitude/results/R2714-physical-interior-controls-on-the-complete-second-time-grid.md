# R2714. Physical interior controls on the complete second time grid

**The second complete time mesh.** Use the R2566 second spatial mesh $(244,142,69)$ with all 38 positive times. The degree-eight internal corrections have a maximum measured peak below $.322$ ppm over 38 complete-interval audits. Outside just two intervals the largest peak is below $.497$ ppb. In particular the change of spatial resolution together with bisection of the uniform time mesh retains both regions where the error is dominated by the *interior*, far from the size of the two endpoint errors.

Comparison|Positive times|Degree 1|Degree 2|Degree 4|Degree 8
---|---:|---:|---:|---:|---:
R2586|26|21.120|7.620|1.377|.56645
Here|38|8.23638|2.84838|1.27077|.321786

These are upper roundings of the measurements in **ppm**. They concern the same B initial metric and the same real time range. The second row has a smaller measured peak in every column with a denser audit, but comparing two shifted grids cannot by itself demonstrate convergence of maxima on the continuum. The degree-eight entries also do not compare with the newer positive-denominator time law in R2682.

**Construction.** Use R2586's original background plus the secant of the total correction at the two endpoints. At the seven interior cosine parameters add a field in the same spatial mesh as the endpoints, starting the solve at zero for each interior independently. Keep the same auxiliary signed Gram interpolation, five radial training probes with shift .5, three penalized steps and nonlinear quadratic retraction of R2586. Adhesion of the physical positions at adjacent time knots is exact because both added endpoints vanish. Select the corresponding nested controls to interpolate at degrees $1,2,4,8$. At each check measure all three true Gram components against the fixed initial B metric.

The 38 intervals are delimited by the uniform subdivision into 24 and the same fourteen extra clocks as R2566. For each interval audit at the nine degree-eight cosine parameters and the twenty independent fractions $(i+.369)/20$, $0\le i<20$, with seven shifted radial probes per span at offset .617 and both angular axes. Here are details in **ppb** of the two largest peaks and the largest of the rest, using zero-based indices. The last column is the largest per-time RMS on each indicated interval, also in ppb.

Interval|Endpoints|Peak at degree eight|Peak time|Largest RMS
---:|---|---:|---:|---:
12|$1/3,\ 3/8$|37.92891|.35076875|4.78012
21|$5/8,\ 2/3$|321.78512|.64243542|38.31556
37|$.972,\ 1$|.496604|.98791660|.052455

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/666c18bea0a761b7a1441ef3ac1bafb618c03fb5/.github/workflows/larger-6b811939-interior-corrections-on-38-original-physical-intervals.yml) · [Public run 48956613643](https://github.com/Rogerhu12/math-research-public/actions/runs/48956613643). Each row lists part, SHA-256 of coupled-state.npz, artifact ID and SHA-256 of the entire ZIP including coupled-report.json. Part $i$ covers indices congruent to $i$ modulo 13. The file contains all the endpoint clock labels, interior Cartesian controls and shifted measurement records.

```
0 5d972c796543bc3151e0cf93d34fd3cd3763a423837ac6dfb90a3990131baab4 16609254180 62cef1fc4f63de18595450d72fc40fd31bdb27ee8523ad8c616753b478998cd1
1 714febd488d34136992ebb69326eac2d8e0ce2fd21cc3448a439f907e967d347 16609274802 76e53fe721525cfeb830751f7bd6982a43e68ef2872a565d131d9203bbd091b4
2 7c1f40fa1ed3739a7564a0acf27b7276bf855c85216634f0e58ede04f253a212 16610033410 8c6109e965af4c1d1e6aca23c2ce16ffd46d0fa8686bf33b19dc9b1fa811fcca
3 0df255f9c80ce4433a8bce1b47b2ff1bc8e75a193f28c420be6e521a7893b849 16611611216 d179677766e1e9f3a05f102ebb7eaa72fc142bd63d88d6d02b59beb870c8954d
4 af09ff3dac987595776671782d1fa91653ce4809315530fb7996bd5e3f31f0d5 16611608671 3414c29a126200f238d295cd4ae9dde7b7248bac675273388e5ae53e0ed3febc
5 820acb90d6a680fad71132d5900ef7d67b63042178ce862807774227f9971209 16611905811 8a079285057eed9b56b42d8514a03f143e9c8e686e84d831ee32f9509e36d2a0
6 135335089c552f3f54bdf56b1e29ffcc71d9090ab6fa5bf9d7326fb8a6765a9f 16611079495 c4699926d9bda6e18e2e595adda7fd2e2e8b6b3687599be490d4fbf3ee10b03f
7 f7c94902553886faf991a1ccce5f826cf7cabdd32f09204b7a6e20edb5cfae76 16612746741 6cbc4a3fe76fe86b97f510f66614f1d41cac5b8d034196886b2f96a94f636a48
8 cd40fa4444aa8d231108feb72d2d03e26a42c555fcbbc3bee940849b44cbf0bc 16612239029 0a64b00556ffc8983a142c8776502c1f44a317d8bc73edcbafefda5f05b21c8d
9 f8325004e599d9153bbfb1300c1205e9ec41e3b5b83124f51699942708ef5804 16613455758 818875e37880801b58032f8a1d4a0ab1f1c5ab519c383f434ba8c557cc11569f
10 bfc5bfef9e806e10324c86d61cbe596f6ac576ba9fa253da3144ff55fa091d85 16612792390 78102bc564430a704d751666f1e93ae73f8cdb398e0a92e0a7c238194e84a598
11 590208c84133c5d82eae757bbb5bff35aa73f937ebf0db983286c85d1ecf9205 16613942878 40dd74d851faea33f423f71361650259d7b0dcc4ef9b7d3238fce5beb4932102
12 277859a2d91bb3973872b1241481d82e5907716846b2ecdcf21107041edab04a 16614571276 e5a08c499cd109b87a7e3cf323f7e5c66727a235fea13102d40970ef2c17cdb9
```
