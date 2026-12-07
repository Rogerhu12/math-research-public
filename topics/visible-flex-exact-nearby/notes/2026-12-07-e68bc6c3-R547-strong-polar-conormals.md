# Complete material $L^2$ errors of four positive-cap conormals

Use the two true moderate double locks of R540, their R544 complete raw cap graphs, and precisely the four material heights and trial momenta of the corrected-central-wave receipt of R547. Use normalized physical circle measure at either simple turn. The signed defects are $\Delta_S=\Lambda_S h_L-p_L$ and $\Delta_N=\Lambda_N^* h_R+p_R$ in the orientation of that receipt. The following are bounds on all output orders simultaneously.

| complete conormal norm | order 10 | order 13 |
|---|---:|---:|
| $\|\Delta_S\|_2$ | .00260821 | .00362170 |
| $\|\Delta_N\|_2$ | .00188200 | .00207145 |

On each positive collar take the 84-mode compact lifting polynomial of [strong_polar_height.py](r508_physical_material_integral/strong_polar_height.py). Its turning trace truncation is restored through the full prescribed degree 268 by a squared cutoff of width .001. Its weak residual consists of the signed differential residual on each interior, the jumps of the material conormal at all seams, and the turning momentum discrepancy. The lift vanishes past the collar. Integration by parts against the true adjoint extension therefore charges no artificial far boundary. The all-angle interval observer [strong_polar_conormal.py](r508_physical_material_integral/strong_polar_conormal.py) covers all scalar and metric radial panels, all 96 Möbius modes, the actual finite low correction, and the physical angle Jacobian. It clears the powers of $C$ and $W$ before the squared angular quadrature and adds the certified analytical quadrature tail. Endpoint root uncertainty is included at every moving trial seam. Either transpose of the raw zero-turn perturbation has the R544 bound, so the Poisson argument applies to the north adjoint as well.

For each order write $e_0,e_h$ for the two turning discrepancies and $I,J,I_h$ for the integrated strong residual, full flux jumps and residual of the trace-tail lift. The material Poisson estimate gives
$$
 \|\Delta_e\|_2 \le e_0+e_h+(P_e+D_e\max L_e)(I+J+I_h).
$$
Here the two multipliers are below 8.044794 and 14.759315 respectively. The north integration used 5,135 closed radial cells, the south used 1,790, each with 4,096 angular evaluations and a whole-circle error enclosure. The compact trial is an auxiliary lift only: the estimate tests the residual on the entire genuine raw extension for every material $L^2$ datum. These four errors may be paired with true $L^2$ opposite height errors; the double-error term still requires the central momentum-to-height map.

[Poisson and raw perturbation proof](2026-12-07-e68bc6c3-R547-material-polar-poisson.md) · [Complete per-column receipt](2026-12-07-e68bc6c3-R547-strong-polar-conormals-receipt.json)
