# Four bounded spatial steps with the support of every sampled interior ball

The public half-disk solver used the actual 51-coefficient endpoint from run 46404532739, extended by 195 local Cartesian coefficients. All original hard collars, the marked stationary body and the fixed radial metric were retained. Across four bounded blocks it evaluated 19 complete candidates, 1176 positive or negative directional perturbations, and no failed domains. Four steps decreased the joint working merit. No candidate passed the complete finite requirements.

| Measurement | Coarse mesh | Fine mesh |
|---|---:|---:|
| Relative strain | 7.88617 | 12.58112 |
| Maximum absolute principal curvature times the required reach | 180.39237 | 114.13675 |
| Largest ordered normal-ball ratio | 33.06514 | 87.26214 |
| Largest complementary-center ratio | 694.26312 | 3790.48191 |
| Phase-zero interior-diameter ratio | 1.00000 | 1.02566 |
| Sampled displacement divided by diameter | .19059 | .19823 |
| Smallest relative Gram eigenvalue | .00019166 | .00029160 |

Both phase-zero vertex diameters were 3.55453426644. The highest sampled surface point was at $z=.30441900938635624$. The true hard normals on these same finite meshes require vertical support of at least $.398009357776287$ for the mesh-based radius. The largest sampled deficits over all convex-hull face normals were $.36347792338364115$ and $.3517182462772713$, both attained by prescribed-ball sources. The fine grid's smallest relative Gram eigenvalue was at $s=.436875$, $\phi=7\pi/16$, with companion eigenvalue $.3184016310329297$. The convex hull of sampled vertices can have smaller support than the smooth surface.

[Public run 46405917567](https://github.com/Rogerhu12/math-research-public/actions/runs/46405917567), job 141804102668, head `1577cc18453dfcd47e5103bfbd392a68c7a66d76`, completed on 2026-11-30 at 11:06:47 UTC. The exclusive scientific times in ns were 35,405,162 for building both meshes, 83,096,024,374 for complete candidates, 13,810,574,250 for directional rows and 625,908,069 for bounded linear solves, totalling 97,567,911,855. The official 23,654-byte artifact 15373060210 has SHA-256 `364c013512e683e3d14d55b1ce05466c34fecccfbcd1e8bafe8cb486615afab3`. It contains the increment and physical coefficient states.
