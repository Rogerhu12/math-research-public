# Moving both wide material coordinates reduces the metric error while increasing the physical diameter

Run [47383325692](https://github.com/Rogerhu12/math-research-public/actions/runs/47383325692), job [145216950267](https://github.com/Rogerhu12/math-research-public/actions/runs/47383325692/job/145216950267), returned a complete coordinate map and a Cartesian surface on the fixed annular metric of [47380115405](https://github.com/Rogerhu12/math-research-public/actions/runs/47380115405). The independent relative Gram error fell from 0.295605 to 0.124645 on the finer material layout. A pair of actual reflected points is 3.104676283 apart. At one tenth of that distance both ordered normal balls contain other returned points. This particular physical image fails the required reach.

## Physical and material changes

The receiving spindle retains $S=1.14$, $H=1.45$, cut $0.52$, axis registration and $h=0.9968014551107535$. The two endpoint strips retain their finite physical input. Restoring the two source grids from the parent reproduced each of the six Cartesian fields at the replay sites with zero recorded discrepancy. The 71-station natural splines of the logarithms of the two positive radial coefficients define the same annular metric throughout this run. Their complete analytic joins to the outer rotational pieces remain open.

Each new direction used 78 Cartesian shape controls and 77 controls for the two material coordinates on the original cylinder. The radial change is even across each Cartesian mirror and the angular change is odd. Both changes vanish on neighborhoods of the two endpoints. The physical constraints differentiate the selected farthest pair, the shape operator, the source normal and both ends of each ordered ball test. The measured required radius is the larger of the pole lower bound $H/5$ and the sampled diameter divided by ten. All measured trials select the diameter pair again. The first centered finite difference for the label columns had maximum error $3.276\,10^{-5}$ against maximum derivative 6.9277 over 1,674 separated spectral pairs.

| New solve | Accepted fraction | Check metric error | Check diameter / 10 | Check largest curvature | Check inward penetration |
|---|---:|---:|---:|---:|---:|
| Initial state | — | 0.294455 | 0.301974 | 3.46354 | 0.0005615 |
| 1 | 1 | 0.179423 | 0.304423 | 3.45963 | 0.0012111 |
| 2 | 1 | 0.141278 | 0.306331 | 3.46046 | 0.0012894 |
| 3 | 0.69 | 0.130969 | 0.307889 | 3.46332 | 0.0018782 |
| 4 | 0.69 | 0.129271 | 0.308920 | 3.45838 | 0.0019028 |
| 5 | 0.69 | 0.126586 | 0.310458 | 3.46200 | 0.0025830 |

The five linear programs each had 7,128 metric inequalities, 537 curvature rows, 210 contact rows, 640 ray rows and 3,456 physical trust rows. There were 20 new amplitude trials. One failed the recomputed trust bound, 19 reached the work field and 18 reached the check field. All five directions contributed an accepted physical and material change. The final floating-point upper estimate of the material perturbation derivative norm was 0.576705. The two independent minimum chart Jacobians were 0.479312 and 0.478517. The enclosed derivative would need directed evaluation for a numerical certificate.

## Independent whole fields

| Measurement | First layout | Finer layout |
|---|---:|---:|
| Relative metric spectral error | 0.123055 | 0.124645 |
| Relative metric RMS | 0.055931 | 0.056480 |
| Maximum normalized shear | 0.097716 | 0.097933 |
| Largest physical curvature | 3.461793 | 3.462152 |
| Largest norm of physical position | 1.552332 | 1.552338 |
| Least physical area factor | 0.839531 | 0.839549 |
| Lower normal rays reaching the upper rim before a detected focus | 64/64 | 98/100 |

The finer material eigenvalues ranged from 0.8767662 to 1.1246454. The largest entrywise discrepancy against either finite donor over all six fields and both complete angular reads was $1.76\,10^{-13}$. The two physical mirror lengths were 1.417816877968587 and 1.417816877968585. On the finer independent ray layout the first of two detected focal events occurred at arclength 1.4030761. Arrivals ranged from 1.3699660 to 1.4129956, with maximum azimuth error 0.1724754 and maximum tangential incidence 0.2177970. The equal-arclength Jacobi widths at 1.297978 ranged from 0.1733015 to 1.1401027. The 116 registered offsets supplied no separating short chord chain. Their least reported length-to-requirement ratio was 1.04026384. The optimized paths give feasible lengths and their global minimality remains unverified.

The final 107,216-point cloud included both physical layouts, fixed donor points and the registered horizontal reflection. Only four points could improve the initial antipodal diameter lower bound using the maximum sampled norm. Checking all remaining candidate pairs gave a distance of 3.104676282972049 between $(-1.23625435,0.23070526,0.91005713)$ and its antipode. Take $r=0.310467628297205$ from that pair. The measured curvature product was 1.07488609. Even the previously measured protected shoulder curvature 3.2624375 times this radius is 1.01288123. This shoulder value alone gives a numerical diameter ceiling of 3.06519282 for a completion with the target reach.

| Ball radius | Inward penetration | Outward penetration |
|---:|---:|---:|
| 0.3104676283 | 0.003198748 | 0.000302247 |
| 0.30049 | 0.000514108 | 0.000013140 |
| 0.29 | 0.000001193 | below $10^{-15}$ |

At the measured required radius the offending chord lengths were 0.340565 and 0.081423. Strictly positive penetration exhibits an actual sampled failure. Coincident sample positions can yield zero numerical margin. The finite comparisons give no all-point positive reach certificate.

## Receipt and controls

The source blobs were `38af7ae4542752fb5cd90c1e179febf1f77118b2`, `f2f8e7676b1a90fce70c43c6d5e77b9dfdc6c732` and `1762029c34cc74746fd2ddf7847f99b2f5ab999b`. Configuration `ea6998f73c202a63f19c6ef1b1207d36819f9776` and workflow `9480c7880d12dad4e313e797923a6eab818f0f71` triggered commit `661f0a5fb1e13b5876762c7f5e16455c43e70a0e`. The program took 211.461151 seconds internally and the outer call took 212.120861 seconds. Earlier optimization directions and amplitudes were read from their published artifacts with zero replays of those solves or line searches.

Artifact `15867575001` has 8,707,953 bytes and SHA-256 `986937dbb0385edf27dd6383d07fadcaa88cc9ee952e86bd06768b14b0b4b559`. The summary has 71,070 bytes and SHA-256 `c92014fad4597a2d405820774848d2d4b690e8d4a20a96d5cef83987ad6567ad`. The final control file has 1871 bytes and SHA-256 `30c8b283a34545950b2cbc8434500c85b57434ee87fa0df7ca207ce8825ebb60`. The finer physical and material fields have SHA-256 `6d5765f63d0d6e88c7e2c8473547c87b83d501553cc582fa226305ba2f17ce5b` and `a4d0fb60d715c101e8d25a74bed99c08ebed92f51ab453a7caf68f2212419ea3`.
