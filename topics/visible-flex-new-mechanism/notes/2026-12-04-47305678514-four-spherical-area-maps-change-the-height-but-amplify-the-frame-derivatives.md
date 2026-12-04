# Four spherical area maps move the preferred height and create a large interior derivative

On the frozen finite small-core metric `59903`, the retained spherical map gave preferred pole height 1.165329947 on the selection quadrature and **1.181512547** in the independent quadrature. The admissible interval is [1.14,1.17]. The independent material grid also found a peak curl of 673543.811 and a peak normalized normal derivative of 3425334.555. The field is recoverable, but this run supplies no admissible height registration or small-curl frame for the spatial construction.

## What changed

The starting field was the complete periodic shear from run 47304800268, definition `90a51da85708da4ff83b785fcdaecd2fe88e5f5937f9049b8604ed04a2eb46c5`. Each new path composed smooth degree-one area maps of the Gauss sphere in the angular height range between the two fixed rim graphs. The induced parallel frames were transported with the same maps. The horizontal centroid offset before integration was below $3\times10^{-16}$ and the vertical offset was 0.425934223. The metric, finite donors and parent pose were fixed. This computation performed zero former angular LPs, zero former phase roots and zero spatial solves.

| Path | Angular width | Total signed steps to $\pm\pi$ | Coarse height minimum | Finer probes | Heights in the window on finer probes |
|---|---:|---:|---:|---:|---:|
| 0 | .90 | +438 | .773394 | 25 | 4 |
| 1 | .76 | −818 | .504379 | 45 | 10 |
| 2 | .55 | +1534 | .534144 | 85 | 0 |
| 3 | .95 | −498 | .664699 | 28 | 6 |

All four paths had 57 coarse observations. The reported finer totals count 183 material readings. Each path used one implicit-map step size throughout, with its lower bound on the defining angular-height derivative exceeding .220. These bounds guarantee well-defined individual area maps. The number of compositions substantially affects the spatial derivatives of the result.

## Independent checks on the selected map

The selected definition takes 139 steps of $\pi/438$ on path 0. Selection used 96 angles, and found a maximum sampled latitude period of .127862 and maximum curl 122559.625. Independent height quadrature used 213 shifted angles and four radial Gauss points per cell. It gave centroid $(.000824629,-.002655546,1.181512547)$ and maximum sampled period .098693. A separate 191-angle material read gave period .078616, curl RMS 5995.605, and the peak curl at $(y,u)=(.0216762734,4.2905602621)$. The angular derivative of the spherical longitude ranged from −235432.964 to 95733.821. The frame Gram error was $1.12\times10^{-15}$ or less. Subtracting the two finite Gauss-area determinants gave maximum error $1.815\times10^{-5}$ in this highly distorted chart.

The comparison against the input shoulder on the left gave errors $.000023444$ in $N$, $.014372$ in $N_u$ and $.002101$ in $N_y$ or less. Their right-hand counterparts were below $7.4\times10^{-10}$. Those discrepancies already occur in the finite parent registration. Finite differences at step $8\times10^{-7}$ differed from the analytical derivatives by up to 2729.681 in $N_y$ and 450.730 in $N_u$. The sharp interior layer exceeds the resolution at which that check can validate derivatives. The analytical mirror-period identities and area-map formula do not supply numerical uniform bounds for this calculation.

## Reproduction and cost

[Actions run 47305678514, job 144947940196](https://github.com/Rogerhu12/math-research-public/actions/runs/47305678514/job/144947940196) completed on trigger `017b8cf725172bc1552d95cb486df385e1fd6fb8`. Kernel blob `b6611a58482a7d71aaedf162218bfa34e267b212`, entry blob `8f7bcdeed65839810bfec4394a26d7f9b316cc4f`, config blob `f703e6c417eb42402ba39da90cd992ca645ed208`, workflow blob `9d3545443a7c4136d79d7da430069b7ab17d007c`. Config SHA-256 `450e873061a8ecfa9f050aa427f99c9988d930191b397a93ff39777c488b2b88`. The outer timer was 7966547568 ns including the inner 7291523612 ns.

| Output | Bytes | SHA-256 |
|---|---:|---|
| Artifact 15826426585 | 7001567 | `e3a9863959e1f9a14fadafbb658ffa415b420f8be73ff15f715af221cc673f14` |
| summary.json | 50416 | `965cc9fdc546ed76840942fdbbe06450d2f94533a95b9777082bb94582ddf2bd` |
| complete-spherically-mapped-gauss-frame-0.npz | 1375 | `90f52a73a5d659695599e14e8dda2fdfe298b45adca98e2a96a6d668ec06a92b` |
| held-material-field-after-the-spherical-map-0.npz | 6993823 | `9a2fb54bbbc698dc8635a33c6cb0fee2e511a054a0855a75dc305cfa835e6ab5` |

The object loads through `MappedFrame.load(original_fine_frame, original_periodic_shear, spherical_definition)`. The original complete periodic shear and the separately height-registered frame remain the inputs of run 47305462651.
