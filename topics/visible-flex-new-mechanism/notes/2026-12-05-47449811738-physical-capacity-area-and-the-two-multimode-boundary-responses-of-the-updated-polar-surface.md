# Physical capacity area and two marked boundary responses on the complete polar annulus

Run 47449811738 continued both complete Cartesian surfaces and their two material coordinates from run 47446205050 on the same reference metric. The spatial variables entered a 17-dimensional boundary energy matrix, four physical area moments of the capacitary coordinate, the total area, the actual material stretches, both principal curvatures and both signs of the normal-ball test. The 17 traces comprise one difference of boundary constants and the two phases of each harmonic order from 1 to 4 on either rim.

Sixteen of 24 new directions supplied accepted finite steps. The difference between the analytic and measured spatial derivative of the matrix responses was $6.29\,10^{-11}$, against a change of $.00016670$. The physical area derivative differed by $1.96\,10^{-12}$ and the four capacitary moment derivatives by at most $7.83\,10^{-12}$. The position moved by .005484/.005480 on the two layouts, and the two material coordinates by up to .002393 in radius and .002204 in angle.

| Independent reading | First layout | Second layout |
|---|---:|---:|
| Material points | 56,277 | 69,715 |
| Maximum Gram error | .15155666 | .15155687 |
| Normalized eigenvalue interval | [.86838991, 1.15155666] | [.86839008, 1.15155687] |
| Maximum absolute true curvature | 3.39269393 | 3.39269669 |
| First/opposite radius-.36 ball penetration | .01727025 / .00285379 | .01727041 / .00285379 |
| Maximum radius from the origin | 1.79998857 | 1.79999997 |
| Minimum horizontal support margin | .00010503 | .00000000302 |
| Physical area | 11.98043591 | 11.98099686 |
| Physical dual/primal capacitary energy | 3.56577886 / 3.57049099 | 3.56514996 / 3.56949180 |
| All-clock independent-rotation eigenvalue ratio | 1.07501686 | 1.07486166 |
| Inferred tolerance from that finite matrix pair | .03615241 | .03608031 |
| Largest tolerance inferred from one rim alone | .03337127 | .03327098 |
| Balanced area-distribution difference divided by target area | .00380492 | .00377068 |
| Corresponding finite trial-error allowance at one part per million | .01244277 | .01194390 |

The original material error was .15217514/.15217606 and the original largest ball penetrations were .02069076/.02069114. The radius and horizontal support conditions accounted for 17 and 22 rejection flags, respectively. A single evaluation could have more than one flag. The curvature rose from 3.38897/3.38909; the updates did not reach the local curvature budget $1/.36$. The final nonlocal frame excesses were .44730/.45260; the three-point excesses were .000272/.000301.

The frozen conformal length was 1.78680578 and its area 12.02774588. The positive target area exceeds each of these finite physical areas by about .39 percent of the target. The optimized comparison moduli on the independent final reads were 1.77124211 and 1.77144926, with terminal phases .0003131 and .0005799 radians. The all-clock ratio uses an independent simultaneous rotation of the two rims' sine/cosine coefficient pairs at each harmonic order. Every rotational reference commutes with this transformation for every relative terminal phase. The two measured ratios indicate a discrepancy surviving any choice of radial metric on this physical body. Turning these values into a lower bound for the continuous surface requires certified upper and lower Dirichlet integrals. The separate capacity sublevel test on these finite trials did not exceed its allowance.

The working response grids contained 2,993/3,645 sites; the independent response grids contained 5,757/7,085. All physical reads in the table use the independent grids or the complete position layouts. Each stored response matrix is accompanied by its physical area weights, capacitary trial values, reference capacitance levels and reference area weights, so the physical distribution can be reused when selecting a new radial reference.

## Reproduction

- Run 47449811738, job 145448424129, attempt 1, trigger `1855ce2f13ccc104d418d8587066a17b9ade067e`; recorded scientific interval 982080213585 ns.
- [Boundary matrix and capacity-area operators](../scripts/r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims.py) at blob `8e1105dbbc0a7cf256d8499fe1076c48d3624e2c`, [five-field solver](../scripts/r938_change_the_actual_complete_polar_surface_with_its_two_multimode_boundary_responses_area_and_registered_metric.py) at blob `96a5a394c3c199da938c80f7c4e713e6668a0403`, [configuration](../computations/20261204-registered-multimode-polar-dirichlet-response-area-and-curvature-on-the-fully-updated-material-surface.json) at blob `1713106c456c18335169fa084020e9cdbf38b202`, workflow blob `bc331d3e5c538f27c5ec0fc1466e9c94bba93c20`.
- Archive 15902583871, 42883702 bytes, SHA-256 `983b727d4057daf4458a51a39b917c352e750f097b14fa6534ff3f82a92d8049`. Summary 307573 bytes, SHA-256 `e85cb0c2501eb86bde261cafae69102581c855559efdb8bd112a3dcfd8fa06d7`. Joint coefficient definition `complete-polar-rim-response-world-and-material-update.npz`, 5645 bytes, SHA-256 `3fb215b481f7bd0492dbacede3f653ccc8ac050ecf5be98ac650983d8c0ae6b5`.
- Layout 1 records all six working and material Cartesian jets, both original-to-final material jets, both curvatures and normals in `multimode-polar-physical-position-and-registered-labels-0.npz`, 18558313 bytes, SHA-256 `945b50967c639851bec0cb0d4cf8466d0f0da3b6ec8199c85e7fbd3eb98bb456`. Its finite boundary matrices and actual area profiles are in `two-physical-rim-dirichlet-matrices-0.npz`, 244233 bytes, SHA-256 `67bdcd2cb691cec48883bc6eeb219f5c4fa755e55891c166eb28f0b6cd00c10b`.
- Layout 2 records all six working and material Cartesian jets, both original-to-final material jets, both curvatures and normals in `multimode-polar-physical-position-and-registered-labels-1.npz`, 23774175 bytes, SHA-256 `5419e4260d1a73272eab690911ba801c662474fc0939c986a7e449589c13ce88`. Its finite boundary matrices and actual area profiles are in `two-physical-rim-dirichlet-matrices-1.npz`, 263327 bytes, SHA-256 `1fe3f8c66cfcc1d78f48f87f3a6caec3ef4d2d318a80ff7fa73d2a283ae106d6`.
