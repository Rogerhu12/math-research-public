# Global reach throughout the marked-period search and independent high-order period tests

**Material registration.** The reported two-mark lower bound uses the explicitly chosen material map. The [spatial symmetry and material phase theorem](R940-the-spatial-involutions-of-the-rolling-torus-lock-both-material-phases-in-any-exact-continuous-common-metric.md) shows that the moving meridional phase used for this witness is incompatible with a continuous exact common metric on these symmetric surfaces. The diameter, reach and conformal-class statements retain their original hypotheses. The displacement in the symmetry-compatible registration is a separate physical measurement.


The unwarped rolling torus has a uniform spatial reach greater than 0.9940391366 throughout its enlarged radius search. With the specified initial member its initial diameter is below 9.933470010, so the reach exceeds one tenth of the initial diameter by more than 0.0006921356. The second solve found a marked-period sign change in each of five independently evaluated phase slices. Those computations have a remaining quadrature error bound to discharge before they give exact conformal periods.

## Physical region

Use the actual straight inserts, smooth turning-angle transitions and lateral ripple in the two constituent source files linked below. The raw rolling radius is 1.003. The bend radius is $2.106\le B\le2.151$, the curved side has parameter length $0.34\le s\le0.53$, and the shear angle satisfies $0\le\beta\le0.048$. The two inserted flat cylinders have physical circumference $L$ and width 0.03 after the scaling $L/P_\beta$. The initial member has $B=2.148$, $s=0.36$ and $\beta=0$. At $\beta=0.048$ the two hard opposite core points give an image diameter greater than 10.0099567935 throughout the radius and side window. The general two-mark bound in the preceding cylinder construction gives a half change of their material chord above 3.0842. All three estimates concern one physical family.

For the short-chord part of the reach certificate, project each perturbed spine point to its corresponding point on the smooth convex planar spine before the side ripple. The positional error is at most $e=3\cdot10^{-5}$. For a chord $d\le2.6$, its old length is at most $d+2e$. The convex spine has reach at least $B$, and the arc length between these points is at most $2B\arcsin((d+2e)/(2B))$. Restoring the ripple length gives an arc shorter than 2.80227 and hence shorter than $\pi B/2$. On this arc the absolute curvature is at most $1/B$. Writing $l$ for its length, $v$ for the chord and $N$ for either endpoint normal gives

$$
 |v|^2\ge 2B^2(1-\cos(l/B)),\qquad |v\cdot N|\le B(1-\cos(l/B)).
$$

The first inequality follows by integrating the tangent scalar product on the arc twice. The second follows by integrating its component on the initial normal. For $d\ge2.6$ compare the original chord and normal with their perturbed values. The original normal contributes at most $(d+2e)^2/(2B)$, its change is at most $4\pi e/0.34$, and the endpoint position errors contribute at most $2e$. Together these inequalities give spine reach greater than 2.1020485014. Subtract the horizontal core half-width $X-1.003$, then apply the shear factor $\cos^2\beta$. The resulting exterior reach of the core exceeds 1.9970391366. The rolling surface has inward reach at least 1.003 and outward reach at least the core exterior reach minus 1.003. Finally $L/P_\beta\ge1$. The script bounds these operations with directed Arb arithmetic.

## Nine physical roots and the remaining density discrepancy

At the nine phases $t=j/8$, solve first for the side on the common area and flat-cylinder fiber, then change $B$ to match the initial discrete period. The two physical parameters at the first, middle and last solve were respectively $(2.148,0.36)$, $(2.1362826962,0.3975282631)$ and $(2.1073937363,0.4904732148)$. The fixed discrete resistance was 0.6071960669823507. Each solution retained its physical field and the marked harmonic coordinates. The smallest sampled Jacobian at the last state was 0.1235061.

For the final pair the independent true spatial layouts gave a material chord half-change of 3.10930639. The measured relative Gram eigenvalues ranged from 0.06067650 to 18.87615593. The magnitudes of the normalized density coefficients for mode $(1,-1)$ differed by 0.0095640972, compared with a nominal one-ppm necessary allowance of 0.000007351 on these computed charts. The measured disagreement survives any translation of the two chosen harmonic charts. Certification at one ppm would also require enclosures for the exact charts and the density quadrature.

## Independent physical Dirichlet trials

Periodic tensor Gauss–Lobatto trial spaces of degrees four and seven give upper bounds on the two normalized harmonic energies when the conductivity integrals are enclosed. Reflection gives rectangular periods, and their product is one. This provides both a lower and an upper resistance test on each physical input. The degree-seven solves at the two radius faces gave the following intervals for the difference from the initial resistance. The figures are numerical brackets obtained from physical-coordinate integration.

| Phase | Radius 2.106 | Radius 2.151 |
|---|---:|---:|
| 0 | [−0.000153373, −0.000153370] | [0.000009146, 0.000009150] |
| 0.25 | [−0.000144966, −0.000144963] | [0.000017402, 0.000017406] |
| 0.50 | [−0.000119739, −0.000119736] | [0.000042176, 0.000042180] |
| 0.75 | [−0.000077679, −0.000077676] | [0.000083479, 0.000083483] |
| 1 | [−0.000018764, −0.000018761] | [0.000141333, 0.000141337] |

The degree-seven energy gaps were between $8.17\cdot10^{-10}$ and $1.35\cdot10^{-9}$. Increasing the Gauss order from 20 to 23 changed individual integrals by less than $2.3\cdot10^{-14}$. At the original terminal degree-one radius the independent resistance discrepancy was between $-1.2998\cdot10^{-5}$ and $-1.2995\cdot10^{-5}$. To certify the full continuous path, one still needs directed quadrature and phase coverage. An exact period match would leave the spatial density as a separate required equality.

## Reproduction

The nine-root driver is blob `8d386fb741a483387c876a8eafcc68a35e9cb0fe`, trigger `0e3c4bd5c169628a95a5d32f390668bdcf735273`, run 47912859271, job 146954735437. Artifact 16100452840 has 13187433 bytes and SHA-256 `f38a9ee5e7ebef2159f0cfaade105e312254c9a279bd9ae1c080cfe144560bd2`. [Physical parameter solver](../scripts/r940_match_both_actual_flat_cylinder_dimensions_and_total_area_before_solving_the_period_by_changing_the_curved_spine.py)

The reach and independent Dirichlet driver is blob `e9680bb07f9b9a45a1d8bfae528de218477e2e31`, trigger `2eaf697e8d1b2afb743dab968dea96fa040bdc55`, run 47913959094, job 146958649610. Artifact 16100094170 has 4968955 bytes and SHA-256 `344dd53d0bbdc11d00ce33b65dc417ec68194d859466dd83c0263f93f10e565a`. Its retained endpoint harmonic trial fields permit independent integration without solving either PDE again. [Directed geometry and high-order trials](../scripts/r940_enclose_the_period_by_both_high_order_physical_dirichlet_trials_on_the_fixed_cylinder_and_area_constraint.py)
