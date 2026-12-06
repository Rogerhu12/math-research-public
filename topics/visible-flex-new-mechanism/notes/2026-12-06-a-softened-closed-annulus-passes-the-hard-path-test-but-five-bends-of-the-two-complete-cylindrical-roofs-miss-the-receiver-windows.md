# The softened closed annulus and the first complete isometric roof tests

The material is the transverse circular roof initial reference of [the complete cap construction](../results/R940-a-complete-transverse-cylindrical-cap-lengthens-the-shortest-route-between-opposite-material-marks-and-carries-eight-true-common-metric-patches.md). The moving boundary is the softened fixed-arclength annulus with the same initial silhouette and the same four moving material marks. Both faces of the actual initial body and all eight mixed-curvature material bands are included.

## Material paths on the initial reference

The graph has 38,168 evaluated vertices and 3,054,114 undirected edges. Its material receivers are 810 points on the moving annulus or prescribed bands, and 1,737 on each complete roof. For a short initial chord of length $d$ the edge cost is $2r\arcsin((d+4\cdot10^{-8})/(2r))$, with $r=.9954$ below the initial normal radius bound. The archive retains all 4,284 by 4,284 costs, all original coordinates and the predecessor tree from each of the 810 prescribed material points. A strict exclusion using an individual chain would additionally need directed point evaluation on that chain.

At the two opposite equatorial material points the graph gives 14.01614. The independently proved lower bound for their initial intrinsic distance exceeds 12.9816. Their terminal chord in the softened motion is smaller than 12.095. On the 39 inspected phases the largest moved chord minus the graph path between prescribed receivers whose initial chord is at least .35 was $-2.39\cdot10^{-6}$. This test covers that finite set of pairs and phases. [Geometry source](../scripts/r940_recover_short_initial_paths_between_material_points_of_the_entire_transverse_roof_and_the_softened_closed_wall.py) · [initial graph run 47681972221](https://github.com/Rogerhu12/math-research-public/actions/runs/47681972221)

## Spatial motion of both complete roofs

Let $v$ be true initial meridian arclength on one roof and $\theta_0(v)$ its tangent angle after the compact initial space deformation. With four shape and placement parameters and one additional vertical translation, the new meridian has unit tangent $(-\sin\theta,\cos\theta)$ and $\theta=m\theta_0+d\sin(2\theta_0)+e\sin(4\theta_0)$. Its product with the unchanged straight longitudinal coordinate has exactly $dx^2+dv^2$ at every material point. Reflecting the upper roof in the $y=0$ plane defines the other roof. Each phase used a global search on a reduced set, followed by two rounds of adding the active endpoint pairs, then evaluated the entire retained receiver configuration.

Positive values below give the largest violation in world length units at the working normal radius .9954. A path violation compares a true moved chord with the retained initial path times $\sqrt{(1+10^{-6})/(1-10^{-6})}$. The lower chord bound uses initial chord and terminal reach through the short-arc inequality. An opposing-center violation compares one inward and one outward rolling center with $2r$.

| Phase | Largest violation | Active test | Material indices | Maximum absolute roof curvature |
|---:|---:|---|---|---:|
| 0.98 | 0.25403970 | lower chord | 281, 2168 | 0.53405158 |
| 0.75 | 1.03378883 | path upper bound | 554, 1176 | 0.52314077 |
| 0.5 | 1.40252918 | opposing centers | 293, 2155 | 0.44972174 |
| 0.21 | 1.53031933 | opposing centers | 116, 2180 | 0.37273329 |
| 0.02 | 1.58550560 | path upper bound | 548, 1176 | 0.48924872 |

At phase .02 the most restrictive chord exceeds its path allowance by 1.58551, and an independent pair of opposite rolling centers falls short of $2r$ by 1.20418. The maximum coordinate error when recovering the original shape by the profile quadrature was $5.75\cdot10^{-8}$. The five fitted states therefore supply no completion. The conclusion applies to these recorded shapes, placements and working radius. The mathematical exactness of the roof metric does not establish that the unknown region between roof and wall carries the same metric.

All five parameter vectors, all pairs setting each constraint, the three nested fits per phase and the resulting roof positions, unit normals and curvatures are in the five run artifacts. The initial graph archive has SHA-256 `096efcd558bcc73c72dfa1945ef01d19691d9cc2220cafa0c0fbad3e7e65fa32`. [Motion source](../scripts/r940_unfold_both_complete_transverse_cap_roofs_isometrically_and_price_the_remaining_free_wall_strip_on_the_same_material.py) · [five fitted states, run 47682382988](https://github.com/Rogerhu12/math-research-public/actions/runs/47682382988)
