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
