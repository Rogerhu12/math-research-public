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
