# R2056. The curvature penalty on the physical two-jet annulus

**Numerical evidence.** In R2048 the Cartesian shoulder fits matched both second jets and reduced their metric error at the price of large actual principal curvatures. On exactly these retained data, fitting the metric together with two signed curvature inequalities substantially lowers the principal curvature. Each measured finest fit still misses both the physical reach allowance and the common metric.

Use the balanced material disk and the two true data sets at $x=27/16$ and $x=16/5$ from R2048. Write the induced first and second forms of a trial as $I,II$. In an $I$-orthonormal frame compute the two eigenvalues $\kappa_1\ge\kappa_2$ of $II$. Add residuals $\max(0,\kappa_1/3-1)$ and $\max(0,-\kappa_2/3-1)$ with increasing weights. These are residuals of the trial's own physical principal curvatures. The three Gram entries continue to use the fixed initial balanced metric. Boundary-trace corrections, spatial basis and free cap pose are the same as R2048. The code differentiates the generalized Rayleigh quotient. For an $I$-unit principal direction $v$, its derivative is $v^\top(\delta II-\kappa\,\delta I)v$. The implementation differentiates the actual cross-product normal as well as both fundamental forms.

At each phase and size the solver compares the saved R2048 coefficients with the zero-interior-correction pose, choosing the lower combined starting cost at weight .22. The four successive penalty weights .12, .35, 1 and 3 use 12, 16, 17 and 18 iterations respectively with damped backtracking. The independent centered directional derivative discrepancy, normalized by one plus the largest absolute finite-difference derivative in that check, is below $.00000256$ for the tested directions. Both the 28-panel, 96-angle, 7-by-32 basis and the 42-panel, 192-angle, 10-by-48 basis were run. Readback doubles both panel and angular counts and recomputes the two physical principal curvatures from the actual Cartesian derivatives.

| Time | Peak Gram error | RMS Gram error | Peak absolute curvature | Minimum area ratio |
| ---: | ---: | ---: | ---: | ---: |
| .35485766 | .138615 | .054697 | 3.147317 | .930361 |
| .40245484 | .154833 | .062765 | 3.137406 | .922336 |
| .45099143 | .162792 | .062078 | 3.140144 | .928962 |
| .50000000 | .161007 | .060986 | 3.120267 | .935278 |
| .54900857 | .166476 | .068208 | 3.147688 | .917204 |
| .59754516 | .155876 | .063078 | 3.142397 | .921770 |
| .64514234 | .138824 | .054919 | 3.146467 | .929601 |

These are rounded readings at the final weight, 84 panels and 384 angles. At midpoint the four weights give peak curvature $4.26987,3.37376,3.15776,3.12027$ and full Gram peak $.127075,.152305,.159176,.161007$. The two independently restored midpoint jobs agree in curvature to $10^{-9}$. At the first and last repaired times maximum curvature moves from the inner collar to $x=3.145982$ near the cap; at the other five it lies at $x=1.741518$. The measurements describe this actual trial family and do not prove an obstruction to another mixed-shoulder solution.

**Reproduction.** [Run 48884917410](https://github.com/Rogerhu12/math-research-public/actions/runs/48884917410) uses [workflow source d832b48f9b3410ee83d4fe2a50bec8e2e1f24a57](https://github.com/Rogerhu12/math-research-public/blob/d832b48f9b3410ee83d4fe2a50bec8e2e1f24a57/.github/workflows/larger-6b811939-osc-frozen-metric.yml). Section 1 output artifact 16573238045 has SHA-256 `3fa8dd649a91d2ac334c909756c7dd1dbcb96ccf75219c7379edeb3284f7d18d`; section 2 artifact 16575001057 has `05413cf1949ea399f1a2c85c7105afbaef8af9f271e9a66e3eeed4d9390d8311`.
