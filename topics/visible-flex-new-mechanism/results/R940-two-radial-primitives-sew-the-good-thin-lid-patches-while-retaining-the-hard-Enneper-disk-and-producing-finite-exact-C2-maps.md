# Two radial primitives sew the thin-lid lobe without changing its hard saddle disk

Consider the actual Enneper circle at \(q=.865766\), both radius-.4999 normal fans, the straight vertical curtain, the raised radial floor and the original reflected and lower neck quarters. The lower body is the thin eccentric lid with aperture 1.04. This is a separate continuation of the [four-piece geometric lobe](../notes/2026-12-06-a-raised-radial-core-and-two-real-normal-fans-pass-the-complete-four-piece-finite-geometry-gates.md). The original \(C^2\) saddle disk, lower quarter and planar lid collar provide the two ends. A radial primitive resolves each intermediate curvature jump at the level of the physical position map.

## A one-sided splice

Write \(x=0\) for a seam, with the left position map \(Y^-\) extended to the right and the right map \(Y^+\). The left extension only needs its two-jet. For example use \(6Y^-(-x)-8Y^-(-2x)+3Y^-(-3x)\) at the same material angle. Write \(\Delta=Y^+-Y^-\). Let \(\chi_d(x)=\chi(x/d)\) go from zero to one on \([0,d]\) with the first two derivatives vanishing at both ends. For \(x\ge0\), set
\[
 P=Y^-+\int_0^x(x-t)\chi_d(t)\Delta_{xx}(t,u)\,dt .
\]
This gives the left value and two-jet on \(x=0\) and \(P_{xx}=Y^-_{xx}+\chi_d\Delta_{xx}\). For the remaining derivatives it is sufficient to have the two ordinary jets of each donor. Integrating by parts twice gives
\[
 P=Y^-+\chi_d(x)\Delta(x)+
 \int_0^x\{(x-t)\chi_d''(t)-2\chi_d'(t)\}\Delta(t)\,dt .
\]
All identities are componentwise. Beyond \(d\) the answer is \(Y^++A(u)+xB(u)\). Multiply this affine correction by a smooth cutoff equal to one near \(d\) and zero beyond \(W>d\). The resulting map is exactly \(C^2\) in the material coordinates, agrees with the entire left region, and agrees with the original right map past \(W\). These statements apply even when the two native clocks were only approximately aligned.

For the curvature estimate use a genuine \(C^1\) pre-splice, with both donors immersed and both \(|\kappa_i|\le B\) near the seam. In a common chart \(\Delta=O(x^2)\), \(\Delta_x=O(x)\). The derivatives \(\Delta_u,\Delta_{xu},\Delta_{uu}\) vanish at zero, with \(\Delta_u=o(x)\). Hence \(A=O(d^2),B(u)=O(d)\), \(A_u=o(d),B_u=o(1)\). With \(\omega(d)=\sup_{x\le d,u}|\Delta_{uu}(x,u)|\) one has \(A_{uu}=O(\omega(d)), B_{uu}=O(\omega(d)/d)\). Choose \(W\to0\) with \(d/W\to0\) and \((W/d)\omega(d)\to0\). Such widths exist for every \(C^2\) donor. If the angular second derivative of the radial second jet is bounded, a fixed outer cutoff width also works. Denote the curvature bound temporarily by \(B_0\) to distinguish it from the integration coefficient.

On the inner layer the new mixed and angular Hessians approach their common seam traces uniformly. The radial Hessian lies between the two donor radial Hessians componentwise as a single convex combination. The first form and oriented normal approach their common seam values as well. Thus the two matrix inequalities \( B_0 G\pm \mathrm{II}\succeq0\) persist with \(B_0+o(1)\). In the outer cutoff the radial, mixed and angular errors are respectively \(O(d/W)\), \(o(1)\), and \(O((1+W/d)\omega(d))\). Away from the collars the positions are unchanged. For finitely many disjoint seams this proves uniform \(C^1\) convergence and a limsup bound \(B_0\) on all true absolute principal curvatures. An independently constructed left extension has the same boundary two-jet, so its extra curvature error on a shrinking interval tends to zero.

If the old **whole closed** embedded surface has reach \(r_0>r\) and \(B_0r<1\), this smoothing also eventually gives reach at least \(r\). Compact \(C^1\) stability gives embeddings. For distinct limiting material points the ordered tangent-ball inequalities have strict margin at radius \(r<r_0\), by the old two-sided inequalities at any radius in \((r,r_0)\). For nearby points join them on the smooth surface by a shortest unit-speed geodesic of length \(l\). When the uniform curvature bound is \(b<1/r\),
\[
 |N(0)\cdot\Delta X|\le bl^2/2,\qquad |\Delta X|\ge l(1-bl/2).
\]
The ordered tangent-ball surplus is positive for sufficiently small \(l>0\), uniformly over this family. Uniformly bounded first forms ensure material-near points have such small intrinsic length. This transfer requires the old global reach. Existing component curvature enclosures and finite cross checks alone do not supply it.

## Exact finite version using only the supplied six derivatives

Use nine dyadic points \(t_j=jd/8\) and let \(D(t,u)\) interpolate the nine true values \(\Delta(t_j,u)\) as an ordinary degree-eight radial polynomial. In the integrated-by-parts formula replace **only the function inside the integral** by \(D\). For a fixed finite model the first two angular derivatives of \(D\) are determined by the same nine source angular jets. The radial second derivative of this finite position map is exactly
\[
 Y_{xx}^-+\chi_d\Delta_{xx}
 +2\chi_d'(\Delta_x-D_x)+\chi_d''(\Delta-D).
\]
The term in \(\chi_d''\) vanishes to second order at both ends of the transition as needed for the two-jet. The previous small-width argument also applies to the finite radial interpolation as \(d\to0\) for the matched \(C^1\) chart. The Taylor polynomial of \(\Delta\) through order two is reproduced. Continuity of the radial second derivative therefore gives \(\Delta-D=o(d^2)\) and \(\Delta_x-D_x=o(d)\) uniformly on the inner layer. The fixed interpolation operator has bounded norm after scaling to \([0,1]\).

With \(z=\min(x/d,1)\) and cardinal polynomials \(\ell_j(v)\), use the exact rational polynomials
\[
 A_j(z)=\int_0^z[-v\chi''(v)-2\chi'(v)]\ell_j(v)\,dv,\qquad
 B_j(z)=\int_0^z\chi''(v)\ell_j(v)\,dv .
\]
The finite correction to the unintegrated term is \(\sum_j[A_j(z)+(x/d)B_j(z)]\Delta(t_j,u)\). For the degree-nine transition \(126v^5-420v^6+540v^7-315v^8+70v^9\), the coefficients and the change from ordinary powers to Bernstein form are rational. The finite definition has exact matching across \(0,d,W\), including at angles between all sampling nodes. Its value, metric and curvature come from derivatives of one finite position map.

## Physical material charts

Use the original fans and curtain in their actual native coordinates. Parameterize the raised floor through the original planar annulus and the actual graph of radial height. A smooth radial cutoff restores strictly circular planar labels in the innermost .003 of the center-coordinate annulus. At center radius \(p_*=(1.04-g-.4999)+.001\) the graph therefore meets the exact arclength quarter on the same physical circle with the same outward normal. The underlying radial graph is unchanged wherever the adjusted planar labels cover it. Regularity and full coverage of any chosen finite clock are checked separately. At the neck the two arclength quarters have identical two-jets. At the lid the lower quarter has a horizontal tangent and zero meridional curvature.

At each remaining incoming boundary, express the previous radial tangent in the two new true tangent columns. Fit their two periodic coefficients in the original angular coordinate, then apply a compact radial speed adjustment and an angular shear on the right. This makes the numerical clocks close to a shared \(C^1\) clock. The exact two-primitive splice imposes matching independently of the angular interpolation error. Quantitative finite curvature and reach budgets still require their own verification. The physical height and radius of the hard saddle, the eccentric lid and the actual unclipped quarter are kept.

For the first kinematic test start from the sewn \(F\) and rotate the upper lobe about the vertical axis through angle \(-t\), using the transformed material angle \(u+t[1-c\sin^4(\pi x/L)]\). The saddle retains its prescribed moving labels. The axisymmetric neck cancels the phase shift to second order at the planar lid. Allow additional independent genuine Cartesian spline fields on the free region, including the initial shape, clamping their two-jets at both ends. A smooth interpolation of any finite set of these controls defines a continuous family in the \(C^2\) topology. None of these constructions alone asserts agreement of all induced metrics.

Physical chart [source](../scripts/r940_put_the_four_physical_core_patches_the_arclength_neck_and_the_true_saddle_in_a_single_oriented_material_collar.py), blob **2c57e5119b5431bc30e46a638c9e079d748a4105**. The [integral implementation](../scripts/r940_smooth_every_one_sided_seam_of_the_good_enneper_lobe_by_two_radial_primitives_and_compare_five_complete_rolling_spheres.py) has blob **1d097b08d57a34f2c234f6e876ade1ee910f892b**. The [rational finite realization](../scripts/r940_make_the_five_saddle_seam_surgeries_exact_finite_spatial_fields_with_rational_bernstein_moment_kernels.py) has blob **7be9feb6127a317f1b725815b7678596f75be7de**.
