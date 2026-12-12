# Gluing a registered surface disk with control of its first form and both principal curvatures

Consider a compact continuous family of regular \(C^2\) maps \(F_t\) on the same material coordinate neighborhood, with their two-jets continuous in space and time. Let \(Z=F_1\) be the template, and place the center at \(x=0\). Choose in each physical tangent plane the orthonormal frame obtained by Gram–Schmidt from the material derivatives in their order, followed by its oriented normal. In this moving frame and relative to the center, write \(F_t=(U_t,z_t)\). The matrix \(A_t=DU_t(0)\) is upper triangular with positive diagonal, \(Dz_t(0)=0\), and \(b_t=D^2z_t(0)\). Let \(B=A_1\) and \(S_t=A_t^{-T}b_t A_t^{-1}\). The eigenvalues of \(S_t\) are the two signed principal curvatures.

For a common material cutoff \(c\in[0,1]\) define
\[
 G_t(c)=(1-c)A_t^TA_t+cB^TB,\qquad C_t(c)^TC_t(c)=G_t(c),
 \quad C_t(c)\ \text{upper triangular with positive diagonal},
\]
\[
 S_t(c)=(1-c)S_t+cS_1,\qquad H_t(c)=C_t(c)^TS_t(c)C_t(c).
\]
On the patch define actual physical position by its planar and normal coordinates
\[
 \begin{split}
 P_t(x)&=C_t(c)x+(1-c)(U_t(x)-A_tx)+c(U_1(x)-Bx),\\
 h_t(x)&=\tfrac12 x^TH_t(c)x
 +(1-c)(z_t(x)-\tfrac12x^Tb_tx)+c(z_1(x)-\tfrac12x^Tb_1x).
 \end{split}
\]
For \(c=1\) this installs the same entire template disk in each moving frame. For \(c=0\) the old physical surface and both jets are recovered. At the terminal time the entire patch, including its transition, agrees with \(Z\). All formulas are in one material chart.

Take a \(C^2\) profile with constant plateaus, evaluated at \(\log(R/|x|)/L\) between radii \(R e^{-L}\) and \(R\). In the transition, \(|x||Dc|\le C/L\) and \(|x|^2|D^2c|\le C/L+C/L^2\). A smooth squared radius comparable to \(|x|^2\), with first derivative \(O(|x|)\) and bounded second derivative, has the same estimates, with correspondingly changed constants. Compact regularity gives a common positive lower bound for \(\sigma_{\min}(C_t(c))\) and uniform bounds for its first two derivatives in \(c\).

Differentiation gives \(DP_t=C_t(c)+O(R+1/L)\), \(Dh_t=O(|x|)\), and \(D^2P_t=O(1+1/(L|x|))\). If \(\omega(R)\) is a common modulus of continuity for the original material Hessians, \(D^2h_t=H_t(c)+O(\omega(R)+1/L)\). In particular projection of the potentially large horizontal second derivative onto the true normal costs at most \(O(R+1/L)\), since the normal differs from the moving frame normal by \(O(|x|)\). The surface remains immersed for sufficiently small \(R\) and large \(L\). Its first form is \(G_t(c)+O(R+1/L)\). In the planar coordinates \(P_t\) its first form differs from the identity by \(O(R^2)\), and its shape operator differs from \(S_t(c)\) by \(O(R+\omega(R)+1/L)\), up to the corresponding orthonormal identification. These conclusions are uniform over time. In particular the transition's two signed principal curvatures obey the extremal eigenvalue bounds for the convex combination, up to that error. The same estimates hold at the plateaus by continuity.

If \((1-\epsilon)A_0^TA_0\preceq A_t^TA_t\preceq(1+\epsilon)A_0^TA_0\), the same inequalities hold between \(G_t(c)\) and \(G_0(c)\) at every common \(c\). The construction therefore controls the full relative metric against the new induced initial metric on the transition as well as its principal curvatures. The lower singular-value bound is needed when converting additive errors to relative errors. No assertion about distant normal feet follows from the local inequalities alone. The radius and length define the actual physical object; varying them is a new construction. The material size of the exact core decreases as \(L\) increases.

## The two centrally paired Hu caps

The actual sixteen registered disks are retained from the finite positions with a changed initial metric. A subsequent finite-strength world supplies both the old initial cap and the physical time slices. The quadratic material radius includes \(|Z(x)-Z(0)|^2/.176^2\). For the finite tests, write the displayed position as \((1-c)F_t+c(F_t(0)+E_t v)\), with \(E_t\) the true orthonormal frame. The implementation evaluates the smooth divided differences of each Cholesky entry to obtain \(v\) even at zero cutoff. Replace \(v\) by a radial vector function that equals \(v\) for \(|v|\le .185\), has norm less than .215 throughout and is \(C^2\). The template radius is less than .176 wherever \(c>0\). Both the exact cores and the entire terminal surface are therefore retained. On sufficiently small patches the radial bound is inactive, so the local estimates above still apply. The actual initial centers have norm below 1.106977, and the previous soft portions have norm below 1.306977. Hence every new initial soft point has norm below 1.321977; the original rigid outer material is retained. The actual finite transition and its contacts require independent pricing at every selected width.

[Physical reconstruction and complete finite measurements](../scripts/r940_glue_the_same_physical_hu_material_disks_by_interpolating_their_full_tangent_metrics_and_shape_operators.py).

On the 16 retained Hu disks the transition-jet objective at the first time decreased from 157.04 to 102.24. On the independent grid the full-strength rotation and profile fit changed the complete Gram error from 5776.25 to 302.12; its focal ratio remained 80441.22. The finite-strength field .0576728589 had Gram error 3.56279, focal ratio 3.96100, ordinary normal-foot ratio 3.94267 and sampled initial positive-definite area .159454. The summed spherical direction polygons on the sampled copied cores measured .0214800; continuous boundary and orientation errors are still required for a certified area. The joint two-form transition takes that finite-strength field as its actual parent. The full fitted pose vectors, material clock and trial parameters are in the numerical archive with SHA-256 3ea129d99a49d6ae8f791bc27f6fc03b46661722d8f946e74a455c5de68d415d.

## Measured complete positive-form transition

All four finite logarithmic transitions passed the radial two-jet check. The original real finite-strength field had complete relative Gram error 3.607697, focal ratio 3.953540, ordinary normal-foot ratio 3.938212, and sampled initial positive-definite Gauss area .159647. At log length .85 the narrow transition raised the focal ratio above 76000. The width 1.45 gave Gram error 26.5557 and focal ratio 19.9245.

At 2.3 the real full-cap focal and ordinary-foot peaks returned to the original values, while the registered Gram error was 6.033745 and initial positive-definite area .189656. At 3.4 all three global peaks matched the original to the reported precision; the 31 sampled core stations had full Gram differences below \(2.67\,10^{-15}\), and initial positive-definite area .173163. Both signed material witnesses on the latter world were .762781 and 1.056015. The cap is still limited by defects outside the copied cores. The reported areas are quadratures; the directed core contribution requires the boundary and orientation inequalities above. The continuous data and all four objects are recoverable from archive SHA-256 129976cdc1d00bdba4b1c4191a6fda44ca9408169fd3c4a9add6b1b61406f803.

The next physical field averages true translated longitudes with nonnegative unit-sum coefficients, optionally followed by fixed rotations about the axis. A smooth radial weight is identically zero on both end collars. The six derivatives are obtained from the shifted real fields and the first two derivatives of that weight. Convexity of the centered norm ball gives the previous soft initial norm and diameter bounds. The new initial metric and all contact quantities are measured again. [Whole-longitude physical positions](../scripts/r940_average_actual_rotated_material_longitudes_of_the_returned_hu_world_with_a_fixed_positive_kernel.py).

### Both global rigid motions on the same cap

For centrally opposite matched labels, an arbitrary translation drops out of the material lower bound. Indeed, the larger of the squared errors on an opposite pair is at least their mean, which is its untranslated squared error plus the squared translation length. Write each remaining rotation or reflection as \(P(t)J_\sigma\), where \(J_\sigma=\operatorname{diag}(1,1,\sigma)\) and \(t\) is the Rodrigues vector. The fixed waist gives 32 equally spaced horizontal directions with lower radial bound \(a=1.35\). Some direction lies within \(\pi/32\) of a horizontal perpendicular to the rotation axis. Thus any motion with maximum error at most \(d<2a\cos(\pi/32)\) has
\[
 |t|\le d/\sqrt{4a^2\cos^2(\pi/32)-d^2}.
\]
This also excludes half-turns. For a true opposed pair put \(D=J_\sigma x-y\), \(S=J_\sigma x+y\). The necessary quadratic inequality in this single common \(t\) is
\[
 Q(t)=|D+t\times S|^2+(t\cdot D)^2-d^2(1+|t|^2)\le0.
\]
It follows by expanding the norm of the imaginary quaternion difference before dividing by \(1+|t|^2\). Every feasible material pose obeys all such quadratics. Conversely, satisfaction at a single \(t\) gives that pose's actual error on the measured marks. On a box with center \(c\) and half-width vector \(h\), the quadratic for each individual mark has lower bound \(Q(c)-|\nabla Q(c)|\cdot h-d^2|h|^2\), since its positive numerator is a squared norm. Strict positivity for one mark per box excludes the whole union. A directed certificate for the continuous surface requires enclosed coordinates; the numerical code uses this test on the supplied world coordinates.

The construction allows a different active material mark in every competing pose. With a displacement \(V\) of the terminal marks, \( |y+V-PJ_\sigma x|^2\ge |y-PJ_\sigma x|^2+2(y-PJ_\sigma x)\cdot V\). The same tangent lower bound holds if both endpoint worlds move, replacing \(V\) by \(V_1-PJ_\sigma V_0\). With fixed old marks and fixed trial poses this is affine in all world coefficients. The field also tests both eigenvalues of the actual registered first form, both principal curvatures and the ordinary, opposite and rim supports. [Two-component whole-pose test](../scripts/r940_test_all_global_rigid_poses_on_the_returned_hu_cap_by_true_antipodal_mark_quadratics.py). [Asymmetric physical fields and both signed material loads](../scripts/r940_move_the_filtered_hu_cap_with_a_shared_signed_rigid_motion_witness_and_both_actual_principal_curvatures.py).

The independent 192-angle whole-cap check gave relative Gram error 3.562789, focal ratio 3.974863 and ordinary-foot ratio 3.945542 on the unfiltered field. The radius-19 positive longitude average at full strength reduced these to 2.012937, 3.690960 and 3.232299. At strength .78 the corresponding values were 2.183810, 3.322616 and 3.209876. The quadrature for initial upward positive Gauss area fell from .17225516 to about 2.25e−8 and .00022782 respectively. The proper signed mark bound fell from .762775 to .727574 and .733692, while the improper bounds exceeded 1.05. The two best fields therefore solve different parts of the target. All three actual movies are recovered from archive SHA-256 f617f5c67d7bec037b22613d1b5e96d15bb5a4ab5f58d9fee1a276e7b433d471. The next construction holds their achieved terminal filtering fixed and varies the initial filter continuously and independently, before fitting the full asymmetric spatial fields.
