# A second fixed meridian reduced the measured cubic resonance and missed the finite bending requirements

The public calculation [46579146403](https://github.com/Rogerhu12/math-research-public/actions/runs/46579146403) ran job 142409020170 on commit `87029d1fbf4e36a93861f03769fe81a17afb555e`. It completed at 04:57:28 UTC on 1 December 2026. It used 133,600,309,298 ns of new exclusive scientific work. The single 89,966-byte artifact 15453713670 has SHA-256 `731ab3ef5a59669b18906e7a408a3cbcb6263064fc8c76eef48ae0e641ab499e`.

The static search selected the shape parameters $(0.2,0.03)$ and then froze all four Bernstein coefficients of $U(z^2)$. Their binary64 hexadecimal representations are `0x1.a3d998339b480p-4`, `0x1.20c51e70b8a80p-2`, `0x1.0911369e26310p-3` and `0x1.0000000000000p+0`. The resulting fixed first form has descriptor SHA-256 `b883ce5aa7d213fa4ccffb3a2ab2ff669f535daa4a6247206ae9a7a6762451c9`. The separated fourth-mode solve measured a cosine cubic stress of $-0.2719332012$ on this shape. The corresponding original quartic value was $-0.4041208660$. The first two new finite fourth-mode eigenvalues were $-27.50007$ and $39.01480$. These observations leave a nonzero measured solvability defect. The low-degree simultaneous Cartesian fits gave smaller stress magnitudes $0.0415$ to $0.0441$ and independent second-order tensor coefficients greater than $3.09$.

Each branch accepted twelve new whole-path control changes from its own selected initial path. The fitting rule prioritizes crossing the sampled material threshold on both design grids. The physical outputs below use a third grid. The diameter of the new initial body is $2$.

| Signed branch | Peak endpoint relative Gram error | Peak sampled $0.2\lvert\kappa\rvert$ | Minimum signed ball gap in units of $0.2^2$ | Material registration lower bound divided by $2$ |
| --- | ---: | ---: | ---: | ---: |
| Positive | 2468.732326 | 397.208970 | -0.998794 | 1.040491 |
| Negative | 14553.193675 | 191.092225 | -0.998498 | 2.669716 |

The time-Bernstein enclosures at those independent spatial labels reached $2468.732326$ and $14553.193675$. The two amplified material readings occurred together with severe metric, curvature and normal-ball violations. The registration readings provide no qualification of either path. On the initial surface, the attempt to certify reach $0.201$ left 11,495 cells pending after 25,000 inspections. A separate positivity check for the meridian velocity left 2,601 cells pending. The stored artifact contains the frozen descriptor, static candidates, measured second-order fields, full path coefficients, both branches, comparison grids and the cost ledger. No whole-surface qualification or exact cubic cancellation was obtained.
