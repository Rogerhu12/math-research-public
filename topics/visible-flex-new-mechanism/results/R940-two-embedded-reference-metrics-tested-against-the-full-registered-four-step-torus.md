# Two embedded comparison metrics for the four-step torus

The [four-step movie](R940-four-world-and-comparison-tensor-steps-on-the-registered-torus-preserve-both-material-signs-and-improve-the-independent-metric-and-character.md) has 49 independently inspected times and 3,127 registered material points per time. On those 153,223 sites two reference constructions give the following extreme generalized eigenvalues.

| Reference | Original four-step world | Physical area normalized to its initial quadrature |
|---|---:|---:|
| Circular torus | 0.44560 to 2.04498 | 0.44603 to 2.03149 |
| Proved initial spline torus with one optimized material chart and scale | 0.37742 to 1.78757 | 0.37779 to 1.78928 |

For a circular torus of major-to-minor radius ratio $a$, area $A$, marking $L$ and latitude phase $\beta$, its metric in marked isothermal coordinates is
$$
 A\frac{(a^2-1)^2}{a(a-\cos(2\pi((Lz)_2+\beta)))^2}
 L^\top\operatorname{diag}(1,(a^2-1)^{-1})L.
$$
Writing $v$ for the meridional angle, integration of $dv/(a+\cos v)$ gives this conformal coordinate. Its reach divided by its diameter is $\min(1,a-1)/(2(a+1))$. The finite search inspected primitive rows with entries in $[-2,2]$, unimodular pairs, both marking signs and $1.5\leq a\leq4$. The best of the refined candidates had $a=3.5812002$, $\beta=.1302023$, rows $(1,0),(1,1)$. The common area used for the numerical comparison was $14.771560858074254$.

The second reference is the [strictly certified initial spline embedding](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md). At this time its affine correction is the identity, its ambient conformal parameter is zero and its physical normalization is one. The computation used its actual periodic $81\times89$ quintic control grid. A fixed five-by-seven periodic cubic displacement, translation and marking act on its material coordinates. Its true world metric is pulled back using both columns of the chart derivative. The global Lipschitz bound for the displacement is at most $457698164526593/1125899906842624$. The chart is thus a degree-one diffeomorphism. Differentiation of the two extreme eigenvalues through the true spline second jet agreed with a central difference within $5.48\times10^{-9}$ on the selected smooth branches.

The fitted reference similarity is the binary number $1.0749916384811513$. Its reach exceeds $.28648634$, and its area lies in $(17.08581030,17.08581093)$. The corresponding initial physical quadrature was $14.7715608581$. The second column of normalized prices keeps this fitted reference fixed while normalizing the physical area. These comparisons retain both original physical endpoint signs. The calculations bound the geometry of the reference embeddings and price two finite fitting families. A common metric for the actual movie remains open.

- [Circular torus solver](../scripts/r940_compare_the_actual_area_normalized_four_step_torus_against_metrics_of_embedded_ring_tori_in_multiple_integral_markings.py) · [run 48241737622](https://github.com/Rogerhu12/math-research-public/actions/runs/48241737622), job 148090189707, artifact 16254696750, SHA-256 `cdb56a16ad1879ee450e70ab8dc4656468baa3459b06eef6310200f893f81ec6`.
- [Embedded spline reference solver](../scripts/r940_fit_a_single_globally_realizable_reference_tensor_from_the_proved_initial_quartic_embedding_to_the_changed_torus_in_all_three_components.py) · [run 48242324920](https://github.com/Rogerhu12/math-research-public/actions/runs/48242324920), job 148092163236, artifact 16254104971, SHA-256 `93528295a6652f1d1f4d942f122fc38b9553883907b71b25e652ed92aaf0a82d`.
