# A frozen torus metric has a scale-invariant necessary thickness test

Suppose a smooth Riemannian metric $g$ on a material torus has a closed $C^2$ isometric embedding in $\mathbb R^3$ of diameter $D$ and reach at least $r=D/10$. The two principal curvatures in absolute value are at most $1/r$. Therefore $\max|K_g|\le1/r^2$. The open normal tube of radius $r$ has volume $2r\,\operatorname{Area}(g)$ by integrating the normal Jacobian and applying Gauss–Bonnet on the torus. One can first integrate at smaller radii and pass to $r$ by monotone convergence. Its diameter is at most $D+2r=12r$. The isodiametric inequality now gives
$$
 \operatorname{Area}(g)\max|K_g|\ \le\ 144\pi .
$$
This test permits the initial diameter to vary. For a selected numerical working radius $r_0$, the separate necessary condition is $r_0^2\max|K_g|\le1$. These necessary conditions concern an exact isometry of the fixed metric. A point curvature alone is insufficient to reject a uniform relative tensor tolerance when second derivatives of the approximating metrics are uncontrolled.

## The recorded analytic metric

Use [the actual periodic log-Cholesky construction](../scripts/r940_eliminate_the_tangent_frame_angle_and_both_periods_of_a_fixed_torus_metric_from_real_surface_jets.py). If the two metric coframe components are $\theta^1=a\,du+b\,dv$, $\theta^2=c\,dv$ with $a,c>0$, its connection has components $\omega_u=(a_v-b_u)/c$ and $\omega_v=(b\omega_u-c_u)/a$. Therefore $K=(\partial_u\omega_v-\partial_v\omega_u)/(ac)$. The stored Fourier coefficients of $\log a,b,\log c$ define one actual spatial metric. All six required component jets are calculated at identified dyadic material coordinates by enclosing the trigonometric functions and each binary coefficient with interval arithmetic.

For $h=\log(ac)$ the actual area is $\int e^h$. Write $\bar h$ for its constant Fourier term and $S$ for an upper bound on the absolute oscillatory Fourier sum. The pointwise second-order Taylor bound and Parseval give
$$
 \operatorname{Area}(g)\ge e^{\bar h}
 \left[1+\tfrac12 e^{-S}\sum_{k\ne0}|\widehat h_k|^2\right].
$$
The coefficients are symmetrized for the real-valued scalar field before summing them. The material extrema proposed by a numerical search are only candidates for the two independent interval evaluations. [Actual fixed-target verifier](../scripts/r940_test_the_intrinsic_curvature_of_the_actual_frozen_spatial_metric_against_both_fixed_and_free_diameter_torus_thickness.py)
