# Choosing the entire initial metric with the marked material velocity eliminated

The analytic closed entropy reference is represented by 5,008 physical points with geodesic six-jets. Its proven initial reach is greater than $.82725$ and its diameter is below $8.133352$. The moving design here retains eight true marker trajectories from the nonreal polar model. The complementary region and the rest of that original polar disk may move. A fixed mesh, a small strain fit or a single isometric velocity does not provide a whole common-metric family.

At each physical point let $T$ be the two rows of initial tangent vectors and $U$ the rows of velocity derivatives. Put $G=TT^\top$, $H=G^{-1}$, $E=TU^\top+UT^\top$. The initial map is a smooth ambient deformation of the reference. For each proposed initial map we minimize the mean of $\operatorname{tr}(HEHE)/2$ plus a reference-Hessian cost and a small coefficient regularizer over 1,815 velocity coefficients. The linear constraint specifies the three velocity components at all eight markers. A Cholesky solve and a 24-dimensional Schur complement give the minimizing velocity. Positions at the same markers are fixed independently when varying the initial map. Define $M=HEH$. With regularization independent of the initial map the derivative of the minimized energy with respect to $T$ is
$$
 2\big[MU-MEHT\big].
$$
It follows by differentiating the two metric factors as well as $E$. The dependence of the optimal velocity on initial shape gives zero additional work by stationarity and the fixed linear marker constraints.

For the physical acceleration $A$, one more solve with the same factor minimizes the second strain $TA^\top+AT^\top+2UU^\top$, now with the eight true marker accelerations. When evaluating a finite time $t$ we use the initial map, its linear and quadratic velocity fields and an exact small marker correction from the prescribed physical circle. The eight world positions follow their prescribed trajectories even after the quadratic Taylor approximation is truncated. Finite-time metric errors below use the true initial metric of the corresponding optimized map.

## First-order shape descent

Actual run **47778062125**, job **146490001806**, used 1,608 work points and held the remaining registered points out of the velocity solve. The geometry rejection tests and the independent reporting used all 5,008 points. The first four checks of the shape derivative resolved the velocities anew on both sides; discrepancies were at most $1.73\cdot10^{-7}$ in absolute slope. The undifferentiated velocity stationarity residual of the first three accepted states was at most $4.1\cdot10^{-11}$, and their velocity marker errors were below $3.6\cdot10^{-10}$.

| Whole-field measurement | Original reference with fixed initial marks | Best first-stage shape |
|---|---:|---:|
| First strain RMS | 1.153756 | 1.128412 |
| First strain spectral maximum | 5.239286 | 5.073674 |
| Second strain RMS | 14.674733 | 15.272556 |
| Initial maximum absolute principal curvature | 1.157445 | 1.226980 |
| Sampled inward-ball diameter lower bound at $r=.815$ | 8.131162 | 8.149998 |
| True metric error at $t=.025$ | .118390 | .111986 |
| Maximum curvature at $t=.025$ | 2.43659 | 2.58908 |
| True metric error at $t=.05$ | .276128 | .288655 |

The search took six sampled-feasible shape steps. The initial opposite-center margin stayed at roundoff, including identical feet. The last step used essentially all of the selected initial focal and diameter margins. The first positive test time $.001$ already had curvature $1.23820$ on that last shape; the late endpoint failed the metric target. Reducing the velocity-Hessian regularizer increased the held second strain and yielded no tested feasible shape descent. These states preserve the exact eight marker conditions and supply measured full spatial maps and temporal fields. They fail the uniform metric and thickness requirements.

[Complete physical shape and velocity solver](../scripts/r940_design_a_complete_closed_reference_by_projecting_its_marker_velocity_before_moving_the_initial_shape.py) · [Parameters](../computations/r940-closed-initial-shape-after-whole-velocity-projection-20261207.json). Artifact **16041271734**, 9,763,907 bytes, SHA-256 **b2d626f30ae1d15a9b4a6419796d10f04a9306daa557347f3f4951bd1a5bf901**, includes the initial six-jets, both physical temporal fields, the actual strain tensors, marker-constrained finite-time coefficients and the full optimization history.

## Differentiating the second constraint inside the geometric bounds

A second calculation adds the squared norm of the full second strain with weight $.1^2/4$. Let $A$ denote the derivative rows of the minimizing acceleration, $F=TA^\top+AT^\top+2UU^\top$, and $L=HFH$. The derivative of the second energy with respect to $U$ is $4LU$. Solving the transpose of the original velocity normal equations with this load and zero marker values produces an adjoint field with derivative $Z$. Put $E_Z=TZ^\top+ZT^\top$ and $M_Z=HE_ZH$. The full second-energy contribution to the initial tangent gradient is
$$
 2(LA-LFHT)-2\{M_ZU+MZ-(M_ZEH+ME_ZH)T\}.
$$
Both regularizers are fixed reference quadratic forms. They enter the two solves, and the one additional transpose solve accounts for the minimizing velocity's dependence on initial shape.

At each independent physical point and simple generalized principal direction $a$ with $a^\top G a=1$, the solver differentiates the actual curvature through both the normal and metric. For $\kappa=\mathrm{II}(a,a)$ this gives
$$
 \delta\kappa=\delta N\cdot Y_{aa}+N\cdot\delta Y_{aa}
                  -2\kappa(a^\top T)\cdot(a^\top\delta T).
$$
Active initial inward-ball diameter pairs and nonlocal opposite-center pairs are differentiated from their world positions and the same normal derivatives. The proposed direction is constrained by these linearized inequalities in the metric of a shape regularizer. All accepted steps were repriced using the actual nonlinear tests on all 5,008 feet, including curvature, opposite balls, ranks, and sampled lower diameter. These checks do not bound arbitrary untested pairs on the deformed continuous surface.

Run **47779109266**, job **146493455695**, made eight accepted shape steps. The final set of active constraints in the measured dual contained 90 rows. The four direction checks gave absolute errors at most $3.09\times10^{-7}$ for the re-solved two-order objective and $5.51\times10^{-7}$ for the geometric prices. Compared to the initial reference, the held second-strain spectral maximum fell from $109.89886$ to $69.59485$ and its RMS from $14.67474$ to $11.78793$. The first strain had RMS $1.14335$ and peak $5.31032$. The initial lower diameter price was $8.137541$ and the measured maximum curvature was $1.220885$. At $t=.05$ the physical, marker-corrected quadratic prediction improved from Gram error $.276129$ to $.230181$ and curvature $4.47122$ to $3.58972$. At $t=.001$ its curvature was already $1.24749$. No output meets the required uniform metric and reach.

[Full constrained second-order source](../scripts/r940_fit_the_reduced_first_and_second_isometry_equations_inside_the_actual_whole_reference_curvature_and_diameter_cone.py) · [Configuration](../computations/r940-joint-curvature-cone-and-second-compatibility-for-the-full-reference-20261207.json). Artifact **16041786583**, 7,318,404 bytes, SHA-256 **3394d220c31fb5fbfba58165b72f4cb82e48133f3a64efaabf0cf5b1e20806eb**, contains the physical fields at the original, sixth and final shapes, all temporal coefficients, directional checks and complete accepted steps.
