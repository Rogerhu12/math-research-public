# Seven guarded steps reduce both signed penetrations on the registered spindle

**Numerical result.** The recovered seven-parameter cap pose and the full material metric remained fixed. In twelve new iterations the two full selection grids accepted seven Cartesian and material-coordinate updates. The final largest Gram errors were 0.2227492068 and 0.2231730506. The sampled peak curvatures still exclude these individual shapes from the requested thickness budget. The product of peak curvature with the diameter lower bound from the two poles stayed above 11.26 on both grids.

| Quantity | First grid before | First grid after | Second grid before | Second grid after |
| --- | ---: | ---: | ---: | ---: |
| Largest Gram spectral error | 0.22953332541044935 | 0.22274920675877075 | 0.2300968205935423 | 0.22317305062381432 |
| Largest absolute principal curvature | 4.773406245878357 | 4.624832621674382 | 4.766792746072692 | 4.6180794229164555 |
| Negative-side penetration | 0.017498954725066185 | 0.014667499371823933 | 0.017209229320270802 | 0.01465462376592902 |
| Positive-side penetration | 0.0023707500450216856 | 0.0020779152513063226 | 0.0025322354533549585 | 0.0020132104096751147 |
| Absolute Gauss discrepancy | 7.727385597788204 | 8.656091601984146 | 7.720723317380141 | 8.675045125974679 |

The layouts contained 218 by 173 and 234 by 218 material samples. Both participated in step selection. On each layout all six reported endpoint differences were zero on both hard seams. The largest final center radius was 1.2199887893, the two-pole height was 1.2199885454, and the smallest normalized area samples were 0.86234727 on both grids. The increase in the Gauss discrepancy records an outstanding incompatibility for this finite position.

The source solved twelve new 1950-row active linear programs in thirteen search columns drawn from 480 geometry and label controls. It assessed eight actual finite trials in each iteration, for 96 trial updates evaluated on the two complete grids. The accepted iteration indices and step factors were 0 (0.07), 1 (0.07), 2 (0.07), 4 (0.2), 5 (0.07), 6 (0.07), 9 (0.07). All seven selected the weighted eight-family Newton proposal. Rejected iterations enlarged the active point sets on the next attempt on the same position. For example, the last two active pairs contained 1995/2452 and 2180/2632 points. The paid calculation made zero old shape steps, zero new pose searches and zero changes to the metric.

The fixed metric SHA-256 is `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`. The original cap pose components were `[0.00014210883662549195,-0.0006294331396010134,0.0006134883729266783,-0.0007385062696493037,0.00022249522708355193,0.000005849352079118371,0.001283523894926922]`. The trigger was `13cc96a27bfb6b0aebfffc86d621f7dafc24c51a`. Actions run 47297665303, job 144921103679 completed successfully. The configuration SHA-256 was `3eae22e3691100d4c86b99cde8c9ea9b4694011c66fd48c657c6fb7d8a7d04d9`. The elapsed time was 1044822815086 ns inside the scientific entry and 1045614859570 ns including it in the workflow wrapper.

| Returned object | Bytes | SHA-256 |
| --- | ---: | --- |
| complete-fixed-pose-spindle-after-spectral-descent-0.npz | 11287197 | `fa5d4cf73c93337985707c36ff398fc07b9e8798ea078a3996c508efe2920e71` |
| complete-fixed-pose-spindle-after-spectral-descent-1.npz | 15275810 | `e54ee4015639168dae40b2c1419b4b458ff7b228120c64484bcae30e3990b59d` |
| selected-fixed-pose-spindle-spectral-step.npz | 5696 | `7fa82d04dc6dc9dd21e375acd4a338ac2d1df62e3d99f0e66f7e0c31c15fa644` |
| summary.json | 444618 | `bac19eb56432904194283566b963eb4b2b3bcf6414b1480b71d5ada1a44752cb` |

Artifact 15822528773 was 26727798 bytes, SHA-256 `9b5ca2cef608a8a4b50133447567b3a260c8c11cd2cdd55f8f5075b482d98c17`. The saved control and both full positions preserve this branch for a future solver. Continuous reach and the required uniform metric error remain open for the underlying construction. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47297665303)
