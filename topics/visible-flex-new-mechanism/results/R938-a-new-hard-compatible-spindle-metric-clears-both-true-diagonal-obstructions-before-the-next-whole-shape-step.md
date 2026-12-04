# A new spindle metric clears the two registered diagonal obstructions

**已证明。** On the new fixed annular metric defined below, both support inequalities that strictly excluded the previous spindle bridge have negative upper bounds, including the errors between each stored rim and its true complete donor. Across the annulus the intrinsic curvature has the certified bound $|K|<5.079$. The assigned world surface still exceeds the metric and curvature targets. Its two complete registered samples are the starting position for a new shape calculation.

## One new metric on the original registered material

Keep the two rims, their 512 original labels, the pole height $H=1.219982696097145$, the selected spindle cut $P_1=0.5455024611671766$, and the existing complete physical image. Start with the previously stored rational radial polynomial and its original coordinate $0\le t\le L_0$, $L_0=0.9015276440355579$. On each collar of width $L_0/16$, add the quadratic Taylor difference in the radius and its first two derivatives, multiplied by $1-S(d/(L_0/16))$, where $d$ is distance in $t$ to that end and $S(x)=10x^3-15x^4+6x^5$ on $[0,1]$, clamped outside. On the left use the true solution of the retained smooth negative shoulder radial IVP at physical length $.24$. On the right use the selected exact spindle radius, its incoming physical slope from the true taper, and zero acceleration. Denote the corrected radius by $P(t)$. Those definitions use the true IVP values. The interval enclosures certify them, and their midpoints give numerical evaluations.

Put $g=\lambda(t)^2dt^2+P(t)^2du^2$. In the normalized coordinate $t/L_0$, the speed has the node values $1,1,1.04,1.04,1.04,1,1$ at $0,.04,.26,.56,.80,.96,1$, interpolated with $S$. Both metric jets agree with the true donor metrics. The physical length is $0.9278522512413963$ to the displayed precision. The curvature enclosure evaluates $(P'\lambda'-P''\lambda)/(P\lambda^3)$ on every radial cell. The directed integral of the monotone shoulder coefficients used 4096 transition intervals. The two true spindle slope and position bounds were read from their paid certificate.

## End conditions and complete shape

The true shoulder to spindle through-geodesics join exactly the old ordered labels after solving for a new Clairaut constant. Each arc is measured on the new metric. The table gives the *upper bound* for the old support direction, retaining the same split fraction, after transferring both endpoint positions and tangents to their true donors.

| Start | Arrival | Offset in units of $2\pi/512$ | Stored-rim excess upper bound | True-rim excess upper bound |
|---:|---:|---:|---:|---:|
| 260 | 340 | +80 | $-0.00759017$ | $-0.00602337$ |
| 255 | 143 | −112 | $-0.00542012$ | $-0.00380594$ |

All 23 proposed clocks passed the preliminary floating-point tests. The admitted metric minimized the largest measured Gram defect of the two complete retained charts in this finite list. A directed check on that single selection enclosed $|K|\le 5.078058980405331$ and tested the nine offsets $0,24,-48,64,80,-80,96,-112,112$. At each offset it examined all 512 starts. Four assignments on the two selected positive blocks remained possible with the same positive lift sign. Those necessary comparisons leave a complete joining annulus to construct. An upper bound for either old test direction does not bound a maximum over all possible test directions.

| Stored complete chart | Radial stations × angles | Normalized Gram defect | Maximum measured absolute principal curvature |
|---|---:|---:|---:|
| First | 218 × 173 | 0.376913273 | 6.547012768 |
| Second | 234 × 218 | 0.376834861 | 6.548329931 |

The world positions are bitwise identical before and after changing the metric. The complete first and second derivatives in physical meridian length were obtained from the stored six derivatives of the same position by the chain rule. Recomputing principal curvatures in the two coordinates changed their values by at most $2.73\times10^{-13}$. The shape still exceeds the necessary curvature budget $5/H\simeq4.09842$.

## Reproducibility

Official [run 47278568043](https://github.com/Rogerhu12/math-research-public/actions/runs/47278568043), [job 144858256399](https://github.com/Rogerhu12/math-research-public/actions/runs/47278568043/job/144858256399), head `9ced04b95d0be532884c366da9cda2d7dd1b9969`. The run used 9.737102855 s inside 10.433227055 s of outer program time. It repeated zero shoulder PDEs, disk solves, old tilted roots or optimized shape steps.

| Artifact member | Bytes | SHA-256 |
|---|---:|---|
| `fixed-new-meridian-metric.json` | 17905 | `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77` |
| `retained-complete-world-on-new-meridian-0.npz` | 11346158 | `5dd66bc91c84594578b0e17163ff92ab1aa66db4c3400b5b2c2dcb31272e53c6` |
| `retained-complete-world-on-new-meridian-1.npz` | 15630479 | `93a43f0389e54855becf6378a7f3be4622c9f6a738efcb009c1dcc524cbb4d84` |
| `summary.json` | 98358 | `6b13f0be0229573968f6e7903556919aa37f835efef11b9d72b21cdf3e7b8765` |

The ZIP is artifact `15814312902`, 26,724,139 bytes, SHA-256 `d35ee4d79bb804d3ef79add7babe68bfa56eddf654782417d23107ee2335ddfd`. Source blobs are `0935a2a6f4821c4069439e7a1cfe3d7b4400d95f`, `880609050b5d36451e66825a484f56014d9b83ed`, and `fd8d0379581cb81c90c61df2ef6b1ee636be91d7`. The configuration is `f96688142177b88c5a226869a702562d1813d804` and the workflow is `3771ea8af93af6dd2c5c84526f85479a72f7c97b`. The prior true exclusion and its two local transfer arguments are in [the fixed-metric endpoint result](R938-the-exact-registered-relief-shoulder-and-spindle-cannot-be-joined-thickly-on-the-admitted-rational-metric.md).
