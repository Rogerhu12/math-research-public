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

The independently sampled Hu field with the strongest proper motion now has weighted lower .8062475595 and a single explicit proper pose with maximum .8062477117 on all measured marks. The three-dimensional Rodrigues comparison excluded every box below .8042477117 in 143 visits. The improper weighted lower is 1.05868946. The current target is .810777. On this same literal field the relative metric error is 2.46732161, focal ratio 20.450739, ordinary-foot ratio 19.437561 and opposite-foot ratio 1.893353. The alternative no-load reference has proper maximum .734842675 and focal ratio 3.322616. These values distinguish the largest measured material motion from the best geometry and leave a concrete intervening gap. Its complete physical controls and both orientation audits are in the archive of SHA-256 47c42ba05dd28231891d6549c48a4f3c478056d6e40c3c59a9a3329b7adbd912.

The continuation starts from the high-motion field itself. Forty-five compact material functions with three ambient components act at five independent physical time knots. Their genuine initial displacement has coefficient one-norm at most .022, preserving the previous diameter budget through the centered soft-ball enclosure. At fixed true antipodal weights and either rotation sign, the affine lower squared-distance model includes the full initial and terminal variations. Its minimizing rigid motion is separated again by an SVD after every tentative update. [Independent Cartesian time fields and joint signed-pose control](../scripts/r940_correct_all_registered_hu_time_sections_with_independent_cartesian_cap_fields_after_the_true_pose_fit.py).

### Material rotation on an attained physical cap

On the circular material disk act by \((r,\theta)\mapsto(r,\theta+\delta_t(r))\), with a radius-independent rotation near the pole and zero rotation near the fixed hard rim. This is a positive disk diffeomorphism at every time; its inverse changes the sign of \(\delta\). The image, its two-sided reach and its unmarked end separation are exactly those of the attained world. The velocity terms in the registered metric are not zero: the mixed component gains \(\delta'_t G_{\theta\theta}\) and the radial component gains \(2\delta'_tG_{r\theta}+(\delta'_t)^2G_{\theta\theta}\), all evaluated at the shifted foot. The simulation evaluates the full second jet as well.

Take \(\delta_t(r)=2\pi kt\chi(r)/64\), with \(\chi\) equal to one on the inner disk and to zero near the rim and a quintic monotone transition in between. At angular resolution \(m\) choose times for which \(mkt/64\) is integral. In the changing annulus, invert \(\chi\) at the fractions that make \(m\delta_t(r)/(2\pi)\) integral. Both the true current foot and the true initial foot are then angular-grid stations at the same material radius. The floating implementation reports the residual of the scalar root calculation, the largest untested radial gap and both finite signed pose windows. Refining the temporal and angular grids changes the stations on the same fixed smooth object. [Aligned material circles on the actual Hu cap](../scripts/r940_price_exactly_aligned_material_circles_of_the_returned_hu_world_while_preserving_both_entire_images.py).

For a compact change of the initial normal graph, choose true Cartesian material coordinates \(\xi=(r\cos\theta,r\sin\theta)\) and a center \(c\). Let \(M=g_0(c)/h^2\) in these coordinates. Adding \(a(1-(\xi-c)^\top M(\xi-c))_+^4 N_0(c)\) leaves the central tangent pair unchanged and adds \(-8a\, g_0(c)/h^2\) to the central second form. The support is an ellipse. Disjoint rationally verified containing disks allow independent choices of the sign and size while fixing every nonzero-weight material mark for both signed endpoint witnesses. A cutoff in time equal to zero at the terminal section preserves its complete image. The initial norm allowance is .022; the finite verification also checks the radial collars and all pairwise separations. Initial positive Gauss mass, both fundamental forms, the original global signed weights and all measured normal feet require evaluation on the new actual world. [Initial curvature patches with protected actual marks](../scripts/r940_add_gentle_initial_hu_cap_curvature_on_disjoint_true_material_disks_avoiding_the_measured_signed_marks.py). [Physical derivatives of the positive area and angular support cost](../scripts/r940_differentiate_the_actual_positive_gauss_area_and_the_full_angular_hu_rolling_support_budget.py).


### Independent time sections cross both signed material windows

The five independently varying Cartesian coefficient sections give 675 actual world coordinates. Their first and last sections change the physical surfaces simultaneously. The derivative of the full relative Gram includes the derivative of the initial metric. Centered checks for each extremal eigenvalue have absolute error below $2.45\times10^{-11}$. The initial coefficient absolute sum is at most .022, so the preceding initial diameter upper bound 2.70259 still applies. The lower cap is the negative of the upper cap, which eliminates translations for symmetric material pairs.

On the refined sections the old signed lower bounds were .80626406 and 1.0664235. The first accepted physical coefficient change has Euclidean norm .03442067. The new proper and improper lower bounds from the finite weighted marks are .81361585 and 1.05296084. A proper trial rotation gives an upper bound .81361586 on this finite marked test. The full proper Rodrigues search rejected every parameter box at .810777, in 145 visits, with minimum numerical rejection margin .00010199. The improper search rejected its root box. These are floating evaluations of the endpoint world functions and the pose inequalities. The maximum full metric error on the independent stations is 2.515006 and the measured focal, same-cap and opposite-cap ratios are 18.35724, 17.90036 and 1.89328. At the initial cap the quadrature of outward positive Gauss area rises from .17226023 to .28500765; the forced terminal total at the sampled interface is .4303726. Therefore the sharp increase in marked displacement comes with a large outstanding geometric error on this particular motion. [Independent Cartesian cap fields and simultaneous metric, contact and pose tests](../scripts/r940_correct_all_registered_hu_time_sections_with_independent_cartesian_cap_fields_after_the_true_pose_fit.py).


### Literal material marks and a proof over both rigid components

Round a finite selection of interior marked endpoint vectors to dyadic triples \(p_i^0,p_i^1\). The same interior material labels \(q_i=(r_i,u_i)\) are used at both endpoints, with \(u_i\) measured in turns. Choose rational disjoint coordinate boxes around them, away from both the pole and the join. Choose \(0\le\chi_i\le1\) supported on its box and equal to one near its center. Let \(B_R(v)=v b(|v|^2/R^2)\), where \(b=1\) through \(1/4\), \(b=0\) from 1 onwards and the intermediate values come from the quintic smoothstep. Thus \(B_R\) equals the identity near zero and \(|B_R|\le R\). For a world \(F_t\) on the upper cap write
\[
 e_i(t)=(1-\eta(t))(p_i^0-F_0(q_i))+\eta(t)(p_i^1-F_1(q_i)),\qquad \eta(t)=3t^2-2t^3 .
\]
Within box \(i\) form the convex combination of \(F_t(q)\) and \(F_t(q_i)+e_i(t)+B_{R_i}(F_t(q)-F_t(q_i))\), using weights \(1-\chi_i,\chi_i\). Use the opposite world on the opposite cap. This defines one complete time-continuous family of spatially \(C^2\) maps. At the two endpoints the marked values are the exact dyadic triples. At every center both spatial differentials through second order agree with those of the parent. Whenever \(|p_i^0|+R_i\le1.343977\), the old bound on the initial soft portion and hence \(D_0\le2.70259\) hold by convexity of that ball. The small corrections and the saturation need separate full-space tests for immersion and the tube.

For sign \(\sigma\) put \(D=J_\sigma p_i^0-p_i^1\), \(S=J_\sigma p_i^0+p_i^1\). The squared residual at a unit rotation quaternion \((q_0,v)\) is the quadratic form of
\[
 H_i=\begin{pmatrix}|D|^2&(S\times D)^T\\S\times D&|S|^2I-SS^T+DD^T\end{pmatrix}.
\]
A nonnegative rational weight at each opposed pair, summing to one, gives a lower bound from any \(d\) with \(\sum_i w_iH_i-d^2I\succ0\). Rational elimination checks its four pivots. The paired mean of the squared errors acquires the nonnegative squared translation length under translation. The true rim coordinates are enclosed by alternating trigonometric series with a rational Machin enclosure of \(\pi\). On a fixed equatorial ray the radial bound 1.35 gives a lower residual for every pose. If each assigned hard vector has error at most \(e\), the weighted root-mean-square error changes by at most \(2e\). All soft vectors in this calculation are literal. The program saves the integers, signed weights, exact pivots and full material labels for independent replay, then measures the changed world and its physical contacts.

[Literal endpoint patches and rational rigid-motion matrices](../scripts/r940_enforce_exact_dyadic_marks_on_the_two_true_hu_caps_and_certify_both_rigid_components_with_rational_matrices.py).


### Actual longitude clocks and radial corrections of both cap images

We tested 24 complete-disk longitude clocks on the returned lower-curvature surfaces. With \(k=-3\) and transition radii .30 and 1.035, the independent full metric error is 2.847744, focal ratio 3.22943 and ordinary contact ratio 3.14335. The two signed material lower bounds are .73060071 and 1.08721439. A proper pose gives .73060072 on those finite marks. With \(k=-16\) and transition radii .48 and 1.035 the proper lower bound is .74435774 and a proper pose gives .74437762. The full metric error is 13.33945 and the focal ratio is 3.32262. The angular offset alignment residual is below \(8\cdot10^{-14}\). The focal maxima are observed on different time and radial stations of unchanged images.

For an actual physical change let \(b(r)=(1-x^2)_+^3\) with \(x=(2r-.018-1.046)/(1.046-.018)\). Pair \((r,\theta)\mapsto(r\pm hb(r),\theta\pm\alpha)\), with \(0<h\le.16\). The radial derivative is positive because \(\|b'\|_\infty=192/(25\sqrt5(1.046-.018))\). Average the two shifted *positions*, subtract the original, and multiply the difference by \(b\). Add several such fields with nonnegative time-dependent weights whose sum is at most one. Each position is a convex combination of positions on the original cap. Both end collars and the full initial soft norm bound are preserved. The spatial second derivative of each radial composition contains \(F_{rr}(1\pm h b')^2\pm h b''F_r\). Five time sections independently control the weights; each true trial includes the changed initial metric, both signed poses, focal values and measured contacts.

[Radial and angular averaging of physical Hu cap positions](../scripts/r940_change_the_two_returned_hu_images_by_positive_radial_and_angular_material_averages_and_price_their_shared_metric.py).


### A whole latitude eliminates the derivative of the material phase

At a true latitude let the initial metric have entries \(e,f,g\) and determinant \(\Delta_0=eg-f^2\). At the shifted feet of the moving image let the three entries be \(E,F,G\) and write \(\Delta=EG-F^2\). Under \(\theta\mapsto\theta+\beta(r)\), with \(x=\beta'(r)\), the new entries are \(E+2Fx+Gx^2,F+Gx,G\). Their relative determinant is \(D=\Delta/\Delta_0\). The relative trace completes the square exactly,
\[
 T(x)=\frac{G}{g}+\frac{g\Delta}{G\Delta_0}
 +\frac{gG}{\Delta_0}\left(x-\frac f g+\frac F G\right)^2 .
\]
For \(0<l\le u\), both relative eigenvalues lie in \([l,u]\) precisely when \(l^2\le D\le u^2\) and \(T(x)\le\min(u+D/u,l+D/l)\). For \(l=0\) use just the determinant upper bound and \(T(x)\le u+D/u\). Thus, for a given common \(\beta(r)\), every angle gives a closed interval for \(x\). Intersecting those intervals enforces **one** radial derivative of the phase around the whole latitude. A set of independently chosen phases on different circles has yet to give a global registration.

In the actual disk code, a radial graph keeps only edges whose slope satisfies both endpoint windows for the complete sampled circles. The critical lattice error and a least-squared-slope path are retained. A clamped quintic through the path has zero first and second derivatives at its joins. Its true metric is independently measured over the interpolated radii and times; the finite graph value estimates the discrete problem alone.

To evaluate arbitrary phases without assuming off-grid angular input values, the physical world has a new explicit angular part. On its active annulus choose 64 original source longitudes and reconstruct their positions with the normalized square of a degree-15 Fejér kernel. This degree-30 trigonometric polynomial uses nonnegative weights that sum to one for each target angle, and therefore preserves the soft initial enclosure. Its radial blend leaves the original pole and joining collars intact. The original shift is constant or zero where that blend changes; tested times align it with the true angular stations. Differentiating the finite series supplies all six jets at every phase, and the comparison is made with the corresponding initial metric of this very world. [Complete-circle phase windows and true clamped disk registrations](../scripts/r940_propagate_the_full_circle_metric_slope_windows_and_lift_one_smooth_registration_on_the_changed_hu_caps.py).

### 双坡帽的两种刚体误差都有有理下界

同一上帽的47个互不相交材料盒按上述公式安装字面首末标。下帽使用同一材料对应的对跖点，故任意平移不能降低每组对跖误差的最大值。另取外参考圈和接圈的64个固定标记。两组非负有理权重各自归一。对正、负行列式分别用单位四元数表示正交矩阵，再对加权平方误差做有理四阶对称消元。64个硬点的三角坐标用 Machin 公式及余项包在欧氏半径 \(10^{-12}\) 内。扣掉初末合计 \(2\times10^{-12}\) 后，所得下界为

\[
 \delta_+\ge 406807849999/500000000000,\qquad
 \delta_-\ge 531732849999/500000000000 .
\]

两者均大于 \(0.810777=0.3\times 2.70259\)。初软片的中心球和原硬片仍给 \(D_0\le2.70259\)。因此该具体材料运动的两端确有 \(\delta_{\rm mat}>0.3D_0\)。在独立时空网格上，有限盒安装的最大位置改量为 \(7.22\times10^{-12}\) 以下，所得全谱误差2.51500611、焦比18.35723930、普通法弦比17.90035632。这些超限值保留在同一几何上。[字面标记与两组有理四元数矩阵](../scripts/r940_enforce_exact_dyadic_marks_on_the_two_true_hu_caps_and_certify_both_rigid_components_with_rational_matrices.py)

在另一张曲率较缓的帽上，13个初片保持受保护材料标记。未加片、半幅和全幅时初截面的正曲率量数值分别为 .17235317、.24376078 和 .57265815，全幅的边界法向支持比升至1.01615210。全谱误差由2.84774376降到2.84746632，而焦峰3.22942656及普通法弦峰3.14334488仍在。随后的正权径角位置平均只保留原系数；独立重定价得到全谱2.84746629，两种标记下界的数值为 .73061257 和 1.07393426。此前的严格标记证书属于上段的47盒帽。[初片和受保护标记](../scripts/r940_add_gentle_initial_hu_cap_curvature_on_disjoint_true_material_disks_avoiding_the_measured_signed_marks.py)。[径角正权实物平均](../scripts/r940_change_the_two_returned_hu_images_by_positive_radial_and_angular_material_averages_and_price_their_shared_metric.py)。

### 两个材料坐标同时自由的整纬检验

令初张量为 \(\left(\begin{smallmatrix}e&f\\f&g\end{smallmatrix}\right)\)，另一实际帽在所选 \((R,\theta+\beta)\) 处为 \(\left(\begin{smallmatrix}E&F\\F&G\end{smallmatrix}\right)\)。令 \(k=e-f^2/g>0,\ K=E-F^2/G>0,\ w=\beta'+(F/G)R'-f/g\)。若 \((R(r),\theta+\beta(r))\) 是正材料图，在基 \((\partial_r-(f/g)\partial_\theta,\partial_\theta)\) 中拉回张量恰为 \(\left(\begin{smallmatrix}K R'^2+G w^2&Gw\\Gw&G\end{smallmatrix}\right)\)，初张量是 \({\rm diag}(k,g)\)。在 \(0<l g<G<u g\) 时，整个 \(l g_0\preceq G_{\rm pull}\preceq u g_0\) 等价于
\[
 \left\|\left(\sqrt{lk},\sqrt{lgG/(G-lg)}\, w\right)\right\|_2\le\sqrt K\,R',
 \qquad
 K R'^2+\frac{ugG}{ug-G}w^2\le uk.
\]
第一式用到 \(R'>0\)。侧边等号时按原二阶矩阵判，需要 \(w=0\)。当 \(l=0\) 时正则性已给下窗。每个真角给一个凸速度窗，所有角必须共享同一 \(R',\beta'\)。实算以等价的迹与行列式求每条候选状态边的两个广义特征值。离散径网回溯的路径再由每个径胞的五次光步安装成实际 \(C^2\) 圆盘图。若节点的径坐标偏移为 \(d_i\)，全胞径导有下界 \(1+(15/8)\min(0,(d_{i+1}-d_i)/\Delta r)\)。最后重新求真实位置与全部二喷。[同一实际双坡帽的双坐标求解](../scripts/r940_release_both_the_radial_coordinate_and_the_latitude_phase_on_the_attained_double_hu_cap_by_exact_velocity_cones.py)。

还可完全放开每纬上的正角钟。对同一个以两指定纬圈为边的环，按径的累计面积分数记 \(v\)，纬周长记 \(L\)。在每条纬上用 \(m=|X_\theta|\)、\(J=|X_r\times X_\theta|\) 定义两条概率密度 \(p=m/\int m\)、\(q=J/\int J\)，并记 \(B=\int\sqrt{pq}\)、\(W=(\max J/m)/(\min J/m)\)。在任保纬的正材料同胚下，\(B,W\) 均不随经度坐标改变，故可用于测试一般的 \((R(r),\eta(r,\theta))\)。

若拉回后的所有切长与初截面的比均在 \([a,b]\) 中，则对应两纬满足
\[
 a\le L_t/L_0\le b,\quad
 (a/b)^2\le \frac{v_t/(1-v_t)}{v_0/(1-v_0)}\le(b/a)^2,\quad
 a/b\le W_t/W_0\le b/a .
\]
中式把选中纬两侧的实际面积分别比较。末式用 \(J/m=\min_c |X_r+cX_\theta|\)；同一 \(R'>0\) 在最大与最小的商中消去。拉回的两种概率分别由未归一权 \([a,b]\) 及 \([a^2,b^2]\) 重归一而得。对 \(L\le w\le U\)，\(\int\sqrt{w}\,dp/\sqrt{\int w\,dp}\ge 2(LU)^{1/4}/(\sqrt L+\sqrt U)\)，可取平方根在两端的割线再对均值极小化。因此
\[
 |B_t-B_0|\le
 \sqrt{2-2\,{\rm sech}(\log(b/a)/4)}+
 \sqrt{2-2\,{\rm sech}(\log(b/a)/2)}.
\]
积分式对完整环域成立。程序报告使用实际曲面一喷数值积分得到的分位曲线；要由这些数值排除所有连续径状态，仍须包围径区间内的积分和极值。


### 双端已定位大振幅材料标的短弦路径检验

两条实际硬赤道直径给 \(D_0\ge2.70\)。取 \(r=.269999\) 及 \(K=100000100001/100000000000>\sqrt{(1+10^{-6})/(1-10^{-6})}\)。在一端以同一批材料标及其对跖点作顶点。当两点世界弦上界 \(c<2r\) 时，以 \(2r\arcsin(c/(2r))\) 的向上舍入作边权。每条图路都给该端真内距上界，只以该端假定具规定的 reach 为前提。若另一端真实弦下界超过这条上界的 \(K\) 倍，所给首末标位置与共同 1 ppm 度量及规定厚度不能同时成立；任意重新补全两标之间的曲面也不能解除这一矛盾。交换两端再作相同检验。对 Dyadic 软标使用整数平方根，对真边口三角坐标向外取整。保守赤道向量参与的普通图路需另外核真实射线坐标。十项交错正弦下界单边验证每个上取整弧长，整数全对最短路保留真实前驱。

若路径两时任一已用真标的允许世界位移均不大于 \(\eta\)，初末可各自另选刚姿。即使两枚初始直径硬标也允许移动，新初直径仍至少 \(2.7-2\eta\)。所以取 \(r_\eta=r-\eta/5\)；把初路径每条上弦加 \(2\eta\)，把末弦下界减去 \(2\eta\)。在所有上弦仍严格小于 \(2r_\eta\) 时，尚有的严格矛盾给真实必动幅度下界。[有理标、双端路径及刚签保留量](../scripts/r940_test_the_actual_dyadic_macro_marks_of_the_double_hu_cap_against_every_short_chord_path_on_both_closed_endpoints.py)。

在同一组位置还可把一点的未知单位法向全部消去。固定足 \(x\)，令 \(a_j=2r(x_j-x)/|x_j-x|^2\)。所有真足都要求 \(|n\cdot a_j|\le1\)。若 \({\rm conv}\{\pm a_j\}\) 严格包含单位球，则不存在这样的法向。代码先选一小组约束，再对有向 dyadic 近似的每个支撑三点面用整数叉积、点积检验面离原点的下界；向量包的半径由反演距离恒等式 \(|d/|d|^2-e/|e|^2|=|d-e|/(|d||e|)\) 支付。所得证书针对这些物理点本身，允许另选任意表面填补和材料法向。

### 改变累计面积分位上的实际纬周长

记 \(A(r)\) 为固定内边至材料纬 \(r\) 的实际面积，\(A_\star\) 为整环面积。固定当前材料 \(r\)，用 \(v=A(r)/A_\star\) 选择初面的比较纬。若初面在该分位的周长是 \(T(v)\)，真实残差为 \(L(r)/T(v)-1\)。对任实际世界增量 \(V\)，
\[
 \dot v=(\dot A(r)-v\dot A_\star)/A_\star,\qquad
 \dot R=\dot L/T-(L/T)(T_v/T)\dot v .
\]
这里 \(\dot L=\int (X_\theta/|X_\theta|)\cdot V_\theta\,d\theta\)，\(\dot J=N\cdot(V_r\times X_\theta+X_r\times V_\theta)\)。初面的 \(T_v=L_{0,r}A_{0,\star}/A'_{0}\)，其中 \(L_{0,r}\) 只用两喷。若将当前面和初面的差改写为固定分位 \(v\) 的函数，则当前面的相应导数是 \(\dot L-L_r(\dot A-v\dot A_\star)/A'\)。前一式跟随当前材料圈采价，两种导数在精确匹配全部分位后相应一致。

在已回填的正径和经度材料图上，采用九个紧支径向四次正部幂。每个函数下独立改变水平两坐标共同尺度和竖坐标尺度，分时系数在初时为零，整圈边领不变。每次形变重算两端材料谱、两主曲率、普通及对跖法弦、硬口和两种刚签。[实际形变及非局部导数核](../scripts/r940_change_actual_hu_latitude_lengths_at_fixed_annular_area_fractions_and_recheck_the_full_world_metric.py)。

### 47个大振幅标记不能同时留在任何合格补面上

在上述完整标记族中，材料编号0及其对跖编号111已经决定一个严格矛盾。末态一条短弦迫这对点的真内距至多 \(4057493693/2^{33}<.472354435\)，初态相同材料对的普通弦至少 \(17537308893/2^{33}>2.041611458\)。用共同 1 ppm 张量能给出的最大两时长度倍率补偿后，仍有严格余量
\[
 1347981114246573206307/858993459200000000000 > 1.56925655.
\]
这个结论仅使用真实硬赤道给出的初径下界和这对端标，允许全部其余曲面另作补形。把每个标记在各自端态允许的位移统一记为 \(\eta\)，两端各可先配准刚姿，且硬赤道直径也可缩短 \(2\eta\)。复算仍迫
\[
 \eta>120689979318659641898241/2305843009213693952000000
 >.0523409351 .
\]

单端法向程序分别算出 .233382328 和 .031291985 的 reach 上界，每端有五组整数支撑面证书。这两数首先适用于程序所列字面坐标。32个软帽边口足有有向坐标，另外32个赤道向量取真实射线半径的保守下界1.35；旋转残差对此径向缩短有单调性，普通空间弦通常不具该单调性。故须核每张支撑面所用材料确属软标或边口，或另外包入真实赤道半径误差，始可沿用该单端数值。上一段0/111边的两端均为字面软标，所证双端冲突直接成立。

一次按已见证冲突逐点删除的尝试最后保留了3个软标及全部硬标。剩余的两种刚签下界分别是 .659394899998 和 1.080910799998；该子集未能由正刚签证明所需的 .810777。删除顺序未穷举所有子集。曲率较缓的另一实际帽取自己的材料和位置数据。[双端路径、任法向与两签重算](../scripts/r940_test_the_actual_dyadic_macro_marks_of_the_double_hu_cap_against_every_short_chord_path_on_both_closed_endpoints.py)。

当实际构造保留直径至少为2.7的硬赤道，上述同一对标还迫每标最大位移超过 .0628101。计算中原末端使用半径 \(R=.269999\) 的单边，故由已知弧长上界 \(p=4057493693/2^{33}\) 得原末弦不大于 \(2R\sin(p/(2R))<.414379759\)。后一严格有理比较使用正弦至九次的交错上界。若每端每标至多移动 .0628101，新初弦仍超过 1.915，因而超过 \(\pi K\cdot .27\)。新末弦依双端弦窗至少为 .54，而配准后至多为 \(.414379759+2(.0628101)<.54\)。这项较强数值用到了保留的硬赤道。

### 从双端短弦窗选取实际补面位移

在某个固定初态的两材料点间记欧氏距离为 \(c_0\)，同一对材料在时刻 \(t\) 的距离为 \(c_t\)。两端均有 reach 至少 \(r\)，各自的度量落在同一张量的 \(1\pm\epsilon\) 窗内。令 \(K=\sqrt{(1+\epsilon)/(1-\epsilon)}\)。由短弦内距上界和另一端的弦长下界交换两端，得到每一实际材料对都须满足
\[
 2r\sin\!\min\{\pi/2,c_0/(2Kr)\}\le c_t,
 \qquad c_t\le 2Kr\arcsin(c_0/(2r))\quad(c_0<2r).
\]
后一项仅在给定开区间取用。前一项在 \(c_t\ge2r\) 时自动成立，对 \(c_t<2r\) 由单调性推出。两式还可用于异号帽、任一硬腰点与软点、同帽的两软点。

在曲率较缓的真实帽上，用两端弦窗和有权刚体误差的活动材料点，选至多12个紧支物理位移。每个方向在材料平面为 \((1-|p-c|^2/h^2)_+^4 e\)，保住边领、极点和初形。它们和按累计面积比较纬圈周长的18个方向一起改变三维位置。若当前加权端标为 \(X,Y\)，实际末位移为线性场 \(V\)，则对每个给定刚姿 \(R\)，\(\sum w(|Y-RX|^2+2(Y-RX)\cdot V)\) 下界更新后的加权平方残差。固定 \(V\) 时，最不利的每种刚姿均可从 \(\sum w(Y+V)X^T\) 的有号奇异值分解求出。有限线性子问题中交换这两种刚姿，独立材料网上再用改变后的实际坐标重价两签、弦窗、三Gram与两号法足。弦窗在统一空间网和刚姿切面上的建设值只作求解载荷。[双端弦窗与刚体载荷](../scripts/r940_move_both_material_cap_sheets_using_the_two_directional_short_chord_windows_and_the_active_signed_rigid_witnesses.py)。

### 完整正径与经度重标的独立复价

在已改变的缓帽上，先用整纬斜率窗求经度函数，再把径坐标和附加经度都作为径向状态求解。第一阶段的独立网把全谱从2.630388503降到2.555831430，取经度拟合的半倍率。第二阶段在另一张网把半倍率经度图作为零步，保住整个柱领和两个径端。

| 正径和附加经度的倍率 | 全径导数下界（向下截取） | 三项Gram峰 | 焦比 | 普通法弦比 | 正刚姿计算值 | 反刚姿计算值 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 2.54930819 | 3.32677790 | 3.29166108 | .73009410 | 1.06217356 |
| .40 | .8124999 | 2.48952234 | 3.27931777 | 3.25897111 | .73280770 | 1.06176231 |
| .75 | .6484374 | 2.76367019 | 3.26639639 | 3.23202816 | .73586333 | 1.05585675 |
| 1 | .5312499 | 5.34538162 | 3.28165552 | 3.22332086 | .73812474 | 1.05696606 |

表中法弦和焦比取各自重标网的实际访问点。正径重标保住物像，焦比的采样差来自访问点变化。倍率 .40 的谱在这四个完整候选中最小；正刚姿计算值距 .810777 尚有差距。物形后继从此倍率及其保存的半倍率经度图出发，改变宏标附近的真实位置，同时重价三Gram、弦窗、角向曲线在相同累计面积分位的长度和两种刚姿。完整两张状态表的数值输入归档 SHA256 为 f06c90ff9186859d0dbec4bd7561a667e943b75de3a928d02dbb50b0d97df963。[整圈径向速度窗与真实材图](../scripts/r940_release_both_the_radial_coordinate_and_the_latitude_phase_on_the_attained_double_hu_cap_by_exact_velocity_cones.py)。

### 初帽也改变时的共同平面内盘

在真实半帽的固定材料直角坐标 \(\xi=(r\cos u,r\sin u)\) 取互不相交的圆盘。每盘指定一个正定矩阵 \(H\)；对真实时态在盘心的两行世界切向 \(T_t\)，取
\[
  U_t=H^{1/2}(T_tT_t^\top)^{-1/2}T_t.
\]
因此 \(U_tU_t^\top=H\)。取随时连续的中心 \(b_t\)，以平面片 \(P_t(\xi)=b_t+(\xi-c)^\top U_t\) 作局部目标。每个角度和径站用同一字面位置 \(Y_t=(1-a\chi)F_t+a\chi P_t\)，其中 \(0\le a\le1\) 在一张盘上对全部时间相同。\(\chi\) 在半径约三分之一的芯恒一，至外圆前以五次函数降为零，接头一、二阶导消失。当 \(a=1\) 时整开芯各时共同第一形恰为 \(H\)，二形为零。过渡环仍须用这张 \(Y_t\) 自己的完整导数检验。

硬赤道半径为1.35且整闭物中心对称，原初径为 \(2\max|F_0|\)。将 \(b_t\) 取成真实盘心在半径 \(1.34999-h\sqrt{\operatorname{tr}H}\) 实心球的度量投影，\(h\) 为盘半径，故整个目标平面片均在半径1.34999球内。逐点凸混给出新初物的直径至多为旧初径。两张帽取反对称的两个副本，硬腰和极点保留，\(F'_0{}^*e\) 直接通过新初面计算。盘间距离、盘与两领的隔离及冻结 \(H\) 的正定性可用有理数逐项核验。实际程序在每张盘上分别比较等距误差及其与焦界的联合目标，全部盘安装之后重价异盘弦、两种刚姿和各真实时间。[双坡帽上的共同平面世界和完整过渡](../scripts/r940_fit_common_affine_material_disk_cores_to_both_real_hu_shapes_and_remeasure_the_whole_perturbed_initial_metric.py)。

### 端标可以移动的物形及其强曲率代价

从完整 .40 正径材图上的实际两张缓帽出发，在每个时刻同时修正三项Gram和累计面积分位所对应的纬圈长度。周长非局部导的中心差分误差为 \(8.20\,10^{-11}\)；两种刚姿最坏值的有限平方余项实核误为 \(2.23\,10^{-16}\) 和零。

| 同一独网实物 | 全Gram峰 | 同面积分位周长误差 | 焦比 | 普通法弦比 | 正刚姿计算值 | 反刚姿计算值 |
|---|---:|---:|---:|---:|---:|---:|
| 原正径材图 | 2.49114125 | .39598590 | 3.26385272 | 3.25897109 | .73281934 | 1.05905819 |
| 最低焦比的非零四分之一步 | 2.34868659 | .38816896 | 3.95375698 | 3.90769989 | .74376277 | 1.05862186 |
| 最低全谱的四分之一步 | 2.34053596 | .38577523 | 4.02032588 | 3.95851716 | .74468986 | 1.05859178 |

更大的 .65 或全步把周长误差降至 .32871，但独立焦比中已有超过 \(10^4\) 的峰，局部切架接近退化。后继从表中焦比最低的非零形变继续，允许初帽及各时的相应小盘共同改变。前一代短弦选向含用保守赤道径标出的代用行；这些行只用于找形变。新物的普通弦比较只取真实软标和32个真实边口，刚姿加权仍可利用赤道径下界的单调性。复原九个新物的数组归档 SHA256 为 d4745b3f44cfe509444fe9e88371e655a91fd428bce1f872dd10806dd1ef2a81。[物理形变及完整独立复价](../scripts/r940_change_actual_hu_latitude_lengths_at_fixed_annular_area_fractions_and_recheck_the_full_world_metric.py)。

### 近中心软标对任意补面的中心反射不对称量

设 \(S,T\) 是三维空间内的闭嵌入球面，各有 reach 至少 \(r\)，\(\delta=d_H(S,T)<r\)。两张面的有向距离都取外正内负，则
\[
 \|\operatorname{sd}_S-\operatorname{sd}_T\|_\infty=\delta.
\]
以下证明同时处理两面穿过的区域。最近点投影 \(p:S\to T,q:T\to S\) 有定义。对 \(x\in S\)，\(|qp(x)-x|\le2\delta\)，两端点都在 \(S\)，故连线处处距 \(S\) 至多 \(\delta\)。沿线投回给 \(qp\simeq\mathrm{id}_S\)，所以 \(q\) 度不为零。把 \(T\) 到 \(q(T)\) 的直线同伦放在 \(S\) 的闭 \(\delta\) 管里。对距 \(S\) 超过 \(\delta\) 的一点，\(T\) 的绕数等于 \(\deg q\) 倍的 \(S\) 绕数。由内滚法线可取深度介于 \(\delta,r\) 的内点，外向球面的绕数只可能0或1，于是 \(\deg q=1\)。两面在该管外的内外号相同，交换 \(S,T\) 亦然。

同号处的有向距离差由普通点集距离控制。异号处不妨一点 \(x\) 在 \(S\) 内、\(T\) 外，令其距两边界为 \(a,b\)。必有 \(a\le\delta\)。沿 \(S\) 的内法线从 \(x\) 到深度 \(\delta+\eta<r\)，终点已在 \(T\) 内，故 \(b\le\delta+\eta-a\)。令 \(\eta\downarrow0\) 就得所需的 \(a+b\le\delta\)。取两面边界点得相反下界。

现设 \(T=2c-S\)，\(s=\mathrm{dist}(c,S)<r\)。在穿过 \(c\) 的最近点有向法线上，\(\mathrm{sd}_S(c\pm t v)=\mathrm{sd}_S(c)\pm t\) 对 \(0<t<r-s\) 成立。反射交换这两点，于是
\[
 d_H(S,2c-S)\ge \min\{r,2(r-s)\}.
\]
当反射距离小于 \(r\) 时，这给 \(s\ge r-d_H(S,2c-S)/2\)。半径 \(r\) 的圆球若其球心与 \(c\) 相距 \(0<d<r/2\)，则 \(s=r-d\)、反射距离为 \(2d\)，常数在此取等。在精确中心对称情形，也可直接由中心的最近足成对推出 \(s\ge r\)；中心本身不能在面上，因为中心反射保持有界侧而翻转其外法。

进一步，\(B(c,r-\delta/2)\) 在该球面的有界侧。令 \(\Omega\) 是其闭有界侧，\(Jx=2c-x\)。嵌入光滑球面的闭有界侧是拓扑闭球。已证有向距离界给 \(J\Omega\subset\{d(x,\Omega)\le\delta\}\)。在此集合到 \(\Omega\) 的最近点投影连续。Brouwer 不动点定理给 \(x=P_\Omega(Jx)\)。若 \(Jx\in\Omega\)，即 \(x=Jx=c\)。若 \(Jx\) 在外，则 \(x\in S\)、\(Jx=x+\ell N(x)\) 且 \(\ell\le\delta\)，于是中点 \(c\) 距 \(S\) 恰为 \(\ell/2\le\delta/2\)，和 \(s\ge r-\delta/2\) 冲突。故 \(c\) 在内，且开球确在内。特别地，每个外滚心与 \(c\) 相距至少 \(2r-\delta/2\)。

对强双坡案取 \(c\) 为两真实末软标的原中点。原末弦小于 .414379759，故任保留该标对的补面均有 \(s<.2071898795\)。若最终 reach 至少 .27，即使完全释放中央对称，补面相对绕 \(c\) 中心反演的 Hausdorff 距离也须超过 .125620241。允许末软标各动 \(\eta\) 时，得到 \(\eta+\tfrac12d_H(S,2c-S)>.0628101205\)。该项仅用真末软标、保留硬赤道给定的所需厚度；它衡量补面必须移动标记或破坏中心对称的幅度。 同时要求共同度量时，前述两时弦长还独立约束软标位移。

同一预算可消去所有刚姿的平移。设初像中心对称且 \(D_0\le2R\)。末球 \(S_1\) 有 reach 至少 \(r\)，包含绕同一中点成对的两组世界点 \(\pm a,\pm b\)。若末像至初像某个刚体副本的 Hausdorff 距离为 \(d<r/2\)，该副本中心记为 \(c\)，则 \(d_H(S_1,2c-S_1)\le2d\)。每个末点距 \(c\) 至少 \(r-d\)，又至多 \(R+d\)。对 \(\pm b\) 的平方下界、\(\pm a\) 的平方上界各自取平均并消去 \(|c|^2\)，可得对所有刚姿成立的
\[
 \delta_E\ \ge\ \max\!\left(0,\min\!\left\{\frac r2,\frac{r^2+|a|^2-R^2-|b|^2}{2(r+R)}\right\}\right).
\]
在实际双坡数据中，真实固定赤道给 \(|a|\ge1.35\)，末软标给 \(|b|<.2071898795\)，\(R=1.351295\)、\(r=.27\)，右端严格超过 .0081645156。这是对任何达到所需厚度、保留这两对点的末补面的去标下界；两时共同度量仍另受真实软标弦冲突。若中心对称初像本身已有 reach 至少 \(r\)，其真正中心内球给全部初像点的半径下界 \(r\)，直接推出同样的分式下界，此时不需要末像的 reach 假设。

对任意有限真实末点 \(x_i\)，也可取总质量各为一、重心相同的非负权 \(u_i,v_i\)。以 \(\Delta=\sum_i(u_i-v_i)|x_i|^2\) 替换上一式的 \(|a|^2-|b|^2\) 仍成立，因为平方平均的平移项消去。对此点云可取得的最大 \(\Delta\) 恰为 \(\min_c(\max_i|x_i-c|^2-\min_i|x_i-c|^2)\)：给平方距离各去掉公项 \(|c|^2\)，它们落入未知仿射上下界的最小差是线性规划，上下行的非负对偶权正是 \(u,v\)。极点解由两条质量及三条重心等式支撑，合计至多五项为正。实际中心对称软云可直接以所有字面软向量中的最小有理平方半径作内权；真实赤道径下界只用于外权的平方下界。

### 真实边口与软标的双端复核，以及初面平盘的实际代价

47个真实软标加32个真实边口，连同其中心反射，已足以单独复现两端的法向圆球障碍。原来的十张整数支撑面都逐项核过，所用中心和邻标中代用赤道向量的个数全部为零。把32个代用向量全部删去，再独立构造每端五组支撑面，得到
\[
 \operatorname{reach}(S_0)\le {436610269184\over1870794046875}<.233382328,
 \qquad \operatorname{reach}(S_1)\le {36238652342272\over1158080980640625}<.031291985.
\]
这两个上界允许其余材料及所有法向自由补全，只须在对应端保留这组实际点。对跖软标0、111的跨时弦窗亦已用纯软标独立复核。47个软标中真正最靠近中心的末足是16，半径至多 \(1548165489/8589934592<.180230184\)。故若另一末补面仍有reach至少 .27 且保此足，它和关于原中心的反射像的 Hausdorff 距离至少 .179539632。若还保住该软标的对跖和两粒原硬赤道对跖，并相对任意对齐的中心对称初面 \(D_0/2\le1.351295\)，则上一节的无标距离条件下界加强为
\[
 {851291964488242987050712097\over74769034832462318718156800000}>.01138562195427.
\]
对于仍保留全部47个原软标的末面，已由更强的单端法向窗排除 .27 的真管。[去掉全部代用赤道向量的独立复核](../scripts/r940_recheck_the_dyadic_hu_normal_and_path_certificates_using_only_true_rim_sites_and_soft_marks.py)。

另一件曲率较缓的真实帽从前节的非零四分之一步继续。互离盘的全部时间共用同一个增益，各候选使用自身改变的初面度量。新独网发现了先前没有命中的强焦，因此下表各行都以第一行新测基准比较。

| 开盘选择 | 初张量最大变化 | 三Gram峰 | 焦比 | 普通法弦比 | 硬口比 | 正刚姿量 |
|---|---:|---:|---:|---:|---:|---:|
| 原实际软帽 | 0 | 2.34793454 | 4.95986715 | 4.81029438 | .95470707 | .74375338 |
| 每盘全装 | 3.53833908 | 19.31843771 | 2808901.89 | 7476.05 | 9.79018 | .77018525 |
| 同价焦与谱，最大盘增益 .152472 | .23715324 | 2.50336007 | 4.21967381 | 4.08845955 | 1.24090859 | .74434281 |
| 上一行的一半 | .12356777 | 2.41914669 | 4.48355429 | 4.36644771 | 1.04968960 | .74404829 |

全装只在各个开芯本身精确等距，过渡环的强焦使整件失效。后继选择最大盘增益 .152472 的真实世界，保留其已经改变的初面和全部其余物段。若 \((u,v)=QH^{1/2}(\xi-c)\)，其中 \(Q\) 为固定的平面转动，取随时连续的正交世界框 \((e_1,e_2,n)\) 及
\[
 Y_t=c_t+u e_1+\int_0^v[\cos\theta_t(s)e_2+\sin\theta_t(s)n]\,ds,
 \quad\theta_t(s)=a_ts+b_ts^2/2.
\]
其中 \(c_t\) 为实际中心向量。整开芯第一形仍恰为 \(H\)，主率为 \(0\) 与按法向取号的 \(a_t+b_tv\)；距离盘心的弦不超过 \(\sqrt{u^2+v^2}\)。取固定有效半长 \(L\) 并施 \(|a_t|+L|b_t|\le .96/r\)，则各时芯上均付清两号焦界，且原初径上界的证明仍适用。两曲率系数从真实位置及法向斜率选取，时间结点间线性插值，所有时间用同一材料方向。过渡、整球法足及两宏仍须独立实价。平芯末场及复核所需归档 SHA256 为 5466db5a6eba51278c4d9aa9e4303ed7cb0df23dee000b1aa1d56ec1bdbd3476。[等距弯曲开盘和真两喷](../scripts/r940_fit_common_intrinsic_hu_disks_with_bounded_variable_cylinder_curvature_to_the_returned_two_caps.py)。

### 一张公共径向接合函数的精确速度与加速度窗

若每时的旧盘为 \(X_t\)，拟接入的盘为 \(P_t\)，令 \(D_t=P_t-X_t\)。各时严格采用同一标量 \(h(s)\) 定义 \(Y_t=X_t+hD_t\)，其中 \(s=|\xi-c|^2/H^2\) 为同一材料函数。初面同样按此公式改变，其真实第一形就是全时对比张量。固定非临界圈的一足，取材料方向 \(e,v\) 满足 \(ds(e)=0,ds(v)=1\)。在给定 \(h\) 后，\(dY_t(e)\) 与速度无关而 \(dY_t(v)=dX_t(v)+h\,dD_t(v)+h'D_t\)。因此对每个时刻的两张 Loewner 差矩阵，切向项为常数、混合项对 \(h'\) 仿射、径向项至多二次。两条对角与行列式非负恰好判定两号张量窗，均是至多二次的实不等式，包括切向项为零的退化情形。对全部时间、同一圈全部角度取交，才是共用同一个 \(h'\) 的速度窗。

给定 \(h,h'\) 后，法向 \(N\) 和第一形均已知。把 \(h''=0\) 时按真位置链式公式得到的二形记为 \(B\)。一般二形恰是 \(B+h''(N\cdot D_t)ds^2\)。故两个厚度铅笔 \(G_t\pm r[B+h''(N\cdot D_t)ds^2]\) 对 \(h''\) 是秩一仿射更新，精确允许集为公共闭区间，或为空、半无限或全直线。切向对角严格为正时，径向下界是混合项平方除以切向项；切向对角为零时混合项须为零，再判径向项。此判据要同时覆盖全部材足与所有时刻。它可以区分两种真实坏点：坡度已致切向铅笔不正的足，单改 \(h''\) 无法修复；其余足的共同区间若非空，则在该圈可用一个加速度同时修正相应主率。各圈的选择还须积分成同一 \(C^2\) 函数并满足芯和外领的六个端迹。非局部法弦单独检验。

实际接合在 \(s\le .33^2\) 为常数、\(s\ge1\) 为零，中间用五次 B 样条并在归一化环上插入六个简单内结。首三个系数相同、末三个为零，使两个接缝各自保住两阶材料导数；全部系数在 \([0,1]\) 内，故上一节对初径的凸混估计继续成立。原五次截断逐结插入后精确包含在这组选择中。对每个当前变形，用同一材料足在各个真实时刻的两矩阵迹和行列式构造四个二次不等式，并交全部速度区间。两个焦铅笔则逐时取同一个加速度区间的交。程序分别记录速度窗为空、加速度窗为空及当前加速度偏离非空窗的情况；这是实际离散圈点的诊断。每个候选的全帽仍与其自身的初面独立比较。[共同径向接合的实物求解与复价](../scripts/r940_choose_one_clamped_material_profile_for_every_hu_time_by_its_exact_velocity_and_acceleration_windows.py)。

弯曲开芯的位置积分也有一个与第一形检查独立的误差估计。写 \(f(z)=\exp(i[a_tvz+b_t v^2z^2/2])\)，在 \(|z|=R>1\) 上有 \(|f|\le M=\exp[(.96|v|/r)\max(R,R^2/2)]\)。以圆周 Cauchy 界截到63次，32点正权 Gauss 公式对该多项式精确，故在精确节点权重下积分和求积的弦位置误差至多为 \(2|v|M R^{-64}/(1-1/R)\)。例如在 \(r\ge .27\)、\(|v|\le1.34999\) 时取 \(R=3\) 得小于 \(3.1\times10^{-21}\)。工作格仍用浮点节点和权重，表中的数值按各自独立网记录。

第一批可弯开芯在同一固定五次截断下，所有逐盘选出的附加倍率均为零。保留下来的实际世界仍是前一批最大盘增益 .152472 的双帽，其新独网三项Gram峰为2.503360075，焦比4.219673807，普通法弦比3.995395572，硬口比1.237696909，两种刚姿计算值为 .744335752 与1.060236867。在所有盘强制装入整个弯芯时，初张量最大改变4.019048239，独谱57.38769792、焦比1889103.61、普通法弦比5640.68；精确开芯之外的实体过渡再次失效。新的七个公共样条系数以保存的零附加倍率物为物理起点，另从全开芯端迹出发测试自由过渡。强装的失败位置不充当合格父面。复原实际时变曲率、盘方向和两端位置所需归档 SHA256 为 450d7689baccd3dd3837abe2996b87f2371f8cb0649c8ec5e8b01c87117fc0bb。

### 同一非零曲率度量的活动主向与可调两主率开盘

在固定材料直角坐标 \(w=H^{1/2}(\xi-c)\) 的半径 \(L\) 圆盘上取曲率为 \(K\ne0\) 的标准正规坐标度量 \(d\rho^2+S_K(\rho)^2d\theta^2\)。这里 \(S_K(0)=0,S_K'(0)=1,S_K''=-KS_K\)，\(C_K=S_K'\)。在每个时刻选任材料主方向，以它为一条过盘心的测地线的方向，转为沿该线的 Fermi 坐标 \((u,v)\)：\(u\) 是有号垂距，\(v\) 是在线上的长度。圆盘度量为 \(du^2+f(u)^2dv^2, f=C_K\)。由于正规坐标盘是径向的，每时可独立改变选取的主轴而在同一材标上保留全部第一形。取 \(K>0\) 时 \(\sqrt K L<\pi/2\) 以使用单值 Fermi 图。

在随时的真实正交架 \(e_u,e_v,n\) 和中心 \(b\) 上，对 \(\lambda>0\)、固定符号 \(\sigma\) 取
\[
 P=b+e_u\int_0^u\sqrt{1-\lambda^2 f'(s)^2}\,ds
 +e_v\lambda f(u)\sin(v/\lambda)+\sigma n\lambda[1-f(u)\cos(v/\lambda)].
\]
直接微分给出所述公共度量。中心两主率为 \(\sigma K\lambda,\sigma/\lambda\)。在整盘上，纬向主率的平方为 \(K+(\lambda^{-2}-K)/f^2\)，另一主率由两者乘积 \(K\) 给出。这用到 \(f'^2=K(1-f^2)\)。设 \(k_c=.95/r\)、\(m=|K|/k_c\)。为使整个开盘正则并满足 \(|k_i|\le k_c\)，只需在同一时刻令 \(a^2=\lambda^{-2}\) 落入两个闭区间的交
\[
 [m^2,k_c^2]\ \cap\ [K+f(L)^2(m^2-K),\ K+f(L)^2(k_c^2-K)].
\]
因为 \(|u|\le L\)，且 \(1/f^2\) 在 \([0,L]\) 上单调，上述两端控制所有中间纬圈。\(m>0\) 也保证积分中的根严格正。\(K<0\) 时可取正、负主率同存；\(K>0\) 时在整条连续物理时间上固定 \(\sigma\)。盘心到任一点的世界弦长至多为原材料正规径 \(|w|\)，所以前述初径球预算同样适用。该公式释放了第二个非零主率和可旋转的主轴，所得实际过渡环仍由同一个全时接合函数、全部三Gram与法足试价。


七个径向样条系数已经在各盘独立改变，并按同一时刻所有材足共同取值。在新的独立网，以原双帽自身初面为对照，原接合的全谱峰为2.503360218，焦比4.219673805，普通法弦比4.16329。两个非零接合得到的（全谱峰，焦比）分别为（2.650263678，6.76421105）及（2.707761956，6.37074421）。强制启用整个开芯时为（8.81352544，725538.65）。三个物的正刚姿见证上界在所用有限坐标上分别约为 .74433142、.74445540（两个非零接合）及 .76616236（强制芯）。这些有限姿态的上界尚未涵盖未采样的材料点。保留的整世界对应第一行。恢复非零曲率开盘所用真实公共接合系数的归档校验值为 514e8ab2576d308122680110cbc82d41d5c9694417c4900ddaf0ed5c9262d66b。正曲率标准盘参见[双矩与活动正极盘](R940-two-moments-join-the-exact-moving-belt-to-moving-positive-pole-disks-with-codazzi-exact-everywhere.md)；此处同一正规坐标的自由主轴也用于双曲开芯。

### 用初端有厚度的反足三角网覆盖全部未知材料

设两端的材标球嵌入为 \(F_0,F_1\)，初面关于原点中心对称，参数反足作用 \(j\) 与该中心反射对应，且其初端 reach 至少为 \(r\)。假设一切实际材料路的末端长度至多为初端的 \(\kappa\) 倍；两端各自与同一度量相差 \(\epsilon\) 时可取 \(\kappa=\sqrt{(1+\epsilon)/(1-\epsilon)}\)。在一部分材料域保留初面本身，在其余部分造连续反足等变的几何插值 \(K:S^2\to\mathbb R^3\)。每个插值片 \(T\) 有一组真初标 \(a_i=F_0(p_i)\)，每个 \(y\in K(T)\) 距其中某个 \(a_i\) 至多 \(h_T<r\)。对应末标记为 \(b_i=F_1(p_i)\)。

最近点投影 \(P_0K\) 有定义，且与反足交换。经 \(F_0^{-1}\) 拉回得一个奇球映射。它的模2度为1，故投影覆盖整个初面。这一步不要求初三角形本身是曲面的仿射坐标图。令 \(x=P_0(y)\)，\(v=|x-y|\)。若 \(a\) 是任一满足 \(|y-a|\le h\) 的真初标，两号滚珠在法向 \(y-x\) 上给
\[
 |x-a|^2(1-v/r)\le h^2-v^2.
\]
对 \(0\le v\le h<r\) 取最大，得到 \(|x-a|^2\le2r(r-\sqrt{r^2-h^2})\)。故闭面真内距 \(d_0(x,a)\le 2r\arcsin(|x-a|/(2r))\le r\arcsin(h/r)\)。于是任一固定全局刚姿 \(Q\) 给出
\[
 \sup_{p}|Q F_0(p)-F_1(p)|\le
 \max\left\{M_{\rm hard},\ \max_T\big[\max_{i\in T}|Q a_i-b_i|+
 (1+\kappa)r\arcsin(h_T/r)\big]\right\}.
\]
这里 \(M_{\rm hard}\) 只用于直接保留的真硬材料域；插值域可以覆盖硬片和软片。证明只在初端投影，两端路长比较始终对同一材料标记。若 \(T\) 为三角形，顶点径 \(d_T\) 给 \(h_T\le d_T/\sqrt3\)：对任重心权 \(\lambda_i\)，到最近顶点的平方距离至多为 \(\sum_{i<j}\lambda_i\lambda_j|a_i-a_j|^2\le d_T^2/3\)。在一个端部连到真圆弧的三角条，可用端弦和整段圆弧的弓高作外包。符号上容许的全内点重补若仍保持真标、初厚度和共同度量窗，就同样满足这个上界。此处没有把有限标姿态值直接等同于整球宏变。

同一覆盖还可消去新初面本身的对称假设。令名义的 \(K\) 为奇映射，且所有插值点均有 \(|K|>\operatorname{dist}(K,S_0)\)，名义硬片亦避开原点。则 \(K/|K|\) 仍具有奇度，\(K\) 到 \(P_0K\) 的直线同伦避开原点。若投影漏掉初面的一点，它经去点球面分解，其径向映射的二阶同调为零。即使原点位于 \(S_0\) 但没有位于投影像中，投影像的同调论证亦须把所有映到原点的点删掉：若 \(0\in S_0\)，投影像与该点不交，整个 \(S_0\setminus\{0\}\) 已可作相应分解。于是奇度迫原点避开 \(S_0\) 并迫投影满射。若端标各自可动至多 \(\eta\)，把插值改为真初标的仿射网，并核它与名义网的直线同伦均避开原点，就能同样使用。因此南北端标小量独立移动也适用。

两端均有 reach 至少 \(r\) 时，在每个真初三角形内可把误差从一次改为二次。记 \(y=\sum\lambda_i a_i,\ x=P_0(y)\)，\(v=|x-y|\)，\(d\) 为该面三顶点弦径，\(V=\sum_{i<j}\lambda_i\lambda_j|a_i-a_j|^2\le d^2/3\)。当 \(d^2/3<r^2\) 时，面片距真初面小于 \(r\)。把同一初滚珠不等式对所有顶点加权，得到
\[
 2rv\le\sum_i\lambda_i|a_i-x|^2=V+v^2,\qquad
 v\le v_*:=r-\sqrt{r^2-d^2/3}.
\]
设 \(z=(d+v_*)/(2r)<1\)，\(C=\kappa\arcsin(z)/z\)，\(\gamma=\sin(d/(2\kappa r))/(d/(2r))\)，在零处用连续值。由初端弦弧界和同一路的双向 \(\kappa\) 长度比较，对 \(X=F_1(F_0^{-1}(x))\) 有 \(|X-b_i|\le C|x-a_i|\)。对每对末端真标，若末弦短于 \(2r\)，它的真内距不超过相应圆弧，且至少是初弦的 \(1/\kappa\)。末弦长于等于 \(2r\) 时相同下界直接成立。由 \(\sin(s)/s\) 在所用区间单调，两个情形均给 \(|b_i-b_j|\ge\gamma|a_i-a_j|\)。令 \(y_1=\sum_i\lambda_i b_i\)。再次用加权方差恒等式，
\[
 |X-y_1|^2\le C^2v_*^2+(C^2-\gamma^2)d^2/3 .
\]
故任给的固定刚姿 \(Q\) 在该投影材料点上的误差至多为
\[
 \max_i|Qa_i-b_i|+v_*+
 \sqrt{C^2v_*^2+(C^2-\gamma^2)d^2/3}.
\]
当 \(\kappa=1\) 且 \(d/r\) 小时附加项为 \(O(d^2/r)\)，不要求三角形的最小角有统一下界。两端各许相对固定 \(g\) 有 \(\epsilon\) 误差时，附加项为 \(O(d^2/r+\sqrt{\epsilon}\,d)\)。此式是给可能满足双端厚度和双向路长的真实补面的必要门，不能把未经定价的原始薄面本身视为满足这些假设。

12个实际盘的最优共用曲率均为负，介于 \(-4.603339\) 与 \(-.2097793\)。在新独网，保留物的（全谱，焦比，普通法弦比）为（2.503360075，4.227189386，3.970553186）。两种非零接合分别为（2.912945762，6.347287535，4.697674262）与（2.850695504，4.967848054，4.326771885）。强装改变初张量达22.01543，且焦比超过 \(1.67\times10^6\)。

在12处补片支撑外，末时材足 \((r,u/2\pi)=(.8977627118644068,.4270833333333333)\) 有一个不受任何盘内选择影响的方向 \((-1000000,-689836)\)。其两端实切向量各分量取独立半宽 \(10^{-10}\) 的输入窗后，下侧有理数
\[
\frac{7136119800997568166437860410817792771156308859482654736328125}
{3210940961478615155475671770257815488528105439209026866600292}>2.22243880
\]
已为该方向相对初面谱误差的下界。在另一个同样未触及的材足 \((.3693333333333334,.6927083333333334)\) 测得焦比3.62857619。故保留所给盘外切向数据的建设支必须另放开盘外实体或材料对应。上述有理判断针对记录的切向输入窗；浮点物形重建本身另有精度问题。保存曲率、方向、接合和窗中心的输入归档 SHA256 为 b3f753b02946d91b764245e76cdc7afb746f678d2ed4165178988075ae487307。[真实12盘及全部未触及材域](../scripts/r940_install_nonzero_common_gaussian_curvature_disks_with_moving_real_principal_frames_on_both_hu_caps.py)。

[带整数向外取整的端点网检验](../scripts/r940_cover_every_material_point_of_a_thick_hu_completion_by_one_antipodal_dyadic_endpoint_mesh_and_a_common_rigid_pose.py)。


### 双坡缓帽的整球材料位移上界与必须改变的具体两足

取实际保留的末件（12个负曲率开芯本轮附加倍率为零），以97个径位、每圈192个真实末标重建首末坐标并在 \(2^{-27}\) 格上定标。每个坐标分量还许独立误差 \(2/2^{27}\)，程序在欧氏长度计算采用 \(5/2^{27}\) 的向外预算。每个半球有37054个真初标三角形，首圈直接从一个真首圈顶点作扇，外圈以水平投影接到真固定圆口；外圈绕数为1。标网和候选补面对原点的径向同伦余量在软片上超过 .26999999，因而南北补面的端点标可各自独立变动。以下结论针对这些真实复算所给的字面有限端标窗，复算器的浮点坐标尚未给出其相对理想连续解析输入的逐点区间误差。

记 \(\Delta(t)=\min_{A\in E(3)}\max_p|F_t(p)-AF_0(p)|\)。若两端都有 \(r=.27\) 的法管且满足同一度量的1ppm窗，以罗德里格斯参数 \((-3797955,-295763,-105386)/10^8\) 给出的一个正刚姿同时覆盖整球。初网对真标的最大覆盖半径为 .02135405。一次弦弧余给全材料位移至多 .76465043，两端方差余给
\[
   \Delta(1)\ \le\ 99978017/2^{27}<.744894274.
\]
保持整硬带与真实初径下界 \(D_0\ge2.70\) 时，若两端每个软标又各自独立移动至多 .0274999886，仍有
\[
   \Delta(1)\ \le\ 108715765/2^{27}<.809995570<.3D_0.
\]
课题定义取 \(\delta_{\rm mat}=\max_{0\le t\le1}\Delta(t)\)。上述数值控制指定末时所有材料点；其他中时仍可能承担宏变。以下两足的长度冲突直接约束该固定端点对能否同时满足共度量和厚度，因此也约束任何必须经过这两端的连续族。

另有两个真实标签：上帽扁平索引5930与下帽反足索引6646（索引 \(192i+j\)，完整径位数组随下列输入归档）。初弦至少 \(214081514/2^{27}>1.59503157\)，末弦至多 \(57368880/2^{27}<.42743147\)。若四个端点都移动不超过 \(\eta\)，初弦仍至少 \(1.59503157-2\eta\)。对 \(\eta\le .057\)，它仍超过 \(.27\pi\sqrt{1.000001/.999999}\)。故在相同材路的双向长度窗和末端真管下，新末弦必至少为 .54，否则弦弧界会迫新末内距小于 \(.27\pi\)。由此
\[
 \eta\ \ge\ \tfrac12(.54-57368880/2^{27})>.0562842679 .
\]
若初面完全固定，这个下界只由两个末端位置支付。此改善直接利用初弦超过真半圆阈值，强于程序保守地在1.5弧度截住正弦所得的 .0555798783。下一实际变形必须覆盖这两个足所在的大片材域或改变它们的材料对应。

有限坐标文件 SHA256 为 8f7a556bee5e3c974d623f5d62903a8d9e3337ecd488f67e2f938d8a3d23fcc2，含坐标和逐面核验摘要的归档 SHA256 为 4b6867fb436bad9bfcb7a90783ea98b53c4c4d09cbbda54754e5ae92f751a861。


### 从真实对跖短弦重建整张共享大芯

设 \(X_t\) 是上一真实世界，\(s(t)=3t^2-2t^3\)。取围住上述两足所在径位的固定材料圆盘，以五次函数 \(\chi(r)\) 从内圆的1接到真口内的0，两端各保两阶导。选择实际正旋转 \(R_t=\exp(s(t)\log R)\)、位移 \(c\)、单位向量 \(v\)、幅度 \(\alpha\) 和固定混合量 \(\lambda\in[0,1]\)，定义整个上帽为
\[
 Y_t=X_t+\chi\{\lambda[R_tX_0+s(t)c-X_t]+\alpha s(t)v\}.
\]
下帽取其原材反足的中心反射，硬口及硬带保持原来的实际位置。每个候选初面都恰为旧 \(X_0\)。当 \(\lambda=1\) 时，内圆在全部物理时间严格做刚体运动，三项第一形完全保持。其余过渡区、局部焦点、两足和真实宏变均重新定价。

固定内圆、旋转和 \(\lambda\)。对一对跨帽真标，设未加 \(\alpha\) 的端弦为 \(d\)，两足截断值之和为 \(w\)。若初弦长大于 \(\kappa\pi r_{\rm tube}\)，新末弦必须至少为 \(2r_{\rm tube}\)。沿同一世界方向 \(v\) 的整个幅度窗由
\[
      |d+\alpha wv|^2\ \ge\ 4r_{\rm tube}^2
\]
给出。每对至多删去一个开区间，需要对真实足组共同保留全部剩余分支。计算先把上一节强迫至少 .0562842679 位移的真实短弦纳入，再取真实初弦足够长的邻近跨帽对。若所选射线不能同时满足全组，则单独记录是否满足原反例及其余足的最大欠量。用两种刚姿上的正权材标择向后，把各候选装进全时间、全张帽的两喷；中时也检查实际标记下界。这个建设步骤允许改动原冲突的两足，完整度量和管须重新检验。

[完整径向大芯、真两端跨帽弦与全时材料位移](../scripts/r940_rebuild_the_two_hu_caps_with_a_moving_rigid_core_subject_to_the_true_opposite_label_chord_and_two_signed_poses.py)。


此次从实际跨帽反例作出的六件完整新世界均保留同一初面。在19个物理时刻及192个角位的独立复算上，第3件把原先的真实末弦 .4274313844 改成 .5571622393，两标最大移动 .0771649557。全时最大谱误差从2.503360218降至2.421989373，跨帽异号比由1.324166787降至1.001415054；焦比与普通法弦比分别升至4.651135464和4.509503453。两种刚姿的加权材标下界在同一时刻同时达到 .683425205。第1件在整块内芯上精确保全部三Gram，已测双签下界 .918825550，跨帽比却达554.631653，过渡焦比28.416911。第2件各为 .968646628、570.866178 和11.138679。因跨帽两足或局部曲率失效，这两件只能用于判断宏材料方向。真正共同度量、完整法管及参数固定后的精化均未达到。保留六组实际选择、全部材料足及各时实价的输入归档 SHA256 为 544db98f7783d5ab7ce6d36a27f40bd838ed92347a9b05678f392af2dbf5aa89。

### 由真弦三角张量构造整面光滑材料配准的充分条件

同一有限网也有正向用途。给定一族真实 \(C^2\) 嵌入 \(S_t=F_t(M)\)，沿时在其上连续选择同一抽象三角网的所有顶点。各时用真实顶点构成平面弦三角，再以最近点投到各自真面，所得映射记为 \(C_t\)。假定 \(S_t\) 的真管半径均不小于 \(r\)，每片在该管内，且 \(C_t\) 是保向同胚。后一个条件亦可由面片投影到角点的一侧微分始终非退化且与整体定向一致、以及全局度1核验：面内和边上局部度为1，顶点的有向边射线依次转过 \((0,\pi)\)，绕数为正。所有可能的原像局部度均为正，总度1迫各点恰有一个原像。该定向检验排除边片折回。

取一片弦径 \(d\)，边矩阵 \(E=[a_1-a_0,\ a_2-a_0]\) 的最小奇值 \(\sigma>0\)，令 \(v_*=r-\sqrt{r^2-d^2/3}\)。上一节的加权初滚珠界给弦片任点离其投影至多 \(v_*\)。投影点的单位法 \(n\) 满足
\[
 \|E^\top n\|\le\sqrt2(d+v_*)^2/r,\qquad
 c=\sqrt{1-\left[\sqrt2(d+v_*)^2/(r\sigma)\right]^2}>0 ,
\]
其中第二式作为实际充分门检查。即投影真切面与弦面之法夹角余弦绝对值至少为 \(c\)。最近点微分是先正交投影到真切面，再作用 \((I-sS)^{-1}\)，其中 \(s\) 为有号偏距，\(|s|\le v_*\)。故弦面到真面的切微分奇值在 \([l,u]=[c/(1+v_*/r),1/(1-v_*/r)]\)。首末两片的弦面张量记为 \(H_0=E_0^\top E_0,\ H_t=E_t^\top E_t\)。初真面诱导度量的同一材标下，分片配准 \(C_t C_0^{-1}\) 的两个谱端落在
\[
 \left[(l_t/u_0)^2\lambda_{\min}(H_0^{-1}H_t),\
       (u_t/l_0)^2\lambda_{\max}(H_0^{-1}H_t)\right].
\]
这只需每时三条真实边长及各自的厚度和定向条件。等式标记 \(u\) 在本段是微分上界。越近细长退化片，\(\sigma\) 的实价越重要。允许用真实法向和外包直接改进上述角度估计。

给定 \(e<1\)，若带在该配准各片的初真材正交架上均落入 \([1-e,1+e]\)，则可以把整时的分片材图平滑为真实 \(C^2\) 的闭面配准，并控制全部空间、时间误差。具体地，令 \(m\) 为最大顶点面数，令 \(D=\lfloor m/2\rfloor\sqrt5\,e/\sqrt{1-e}\)，要求 \(1-e-D^2/2>0\)。对任意 \(\eta>0\) 可将新谱控制于
\[
 [1-e-D^2/2-\eta,\ 1+e+\eta].
\]
因此完成标准的两侧1ppm需给边、顶点及平滑余量留出真实裕量。

在相邻两面的一条边上，两侧保向微分 \(A,B\) 的第一柱（取单位边切向）相同，记为 \(w\)。第二柱在 \((w/|w|,Jw/|w|)\) 框中，第一分量绝对值至多 \(e/\sqrt{1-e}\)；第二分量至少 \(\sqrt{1-e}\)，这是将第二源向加上边切向的任意倍数后取最小所得，且至多 \(\sqrt{1+e}\)。故 \(\|A-B\|\le \sqrt5 e/\sqrt{1-e}\)。在顶点取每张片的角点单侧一喷，沿关联面环较短一侧传递，全部单侧一喷直径至多 \(D\)。对它们任一凸平均 \(\bar A=\sum w_iA_i\)，恒等式
\[
 \bar A^\top\bar A=\sum w_i A_i^\top A_i-
 \tfrac12\sum_{i,j}w_iw_j(A_i-A_j)^\top(A_i-A_j)
\]
给所述下侧的二阶损失和原上侧界。

为得到实际的空间平滑，先把 \(C_tC_0^{-1}\) 用原 \(F_0,F_t\) 表到固定抽象光滑材料面，记图为 \(u_t\)，于是 \(u_0=\mathrm{id}\)。取该材料面的一个光滑辅助嵌入 \(\iota\)。在固定有限图册内用非负紧支核及单位分解平滑 \(\iota u_t-\iota\)，加回 \(\iota\) 后由光滑管投影回材料面。各片一喷到边角连续，两时的位置/两喷均连续，且分片域由初面确定，跨全部时间紧致。因此小半径平滑的一喷在任点的极限均落于该点关联单侧一喷的凸包：分割权导数的误差由位置的一致逼近趋零，图册和目标管微分在同一点的线性坐标识别下相同。上列谱余允许统一选择一次平滑半径。新图保向局部可逆并与原度1映射同伦，故为全局材料微分同胚；初时仍精确恒等。对有限个须精确保持的材料标记，可在目标材料面互离的小球内修回各标到原真实位置；整时这些标的最小分离为正，修正的 \(C^1\) 量随平滑半径趋零。该操作可用辅助测地正规坐标和固定光滑截断，随时连续。再与原 \(F_t\) 复合，得到 \(t\mapsto C^2(M,\mathbb R^3)\) 连续的族，各时物像、真实管和去标距离原样保留。这是给已付厚度与弦张量的候选的充分构造；当前双坡软标已给前节的矛盾，不能倒用此构造宣布其成功。

### 成对刚芯的全部相互法弦可消去三维转角

取同一初面上真实上芯的两点 \(x,y\) 及外单位法 \(n_x\)。若上芯位于 \(Q(x+h)\)，另一材料盘是它的中心反射 \(-Q(y+h)\)，从前一点到后一点的两号法弦窗恰为
\[
 \left|h+\tfrac12(x+y\pm r n_x)\right|\ge r/2 .
\]
展开即 \(|x+y+2h|^2\ge2r|n_x\cdot(x+y+2h)|\)。逐对保留两个次序，并排除不同材料点重合。共同度量和端部厚度另给 \(|x+y+2h|\ge2r\sin(\min(\pi/2,|x+y|/(2\kappa r)))\)。若 \(|x+y|<2r\)，还有上界 \(2\kappa r\arcsin(|x+y|/(2r))\)。整个连续运动的 \(h(t)\) 必须留在以上三维球窗内含初点的道路连通分量；有限点给必要条件。

固定 \(h\)，对硬片真点 \(b\) 与其单位法 \(n_b\)，记 \(a=x+h\)。则 \(|Qa-b|^2=|a|^2+|b|^2-2b\cdot Qa\)，两端法分子为 \(b\cdot Q n_x-a\cdot n_x\) 及 \(n_b\cdot(Qa-b)\)。故芯对硬片的两号普通足、共同度量的首末弦窗，全给同一 \(Q\in SO(3)\) 的仿射约束。固定的反足成对权重若仅在真实刚芯与硬标上取点，\(S=\sum w_i(|x_i|^2+|y_i|^2)\) 与 \(Q\) 无关，\(C=\sum w_i y_ix_i^\top\) 对 \(Q\) 仿射。给定签的所有全局刚姿均使加权残差至少为 \(d^2\)，等价于 \((S-d^2)I_4-2K_\pm(C)\succeq0\)，其中 \(K_\pm\) 为该签的四元数迹二次型。反足权重使两组质心均为零。该消元不曾为补面的过渡、极点或同一 \(g\) 的精化代付。

实际续接在第3件和第1件上，用同一整芯的三转、三移及过渡环自己的三维位置解此方向。径截断 \(\chi=1\) 的内盘接受同一刚体，\(\chi=0\) 的外口保持原两喷，中间另加 \(4\chi(1-\chi)v\)。每个有限输入均重建成真实全时两帽，并于独立经纬和中间时刻复查。

[完整芯姿与过渡环的位置六喷](../scripts/r940_reorient_the_actual_large_hu_cores_by_a_full_rigid_pose_using_opposite_rolling_balls_and_an_independent_annular_displacement.py)。


### 同时消去整片过渡网的所有未知三维顶点

固定一张有限真实材料图，边 \(e=(i,j)\) 在共同度量与初面法管条件下具有有限的末弦上界 \(U_e>0\)。边界锚的末端坐标为 \(b_a\)，图内其余位置全自由。令 \(B\) 为以 \(b_a^\top\) 为行的矩阵。下列条件与存在同一组三维位置、使所有 \(|y_i-y_j|\le U_e\) 等价：
\[
 \operatorname{tr}(B^\top S_\lambda B)\le\sum_e\lambda_e U_e^2
 \quad\hbox{对所有 }\lambda_e\ge0 .
\]
这里 \(S_\lambda=L_{AA}-L_{AI}L_{II}^{\dagger}L_{IA}\) 是权图拉普拉斯在锚上的 Schur 补。断开的无锚分量可取常值。证明可将最大边平方超量的上图集最小化；把共同上限取很大给严格可行点。非负对偶权重之和为1，每组权下三个坐标的共同最小能量是离散调和延拓的能量。其余总权由齐次性给出。锚间有效权 \(-S_{\lambda,ab}\) 非负，故左边也是锚间真实平方弦的非负组合。对给定上芯平移 \(h\)、两反射刚芯及硬带，此式仍对同一真姿态 \(Q\) 仿射。这里消去的是一整张未知位置网；下侧长度、面之间单射、连续过渡和焦界仍需分别支付。

单个内足连接一组锚时，条件化为每组 \(\omega_i\ge0,\sum_i\omega_i=1\) 的 \(\sum\omega_i U_i^2\ge\sum_{i<j}\omega_i\omega_j|b_i-b_j|^2\)。这时条件恰等于所有上界闭球有共同交点，三维的严格不可行证可以只取四个球。若有下界 \(L_i\)，对取负的 \(\omega_i\) 把其项中的 \(U_i^2\) 改成 \(L_i^2\) 仍得必要窗。所有锚共平面时可用面上未知 \(v\) 与一个标量 \(s\ge |v|^2\)，逐锚施加 \(L_i^2\le s-2v\cdot b_i+|b_i|^2\le U_i^2\)。任可行解以法向坐标 \(\pm\sqrt{s-|v|^2}\) 给真正空间位置，故上下窗在该单足情形也可精确消元。

实际验证可避开对浮点线性求解残差的假设。任选正整数导度 \(c_e\) 并把三坐标近似通量取整为 \(J_e\)；沿每个有锚分量的一片生成森林，把内点的整数散度从叶至锚逐项抵消。令 \(\partial J\) 为边尾取负、边头取正的散度，现仅在真锚非零。对任未知三维位置都严格有
\[
 2\sum_a (\partial J)_a\cdot b_a-\sum_e |J_e|^2/c_e
       \ \le\ \sum_e c_e|y_j-y_i|^2 .
\]
左端若严格超过 \(\sum c_e U_e^2\)，这些锚便没有任何满足全部上窗的三维过渡顶点。真实原始弦长 \(d<2r\) 时取 \(U=2r\kappa\arcsin(d/(2r))\)，以有理级数的一侧余项和逐项向上整数取整计算 \(U^2\)。所有不等式均针对明示的端点坐标窗；产生这些数值坐标的理想连续世界尚须另核。若初面亦释放，\((2r\kappa\arcsin(|v|/(2r)))^2\) 在 \(|v|<2r\) 内对初弦向量凸，可用其仿射下切得到兼容移动初锚的保守有限步。

[真实材料网、整数散度校正及单边有理弧长](../scripts/r940_eliminate_every_free_hu_annular_vertex_by_an_equilibrated_exact_three_coordinate_chord_network.py)。
