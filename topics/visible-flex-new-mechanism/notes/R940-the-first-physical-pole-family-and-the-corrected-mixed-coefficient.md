# The first physical pole family and the corrected mixed coefficient

**Numerical evidence and implementation correction.** The full common tensor is allowed to change at the pole as in [the compatible-pole construction](../results/R940-a-regular-common-tensor-correction-and-an-exact-polar-determinant-remove-the-fixed-pole-obstruction.md). Run 48721737757 optimized the complete four-control physical family and all common tensor components after this change.

## The actual prototype

The final independent 17-time sample has maximum full relative metric spectrum 0.03536507286933045. The maximum sampled focal quantity is 1.039173435182739. The initial sampled radius is 1.4879595114630413 and the largest later sampled radius is 1.5453915722920284. These are evaluations of the actual physical fields and tensor stored by the run. The focal value exceeds the intended tube threshold, and no whole-time metric or reach certificate follows.

This prototype used the wrong factor in converting the mixed pole parameter to the physical Cartesian Hessian. If its stored mixed coefficient is $s$, the physical mixed Hessian entry is $s/2$. The prototype formula supplied $q\sin(2\theta)$ to that coefficient, where it needed $2q\sin(2\theta)$. Consequently the algebraically intended determinant $-0.2$ was not the actual pole determinant.

The true pole determinants at times zero and one are approximately -0.0921064562244776 and -0.07868088581909077, respectively. The prototype's numerical full-metric and focal evaluations still refer to its actual positions. The claim that its pole Gaussian curvature was fixed at $-0.2$ is withdrawn for this run.

## Direct physical correction and audit

The corrected implementation supplies the coefficient $2q\sin(2\theta)$, including its exact derivatives. Run 48722842270 directly evaluated the Cartesian second jets at three polar directions and 17 times. Its maximum Hessian-entry discrepancy was below $2.8\cdot10^{-16}$ and its determinant discrepancy below $3.1\cdot10^{-16}$.

The accepted prototype is decoded using the factor it actually used. Its actual Hessian is then projected to determinant $-0.2$, retaining its eigendirections and eigenvalue ratio. All saved interior coefficients and common tensor coefficients are kept. The projection changes the trial physical cap and requires all geometric and metric checks again.

## Reproducible saved fields and continuation

Run 48721737757 produced artifact 16495910041 with archive SHA-256

`5f2d4b827aa2054a19a81e106c341ba887205f151dfe87126f00ba6d85d71cc8`.

Its accepted final file `compatible-pole-1.npz` has SHA-256

`cc547fe38f6fbb90e3fd4f0044980918b042f3e3170c563fddf58ad32b4ecdee`.

The corrected continuation is run 48733662237. It uses the [same published source](../scripts/r940_release_the_impossible_common_pole_jet_and_solve_an_exactly_compatible_cubic_physical_family.py) and [updated parameters](../computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json), whose immutable versions are fixed by the run's head. The earlier start 48733181273 failed while generating the residual function, before a new physical optimization step. Its indentation was corrected at the source before the continuation ran.

The normalizing diameter is constrained at time zero. The exact positive comparison tensor, all-time focal constraints and physical contact checks are retained. Auxiliary star-shapedness and sample-area penalties have been removed from this continuation because they are not completion requirements. Its current task is to reduce the actual three-component metric error while satisfying the true geometric inequalities.

## Actual determinant-preserving continuation

Run 48733662237 completed the two stages with the corrected Cartesian coefficient. The physical pole Hessian and its determinant were tested on the interpolated control family before the first step and after each stage. At the two saved stages the maximum discrepancy for either test is below $2.78\cdot10^{-16}$. The construction itself imposes the determinant algebraically for every real clock.

The independent 17-time results are

| Stage | Maximum full metric spectrum | Maximum focal quantity | Initial enclosing radius | Minimum sampled common determinant |
| --- | --- | --- | --- | --- |
| 0 | 0.04082177400632967 | 1.0650800319307456 | 1.4926003282818066 | 0.7328894516153753 |
| 1 | 0.041675142318854684 | 1.0942918891247486 | 1.497954252686861 | 0.7578007231603473 |

The last maximum spectrum is attained on the sampled initial surface at $u=0.286099$, angular coordinate $0.0302734375$. Its worst sampled focal point is also initial, at $u=0.95989$, angular coordinate $0.748046875$. The initial radius exceeds the chosen bound of 1.49. The weighted least-squares cost decreased in the second stage while its independent maxima worsened. These fields therefore remain outside the required geometric and metric bounds.

Artifact 16499442952 has archive SHA-256

`440ea14aad727794dccc5f839045858e2334432ab12856a1c80f981694dad73a`.

| File | SHA-256 |
| --- | --- |
| `compatible-pole-0.npz` | `a3b8dbb8f2758e6ea558bb395c65afd9616139b7814ab11b95a8df086636786b` |
| `compatible-pole-1.npz` | `f1804e25b6ff3da0c4e648fb49b5f71a99708a2c22074f0a4bdb487ad7e5c519` |

The [executed parameters](https://github.com/Rogerhu12/math-research-public/blob/bfe7bc7c15831928b12ea25004206f9f1c7bab34/topics/visible-flex-new-mechanism/computations/20261211-adjusted-common-pole-curvature-with-an-exact-physical-determinant.json) bind this continuation. The existing tensor basis has only four nonconstant angular frequencies for each of its three components. The next physical continuation preserves the actual last coefficients, embeds their common tensor in a strictly larger space and applies higher weights to the initial geometric constraints. The shared cubic implementation also reconstructs its symmetric matrix from the assembled lower triangle. This matters for physical control blocks, whose upper triangles were not originally accumulated.
