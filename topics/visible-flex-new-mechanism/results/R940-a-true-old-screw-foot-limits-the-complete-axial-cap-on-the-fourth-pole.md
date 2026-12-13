# A true old screw foot limits the complete axial cap on the fourth sphere

At the terminal pitch of the [fourth spherical panel](R940-a-round-disk-of-angular-radius-eighteen-degrees-on-the-moving-fourth-pole-panel.md), a complete angular disk **centered on its axis** of radius \(3^\circ\) would violate the radius-.87 opposite-center inequality. A complete axial disk of radius \(3.45^\circ\) would violate the same inequality at .866. At .83 the corresponding tested angular radius is \(7.1^\circ\). The old initial screw data force \(D_0/10>.83\) for any closed completion, hence the \(7.1^\circ\) obstruction applies to the target normalized by its own initial diameter. The retained \(18^\circ\) spherical disk has a different center at latitude \(55^\circ\).

## Exact material witnesses

Write \(p_h\) for the certified exposed support vertex, \(E\) for the second meridian's tilted axis, \(a=.9\), and \(c=p_h+.82E\) for the center of the new sphere in its Euclidean frame. At \(h=1.557\) the exposed core vertex is number 8 in the last of the six convex profiles. For a specified radius \(r\), let \(q=X(w)-rN(w)-c\), using the original screw at longitudinal parameter zero. In the oriented second-meridian frame write \(z=q\cdot E\) and \(\rho=|q-zE|\). On the entire normal circle of angular radius \(\alpha\) about \(E\) the minimum squared distance from this old inward center to a new exterior center is
\[
 [\rho-(.9+r)\sin\alpha]^2+[z-(.9+r)\cos\alpha]^2 .
\]
The extremal azimuth is admissible precisely because the entire latitude is being tested. Each row uses a fixed genuine material foot \(w=4\pi(i+1/2)/3072\).

| Rolling radius | Axial angular radius | \(i\) | Certified center distance | Required minimum |
|---:|---:|---:|---:|---:|
| .870 | \(3.00^\circ\) | 1608 | below 1.739858852 | 1.740 |
| .866 | \(3.45^\circ\) | 1609 | below 1.731008239 | 1.732 |
| .830 | \(7.10^\circ\) | 1612 | below 1.659629215 | 1.660 |

The two centers use a globally coherent orientation of the connected material. Simultaneously reversing that orientation exchanges the names of the balls and gives the same intersecting pair. The [initial diameter witnesses](R940-the-missing-disk-on-the-two-pole-handle-must-sweep-an-entire-ball-in-the-rigid-polar-frame.md) remain on the retained screw. For either initial orientation they force a closed body with the requested relative reach to admit radius .83. At that radius the third row excludes the indicated axial cap at the terminal pose. The original open pole and the wider off-axis material are unchanged.

## Interval evaluation

The [direct material-foot checker](../scripts/r940_measure_the_angular_limit_on_a_complete_polar_disk_at_the_second_convex_meridian.js) evaluates the terminal vertex of the actual polygon, multiplied by its perimeter calibration. It integrates only from the true anchor \(w_0=4\pi(88/192)\) to the old test latitudes. Put \(J=j^2\), \(K_m\) for the meridian metric coefficient, and \(F=\zeta'(1-h^2/J)\). In the unsheared material coordinates \(F\) is the vertical derivative along the true meridian geodesic; the phase derivative is \(U'=-hF/(J-h^2)\). With \(b=1/.92\) from the [two-sided curvature evaluator](../scripts/r940_cover_both_curvature_signs_of_a_screw_meridian_without_dividing_by_the_turning_principal_entry.js), speed differentiation and the geodesic curvature bound in space give
\[
 |F'|\le B=\frac{|K_m'|}{2\sqrt{K_m}}+bK_m,\qquad
 |U''|\le |h|\left[\frac{B}{J-h^2}+\frac{|J'|\sqrt{K_m}}{(J-h^2)^2}\right].
\]
The midpoint quadrature on each of 48 substeps per original latitude cell has an error at most the relevant derivative bound times the substep width squared divided by four. The directed sums give \(Z=\int F\), \(U=\int U'\). In world coordinates the angular phase is \(\omega(\Delta L+U)\) and the height is \(Z+h\Delta L\). The actual normal is rotated by that same angular phase. No choice of the old foot, cap azimuth or clock between grid points is required for the upper bounds. The strict failures survive sufficiently small positive seam preparations.
