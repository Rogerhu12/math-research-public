# A free initial vertex and 123 compact terms lower the whole sphere motion below 95 ppm

**Proved by interval arithmetic.** The same full material sphere and true middle metric $g$ as in [the 13-term descent](./R940-thirteen-compact-position-changes-strictly-lower-the-whole-closed-motion-below-100-ppm.md) admit another motion $Z$ with
$$
 94.371 < 10^6\sup_{p,t}
 \|g^{-1/2}(Z_t^*e-g)g^{-1/2}\|_{\rm op}<95.
$$
The previous motion's actual supremum exceeds 99.623 ppm. The new positions keep the middle unchanged and allow the initial and final positions to vary. They are $C^2$ embeddings continuous in spatial $C^2$, with
$$
 D_0<2.986650,\quad \operatorname{reach}(Z_t)\ge .2986651>.1D_0.
$$
At a common time $\delta_{\rm mat}>.30008D_0$ and $\delta_{\rm E}>0$. This is a further true reduction on the entire time interval. The gap to one ppm and convergence at fixed $g$ remain.

## Definition of all 123 terms

Use the same original background motion, indexing by links, spatial octant, angular and radial mesh, and exact compact position formula as in the [previous construction](./R940-thirteen-compact-position-changes-strictly-lower-the-whole-closed-motion-below-100-ppm.md). Concatenate just the three files below. All amplitudes are exact decimals in the indicated units of $10^{-9}$. The [reproduction notes](../notes/R940-local-physical-pulses-and-the-reusable-affine-cell-ceilings.md) include input and archive hashes, script links and the sampling conventions for obtaining the terms. The inequalities below use the outputs checked by hash. No optimization tolerance or sample error is taken as a bound on the continuum.

| File | Run | Terms | SHA-256 |
|---|---:|---:|---|
| compact-pulses.json | 49228887613 | 13 | 7343a10088f49df696a7457993d51c9b37bb906e92460626f14a84fcb0b137aa |
| successive-1.json | 49230056392 | 84 | c2b3875ff23240548cd16860529a0c1574c805ec5f494acda948af4a80c842e7 |
| successive-3.json | 49231216560 | 26 | 39461b1a1feb203fda3435e7363509a93f15c9b5fed0116e8721b5184f1c5dff |

Each of the last two files contains the increments of two consecutive solves. A time weight with endpoints $-1,r$ and a peak at zero means $1-t/r$ for $0\le t\le r$ and zero for $t\ge r$ on the first half. All other time weights have the previous form. The time interval itself is unchanged. In particular the pulses have value zero at the junction with the first cubic. Reflect and exchange the second half as before. All the previous regularity and parity checks are unchanged.

## Updated cells and curvature

The [affine verification](https://github.com/Rogerhu12/math-research-public/blob/63821414f5ddd4554729aba1f73ca95737369734/topics/visible-flex-new-mechanism/scripts/r940_refine_the_persistent_material_ceilings_including_endpoint_pulses.py) in [run 49232716538](https://github.com/Rogerhu12/math-research-public/actions/runs/49232716538) takes each residue $j\bmod4$ followed by the three files above. The [workflow](https://github.com/Rogerhu12/math-research-public/blob/63821414f5ddd4554729aba1f73ca95737369734/.github/workflows/angular-projection-at-seventeen-spheres.yml) checks their file and archive hashes and restores the earlier merged ceiling table. Use the union of all supports of the 110 newly added terms (1204 cells) and all cells whose old ceiling was above 95. Outside this union the exact earlier 13-term positions remain unchanged and the old bound suffices.

The new test passes the complete sum of terms to the previous interval kernel. It treats the first vertex inside the same position loop as the others and includes its first adjacent link. For a retested polar cell without terms, divide the angular derivative by the known factor $1-v$ exactly as in the original chord test. There are no changed polar cells. Every retested material cell receives the full 43-link metric check, with the ceiling list 95, 96, 97, 98, 100 in ppm and refinement parameter 5. Every affected time link within a retested cell also receives the direct focal check at radius .2986652. Time and radial focal subdivision limits are raised to 12 and 14. Sectors include all 6120 cells in their residue class after replacement.

| $j\bmod4$ | Job | Retested | Focal blocks | Accepted focal leaves | SHA-256 of updated list |
|---:|---:|---:|---:|---:|---|
| 0 | 151460206623 | 574 | 3094 | 32948669 | e9b67bcce15c2edd889796a96e1f0685ea7d461d8e79a87499267a7b4a5b481c |
| 1 | 151460206269 | 615 | 3200 | 25579794 | 7ab3ce340ad3aeb59c991ca194feebdb6cf0c876711fcc9b7c9ab58e804aeaac |
| 2 | 151460206678 | 604 | 3037 | 21454006 | 69c9c9b022ce80cbf7e4e0e663b0fc59024a4776224469275a870e91069b39b5 |
| 3 | 151460206698 | 625 | 3143 | 33375006 | 2d7a8ba438f283f5117ac929628237ec888de87de101c1f2589ee2220b1812d5 |

All 12474 new focal blocks passed. Of 24480 cells, 24479 passed at 95 ppm or better. Only $(j,k)=(79,71)$ had ceiling 96.

For this last cell use [the one-cell check](https://github.com/Rogerhu12/math-research-public/blob/e857a5b65aa41c8c26d039b8f633300ddf2e1613/topics/visible-flex-new-mechanism/scripts/r940_last_pending_95_ppm_cell_and_a_lower_witness_on_the_current_cartesian_trajectory.py) in [run 49233588218](https://github.com/Rogerhu12/math-research-public/actions/runs/49233588218), job 151463037429, on the same files. Use just the 95 ppm tolerance and allow further angular bisections. All 43 links passed, with 57 final boxes and maximum extra depths 6 in each of angle, radius, time. Thus the 86 affine links all have strict bound 95 ppm.

For the lower witness let $t=0$ and
$$
    480\phi/\pi=110.25,\qquad v=.292+.017(2/9).
$$
Evaluate the actual Gram difference $E$ at angular coordinate $x=-1/2$ in cell 110, radial fraction $2/9$ in span 78, on the first vertex of the first link. In the common scaled frame before multiplying by the physical scale, $\det(E+.000094371W)<-6.83\cdot10^{-15}$ for the middle Gram $W$. Both sign tests at 94.372 ppm are strictly positive definite. This establishes the claimed lower bound.

## All cubic times

The original [56-link test](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) used both angular panels $j,239-j$ on each of 70 radial spans for $0\le j<120$. Its [source](https://github.com/Rogerhu12/math-research-public/blob/554be078d5bd86845aef8ab1a0ba1fc435b7fcb4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) counts each entire cell by the largest tolerance index used for it. In [job 151221858568](https://github.com/Rogerhu12/math-research-public/actions/runs/49158582678/job/151221858568) the final counts at 87, 89, 92, 96 ppm were 8394, 1, 4, 1. We use the same run's cumulative counters. They are reported by HARD after all 70 radial spans of the stated $j$ have finished. Each worker takes the increasing sequence $j\equiv r\bmod4$ for its own $r$. Absent counters are zero.

| Worker | Last $j$ | Cells so far | 89 | 92 | 96 |
|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 70 | 0 | 0 | 0 |
| 3 | 15 | 280 | 1 | 2 | 0 |
| 0 | 48 | 910 | 0 | 0 | 0 |
| 0 | 60 | 1120 | 0 | 2 | 1 |

The two increments are on disjoint sets of angular panels. Their sum equals the final count at every index above the first. Thus all panels outside $j\in\{7,11,15,52,56,60\}$ already have bound 87.

Use [the six-panel test](https://github.com/Rogerhu12/math-research-public/blob/bdc153deb4f3ece408b39016e972b11674b0a09e/topics/visible-flex-new-mechanism/scripts/r940_isolate_and_refine_the_six_possible_angular_cells_of_large_cubic_strain.py) in [run 49232958437](https://github.com/Rogerhu12/math-research-public/actions/runs/49232958437), job 151460983966. It restores the identical cubic controls and parameter file at revision 554be078d5bd86845aef8ab1a0ba1fc435b7fcb4. It tests all 420 paired cells in the two angular groups with the original interval kernel, levels 87, 89, 90, 91, 92, 93, 94, 95 ppm, angular refinement parameter 5 and depth limit 10. In particular the seven-point reconstruction is still an enclosing calculation of the entire degree-six time polynomial. The clock output has SHA-256 c9fbefcd6e521a9beea25955fb0868e983a4fdc29c38dfb393284cc388e28cae. The sorted list cubic-ceilings.json in archive 16726177962 has SHA-256 9211e0446dce70b95dc2ed83549776f79a39a392861109d0dffb8d22a828ee19.

Exactly 417 cells passed at 87. The exceptions were $(60,20),(60,21)$ at 91 and $(60,22)$ at 89. The first index is the paired angular index and the second the cubic mesh's radial index. There were no failures. This proves the strict 91 ppm bound on all 56 unchanged cubics, and hence the 95 ppm bound on the full movie.

## Global geometry

The new sum of absolute term bounds is at most $.000003219$ in physical units. Outside the 1290 total spatial support cells the original reach bound applies. Within them, every cell carrying a newer term has a new focal check on every link touched by any term. Untouched links inherit their previous focal bounds. Thus the absolute principal curvatures are everywhere at most $1/.2986652$. Use the [global displacement and curvature criterion](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) on the entire family, including its three material reflections. It gives the stated embedding, reach, diameter and simultaneous displacement conclusions. All earlier tests compare to the same true middle, so there is no change of metric at the joins.
