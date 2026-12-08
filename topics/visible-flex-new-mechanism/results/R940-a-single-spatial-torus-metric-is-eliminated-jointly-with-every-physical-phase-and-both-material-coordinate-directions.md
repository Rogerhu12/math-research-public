# Coupled world, material and metric updates on the complete marked torus

The starting world field is the actual returned state of the Gauss-normal and spin experiment. Read its finite coefficients and verify them against independent rows of its saved six-jet array. Before this continuation, evaluate the balanced 48-time SPD centers on a new \(109\times55\) periodic table of that world field. Finite Fourier interpolation of the two log Cholesky diagonals and the lower off-diagonal defines \(L_0(x)\) globally. Its finite coefficient array is retained. The shared metric at every phase is then defined by
\[
 H(x)=L_0(x)K(x)K(x)^T L_0(x)^T ,
\]
where \(K-I\) is one common lower-triangular Fourier field including its constant term. A global coefficient bound keeps both triangular diagonals positive throughout every accepted trial. The shape search can change its initial surface and its metric. Once chosen, each returned coefficient set describes a single fixed spatial metric for validation.

At time \(t\), the physical proposal adds a periodic Fourier displacement \(V_t\) and an arbitrary affine world increment \(F_t A_t\) to the complete surface. Then it composes the result with the material torus map \(x\mapsto x+q_t(x)\). All three coefficient sets are cubic functions of time. The support of each is the complete closed material torus. Initial diameter, high curvature, both opposite-normal contacts, two normalized harmonic periods and total area enter through the actual starting physical field. Material coordinates have independent degrees of freedom. The two marked positions are allowed to move. One linear row at each endpoint controls the derivative of their chord, and the complete nonlinear row is evaluated afterwards. A trial does not have to pin a freely moving interior-time mark. The fixed basis was chosen before each solve.

For the current \(H=LL^T\) set \(Z=L^{-1}\), \(C=ZGZ^T\) and \(R=\log C\). Normalize both varying SPD arguments in this same frame at the base point. The directional residual of the actual relative tensor then is
\[
 D\log_C\left(Z\,\delta G\,Z^T-\tfrac12\{(Z\delta H Z^T)C+C(Z\delta H Z^T)\}\right).
\]
The two-by-two divided differences have the repeated-eigenvalue limit \(1/\lambda\). Material motion contributes both terms \(q^a F_{ia}+(\partial_i q^a)F_a\) to the tangent perturbation. Independent coupled finite differences move the physical surface, its material labels and the shared factor together and recompute the actual logarithm. The three-component representation of a symmetric tensor weights its off-diagonal entry by \(\sqrt2\), so its Euclidean norm equals the matrix Frobenius norm.

At each sampled phase one weighted system has residual \(A_t c_t-y_t-P_t b\), with \(c_t\) including all physical and material coefficients and \(b\) the three shared spatial fields. For the fixed \(b\), solve for \(c_t=c_t^0+C_t b\) subject to that phase's actual linearized geometric equalities. The matrix factorizations also give the columns of \(C_t\). Insert these solutions into the joint objective. Up to the stated positive regularizer, the small common system is
\[
 \sum_t P_t^T(P_t-A_tC_t)b=\sum_t P_t^T(A_t c_t^0-y_t).
\]
A derivative residual, equality residual, symmetry defect and smallest eigenvalue are stored. A linearized decrease generates a trial. Only actual images and actual shared tensors decide acceptance.

For all spatial labels and all times, the periodic map \(x\mapsto x+q_t(x)\) is a degree-one diffeomorphism if \(\sup\|Dq_t\|<1\). Each real Fourier mode contributes at most the product of its frequency norm and the norm of its coefficient. The sum is a convex function of the coefficients. It therefore suffices to check the four Bernstein coefficient vectors of each cubic time segment; accepted candidates use the stricter bound \(0.55\). This exact change of material coordinates preserves the physical image of the already updated world surface. The focal/remote-foot sample checks can therefore price the world update on the original registration while the material Gram and the actual endpoint marks must be reevaluated in the new one.

[Full tensor and Schur source](../scripts/r940_eliminate_all_constrained_periodic_world_fields_into_one_free_spatial_cholesky_factor_on_the_actual_torus.py) · [Physical restoration, nonlinear trial and independent spatial/time evaluation](../scripts/r940_advance_the_actual_cropped_torus_by_joint_elimination_of_the_common_metric_all_world_coordinates_and_both_material_labels.py).

## Returned shape and independent physical geometry

Run 48048057473, job 147414540412, returned artifact 16163078964 of 20,828,372 bytes, SHA-256 `3d535bea450a85d266edcad7332a7e98b919175b05ede34a47a1c4562ae2892e`. It contains the actual spatial Cholesky representation, all coordinate and material coefficients, and the full 48 × 96 × 32 six-jet table of the accepted shape. All 24 replayed six-jet component checks of the immediate parent had zero difference. Centered differences for both varying Gram tensors gave absolute Jacobian error (1.12\times10^{-10}) at step .003.

One simultaneous step was accepted. The working relative eigenvalue interval changed from [.8539829935, 1.1438723312] to [.8556971416, 1.1425181315]. On 119 separate times and 129 × 59 shifted material labels, the final maximum absolute log eigenvalue was .1556332933, maximum ordinary relative error .1515921585 and log RMS .0588221730. The largest absolute log lay at time zero, label (.19548062, .36210169). Freely selecting the positive metric independently at each material point still requires a log error at least .1396667677 on the tested 30 times, to numerical precision. The common spatial factor has global diagonal lower bounds .99863078 and .99711336.

A separate 93 × 157 × 65 physical test gave initial and terminal diameters 9.48277126 and 12.05376059, focal radius .948618435 and tested rolling radii 1.143582891, .948903708 and .948876950. The marked chord gives 2.880257193 and the sampled physical clearance beyond .1 initial diameter is .0003413092. A new global reach, macroscopic displacement and convergence certificate for the eleven-step object remains open. The original rational movie retains its own continuous certificate.
