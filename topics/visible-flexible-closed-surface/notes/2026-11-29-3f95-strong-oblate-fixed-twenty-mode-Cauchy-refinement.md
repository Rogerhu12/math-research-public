# Twenty measured Dirichlet modes on one fixed mixed-curvature cap

The material inlet, curvature-matched reference cap and five original geometric constants are those in the [over-hemisphere experiment](2026-11-29-3f95-strong-oblate-curvature-matched-cap.md). The source has 768 full angular samples and the 65-mode outward cylindrical ring SHA-256 `659364cd1373e32f37795bb1c3b44e81dd2488c8c84e7d1d66e6c546f31721cb`. This experiment prescribed the same **twenty** measured Dirichlet coefficients on every nonlinear solve, row SHA-256 `f11b7be62aecdb7ce1fc40839133ae681f804ea540745994142c5f3ea16a9d4c`. The stored high-frequency inhomogeneous lift remains present even when the free trial space has only seven angular harmonics. No target, polar scale, cap profile, or reference translation changed across this table.

[The native scalar driver](../scripts/3f95_strong_oblate_modal_complete.cjs) contracts radial Jacobi polynomials with the unknown coefficients separately for each Fourier mode. Applying the pointwise linearized Monge–Ampère residual and its transpose needs one forward and one adjoint angular contraction. The PCG preconditioner forms the exact diagonal angular blocks of the damped normal matrix, including all six radial and angular jet contributions and all their cross terms. Actual nonlinear residual and positivity tests follow every prospective scalar step. The second-order shape tensor used for curvature is distinguished from the physical metric observer, which differentiates the reconstructed position.

| Free harmonics / radial bands | Scalar held RMS | Actual complete-disk Gram on common sample | Form curvature | Scalar coefficients SHA-256 |
|---|---:|---:|---:|---|
| 7 / 9 | .03078868 | .006585398649 | 5.524 | `0206cb4f1c43ed0e7c2f8037563729eb4478974f091601891f64dd4a473b0977` |
| 12 / 12 | .01055848 | .000616497835 | 5.472 | `1fe117e8978970ab57cfed16e765c9d1e3817eee4296ecbbcab505cf508918e8` |
| 20 / 16 | .00271619 | .000116727494 | 5.468 | `8a84150313d8bdfae90660549631063471de1ae9a6f56a420bdafbb9f45616fe` |

The common observer has 65 radii and 145 half-sector angles, including both symmetry axes. The corresponding 35-mode physical rim hashes in order are
`3cc71af2ae42398bcfdb171b553a5aa429c1fcd10f0efa1919141f589fe1a85d`,
`5c6e55ebb3b289d61e0e61b505fc7d8395c2e495be05fd766d6ed2f5161c02bf` and
`551721d63cc17e6afd5bf81e2c80b898a3acccdb42e9b72a3e8b9cfdf9162b43`.

For the last position, the direct full trigonometric comparison of that 35-mode rim with the 65-mode inlet gave angular coefficient absolute sums $(.000036546,.00331313,.323927)$ for $\Delta\rho,\partial_u\Delta\rho,\partial_u^2\Delta\rho$ and $(.062078,1.09741)$ for $\Delta\rho_s,\partial_u\Delta\rho_s$. Direct boundary position and velocity discrepancies on this grid were $.00081649$ and $.035722$. Enriching the scalar interior resolves more of the fixed input. It leaves a genuine normal Cauchy mismatch in the geometric design. This is a numerical disk refinement, without a continuous Gram bound or a matched closed-surface conclusion.

~~~sh
node scripts/3f95_strong_oblate_modal_complete.cjs --controls 20
~~~

The optional `--deep` adds the larger 28/19 and 36/22 matrix-free spaces on the same twenty prescribed coefficients. The driver prints identities and compact physical observables. It writes no array to the repository.
