# The areas of the seventeen node spheres rule out one ppm for every registration of the 161 ppm motion

The [closed sphere on 64 short cubics](R940-one-complete-motion-at-161-ppm-after-joint-in-time-focal-repair-on-the-short-cubics.md) has two physical positions whose areas force the error of every single comparison metric to exceed **1.2037671 ppm**. The material diffeomorphism may vary arbitrarily with time. The obstruction occurs already on the third-level seventeen-node input before interpolation.

Let the true areas of two positions be $A_+>A_-$. If their pullbacks in any registrations lie between $(1-e)g$ and $(1+e)g$, taking the square root of the determinant in dimension two and integrating gives $(1-e)A_g\le A_-\le A_+\le(1+e)A_g$. Consequently
$$
e\ge (A_+-A_-)/(A_++A_-).
$$
The quotient increases with the first area and decreases with the second. The complete-surface integrals for labels 2 and 14 in the table give $A_+\ge a\,10^{-12}$ and $A_-\le b\,10^{-12}$ for the integers $a=23060903713410$, $b=23060848193559$. The strict integer inequality $10^{13}(a-b)>12037671(a+b)$ gives the bound.

## Frozen physical input and integration

Run [49046779136](https://github.com/Rogerhu12/math-research-public/actions/runs/49046779136), job 150865995909, at revision 9569a4ee99436a5b9c8dc611c66256e57dfb534f uses the personal fixed_seventeen_area entry. It invokes the full-disk interval integration from f4d2307b86482de57560c4bd4c259aec35a70e91 with the first three spatial corrections of the actual third-level shapes. The material coefficient array is annulus/local-0.npz from artifact 16616091789, member SHA-256 614038f44aca8fe6b670021bbe94e1c11a74f5561c396517e326ef49c28d8d1e. The area output file SHA-256 is 7b9e6e1eba80893d0e9c7ad4b8e3509a99a2e5c6530d2caa9a1eae91ba068720. Each interval includes the quadrature remainder on the whole sphere. The physical exchange supplies the other eight nodes.

| First-half label | True area, outward midpoint ± radius |
| --- | --- |
| 0 | 23.060870316 ± 3.19e-10 |
| 2 | 23.060903714 ± 5.90e-10 |
| 4 | 23.060893023 ± 2.00e-10 |
| 6 | 23.060863109 ± 5.01e-10 |
| 9 | 23.060853840 ± 4.30e-10 |
| 11 | 23.060859769 ± 2.03e-10 |
| 14 | 23.060848193 ± 5.59e-10 |
| 16 | 23.060858955 ± 1.28e-10 |
| 18 | 23.060866797 ± 3.07e-10 |

All seventeen positions admit an exact common-area physical correction by multiplication with $d_j=\sqrt{A_0/A_j}$. The table gives $.9999992758<d_j<1.0000004798$. Their individual reaches after this change exceed .29864778 and the initial diameter is still below 2.986448. The area-corrected positions require their own metric estimates. Extending this correction to the 32 physically distinct intervening cubics requires continuous-time area estimates or a new proof of their scaled reach. The six-layer seventeen-node area result concerns different shapes.
