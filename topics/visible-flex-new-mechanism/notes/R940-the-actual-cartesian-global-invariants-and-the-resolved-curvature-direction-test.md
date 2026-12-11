# The actual Cartesian cap with two global geometric corrections

**Numerical evidence.** Start from the final regular-pole potential field of run 48720641905. Its stored array has SHA-256 `c7a1147cdc3f5b86ba717dd6a1ae536da42978edeac0804aca954cdea0bd5ff6`. The full Cartesian coefficients are retained. The [new integral implementation](../scripts/r940_exact_cartesian_area_and_total_mean_curvature_with_two_physical_corrections.py) uses [the actual input parameters](../computations/20261211-actual-cartesian-global-integrals-and-blockwise-derivative-audit.json). Its local algebra is proved in [the two-jet integral formulas](../results/R940-exact-cartesian-two-jet-derivatives-of-area-and-total-mean-curvature.md).

## The local derivative discrepancy

Run 48727237073 completed a blockwise derivative test at both endpoint shapes before the subsequent two-coefficient global root failed. Six central-difference step sizes were tested from $10^{-5}$ through $10^{-9}$. At $10^{-6}$ the two Hessian-equation blocks have relative discrepancies $2.27897\cdot10^{-11}$ and $2.22471\cdot10^{-11}$. Their norm blocks are below $5.7\cdot10^{-10}$.

At larger steps the discrepancy is concentrated in the curvature penalties. For example at time 0 the $10^{-5}$ perturbation gives a nonzero central difference 5746.94 in a curvature row whose analytic derivative is zero. Smaller perturbations leave that transition. At step $5\cdot10^{-9}$ the complete-vector discrepancies are $3.69511\cdot10^{-9}$ and $2.18493\cdot10^{-9}$ at the two endpoints. At time 1 step $3\cdot10^{-8}$ already gives $1.03624\cdot10^{-9}$.

Thus this audit resolves the observed discrepancy for its tested directions and grid. Large finite differences cross the narrow curvature-penalty transition. The data provide no uniform derivative-error certificate, and do not establish an isometric solution. The subsequent computation skips the completed audit.

## Distributed physical correction fields

Selecting just two localized coefficient columns gives a rank-two derivative at the initial cap, with determinant 0.0007085894295305732. That coordinate plane failed to continue to the chosen common targets. The next computation uses two distributed physical fields,
$$
 B=\begin{pmatrix}0\\ J_{\rm int}^T
 (J_{\rm int}J_{\rm int}^T)^{-1}\end{pmatrix},
$$
where $J_{\rm int}$ is the derivative of the two integrals on all free interior Cartesian coefficients. The three prescribed pole coefficients are excluded. The two singular values of $J_{\rm int}$ are 0.34682347345838727 and 0.0685255658785059, and the column norms of $B$ are 10.216050951433315 and 10.812223106272238.

Run 48727610899 then continues the targets in twelve increments and solves actual physical roots at nine times. The common finite-quadrature targets are
$$
 A=1.9240765021077086,\qquad S=2.8940750910200173.
$$
The original endpoint pairs $(A,S)$ are
$$
 (1.9123182284398836,2.882162240976854),\quad
 (1.9358347757755336,2.9059879410631804).
$$
The smallest singular value of $DFB$ among the nine corrected fields exceeds 0.965638766. The endpoint correction coordinates are
$$
 \lambda_0=(0.011607801747206265,0.011696884142676427),\quad
 \lambda_1=(-0.011771939333345789,-0.011916912989938962).
$$
The physical implicit-map direction test decreases from approximately $5.2\cdot10^{-8}$ at step $10^{-4}$ to at most $8.1\cdot10^{-10}$ at step $10^{-5}$. The pointwise integral Jacobian also agrees with independent finite differences.

## Integration accuracy and the remaining equations

The root uses twelve Gauss points per meridian knot span and sixty-four intervals per angular quadrant. An independent calculation doubles both. Its maximum area discrepancy is $4.651\cdot10^{-7}$ and maximum total-mean-curvature discrepancy is $1.452\cdot10^{-4}$. The latter is larger than the eventual metric tolerance and must be refined before any claim about the exact global integrals. The agreement of the discrete root with its own target does not eliminate this quadrature error.

The next [complete Cartesian solver](../scripts/r940_solve_the_full_cartesian_area_potential_with_two_implicit_global_invariants.py), with [its parameters](../computations/20261211-entire-cartesian-metric-with-implicit-area-and-total-mean-curvature.json), continues these actual distributed correction fields and the complete local area-potential equations in run 48728336488. It retains the common exact pole data and the corrected scalar cubic term. Both global targets remain solver unknowns. The physical time dependence comes from the implicit equations.

The all-time implicit branch, the local common-metric equations, and the new physical reach remain unresolved. The fixed-horizontal-support tube theorem is not applied to the free Cartesian fields.

## Reproduction

Run 48727610899 produced artifact 16493610570 with archive SHA-256

`c5d5ebe9601a02e6e796e68f284275f798b87e62a394cc7bba30bf507a95eb94`.

Its output `cartesian-global-fields.npz` has SHA-256

`eda9d1b602513a4863c6c3f1cc6b01da2816c76795f504b5c4e98356154bd33c`.

This array includes the actual nine corrected physical fields, the full original potential variables, the distributed correction matrix and the common targets. The following solve reads this saved input.
