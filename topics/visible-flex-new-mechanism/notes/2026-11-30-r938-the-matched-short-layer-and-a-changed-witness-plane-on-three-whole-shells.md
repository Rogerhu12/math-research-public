# The matched short layer and a changed witness plane on three whole shells

[Run 46427213018](https://github.com/Rogerhu12/math-research-public/actions/runs/46427213018), job 141877163627 at head e298bab5891f87e72916e2e3bcc31a7e0266b6b9, returned the [official 84401-byte state](https://github.com/Rogerhu12/math-research-public/actions/runs/46427213018/artifacts/15380554388) with SHA-256 c3347ca63e08c05c19497fcac2383b1b280608a0f24430f1d73e3f56eba8943a. The 702 newly adjusted physical coefficients have SHA-256 ce19a18c9aacefcaa279d84d0a8863e2748e95c73e5b76088655fb5ffed004ec.

The solve selected the reflected first exterior location, source $(1.77734375,.019531250000000108,-.0390625)$ at zero phase and $(-.01953125,1.77734375,-.0390625)$ after the quarter turn. Its source normal was $(.8929746395246049,.009812908126644064,.45)$. The distance from its affine tangent plane to the entire hard outer opening was .9591944498571789. The circumference-matched initial Enneper layer had inner span .085 and outer blending span .69 from the original free edge. The selected point's box parameter for diameter was 4.042031249991851.

| Angular mesh | Measured diameter | Relative metric error | Radius times peak curvature | Ordered ball ratio | Complementary ratio | Held witness ratio | Combined witness ratio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 4.033877 | 4.252288 | 3.912955 | 2.575368 | 6.311282 | .178505 | .151557 |
| 32 | 4.043954 | 4.580953 | 4.070896 | 2.587498 | 6.694823 | .179923 | .149625 |
| 40 independent | 4.046347 | 3.442977 | 4.096474 | 3.215323 | 9.035426 | .185648 | .143652 |

On the independent grid the largest radial Gram derivative was $-41.88816834871557$ at $s=.5222413793103449$, $\phi=4.869468613064179$. The preceding field had measured $-257.75965022063974$ at $s=.081$. The location of the lowest normalized metric eigenvalue was different again: $s=.9139224137931035$, $\phi=\pi/2$, eigenvalues $.010857386267643671,.796018199758717$, relative area $.09296599954206229$. The new poses and the short-layer replacement changed the physical surface as well as the sampling of the inner layer. The two finer meshes still exceeded the necessary hard-shoulder diameter cap $10(S+c\sqrt2)$.

Nineteen whole-grid pairs and nine independent meshes were measured; eight working updates were retained, with zero three-grid completions. The new exclusive costs in seconds were .173397020 for the new grids, 2.076520035 for the hard normal search, .209078721 for physical replacement, 4.210184436 for derivative rows, 13.119315585 for linear solves, and 114.448176375 for whole-shell measurements, totaling 134.236672172. No continuous qualification was returned.
