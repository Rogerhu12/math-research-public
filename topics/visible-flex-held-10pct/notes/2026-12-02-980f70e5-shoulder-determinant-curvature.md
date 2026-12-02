# A sharper strict curvature bound for the actual finite shoulder

For the accepted cloud shoulder at field a253c500 the original area, sign and positive-definite interval certifications are unchanged. Let I and II be its actual first and second fundamental forms, and let k0 be the exact binary64 value in the two verified inequalities k0 I ± II > 0. The common lower bound on the two determinants on the entire shoulder is 0.8622972143307457.

The fixed material metric is h'(s)² ds² + a(h(s))² du². In the angular chart u=ψ−e(s)sin(2ψ)/2, the bound |u_ψ|≤1+|warp| follows from the nonnegative monotone quintic cutoff. If the physical relative operator error is ε, then

$$
\det I\;\leq\;(1+\varepsilon)^2\,\max |h'|^2\,\max a^2\,(1+|\mathrm{warp}|)^2.
$$

To bound the physical a, sum the certified physical-radius transfer error with the maximum of the six exact scalar Bernstein controls of the auxiliary radius on each radial span. The controls are the true binary64 endpoint values and first/second derivatives combined in exact rational arithmetic. The full-circle determinant upper for the cloud shoulder is 3.0532614622219376. As det(k0 I ± II) = det(I)(k0 ± κ1)(k0 ± κ2) and both principal factors are positive and less than 2k0, the measured determinant lower bound gives

$$
|\kappa_i|< k_0-\frac{\inf\det(k_0 I\pm II)}{2 k_0\,\sup\det I}<3.307848000128 .
$$

The calculation uses the original continuous finite cloud shoulder with tensor 112e276af632280ebe885c3b3375450f33bb0ce54984f3a6d8383477ab3c03c2 and its own physical metric error 5.181794558122836e-9. The same calculation can be repeated on independently certified candidate shoulders. The source is scripts/resume_980f70e5/returned_shoulder_bounds.py. The center receipt is scripts/resume_980f70e5/parameters/cloud-shoulder/tighter-curvature.json (SHA-256 b0b6ed6e2b55d9a175e022e13dba23e5f8d5de047788276b5514f3a68bdbdedd).

## Original scope and independent readback

This strengthens the cloud instance of [R182](../results/R182-strong-spectral-shoulder-geometry-and-metric.md); it does not change its field, physical metric, meridian, tensor, interpolation or already verified boxes. The original continuous shoulder source and eight receipts are recorded in [the cloud shoulder readback](2026-12-02-980f70e5-cloud-strong-shoulder-geometry.md). On 2026-12-02 12:34 UTC the root agent reran the exact rational determinant calculation against the original cloud field, shoulder and all seven certificate dependencies. The output was byte-identical to b0b6ed6e2b55d9a175e022e13dba23e5f8d5de047788276b5514f3a68bdbdedd. The shared shoulder diameter remains at most 2.979715291190434 and its support lower bound remains 0.456219713420876.

The pole cap and complete closed surface have separate obligations. No common-rim, whole-surface reach or refinement claim follows merely from this improved shoulder bound.
