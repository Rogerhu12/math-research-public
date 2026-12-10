# Varying the full shoulder and the material turning profile of the actual waist

Release the [previous fixed negative shoulder and prescribed positive side](2026-12-10-reversing-the-long-end-and-pricing-the-physical-radial-disk-with-exact-pole-closure.md). The central belt is now a straight extrusion only for $|z|\le .003$. Write $C_b$ for the material waist radius (perimeter divided by $2\pi$), and use material angle $\phi$ on a quarter. In terms of the clamped cubic basis functions $B_i$ on $[0,.758]$, vanishing on its right through second derivatives, set
$$
 \theta(\phi)=\phi+\sum_i d_i\left[\int_0^\phi B_i(t)dt-\frac{2\phi}\pi\int_0^{\pi/2} B_i(t)dt\right].
$$
Use the reflected planar tangent $(-\sin\theta,\cos\theta)$ at speed $C_b$ and choose
$C_b=.8845/\int_0^{\pi/2}(\sin\theta-\cos\theta)d\phi$.
In particular the **actual** intercept difference is fixed in the exact quadrature model and the entire outer interval of angles has constant signed curvature. The remaining halfwidth for a localized perturbation after a quarter sweep is $C_b(\pi/4-.758)$. A negative value of the curvature on this arc is allowed; a zero value gives translation instead of rotation of a patch.

The [solver](../scripts/r940_free_the_entire_shoulder_and_redistribute_actual_waist_turn_around_the_sweeping_circular_patch.py) differentiates both primitive coordinates, the angle and both boundary derivatives with respect to every $d_i$, using ten Gauss points per subpanel split also at evaluation angles. It uses the [same spatial B-spline and sparse solve primitives](../scripts/r940_solve_the_424_disk_in_cartesian_positions_with_common_closed_pole_and_positive_density.py). The reference orbit is a quintic Hermite interpolation of $(0,L,0)$ and $(C_b,0,0)$ (value and two derivatives in pole-to-waist coordinate $y$), plus clamped quintic basis functions flat to second order at both ends. There is no curvature sign restriction. This is one common radial reference for each candidate; all these controls are still allowed to change during fitting.

The first 11 by 18 solve took 26 steps and drove the positive background turn to its lower cutoff. The weak radius was approximately 913.02 and the next derivative test exited the allowed region. Only the completed coefficients were retained. To reproduce the signed continuation, use the [settings](../computations/20261210-new-clock-with-free-waist-and-every-curvature-sign.json) and the saved input free-actual-waist.npz in the specified first/ directory (artifact 16411333246, ZIP SHA256 fad725b7c886d091d243ce55ea1b34fc6affe30dc1bb6120a745bfa937ae9aee). The preceding version of the solver and configuration generate that first layer with the positivity cutoff. The continuation removes that one-sided bound, penalizes both signs above 3.295 in magnitude and checks the two unchanged sets of knots before using the saved coefficients.

| Grid | Further steps | Independent Gram peak | RMS | Largest actual focal ratio |
|---|---:|---:|---:|---:|
| 11 by 18 | 58 | .119653 | .043742 | 1.61351 |
| 19 by 30 | 46 | .115178 | .041718 | 1.54174 |
| 30 by 48 | 36 | .116539 | .040532 | 1.61110 |

At the last level the intercepts were 1.272341 and .387841, $C_b=1.01207144$, the protected signed curvature was −.16871130 and the spare halfwidth .0277289. The minimum sampled relative area density was .9219758. The maximum norm 1.492878 violates the chosen bounding sphere, the minimum weighted flow −.164837 loses the sufficient tube test, and the sampled focal ratio violates the local curvature gate itself. The Gram peak occurs near $(.823968,.668296)$, far from the focal peak near $(.032856,1.456084)$. Using a hard common pole does not in itself control its neighboring curvature. The above numbers compare discrete physical fits; none of them are an all-point tube or a frozen-metric convergence assertion.
