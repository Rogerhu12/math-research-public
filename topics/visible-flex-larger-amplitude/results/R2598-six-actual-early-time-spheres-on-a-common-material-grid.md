# R2598. Six actual early time spheres on a common material grid

**Six actual surfaces at the same physical time.** Use $t=.015225383132953851$ with the initial material field and all three temporal layers of R2530 B. Reconstruct every position on one grid independent of the solve grids. In the first three rows the number of positive clock solves in the respective meshes is 26, 38 and 62. In the last three rows retain the complete third row and add one separate fifth increment.

Position|Peak in ppb|Shoulder coordinate|Quadrant angle
---|---:|---:|---:
R2566 first|.03235806|1.494924|1.046788
R2566 second|.01669351|1.996112|.903208
R2530 higher|.01042934|1.585509|.672497
R2554 radial|.01073565|1.585509|.672497
R2582 triple knots|.01042027|1.751218|.800124
R2578 angular|.00968636|1.624935|.666361

The third row has a small excess over the target on this grid. The R2554 enrichment increases it, and the R2582 enrichment removes little at this time. Only the final row lies below $.01$ ppb. The largest absolute sampled principal curvature over all six positions is below 3.000531. The finite grid does not certify the entire material sphere.

**Reconstruction.** Use the binary64 union of all six saved knot lists, the native material grids and every analytic initial and moving knot list of the three predictor layers evaluated in binary64. This gives 1,091 shoulder and 709 disk radii. In each distinct span add the eight interior Lobatto points for degree nine. Include both ends. The resulting 9,811 and 6,373 radii use 1,281 angles $j\pi/2560$ from mirror to mirror. In each of the eight cyclic partitions include the regular limiting frame at zero, including in the spatial subblocks. Evaluate the XYZ fields and the two fundamental forms of each physical position at the same material labels. The largest peaks are all on the shoulder.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/b97e2e9fcb4d7f04e8f962280a1f071833fdaac0/.github/workflows/larger-6b811939-native-knot-union-in-the-critical-early-physical-layer.yml) · [Public run 48954205067](https://github.com/Rogerhu12/math-research-public/actions/runs/48954205067). The input table is in the order above. Each output row lists partition, NPZ SHA-256, artifact and ZIP SHA-256.

~~~
0 f7f912538b89d52b3c55d9316a6206ea838350e8e5e9baa0163fd214a8fcd5c4 16608317828 363c6e94075af0321f8ceee7a1e0148104f9c4cb78b00166f4af4fa041a3c360
1 5d89552489dd7f8e04d441e31ab3720625112a20d1f7457411fb00a6c7b911ff 16608483810 ef9ea75b160acd053292dfa9506a14d149800d09fb4885c42008cd9b04ccddcd
2 ea9e325fec9495d3835b2f05f5517ca6be8a399ebe9f0aa92614d2bcd822d60c 16608188610 e00f0c77ff0af24681969e666951fcce2df8da6b3a73d587d15e0403afcf797f
3 1d24bb455a00f4f40f716a42ba816141be32ed636e4299a24d4fd6e24c1d94c4 16608279725 fbbe8a3a29ce083632bc57fb7ecb82ab8ffa05e681ca0f1af6d170e6131489bf
4 957abd906667b78903f30553f5561b28598696c3d07239750c8b883f0963646c 16609103822 6e6c4dbbb177ea1e48ded929fc4f04bb1751c66fe113602dae246e02befb1b05
5 d8e9c00810bcff3313592b25c37dbe546d6171cdcf7144b3382c03ee23ace260 16609766399 9791bdd179fafca97f890fff704b99ce952f860e8c0fee3838166000982fe96f
6 9db144e92744f76ceaea7833e88fd967866908f1f22f176b68ffee18e1f934ca 16609357034 3054c18e926e316819af36383d9d3b695954382b17f9a549fa49aa809f7f902e
7 a6439f162ab79e1e71b86d2f9688302859ad7c6b2e7fcd194f933317375725c0 16609433823 fc6a8d10f5b046e2265e49e9e75cf89d5a98c5440858b53a65c5269be5f76fc6
~~~
