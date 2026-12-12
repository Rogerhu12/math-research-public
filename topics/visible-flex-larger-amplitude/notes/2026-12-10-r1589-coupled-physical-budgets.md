# R1589. Original closed physical returns and complete control chain

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/d3fd1185de50bde89951b91614297b90d6bd55ea/topics/visible-flex-larger-amplitude/notes/2026-12-10-r1589-coupled-physical-budgets.md)

All runs here are native GitHub Actions. Each matrix has six zero-based words; source links and the selectors below identify the dependency pins, actual original driver and all parameter choices. The [R1585 budget](2026-12-10-r1585-physical-polar-responses.md) produces the six parent ZIP files. This note records new scientific budgets separately from both their predecessors and the article's exact assertions.

- [two_polar_responses.py](../scripts/r1589/two_polar_responses.py); INVERSE_BVP = 0..5.
- [vertical_moment.py](../scripts/r1589/vertical_moment.py); CROSS_WAIST = 0..5.
- [three_condition_search.py](../scripts/r1589/three_condition_search.py); TRIPLE_CONTROL = 0..5.
- [three_control_shoot.py](../scripts/r1589/three_control_shoot.py); CLOSED_THREE = 0..5.
- [three_control_tube.py](../scripts/r1589/three_control_tube.py); THREE_BALLS = 0..5.

Python 3.12, numpy 2.2.6 (except the moment-only run), scipy 1.15.3 for the BVP and coupled search, python-flint 0.8.0 for the two ball calculations. The identities of all upstream ZIPs are checked by their consumers. For an expired container reconstruct its inputs from the indicated literal sources in execution order; any new container identity requires a transport update. A regenerated numerical seed must pass its own complete directed check. None of the proof steps treats a tolerance in a floating search as an existence certificate.

## Independent nonlinear two-control budget on the older linear pair

Run 48537832391 carries out all 36 planned continuations, using the six original certified centers as initial data. The applied controls move the physical metric and do not define a common-metric motion. Coarse and fine Lobatto charts use different degrees, and a separate grid checks every chart. The arclength sign convention for the mixed shape variable is decreasing height.

The full original table reports the last accepted Newton iterate before each rejection. The gap is the waist semiaxis difference, C is a sampled shape norm and E the held curvature-equation residual; none is a direct full Cartesian metric or reach proof.

The original table linked above gives gap, C, E, next W for these angular count, p4/W, W values in order.

- Word 0 uses (8, 0.255, 0.5), (8, 0.39, 0.8), (8, -0.16, 0.75), (13, 0.255, 0.5), (13, 0.39, 0.8), (13, -0.16, 0.75).
- Word 1 uses (8, 0.255, 0.85), (8, 0.39, 0.75), (8, -0.16, 0.65), (13, 0.255, 0.85), (13, 0.39, 0.75), (13, -0.16, 0.65).
- Word 2 uses (8, 0.255, 0.85), (8, 0.39, 0.7), (8, -0.16, 0.7), (13, 0.255, 0.85), (13, 0.39, 0.7), (13, -0.16, 0.7).
- Word 3 uses (8, 0.255, 0.6), (8, 0.39, 0.5), (8, -0.16, 0.65), (13, 0.255, 0.55), (13, 0.39, 0.5), (13, -0.16, 0.3).
- Word 4 uses (8, 0.255, 0.9), (8, 0.39, 0.8), (8, -0.16, 0.65), (13, 0.255, 0.9), (13, 0.39, 0.8), (13, -0.16, 0.65).
- Word 5 uses (8, 0.255, 0.9), (8, 0.39, 0.85), (8, -0.16, 0.7), (13, 0.255, 0.9), (13, 0.39, 0.85), (13, -0.16, 0.7).

For word 5 at ratio .255 the finest accepted .90 has gap .5986889, C=7.62159 and held error .02447. No macroscopic fit passed the combined physical and full-metric requirements. The second-order obstruction is a different question, answered by run 48538620308 on the original six unchanged root boxes. Every one has strictly positive quadratic moment. Its exact polynomial tail accounting and the absolute integer enclosures are in the [article](../results/R1589-the-four-dimensional-second-bending-and-its-vertical-obstruction.md).

## New potentials and directed three-control solve

Run 48539270706 uses five new physical control allocations per word, each with four penalty levels. A prototype inverse-radius transfer, a simultaneous obstruction penalty and DOP853 return audit are separate. All 120 levels ended. None of the last-level approximate moments should be read as a zero: the mismatches of the regular lines alone remain of order .00002 to .0017. Run 48539829364 consumes each saved last-level state, selects a triple of controls by the largest determinant in the unnormalized return derivative and corrects all three conditions. Its degree 34 power series and 96-node quadrature are numerical proposals only. In particular the floating height cover and the endpoint error are not used as proofs. The resulting thirty proposals include sampled CD>10 in all six seed-0 cases. The best short candidate among the selected words is word 5 seed 1, with D near 3.651; the lower peak fourth response is word 4 seed 2, with P4 near 2.403.

Run 48540337881 uses seed 2,1,2,3,2,1 in word order and the actual three entries selected in the preceding job. The source's denominator and the actual recorded integer center with those indices specify each physical box. The box argument does not need the floating correction to be accurate if all guards succeed. All six passed the full three-control inverse, 6/8 separations and tube tests in the original 256 and 1024 covers. No experimental array replaces the independently checked bounds in the proof.


## Numerical data outside the repository

Output file SHA-256 in word order, with the corresponding ZIP IDs for the subsequent scripts.

48537832391 / ZIPs 16402720824, 16402461083, 16402491050, 16403156129, 16402755983, 16403156256.

continuation.json:

- af0d6c308048ac85c26c81c4acfdd8c07881bb5603f0d4d73d9be9e236bd1f0a
- 233dfc6594612a99336543ad9413906d1c52f87fe2104fd3a0623307a2c2a4d1
- 169843152d9f5e4e2beb7b6cf174524ec0c44ab1b1401236843d0fc7b484ecc3
- 92ee43cf7c7c0d3976b528e8b3bed12e391911622c1eba8ee94dea2fdbfca50d
- 25ce16f9fde963e1a939879ce1714a989d1d39793e19685639a2920f481f3d40
- 661ce84a22cb410e654924f02b78a60d07795dc83a732dfab2d7d7bb67df8fa2

worlds.npz:

- bbcd9d3a818b5140b2ee9a5a0cc0476f050182411d8dc8b1e4bd199a8ae368aa
- d4f494226de48a0f4d78ba3423d5e3fd0fb37524ba521c5d8d00b203d0b80d2f
- a06f6dc7230800aec06a175e575bf13bef7f2bba21ba6d358962d9d7ee7f06ed
- a405f8bfd1459f905417ddd6ce537d5870ccde08df1e11523a838fa10473e911
- 78b13023542bcb0777b55b05c3a83389e5d95d94707f6049b9ada515c7eea636
- 95f5e6171d547e35d25ac9414553478989eb22e2be7493e5237100067f832daa


48538620308 / ZIPs 16401407693, 16401642566, 16403186887, 16403281763, 16403341697, 16402821401.

vertical.json:

- 9b2319265a0f9577400ee75e5262eee3a8d6fc0a528246a62a4f1fdd4a849ecf
- 75cd81d9b9bf884a100074aea63da43054bd3b4a68001f34b226f0af8707d338
- 56b049f94db1537fa19bc4324c69de76ad8912c89c3508d13ae2190185564df8
- eb9a17318f85f29bf793012f0417ed1dba202c46bbeadba52a1a49dcd8a1b522
- 2bd0053349cddf869638ebef2c5baaf0ac6c40d867c7427010a5c3cacbb4caee
- 6db099798ae76bcfdd6c462f320bcda565a3f80ec53686c7af7e3112b2f448a8


48539270706 / ZIPs 16402302489, 16402487350, 16402807136, 16403212892, 16402242512, 16402958408.

three.json:

- 48f7a0a744316d6e75f21eefeeea2de350556163fe150756a1c62155bd2990d4
- b5f1c7f50377b44b9328226e8874be7a2d29783bceb441f61974d0d89b725cd7
- 2bf996c3965bf7150b2c1a345ada2572443fb9ab75a63bb10cd7ef4af52c5ade
- d1052a0bd77661cf3b695bed09f11454bed0189e9031a03115c3d236721eda9a
- 689047a2d81764d1e83c536821b9eebc50daf91e1d0b6dd4a19e6a53df3ce464
- 495792e89ef4fb29ae51af29eaab027a799e789734423a5f397584e3351a146a

three.npz:

- 4cda01343f7a57031ae3b20f4661ab5d1318bd6935380f7dc0c4196c15328de3
- ac22a0d2079d568ebc2e48cbba3ce586cad38de075a1e415627b44f28d8b4079
- f01c85dc226eaa5a4e79700a9f9d26bac52bd2587125294344801e9413a3bcd6
- cf0e624e2ccff5816463caaa7d962932458246d309bdc6e5721603a60ef3a77d
- 53bd4c5ae6c805c5e3d85a5e0b27d43658dc3a6704678f9d10aa40fb0d97ec78
- 3c2f7015760e8e8883a15260f200298dfcac99ccf9869b861101ab17cf88a12c


48539829364 / ZIPs 16402512833, 16403048896, 16402612770, 16402687553, 16403353430, 16401578556.

newton.json:

- 0353a0801177f7e5514486e59747cc285172bb7f597fd483d3ae1bfaeced3131
- 2a01663e8a4673dfcd13c99c632f8cc641e6aee5780e474a0622c7b0947bca3d
- 879016ce2a77794589d816ae3489cde941fb2858d0c31f49a0eef530b0ceb7ff
- 6e32a9ac9e8b41365d5e1fd65f076036c263aecff43183f2fcd46bb458d7338b
- f296299afcd35bc111ad0696d1fc47419d1cdbaff992455840ada4ea22cf909d
- 379b64cf8a76132a3c0dbe8010e36bf060965d7c4170bd1c39f18bcb876d9c9e

zero.npz:

- 796d4edcf32b0ef474acebe79ec1bb1a6e1642f783919b7cd4c34add9158e56f
- 99b85b2aff8bba515ae2d9c9bb30cbaaa31059de461ff1acd060fe1fa2d68ef9
- 3ac6aa50063b9a48dffacc1766b4b3280c5f21783c7051201c164dc5a6c7b613
- 5b8bf0ea6a4de7a0ee2acc88ed9bcef54fccb294d77259edf7f58681eedda0f6
- 1e02e65df6dda26035dc2efcbb8d23d1beeabaadf789f7fb64474b651e0c83b6
- 76abc08564bdf308b975026886868a0849f723bb8ad09d475960a15d259e7d19


48540337881 / ZIPs 16403199466, 16401988548, 16402238640, 16403134719, 16402453382, 16403309353.

proof.json:

- d36957f1cd8c7f87b2a68eba395e732e506c4cec80115887bc452f63b2261f94
- e59e7c7580293c0289899f44fb4624cb596b6aa99460c917b95ac21e4a3a224f
- 26352576d6682c98e5b026da31f205e5622eeb8b645c4e65137bd645b1e7cf48
- bce0e9a4426657c86570d896aee9d41bb0200d4ae1a9fd3771cf6ef3561d36ec
- eb377bf3df275252cc054d7300e2fcd53f9705cedb29d0813d3e5d2ec6dde136
- b5f8340b6760907893593ef321e1d1f0783ddc38da73b00a3bd230d8d110bf4b

