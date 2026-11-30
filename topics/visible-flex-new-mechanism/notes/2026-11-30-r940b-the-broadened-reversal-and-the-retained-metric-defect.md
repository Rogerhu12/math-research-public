# R940B. Broadening the spatial reversal restores the sampled thickness tests

Public run [46416643913](https://github.com/Rogerhu12/math-research-public/actions/runs/46416643913), job 141840920196 at commit `3ffd213f370099f0d7493a1861c933c54936f694`, finished successfully. It continued the same fixed R940B material and the same finite circumference field (97 angular points, 94 regular radial subdivisions plus the registered breaks). It recovered the canonical initial state and complete narrow-width records from run [46415845875](https://github.com/Rogerhu12/math-research-public/actions/runs/46415845875). That first attempt used 22,011,298,795 ns of exclusive scientific time and stopped at its first broader width because a method name collided with the stored angular grid. The successful continuation used a further 79,929,054,872 ns of exclusive scientific time.

Exactly one spatial update was accepted. It broadened the physical spine's internal reversal from width 0.005 to 0.025. The 132 underlying coefficients and 42 circumference, center and shape controls were retained. No material registration changed in this update. The tested seven-component screw motions produced no additional acceptance. The final state is in the Actions artifact 15377855742, 35,803 bytes, SHA256 `aae088213215954686593d5d6496a0451d693c0e10f859c8a2693e5debaacb63`.

| Angular sample count | Initial maximum relative Gram error | Final maximum relative Gram error |
|---:|---:|---:|
| 32 | 0.3532714640 | 0.3532714640 |
| 48 | 0.3533502537 | 0.3533502537 |
| 73 | 0.3532833356 | 0.3532833356 |
| 89 | 0.3536201555 | 0.3536201555 |
| 103 | 0.3589750593 | 0.3589750593 |

The maximum principal-curvature ratio across the measured material grids, the larger geometry cloud and the explicitly retained pocket fell from 2.23491238 to 0.87170773. At the earlier missed site $(t,p)=(4.40322580645,3.40497001030)$ the initial canonical field returned principal curvatures $-0.50243110$ and $2.19026397$. The maximum absolute principal curvature over the separate 50-point pocket fell to 0.52582999. Across the thirteen phases the maximum signed open-ball defect fell from $6.32690\,10^{-5}$ to $4.45\,10^{-16}$ or less. Repeated physical grid points make roundoff-scale equality possible in that test. The final sampled diameter was 10.20387935, the tested radius 1.02038793, the support gap 3.20928302 and the minimum opposite-phase inward-center margin 0.32361241. The fixed disk has diameter 2.26. The curvature and ball tests cover finite sets of points and phases. The five-grid strain still exceeds 0.35, and no full-surface, full-time reach or common-metric qualification follows.
