# Exact image change on a thick sphere with an elliptic equator

**Proved.** For every sufficiently small nonzero real $e$ there exists a fixed metric $\widehat g$ on the sphere and a $C^2$-continuous motion of $C^2$ embeddings, $0\le t\le1$, with a planar geodesic waist of length $2\pi$ in positive curvature and two disjoint negative annuli. It satisfies
$$
 \begin{split}
 F_t^*g_{\rm Eucl}&=\widehat g,\quad
 \operatorname{diam}F_t(M)<2.13,\quad\operatorname{reach}F_t(M)>.218,\\
 \delta_{\rm mat}(F_s,F_t)&>1.774 |e|\sin(\pi(t-s)/2),\\
 \delta_{\rm E}(F_s,F_t)&\ge c_e(t-s),\qquad c_e>0,\qquad 0\le s<t\le1 .
 \end{split}                                                            \tag{1}
$$
In particular these are genuine movements above the requested relative tube radius. The size of the allowed $e$ is not estimated here. The linear marked coefficient divided by the diameter bound is above $.832$, but this does not give a macroscopic displacement without a large-parameter result.

## Geometric tests at a single sphere

Choose the [positive reference](./R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md) with the two layers approximated sufficiently closely. Its (4) is exactly the shift condition for the two-turn problem by the Schwarzian identity of the [assignment result](./R940-a-single-shift-and-a-single-optical-row-between-two-simple-turns.md). Its even mode two has a decaying solution $Y$ normalized by $Y(0)=1$, $Y'(0)=0$ and there are no other even resonances. The [positive-waist proof](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md) therefore gives actual spheres $X_e$ at rotational metrics $g_e$, with that same optical length and open shifted condition, meridian mirror and unequal polar curvatures. Take the finite orders large enough for the two additional inductions of the [transfer theorem](./R940-from-a-static-sphere-with-an-elliptic-waist-to-changing-images.md). The small round terminal chart is the ordinary ellipse with a small diagonal center displacement, admissible as in the preservation argument of the [smooth-pole theorem](./R940-smooth-polar-backgrounds-suffice-for-the-large-image-changing-theorem.md). The material chart varies only in the analytic region and the finite controls will be chosen in the interior of a fixed positive band on the pole side.

In the signed fixed-assignment inverse of the positive-waist proof make these choices. Prescribe both waist harmonics of frequency two and allow both corresponding auxiliary forcings in the second equation, with both physical pole coordinates free. For an annular metric input $h$ take its half-turn invariant part and the reflected copy. Such inputs can be anywhere from the fixed band through compact punctured annuli of the positive disk. Use their inhomogeneous terms at fixed material assignment, including in the disk where present. This operation is bounded through the fixed low orders for each compact annulus, by the ordinary polar differential with inhomogeneous strain as in the [four-stress proof](./R940-four-independent-stress-rows-for-the-alternating-height-geometry.md). In particular on a fixed compact annulus at the pole the scalar outputs for zero prescribed harmonics, and the optical response, are bounded by $C\|h\|_{C^{30}}$ uniformly through $e=0$. Here only the low estimates are used, with the local polar inhomogeneity spending at most three derivatives. At a fixed annulus one can also subtract a local elliptic strain solution with cutoff and evaluate the resulting smooth external data. Continuity to the reference follows from the normalized bordered inverse.

Split by meridian mirror. In the odd sector keep the prescribed second sine variation zero. In the even sector prescribe the optical mean instead of the cosine variation, by the [two-angle optical calculation](./R940-optical-variation-with-two-independent-parabolic-angles.md). The other two rows vanish by parity in the respective sectors. In particular the forced problem with these optical and sine conditions and free pole is invertible. Denote the forcing outputs by $\lambda_E,\lambda_O$. The even substitution can cost $O(1/|e|)$, so continuity of the remaining even functional needs justification.

For the unit cosine shot denote its forcing by $\lambda$. Use physical variables $u,v,P,Q,W,D,G$ as in the optical calculation. Subscript two denotes the cosine coefficient on $u,P,W$ and the sine coefficient on $v,Q$. The Wronskian identity is
$$
 (u_2 Q_2-v_2 P_2)'=(D v_2-2G u_2)\dot W_2
                   +(2G P_2-D Q_2) W_2+\lambda u_2 S .                \tag{2}
$$
This follows by differentiating the product in the two physical systems. At the positive waist $v_2=Q_2=0$. At infinity the same primitive vanishes by regularity. On compact intervals $W_2=o(e^2),\dot W_2=o(|e|)$ because two second harmonics multiply into frequencies zero and four. The tail bounds in the optical proof give $|W|\le C e^2/f^4$, $|\dot W|\le C|e|/f^4$, and the outer factors in (2) are $O(|e|)$ and $O(1)$ respectively. The first two terms thus integrate to $o(e^2)$. Since $\int u_2 S=e\int YS+o(|e|)$ with $\int YS\ne0$, we have $\lambda=o(|e|)$. The even adjustment to cancel the optical mean consequently changes the forcing on each fixed annular input by $o(1)$ with a uniform low-order bound there. This proves convergence of both functionals to those of the zero-waist-variation solve at $e=0$.

## Polar stresses and controls

The two limiting functionals are nonzero multiples of integration against the cofactor stresses of the cosine and sine homogeneous modes of the reference. Indeed the homogeneous shape changes have zero linearized Gauss and Codazzi, so their cofactors are divergence free and perpendicular to the second form. The mixed components vanish at the planar waist and these are global regular tensors by reflection and regular polar continuation. Their central values are independent by the nonzero decaying coefficient on the constant tail and rotation by $\pi/4$. If a limiting forcing vanishes the solved variation integrates to a true infinitesimal displacement. The only missing mixed trace vanishes by the planar infinitesimal period argument of the transfer theorem, applied before any assignment solve. Hence by integration by parts its strain pairs to zero with the corresponding cofactor stress. The pairing is nonzero on some test in every open annular band, by uniqueness of the second-order scalar mode and the availability of all tensor components. This proves the proportionalities by inclusion of scalar kernels, also on any finite union of supports.

For the actual $e$, the forcing outputs annihilate every compact displacement strain in the positive region beyond the turn extension, because the local shape variation needs no forcing and preserves the two normalizations. Thus they are represented by stresses there, with the same local regularity and transmission as in the four-stress proof. Their central values converge to the two independent limits. In detail, solve the local strain equation on a fixed small positive disk and cut off to the interior. The resulting exterior strain uses only first derivatives of the cutoff times the tangential component. For inputs supported on a smaller disk its $C^{30}$ bound on that fixed annulus is uniform times the input $L^2$ norm by the homogeneous elliptic estimates on the annulus and the local $H^1\times L^2$ bound. The subtracted displacement is allowed at the center since the pole is free. Thus both forcing functionals have uniform $L^2$ extensions across the pole. They obey the homogeneous stress equations there by testing displacement strains and taking the same cutoff difference. The cofactor curl estimates in the four-stress proof then give uniform interior $C^{2,\nu}$ bounds for some $\nu>0$ since the center is positive and the smooth radial germs have uniform regularity. Convergence on punctured annuli identifies every limit including the central values. This step uses the uniform estimate after (2), not a uniform bound for the whole optical inverse.

In the forced responses at fixed nonzero $e$ also take the two pole observations
$$
 D_E=\dot B_{11}/\lambda_1-\dot B_{22}/\lambda_2,\qquad
 D_O=-2\dot B_{12}/\sqrt{\lambda_1\lambda_2}
$$
in the principal Cartesian frame, with $\lambda_i$ the pole eigenvalues. They have the two independent order $-4$ singular coefficients (2) of the four-stress proof. That local calculation uses the same cutoff strain subtraction, now retaining the displacement's central change, and a bounded annular response for each fixed $e$. It applies also at an analytic polar germ since the leading term uses only the positive center, the half-turn symmetry and the second-order coefficient bounds there. It follows that the two pole outputs are independent modulo the two regular ones. The four outputs remain independent when restricted to any smaller open band in the positive strip on the polar side beyond the extension. Indeed each stress vanishes on displacement strains there even if the displacement overlaps the auxiliary forcing support. The elliptic continuation and transmission across the terminal parallel of the four-stress proof propagate a zero combination to the punctured polar disk. There its two singular coefficients must vanish and then the regular central values give zero coefficients for the two remaining terms.

Choose four smooth controls $J_i$ in the band with invertible matrix on these outputs, two of each parity. Finite angular lists suffice by smooth approximation and finite-dimensional openness. For the homogeneous four-row problem their linear combination would give zero forcing and zero pole change by uniqueness in the forced free-pole solve. Hence the combination vanishes and so does the field. This is injectivity in the order-zero space since the prescribed-amplitude inverse and the scalar substitution there hold at order zero. With pole rows left free and no direct input or controls, the homogeneous geometric solution is again zero. This is exactly rank two of the pole columns by the [one-scalar criterion](./R940-one-scalar-test-at-the-pole-after-the-finite-closed-sphere-inverse.md).

For the even scalar test, applying $\lambda_E$ to a direct input plus its four controls in the true linearized solve gives zero. Thus the vector of $\lambda_E(J_i)$ is a nonzero left annihilator of the pole columns, and its combination of the control responses on annular tests is the negative of $\lambda_E$. The latter has nonzero even central tensor. At a positive unequal diagonal pole its diagonal stress entries $s_1,s_2$ satisfy $\lambda_1 s_1+\lambda_2 s_2=0$, so $s_1+s_2\ne0$. This verifies the scalar test by the shrinking radial probes.

## The material witness

For each fixed sufficiently small $e\ne0$ the transfer theorem now gives a genuine changing image with common metric, as close as desired to the pure quarter-interval movement of $X_e$. In the construction choose first all radial preparations and then the final nonzero phase perturbation small enough. The material waist is unchanged intrinsically. Positive curvature persists on the support regions by ellipticity and smallness, with the two negative annuli unchanged intrinsically from $g_e$. All strict diameter and tube margins above persist.

At any point away from the axis use the four labels obtained by half turn and planar reflection. Write $\mathfrak r$ for radius and $z$ for height from the waist plane. These labels may be taken on the north side and its reflected copy. Their horizontal position vectors are $w,-w,w,-w$ and their height entries are $z,z,-z,-z$. For any rigid alignment between two times the mean squared error is at least
$$
                 (\mathfrak r_t-\mathfrak r_s)^2+
                          (|z_t|-|z_s|)^2 .                              \tag{3}
$$
The centroids vanish, the sign vectors are orthogonal, and the cross inner product in each term is bounded by the product of the two lengths, even for improper alignments.

Take the station at fraction $230/512$ of the length in $x$ between the two material turns. At the reference it is strictly above the waist. In the rotating frame at the actual base the two components have expansion
$$
  (\mathfrak r,z)(\theta)=C_e+e(U,V)\cos(2\theta)+O(e^2),\qquad
             U=\frac{Y}{3f},\qquad V=f'U-\frac{Y'}{12}.
$$
This is the same physical linear mode calculation as in the [four-label proof](./R940-an-exact-image-changing-thick-sphere-with-alternating-heights-on-a-material-geodesic.md), with the new cosine normalization and $Y'(0)=0$. Indeed for radius $R=1/f$, axial coordinate $Z$ with $dZ/dx=f^{-2}$, the tangential amplitude is $d=-RY/6$, $U=-2d$, $2V=R d_Z+3R_Z d$. The equations are local at the station. The material first-order tensor of the positive-waist proof determines the displacement up to a rigid change, fixed here by the polar axis, planar reflection and meridian mirror. The expansion holds through one angular derivative by integration of the frame with the material data.

Run the [station certificate](../scripts/r940_certify_the_positive_waist_off_equator_four_label_gain.js) with Node. It uses exactly the Taylor enclosure of the two-angle optical calculation, reading the 230th intermediate step on the second layer. In the piecewise constant limit
$$
 \begin{aligned}
 .77407122440&<U<.77407122442,\qquad
 .43389160417<V<.43389160419,\\
 3.1497927384&<4(U^2+V^2)<3.1497927386 .
 \end{aligned}
$$
In particular one can fix the smoothing with $2\sqrt{U^2+V^2}>1.7745$ by uniform convergence of the first-order ODE solutions. This choice is compatible with the arithmetic and optical preparations.

For each $s<t$ choose the initial label angle giving absolute translated cosine difference $2\sin(\pi(t-s)/2)$. At the chosen station the height stays positive. Make the real rotating-frame changes from $X_e$ smaller than $e^2$ through one angular and one phase derivative of position, as permitted by the transfer proof. Thus the square root of (3) exceeds
$$
           1.7745|e|\sin(\pi(t-s)/2)-C e^2(t-s).
$$
The angular derivative of the static remainder gives the same factor $t-s$ as the two derivatives of the moving perturbation. Since $\sin(\pi u/2)\ge u$ on $[0,1]$, this proves (1) for every pair of times by taking $e$ sufficiently small. The positive unmarked coefficient depends on the fixed final choice at that $e$. The proof leaves the large-amplitude and numerical-generation conditions open.
