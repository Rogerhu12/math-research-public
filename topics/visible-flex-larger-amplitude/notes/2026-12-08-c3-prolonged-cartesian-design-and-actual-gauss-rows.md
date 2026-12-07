# Genuine polar disks with an extended Cartesian basis

Use the ten stage-4 sources in the companion report and the three additional files c3_intrinsic.js (c7b099d21f7f3a6ec57527c49ceae9d29a167392), c3_gauss_rows.js (cfc7772877c5e597b16468c8b4ff5b8714c1c3d3), c3_prolonged_cold.js (f1abc5d0cc065ffacb7438c519cdb6ba9f227c2d). In an empty output directory with these siblings run `node c3_prolonged_cold.js 5` or `node c3_prolonged_cold.js 6`. The driver regenerates stage 4 from zero. The cubic two-scale rule with weights (1,4,6,4,1)/8 injects the 21-by-J3 controls into a 45-by-J4 basis with 631 independent position controls including the axial pole displacement. The next 6,6,6 accepted steps match all 631 controls of the independent original stage-5 run in the same JavaScript runtime. The driver specifies both endpoint transitions and every design grid, line search, multiplier and iteration cap. It adds peak strain rows for each of the three physical segments. Both stages retain the two finite polar disks with the transitions [.12,.27] and [.065,.145] in their own polar distances.

The last four stage-6 steps also minimize the difference of the Cartesian Gaussian curvature and the curvature of the complete radial metric used at that step. For v=|F_q| and T=F_q/v, R=mean(v), the derivative R_ss is the circular mean of v|T_s|²−T_q·F_ss after periodic integration by parts. The radial coefficient A=mean[(|F_s|²−(F_s·T)²)v]/R and its radial derivative only require the same two physical jets. The radial curvature is −R_ss/(A R)+R_s A_s/(2 A²R). The curvature on F uses its two actual forms. These diagnostic rows weight .028 in the stage-6 objective. A centered finite-difference check of a live Cartesian column gave maximum absolute error 3.48e−9 at step 3e−7 against derivatives up to 23.37.

| Sampled complete body, N640 and Q128 | Stage 5 | Stage 6 |
|---|---:|---:|
| Normalized operator strain in the circle arclength chart | .0484181297422 | .0471731472063 |
| Maximum absolute principal curvature C | 2.72780733903 | 2.69858193596 |
| 242690-point diameter D | 3.58873693777 | 3.58931919147 |
| C D | 9.78938295671 | 9.68607193247 |
| Least ordinary support about (0,0,1.73) | .55439956646 | .54697653373 |
| Seven-label lower bound at a common material latitude | .74608111591 | .74606902274 |
| Seven-label lower bound divided by D | .20789518119 | .20785808755 |
| North/south open disk strain | 2.44e−15 / 6.66e−16 | 2.44e−15 / 6.66e−16 |
| True Gaussian mismatch maximum, independent N440/Q64 audit | 4.102094 | 3.979157 |
| True Gaussian mismatch unweighted grid RMS, same independent grid | .403955 | .376378 |

The stage-6 cloud diameter witnesses are (−.26774342,1.39476602,2.75297237) and (.34306541,−1.14016505,.28634526). The physical-curvature peak was on the first mirror meridian at s=2.36917318. At s=2.46788476 the protected material pairs and the polar label give the displayed displacement under a one-sixth-turn phase change. The remaining global metric error exceeds 47000 ppm. The support and curvature values need continuous bounds for a tube certificate, and positive image distance still needs a real grip in the same closed isometric family.
