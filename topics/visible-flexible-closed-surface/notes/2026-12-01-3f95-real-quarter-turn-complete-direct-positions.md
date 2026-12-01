# Two accepted complete moving-initial fields in the quarter-turn Fourier space

We began from the projected, uncorrected full two-wing return described in `2b7d319fe1924e73a0ea35c1bae6c5002df4218a`. The two independent wing donors use the existing eight-degree time polynomial, with 32 meridian cells and complete true endpoint jet matching. New world displacements use radial harmonics through 2, angular harmonics through 4 and time polynomials through 2. The signed quarter-turn action leaves 96 independent real directions among the 405 world coefficients. The six charts and the three physical Gram components remained in the solve. Both endpoint vertical alternating labels were fixed for this stage.

The two training grids used (radial interiors, ordinary angles, times, radial phase, angular phase) equal to (5,16,5,.5,.137) and (8,24,7,.5,.473). The separate grid was (13,32,11,.5,.711). Each also sampled all four actual distinguished labels, both ends of each chart and both donor joins. For every linear step 41,808 positive-time metric rows and 134 true geometric rows contributed to the joint normal matrix. The geometric prices included both absolute principal curvatures, separated-point normal contacts, positive-curvature second-form sign and Gaussian mismatch. The 96-dimensional Cholesky solve used the original full normal action to check the constrained stationarity. All line fractions were additionally checked on all three physical grids.

| Accepted fraction | First metric peak | Second metric peak | Independent metric peak | Maximum sampled absolute curvature over three grids | Full relative linear stationarity |
| ---: | ---: | ---: | ---: | ---: | ---: |
| Initial | 0.9233887895181248 | 0.9210643248695896 | 0.9276874759251801 | 5.046573782623886 | — |
| 0.2 | 0.747359887505362 | 0.7399478227531815 | 0.7491564980288878 | 4.653520985492745 | 1.252742337717636e-15 |
| 0.5 | 0.42754785347997815 | 0.4273801874022205 | 0.44884492669044196 | 3.8310159712354057 | 1.2585920909689034e-15 |

The final field coefficient SHA-256 is `501e9bfe6ebceb8b0599b1bcf3e4b1d17f2c3950b18e0dfd066c09ac9ec03f1b`. Its 405 actual binary64 values were checked against an independent exact signed-orbit canonicalization, with zero component differences. Every forbidden coefficient vanished. The fitted nonlocal price decreased from 3.76456445 through 3.52254574 to 3.04852887. The corresponding signed positive-curvature product debt decreased from 1.23897183 to 0.99513383. The marked displacement bound on the finite grids stayed at 0.19580517. The input curve of this stage is distinct from the previous 832d field.

The third proposed full direction reached a stationary linear solution at 7.73e-16. None of its eleven nonlinear line fractions satisfied all acceptance tests. No third position was accepted. The required continuous tube, complete diameter, and fixed-metric convergence have not been established for this new field.

The direct producer is `scripts/3f95_strong_waist_paired_symmetric_direct.cjs` at `351f7c34777ec192abbf835212e04554b48a4b8a`. Call `run({steps:5})` and hash the native little-endian bytes of the returned Float64 coefficient array. The full six-jet symmetry fixture at `9211ee4cc28e68afee58d901c9bbc627f0abebf2` compares independent analytic Fourier differentiation at 480 points with direct position projection, with max error 2.14e-15.
