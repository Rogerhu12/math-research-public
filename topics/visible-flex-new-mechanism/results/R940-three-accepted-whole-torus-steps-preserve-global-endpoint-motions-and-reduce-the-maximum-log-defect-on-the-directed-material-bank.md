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

## Independent intermediate times and transferred physical intervals

Run 48224347181 evaluated 24 further physical times on all 1,612 materials. Job 148032174333 returned artifact 16247122201, 5,624,463 bytes, SHA-256 `c4c527bdb5c1b3a3aa39afa96495de188d6d6111218e3c9bf106950d044dda87`. The new maximum log defect was 0.150710923. The new maxima for $0.955|\kappa|$ and the two-sided rolling ratio were 0.999764245 and 0.997373738. A separate 12-site cross-check at the initial, middle and terminal times recovered the saved local six jets with largest scaled difference $2.55\times10^{-9}$. All 121 time slices are thus available as one fixed numerical input.

Job 148032174709 transferred the 123 enclosed middle-phase positions through the three accepted material displacement layers by exact spline evaluation. It returned artifact 16245829373, 23,026 bytes, SHA-256 `9f6cefce9251765ae277e1167caa7c4306b1b062312286f259dbf53893fc8832`. At the third update two positions still strictly excluded working radius $0.955$. None of the three position groups excluded the actual required-radius lower bound $0.95215444719$ on this new surface. The same independent program sharpened its endpoint bounds to $D_0<9.546454639$, $D_{\rm end}>11.941535527$, $\delta_{\rm mat}>2.914127192$, and $\delta_E>1.197540444$. The complete true reach at $D_0/10$ remains unresolved.

A fresh initial-diameter calculation now uses the saved 648,028-point intrinsic net. For a directional grid box of half-width $1/m$ on a signed cube face, the normalized center makes cosine at least $1-1/m^2$ with every direction in the box. The center width gives an upper bound divided by that cosine for any diameter with direction in the box, using both the measured position hull and all current displacement controls. Bounds are compared as integers with directed square roots. Since the unique material registration can only restrict the sum of the two hulls, adding the original intrinsic support error $B\ell^2$ is valid for the full physical surface. The simultaneous lower bound subtracts the range of the displacement control hull from an actual old directional width.

### Complete outward direction cover for the initial diameters

Run 48225271587, job 148035291033, artifact 16248305414 (629 bytes, SHA-256 `4dc351d8dd7377c8f470e8eb6382da2e4504c1e9f178696bec3aa80d43ba8a75`) used the 648028 retained enclosed physical net points and the actual support hull of the corresponding displacement controls. The source is in commit 356d044f. Its three signed cube-face direction covers terminate after 776, 776, 784 and 776 examined cells for D, E1, E2 and E3 respectively. With endpoints rounded outward, the four actual initial diameter intervals are [9.52517592,9.54283682], [9.52517594,9.54283680], [9.52517594,9.54283680], and **[9.52454151,9.54346766]**. In particular the required radius for E3 lies between .952454151 and .954346766. Two of the three middle-time groups exclude the stronger working radius .955. An exclusion for E3 at its own actual one-tenth diameter remains open. The width bound supplies a fresh initial-movement budget relative to E3 itself for the next 121-phase all-column calculation.

### Three physical updates on the full 121-phase registry

Run 48226087669, job 148038020574, artifact 16249135802 (30,435,256 bytes, SHA-256 `4c6b3a5fcb3299409b108fb2b5d6abec13bd44d30f7b44e161b3751a6ec9f1ca`) restored E3 and its 24 additional genuine time slices. The common material bank has 1612 sites. Only the 1519 independent grid sites have weight in the distributed RMS objective. Every site participates in the complete finite geometric and extreme-spectrum assessment. Uncertainty in the reference registration and a continuous-time maximum have not been subsumed into these finite values.

| Actual field | Step | Maximum absolute log eigenvalue | Distributed RMS | Largest working focal ratio | Largest tested rolling ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| E3 on all 121 phases | 0 | 0.155625338 | 0.054271605 | 1.000704826 | — |
| F1 | 0.25 | 0.151883824 | 0.052161260 | 1.000523283 | 0.998939724 |
| F2 | 0.125 | 0.149794750 | 0.051152356 | 1.000456021 | 0.999068466 |
| F3 | 0.0625 | 0.153783292 | 0.049413443 | 1.000413096 | 0.999148171 |

All three physical/control layers and the final six-jets and common metric jets are saved. The phase-I policy allowed the last peak to rise from F2 while reducing the actual focal deficit and the distributed RMS. At F3 the geometric requirement at radius .955 is still missed on the table. Every accepted field rigorously has initial diameter at most 9.54924265, material motion above 2.89373969 and image motion above .98614643. These claims use the previous directed endpoints plus the exact cumulative controls. No whole-time reach conclusion transfers from a different field.

The [full directional initial-affine update](R940-a-directed-difference-body-cover-releases-the-entire-initial-affine-shape-under-the-actual-diameter-and-landmark-limits.md) continues from F3. Its 117 additional physical columns explicitly move the initial and intermediate world shapes. It carries the retained true normal-chart contacts as well as the complete 121-phase field.
