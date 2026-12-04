# Two whole-meridian path fields reduce the hard-rim and moving normal-ball contacts of the wide annulus

Public run [47278062915](https://github.com/Rogerhu12/math-research-public/actions/runs/47278062915), job 144856567345, returned two distinct physical positions. The full first guide produced the smallest sampled penetrations. Across the work and guard grids the negative and positive penetrations were 0.011799 and 0.018273. Restricting the positive source to the fixed hard rims gave 0.001320. The same field had absolute curvature 14.482477, reference Gram error 2.204459 and ordered phase error 7.011397. Its control file is retained independently.

The combined selection reduced both fine supplementary penetrations from 0.052592 and 0.117315 in its incoming field to **0.016385 and 0.047072**. Fine supplementary curvature changed from 11.257391 to 11.372873. Reference Gram error rose from 0.534313 to 0.840413 and ordered phase error from 1.227728 to 3.350771. These positive penetrations record sampled violations of the normal-ball condition at the design radius. Neither field supplies the required common metric or tube.

Two fixed-world-azimuth path searches changed the entire meridian from one rim to the other. Each discrete state retained two consecutive radii so that the cost included the change in tangent angle. The obstacle cost used both signed normal balls from the fixed sources, and also tested between the meridian vertices. The optional length penalty started on the second edge. Clearance and turning costs included the first edge. The first search used 23 azimuths, 20 radial stations and two passes. The second used 26 azimuths, 22 stations and three passes. In all, the run computed 124 discrete paths. Projecting them into two bounded spline nets used 13 and 18 solver iterations. The respective maximum radial projection errors were 0.014783 and 0.272228. Each reported surface was evaluated after projection. The continuous centered radius bound is $6895011029504229/4503599627370496$.

The table reports the maximum on the two working grids for each field. Curvature and moving normal-ball penetrations use world coordinates. The hard-positive column allows only a fixed-rim sphere as the source. The Gram and ordered-phase columns use the fixed reference on registered material coordinates.

| Field | Amplitude | Absolute curvature | Negative ball | Positive ball | Hard-positive | Gram | Phase |
|---|---:|---:|---:|---:|---:|---:|---:|
| Guide 0 | 1 | 14.482477 | 0.011799 | 0.018273 | 0.001320 | 2.204459 | 7.011397 |
| Guide 0 | 0.56 | 12.604068 | 0.010621 | 0.062316 | 0.059952 | 0.899545 | 3.300042 |
| Guide 0 | 0.25 | 11.239570 | 0.030023 | 0.095854 | 0.093712 | 0.616145 | 1.870915 |
| Guide 1 | 1 | 87.140517 | 0.183734 | 0.263338 | 0.002236 | 4.176329 | 18.974310 |
| Guide 1 | 0.56 | 13.239913 | 0.109609 | 0.059596 | 0.057227 | 1.846877 | 5.873130 |
| Guide 1 | 0.25 | 11.244650 | 0.038429 | 0.094441 | 0.092270 | 0.710884 | 2.121770 |
| Trust 0 | 1 | 11.995461 | 0.019518 | 0.054409 | 0.051788 | 0.857109 | 3.316116 |
| Trust 0 | 0.68 | 12.205613 | 0.014073 | 0.056935 | 0.054432 | 0.870632 | 3.279490 |
| Trust 0 | 0.41 | 12.371577 | 0.009581 | 0.059111 | 0.056662 | 0.882084 | 3.271523 |
| Trust 0 | 0.2 | 12.493571 | 0.010113 | 0.060768 | 0.058362 | 0.891017 | 3.281155 |
| Trust 1 | 1 | 11.010439 | 0.023636 | 0.047874 | 0.034394 | 0.830122 | 3.428570 |
| Trust 1 | 0.68 | 11.371962 | 0.016186 | 0.047072 | 0.040172 | 0.838781 | 3.317983 |
| Trust 1 | 0.41 | 11.642589 | 0.013972 | 0.047493 | 0.044862 | 0.846070 | 3.315792 |
| Trust 1 | 0.2 | 11.831899 | 0.015248 | 0.051098 | 0.048472 | 0.851729 | 3.315893 |

Two new physical directions used seven restricted linear programs each. Both passed the actual comparison at the recorded accepted amplitudes, 1 and 0.68. The run performed six new guide amplitude comparisons and eight new physical trust comparisons. Earlier material fits, boundary enclosures, 21 physical masters and twelve preceding amplitudes were reused from their archives.

On the selected fine ordinary grid the Gram and phase errors were 0.840406 and 3.350765, the material-site absolute curvature was 11.342492 and the minimum material area density was 0.248873. Fixed-world evaluation on the ordinary grid gave absolute curvature 11.293876. On the supplementary fixed-world grid the curvature peak lay at normalized meridian coordinate 0.85 and azimuth 0.05813. Curvature at the previously active 0.993 mirror station was 3.545405. The positive moving-source witness ran from the free mirror at 0.765 to the hard end at 1. Reversing the allowed source set gave a different positive witness, from the fixed right rim to meridian coordinate 0.641059, with penetration 0.040185. The fixed negative worst source lay on the left shoulder and gave penetration 0.006060. Reparametrizing a retained world position preserves its world curvature and its geometric contacts.

The incoming controls had SHA-256 `7b775962873071e45d63af4e1240dda9fb94b471738a8477443dcd76ad48c7f1`. The combined controls are 12,556 bytes, SHA-256 `5144e13593a5e16d96cf32097d3f9b3355df9ecf608482b18beec572837d4180`. The smallest-penetration controls are 2,681 bytes, SHA-256 `4617d3c68af42a56b00f7387d2bddacb7eeab95705726402361342da3cd4d145`. The two complete held maps are 2,054,171 and 4,355,454 bytes, SHA-256 `8fdf2bbf1045172978009f8252940a2d9811e3592850d848167ad6a42677b7c7` and `2f8960990766dcf25c2a46556c74f3cd68ffbcf71eb1d33201c43fd289e8873b`. Artifact 15814502074 contains 6,624,783 bytes, SHA-256 `9f5bacdd50e881e31f059d9978ca440e87aeb8cab59505e24993de1fd880477a`. The 204,158-byte summary has SHA-256 `a5a3e3dedad72eb467afdfb7c284ad2dbc0b81080bbd5ac0a7c4f806d372d2cd`. Measured inner and outer times were 319,785,722,932 and 320,600,187,689 nanoseconds.
