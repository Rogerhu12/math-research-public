# Four full-body position steps with normal-ball and Gaussian-curvature contacts

The six-chart closed position family starts from coefficient digest `7c4cf7c877c29da71a0ab933a4d1dc876a725878e378c218f234fc9be0bf0f77`. It keeps the two material lobes and all three spatial components live. The objective compares each current phase with the actual first fundamental form of the same trial at its initial phase. This stage leaves that initial metric free. The fixed b11c results on the annuli concern a separate metric.

The two fitting grids use 7 and 9 phases. The 13-phase independent observer recomputes all six charts after every accepted position change. Each trial retains the six linear alternating-vector material constraints. The new contacts use actual principal-curvature rays, two-point normal displacements, the signed product of initial and current directional second fundamental forms, and the change of Gaussian curvature. The curvature and ball terms at this stage bring a field that already exceeds the curvature target closer to feasibility.

| Step | Applied fraction | Active inequalities | Fit 1 Gram peak | Fit 2 Gram peak | Independent Gram peak | Independent curvature maximum |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 388 | 0.5677559641 | 0.5778008168 | 0.5742787030 | 4.206466061 |
| 2 | 1 | 388 | 0.5559426474 | 0.5627019801 | 0.5627651235 | 4.116704392 |
| 3 | 0.65 | 391 | 0.5550956152 | 0.5527595958 | 0.5524332389 | 4.079241465 |
| 4 | 0.4 | 395 | 0.5477058076 | 0.5534205487 | 0.5534003688 | 4.054376550 |

The fourth step preserves the sampled four-point material witness 0.1891410424109165. The independent Gram peak increases slightly on that step, while the independent curvature maximum decreases. The last field has coefficient digest `061c92e8d4c76e2b232286ef8358998d5b382b025ede4a300d65b41cd1c73058`. Its own complete reach and fixed-metric approximation remain open. The exact reach obstruction below 0.081 applies to its parent, as recorded in commit `167b3d3a7d7055d05b0447eaf7b3e5244fb845f3`.

Reproduce the four actual updates with `require('./scripts/3f95_strong_waist_paired_wing_geometry_replay.cjs').replay(4)` from this topic. The replay rebuilds the finite position from source. All tabulated maxima are observations on the stated grids.
