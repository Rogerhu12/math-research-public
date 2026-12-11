# An actual implicit support correction for two global integrals

The [total mean-curvature identity](../results/R940-total-mean-curvature-is-a-strictly-convex-functional-of-horizontal-support-with-fixed-height.md) identifies a restriction of finite polynomial support paths and supplies an implicit physical correction. The first calculation of that correction has now returned actual coefficients. The complete common-metric solve continues from the subsequent physical boundary-jet calculation.

## Independent physical correction

The [script](../scripts/r940_implicit_area_and_total_mean_curvature_constraints_on_the_actual_horizontal_sphere.py) and [parameters](../computations/20261211-two-global-invariants-on-the-actual-horizontal-support.json) for run 48724218052 reads the actual \`support-potential-1.npz\` from the earlier 757-variable horizontal calculation. It evaluates
$$
 F_1=\operatorname{Area}(\text{upper cap})/(2\pi),\qquad
 F_2=\int_M H_{\rm mean}\,dA/(2\pi)
$$
using the complete physical support functions.

Two zero-angular-frequency radial coefficients, with zero-based indices $48$ and $84$, give a functional derivative determinant of $0.0927222683972$ at the actual initial field. Their two directions are rescaled so the derivative is the identity there. The shared targets used for this independent test are
$$
 A=1.8652175546749845,\qquad
 S=2.848531969563007.
$$
The uncorrected endpoint values were
$$
 \begin{split}
 (F_1,F_2)_{t=0}&=(1.8551410583145045,\ 2.8385237734651687),\\
 (F_1,F_2)_{t=1}&=(1.8752940510354643,\ 2.8585401656608456).
 \end{split}
$$

At all nine tested clocks, the two actual support coefficients were obtained by solving the nonlinear physical integral equations. The largest root residual was below $9\,10^{-16}$. The least singular value of the rescaled root derivative was at least $0.924630343282$. The corrections ranged from approximately $-0.010006$ to $0.009815$.

The main quadrature uses sixteen Gaussian nodes per radial knot interval and sixty-four angular nodes on a quadrant. A separate calculation with twenty-eight radial and ninety-six angular nodes differed in the two integral values by less than $1.34\,10^{-15}$ at the tested clocks. These are numerical cross-checks. A rigorous quadrature remainder and an enclosure of the root branch for every time are still required.

The exact implicit derivative was checked by centered differences at step sizes $10^{-4}$, $3\,10^{-5}$ and $10^{-5}$. The largest relative discrepancies were, respectively,
$$
 1.46857\,10^{-6},\qquad
 1.32212\,10^{-7},\qquad
 1.46446\,10^{-8}.
$$
Their decrease is consistent with the second-order difference formula.

The actual output \`implicit-support-fields.npz\` has SHA-256 \`7bef7fdd6dc37fa12ad3424c5023970f944f0597d5c261cc89ecdf9f2005ec11\`. It contains the original input, the two physical correction directions, the targets, and all nine corrected physical coefficient vectors. It does not claim a new reach or common-metric certificate.

## The completed boundary-jet solve

The [script](../scripts/r940_enforce_the_actual_waist_third_area_jet_and_free_the_scalar_time_coefficients.py) and [parameters](../computations/20261211-exact-waist-third-area-jet-with-three-scalar-time-controls.json) for run 48721842803 used the necessary full angular waist third jet, a scalar basis through frequency $40$, and three scalar time controls. Its final nine-clock check gave normalized Hessian residual $0.359476356662$, norm defect divided by $C^2$ of $0.070158515971$, focal quantity $1.020449322205$, and initial enclosing radius $1.493600286400$. The shared potential value was $1.913385405726$. This remained unsuccessful, and its physical support was still affine in time.

Its complete last output \`waist-potential-1.npz\` has SHA-256 \`3d2333e27fe991740e1c91ae5eeb2ad60c9ac54677a5c1b64626fdcaeb21af62\`. It is the actual input to the new nonlinear physical continuation.

## Complete metric equations with the implicit physical path

The [script](../scripts/r940_continue_the_entire_horizontal_metric_with_two_implicit_global_physical_invariants.py) and [parameters](../computations/20261211-nonlinear-physical-time-with-shared-area-and-total-mean-curvature.json) for run 48724727010 retains all those physical and scalar coefficients, adds the common scalar $S$, and solves both global support equations at each physical time before evaluating the complete Hessian residual. The shared potential value $A$ is also the actual upper-cap area target. It is initialized from the physical endpoint areas, with the earlier value retained as a fallback if needed for the coordinate domain.

The derivative of the physical correction is composed with the full spatial Jacobian. Its added term has rank at most two. The normal equations are accumulated from that low-rank identity without creating a dense Jacobian for all spatial sites. The resulting search has 1,280 variables, and its unknown physical path is nonlinear in time even though its provisional coefficients and scalar controls have simple interpolation formulas.

The shared local profile, all three Hessian components, norm equation, pole and waist jets, focal constraints, normal-height condition and diameter target remain active. The two global scalar equalities are necessary physical conditions. They do not replace the complete common-metric equations or their eventual fixed-input and all-time verification.

## Returned implicit horizontal fields and the next equation system

**Numerical evidence.** Run 48724727010 completed both stages on the actual nonlinear physical branch. The nine-time independent checks give

| Stage | Hessian residual | Norm residual | Focal maximum | Normal-height maximum | Initial radius |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.3442577501 | 0.0724448792 | 1.0186357427 | 0.9937163309 | 1.4915440306 |
| 1 | 0.3532327620 | 0.0758435000 | 1.0028518791 | 0.9913757958 | 1.4928104654 |

The final shared values are $A=1.8677479089906235$ and $S=2.8503672848007904$. The smallest tested singular value of the implicit root derivative is 0.8105724022943543. Independent global quadrature differs by at most $2.67\cdot10^{-15}$ on these support fields. This numerical agreement concerns the integrals. The local metric equations and the chosen geometric targets remain unmet.

The output archive is artifact 16493734021 with SHA-256
`0a302e7a18f1e9afd55fe2b5d5a89bb576843eccb01799bab7e8f5b7f8cf9dbe`.
The two `implicit-metric-j.npz` hashes are

- `1a845809a24cb47ced5cf39f6aeb9d537cc4465d9dd55ac47dd9ec1d76d8d5a2`
- `a7b82fa67cacdc9c1603ddee0bb28d893f69dcc7ea5425790a611e87b232f6d5`

The final field has improved curvature feasibility and is retained as the physical input to the [Gauss and norm solve](../scripts/r940_solve_gauss_and_norm_on_the_actual_nonlinear_horizontal_sphere.py), with [its parameters](../computations/20261211-two-scalar-metric-equations-on-the-actual-horizontal-implicit-sphere.json). This changes the fitted equations using [the exact geodesic-waist theorem](../results/R940-the-common-cap-metric-follows-from-the-area-potential-norm-and-gaussian-curvature.md). The actual support fields, implicit global correction, common profile and all geometric constraints are retained.

The derivative of the target Gaussian curvature includes both the fixed waist curvature and the fixed positive pole curvature through the full derivative of the shared profile with respect to $A$. Finite residuals will be checked through a [regular material chart and its complete Gram tensor](../results/R940-a-fixed-regular-polar-material-correction-and-its-exact-relative-gram-tensor.md).
