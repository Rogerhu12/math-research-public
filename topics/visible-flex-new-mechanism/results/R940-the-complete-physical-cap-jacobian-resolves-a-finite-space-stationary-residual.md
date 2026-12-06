# The complete physical cap Jacobian resolves the finite-space stationary residual

This is a continuation of the actual six-jet field in [the focal-adjoint result](R940-the-actual-two-sided-focal-adjoint-controls-the-whole-harmonic-cap-and-refines-its-physical-cut-region.md). The fixed initial strongcut metric, actual phase .025 hard belt, 139699 material sites, 301 C² basis functions and objective weights are unchanged. The saved radial and spherical two-jets are reproduced with **zero difference** before any new step. No old scalar optimization, belt PDE, 14-step metric optimization, 20-step focal optimization or directional difference check is repeated.

The new calculation differentiates every physical residual through both global harmonic solves and takes eight regularized Gauss–Newton steps. Its complete forward Jacobian agrees with the previously independently validated reverse adjoint. It only modestly lowers the remaining actual error. The late linearized residual is nearly orthogonal to this *finite* control space. This is a numerical statement about the retained space and state, not a nonexistence theorem for the continuous problem.

## The exact implicit state derivative

Use the fixed initial orthonormal frame, write \(u=dr\), \(a=\sqrt{1-|u|^2}\), and let \(D_i\) be the matrices applying the two first derivatives of the basis. The scalar conductivity is
\[
 {\cal A}=aI+u\otimes u/a.
\]
For one component of the already solved spherical coordinate, write \(z=dZ^\alpha\). The derivative of \({\cal A}z\) with respect to \(u\), with \(z\) fixed, is the actual matrix
\[
 S_{ij}=\frac{u\cdot z}{a}\delta_{ij}
       +\frac{u_i z_j-z_i u_j}{a}
       +\frac{u_i(u\cdot z)u_j}{a^3}.
\]
Let \(K\) be the same regularized stiffness matrix as in the executed solve and \(c^\alpha\) its coefficient vector. All control derivatives of that component are obtained together from
\[
 K\,\partial c^\alpha
 =-\sum_{i,j}D_i^\top\operatorname{diag}(dA\,S_{ij})D_j
   -c^\alpha\otimes d(\operatorname{reg}).
\]
The regularizer is \(10^{-11}\max\operatorname{diag}A\). Its currently active diagonal is differentiated, including its dependence on \(dr\). The active index remains 219 at the eight evaluated linearizations. Omitting the regularizer derivative is not needed here.

The two six-jet variations are then assembled from the same global basis. The physical map is differentiated by exact order-two product and inverse rules:
\[
 Y=r\,\sigma(Z).
\]
In particular this is a derivative of the actual solved \(Y\), including its first and second spatial derivatives. No virtual second fundamental form substitutes for the physical one.

## Physical residual and normal variation

Put \(G_{ij}=Y_i\cdot Y_j\), \(C=Y_1\times Y_2\), \(N=C/|C|\), and \(B_{ij}=N\cdot Y_{ij}\). For every control variation,
\[
 \delta N=\frac{\delta C-N(N\cdot\delta C)}{|C|},\qquad
 \delta B_{ij}=\delta N\cdot Y_{ij}+N\cdot\delta Y_{ij}.
\]
The eight weighted residual entries at each site are the three symmetric Gram entries, the two negative eigenvalues of each of \(G+.955B\) and \(G-.955B\), and the negative support deficit \(Y\cdot N-.955\). The off-diagonal Gram entry has factor \(\sqrt2\). The focal weight is .25; the support weight is 1. The squared norm gives exactly twice the previously used objective.

At simple active eigenvalues their derivative is \(v^\top\delta P\,v\); zero or inactive eigenvalues contribute the corresponding zero active branch. The squared negative-part objective has a well-defined gradient across zero. The calculation also compares the assembled \(J^\top R\) to the independent reverse implementation, so it does not rely on untested manipulation of an eigenvector field.

The normal equations are accumulated in chunks of 512 material sites. Column scaling uses the diagonal of \(J^\top J\), and positive Levenberg damping regularizes its solve. Each trial solves the actual two harmonic problems again and must satisfy the scalar support floor, positive spherical chart Jacobian and an actual objective decrease before acceptance. No linear prediction is accepted as a physical new surface.

## Actual output

The workflow is [47712277640](https://github.com/Rogerhu12/math-research-public/actions/runs/47712277640), job 146280497438, at the unique parameter commit `ff619a210c7f16b74527a6a65cd9b2ed391758e3`. The scientific part took 302.950669 seconds and used 11 actual physical evaluations, including restoration. There are eight accepted new steps.

| Quantity | Restored field | After eight actual steps |
|---|---:|---:|
| Total objective | 0.000203277464 | 0.000195104773 |
| Maximum actual relative Gram error | 0.254461254 | 0.251021793 |
| Maximum actual absolute principal curvature | 1.248173359 | 1.243897246 |
| Minimum actual support | 1.330019460 | 1.254342853 |
| Minimum scalar \(w^2\) | 1.793057422 | 1.576279564 |
| Minimum spherical chart Jacobian | 0.005703565 | 0.005399253 |

The initial six-jet boundary mismatch inherited from interpolation is unchanged: approximately \(1.02\,10^{-8}\), \(1.13\,10^{-7}\), \(1.98\,10^{-6}\), \(1.45\,10^{-6}\), \(2.77\,10^{-5}\), and \(5.34\,10^{-4}\). This preserves the declared discrete hard lift; it does not certify an exact continuous hard trace.

At the final state the region maxima are:

| Actual material region | Gram error | Absolute principal curvature |
|---|---:|---:|
| Whole return | 0.03745888 | 1.24046061 |
| Ordinary upper cap | 0.13310999 | 1.23056257 |
| True cut region | 0.25102179 | 1.24389725 |
| Regular pole | 0.00194390 | 0.21442590 |

The entire forward-Jacobian/reverse-adjoint relative difference is \(3.67\,10^{-10}\) at the first state and at most \(3.23\,10^{-8}\) across all eight. The objective identity differs by at most \(4.1\,10^{-16}\) relatively. The implicit linear solves have maximum residual below \(2.22\,10^{-13}\). These are numerical derivative and algebra checks, not error bounds between material sample sites.

The finite sample ball check at radius .946346, on 63494 actual points including the retained hard belt, gives outer, inner and opposed gaps
\[
 -8.662\,10^{-7},\quad -0.028271245,\quad -0.028372898.
\]
Thus the actual tube requirement still fails. This run is not an eligible completed surface.

## What the finite-space calculation identifies

At the first linearization the normalized matrix has smallest and largest eigenvalues approximately \(2.27\,10^{-8}\) and 13.47. Its numerical rank at the stated relative threshold \(10^{-9}\) is 301. The fraction of squared residual predicted removable by an undamped pseudoinverse step is 0.0573486.

Before the eighth step that removable fraction has fallen to 0.000286258, while the projected minimum cost is still 0.000195056264. Its numerical rank is again 301. This identifies saturation of the current local finite-space linear correction. It does **not** bound all finite nonlinear moves, all richer spatial spaces, different admissible hard-belt controls, or other complete common-metric embeddings.

Accordingly repeating the same eight-step calculation or simply extending the same quasi-Newton history is not the next input. The saved complete field and its six-jet physical cotangents permit new admissible spatial and hard-boundary directions to be measured directly. Any such direction must then be tested through the actual whole map, focal forms and ball checks.

## Reproducibility and continuation

Source: [r940_solve_the_full_actual_cap_residual_jacobian_through_both_harmonic_fields.py](../scripts/r940_solve_the_full_actual_cap_residual_jacobian_through_both_harmonic_fields.py), source commit `78a6721d3fcbe0909c2ff2d6988fcfe204976b69`, blob `23c5a6f1023c0294fa1a7ff474b77a11bef76031`. Workflow: `.github/workflows/visible-r940-entire-cap-full-physical-newton-20261206.yml`, commit `1f003e1d59e13a499f3ea43cf9f883173d942aff`.

Artifact **16014046690**, **54989760 bytes**, SHA-256
`720a2865a4fbf77ee87034fbf53723183c50e9faa8efeffa1f39581cbe651620`.
The compressed complete field is `actual-focal-cap-current.npz`; it is replaced atomically after every accepted step. The artifact also contains all actual step diagnostics and the eight exact linearization records. Its coefficient vector remains relative to the same radial base and same 301 functions as the preceding focal continuation.

The full machine-readable transcript is in [the summary](../computations/20261206-entire-harmonic-cap-full-physical-newton-summary.json). Every physical field used here derives from the existing saved artifacts by hash-checked restoration. All three complete-surface requirements—whole common metric, continuous all-parameter tube, and closed compatible family—remain open.
