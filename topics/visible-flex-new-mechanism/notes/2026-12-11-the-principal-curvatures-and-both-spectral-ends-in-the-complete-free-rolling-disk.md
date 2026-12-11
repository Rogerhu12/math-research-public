# Pricing both principal curvatures and both metric stretches on the physical rolling disk

The [script](../scripts/r940_both_physical_shape_eigenvalues_and_spectral_logarithms_on_the_opposite_disk_of_the_full_roll.py) and [parameters](../computations/20261211-two-sided-stretch-and-principal-shape-on-the-entire-free-rolling-disk.json) for run 48684173335 use half-24.json of run 48674838114, SHA-256 4fe7204922d9d6eb5df916d79464aa07313517a6ea7f2efe44628948fbbcaff9. Reproduce with the parameter file and an output directory as the two arguments, from the repository root with the configured input. The saved one-disk-j.npz files in order from j=0 to 3 have the following SHA-256 digests.

- 8ab3ee769ede115d851c910fec2886de174b826930134e7c3a68bffc6a032cd3
- 28fd4dd3bd57f37ad68954f2dae286ee7462e180c911862c932d5a65a784609f
- 48e703e50e0da6d5a5a6d3e98b711b1268e07b17a85ee869c0f8d9174d1482c8
- ffddf6674f97014292a776b9bd233496ec1f432b559e0a26f361c14d148cb445

The variable in the centering step is the symmetric matrix $\log G$ in the regular polar frame. All three components, with mixed entry weighted by $\sqrt2$, are retained. The fit centers logarithms. The independent validation uses the ordinary positive arithmetic mean $g$ of the five **true Gram matrices** and the absolute generalized spectral radius of $G-g$ against $g$.

In principal coordinates the derivative of $\log G$ multiplies its two diagonal variations by $1/\lambda_i$ and its mixed variation by
$$
 (\log\lambda_2-\log\lambda_1)/(\lambda_2-\lambda_1).
$$
This follows by differentiating along the diagonal and on a rotation orbit, with limit $1/\lambda$ at equality. The implementation takes the reciprocal arithmetic mean at gaps below $10^{-9}$. The penalty includes either log eigenvalue leaving a given interval plus a hard trial floor on area and minimum eigenvalue.

For the normal Hessian $H$, the true principal curvatures at any regular site are the two generalized eigenvalues of $(H,G)$. Writing $Hv=\kappa Gv$, $v^TGv=1$, the variation of a simple eigenvalue is $v^T(dH-\kappa\,dG)v$ by cancellation of the eigenvector terms. The derivative of the normal is incorporated by subtracting the tangential projection of the position Hessian times the corresponding first derivative variations. The hinge is now directly on $R|\kappa|$. Repeated eigenvalues use an orthonormal eigenframe for the proposal and the actual spectrum for the trial. The extra radial powers multiplying the free harmonics are even, preserving regularity at the pole.

## Independent checks on the actual disks

Use the boundary lift and free positions from the [first disk computation](./2026-12-11-area-collapse-of-a-free-full-disk-on-the-twenty-one-unit-roll-despite-a-small-absolute-mean-square.md), with 16,384 angular boundary samples. Phase offsets are $-.43,-.215,0,.215,.43$. Rebuild the independent verification grid with 5,841 sites per fitted disk after each stage. Compare to the arithmetic tensor mean on the five phases at each stage. The focal column uses $R=0.897$ times the maximum absolute principal curvature. Area and absolute component RMS are measured after division of the two polar frame columns by 3.61 and 3.55. The last two columns are on a separate sparse physical point cloud with both half turns. They record a sampled initial diameter lower estimate and the largest sampled $2R|N_p\cdot(q-p)|/|q-p|^2$ in the tested orders, not upper certificates.

|stage|relative peak|focal|least area|absolute RMS|initial chord|ball ratio|
|---:|---:|---:|---:|---:|---:|---:|
|0|1.3575149|4.3047571|0.4616701|0.6871115|8.5703188|2.6722224|
|1|0.9214743|5.4195895|0.4801630|0.2403523|9.6092967|2.3109341|
|2|0.4787057|1.6694775|0.6936175|0.1749737|10.8405075|1.2853785|
|3|0.3621291|1.6267229|0.3620462|0.1462289|11.1500706|1.0883927|

At labels 42, 126, 210, 294 use the true new boundary lifts and cubic interpolation of the final free coefficients, compared against the **unchanged** five-phase final mean. This gives relative peak 0.6583136, focal ratio 2.4310895 and least area 0.3659217. The largest absolute discrepancy in the three centered checks on a directional derivative of the objective was 2.1488e-7. Replacing only the angular boundary input by every other sample at fixed final coefficients and comparison tensor gives relative peak 0.3621291 and focal ratio 1.6266702. The largest change among the three fieldwise second derivative sup estimates is 1.4098652. Thus a small change in a sampled spectral peak would not ensure resolution of the second derivatives.

The area collapse is substantially reduced. The price is a very long disk. In particular the initial chord alone exceeds 11.15. The marked-point argument would need a diameter below 9.243 to guarantee the required amplitude from its current lower bound. Moreover the focal ratio exceeds one even at this test radius. Therefore the five physical positions fail, independently of any further angular interpolation. A new disk must control the actual distances and signed centers while the positions are being fitted.
