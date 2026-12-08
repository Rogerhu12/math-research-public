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

## Seven steps using the full symmetric logarithmic strain

The starting world, material and target fields came from the eight accepted updates above. All three independent entries of the full symmetric logarithm now enter the Gauss–Newton work. In a material frame diagonalizing the current pair, let $\lambda_a$ be its generalized eigenvalues and $e_a$ its target-orthonormal eigenvectors. The first variation is
$$
 (\delta\log B)_{ab}=\log[\lambda_a,\lambda_b]\,
 e_a^T\left(\delta G-\tfrac12(\lambda_a+\lambda_b)\delta g\right)e_b .
$$
Here the divided difference on the diagonal is $1/\lambda_a$. A centered independent evaluation whitens the perturbed common target in the same initial frame and recomputes the entire matrix logarithm. The maximum component difference at the better test step was $3.47\times10^{-9}$. The assembled Jacobian had 18,711 rows, 3,040 columns and 7,838,208 nonzero entries.

The reduced solves retained directions from the full least-squares system together with independent rows for focal curvature, normal balls, initial diameter, marked motion, the two harmonic periods and total area. Seven accepted steps used respective multipliers $0.025,0.05,0.05,0.05,0.05,0.05,0.05$. At 65 independently evaluated phases the maximum absolute log eigenvalue was 0.39558103, the ordinary relative error was 0.46312608 and the log RMS was 0.10124474. The ranges of the two period coordinates and log area were 0.00086030, 0.00132109 and 0.00156175. The sampled initial and terminal diameters were 2.6644084 and 2.810228. Using the conservative initial cap 2.66657560, the sampled maximum focal ratio was 0.99933222 and both signs of the normal-ball test reached floating-point roundoff. The two signed motion bounds were 0.308101 and 0.453743 times that cap.

These seven steps changed the physical images. Their geometry and metric numbers here are independent sample checks. The [complete all-time reach and motion proof](../results/R940-the-eight-physically-altered-torus-fields-have-one-certifiably-thick-closed-family-on-the-exact-union-of-all-knots.md) applies to the eight-step parent.

[Run 48056882628](https://github.com/Rogerhu12/math-research-public/actions/runs/48056882628), job 147444577476, trigger e625274273fceb2e5ec370a112f28497dffcb7bd, [source](../scripts/r940_linearize_all_three_spatial_log_metric_components_of_the_moving_thick_torus_and_solve_the_joint_reduced_gauss_newton_system.py) e22b6ee036f257c3acdcc096fa7a4ebdfe442dd9. Artifact 16164644616, 28,757 bytes, SHA256 **ca9965edfea2c66f66680b903798a3580d5e39a6cf9e81aef2297c041fc29aec**.

## Seven more steps on doubled spatial and temporal bases

The cardinal quintic two-scale relation transfers the world, chart and common tensor coefficients from $8\times10$ to $16\times20$ controls. Linear time-knot insertion transfers seven control times to thirteen. Independent evaluations of the six spatial jets of the same pre-step field agreed within $6.22\times10^{-15}$. The changed problem has 21,760 variables and 26,013 actual logarithmic tensor rows; its initial two full-matrix directional differences were $5.71\times10^{-9}$ and $7.86\times10^{-9}$. Actual focal directions, each normal-ball sign and all three physical period/area rows from rejected held trials were added to subsequent reduced systems.

The seven accepted multipliers were $1/32,1/16,1/64,1/32,1/32,1/32,1/64$. At 65 independent times, the maximum absolute log eigenvalue was 0.38059312, the largest ordinary relative error was 0.44501561 and the log RMS was 0.09668389. The two harmonic-period coordinates and the logarithmic physical area had ranges 0.00067737, 0.00126573 and 0.00152240. The initial diameter cap was 2.66528087. Using that cap divided by ten gave focal ratio 0.99876717 and signed motion bounds 0.30736858 and 0.45510080 times the cap. The smallest sampled ball margin was $-5.56\times10^{-16}$. Continuous reach of this new field still requires a separate proof.

[Run 48059062787](https://github.com/Rogerhu12/math-research-public/actions/runs/48059062787), job 147452081886, trigger 56a22dbe4ebea79fa6f7bb68b6fa99b28cf3c9bf, [source](../scripts/r940_refine_every_world_material_and_common_torus_control_and_exchange_actual_trial_contact_and_period_rows.py) a66b97d12527b2f4fea08115a5513cbec0067ece. Artifact 16168380909, 172,576 bytes, SHA256 **4f6aa580d9da1aeecb5042428e90ed08fb49fef56e579b0a7271fc735e8d1c7b**.

## World loads for the scalar Laplace spectrum

On the last refined physical world field, three smooth scale-independent spectral sums were computed. If $\lambda_j>0$ are the scalar Laplace eigenvalues, $A$ is physical area, and $c=5,10,16$, the observable is $\log\sum_j(1-\lambda_jA/(4\pi c))_+^4$. The physical Ritz calculation used periodic complex Fourier functions in both material coordinates. The coarse calculation used frequency box $[-6,6]^2$ at thirteen phases. Independent boxes of radii 9 and 12 used $111\times117$ and $151\times157$ world quadrature points at the candidate extreme phases. These are numerical Rayleigh–Ritz observables; a registration-independent eigenvalue exclusion would require two-sided continuous spectral bounds.

For an eigenfunction normalized by $\int |u|^2\,dA=1$, the derivative of $\lambda$ with respect to $G$ is integrated against
$$
 \sqrt{\det G}\left[\tfrac12(|du|_G^2-\lambda |u|^2)G^{-1}
 -\operatorname{Re}(\nabla_Gu\otimes\overline{\nabla_Gu})\right].
$$
The derivative of the physical area in $\lambda A$ is included. The corresponding world loads were checked on two independently perturbed physical fields: the better centered component errors were $2.52\times10^{-10}$ and $6.96\times10^{-11}$. Coarse log-trace ranges were 0.00399143, 0.00694107 and 0.01036828. A three-row physical correction reduced all three ranges at trial fractions 0.25, 0.5 and 1. The focal ratios became 1.00938, 1.02378 and 1.05302, and the normal-ball slacks became negative. None of these three physical trials passed the full geometry.

[Run 48062770983](https://github.com/Rogerhu12/math-research-public/actions/runs/48062770983), job 147464858124, trigger eaf443fff5b9e220585fafda9f4a5dc8eca643e3, [source](../scripts/r940_measure_low_laplace_spectra_on_the_refined_bour_torus_and_move_actual_world_coordinates_against_three_spectral_clusters.py) 9be811cfee6be345ed1fdb6e939e89f9b74ddafd. Artifact 16169530240, 325,805 bytes, SHA256 **8f1f5de349c084db28396fb84577e23236d6e9718f376936feab5dc47dd16292**. The earlier run 48062397768 stopped at the held-world check after a finite-difference loop had overwritten the name of the common tensor coefficient array. The correction protected the array and saved the intermediate spectral loads.

## Actual restoration at failed physical proposals

Run 48063647327, job 147467904223, started from the second set of seven accepted fields. It combined the full three-component relative metric with the three physical scalar Laplace trace prices. A finite proposal that violated a focal or normal-ball inequality was differentiated at its own world position and initial diameter. The solver could then change its world, material and target coefficients before reevaluating all original gates.

The five accepted fractions were $1/32,1/8,1/8,1/8,1/32$. The three $1/8$ steps required two, one and one restorative corrections. On the independent 65-phase grid the symmetric log peak went from .38059311 to .36301095, the ordinary error from .44501561 to .42366036, and the RMS from .09668389 to .09010728. The sampled focal ratio was .99933159. The two signed rolling-ball tests gave minimum gap $-5.56\,10^{-16}$. The two signed Procrustes lower bounds were .30645856 and .45797456 times the estimated initial diameter cap 2.66197498, while the sampled terminal diameter was 2.80553577. Independently changing both the time grid and the scalar spectral approximation gave the three log-trace ranges .00322107, .00585647 and .00902592. The actual marked harmonic-period/area ranges were .00059126, .00108284 and .00143678. These geometric and metric figures are finite diagnostics for the restored physical field. The all-time thickness proof in the earlier paper still concerns the earlier physical input.

Artifact 16170407827, SHA-256 `af2c2112c90ef1289042acf16232f088c5921ddd43c24f5c7e291c890fa854fe`, contains the accepted control field and every attempted fraction with its physical restoration prices.

### Simultaneous decrease of a free-target necessary lower bound

For each material site the logarithm of the worst two-time generalized eigenvalue ratio, divided by two, bounds the error for any fixed positive tensor. The derivative uses both actual time-indexed material tangent fields. The new program required its decrease along with the original fixed tensor error, the scalar spectral traces and the physical gates. Five candidate updates passed after physical restoration. On the independent 65-time field the ordinary relative error decreased from .42366036 to .40119560, while the full logarithmic peak was .35379395 and the RMS error was .08556561. The full pair check gave .33671005 in half-log units. Independently eliminating the common tensor at each sampled material site gave an ordinary optimum bracket [.32453710946,.32453710949]. These two displayed errors use different target choices.

The physical checks gave curvature ratio .99873881, normal-ball margin at rounding tolerance, initial diameter bound 2.65995366, and signed material lower bounds .30558315 and .46001845 times that bound. These geometry checks concern the retained evaluation grids. The new field has no all-time normal tube certificate. The run was 48069069973, job 147486742886, artifact 16172174369, SHA-256 5afa3f3828552c1186d785f7bdc654607477a1251fcd022a1f740cefec6a8566.
