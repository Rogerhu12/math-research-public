# An analytic comparison metric passes both intrinsic curvature tests on the complete torus

**Physical return used by the historical 112-phase evaluations.** Runs `48196729236` and `48199346647` used the physical driver at blob `4cbd820b87b8441940c96b4ec2f8750065e16612`. It restores each phase's baseline two harmonic periods and area. The comparison tensor uses its own released period and area parameters. The saved world positions, six-jets, spectral ratios, endpoint motions and geometry tests below refer to this fixed-physical-return body, including the $3/8$ parent of the subsequent eight world steps. The alternative physical rule actually adding the three prescribed increments is a different family, with separate endpoint, spectrum and contact tests. A coefficient-by-coefficient comparison at $t=0$ found the same intrinsic harmonic coefficients within $1.8\times10^{-17}$ and different physical return coefficients. At $h=1/8$ their maximum difference was $0.00073205$. [Retained coefficient comparison](../scripts/r940_identify_which_saved_torus_constituent_differs_between_the_full_physical_phase_run_and_its_strict_one_time_replay.py), run `48203697037`, job `147962152366`, artifact `16237740235`.


On the same 17 physical phases and 3426 registered sites of the endpoint-corrected torus, a new fixed analytic target gives a largest relative spectral error of $0.408946017$. The previous $13\times15$ target gave $0.42769830$ and [fails the one-ppm thickness requirement](R940-the-smooth-shared-comparison-metric-of-the-endpoint-corrected-torus-exceeds-its-permitted-intrinsic-curvature-at-a-certified-material-point.md). The new target has an exact marked conformal class and total area, a directed full-domain curvature bound, and a certified positive-curvature integral greater than $4\pi$. The physical spectral comparison is still a finite measurement.

## The metric and its exact invariants

Use the original period-one coordinates $z\in\mathbb T^2$. Fix the stored binary numbers $a=0.29089866711260437$, $b=-0.291408912238707$ and $A=14.785136667670283$. Define

$$
H=\begin{pmatrix}a&b\\b&(1+b^2)/a\end{pmatrix},\qquad
g=\lambda H^{-1},\qquad
\lambda=Ae^u/Z,\qquad Z=\int_{\mathbb T^2}e^u\,dz.
$$

Here $u$ is one real trigonometric polynomial with 120 frozen cosine and sine coefficients. The two coordinate differentials are harmonic because the conductivity $\sqrt{\det g}\,g^{-1}=H$ is constant. Their marked energy matrix is exactly $H$. The area density is $\lambda$, with integral exactly $A$. The fixed binary values and the exact determinant-one definition above specify the target without a quadrature convention.

Put $f=-\operatorname{div}(H\nabla u)$. The conformal curvature formula and zero mean of $f$ give

$$
K=\frac{f}{2\lambda},\qquad
\int_{\mathbb T^2}K_+\,dA=\frac14\int_{\mathbb T^2}|f|\,dz .
$$

Any embedded torus must cover all supporting normal directions with its nonnegatively curved part, so the latter integral must be at least $4\pi$. A bounded-curvature immersion with reach at least $r$ also requires $r^2|K|\le1$.

## Full material domain

The calculation encloses $Z$ in $[1.1257033085463657,1.1257033085464054]$. It integrates a Taylor polynomial in $u$ on a uniform grid exceeding its trigonometric degree in each direction. The two exponential tails bound the difference between the integrals of the complete exponential and its grid rule. A fixed $\{-1,0,1\}$ function on $40^2$ squares gives an independent directed lower bound on $\int |f|$ by integrating each Fourier mode against its squarewise sign. The resulting bound is

$$
\int K_+\,dA >14.1988437932294 >4\pi.
$$

At $r=0.26358670381769816$, greater than the required initial radius on the measured B endpoints, Taylor bounds on $u$ and $f$ in dyadic squares give $r^2|K|\le0.9996123409508613$ on the entire torus. The four successive levels examined $256,1024,1992,1848$ squares and left zero unresolved. The sine and cosine range reduction uses rational Machin bounds for $\pi$ and a directed Taylor remainder. Every exponential is range reduced and resquared with outward rounding. On the separate $151^2$ diagnostic grid the scaled maximum was $0.89605506$.

The same change of the comparison target leaves the [measured endpoint diameter and signed motions](R940-the-complete-forward-charts-of-the-endpoint-corrected-torus-certify-its-true-initial-diameter-and-unmarked-physical-image-motion.md) attached to the original world family. The two intrinsic inequalities are necessary conditions for an embedded common metric. They do not produce an isometric immersion or a full-time tube for the corrected B world.

## Reproduction

[Actual metric design](../scripts/r940_optimize_one_complete_torus_log_density_with_exact_marked_periods_and_area_inside_true_curvature_and_global_physical_spectral_constraints.py), blob `cd0a1ff2cee1550e08ba857f258a6cd9b1dd033a`, trigger `7b7ed7b15f98841f68949350732db6b08d888fcc`, native `48188192251`, job `147908720941`, artifact `16229798951`, 3358 bytes, SHA-256 `b943975e447c10ef5132edd57a2c39663c2021c27c54e64c0b8ae468fe2efced`.

[Independent continuum certificate](../scripts/r940_certify_the_entire_curvature_and_positive_curvature_mass_of_a_periodic_common_torus_log_density_with_a_fixed_harmonic_tensor.py), blob `768c5e4cf0f2e45879828d0edb48ed9c456799cd`, trigger `9a8c23f81b77356d3bc66675aa5cca6ccb444ad2`, native `48188494629`, job `147909779580`, artifact `16228994820`, 738 bytes, SHA-256 `6f5a380c3de6375af086dab72f68219a9185c2f315911e3b0ab1f4e9024243c4`.

## A global comparison chart

For a pulled target $h=\Phi^*(\lambda H^{-1})$, factor the comparison chart into periodic degree-one maps $x\mapsto x+\xi(x)$. With $H$ constant and $\lambda=Ae^u/\int e^u$, each factor leaves the intrinsic curvature extrema, marked periods, and total area of $h$ unchanged. It changes the matrix in the original material coordinates and hence changes the full three comparisons to the measured world, including its shear and density. For an increment after the current chart, write $w=D\Phi\,v$. Its true directional derivative is
$$
D\log h[v,v]=\nabla u(\Phi)\cdot\xi(\Phi)+2\,\frac{(H^{-1}w)\cdot D\xi(\Phi)w}{w^TH^{-1}w}.
$$
The local radial and axial directions enter the same expression. The Fourier coefficients of each accepted $\xi$ are frozen binary numbers. A rational upper estimate $L$ on $\sup\|D\xi\|_2$ below one yields $\Phi$ globally injective modulo the period lattice, orientation preserving, and of degree one at every point; it also gives the common factor $1-L$ for inverse-Lipschitz estimates. An actual comparison step is accepted only after re-evaluating every retained registered pair. Because $\Phi$ belongs solely to the comparison target, the physical marked points and the initial diameter do not move.

Eighteen accepted increments on the same 17 phases and 3426 material points moved the measured extrema to $[0.5923008457223228,1.4076700579724737]$. This gives a finite relative error of $0.4076991542776772$ for a single globally defined positive target. The global diffeomorphism certificate for each increment preserves the preceding intrinsic curvature bound, positive-curvature integral, marked energy and total area. The world positions were fixed throughout these chart steps.

[Full comparison chart and analytic derivatives](../scripts/r940_design_the_common_torus_metric_in_a_variable_global_conformal_chart_with_a_rigorous_degree_one_diffeomorphism_at_every_accepted_step.py), blob `f399b1e9eddc3bbc182d43c19fbee09760daa5ef`, trigger `7dae07a81e7419c7a9b0c3ce1fde2ecdc2f6bbbc`, native `48188501566`, job `147909806883`, artifact `16229194693`, 25201 bytes, SHA-256 `f6471176cffea4c64177b1afb2ed908fae779d0b004ba58fbb60b3df8cbab3eb`.

## Open common period and area window

The same $u$ admits genuine variation of $a=H_{00}$ and $b=H_{01}$ by up to $1/512$ each, and of $\log A$ by up to $1/256$. Define $H_{11}=(1+b^2)/a$ throughout. Independently allow the original diameter cap to grow by a factor up to $1+1/256$. Every target in this full parameter box obeys

$$
r^2|K|\le0.9999246574989598,\qquad
\int K_+\,dA>14.0289662755932,\qquad
r=0.26461633937948614 .
$$

The certificate bounds each $k^THk$ and each signed character integral over the complete parameter box. It uses the least possible $A$ in the upper curvature test, the largest radius in the enlarged diameter window, and the same $Z$ because $u$ stays fixed. Zero spatial boxes remain unresolved. Any marked degree-one comparison diffeomorphism preserves these intrinsic inequalities. Moving this common period/area tensor in the physical family requires solving its separate return equations.

[Directed variable-invariant certificate](../scripts/r940_certify_a_three_parameter_open_window_of_common_period_and_area_tensors_through_the_entire_intrinsic_curvature_of_the_measured_torus.py), blob `df16206e9446067426a0529616aed7de0bc7af0e`, trigger `fa87a3bfc9d102901a6e7eee2b1648863cbd95f5`, run `48190225934`, job `147915798001`, artifact `16230642246`, 792 bytes, SHA-256 `0d2e4998a442469e1f65e7daf0cebac689fa803621635753c8f637a12fe5868c`.

## A physical direction under the new comparison target

At each of the 17 phase nodes, the Cartesian direction can move the initial surface as well as later surfaces. The local basis satisfies the linear period/area return equations, and the physical contact, signed marked-motion and registered harmonic inequalities contribute 23244 rows. The all-time positive probability witness uses the original weight and the same 40 characters. Eleven exchanges of both tensor inequalities reduced the worst supported first-order upper estimate from $0.40769915428$ to $0.40316025010$. The retained field is the ninth exchange when numbered from zero. Seven rows still exceeded the tolerance at the final exchange. The complete linear upper estimate includes the worst excess; the nonlinear world, all-time reach and common metric are separate tests.

[Local physical and comparison-chart exchange](../scripts/r940_exchange_both_registered_physical_spectra_and_the_complete_harmonic_bank_on_period_preserving_local_cartesian_torus_directions.py), blob `59fab79103c0037e4bc3cf82aabc6878022fba19`, trigger `b4c3beafdb855d0d589685d2ad49649754679907`, run `48189190839`, job `147912226150`, artifact `16230946463`, 36466 bytes, SHA-256 `069a8489805e04a8a9cee2e29646d2882b186b27bb953102e0c2b0ddfe581c83`.

## Physical derivatives with respect to the three shared invariants

The initial and later physical immersions now have three additional candidate directions, corresponding to the two independent entries of the physical harmonic energy matrix and the logarithm of the physical area. Their effect is computed separately on each of the 93 original phases. For a physical variation with $\dot C$ the variation of the harmonic-coordinate pair solves the two zero-mean equations

$$
-\operatorname{div}(C\nabla \dot U_j)=\operatorname{div}(\dot C\nabla U_j).
$$

Differentiating the normalized complex area integral uses both $\dot U$ and the physical area-density variation. This gives all 40 complex responses for each of the three source directions, including at times that did not support an active wave in the previous exchange. The old registered complex table reproduces to $1.37\times10^{-14}$. Four independent centered differences through true nonlinear returns give a maximum absolute derivative discrepancy of $5.56\times10^{-8}$. In the open parameter box above, the target can move with these same three invariant values while keeping its full intrinsic curvature and positive-curvature bounds.

[Actual three-invariant shape and character derivatives](../scripts/r940_transport_three_new_shared_period_and_area_variations_into_all_actual_harmonic_characters_of_the_corrected_local_torus_world.py), blob `9064965721028eefcdfa508c76bac2f867501317`, trigger `efe5d6a9c6ed9fcec421f4423aaee54cae68a6b1`, run `48190119776`, job `147915433628`, artifact `16232066811`, 234754 bytes, SHA-256 `55f1d53fe6d111d317e7711d2b89dd82cc93717731fe7084cc508162f69c70ca`.

## Nonlinear test on 112 physical times and 5705 material sites

The complete returned field was evaluated on 112 actual times, three registered material sets totaling 5705 sites, and 7672 geometry sites. On this enlarged set the parent target error is $0.42037243$. All four nonzero trials failed simultaneous acceptance.

| Fraction of the physical direction | Full sampled metric error | Sampled focal ratio | Sampled signed-ball ratio |
|---:|---:|---:|---:|
| 0 | 0.42037243 | 0.99937334 | 0.99845887 |
| 1/32 | 0.42048302 | 0.99861524 | 0.99848383 |
| 1/8 | 0.42087419 | 1.00042528 | 0.99947871 |
| 3/8 | 0.42223227 | 1.00743535 | 1.00646203 |
| 1 | 0.42647530 | 1.02929754 | 1.02766836 |

The $1/32$ physical trial still admits a directed entire initial diameter bound of $2.636239172$, unmarked motion above $0.09572503$, and both marked bounds above $0.30254476D_0$ and $0.46559040D_0$. The proposed threshold in the table used diameter $2.635743482$. Increasing that *test budget* to $2.63623918$ to cover the rigorous diameter upper multiplies the two finite ratios by less than $1.00018807$, leaving them below $0.998804$ and $0.998673$. This separate radius is covered by the intrinsic target's open parameter box. A whole-time global reach certificate still requires the continuous surface and every pair of true feet.

For 112 phases the explicit positive-measure upper was $0.00105991045$ at the parent and $0.00084955865$ at $1/32$. The inherited fixed mixture on the old 93 phases gave $0.00105826637$ and $0.00105831734$. These are feasible upper witnesses; their values alone do not establish an ordering of the two optimal physical discrepancies. The enlarged-grid failure locates missing times and material sites in the metric direction. The original actual fields, including every forward coefficient frame and its endpoint returns, were saved for that repair.

[Nonlinear physical trial with the intrinsic target](../scripts/r940_evaluate_the_same_actual_nonlinear_torus_world_steps_with_a_complete_intrinsically_verified_positive_curvature_budget_and_target_chart.py), original blob `dec0df877fd8167556287a72a46a21fbd17a6352`, trigger `a7bc1288472a9d3fa0d59326a73c9b565a804dad`, run `48189743128`, job `147914121827`, artifact `16231707019`, 41312168 bytes, SHA-256 `59024ae8b11d17d2a6c931202fd3ba42f2398ff3af06c8174ebb5bd667b994c1`.

## Repricing the dense geometric tests at the actual initial diameter

The physical $1/32$ proposal has an explicit closed interpolation. At each of the 112 saved times use the saved Cartesian coefficient frames, the actual period-and-area return, and the recorded material coordinates. Between consecutive frames interpolate each saved coefficient by $3s^2-2s^3$. The independent geometric check evaluated 223 times on 11,211 raw material sites and the eleven worst time slices on another 40,337 sites. With the conservative radius $0.26362391719101747$ the largest observed absolute principal-curvature ratio was $1.00084085387$. The most restrictive witnessed signed tangent-ball ratio was $0.99875426$.

On that very same initial body the directed bound is
$$
  2.63372072198 < D_0 < 2.63375314692.
$$
The terminal chord exceeds $2.82865811355$, so the unmarked Hausdorff motion exceeds $0.09745248332$. Applying $D_0/10$ through the new rigorous upper makes the largest *sampled* focal ratio at most $0.99989705$. The continuous-time reach of this new body remains open.

For the diameter certificate, write the additional final Möbius return, apart from its actual positive scale, as $M_b(I+L)M_{-b}$. Estimate the two derivatives of its difference from the identity. In inversion coordinates the $k$th derivative of $q\mapsto q^{-1}$ is a sum of $k!$ permutations of products of $k+1$ factors $q^{-1}$ and the $k$ increments. Apply the quaternion norm to the imaginary-quaternion representation of Euclidean inversion. This proves in particular the implemented upper factors $14|b|/c^3$ and $84|b|^2/c^4$ for the second and third Möbius derivatives when the denominator distance factor is at least $c$. For the unit-period base map, $|F_i|\leq\|F_{ii}\|_\infty/4$ follows by subtracting its mean derivative and integrating circular distance on the period. The resulting pure second-derivative bounds for the entire returned surface are $1186.522$ and $167.581$.

On a square of width $1/n$ the surface lies within $\sum_i\|F_{ii}\|_\infty/(8n^2)$ of the bilinear interpolation of its four corners. Quantize rigorous interval corners at scale $2^{24}$ with Euclidean error at most $2^{-20}$. Every chord of the two interpolants has length at most the largest of the sixteen cross-corner lengths. Starting with all unordered patch pairs on the $64^2$ material grid, prune a pair once this upper bound is smaller than the current witnessed quantized diameter plus $2^{-15}$, including both vertex and interpolation errors. The last $41{,}696$ pairs at resolution $4096$ all closed and only $10{,}710$ different true corners were needed. The terminal witness and all distances used raw positions of the same returned surface.

[True focal and signed-ball witness source](../scripts/r940_find_actual_focal_and_tangent_ball_contact_witnesses_on_the_complete_explicit_time_interpolated_torus_after_the_intrinsic_target_world_step.py) — run `48191951147`, job `147921812852`, artifact `16230643836`, 25,551 bytes, SHA-256 `680ef77a09bf33ff4f3f196561601bf2d1fa99d76f003e6761a38968e37d21f5`. [Adaptive full diameter source](../scripts/r940_certify_the_actual_new_torus_endpoint_diameter_by_adaptive_pairs_of_bilinear_material_patches_and_a_cancellation_bound_for_its_affine_return.py) — blob `10e51d489a9907767cd98696beb89b8bbaa10b4d`, trigger `d448da4945865a8a0441188232ad5b1896606c99`, run `48193268084`, job `147926314240`, artifact `16232184862`, 709 bytes, SHA-256 `f13709056b0d20dbad2bbba6bd87f4cf90212cf25370f9f42b74d675b1aec794`.

## Returning the held metric rows to the physical optimization

At all 112 physical times the complete forward gauge recovers the observed spectrum to $8.93\cdot10^{-14}$. Across the held 5705-site material grids, 10,080 active time/material rows were added, with 189 independent Cartesian control derivatives and three common invariant derivatives per symmetric tensor. The complete three-coordinate return had minimum singular value above $0.99999999999998$. With these samples, 17 independent physical time factors and the three common invariants gave linear metric error $0.41766428$ from $0.42037243$. A separate minimax of the positive harmonic measure found measured linear upper $0.00103136345$ while keeping the held linear metric upper at $0.42021644$. The two resulting physical directions differ. Both require separate nonlinear world and geometry evaluations.

[Held spectral row source](../scripts/r940_restore_every_held_torus_time_in_the_full_forward_atlas_and_add_the_missing_material_spectrum_rows_to_the_true_world_and_shared_period_equations.py) — run `48191817152`, job `147921348971`, artifact `16231717886`, SHA-256 `eba41b5e3009956143a59f4ed87eb2f3f345aa9fb0e0a7a726e05d4858afbcfc`. The physical/invariant minimax used run `48192329861`, job `147923099605`, artifact `16230663977`, SHA-256 `d980f711d258c8a4e06e217dffcc5ca094222915c79cbe0f049b72e651602380`. The direct wave minimax used run `48192320726`, job `147923066800`, artifact `16233540073`, SHA-256 `175f4df435b5ea80d96ba9a9ee5db7eb413771803a13d8c7eee14722625f48b6`.

## One simultaneous nonlinear physical and intrinsic step

Run `48193316644` took the first of the two held-row directions above on the actual physical torus. On the same 112 times and 5705 material sites, $h=1/32$ decreased the generalized-eigenvalue error for a single globally defined analytic metric from $0.42037242856$ to $0.42028778056$. The physical focal and signed-ball tests on 7672 sites gave $0.99938667$ and $0.99849047$. The true whole initial diameter is less than $2.635882947$, inside the selected budget $2.636031780$. In this same proposed world the two directed marked-motion bounds exceed $0.30266042$ and $0.46572809$ times that budget, and the unmarked motion exceeds $0.09592211$ in absolute length. All physical times used their own nonlinear period/area return.

The terminal forty-mode value went from $0.00144221639$ to $0.00144173523$. The 112-time explicit positive-measure upper went from $0.00105991045$ to $0.00105951332$. The inherited fixed 93-time mixture instead changed from $0.001058266368$ to $0.001058266786$. These are measurements of different feasible centers and time sets. The generalized-eigenvalue and geometry decisions in this paragraph refer to the same $h=1/32$ world. They do not certify its continuous reach.

The full step attained metric error $0.41766868$ but violated both finite geometry tests ($1.00126262$ and $1.00094567$). On the second, wave-priority direction, the $1/32$ step attained $0.42009579$ and reduced the terminal forty-mode value to $0.00143699081$, but slightly increased three individually tracked endpoint obstructions. The $1/8$ and larger wave-priority steps also violated sampled geometry. The physical worlds and transfer certificates for all four fractions of both directions are retained in their original artifacts.

The additional 95 physical times and the dense raw-foot neighborhoods supplied 6152 focal rows and 10,047 ordered signed-ball rows. Recomposition in the raw chart reproduced all six physical jets to $5.07\cdot10^{-15}$ relative and the independently differentiated geometry load to $1.46\cdot10^{-11}$. With the original loose diameter parameter the enlarged parent sample contains a focal ratio of $1.00045034$. An initial diameter upper and a true violating point at the required smaller radius would be needed to exclude that parent by curvature.

With the new rows, 119 time-local Cartesian directions and 120 independent common density coefficients reduced the linear spectral bound from $0.42037243$ to $0.40421214$, while the measured positive-wave envelope was at most $0.98322615$ times its first value. The new density coefficients change the intrinsic curvature and its normalized area measure. Their nonlinear validation therefore includes the actual cutoff radius, the full curvature, and the sign-tested positive-curvature mass for each proposed target.

| Input | Run / job | Artifact | SHA-256 |
|---|---|---:|---|
| Physical direction with the three common invariant controls | `48193316644` / `147926488776` | `16232851337` | `13c0675ce31549507559086ad1bc1fa1e6f1e6acb7736ac40c3bc4f58b3c7b5a` |
| Physically distinct wave-priority direction | `48193600917` / `147927473685` | `16232866717` | `9d8a9c83990db05ddea5ae8dbaf656e3355570049a543de47074f64ec65124b4` |
| 16,199 additional curvature/ball covectors | `48193963269` / `147928741210` | `16233716463` | `046b190e17b15a32b046f9e7536edc54814d48f2c036989a8f70e41e8a510ae6` |
| Full density and 119 world controls | `48194611750` / `147930994814` | `16233881199` | `b3d3bf53a0e2b997612b5179f02f5f5259416d339c05106bd32890939a8908bf` |

The first geometry-bank attempt `48193552674` stopped before measuring a single row because its NumPy version had removed `row_stack`. The successful replacement used the same array stack via `vstack`. [Actual missing contacts](../scripts/r940_recover_the_missing_physical_focal_and_signed_chord_derivatives_in_the_true_two_jet_of_every_held_torus_time.py) · [Coupled physical and density controls](../scripts/r940_co_design_the_whole_common_conformal_density_with_true_time_local_world_directions_at_every_recovered_curvature_and_metric_contact.py).

### Independent geometry of the accepted one-thirty-second world

A second forward evaluation used 223 times on 11,211 material sites, plus eleven finer times on 40,337 sites. Its strongest measured focal ratio was $1.00042275$ at the provisional radius $0.263603177987$. The actual initial diameter of this same body lies in $[2.6341193823183,2.6341518072451]$. At the upper endpoint divided by ten, the measured focal ratio is $0.99970927$ or less. The strongest directed-ball sample at the provisional radius was $0.99857577$ or less. The endpoint support chord exceeds $2.82880302584$, giving unmarked displacement greater than $0.09732560929$. All 32,848 remaining patch pairs were decided at resolution 4096. The registered motion and metric comparisons above use the very same world. Its continuous focal and two-foot bounds remain open.

[Independent time and material refinement](../scripts/r940_evaluate_the_full_explicit_torus_family_from_the_specific_released_physical_control_set_and_its_actual_returned_frames.py), run `48196902240`, job `147938946984`, artifact `16233203056`, SHA-256 `583261115ea40b27ca7885f9333c96465ca87c22108bb374d42f619d7838ca1f`. [Directed diameter](../scripts/r940_price_the_actual_diameter_of_the_selected_density_and_period_released_torus_field_using_its_own_spline_direction.py), run `48197379634`, job `147940590604`, artifact `16234816243`, 764 bytes, SHA-256 `928ca9915709144a28fbedfb4b4e603c64518419ba30894ef8b742f871317027`.

## Direct two-endpoint and refined geometry tests for the joint density and physical direction

Each row evaluates the same closed physical body against its own new analytic target. The finite tensor comparisons used 112 times and 5705 material sites. All four targets passed the directed whole-torus curvature test at their proposed radii and the positive-curvature mass exceeded $21.1663$. For each actual body separately, the global initial diameter was bounded by adaptive paired material patches. Both terminal rigid components used the 17 true material labels, the same inverse charts and directed quaternion tests as the original endpoint proof, now applied to the changed world positions. The unmarked lower bound uses a terminal world chord and that row's entire initial diameter upper bound.

| Step | Registered tensor error | Directed initial diameter interval | Directed motion lower bounds divided by the diameter upper bound | Absolute unmarked lower bound |
|---:|---:|---:|---:|---:|
| 1/32 | .41986715 | [2.63386001, 2.63389244] | .30329161, .46650784 | .09746880 |
| 1/8 | .41835233 | [2.63387159, 2.63390402] | .30334703, .46663844 | .09767873 |
| 3/8 | .41432046 | [2.63483209, 2.63486453] | .30338834, .46682212 | .09777546 |
| 1 | .40548332 | [2.63731733, 2.63736097] | .30348440, .46726483 | .09798068 |

For the three-eighths body, all 401,984 final diameter boxes were removed at resolution 8192. Its directed radius $0.263486452117897$ covers one tenth of the true initial diameter. The independent physical check used 223 times on 11,211 sites and ten additional grids of 40,337 sites at the most demanding times. The maximum observed curvature times that radius was $0.999506233$, and the maximum retained signed-ball ratio was $0.998497643$. The 112-time positive harmonic-measure upper for this same change was $0.00100925620$, down from $0.00105991045$. The corresponding inherited 93-time mixture upper went from $0.00105826637$ to $0.00105168554$. The three individually measured endpoint amplitudes did not all decrease. The full step exceeded two sampled physical geometry thresholds and its actual diameter lower exceeded the proposed cap. The three-eighths finite curvature and far-contact tests are not a continuum reach certificate. The finite tensor defect is still far above the completion requirement.

[Nonlinear intrinsic and physical evaluation](../scripts/r940_validate_the_same_changed_torus_and_its_full_variable_harmonic_density_with_directed_normalization_curvature_and_gauss_image_mass.py), run `48196729236`, job `147938348575`, artifact `16233019335`, SHA-256 `f7daa695ea4e37c991d82e81ffdabdad3d1f324e687bcce13e8249f5d43b4162`. [Complete endpoint and independent geometry evaluation](../scripts/r940_certify_the_actual_registered_motion_and_diameter_of_all_four_joint_density_and_world_steps_and_reprice_the_strongest_retained_torus.py), run `48199115273`, job `147946527813`, artifact `16235967721`, SHA-256 `5d25d90423047539dff13fa897be498c96c67f57dc227ac73ea3b69f7692e7c7`.

## Eight physical steps in the comparison coordinates of the accepted torus

The $3/8$ body was evaluated in its own comparison coordinates, with the actual periodic material shear and all derivatives of the inverse chart. On 121 times and 2,963 common labels, including 17 motion marks and 79 recovered contact or focal sites, its maximum relative three-Gram error was $0.41433517067$. The largest inverse residual was $7.92\,10^{-12}$. The original 1,710-variable trial on the B93 field returned no feasible proposal before its linear solve expired. It supplied no deformation.

The new field has eight independently movable time controls. Each uses 18 spatial world directions from the measured physical metric and contact covectors. Its initial-world displacement is identically zero. Projecting the last control into the nullspace of the 17 terminal value rows gave a measured maximum anchor error of zero. The first step holds the actual comparison density fixed. Later steps also vary its Fourier coefficients. Each trial recomputed the two principal metric ratios, both principal curvatures, signed normal-ball contacts, both measured harmonic periods and total area. The accepted step fractions were $1/16,1/8,1/16,1/8,1/8,1/8,1/8,1/8$. On this common grid the final relative metric error was $0.40538087920$, the focal ratio $0.99887688$ and the signed-ball ratio $0.99761490$. The largest measured period or log-area change from the baseline was $1.59\,10^{-5}$. The coefficient norm gave a global displacement bound below $0.013381$, and the largest displacement measured on the grid was $0.005632$. The initial diameter is the one already proved above because the initial world is fixed. The eight-step family still requires independent contact tests and a continuum tube certificate.

[Comparison-chart material jets](../scripts/r940_reconstruct_the_accepted_three_eighths_world_and_its_true_six_jets_in_its_own_complete_positive_common_torus_target_coordinates.py), run `48200854650`, job `147952509804`, artifact `16235886769`, SHA-256 `bb3055b883716bfc2b9006d6bcd0c3715bb034741ba0fcea80cd1b436c1f3ade`. [Independent physical and common-density steps](../scripts/r940_reduce_the_actual_cartesian_torus_tangent_space_on_the_returned_three_eighths_world_with_all_recovered_contact_labels_and_its_genuine_common_coordinates.py), run `48201663382`, job `147955261605`, artifact `16237480983`, SHA-256 `9374b3fe5c36f7204a59df4aee8ad6d0d1e7cdbcb3cc87e2e8aac49b2c55b67f`.

## Independent eight-step thickness, material witnesses and positive material clocks

The 17 terminal anchors of the eight-step physical spline were evaluated from their original material coordinates through all 19 trigonometric chart layers at 176-bit interval precision. In the periodic quintic B-spline formula each positive-part fifth power was evaluated by sign and repeated multiplication. The largest upper bound on an anchor's actual displacement was $5.47\times10^{-18}$. The initial world was unchanged. A convex-hull bound below $0.0133804$ for the full added physical displacement therefore preserves $\delta_E>0.08439506$, and the two signed registered witnesses exceed $0.3033883428D_0$ and $0.4668221212D_0$. The new analytic target satisfied $r^2|K|<0.99829055$ on the whole torus, with $\int K_+\,dA>21.09738$.

Independent evaluation used 228 times and 8,462 sites, followed by 34,160 sites at ten selected times. The measured spectrum rose to $0.40685422$ and the maximum signed normal-ball ratio was $0.99831669$. The terminal point $z=(0.3677398843930636,0.4904517766497462)$ attained a measured focal ratio $1.00002746384$ at the actual initial-diameter upper bound divided by ten. This misses the eight-step working threshold despite the archived coarse ratio $0.99887688$. The original two attempts at the anchor test returned an indeterminate zero-containing fifth-power enclosure before the independent geometry sweep had begun. The accepted anchor and geometry data both come from the completed third run.

An independent material clock fit on these same physical images identified the first and last clock control. Thus the two endpoint maps agree on the whole torus, and every original signed motion witness can be transported by their shared diffeomorphism. The bound $\sup\|D(\Psi_t-I)\|<0.096841$ follows by taking exact maxima of dyadic differences of adjacent periodic spline controls and using positivity of their basis and the time weights. All clocks are global orientation-preserving diffeomorphisms with smallest singular value above $0.903159$. Evaluating the full target tensor through these clocks gave a working spectral error $0.40470914$. Both the embedded images and the terminal focal test above are unchanged by this reparametrization.

[Directed anchors and independent geometry](../scripts/r940_certify_the_actual_endpoints_and_price_independent_true_contact_feet_after_eight_full_torus_world_and_common_metric_steps.py), run `48203622118`, job `147961905662`, artifact `16236418641`, SHA-256 `078e5e014968b1dfdaadfc2204b479629700a5b874ba8041e62e24a83f2eff14`. [Globally positive clocks with equal endpoint maps](../scripts/r940_fit_positive_all_time_material_clocks_with_identical_ends_on_the_new_eight_step_physical_torus_at_its_actual_common_curved_metric.py), run `48203867185`, job `147962734325`, artifact `16236493655`, SHA-256 `dea7a07fe916180414b59320e61f3c367c063783ce7db021256779a4cbcc584d`.
