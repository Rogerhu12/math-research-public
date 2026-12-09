# Three actual torus updates with controlled endpoint motion

Run 48222779415 advanced the physical torus three times on 97 phases and 1,612 registered materials. Each step decreased the maximum log-metric defect and the largest focal violation. Every step preserved both global endpoint-motion inequalities. The last field still has a sampled focal ratio of 1.0007048265 at working radius 0.955 and a maximum log-metric defect of 0.1556253384. Neither a complete tube bound nor a one-ppm common metric has been proved for it.

| Actual state | Accepted ray | Maximum absolute log eigenvalue | Log RMS | $0.955\max|\kappa_i|$ | Largest rolling ratio |
|---|---:|---:|---:|---:|---:|
| Parent with added materials | — | .1808740485 | .0526839099 | 1.0037437267 | .9995332822 |
| First update | 1/2 | .1700099735 | .0534755832 | 1.0018724194 | .9997670804 |
| Second update | 1/2 | .1599495862 | .0543871460 | 1.0009382205 | .9998853358 |
| Third update | 1/4 | .1556253384 | .0550805629 | 1.0007048265 | .9997825771 |

Each step re-evaluated all 5,265 world coefficients and 162 shared comparison coefficients at the preceding accepted field. The added 37 material stations include nine independently reproduced parent materials. Their other 28 stations entered the new tensor and rolling constraints. The total RMS increased across the three accepted steps. The largest remaining sampled log defect occurs at the end phase and material row 611. The fitted target curvature on the same finite table ranges from $-0.746103$ to $0.326037$.

## Endpoint bounds on all three physical fields

The family uses a cardinal periodic spatial spline on a $15\times9$ grid. Each endpoint displacement is a convex combination of actual endpoint control vectors. Relative to the certified full-step parent, each component of the cumulative initial control vectors was limited to $33/20000$, with a global cap $3/25$ on terminal control components. At the terminal phase a separate exact cardinal evaluation was applied to the difference between the displacements of the two actual material witnesses. The absolute value of each of its components is at most $1/50$. All three bounds were checked as rational inequalities on the accepted coefficients.

Since $\sqrt3<7/4$, the initial maximum point displacement is at most $0.0028875$. The greatest possible terminal change of the marked chord is $0.035$. The terminal image diameter can decrease by at most $0.42$. Combining these bounds with the parent's genuine two-point and diameter certificates gives, for each accepted family,

$$
D_0<9.549620,\qquad
\delta_{\rm mat}>2.89350490>0.3D_0,\qquad
\delta_E>1.01310790.
$$

The initial diameter alone fixes the required working radius. The predecessor is [strictly excluded by directed world positions at three middle-phase points](R940-finitely-many-enclosed-world-positions-test-every-possible-rolling-normal-of-the-same-surface-point.md). The successor's three position tests are being transferred through the new control layers. An independent check is evaluating intermediate movie times selected from the current physical focal, rolling and metric measurements. These calculations use the coefficients actually returned at the three accepted steps.

Job 148026892962 returned artifact 16246344227, 46,459,441 bytes, SHA-256 `d73deccc192e05317a2da5de2720de177cb4bbe274aeccf44dc8471acaf925e1`. The source and inputs are in commit `123f429d`. The archive includes every new physical and metric layer and the genuine final position and five spatial derivatives on the complete table.
