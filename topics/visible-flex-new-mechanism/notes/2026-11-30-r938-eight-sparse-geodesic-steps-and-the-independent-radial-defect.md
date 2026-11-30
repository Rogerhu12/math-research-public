# Eight spatial updates from the registered 69-coordinate state

All eight steps in the 702-column physical Jacobian improved the working objective on the two optimization meshes and passed its comparison on the independent mesh. Zero steps passed all the finite metric, curvature, ball and displacement gates.

| Final observation | 18 by 24 optimization mesh | 26 by 32 optimization mesh | 23 by 40 independent mesh |
|---|---:|---:|---:|
| Phase-zero vertex diameter | 3.749764 | 3.754433 | 3.751346 |
| Relative Gram operator defect | 0.766740 | 0.997485 | 1.435643 |
| Radial, mixed and angular sup defects | 0.663961, 0.620934, 0.702356 | 0.666815, 0.678993, 0.702597 | 1.036062, 0.714832, 0.708481 |
| Lowest relative Gram eigenvalue | 0.278589 | 0.284419 | 0.273115 |
| Maximum principal-curvature debit | 2.041637 | 2.030381 | 2.696964 |
| Ordered / complementary ball ratios | 2.307139 / 6.283704 | 2.391679 / 6.252197 | 2.378351 / 6.145339 |
| Interior-ball diameter ratio | 1.021553 | 1.020572 | 1.021769 |
| Tested displacement / diameter | 0.210657 | 0.208639 | 0.214350 |
| Selected joint witness and target-ball allowance / diameter | 0.190778 | 0.180461 | 0.188568 |

On the 32-angle mesh the retained parent had Gram defect $2.583222$, principal-curvature debit $5.355444$, complementary-ball ratio $34.729303$ and displacement ratio $0.250632$. The updates improved the first three quantities and reduced the measured displacement. On the independent mesh the largest observed radial derivative of the radial Gram error was $15.402529$ at $s=0.1646195652$, $\phi=3\pi/2$. This location and the stronger independent-mesh defect motivate additional radial knots and observations near the initial transition.

The run assembled eight simultaneous sparse Jacobians and solved eight linear systems. It tested 12 complete grid pairs and nine independent whole meshes. The retained two reports from the 69-state supplied the initial observations. New measured exclusive time was $67.765325143$ seconds. The run records zero failed trial domains. The final 702 little-endian binary64 coefficients have SHA-256 `4593cd3fc89ba022f814b5dd5bd13035734f30b6a4ac9cd9e4846e4236349492`. The job completed 2026-11-30 at 12:20:28 UTC. Its official 93,421-byte artifact `15377537168` has SHA-256 `190578ce26dd6e053c849fba02b73d31931759f5b8748e295996a08b73bf9210`. [Public job 141843634473](https://github.com/Rogerhu12/math-research-public/actions/runs/46417442255/job/141843634473).
