# A new positive-length shoulder opening and a two-ended relative-second-form test on the complete free annulus

**已计算。** This calculation uses the [original closed shared-jet sphere and its actual finite metric](R939-the-new-equal-perimeter-fejer-waist-continues-across-the-actual-finite-native-shoulder-metric-by-its-relative-second-form.md), the 1,920-angle Cartesian shoulder correction, and the moving marked cap with the extra intrinsic spin. At the terminal material cut $s=.022994155297809363$, the independently stored fine-field samples from the waist through the cut have $|\kappa|\le3.225804$. The next tested cut already contains a point with $|\kappa|>3.51138$. A common horizontal motion of both marked caps translates them by $(-.00417028261631188,.000014855726046013329)$ and turns them around their own vertical pole lines by $.0005494887551183764$ at the terminal time. The parameters are multiplied by the physical time. The original pole positions and the curved terminal waist are otherwise taken from the [spinning-cap hard motion](R939-the-two-endpoint-tangent-planes-exclude-eight-separated-screw-cap-poses-on-the-changing-equal-length-waist.md).

The largest sampled endpoint-turn excess at the new cut went from $+.00147773$ to below $-.0015176$. At the waist and the selected intermediate cut the sampled slacks are also above $.0015164$. These comparisons use the two registered initial Cartesian layouts, marked shortest-route upper proposals, actual inclined tangent planes and finite maximizations over support directions. The short non-native edge and Fourier interpolation of these newly selected marks are numerical. The planar pose change preserves the height of every cap point and all cap-to-reflected-cap distances. Its horizontal size is too small to encounter the terminal radial cap on the genuine marked disks.

Let $h=(L,M,N)$ be the original signed second form, and $(A,B,C)$ its proposed change. The double-boundary calculation fits all three fields independently. Its two Codazzi residuals are the components of the covector-valued two-form $\nabla_s(h+\delta h)_{uj}-\nabla_u(h+\delta h)_{sj}$. If the original metric is $G=QQ^T$, the scalar physical norm used for the two components $v$ is $|Q^{-1}v|/\sqrt{\det G}$. The Gauss residual is $(N A+ L C-2 M B+AC-B^2)/\det G$. The proposal includes both signed generalized principal-curvature bounds against the true original $G$. These are penalties in this first solve.

Along each old material meridian integrate the relative frame. For one old Cartesian chord $d$ and the integrated change of angular velocity $q$, the finite rule is $R_+=R\exp[q]_\times$ and $Y_+=Y+R\exp[q/2]_\times d$. For a body variation $\xi$, the updated variation is $\exp[-q]_\times\xi+J_r(q)\delta q$. The complete upper position and logarithm of the relative frame, both with derivatives, enter the same fit. Angular integrability is tested by the derivative of $Y-X$ and the independently proposed $(R-I)X_u$. If $T=RX_s=Y_s$, $e=T/|T|$ and $p=[Y_u-(G_{su}/G_{ss})T]/(\sqrt{\det G}/|T|)$, the Gram error in an original orthonormal frame is exactly
\[
 \begin{pmatrix}0&a\\a&b\end{pmatrix},\qquad
 a=e\cdot p,\qquad b=p^2-1 .
\]
The physical audit reconstructs one periodic XYZ map from the computed positions, radial velocities and radial accelerations, using common quintic radial jets. It then matches the actual lower donor and the analytic cap opening through second order and re-evaluates both tangents and all three second derivatives, including in the transition strips.

Run 47565987686 (job 145817723853) took 27.674 seconds. At each of two times it accepted 16 directions in the first stage and 12 in the second. The initial directional derivative tests for all residuals had relative errors $1.47\,10^{-8}$ and $1.27\,10^{-8}$.

| Time | Last pre-step upper position residual in stage 2 | Unsealed held radial tangent discrepancy | Sealed held radial tangent discrepancy | Final held generalized Gram spectrum | Final held $\max|\kappa|$ |
|---:|---:|---:|---:|---:|---:|
| $1/2$ | $.14520$ | $.02540$ | $1.95165$ | $[.0054368,3.92901]$ | $1589.934$ |
| $1$ | $.23467$ | $.02683$ | $3.26359$ | $[.21770,9.98990]$ | $152.842$ |

The tangent diagnostic compares the derivative of the physical interpolating surface to a polar-projected interpolation of its meridian rotation field on the same held layout. The final half-time curvature peak lies at material $x=.94$, and the terminal peak at $x=.967$; both lie in the cap transition. The two positive ordered-ball penetrations at the final stage are $.28491,.28026$ at half time and $.29348,.28745$ at terminal time. The marked cap and waist retain the prescribed hard geometry, but these two assembled annuli fail the full metric and reach requirements. The complete accepted control tables, rotations, three relative forms and actual 7,200- and 16,128-point six-jet fields are in artifact 15952161174 (14,225,256 bytes, SHA-256 `7105ad3a41ee0dfc614e4052c0c94b201fe081c22e9086ac4a8fc6b082a8885e`). [Double-boundary computation](../scripts/r939_fit_the_two_true_boundary_poses_and_three_relative_second_forms_on_the_free_annulus_between_the_new_fejer_shoulders_and_the_spinning_caps.py)


### Restoring the six actual end equations on the compactly repaired initial metric

The next computation uses the [new thick initial sphere](R939-a-compact-radial-expansion-removes-the-positive-gauss-curvature-next-to-the-native-waist-and-preserves-a-certified-thick-initial-sphere.md). Apply its spatial map $\Phi$ to the actual initial six jets and to the developed lower shoulder at the same marks. The upper hard cap lies outside the support of $\Phi$. Keep the selected opening and translated, yawed cap from the preceding calculation. The preceding second-form coefficients provide starting values for this new induced reference metric.

For each of 48 material meridians, form the Jacobian of the three final position components and the three components of the cap-relative rotation logarithm. Correct all six equations. The smallest observed singular value of these endpoint Jacobians at restoration was $.00762$ at time $1/2$ and $.00681$ at the terminal time. A subsequent full-angular update restricts its linear direction to the kernel of those 48 six-row maps and projects each proposed finite step back to the nonlinear endpoint equations.

| Time | Initial true residual norm, maximum over 48 meridians | Maximum after independent restoration | Maximum after 15 projected form steps | Held Gram spectrum at restoration | Held signed curvatures at restoration |
|---:|---:|---:|---:|---:|---:|
| $1/2$ | $.15730$ | $1.493\,10^{-8}$ | $7.522\,10^{-7}$ | $[.60262,2.74148]$ | $[-33.62222,12.19673]$ |
| $1$ | $.24382$ | $1.414\,10^{-8}$ | $8.565\,10^{-7}$ | $[.64472,3.28793]$ | $[-48.00671,22.35039]$ |

The restoration required nine and eight evaluations, respectively, including the final check. At both times all 15 subsequent projected updates were accepted for the reduced form objective. The final independent Gram maxima were $3.13493$ and $3.09183$. The peak curvature remained near $x=.9983$. The finite endpoint equations can therefore close while the actual interior still violates the metric and the two rolling-ball inequalities. The two observed peak penetrations after the terminal projected updates were $.27603$ and $.21254$ or less. The position and tangent checks concern this discrete meridian integration and these actual meshes. They alone do not certify continuous angular compatibility or immersion.

Run 47566525379 (job 145819420591) took 18.490 seconds. Artifact 15951773669 (14,231,190 bytes, SHA-256 `e527f95d10ba97ceb6e5ca42dfc6a19a030dcad5cf9c2bd263632f1ad82e538b`) retains the restored and subsequently constrained forms, rotations and full XYZ two-jets on both layouts. [Nonlinear restoration and actual surface reconstruction](../scripts/r939_close_the_actual_six_boundary_pose_equations_before_correcting_gauss_codazzi_on_the_compactly_repaired_initial_spindle.py)

## Projecting the restored endpoint frames onto one Cartesian annulus

The physical reconstruction used the repaired initial embedding as the reference. It kept the lower shoulder and upper marked disk on open collars. At each of the two times it first projected both target derivatives and all three covariant Hessian components onto one Cartesian field. The Euclidean norm of the fitting residual decreased from $100.868$ to $74.275$ at half time and from $104.895$ to $77.211$ at terminal time. Each field then took fourteen accepted updates using the realized logarithmic Gram matrix, principal curvatures and signed normal-ball distances.

| Time | Held Gram spectrum, two donors | Held Gram spectrum after physical updates | Held signed curvatures after updates | Inward and outward maximum penetration |
|---:|---:|---:|---:|---:|
| $1/2$ | $[.10496,1.81627]$ | $[.10397,7.70396]$ | $[-21.047,21.577]$ | $.03394,\ .01926$ |
| $1$ | $[.02462,2.40899]$ | $[.002798,7.17498]$ | $[-16.727,5000.278]$ | $.29303,\ .13899$ |

The half-time donor's independent positive curvature peak was $152.816$. At terminal time the updated surface approached metric degeneracy near material coordinate $x=.62461$. Both signed rolling inequalities failed. These observations concern the sampled realized surfaces. Shortening the material shoulder supplies data on a shorter opening. An exact continuation would have to realize the prescribed metric on the remaining shoulder as well.

Run 47567460034 (job 145822367921) took 25.630 seconds. Artifact 15953005661 (18,663,299 bytes, SHA-256 `951e6805a62a60a5fab63adf2aa112044a6a4097edb2935a4c1905b2ac151dce`) retains all twelve registered six-jet fields from the two donors, projected fields and physical updates on the two layouts, together with their coefficients. [Covariant projection and finite physical updates](../scripts/r939_project_the_end_restored_frames_and_shapes_onto_a_single_cartesian_field_in_the_physical_coordinates_of_the_new_thick_initial_spindle.py)
