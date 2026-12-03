# Clamped ambient convex-combination fields preserve the genuine material diameter reserve

Let \(M\) be the unmarked compact embedded \(C^2\) carrier containing the certified ribbon \(P(s,u)=\gamma(s)+uB(s)\), \(|u|\le i=3/200\). This construction modifies a static carrier while searching for its metric. It leaves every protected label and an open ambient neighborhood of the ribbon fixed. In particular it can use larger displacements than an estimate that adds twice the maximum point motion to the original diameter.

Fix an exact grid spacing \(h>0\). For a finite subset of centers \(z_j=h j,\ j\in\mathbb Z^3\), use the nonnegative centered cardinal cubic tensor spline
\[
 B_j(x)=\prod_{d=1}^3 b_3(x_d/h-j_d),\qquad
 \operatorname{supp}B_j=z_j+[-2h,2h]^3.
\]
The full lattice is a partition of unity and all these functions are \(C^2\). Select anchors \(Y_j\) in \(\operatorname{conv}M\) and amplitudes \(0\le t_j\le1\). For \(0\le\epsilon\le1\) set
\[
 T_\epsilon(x)=x+\epsilon\sum_j t_j B_j(x)(Y_j-x).
\]
At every \(x\in M\) this is a convex combination of \(x\) and the true anchors. Hence \(T_\epsilon(M)\subset\operatorname{conv}M\) and
\(\operatorname{diam}T_\epsilon(M)\le\operatorname{diam}M\). The equality of the diameter of a bounded set and its convex hull follows by writing the difference of two convex combinations as a double convex combination of differences and applying the triangle inequality. A displacement on the free surface need not be small compared with the old material-to-diameter margin.

## Exact protection and true anchors from the existing cloud

The selected anchors here are \(Y_j=\gamma(L a_j/n)\) for integer station indices \(0\le a_j<n\), where the genuine closed core lies in \(M\). They are defined by the original Hermite specification and its certified closure root. The stored dyadic cloud represents enclosures of these world positions. If \(\hat c_\pm,\hat n_\pm\) are its centers and normals at the old two edge labels, its stored support radius is \(r\), and their uniform Euclidean errors are \(e_c,e_n\), put
\[
 \hat\gamma_a=\tfrac12[\hat c_-+\hat c_++r(\hat n_-+\hat n_+)],\qquad
 e_\gamma=e_c+r e_n .
\]
Because \(c_\pm+rn_\pm=\gamma\pm u_{\rm edge}B\), the bound \(|\hat\gamma_a-\gamma(La/n)|\le e_\gamma\) holds at every station. The rounded \(\hat\gamma_a\) are used for floating trial positions and are not asserted to belong to \(\operatorname{conv}M\). The new *analytic* deformation uses the true \(Y_j\). At an identical physical evaluation point \(x\), replacing each true anchor by the *exact dyadic* \(\hat\gamma_a\) incurs point error at most \(\epsilon e_\gamma\) by the partition of unity. Floating trial positions use a further binary64 projection \(\tilde\gamma_a\). The code bounds \(e_{\rm round}=\max_a\sum_k|\tilde\gamma_{a,k}-\hat\gamma_{a,k}|\) by converting those binary64 components back to exact rationals. Thus the actual anchor-replacement component of the position budget is \(\epsilon(e_\gamma+e_{\rm round})\) before floating evaluation of the spline itself. Existing errors in the original mesh and finite-element solution are additional.

Choose a rational margin \(\eta>0\). Retain a support cube \(K_j\) only after verifying, for every \(a\),
\[
 \operatorname{dist}(K_j,\hat\gamma_a)> i+L/(2n)+e_\gamma+\eta .
\]
For the present Hermite core, the original specification fixes the quarter-length exactly as the dyadic value in its archived field, so \(L=4h_{\rm quarter}\) is an exact rational and does not depend on the curvature-corrector root. The cloud carries that same dyadic quarter-length and its authenticated core/spec identities. If the length on a different core were only enclosed, the test would use a certified upper endpoint \(L^+\) in place of \(L\). Every label of the core is within arclength \(L/(2n)\) of a station. Since \(B\) is a unit vector, every protected point is within distance \(i+L/(2n)+e_\gamma\) of some \(\hat\gamma_a\). The displayed check proves \(\operatorname{dist}(K_j,P)>\eta\). All selected supports therefore miss the entire open \(\eta\)-neighborhood of the protected ribbon. The deformation is exactly the identity there, including every derivative. An integer bounding-box tree only accelerates this exhaustive test: a node is discarded if the squared distance from its enclosing box to \(K_j\) exceeds the rounded-up squared threshold. All remaining leaves are checked individually.

## A global diffeomorphism budget

Let \(D_* \ge \max_j(|Y_j-z_j|+2\sqrt3h)\). The spatial perturbation \(V=\sum_j t_j B_j(Y_j-x)\) is compactly supported. For the univariate cardinal splines,
\(b_3'(s)=b_2(s+1/2)-b_2(s-1/2)\). Positivity and the partition of unity of the quadratic splines give \(\sum_j|b'_3(s-j)|\le2\). The tensor product and \(|u|_2\le|u|_1\) then imply \(\sum_j|\nabla B_j(x)|\le6/h\), even after restricting to the selected supports. Differentiating \(V\) shows
\[
 \|DV\|_{\rm op}\le 1+6D_*/h=:K .
\]
It follows that \((1-\epsilon K)|x-y|\le |T_\epsilon x-T_\epsilon y|\le(1+\epsilon K)|x-y|\) globally. When \(\epsilon K<1\), \(T_\epsilon\) is an orientation-preserving \(C^2\) diffeomorphism of all of \(\mathbb R^3\). Indeed the derivative is nonsingular, the image is open, and properness, since the map is the identity outside a compact set, makes the image closed. This controls embeddedness for the true analytic deformation. The full post-step reach ratio still requires verification.

For each retained anchor the integer cloud yields \(D_*\) from the upward bound on \(|\hat\gamma_{a_j}-z_j|\), plus \(e_\gamma+7h/2\); \(7/2>2\sqrt3\). The maximum allowable \(\epsilon\) can be rounded down dyadically so that the strict derivative condition is rationally checked. The resulting hypotheses apply to *all* real points. They do not depend on the shape of the input mesh.

## Choosing a physically relevant direction

For a fixed received physical triangulation let \(F_i\) be the nodal cotangent vector of the profiled harmonic shape functional. For one control with a proposed anchor \(Y_a\) its linearized contribution is
\[
 b_{ja} = Y_a\cdot\sum_i B_j(P_i)F_i-\sum_i B_j(P_i)(F_i\cdot P_i).
\]
All tested anchors share the same two reductions per support. This makes it feasible to choose signs and anchors on the whole carrier directly from the received shape adjoint. The output includes the exact station index specifying the genuine anchor. The floating score only selects a trial. Even the finite derivative at identical \(P_i,F_i\) changes by at most \(e_\gamma|\sum_i B_j(P_i)F_i|\) from replacing this anchor alone, before floating quadrature and coordinate errors. Compare the finite profile on actual newly deformed triangulations, retaining any genuine drop and the four-rim or protected-rim identities according to the specific parent.

The global material motion on the selected closed surface is a separate construction. Preserving the protected ribbon and bounding the new diameter preserves the geometric material witness for the same protected phase and permits the rigid plateau marking construction once that motion is made. Exact fixed-metric refinement still needs a zero of the whole-complement isometry condition, or a controlled limit providing such a carrier. This shape selection and even a favorable finite energy change alone prove neither that zero nor the full reach bound.
