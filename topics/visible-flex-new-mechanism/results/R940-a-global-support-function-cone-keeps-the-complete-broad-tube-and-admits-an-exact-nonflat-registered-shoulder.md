# A global support-function space for the complete intervening annuli

In each horizontal plane let \(h(\theta,y)\) be the support function of the inner core section, \(n=(\cos\theta,\sin\theta)\) and \(T=n_\theta\). Assume that \(h+h_{\theta\theta}>0\) at the interior heights, \(h_{yy}\le B<1/(2R)\), and \(h\le\sqrt{r_c^2-y^2}\). With the protected original central cylinder and the regular horizontal end closures fixed, these are convex constraints on the scalar function at each specified height. They allow angular variation through the whole physical annulus. A horizontal section need not be an orbit of the candidate's intrinsic circle action.

The genuine core side and unit normal are
\[
 C=(hn+h_\theta T,y),\qquad
 N=(n,-h_y)/\sqrt{1+h_y^2}.
\]
For any \(q=(q_h,y')\) of the full core, \(n\cdot q_h\le h(\theta,y')\). Taylor's inequality on the full vertical interval gives \(N\cdot(q-C)\le B|q-C|^2/2\), including opposite halves. The diameter is at most \(2(r_c+R)\) on the outer parallel and its reach at least \(R\), by the nearest-core-point argument. The formula extends through a flat top closure by limits. Where the existing support, curvature radius and diameter inequalities have strict slack, every compactly supported smooth physical normal speed \(v\) is attainable to first order by varying \(h\) through \(\delta h=v\sqrt{1+h_y^2}\). The additional terms from \(\partial_\theta\delta h\) and from differentiating the unit normal of the parallel are tangential to the physical surface. This supplies the whole physical variation used by the Green criterion. Possible stationary configurations on active inequalities and a loss of regularity of a minimizing sequence remain substantive issues.

### A nonflat metric on a complete open collar can be preserved as well

Start from the [broad cap with two exact radial polar disks](R940-two-true-radial-Enneper-polar-disks-fit-a-complete-broad-carrier-with-a-protected-common-normal-tube.md). Fix a smooth, mirror-compatible, genuinely common warp-metric shoulder on a positive width about the very same material waist, joined to its vertical cylinder with its surface two-jet. Such a shoulder is an additional input. Its polar source and closed circumference must be identical to the chosen cylinder's; substituting data from another waist is not justified.

Take the inward parallel of the supplied shoulder at \(R\). The curvature bound on the waist is strictly below \(1/R\), so this is a regular local surface on a sufficiently small *whole* collar by compactness in the material angle. The height and horizontal normal-angle coordinates are regular there: along the original material arcs the curvature is strictly positive and the height derivative in the vertical direction is one at the seam. Each entire horizontal slice is thus a strictly convex closed curve with a smooth periodic support \(h_e(\theta,y)\). Reconstructing the outer parallel there returns the original shoulder pointwise with its material chart. Because it agrees to second order with the cylinder, its inner surface also does so in its own regular chart; its shape operator is obtained from the original by the regular parallel formula. In particular \(h_e,h_{e,y},h_{e,yy}\) at the seam are \(h_\Omega,0,0\), just as for the broad carrier \(h_b\). All constructions away from the equator retain their existing mirror action.

For \(H\le y\le H+2\epsilon\), interpolate \(h_e-h_b\) by a smooth cutoff that is one through \(H+\epsilon\) and zero from \(H+2\epsilon\). Uniform Taylor expansion in the physical height gives
\[
 \|h_e-h_b\|_\infty=o(\epsilon^2),\qquad
 \|\partial_y(h_e-h_b)\|_\infty=o(\epsilon),\qquad
 \|\partial_{yy}(h_e-h_b)\|_\infty=o(1).
\]
The factors \(O(\epsilon^{-1})\) and \(O(\epsilon^{-2})\) from the cutoff are thereby absorbed. Angular support radii stay positive because the untouched angular second derivatives at the boundary coincide, the cutoff is scalar in height, and both radii are positive nearby. The unaltered shoulder's and candidate's local values of \(h_{yy}\) approach zero. There is therefore a fixed positive \(\epsilon\) for which the full new core satisfies \(h_{yy}<.53\) on the entire join, with the previous strict radial size bound there. Outside the join all the previous global support inequalities apply as before. This holds uniformly for the compact \(L\) interval in the preceding construction. A support function value at any one height needs no extra matching condition across the inside of its horizontal section.

The new core has the same global two-sided outer tube. The guard on both unchanged polar disks and on the equatorial moving patch still applies. The mirror arclengths vary continuously with the join, and the replacement changes their two core lengths by \(o(1)\) as \(\epsilon\) goes to zero (the integral is over a common shrinking interval with uniformly bounded side velocities in the two mirror planes). The equal outer parallel turn on the mirror planes remains \(\pi/2\). The exact polar corrections are unchanged. Taking one sufficiently small *fixed* width leaves both endpoint length signs strict, giving a value of \(L\) with equal full mirror lengths in the newly joined surface. The physical collar retains its genuine varying metric on a positive open width, and the polar disks retain theirs. This is an existence statement conditional on the compatible supplied collar and is not the computed pre-join Green field.

### Genuine whole-annulus controls

If \(h_\Omega\) is the preserved inner waist support, write the soft side as
\[
 h(\theta,y)=a(y)h_\Omega(\theta)+\int_H^y(y-q)b(q)\,h_{E(q)}(\theta)\,dq .
\]
Here \(a\) is the original concave longitudinal taper, \(0\le b\le.530\), and each \(E(q)\) is a smooth, strictly convex horizontal body inside the unit disk with the same two semiaxes \((\eta,1)\). Its support radius is positive. This formula enforces \(h_{yy}\le.530\) and positive planar curvature radius throughout the open soft side. It does not force the intermediate convex sections to be ellipses. The two mirror lengths are independent of the choice of \(E(q)\) when both mirror symmetries are preserved, since their transverse and longitudinal supports at those angles are unchanged at *every* height. Rectangular diameter bounds also transfer unchanged. An inscribed circular size at least .36 on the actual top plate must be checked separately for the polar replacements.

These statements give an infinite-dimensional admissible shape class and an exact strict-slack variation rule. Settlement of the common material metric requires constructing a whole annular support field with vanishing Green defect, or exhibiting a regular sequence with that limit. Choosing a few depth profiles or matching only the first nonflat curvature coefficient cannot replace this last condition.

## Two whole annular variations on the carrier with true Enneper ends

Split the transverse support weight into $w(y)-w(y-.42L)$ and $w(y-.42L)$. Both arise by double integration of nonnegative curvature densities, and their densities sum to the original one. For each weight choose a convex combination of the original ellipse and a second section independently. At a positive parameter the second section is the Minkowski sum of a circle of radius $(.35-.03)/.97$ and the complementary multiple of an ellipse with horizontal semiaxes $.03,1$. At a negative parameter its support is $((.35 n_x)^4+n_z^4)^{1/4}$. The change magnitude is at most $.85$ in either direction. Every section has the original two axial supports and fits inside the unit circle. Its least support is at least $.35/\sqrt{1+.35^2}$. Multiplying by the actual upper weight leaves an open disk of radius greater than $.36$ on the plate. Thus the full two polar replacements, the exact waist, both mirror lengths, the diameter and the complete tube estimates from the companion result carry over at every parameter. The first area variation and all non-axial coefficients of the new annulus are free to change.

| True curvature-allocation parameters | 39,553 vertices | 135,169 vertices | 483,841 vertices |
|---|---:|---:|---:|
| $0,0$ | 11.51975739746 | 10.72526337717 | 10.43439392098 |
| $.85,-.85$ | 11.3187503045 | 10.4886295449 | 10.1813115016 |

Prices integrate the positive Cauchy–Schwarz defect across every interval of each actual PL harmonic Green function. The newly selected physical carrier decreases the price independently on all three grids. The last row's independent raw prices are 9.7357235392, 9.9505571655, and 9.9269000800, respectively. The continuous common metric on the entire transition remains to be solved. Native run 47981396252, job 147191292282, artifact 16133291347, 179079852 bytes, SHA-256 `e7a344fde1a25f417cf680efd37bff2ba1ffb351abc50b8cae7e935386a71e45`. The solver uses blob `9247ab0c66737f76dec4356921f3d2927826ba2a` and the unique configuration is `f00570f95d6cb0b1c40e1a0258795a0b4d716633`.
