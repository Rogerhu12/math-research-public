# Four joint physical, material and tensor updates on the closed spline torus

The initial physical and material splines are the [continuous thick torus](../results/R940-a-positive-whole-time-material-chart-and-an-outward-space-time-focal-test-on-a-complete-spline-torus.md). The [endpoint harmonic energies](../results/R940-the-two-actual-endpoint-images-of-the-proved-thick-torus-have-separated-unmarked-harmonic-energies.md) require the physical images to change. This computation moves all three Cartesian coordinates, the material diffeomorphism and one fixed positive definite material tensor.

For each time $t$, the actual embedding candidate at material coordinate $y$ is
$$
 (Y_t+V_t)\bigl(U_t^{-1}(y+\chi_t(y))\bigr).
$$
The two corrections $V_t$ and $\chi_t$ have independent periodic degree-five spatial control nets, $8\times10$ each, and seven piecewise-linear time knots. The initial physical correction is free. The common tensor is $L(y)(I+H(y))L(y)^T$, where $LL^T$ is the nine-time mean of the original registered material Grams and all three entries of $H$ have independent periodic control nets. There are 3,040 scalar coefficients. The inverse chart, the first-order Jacobian of the composed surface, and its derivative with respect to both physical and material unknowns are evaluated on those fields. Two independent centered differences of the generalized eigenvalue work had absolute errors $4.4\times10^{-10}$ and $1.4\times10^{-9}$.

Four steps passed the 25-time acceptance checks. On those same grids, the maximum absolute logarithmic spectral error to the common tensor changed from $0.61283836$ to $0.52449858$, and its RMS from $0.14626716$ to $0.12486861$. The maximum absolute coefficients of the physical, material and common-tensor changes reached $0.0105001$, $0.00420008$ and $0.0294001$. The periodic differential bound on the material correction is $0.099929<1$, guaranteeing a degree-one diffeomorphism. The coefficientwise lower eigenvalue bound for $I+H$ is $0.94120$.

| Independent 65-time measurement | Value |
| --- | ---: |
| Largest absolute logarithmic generalized eigenvalue | 0.52230433 |
| Largest ordinary relative error | 0.59885170 |
| RMS logarithmic spectral error | 0.12093719 |
| Observed initial and terminal diameters | 2.65814368 and 2.79981653 |
| Ratio of signed material motion bounds to observed initial diameter | 0.31252317 and 0.44490106 |
| Largest sampled $0.2658\,|\kappa_i|$ | 0.99114207 |
| Minimum sampled signed ball margin | $-5.6\times10^{-16}$ |

Four later model directions failed the line search. The independent initial chord exceeds the previous computation's fixed diameter ceiling $2.658$ by $0.00014368$. The complete continuous thickness proof applies to the previous physical splines. The new physical corrections require their own diameter, focal and nonlocal checks. The acceptance run's absolute area residual range was $[-0.046365,0.004419]$ in physical area units.

[Native run 48053001043](https://github.com/Rogerhu12/math-research-public/actions/runs/48053001043), job 147431234041, trigger 38922eddd9007d660d12774807330b6b0d7542a7. The [full physical evaluation](../scripts/r940_free_the_registered_material_map_and_the_common_spatial_tensor_on_the_entire_rigorously_thick_bour_spline_torus.py) is commit a841a6c385840ddf1ad2760e1b1480259a4ef91f, and the [joint update](../scripts/r940_move_all_world_coordinates_material_coordinates_and_one_complete_spd_target_from_the_proved_thick_spline_torus.py) is e5489742d5718ea85ca5ab56653ac5fee0f993c5. Artifact 16163348638 retains the three control arrays and independent material Grams, 3,183,728 bytes, SHA256 **e0f42e9a190d176bd851fe3e51c2a6b35a59a635ec293e82b4bf49cc6cc7bff4**.

## Eight physical steps with a variable initial diameter, two harmonic periods and area

For a tensor-product periodic spline with exact second-derivative bounds $B_{xx},B_{yy}$, every physical point is within $B_{xx}/(8n^2)+B_{yy}/(8m^2)$ of its bilinear interpolant on an $n$ by $m$ grid. This follows by applying the one-dimensional linear-interpolation remainder one coordinate at a time and using the nonnegative linear weights. The diameter of the convex hull of all interpolants is the grid diameter. Thus the true diameter is at most the grid diameter plus $B_{xx}/(4n^2)+B_{yy}/(4m^2)$. For each spline summand, degree five and periodic uniform knots give $B_{xx}\le n_{\rm knots}^2\max|\Delta_x^2 c|$, and similarly in the other direction. The bound is applied to both physical summands. This run evaluated the resulting formula in floating point on a $193\times211$ grid. It used a common trial radius $D_{\rm cap}/10$ for every time, including its derivative in the focal, ball and motion rows.

The two periodic harmonic coordinate solves provide the physical matrix $H$. At each time the model imposes the allowed ranges of $\log(H_{11}/\sqrt{\det H})$, $H_{12}/\sqrt{\det H}$ and $\log A$, where $A$ is the area of the complete torus. All three have genuine world-coordinate derivatives. The larger of the three errors in the centered directional derivative was $1.74\times10^{-10}$ at the first step size and $5.53\times10^{-11}$ at the second.

All eight new physical and material updates were accepted. The step factors were $0.20,0.10,0.05,0.05,0.10,0.025,0.025,0.10$. The validation-grid peak logarithmic error to one common tensor decreased from $0.517660$ to $0.420362$, and RMS from $0.124874$ to $0.110677$. The three intrinsic ranges decreased from $(0.001736,0.001582,0.003394)$ to $(0.000976,0.001437,0.001824)$ on the same grid.

The independent 65-time result had peak log error **0.42116322**, ordinary relative error **0.48576309**, and RMS log error **0.10682003**. The two conformal ranges and logarithmic area range were $0.00097150,0.00143984,0.00184374$. The initial diameter estimate was $2.66583198$, including $0.00207117$ of interpolation allowance. The terminal observed chord was $2.80849399$. At this diameter scale, sampled focal ratio was $0.99762490$, both signed ball tests reached numerical precision, and the two material-motion ratios exceeded $0.30971449$ and $0.45084528$. The all-coefficient chart derivative bound is $0.219477$ and the target positivity bound is $0.873291$. Complete continuous curvature and nonlocal verification for this new physical sum requires the common refinement of its two distinct knot systems.

[Run 48055040966](https://github.com/Rogerhu12/math-research-public/actions/runs/48055040966), job 147438282060, trigger 7241607e03bed63bcc83462bfa0ce1c9e68ae10c. The [source](../scripts/r940_couple_the_actual_initial_diameter_both_harmonic_periods_and_area_to_the_registered_physical_torus_metric.py) is commit adc30ce8ea0a280ccb3870169f782c68a240c72d, blob cdb044b5e8ef758ac65029d348f87ce1de043ee4. Artifact 16165639229, 30,743 bytes, SHA256 **c6e3118fbed7f3e313bfa019bbab327a17c4dc2b4ed3752538a0fe4ebba5db4a**.
