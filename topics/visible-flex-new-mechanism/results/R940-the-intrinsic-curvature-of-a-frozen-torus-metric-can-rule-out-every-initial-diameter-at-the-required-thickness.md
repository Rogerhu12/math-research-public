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


## A finite relative-tensor test on a genuine material disc

Suppose the realized tensor $G$ obeys $(1-\epsilon)g\preceq G\preceq(1+\epsilon)g$. A universal lower bound on its required radius is $r_0^2=(1-\epsilon)A_{\rm low}/(144\pi)$ for any proved lower bound $A_{\rm low}$ on the target area; a separately selected working radius may instead be used. Consider a rectangle in the lifted unit material torus, centered at $p$ and embedded there. If $\delta_i$ is its coordinate halfwidth, every path to its boundary has $g$-length at least $a=\min_i\delta_i/\sqrt{\sup g^{ii}}$ with the corresponding bound for each index separately.

If $K_g\le-k<0$ in this rectangle, there is no conjugate point on a radial path of length less than $a$. Two distinct minimizing geodesics producing a cut point of radius less than $a$ would form a geodesic bigon in the rectangle. It bounds a disc there, and Gauss–Bonnet would require strictly positive curvature integral. Thus comparison of radial Jacobi fields gives $A_g(B_g(p,a))\ge 2\pi(\cosh(\sqrt{k}a)-1)/k$. This ball lies in the $G$-ball of radius $\sqrt{1+\epsilon}a$. Comparison with $K_G\ge-1/r_0^2$ and the area-element lower bound force
$$
 (1-\epsilon)(\cosh(\sqrt{k}a)-1)/k
 \le r_0^2\bigl(\cosh(\sqrt{1+\epsilon}a/r_0)-1\bigr).
$$

If $K_g\ge k>0$ on the same rectangle, the upper area of its metric ball is $2\pi(1-\cos(\sqrt{k}a))/k$ for $a\sqrt{k}<\pi$, since early cut points only decrease the area. A closed embedded $G$-surface with reach at least $r_0$ has injectivity radius at least $\pi r_0$. The conjugate-radius estimate uses $K_G\le1/r_0^2$. A shortest closed geodesic, in the alternative case of the global injectivity-radius lemma, has total space curvature at least $2\pi$ and space curvature at most $1/r_0$. Its length is therefore at least $2\pi r_0$. Now the $G$-ball of radius $\sqrt{1-\epsilon}a$ lies in the target ball. When this radius is less than $\pi r_0$, the required inequality is
$$
 r_0^2\bigl(1-\cos(\sqrt{1-\epsilon}a/r_0)\bigr)
 \le (1+\epsilon)(1-\cos(\sqrt{k}a))/k .
$$
For $C^2$ realized embeddings one may first smooth them in spatial $C^2$, apply the smooth estimates with a slightly smaller curvature radius, and pass to the limit using the induced metric convergence and slightly nested balls. The bounds on their space curvatures follow from $C^2$ convergence. This argument does not differentiate a uniform tensor error.

The verifier encloses each target component and its derivatives up to two on a genuine rectangle by evaluating the Fourier derivatives through order four at its center, then bounding the remaining third Taylor term by an absolute Fourier sum through order five. The coordinate distance bound, the sign and magnitude of curvature and the final trigonometric or hyperbolic area difference are all enclosed independently. A point estimate is never used in place of the curvature bound on the disc. [Disc comparison verifier](../scripts/r940_compare_real_metric_disc_areas_to_both_curvature_bounds_in_a_complete_normal_tube.py)
