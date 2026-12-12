# R2666. Four ordered whole-sphere errors at 81 over 256

**A second clock with certified ordering on four complete spheres.** At $81/256$ use $E_i$ as in R2630, the R2530 B initial metric and exactly the R2614 fields. On this clock take the R2634 triple-knot field for the last level. The true maxima over the whole sphere, all directions and seam and pole limits satisfy the following strict bounds in ppb.

Level|Spatial counts of the new position field|Lower bound|Upper bound
---:|---|---:|---:
1|164,107,62|.23890640|
2|244,142,69|.09885201|$2/13$
3|434,284,83|.04321057|$2/27$
4|1229,768,92 added to level 3||$1/110$

Hence $E_1>E_2>E_3>.01>E_4$. In particular the crossing of $.01$ ppb occurs with a strict decrease in the actual maximum at every stage. R2630 has a different final space at its early clock. This statement concerns the fixed B input throughout. It does not infer that all other clocks on any of the increasing time grids enjoy the same ordering.

Use R2614 at the three measured material witnesses below. The radial label on the disk is divided by the full chart radius. The binary64 numbers specify exact material parameters and the final column has error below $10^{-15}$ ppb by the direct ball test.

Level|Chart|Radial label|Angle|Point value
---:|---|---:|---:|---:
1|Shoulder|.0030107199775068934|.685673988813847|.23890640465950327
2|Shoulder|1.8174583135184492|.7505871121692498|.0988520195532378
3|Disk|.8394145889366766|.5259818409933972|.043210573114301085

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/1ac16ab31ffd69b9cb136ce168e9cb6514de3a2f/.github/workflows/larger-6b811939-strict-material-witnesses-on-all-three-complete-clock-meshes.yml) · [Public run 48959203985](https://github.com/Rogerhu12/math-research-public/actions/runs/48959203985), part 1, coupled-report.json SHA-256 9e6bafed83a320c975d013742bcd150d5c31cb3fa0a924b2c15261c0a67fdc18.

For the independent upper limits use the entire union of the 1,234 shoulder and 802 disk spans of the initial, second and third fields. The tests are those of R2630, here with
$$
 g\pm 6500000000(X_2^*e-g),\qquad
 g\pm13500000000(X_3^*e-g).
$$
The R2594 arithmetic thresholds still suffice for both smaller multipliers. Both signs are positive on every span. The smallest certified margins exceed $.00001647$ for the second level and $.01634$ for the third. R2614 supplies the upper bound for the fourth.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/db1b09b97f3de0da972ef993a45d3f8b1d19beac/.github/workflows/larger-6b811939-paired-spatial-upper-tests-on-the-shared-time-meshes.yml) · [Public run 48959285178](https://github.com/Rogerhu12/math-research-public/actions/runs/48959285178), parts 6–11. The rows give part, chart, number of spans, least margins for levels 2 and 3, unresolved count and list, and SHA-256 of coupled-report.json.

```
6 0 412 [3.191448606874788e-05, 0.016346244317046486] 0 [] 22d82d69c00056f244b78468f230d11351a43c0755604065f07e00d853cbc6a0
7 1 268 [0.4449780844976904, 0.4923086538091137] 0 [] c1cd5e70408607b8bff37991e17ce11709a0f355df37c9feaeae5b6b723104ac
8 0 411 [1.6477550998664265e-05, 0.0169346837107363] 0 [] 646d7d70dad177e3fdac1a14be9fc5c62768b7ce232b82f8860260d41b15d1da
9 1 267 [0.4350564876716159, 0.4655901122388563] 0 [] ccb4f38ba60afdebeb82fdef7c1fadb55a0a3b0b0ba093d7ed76ee4e8e6425f2
10 0 411 [8.167212248592475e-05, 0.01781766972278851] 0 [] aa357d824aeb9391f03cbf4aa1f5eba07da9005b3b18cde179aac05684602f92
11 1 267 [0.41432362715622945, 0.3697818388639408] 0 [] c306f7762f1ef7535a179aebcc4e9bd0386b2c012fcde51d67d5f762abbbdc3b
```
