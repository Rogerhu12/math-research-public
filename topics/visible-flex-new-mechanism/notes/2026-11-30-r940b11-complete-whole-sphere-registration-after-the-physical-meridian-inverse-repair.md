# R940B11 whole-sphere registration after the physical meridian inverse repair

Public [run 46531047982](https://github.com/Rogerhu12/math-research-public/actions/runs/46531047982), job 142244731279, completed at 23:11:06 UTC on November 30, 2026. It used the bracketed derivative-preserving cap inverse at commit `cd16b946d69b33d87693d0052be6558a961b549e` and recovered the two independent physical paths from the mean-curvature solve. Each retained its existing coefficients. Each accepted **zero spatial steps and zero material maps**. Their common frozen material is the initial B11 induced metric. The two trajectories have separate histories.

The independent 176-angle rule read 13 times across each path. The denominator in the last column is the sampled initial diameter of 10.242913910879034.

| Physical coefficient array | Relative Gram error | Curvature times tested radius | Largest signed ball defect | Finite-label lower length | Upper length on sampled labels and times | Lower length / sampled diameter |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `origin_0` | 0.03209095970717468 | 0.9551283494083955 | 3.675239799272598e-15 | 0.042451412440916346 | 0.0424978638175824 | 0.004144466390157644 |
| `accepted_1` | 0.04604716384958396 | 0.9676933794421505 | 3.68946675512971e-15 | 0.2716057560536106 | 0.2787063879152181 | 0.02651645404977359 |

The existing 104-, 136- and 160-angle rules gave respective metric errors of 0.01393, 0.01863 and 0.03390 for the first path, and 0.04603, 0.05113 and 0.04899 for the second. Both components of $O(3)$ enter the material-registration lengths. The continuous material amplitude, continuous spatial diameter and reach still require bounds. The positive ball defects in the table are at floating-point roundoff scale.

The successful continuation reports 1,199,133,239,219 ns of new exclusive scientific work. Its two earlier interruptions separately reported 92,700,950,170 ns and 512,761,625,056 ns. The final 311,299-byte artifact is 15433173809, SHA-256 `6cd08590fc7b859364a20e231698960572b7b26cfe48b977c8fddf40062dcc64`.
