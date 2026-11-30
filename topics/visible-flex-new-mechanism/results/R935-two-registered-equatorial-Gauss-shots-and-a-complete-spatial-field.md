# Combining the two measured equatorial Gauss shots at the same material point

## The input surfaces and their common caps

The two recorded operations start from the identical 48-operation state on fixed material 800b. The equatorial Gauss transport selected one step in run 46485032592. The nonround Cauchy collar and finite spherical twists selected a different step in run 46494784416. Both outputs have 49 operations. The first gives the initial surface $A$, and the second supplies a spatial direction from the complete surface $B$. Their reported extrema occur at different labels. The construction below reads the positions and all five derivatives at the *same* label on each surface, including on the lower wing.

Use the frame in which the annular position at phase $\beta$ is evaluated at $(y,p+\beta)$ and the two caps turn by $Q_\beta$ about the vertical axis. On each wing apply a rotation about this axis to $B$ with angle $\chi(y)(\alpha_A-\alpha_B)$. Here $\alpha_A,\alpha_B$ are its measured terminal yaws, and $\chi$ is zero on a neighborhood of the waist and one on a neighborhood of the cap. Denote the resulting physical surface by $\widetilde B$. Its cap has the yaw of $A$ and retains its own vertical placement. This rotation includes its radial derivatives before any tangents are compared. The two surfaces coincide on the original open waist. On the open cap collar and the entire marked cap their difference is a constant axial displacement. The two hemispheres may have different terminal heights.

Set $H=\widetilde B-A$ and use on each wing a scalar $w(y,p)$ and a three-coordinate field $V(y,p)$ to form
$$
X=A+wH+V .
$$
The constant term of $w$ is free independently on each hemisphere. Its remaining terms and all three components of $V$ are supported away from both endpoints. Each term is a trigonometric mode times $64t^3(1-t)^3$ on its specified radial interval and zero outside. Each field and its two material derivatives match at the support boundary. Extend $w$ by its hemisphere constant and $V$ by zero on the cap. The complete cap then has unchanged relief, with its actual height interpolated by this constant. The two independently weighted hemispheres still meet on one common open waist. On the annuli all fields use the same true shifted angle at every phase. Finite values of all the controls define an entire $C^2$ map. Immersion and embedding require separate tests.

## The two-jet and finite Gram step

At fixed registered coordinates let subscripts $i,j$ range over the radius and angle. The physical derivatives are
$$
 X_i=A_i+wH_i+w_iH+V_i,\qquad
 X_{ij}=A_{ij}+wH_{ij}+w_iH_j+w_jH_i+w_{ij}H+V_{ij}.
$$
In particular, scalar interpolation of the two measured Gram matrices would omit the effect of both different tangent frames and the derivatives of $w$. For constant $z$ and $V=0$, the actual coordinate metric satisfies
$$
 I(A+zH)=(1-z)I(A)+zI(\widetilde B)-z(1-z)(dH)^\top dH.
$$
With general controls the six position derivatives remain affine in all coefficients. At a current surface, whiten its two tangent rows with the Cholesky factor of the given $M(y)$ and denote these rows by $T$. Let $P$ be the corresponding tangents of an added constant multiple of $H$. At that same material point the complete whitened Gram residual on the line is
$$
 R(z)=TT^\top-I+z(TP^\top+PT^\top)+z^2PP^\top .
$$
The sum of squared Frobenius norms with fixed positive node weights is a quartic. Its constrained minimum on a closed interval occurs at an endpoint or a real zero of its derivative. The two hemispheres contribute independent quartics when only their constants vary. This selection uses the full matrices, not just the signs of the two radial entries. The separate spatial solve uses all the angular and radial columns of $w,V$. The fresh evaluation recomputes the true metric, the normals, curvature and rolling-ball partners on the complete proposed surface.

## The actual observations

The public calculation reads the common incoming state once. It verifies both outgoing Gauss tables and the costs and selected controls recorded with each. A new spatial step counts once from $A$. It preserves the separate provenance of $B$ even when its terminal yaw agrees with that of $A$. The fixed material and the two complete physical inputs are included in each spatial cache identity.

Two fitting grids and a third independent grid each evaluate all three Gram entries. At every sampled phase both components of $O(3)$ use matching material labels on the complete cap and annulus clouds. Both signed normal balls use the actual phase-zero diameter. For contacts between caps and annuli the annular orbit label is $p=p_0-\beta$ and a cap point turns by $Q_\beta$. The resulting finite-label clearance is a first- and second-harmonic function of $\beta$. The search keeps both a lower bound and an actually attained witness, together with the physical derivative at that witness. It also retains the two waist-to-cap material chord bounds separately from the cap-to-cap bound.

In this family the unmarked annular image is stationary in the chosen frame. Its material labels can move substantially. The shallow relief turns with the caps. Conditional on a regular embedded shell with the four uniquely identifiable marked circles, distinct parallel marker planes, and the nonround waist, the marked-circle argument in the equatorial transport result distinguishes the images for some phase. The finite centered-volume calculation is a separate numerical observation. The two-grid merit and every sampled bound leave the all-material, all-phase reach and solver-precision isometry tests open.
