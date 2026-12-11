# Joint shape changes with the disk energy matrices and a common log density

**Numerical evidence.** These two computations start from the large-motion [repaired physical family](../results/R940-a-complete-tube-and-both-large-motions-after-the-four-integral-physical-mirror-repair.md). For that input the [two cosine traces](../results/R940-the-two-disk-dirichlet-test-and-its-physical-derivative-under-the-quarter-waist-shift.md) give a strict whole-disk obstruction even though the two meridians pass. Both computations change the actual images. They cannot inherit any certificate for the previous images.

## Minimized boundary matrices on the physical disks

The [shape calculation](https://github.com/Rogerhu12/math-research-public/blob/b9c3931fb346779b09cf6115c9e4d99889a3db72/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b9c3931fb346779b09cf6115c9e4d99889a3db72/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48756367667 keep the four integral targets fixed and differentiate the minimized sine and cosine trace matrices. At each trial the finite interior extensions are optimized anew. A unit-direction test of the lowest cosine eigenvalue at step $10^{-7}$ gave .03844728813, against .03844728385 from the physical derivative. The optimizer used three then five odd boundary harmonics separately in each parity, with 13 radial and 15 odd angular functions in the interior. It accepted 16 then 26 physical steps. Each reported independent test uses the first six odd traces and 19 radial quadrature points per knot span with 131 angular points on the quadrant.

| Physical return | Minimum sine eigenvalue | Minimum cosine eigenvalue | Maximum focal ratio | Initial radius |
| --- | --- | --- | --- | --- |
| Input, five clocks | .99922803 | .98312719 | | |
| First stage, nine energy clocks | .99956462 | .98421030 | .96884310 | 1.48248413 |
| Last stage, nine energy clocks | .99966156 | .98455793 | .96614975 | 1.48246455 |

The focal checks use 17 and 33 clocks respectively. The finite interior spaces give large excesses at high trace frequencies and cannot be used as accurate estimates of harmonic minima. For the lower tail, even a single accurate trial extension can witness failure of a common metric. The physical updates do improve the lowest values here, but still miss the near-one threshold for a radial comparison. Archive 16507653112 has SHA-256 d3c50d5563f39d77e2a6bb40dece22f75aff5da7141fe87d1e2edccab8a556e8. The two members `energy-support-0.npz` and `energy-support-1.npz` have SHA-256 6fddf495a697fd116d9e2101069be56f51a0585f3026dc0c40d6f6136866f2c1 and 83ca648ea99604ed07f5dcfdf5ad7a280c4eca71b59c5ad81b4b4c6e276cb054.

## Common log density and moving supports

The [logarithmic disk solve](https://github.com/Rogerhu12/math-research-public/blob/15a342bd16e8a21965dddf801aad5c621a58678f/topics/visible-flex-new-mechanism/scripts/r940_solve_a_regular_logarithmic_disk_chart_and_a_shared_scalar_density_on_the_four_root_physical_cap.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/15a342bd16e8a21965dddf801aad5c621a58678f/topics/visible-flex-new-mechanism/computations/20261211-common-scalar-density-and-logarithmic-disk-on-the-four-constraint-physical-sphere.json) in run 48756334056 start with the linear conformality equations on each of three corrected physical disks, coupled by the common pole constant $c=.684882239704$. Fitting the common logarithmic density and correcting area and length gives the original four targets to rounding. After fitting only chart variables as initialization, the physical optimizer takes 25 then 44 joint steps. Its area and length targets are now allowed to change.

| Stage | Full spectral peak, nine clocks | Focal peak | Initial radius | Minimum Jacobian | Same-radius lower estimate |
| --- | --- | --- | --- | --- | --- |
| 0 | .07488800 | .97957235 | 1.46083798 | .96640538 | .06142894 |
| 1 | .04552738 | .97579894 | 1.48316890 | .96847768 | .04166683 |

For the [density elimination test](../results/R940-eliminating-the-whole-common-density-with-sharp-area-and-length-windows.md), at each of the common radial nodes, the solver inverted the radius at 53 physical angles for each of nine clocks. The independent radius discrepancy is below $3.34\cdot10^{-16}$. At stage 1 the strongest sampled pair has material radius .42267051063, both at the initial clock. The upper and lower values are taken at physical angle and height parameter $(1.02705914,.39043555)$ and $(0,.44016866)$ respectively. The single-point conformality floor is .02918840. The paired floor .04166683 exceeds that floor. The numerical moment test at this paired threshold accepts length 2.28790658 and normalized area 1.89369144. The latter lies within the computed range $[1.88321659,1.90430749]$. These are discretized tests with a free density, not a proof of the envelope extrema or convergence at a fixed comparison. The near-active pair motivates changing the charts and physical supports jointly.

Archive 16507659972 has SHA-256 b5d6deacb7aae269e5f08d612c75e577ac1f480ad30ca56c227c194220a67839. The two outputs `conformal-0.npz` and `conformal-1.npz` have SHA-256 ec3a153f8b366eb399c5dbad78720ce5bbf044e2f0cbfb87cb0ab6dd12632c25 and 2688508b9c73393e75144dfdebed24222730e60ff95a38feb6dbf08797783d1c.
