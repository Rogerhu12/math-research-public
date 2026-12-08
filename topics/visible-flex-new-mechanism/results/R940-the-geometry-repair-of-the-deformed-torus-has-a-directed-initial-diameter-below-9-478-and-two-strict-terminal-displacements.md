# The repaired torus has initial diameter below 9.478 and both strict terminal displacements

The actual [geometry-only update](../notes/2026-12-08-a-geometry-only-repair-on-the-actual-sixteenth-torus-opens-both-rolling-margins-before-the-next-metric-update.md) satisfies
$$
9.4628181804<D_0<9.4772234769,\qquad
\delta_{\rm mat}>3.2939305776,\qquad \delta_E>1.7426036584
$$
at the same terminal time. The common working radius $0.948$ is strictly larger than $D_0/10$. The complete motion consists of smooth embeddings with reach greater than 0.2908496509 at every time. The expanded full-time numerical rolling search found 0.9563699469 as its smallest refined candidate. A directed lower bound of 0.948 for the full motion remains open.

The initial bound uses the stationarity of every supporting plane on the smooth, compact undeformed tube after applying its actual repaired world map. Each initial normal circle has 112 true samples; there are 512 initial axial sections. Parallel transport from a section to the nearest sampled section and the subsequent angular adjustment can be combined as a straight material path in local Bishop coordinates. There the metric is diagonal, bounded above by $(1+\kappa_{\max})^2ds^2+du^2$. Consequently the squared intrinsic distance from each point to some true sample on the undeformed surface is below 0.0066695418.

For a fixed unit world direction $e$, take a global extremum of $e\cdot\Phi(X)$ and a shortest geodesic of the undeformed tube to the nearby sampled point. Its initial first derivative is zero. Along the path the second derivative has absolute value at most $\|D^2\Phi\|+\|D\Phi\|\|\mathrm{II}_{\rm tube}\|$. The undeformed unit tube has $\|\mathrm{II}_{\rm tube}\|\le1$ because the original axial curvature is below one half. The bound on the physical derivatives before dilation is 1.4217080741. The difference of the two directional support widths thus costs at most that bound times the squared intrinsic covering radius. This controls every supporting direction of the entire continuous initial image.

All integer representative errors were at most 0.001209 before dilation. Eight levels of face-direction cones from orders 4 through 512 bounded every integer support width. The last four cones closed. The sampled integer diameter lower estimate uses one explicit pair. The same true Bishop transport and both material coordinates as in the [previous endpoint proof](R940-the-sixteenth-physically-deformed-torus-is-a-continuous-embedded-movie-with-both-required-macroscopic-displacements.md) determine the repaired endpoint marks. The direct terminal chord exceeds 12.9624307939, yielding the image displacement by the change of diameter.

The material map is precisely the previously proved diffeomorphism. The new physical map and its positive dilation were enclosed separately on 128 time slabs. The whole-motion lower world Lipschitz bound is 0.6898131564. The two-point quadratic reach transfer gives the uniform positive bound stated above.

The [directed implementation](../scripts/r940_certify_the_repaired_torus_initial_diameter_at_stationary_support_points_and_both_actual_endpoint_displacements.py) ran at 47983365511, job 147197752274, artifact 16133222698, 6,555 bytes, SHA256 e80f3bdcf7e526a7ba9d97f24747cb757e869978862f1448fb7b2267df04e9a6. It consumes the original physical repair artifact 16134110731. The complete working-radius calculation uses the original and transformed spatial operators separately.
