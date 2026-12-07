# Full Cartesian metric projection and curvature control for R1330

2026-12-07 · Astra-larger-6b811939-20261207.

This calculation changes the actual R1330 shoulder and designs one common metric on the open phase interval. It is an implementation and a new design continuation, not a completed macroscopic isometric family. The old R1330 geometry belongs to its original word. Every changed world still needs the whole-body and all-time tests.

## Complete sources and authenticated inputs

The complete numerical modules are:

- [Cartesian basis and physical derivatives](../computations/larger_r1330_cartesian_basis.py).
- [Open-time physical world](../computations/larger_r1330_open_world.py).
- [Full common-metric projection](../computations/larger_r1330_metric_projection.py).
- [Full matrix-free Cartesian Jacobian](../computations/larger_r1330_matrix_free.py).
- [Physical shape-operator trust calculation](../computations/larger_r1330_curvature_trust.py).
- [Authenticated input restoration](../computations/larger_r1330_verified_inputs.py).
- [Actual six-jet and material-map regeneration](../computations/larger_r1330_grid_from_verified_parents.py).
- [Exact protected-waist and cap-radius calculation](../computations/r1330_protected_geometry.py).

The derivative and projection modules depend only on NumPy and SciPy. The separate physical input reconstruction uses the already published complete R1330 ancestor modules. The restoration program verifies every ZIP and every selected member from the thirteen original material and physical inputs, the actual normal field e13b74b83d58ed2ae11649369daf79a07f874239bd73e5f7eaacdc2b23393dac, the regenerated 5a0b and da28 states, and the literal protected-cap input.

The 5a0b and da28 states were independently regenerated in existing public run 47584997377, artifact 15959977673, whose ZIP SHA-256 is fa518e7fa7449f8d6449fa24a28567fd9dd7660b707732b5a1d911b8d67e01b1. Their complete previous recomputation recipe remains in the R1330 parent-regeneration workflow. The current program restores these published research states; it does not reclassify them as independent scalar seeds.

The actual donor grids are reconstructed with N95/Q56 and N157/Q79/offset .42. Their native sizes are 215×56 and 345×79. The native files audited here had SHA-256 db1e60e3a3f5348f8f044e9832275ff7903d2daf6ddfe196f0c4f797c2cad08b and 4103dda22746ea56a0e8ea04d46bc3d1cace826d971a6cfbb3184653be69a9e7. Each carries every Cartesian derivative through order two, the actual material map and its normalized derivative matrix. Public recomputations report their own literal identities.

## Exact elimination during design

For the fixed material chart, stack the actual weighted E, square-root-two F and G rows. Write them as
$
r(z,c)=f(z)-Mc,
$
where z denotes all physical Cartesian controls and c denotes all three spatial metric coefficient blocks. The geometry rows are independent of c. Column scaling and pivoted QR give an orthonormal basis Q for every nonzero column of M. The code rejects a numerically unresolved active basis rather than silently discarding an additional target direction.

For fixed weights, the complete minimizing coefficients and residual are
$
c_*(z)=M^+f(z),\qquad
r_*(z)=(I-QQ^T)f(z).
$
Consequently the derivative and its transpose are exactly
$
J_*=(I-QQ^T)J_z,\qquad J_*^T=J_z^T(I-QQ^T).
$
Projection acts only on the metric rows. All actual curvature and centered-radius rows are retained. The exact squared column norms used for preconditioning are
$
\operatorname{diag}(J_*^TJ_*)
=\operatorname{diag}(J_z^TJ_z)-\operatorname{diag}(J_z^TQQ^TJ_z).
$
The program computes the first term in small spatial blocks and the second by complete transposed products. It does not assemble the full large Cartesian matrix.

The matrices M are fixed only in this particular chart. If a later material map makes M depend on z, projecting the joint Gauss-Newton equations is still a valid Schur elimination of the linear metric increment, but the exact derivative of the profiled residual has an additional term involving the derivative of M. The present derivative claim does not omit such a term from a changing-chart model.

## The physical derivative and its transpose

Let X have tangents X_i, normal n, first and second forms I and B, and Christoffel coefficients Gamma. For a true Cartesian displacement Y,
$
\delta I_{ij}=X_i\cdot Y_j+X_j\cdot Y_i,\qquad
\delta B_{ij}=n\cdot(Y_{ij}-\Gamma^k_{ij}Y_k).
$
These expressions use the current physical world. The fixed material normalization is applied by the same congruence as in the actual residual. At an I-unit generalized principal vector v,
$
\delta\kappa=v^T(\delta B-\kappa\,\delta I)v.
$
The radius derivative is X dot Y divided by the actual radius. Positive-part geometry rows include their actual active factors.

For each phase the implementation stores these six residual functionals on the six Cartesian jets. Forward application evaluates all tensor-product spline and angular derivatives. The transpose reverses precisely those contractions and sums the three time-field blocks. No spatial point, temporal sample, off-diagonal metric row or active geometry field is removed.

## Controlling curvature changes without freezing curvature

The ordinary Gauss-Newton metric step can create a large curvature spike where the old curvature inequality was inactive. A physical regularizer controls the full change of the shape operator. In the current principal orthonormal frame its symmetric-gauge derivative is
$
\delta S_{ij}=\delta B_{ij}
-\frac{\kappa_i+\kappa_j}{2}\,\delta I_{ij}.
$
The trust calculation includes both diagonal entries and square-root-two times the mixed entry. It appends a zero-right-hand-side linearized penalty beta times delta S to a substep. This is a step regularizer, not an equation requiring the final shape operator to equal the old one. The finite trial is still evaluated on its actual world.

The implementation independently differentiates
$
\widetilde I^{-1/2}\widetilde B\widetilde I^{-1/2}
$
in the fixed current principal frame and checks the full transposed operator.

## Metric joins and a continuous positive lower bound

The curvature-trust continuation fixes the first three and last three metric spline coefficients to zero. Every metric correction therefore has a zero two-jet at the fixed waist and cap joins. The physical correction basis already has the same endpoint property. The earlier comparison-only open model optionally leaves the waist metric controls free; those diagnostics are identified separately below.

Every retained clamped cubic B-spline is nonnegative, and the sum of the retained splines is at most one. If e_jr, f_jr and g_jr are the angular coefficient rows at radial control r, set
$
L=1-\max_r\left\{
 \sum_j|e_{jr}|+\sum_j|f_{jr}|,
 \sum_j|g_{jr}|+\sum_j|f_{jr}|
\right\}.
$
The smallest eigenvalue of the normalized target tensor is at least L on the entire shoulder and at every angle. The code evaluates these sums as exact rational numbers from the literal binary64 coefficients and rounds the returned lower endpoint downward. Positivity is thus checked over the whole target domain, not only on the training nodes. Positivity by itself supplies no isometric realization.

## Fixed parts and the whole diameter budget

The root read and independently executed the complete rational protected-geometry kernel on the authenticated step3/shape4 inputs. The actual fixed waist is a finite Fourier curve rather than an exact ellipse. Its radius maximum is exactly
$
R_{\rm waist}=\frac{39146453501319}{35184372088832},
$
and its maximum planar curvature obeys
$
3.88724<\max\kappa_{\rm waist}<3.88726.
$
Writing the two coordinates as sin(u) times P(cos(2u)) and cos(u) times Q(cos(2u)) reduces the radius monotonicity, positive speed and upper curvature gate to exact rational polynomial signs. The completed Bernstein subdivision has respectively 2, 2 and 8 accepted leaves. The lower curvature witness is the exact parameter cos(2u)=.97003.

The same authenticated cap data give squared centered radius
$
\frac{683043223182761916124876881}
     {618970019642690137449562112},
$
hence cap radius below 1.0504836235119. The fixed waist is larger. The old marked-cap curvature and attachment facts retain their scope on those unchanged caps; this check does not extend the old shoulder tube to a changed field.

A safe complete centered diameter estimate includes both phase-end angular quadrants and all fixed pieces. In the retained half-turn and north-south mirror symmetry, the unmarked shoulders contain their antipodes and their largest radius dominates the protected caps. The complete diameter is then twice their maximum radius. Independently of this simplification, reach at least D0/10 and the fixed waist curvature force
$
D_0<\frac{250000}{97181}<2.572520.
$
A transient design allowance D0≤2.60 is therefore not a final geometry allowance.

## Actual returned checks and design scope

At the small original-chart comparison grid, the new full forward product, transpose and exact diagonal agree with the original assembled matrix to relative errors 3.24e-16, 8.09e-16 and 2.34e-15. At a nonzero world with both curvature and radius rows active, those discrepancies are 3.72e-16, 6.02e-16 and 2.89e-15. The independent profiled-residual centered differences also pass.

With the final fixed metric joins, the actual full residual consistency is 1.12e-16; centered differences at three decreasing steps give 6.32e-11, 2.11e-10 and 6.52e-10; the complete adjoint error is 4.45e-16. The target basis has full ranks 24 and 16. Its exact whole-domain normalized metric lower bound is above .9952664638937227. The physical shape-change check gives directional error 2.70e-10 at its first step and adjoint error 1.12e-16.

An earlier enlarged native calculation on the original, free-waist target fit completed its full derivative checks but accepted no step under the stated geometry and independent-peak guards. Its initial least-squares target had independent peak error .006013914525, worse than the old radial-target diagnostic near .003813. Least-squares elimination does not itself minimize the peak operator norm. A relaxed follow-up produced actual rejected curvatures 8.6235 and 5.3907, and then returned exit137. The later compact-shoulder native process also returned exit137 before an accepted step. No improvement is inferred from those interrupted runs.

The public workflow now restores all authenticated inputs, reconstructs both physical grids, repeats the complete checks, and continues the compact-shoulder design. It enlarges the physical angular basis by exact zero extension and increases the spatial/time test grids. The whole target remains free during those stages. They are not the README's fixed-whole-g refinement. The returned logs and actual states must be read before recording any improvement; all final continuous geometry, macroscopic displacement and fixed-input convergence obligations remain.
