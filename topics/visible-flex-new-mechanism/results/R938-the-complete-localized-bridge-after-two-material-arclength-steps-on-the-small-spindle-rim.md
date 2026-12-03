# R938. Material-angle registration on the complete localized bridge to the small spindle rim

**Actual computation, 3 December 2026.** On two independent original-material grids the final relative Gram errors were 0.9347135942240634 and 0.9353284965007469. The largest sampled principal curvature times an attained diameter was respectively 19.329495903452546 and 21.951408483760364, against the necessary upper bound 10. Both grids found a distinct point inside an inward normal ball of radius 0.25. This finite closed position fails the metric and thickness targets.

The run kept the 16,384-angle negative shoulder, the analytic spindle with $S=.35$, $P=.21$, $h=.94$, and the localized Cartesian bridge with initial height $H=1.22$ and length $1.5$. It used the stored controls from the preceding complete bridge. A positive material angle was fitted to complete latitude arclength with two radial derivatives and clamped at both ends. Each angle and each radial correction acts on the same physical position. The comparison metric uses the two actual complete-ring tangent averages in the search. The state selected here supplies no fixed reference metric for a convergent sequence of realizations.

## All twelve initial positions and both new directions

Each entry is the recorded joint score over the two selection grids. Rows multiply the restored spatial controls and columns multiply the new angle correction.

| Spatial fraction | 0 | .4 | .7 | 1 |
|---:|---:|---:|---:|---:|
| 0 | 1.4971060717 | 1.4914782505 | 1.4885607709 | 1.4855965248 |
| 0.5 | 1.4691239744 | 1.4615173956 | 1.4557264138 | 1.4532855040 |
| 1 | 1.4736852956 | 1.4625914532 | 1.4649795929 | 1.4784449426 |

The winner used half the spatial correction and the full angle correction. Its two initial Gram readings were 1.09808279 and 1.09909224. Each of the following new directions used four linear programs. HiGHS reported optimality on all eight finite sets of linear cutting planes. The table gives the minimum upper-cone quartic on both selection grids after each linear program, including the final one. A negative entry violates the checked nonlinear metric cone on that grid.

| Objective weights for metric, curvature, ordered pairs | Exchange 1 | Exchange 2 | Exchange 3 | Exchange 4 | Accepted fraction |
|---|---|---|---|---|---:|
| 2, 1, 0.8 | -0.335964 / -0.347767 | -0.334102 / -0.331112 | -0.252325 / -0.325732 | -0.217096 / -0.297982 | 0.25 |
| 1, 1.6, 1.2 | -0.737637 / -0.767050 | -0.273059 / -0.551443 | -0.382824 / -0.377714 | -0.158327 / -0.190722 | 0.125 |

Both directions were evaluated as new complete physical positions at fractions $1,1/2,1/4,1/8,1/16,1/32$, giving twelve two-grid physical line-search trials. The last lower quartics were .0642352 and .0562781. The saved directions and the actual negative upper quartics distinguish optimality of the cutting-plane linear programs from feasibility of the finite nonlinear tests.

## Independent complete reads

| Quantity | 53 radial × 128 angular | 71 radial × 160 angular |
|---|---:|---:|
| Relative metric spectrum | 0.934713594 | 0.935328497 |
| Radial diagonal error | 0.930800053 | 0.930563058 |
| Mixed entry | 0.760580025 | 0.759874664 |
| Angular diagonal error | 0.282887619 | 0.275582100 |
| Principal curvature magnitude | 7.921924551 | 8.996478887 |
| Attained diameter | 2.44 | 2.44 |
| Inward normal-ball clearance | -0.021726021085380548 | -0.021728592903250132 |
| Distinct inward witness chord | 0.23021555398385088 | 0.23207880835339179 |
| Sampled closed cloud size | 115970 | 127426 |

The recovered original angles agreed to $1.0\times10^{-13}$ on both grids. Both reported zero endpoint discrepancy across the six requested traces. The radial error peaked near physical radius coordinate $t=.731$ and $.733$, and the mixed error near $.616$ and $.604$. The outward nearest-point checks returned the same geometric point to floating-point precision, with chord lengths about $2.2\times10^{-16}$. These duplicate-point returns yield no global lower bound on clearance. The true simultaneous closing bridge and a continuously certified normal tube through the free middle remain open.

## Reproducibility

Official run [47222398624, job 144667775985](https://github.com/Rogerhu12/math-research-public/actions/runs/47222398624/job/144667775985) completed with return code zero at head `5f60dd3a6e4d31969539acb1805104a4faf6fe55`. The outer clock measured 99125791150 ns including 98407406861 ns in the scientific program. The twelve seeds, eight new linear programs, twelve physical trials and two independent final reads belong to this job. The preceding shoulder integrations and four earlier bridge directions were restored work. No shoulder evolution or earlier bridge optimization was repeated.

The angle, separation and entry Git blobs were respectively `c9b9af33ce7ef244c3178598a52e63f87b64142e`, `70296c13479ffcb65145409df29b05408f0c84f7`, and `103bc483ede64d44e74ad51ae11264d21956d89e`. The configuration Git blob was `a294429372d4383ad4ceaa38043a48f2a7290501`, its byte SHA-256 was `6a5566997ac5fdcd995408d97ddac96b8aeafef7be15b197946ffa65feee5dc8`, and the workflow Git blob was `e3f7d0d9a408ac3c8a29f538aba97552f91c3e88`.

| Restored member | Parent artifact | Bytes | SHA-256 |
|---|---:|---:|---|
| shoulder-16384-restorable-field.npz | 15777978849 | 52790156 | `7432dea2657da9c63dc014f677ace3a4059ec88f16ac7a4b0b5d682ea12dad30` |
| registered-complete-candidate.npz | 15781301463 | 5096 | `dbc5a327231e945b8e9d579693fa6f3aa6668903281012483419a4ae979f0881` |
| summary.json | 15781301463 | 88037 | `bf7736921de270abc0737f3f5477b5202b609bbccec9f35bf73047616f0d0347` |

Output [artifact 15780903999](https://github.com/Rogerhu12/math-research-public/actions/runs/47222398624/artifacts/15780903999) has 2,891,291 bytes and archive SHA-256 `a2dfb834911b3a74a61013fcfdff61ed55f482c42c960cbe6f549be78f3cb4c7`.

| Output member | Bytes | SHA-256 |
|---|---:|---|
| localized-independent-original-labels-0.npz | 1083118 | `356297862b357e86c24f7a9a90482376ac3dfb434012da4890ed3a7026936561` |
| localized-independent-original-labels-1.npz | 1817793 | `acecf73968b928f092dbc109d5f83bee2ff0d2afcd0bd69a0a9f9698d7f84551` |
| new-localized-direction-0.npz | 1416 | `f81a86918dd2cf8cce8d5606061a0e1861fe058f0688da41318c615462180f19` |
| new-localized-direction-1.npz | 1790 | `34862742d09de87c3a0046e7db83eeee8502fd2bfd9c3f1eb3bb60a166226f6b` |
| one-localized-registered-bridge.npz | 36605 | `7a310bbdb7bb207418c1080d9fcf8760b976161a6125dbea2c6196c4ea9a64d2` |
| summary.json | 110012 | `b81fce3df21c5051dcbb70ae34c4af05ad178698d0e97116ee84f9f2b2823515` |
