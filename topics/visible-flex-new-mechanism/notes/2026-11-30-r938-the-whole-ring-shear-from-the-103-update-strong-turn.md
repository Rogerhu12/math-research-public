# The whole-ring shear from the 103-update strong turn

Public [run 46530900078](https://github.com/Rogerhu12/math-research-public/actions/runs/46530900078), job `142244221336`, completed on commit `40b8b032efe8528886badc913f2b53255dca4782`. Of the three whole-space shear strengths the starting comparison selected $.78$. The calculation retained 58 additional working updates in 962 trials and 219 node visits. No whole candidate passed. The new array has SHA-256 `eba897533e0793690dede6517440f90f338b685f56ae0d20742e29d18423bdc1`.

| Terminal observation | Working grid | Independent grid |
| --- | ---: | ---: |
| Relative metric operator error | 62.265065 | 55.906678 |
| Normalized largest absolute principal curvature | 17.796418 | 41.156222 |
| Ordered normal-ball ratio | 16.110286 | 28.256075 |
| Quadrature of negative Gaussian curvature | 6.173696 | 8.635853 |
| Same quadrature on the initial field | 0.187634 | 0.198319 |
| Measured initial / terminal diameter | 0.990419 / 0.641798 | 0.990420 / 0.641988 |

The analytic initial negative curvature integral is $0.06\pi$. The terminal quadratures and their disagreement are measurements; neither is an enclosure. The terminal lower bound from the preserved material pair was $.3227044904$ on both grids. The binary bounds across both rigid-registration parities were $.318608$ and $.321143$. The reported maximum terminal displacement from the undeformed strong-turn mother was $.21942785$. The largest sampled curvature and ball ratios over time were $42.46687$ and $33.12797$ at $t=.93$.

The working metric maximum occurred at chart $(2,1,.096969697,.160000006)$, with relative eigenvalues $1.017321$ and $63.265065$. The independent terminal curvature maximum was at $(2,-1,.4448710401,.2950373538)$ with principal curvatures $-414.46347,14.86208$ and relative metric eigenvalues $.069971,1.100134$. Its worst terminal ball connected $(2,-1,.4393939394,0)$ to $(2,-1,.4383838384,0)$ in the negative normal direction. The terminal material geodesic test still gave direct chord excesses $.381306$ and $.361349$.

The exclusive times in nanoseconds were 26761 for recovering material labels, 1407618022 for the charts and controls, 3227670185 for the native six traces, 738742629234 for the complete finite observations, 489169920 for the two registrations and 661551238027 for directions, totaling 1405418352149. Artifact `15434315003` contains 70321 bytes with SHA-256 `ab296280ff3e23f930b54639b744660df8d988bb76c92c99ad34dfe115456311`.
