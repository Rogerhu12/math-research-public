# Refining the joined material and physical spindle to 33 actual times

The previous 17-time movie has complete definition `7781a6969485c952ce41c6bed6e377ddd0123606` and evaluator `a44eb76541520d3f96373c02c356117016c90c47`. On this fixed movie we bisected every interval in the actual time variable. Both complete material layouts, with 817 and 1,416 points, now have all 33 times. We retained every previous anchor tensor and 833 previously sampled midpoint two-jets. The other 34,895 point evaluations used the complete nonlinear physical and material chain at their true times.

| Quantity | 817-point material layout | 1,416-point material layout |
|---|---:|---:|
| Original 17-time common metric error at its fitting times | 0.433778732 | 0.431574169 |
| Error of that frozen metric at the new times | 0.475043407 | 0.507549098 |
| Reselect one common tensor from all 33 times | 0.455983397 | 0.434874807 |
| Rigorous lower bound for the printed binary tensor table | 0.455983042142 | 0.434874437456 |
| Rigorous upper bound for the printed binary tensor table | 0.455983396979 | 0.434874807096 |
| Controlling material coordinates | (0.86048309, 6.19944630) | (0.82404683, 5.29725730) |
| Material-direction maximizing time | 0.3145066442 | 0.4121476030 |
| Material-direction minimizing time | 0.7753523970 | 0.8652114382 |

For each top witness, one common material direction already gives the displayed lower bound using the two indicated times. The general four-atom construction checks the angular stress balance exactly and the upper check tests both semidefinite inequalities against every stored Gram matrix. The unknowns in this finite optimization allow a freely chosen tensor at each measured material site. Evaluation between these times and enclosure of the physical tensor errors are separate tasks.

The new physical two-jets also recorded principal curvature −3.185897375 at time 0.4824295206 on the first layout and +3.175000532 at time 0.4121476030 on the second. These readings use the signed normal on the respective parameter table. Later comparison of ordered contact signs must align the physical outward normal on each table.

Run 47669003399 / job 146143484760 spent 353.702 seconds in measured scientific work. Source `d2426e8aa24c12448b8ae2c11c9280e43bca872f`; configuration `723c8cb07a6469c91db66d0d9ff2db497a63c5ff`. Artifact 15996221128, 11,237,812 bytes, SHA-256 `bcf19a5d15ccefe97e15a98b1e13671dbed4da7bc7e6e3178bd43dad79550103`, contains every new midpoint two-jet, both common-reference files and the exact finite witnesses.
