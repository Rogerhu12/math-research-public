# The complete upper disk rotates relative to the waist in four new physical frames

At time $t$, the cap turns through $-.065\sin(\pi t/2)$ radians, the complete lower hard shoulder stays fixed relative to its previous pose and the free bridge changes through five independent functions of physical height. These are a residual rotation, three entries of a symmetric horizontal stretch and a vertical displacement. The fixed reference remains the actual initial tensor of the five original area-shaped spheres, SHA-256 `4a0b254ef4af52f0eb3389f4047652cb9859207a6ee99324ce93124b1aaf1a52`. The twelve material maps from run 47515427329 were recovered. The two previous independent layouts supplied the optimization data. The two additional layouts evaluate the complete Cartesian jets on their own material points.

Each of 44 physical minimax steps selected a positive amplitude. The smallest derivative-control lower bound for the vertical change is .88277; all horizontal control matrices have minimum eigenvalue above .96955. Global positivity follows by the spline partition, and interpolation of the coefficients at intermediate times preserves these bounds. Both new layouts find zero discrepancy for position and the first two material derivatives against their required rigid motion on the hard height collars. The initial frame stays fixed. The following genuine movements are relative to the same frame's registered physical predecessor.

| Time | Previous relative Gram error on the new layouts | Relative Gram error after movement | Maximum new material-grid curvature | Maximum displacement |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.000000 / 0.000000 | 0.000000 / 0.000000 | 8.80986 | 0.00000 |
| 0.25 | 0.179541 / 0.176916 | 0.188340 / 0.184903 | 5.42811 | 0.03621 |
| 0.5 | 0.247458 / 0.250299 | 0.248327 / 0.248488 | 2.81531 | 0.06725 |
| 0.75 | 0.280850 / 0.276456 | 0.289355 / 0.283242 | 3.37032 | 0.08837 |
| 1 | 0.289743 / 0.288337 | 0.264321 / 0.263873 | 3.31609 | 0.09606 |

The terminal frame improves on both comparison grids. The largest discrepancy among all moving frames is .289355 on the first new grid and .283242 on the second. On the second grid the highest final curvature for the initial frame is 8.809857, at material radius .012. Its value already occurs before this movement. The original two grids used as working fields contain a peak of 8.812080. The old, separately sampled height-angle curvature bound near 2.82 does not extend to those locations. The ordered normal-ball tests at radius .36 exhibit finite positive penetration up to .000079 on the two new layouts. The curvature and metric requirements remain open. A matching area was not imposed in this physical step.

## Reproducibility

[Run 47517216930](https://github.com/Rogerhu12/math-research-public/actions/runs/47517216930), job 145665357294, scientific time 100.940 s. Trigger `62434791039a4b9ba13d43362d3b8c8d5bcac1ae`, entry blob `c0398538ad582a1eaad3ba7c89ca629b4a763cb5`, Cartesian derivative blob `faaca3bc6f8a00160f6334676c933e685f1573fc`, configuration SHA-256 `e53947a1cc486be8706107f743ef8dc519b4400158aac70410da23f2fb76e469`. Artifact 15931328549 contains 32,876,108 bytes, SHA-256 `924d4dd68078ab50c083c962fc3929ea7d8a397c10093e5fc5809e172b297d1c`, with all physical coefficients, both hard rotations and ten independent complete Cartesian layouts. The summary SHA-256 is `7891ee1e525d44df38eb38e783ee9825359db2af4192fed14e9d9cd736813a8c`. The [rotation and distortion formulas](../results/R939-a-relative-rotation-of-the-true-polar-cap-breaks-the-reflection-and-gives-a-computable-distortion-budget-for-changed-spatial-sections.md) describe the relation to the previous mirror obstruction.
