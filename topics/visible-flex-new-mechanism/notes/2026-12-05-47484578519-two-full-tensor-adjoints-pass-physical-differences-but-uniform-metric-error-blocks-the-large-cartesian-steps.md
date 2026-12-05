# Whole-sphere tensor adjoints agree with physical finite differences, but the uniform metric blocks the full descent steps

**Numerical result on one actual moving sphere.** The two whole-cylinder adjoints for the complete relative tensor agree with two new centered Cartesian differences to relative errors \(7.91\,10^{-9}\) and \(2.01\,10^{-9}\). The resulting physical directions pass the dense saved-point bending matrices and the complete sampled two-sided-ball checks even at full amplitude. Their full amplitudes, however, increase the largest metric error. Only two small amplitudes are accepted. The selected physical world still misses one common metric by about order one. This is a derivative and finite-geometry result, not completion of the flex.

The starting world, nine coordinate fields and original Galerkin operators were restored from [47482528878](2026-12-05-47482528878-the-two-pole-charts-are-globally-invertible-through-time-but-the-scalar-sphere-metric-misses-the-moving-worlds.md). The final registered-chart elliptic residual is measured on that actual final physical world before deciding whether to reuse a true solution or solve its previously uncompleted final equation. Every newly solved coordinate field is saved before nonlinear evaluation. The fixed scalar reference is exactly the archived one; this computation does not use the later, separately selected general tensor from 47484035094.

## Full-tensor derivative and true spatial directions

The [two-adjoint formula](../results/R939-two-exact-cylinder-adjoints-give-the-whole-spherical-scale-mismatch-a-cartesian-shape-gradient.md) uses the full relative \(2\times2\) Gram tensor. Its loads include the whole core and both infinite harmonic tails. On each end \(q=\exp(-\text{distance})\) changes the infinite interval to \(0<q<1\); 32-point Gauss quadrature in \(q\), including its \(1/q\) Jacobian, and 33 angular points enter the objective and the adjoints. No finite cylinder cut replaces these tails. These are quadrature values, not directed quadrature enclosures.

The physical space consists of six compact cubic radial splines, seven real angular functions through harmonic three, three time polynomials and three fixed Cartesian axes: 378 coefficients. Their value and first two radial derivatives vanish at both cap interfaces. They preserve the actual polar caps and define true \(C^2\) Cartesian changes without differentiating a merely \(C^1\) normal. [Physical basis and actual six-jet geometry](../scripts/r939_make_compact_c2_cartesian_sphere_changes_and_read_their_true_second_jets.py).

For the first resulting constrained direction, the exact discrete adjoint slope is \(-0.029392413405598332\).

| New centered physical amplitude | Measured difference quotient | Relative slope error |
|---|---:|---:|
| \(10^{-3}\) | -0.02939241363816847 | 7.9125906305e-9 |
| \(5\,10^{-4}\) | -0.029392413464668365 | 2.0097034106e-9 |

Each difference changes the real Cartesian first and second derivatives and solves the new physical coordinate equation. It does not hold the map fixed. The common reference remains fixed, while its evaluation at the moved coordinate is differentiated. All four finite-difference worlds and their forward fields are retained.

A physical mass, gradient and covariant-Hessian Gram defines the Riesz quadratic. Its constrained masters use [checked whitening](../scripts/r939_solve_the_actual_shape_quadratic_by_whitening_and_checked_nonnegative_projection.py). Negative eigenvectors of the [fixed four-by-four actual bending blocks](../results/R939-a-fixed-four-by-four-spinor-block-gives-dense-spatial-bending-cuts-without-auxiliary-unknowns.md) add affine cuts, scanning every saved core point at each of the nine times. The actual finite trial is subsequently checked again. A negative value of this stronger sufficient matrix alone would not exclude the true curvature bound.

## Finite changes and the remaining uniform error

The three independently recomputed physical directions have full-objective slopes
\(-.0293924134,-.0291268473,-.0289948501\). There are 23 distinct finite amplitudes: seven on the first direction and eight on each subsequent direction. Every one reaches the actual metric evaluation after passing its dense core bending test and the full working-cloud curvature, initial sampled diameter and both ordered-ball tests at radius .736.

| Physical state or trial | Integrated full-tensor objective | Largest working metric error |
|---|---:|---:|
| Restored final world, actual elliptic charts | 0.3141035947 | 0.9214318588 |
| First direction, full amplitude | 0.2921282593 | 1.4293003873 |
| First accepted amplitude \(1/64\) | 0.3136461976 | 0.9211228353 |
| Second direction, full amplitude | 0.2918883984 | 1.4375792271 |
| Second accepted amplitude \(1/128\) | 0.3134191060 | 0.9209611645 |
| Third direction, full amplitude | 0.2917692571 | 1.4417115423 |

The third direction has no accepted amplitude in the registered list. In particular, lowering the integral does not control the largest tensor error. The high-amplitude failures here are caused by that error, not by the sampled geometric tests. The earlier wide-world experiment had a different obstruction and cannot substitute for these measurements.

The two accepted fields each retain their own new two-right-side adjoints. There are 27 such adjoint systems over the nine times and three distinct chosen worlds. The final adjoints belong to the second accepted world, and must not be paired with a different candidate. The 28 complete tensor evaluations include the initial field, four new finite-difference fields and the 23 actual amplitude fields. They each preserve all nine Cartesian and coordinate fields under separate paths.

## Independent complete-field checks

After selecting the physical controls, the same common reference and chart controls were read on two independent complete polar layouts, each with 17 times and both caps.

| Held layout | Largest relative metric error | Largest sampled absolute curvature | Largest ordered-ball residual, both signs | Initial sampled diameter |
|---|---:|---:|---:|---:|
| First | 0.9139911269 | 1.3289477087 | -1.0643084495e-6 | 7.1671177625 |
| Second | 0.9432338156 | 1.3329884418 | -6.3194985535e-7 | 7.1648634559 |

These are new layouts, so their extrema are not a proof of monotone improvement over the preceding run's different layouts. The diameter entries are lower samples; an upper enclosure is still needed for the required diameter-scaled reach and displacement. Both signed normal-ball tests cover every ordered pair on each reported cloud, but do not certify continuous reach. The common material charts changed, so an earlier marked-chord witness is not silently transferred to the new registration.

The final nine exact dyadic coordinate controls have a separate continuous certificate. The same rational cubic time interpolation, radial spline enclosures and directed angular arithmetic give positive determinant on all 7296 boxes, including both complete polar ends. Its lower bound is
\[
 \frac{15634884591823938755948188710840730106}
      {340282366920938463463374607431768211456}
 >.0459467962836.
\]
Thus the selected charts remain globally invertible throughout time. This result concerns the material map, not the global tube of the physical sphere.

## Exact recovery and continuation

[Run 47484578519, job 145563138898](https://github.com/Rogerhu12/math-research-public/actions/runs/47484578519/job/145563138898) completed successfully on attempt one at trigger 8ca7c1b9c63f777311312fd1bbf7718ebeece798. The [entry](../scripts/r939_descend_the_complete_spherical_tensor_with_two_true_adjoints_and_dense_cartesian_bending_cuts.py) is blob 5edb0ca7372c0d65d5262eaab563da0f885f4c5e. Its [configuration](../computations/registered-whole-sphere-full-tensor-adjoints-and-compact-cartesian-steps-20261205.json) has SHA-256 f914539ca2bcde41f50e03f215f2dc573275b7a75fde9168a11177f09652c691 and pins every source blob. The scientific step including import took 70.177630573 seconds.

Artifact **15917459149**, 614215635 bytes, SHA-256 fbaa661f36866d4c20306419fc1bbc3de1588aa6233cdad1115c23d46d67fbab, contains all paid forward, two-adjoint, physical trial and quadratic-master fields. The 1096169-byte summary has SHA-256 13738e87a3e7c99421c524680857f6ea8af4fb171a67f86a33de9fbde6d35680. The original source artifact is 15917207166, whose full archive and summary hashes are pinned in the new configuration.

The selected state is evaluation 19, labelled iteration-01-amplitude-0.0078125. Its nine field files begin with field-019-iteration-01-amplitude-0.0078125-time-. The matching later adjoints begin with adjoint-accepted-01-time-. The final_cartesian_world_and_two_global_charts.npz file contains the selected actual Cartesian coefficients, all nine chart coefficients and shifts, original shape and reference controls, common scalar and exact physical basis definition. All other amplitudes have distinct filenames. No rolling final-world alias overwrites a paid candidate.

The next calculation changes the merit toward the uniform full-tensor error and admits one frozen general tensor with its actual material derivatives. It must restore the selected fields and their operators, avoid repeating these three directions, and independently check the new reference derivative. The present one-part-per-million common metric, continuous physical tube and full completion conditions remain open.
