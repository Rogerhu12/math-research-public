# Axial curvature change on the plain-gauge coefficient predictor

The signed odd-support sum is $G_0=0.03896961394493633$ in the projected warm field and $G_1=0.142959706$ in the 22-mode target. Along the straight segment in the complete higher support coefficients, the eliminated first coefficient is $a_1=G-\sum_{j\ge3,\ j\ \mathrm{odd}}a_j$. At normal angle $\phi=\pi/3$, the original plain-core formula gives

$$\rho(\pi/3)=h+h''=1+\sum_{j=1}^M(1-9j^2)(-1)^j a_j,\qquad \kappa=1/\rho.$$

| Modes | Warm axial radius | Target axial radius | Axial radius derivative with respect to G | Axial curvature at warm G | Axial curvature after a step of 0.002 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 1.30587022583048 | 5.93819201600000 | 44.5457994951737 | 0.765772877135659 | 0.716865495676516 |
| 48 | 1.30587094300839 | 5.93819201600000 | 44.5457925985753 | 0.765772456576957 | 0.716865134210012 |

For M48 the total axial radius increase is 4.632321072991615. The first harmonic contributes 0.6761624597024067 and all higher harmonics together contribute 3.956158613289208. The proposed first gauge increment lowers this one axial curvature by 6.386665 percent before any Newton correction. The M24 calculation retains G while truncating the higher physical coefficients to the actual cold dimension. Every represented coefficient enters the sums.

The original adaptive Frenet frame tests the meridional and angular field through $m=1-(a'/(a\kappa))^2>0$, where the curvature comes from the full projected nodal state plus its exact reference geometry. A failure or heavily damped step in a real continuation can be investigated by evaluating this original margin on the proposed full field at the nodes, midpoints and both off-midpoint Lobatto locations. The axial calculation describes one input core. It gives no lower bound for the full Frenet margin and no BVP acceptance result.

The original expressions are in `topics/visible-flexible-closed-surface/notes/fixed_metric_mode3_core.py` (`PlanarSupportCore.normal_geometry`) and `topics/visible-flexible-closed-surface/scripts/950f-prefix-adaptive-chart-bvp-v2.py` (`Flow.frame`). The two inputs are `2026-11-29-f9f458c8-math-plain-gap-warm.json` and `2026-11-29-f9f458c8-math-cap-held-q1235.json` in this topic's notes.
