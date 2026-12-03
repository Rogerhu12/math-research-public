# Two accepted finite metric and normal-ball steps on the three-step sphere

**已完成本次计算。** Official run 47219835820, job 144658839411, finished successfully at 22:49 UTC. Parent `2733eba49a4f471705270b2c6731a010ab74ff8bcecd39e199b620dc8f3cea80` (8212 bytes) was recovered with exactly zero discrepancy on all six Cartesian jets in all five archived layouts. Twelve new successful HiGHS exchanges and forty-eight actual full-geometry trials produced two accepted Cartesian changes. The angle and two window fields stayed fixed to their acquired values. Prior LPs, solves and line searches repeated: zero.

| Measured state | Shared-profile error | Independently reoptimized common error | Ordered phase | Maximum absolute curvature | Thickness budget |
|---|---:|---:|---:|---:|---:|
| Parent | .387506606 | .387506606 | 1.265308189 | 5.965636959 | 1.819817554 |
| Stage 0, exchange 3, fraction .25 | .372522382 | .360397707 | 1.126943137 | 5.685778589 | 1.734446759 |
| Stage 1, retained previous state | .372522382 | .360397707 | 1.126943137 | 5.685778589 | 1.734446759 |
| Stage 2, exchange 3, fraction .11 | .368759163 | .353066526 | 1.091507986 | 5.659401234 | 1.726400347 |

The shared-profile column uses one explicitly stored pair of positive speeds per physical station, with the two accepted smootherstep multipliers. The reoptimized column minimizes the common error again at each returned station. The merit using the actual shared profile fell 1.219876502 → 1.158550397 → 1.144393751. Stage 1 exchange 3 at .11 reached the smaller merit 1.132940176 but raised the measured thickness budget to 1.753455775; the recorded acceptance rule retained the preceding state. The budget is the maximum of 1, the sampled focal ratio at radius .30505 and the sampled directed normal-ball ratio on chords above .0125. The accepted steps changed the projected Cartesian controls only at roundoff relative to their intended directions (maximum 1.1096809235389138e-16 and 1.0451708942760263e-16 respectively).

The new frozen-profile and reoptimized common peaks and the all-ordered phase peak are at material time 1.0797441309518856. The negative relative eigenvalue at the frozen-profile peak is −.3687591628054242. The ordered peak joins angles 1.4108474733928786 and 3.0432747232110193 on the same latitude. The least sampled weighted-flow margin is +.06504671564914523 at time 1.3628720576420885. The witnessed diameter lower bound is 2.9431668876560053. The inherited continuous diameter upper bound is the exact ratio 6868847718148713/2251799813685248. The clock certificate gives derivative ≥270476716753994209/288230376151711744. These bounds apply to the same marked candidate, with the continuous origin estimate inherited from its control balls.

## All forty-eight measured trials

Each entry gives the frozen-profile error / all-ordered phase / maximum absolute curvature / sampled physical normal-ball ratio above the floor. The four column headings are the actual applied fractions. Work sets used 4616 points at 96 shared times in stage 0 and 4708 at 98 times in stages 1 and 2. Both signs, the upper and lower reflected material and all ordered working pairs within the diameter of the test ball were considered.

| Stage | Exchange | LP status | LP rows | 1 | .52 | .25 | .11 |
|---:|---:|---:|---:|---|---|---|---|
| 0 | 0 | 0 | 2640 | 0.500700/1.369324/25.355653/5.337634 | 0.429516/1.210180/12.421256/3.293813 | 0.404397/1.171858/7.729150/2.108194 | 0.392431/1.223665/6.059085/1.701272 |
| 0 | 1 | 0 | 2976 | 0.443075/1.139765/16.062676/3.241836 | 0.396161/1.120108/8.472781/2.445705 | 0.383578/1.158106/6.581133/1.974608 | 0.385458/1.216985/5.842312/1.715628 |
| 0 | 2 | 0 | 3312 | 0.550071/1.677545/14.211836/3.530917 | 0.403450/1.055463/8.285169/2.366820 | 0.384854/1.153888/6.430450/1.859269 | 0.384717/1.212884/5.822114/1.703196 |
| 0 | 3 | 0 | 3648 | 0.521660/1.071991/18.341199/3.917705 | 0.367445/1.052912/9.308331/2.145094 | 0.372522/1.126943/5.685779/1.659689 | 0.380875/1.202382/5.830231/1.702489 |
| 1 | 0 | 0 | 2648 | 0.489208/1.426611/20.978343/4.735180 | 0.430729/1.233784/13.162196/2.726655 | 0.395644/1.142766/8.607211/1.962684 | 0.376821/1.105673/6.522241/1.644499 |
| 1 | 1 | 0 | 2984 | 0.450626/1.407444/19.326171/4.229674 | 0.404957/1.123928/10.976538/2.577018 | 0.379656/1.089226/7.014720/1.958163 | 0.366426/1.074340/5.865010/1.643019 |
| 1 | 2 | 0 | 3320 | 0.490667/1.552809/17.126654/3.968084 | 0.390063/1.076029/10.932565/2.501226 | 0.368598/1.044752/7.601160/1.915242 | 0.364339/1.063871/5.977158/1.716754 |
| 1 | 3 | 0 | 3656 | 0.547384/1.274528/20.288402/4.681997 | 0.390584/1.079458/11.565012/2.740448 | 0.368883/1.047299/6.758534/1.688478 | 0.364423/1.063451/5.748093/1.603781 |
| 2 | 0 | 0 | 2648 | 0.443401/1.097822/16.254856/3.490953 | 0.394720/1.075127/10.602284/2.288823 | 0.372620/1.077237/7.494336/1.818590 | 0.372564/1.096165/6.028155/1.614215 |
| 2 | 1 | 0 | 2984 | 0.460808/1.425649/27.024516/5.400761 | 0.386700/1.089242/13.581080/3.096130 | 0.359113/1.075763/7.373690/1.932069 | 0.361088/1.075957/5.833580/1.622517 |
| 2 | 2 | 0 | 3320 | 0.501920/1.555601/15.168430/3.604496 | 0.392899/1.013668/9.092040/2.513467 | 0.357001/1.033933/7.168457/2.042318 | 0.362730/1.077508/6.153632/1.784892 |
| 2 | 3 | 0 | 3656 | 0.471423/1.343253/15.451226/3.925705 | 0.416956/1.198101/9.509680/2.501184 | 0.385202/1.125680/6.831099/1.808852 | 0.368759/1.091508/5.659401/1.609267 |

The retained component contributed 1825 points including its regular Cartesian pole. Its minimum sampled material time was .30131541102249393 and its minimum sampled height .2735508052762229. The minimum nonpolar tangent cross-product norm in these calls was .0019799608858312844. The two working cloud sizes represent different worst-site updates. At their respective origins 5910882 and 6158206 moving ordered pairs above the floor were evaluated, and 20520 and 21070 short pairs were counted separately. At the final accepted trial the worst ratio above .0125 was 1.6092674011922057 for a chord of length .01979091435022383 between times .4375778 and .4125. Below the floor the worst reported ratio was 1.6778105157919585, at a length .005945651021811113 from time 1.4109503848158964 to 1.4056083484632511. There were zero unresolved zero chords in the forty-eight trial reports. Finite sampling does not certify the continuous normal tube. A ratio above one records actual numerical penetration of that radius on the measured map. The smaller radii used for the convex model (about .202, .214 and .228) did not replace the .30505 used in the physical reports.

At the final signed curvature witnesses the free patch has +5.5024799211 at .43072 and −5.3930254134 at 1.3735561303. The global signed witness −5.6594012343 at 1.4056083485 has disk weight .01778651925 and free weight .98221348075. The disk Hessian/first-weight/second-weight contractions are −.058457722, +2.468708114, +964.393247183. The free patch contributes −1.654653472, −.326337959, −970.481907379. Their sum recovers the independently measured signed curvature to 7.64e−14. Global angular stretch and the two sides of the right join remain active issues for a closed common-metric solution.

The accepted final working-direction screen also remains infeasible for its requested cone targets: the actually evaluated angular-grid minima of the upper, lower, covariant-curvature and ordered-phase polynomials are respectively −.03780661195, −.01820668013, −.57701268646 and −.12031331568. The final relaxed-radius ordered normal cone has excess .21326793357. Acceptance records an improvement of the stated measured merit and thickness budget; it is not a certificate that those finite inner cones, the missing short pairs, or the full continuous surface meet their targets.

## Reproducible identities

- Main trigger `6c694700fc1392b93dd5a2d7efafd9ae030b8800`; source `1294c0e29ccbd5460bc5adb93b85a0b47a346a6a`, source SHA-256 `ef15342c226212f91de76de226d49ba1a0f44ca56a4d4cf0be9191d0042ff3fe`; configuration blob `2eeca36529f7f30c61672fbdf99dec65e6021e48` and SHA-256 `df8b90824ff04ef9b75abf079279c0586c48a728cdd647c57159cd3149bf7a43`. Finite and ordered-pair operators `c9cae89a791a4dda4256620af4a757a87195e2c8` and `2cf3aae439da3bccd19b07f98ba16afc7f3b4452`.
- Summary 164748 bytes, SHA-256 `27b837cf0a9fc7acc36cd40c88367c2cc4214245b19817c516e5b3a862e99d7c`. Artifact 15782267690, 100818362 bytes, ZIP SHA-256 `aa78e5ee4ee992111e89191d038a11084116f1c4b78cd2bcf911a54047d435f7`. Outer 475648260602 ns includes scientific 475090648996 ns.
- Stage 0 and 1 state 8324 bytes, SHA-256 `5ac89636a1587f34ec4a372ac151b3aa61c0b23b3f681354139fe138e225d0d7`. Stage 2 and final Cartesian state 8416 bytes, SHA-256 `2a4c986c3c2c8826859a4f3f3e55cc2ff9ac12589f19e76314c2e48e60229897`. Actual shared speed table 18022 bytes, SHA-256 `dc0d7ae53519b4f55980841273d3047b0104202a7d407f0eefc8039a7920282d`; independent pointwise reoptimization table 28879 bytes, SHA-256 `d650aa6d805144291f4bc94ece3867bc630350afa7abdad44e1119e034635d31`.
- `physical-latitude-map-0.npz`, 8690982 bytes, SHA-256 `043d5fac0809c6c5825e479af941e3d9de77a84a905fcfd896b2ff2876e1d23e`.
- `physical-latitude-map-1.npz`, 21821208 bytes, SHA-256 `f89d32c89adbc01b7d0ade1221e44bbc51b643a2ff7788ad57c52e5117f37064`.
- `physical-latitude-map-2.npz`, 53004297 bytes, SHA-256 `863bd7c89ca6ac84bc6d250cdbf0c2598f57872d71814af26996f61f1cc81b21`.
- `physical-latitude-map-3.npz`, 3948292 bytes, SHA-256 `c8840289ce6a81846f94a7257749ca8a2f2072b19d68b144490419fca961da35`.
- `physical-latitude-map-4.npz`, 14396501 bytes, SHA-256 `c3ec2496f96d1bad2d86bdb69e50dde5420db3c70392782b1d0af65e53bfb357`.

All four tested fractions of each of the twelve exchanges remain in the receipt. The complete position is a measured candidate. The common metric error, normal-ball ratios and principal curvature are still above the requested whole-surface thresholds.
