# Retaining both motions while releasing every individual witness position

For the three strictly positive material weights in each [eccentric sphere certificate](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md), let \(A=[x_1-x_0,\ x_2-x_0]\), \(B=[y_1-y_0,\ y_2-y_0]\), and let \(W=\operatorname{diag}(w_1,w_2)-(w_1,w_2)^T(w_1,w_2)\), where \(w_0+w_1+w_2=1\). The best weighted mean squared displacement after arbitrary global orthogonal transformation and translation is
\[
 \operatorname{tr}(W A^TA)+\operatorname{tr}(W B^TB)-2\|A W B^T\|_* .
\]
Its square root bounds the maximum marked displacement modulo the same group from below.

Fix **any** positive definite symmetric \(2\times2\) matrix \(H\). Applying the squared Frobenius inequality to \(AWH^{-1/2}\) and \(BH^{1/2}\), after the optimal spatial orthogonal fit, shows that the marked displacement squared is at least
\[
 K+\operatorname{tr}(C B^TB),\qquad
 K=\operatorname{tr}[(W-WH^{-1}W)A^TA],\quad C=W-H.
\]
This is a global lower support as the terminal position triangle varies. It is tight at any nondegenerate prescribed triangle \(B_*\) by solving \(H(B_*^TB_*)H=W(A^TA)W\). A nearby rational \(H\) retains rigorous validity, including at degenerate future triangles. The positivity of \(H\) and the two signed margins can be checked with exact interval arithmetic; no matrix square root is needed in that verification.

The variable term is \(\sum_b c_b|D_b|^2\) for the three labelled terminal chords \(D_{10},D_{20},D_{12}\), where
\[
 (c_{10},c_{20},c_{12})=(C_{11}+C_{12},\ C_{22}+C_{12},\ -C_{12}) .
\]
At any chosen trial chords \(D_b^*\), replace each term with \(c_b>0\) by \(c_b(2D_b^*\cdot D_b-|D_b^*|^2)\); retain every nonpositive term exactly as a negative quadratic. The resulting concave expression is still a global lower bound. Its superlevel set at \((.3D_{\rm upper})^2\) is convex in all Cartesian material positions. It is a second-order-cone representable constraint on any affine update of those positions. For a finite nonlinear shape change the actual terminal coordinates can be tested directly against the same global quadratic. In particular both exterior anchors as well as the moving marked nose point can change location and orientation.

Independently fix any vector \(e\) of norm at most one and insist that \(e\cdot(y_j-y_i)>D_{\rm upper}+2\gamma\) for the two endpoints of the unmarked diameter witness. This yields \(\delta_E>\gamma\) against all spatial rigid transformations because the initial complete surface has diameter no greater than \(D_{\rm upper}\). It releases the remaining two endpoint positions as well. Together these two sufficient inequalities replace five fixed three-dimensional positions. The same terminal time and the same initial induced metric and diameter enter both. Competing isometry and reach conditions remain independent. A prior obstruction that assumed the complete collar or a chosen point is spatially fixed does not automatically apply after this release.

## A complete rolling family with all five witness positions free

Use the first body in [the three full rolling spheres](R940-three-closed-rolling-spheres-with-a-clamped-oscillatory-opening-pass-the-whole-diameter-reach-and-both-motion-tests.md). The reference remains its actual initial metric. Keep its genuine smooth time-dependent image as the starting surface at every time. On the vertical circular cylinder use a material height coordinate whose speed stays positive. For its initial axial length \(L=1.225\), write \(v\in[0,1]\) for the normalized original axial position and take a smooth transition \(J\) from 0 to 1 with \(J'=0\) near the ends or vanishing through second order there, and \(0\le J'\le1/(1-.075)\). Replace the height by \(Lv-.96tJ(v)\) relative to its original lower endpoint and the bearing by \(u-2.38tJ(v)\). The axial derivative is strictly positive. Both sides join the physical identity below or the rigid yaw and vertical translation above. The spatial images and every rolling sphere of the original family are therefore retained. This material choice is the identity at time zero.

The cylinder loses exactly \(2\pi a(.96)t\) in area and the remaining pieces retain their area. An additional physical degree of freedom removes this deficit at every time. Dilate the entire spatial sphere by
\[
 \lambda(t)=\sqrt{\frac{A_0}{A_0-2\pi a(.96)t}} .
\]
Its true total area is then exactly \(A_0\), its initial map is unchanged, and its reach increases by the factor \(\lambda(t)\). All five terminal points undergo this dilation. The finite test re-evaluates the same rational witness directly on their new interval positions. For example, if \(c_j\) are the three signed edge coefficients and \(C_0\) is the initial constant, the new test is \(C_0+\lambda(1)^2\sum c_j|d_j|^2\), with the new diameter support \(\lambda(1)e\cdot(P-Q)\). The required thresholds use the original initial diameter.

Here \(A_0/(2\pi)\) is the sum of the two planar sheets \(b^2-r_0^2/2\), the integral of the radius times meridian arclength on each rolled cap, the flare and the terminal nose, the tail integral \(\int_{r_1}^{r_0}\rho\sqrt{1+q(\rho)^2}\,d\rho\), and \(a\) times the total circular-cylinder and bent-spine lengths. The signed angular part of the bent-cylinder axial speed has mean zero. For a directed enclosure of the tail, bound \(|q|\le1/64\). On each remaining curved generator, a coordinate projection of a unit-speed path is 1-Lipschitz. The hull of the two interval endpoint values widened by half the segment arclength encloses the whole segment and gives a two-sided integral enclosure.

Now move the entire area-corrected sphere, including the original exterior, both cap points and both diameter witnesses. A basic change is \(\Psi(y)=y+V(y)\), where
\[
 V(y)=\sum_j d_j(1-|y-c_j|^2/R_j^2)_+^4 .
\]
For the scalar kernel the gradient norm is at most \(2/R_j\), and the operator norm of its Hessian is at most \(8/R_j^2\). In the radial and tangential directions the scaled Hessian eigenvalues are \(-8(1-u)^2(1-7u)\) and \(-8(1-u)^3\), with \(u=|y-c_j|^2/R_j^2\le1\); the radial expression has magnitude at most 8. Thus
\[
 \alpha=2\sum_j\|d_j\|_1/R_j,\qquad b=8\sum_j\|d_j\|_1/R_j^2
\]
are global bounds on the first and second differentials. When \(\alpha<1\), the inverse exists everywhere by contraction and is smooth enough for the two-jet calculation.

For a closed embedded reference with reciprocal reach at most \(K\), use the ordered normal-chord inequality \(2|N_i\cdot(Y_j-Y_i)|\le K|Y_j-Y_i|^2\). Taylor's formula at \(i\), the new normal proportional to \(D\Psi_i^{-T}N_i\), and \(|\Psi(Y_j)-\Psi(Y_i)|\ge(1-\alpha)|Y_j-Y_i|\) give the global bound
\[
 K_{\rm new}\le\frac{(1+\alpha)K+b}{(1-\alpha)^2}.
\]
A finite composition has an affine upper bound \(A K+B\). Scaling stored coefficients continuously from zero to any selected values only reduces the upper bounds used here. For a field with a larger differential one can repeat \(y\mapsto y+V(y)/n\) with a suitable fixed integer \(n\). The resulting composition is the actual geometric change.

Let each time station use a complete new ambient composition, whose stored coefficient arrays give \(A+B<1007/1000\). To connect two neighboring stations, apply the earlier composition at amplitude \(1-s\), then the later at amplitude \(s\), to the original moving surface at the current time. At the first station take the identity. Because \(A\ge1\), \(B\ge0\), the reciprocal reach along this entire path is at most \((1007/1000)^2\), which is strictly less than \(1/.9854\). The original body has \(D_0\le9.853836482\), so this covers its required tubular radius throughout. The path is continuous in the spatial \(C^2\) topology at shared time stations as well. This construction permits every material point to move, preserves the original \(D_0\) and \(g_0\), and covers the body through its poles.

At the terminal frame evaluate the same sequence of compact changes on outward intervals for the five witness positions. Evaluate the three signed chord terms and the diameter halfspace using those intervals. Positive margins certify both motions for this exact terminal surface. An additional ambient perturbation can change the exact area; its three material coefficients must be measured again. The metric still needs the three actual Gram coefficients throughout the same family. The preceding tube argument gives no metric error bound.

## Three complete equal-area rolling families

Run 47613313367, job 145967717364, evaluated the true spatial positions of the same five labels after the whole-surface dilation. For each sphere the true initial area was enclosed using 156 meridian intervals with order-36 directed trigonometric integrals at the retained nodes. The exact area identity defines the entire family. The interval width below bounds the evaluation of its scale.

| Initial case | True terminal scale | Squared material margin | Terminal diameter minus initial diameter upper bound |
|---|---:|---:|---:|
| 24 | [1.0141340420, 1.0142035503] | >0.17039039 | >1.11330637 |
| 44 | [1.0138337873, 1.0139003675] | >0.16585064 | >1.11905619 |
| 40 | [1.0138337873, 1.0139003675] | >0.17536330 | >1.15154956 |

The displayed scale intervals are decimal summaries; the outward endpoints are recorded in the artifact. In each case \(\operatorname{area}(F_t)=\operatorname{area}(F_0)\) exactly for every \(t\), \(\operatorname{reach}(F_t)\ge\lambda(t)\ge1\) and the original initial diameter is below 10. At the very same terminal time the material distance exceeds \(.3D_0\) and the unmarked distance is at least half the last column. The reference metric remains the true induced initial metric. Total area alone does not verify the pointwise Gram inequalities or fixed-instance refinement.

Artifact 15972815364, 1,843 bytes, SHA-256 `6d6303619d3a881356e7277cac125708003d0d5ea17040e2fb5959e320a80af6`, stores the two-by-two rational dual, the exact five label IDs and the five directed terminal coordinate boxes in `three-rigid-invariant-spatial-motion-budgets.json`. The corresponding implementation is `scripts/r940_replace_the_five_fixed_motion_witnesses_with_one_rigid_invariant_quadratic_and_one_diameter_halfspace_on_the_actual_closed_spheres.py`.

## Actual full-space steps with movable shell and nose

Run 47613576367, job 145968529636, used the first complete equal-area family. At times .035, .15, .5 and 1 the new spatial maps altered both the formerly fixed exterior and the upper assembly. The cotangent and ordered-ball derivatives were tested against actual spatial Taylor jets. Twenty updates were accepted across those four geometries. Each proposal was inspected on independent material layouts, including the lower disk, eccentric annulus and complete upper handle. The peak spectral errors on the second layout changed from 0.106571 to 0.0697739, 0.397826 to 0.349649, 1.43142 to 1.34599, 5.00195 to 4.66527 in time order. The terminal peak principal curvature from the two layouts was below 1.01302 and the sampled ordered normal balls passed. These finite observations do not certify the full-size candidate's exact reach or shared metric.

Each actual spatial coefficient was also rescaled in a separately retained whole-time certificate. At all four nodes the directed reciprocal-reach factor was less than 1.007. The theorem on consecutive ambient compositions above gives reach greater than .9854 throughout the complete new motion. The terminal rescaling fraction was .0006173551082611084. The actual terminal coordinate intervals, under precisely these compact changes, gave a squared marked margin above .16929353 and the terminal diameter exceeded the initial diameter upper bound by more than 1.11330762. Its held terminal metric error was 5.00174. This is a new certified rolling family with fully released witnesses. Its spatial changes can disturb the preceding exact total-area constraint; the determinant theorem for the earlier area-corrected family does not transfer automatically.

Artifact 15972133080, 16,609,373 bytes, SHA-256 `3924b138e259bd01c7f900a845ad652abaefc2ce59eee03b19a243bf6898f58d`, contains each actual center, radius, spatial coefficient and repetition count, the exact dyadic shrunk coefficients, and the original and updated Cartesian fields.
