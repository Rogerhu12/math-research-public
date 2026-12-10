# A complete positive material disk on the actual returned chiral cap

This construction applies to the literal physical state
2e7b42d1f840cd83f41448782c699876dcb2958ec6c8fe678da4f4bd5d694534,
with the actual single-position shoulder 6047883f and original body 63ec1ad3.
The original body's frequency parameter remains 7. It is distinct from any
frequency chosen for new physical correction fields.

## A global material map with the protected two-jet fixed

Put \(x=(y-b)/(1-b)\), where \(b=.55\), on the complementary polar disk.
Let \(B_j(x,u)\) be the complete even Fourier basis multiplied by clamped
quintic radial B-splines, with the first and last three radial coefficients
zero. For two coefficient vectors \(a,c\), use

\[
\eta_{a,c}(x,u)=\bigl(x+B(x,u)a,\ u+\tau B(x,u)c\bigr).
\]

Here \(\tau\) is the positive angular scaling constant used in the finite
definition. Periodicity is inherited from the Fourier functions. In the
coordinates \((x,u/\tau)\), the displacement derivative has a global infinity
norm bounded by the maximum of the two component row bounds

\[
L_j=\max_i\sum_m
 \frac{5|C_{i+1,m}^{(j)}-C_{i,m}^{(j)}|}{k_{i+6}-k_{i+1}}
+\tau\max_i\sum_m |m C_{i,m}^{(j)}|.
\]

This follows from the nonnegative B-spline partition of unity, its exact
derivative control coefficients and the absolute sine/cosine bounds.
If \(L=\max_j L_j<1\), the lifted map is injective by the contraction estimate
on the difference of two points. The derivative stays invertible along the
whole straight coefficient path \(s(a,c)\), \(0\le s\le1\), so its orientation
is positive. Periodicity descends this to the annulus; the fixed boundary and
degree one give surjectivity.

Both displacements vanish through order two at \(x=0,1\). The map is the
identity through its second jet at the protected seam. Near the polar point,
\(1-x=O(r^2)\), so the radial Cartesian displacement is \(O(r^5)\) and the
angular correction is \(O(r^6)\). Their Cartesian derivatives through order
two vanish at the pole. Thus the map extends as a C2 disk diffeomorphism and
can be extended by the identity on the protected shoulder and waist.
Composing an actual C2 embedding with this map preserves its entire image,
reach, unlabelled image distance and the waist material marks.

This is a material coordinate tool for the already attained world. It supplies
no previously missing reach bound and no new macroscopic image deformation.

## The radial comparison metric is differentiated too

Let \(F\) denote the same actual physical position and let
\(G=(D(F\circ\eta))^T D(F\circ\eta)\), in a fixed radial normalization.
The complete comparison tensor is \(H(x)=\langle G(x,\cdot)\rangle_u\);
all three entries, including the mixed entry, are retained.

For \(Gv=\lambda Hv\), normalized by \(v^THv=1\),

\[
d\lambda=v^T(dG-\lambda\,dH)v,\qquad
dH=\langle dG\rangle_u .
\]

The source computes the actual position, both tangents and all three second
derivatives at the mapped point, differentiates the two pulled-back tangents,
and includes this entire \(dH\). It does not hold the comparison tensor
artificially fixed. The radial normalization is frozen from the restored
physical state and therefore introduces no missing variable term.

The clamped material basis follows the earlier actual sphere registration
source 8ebd1ea9d66112aac5318cecdce7d997fa38cb63. Here the surface, radial
coordinate, variable comparison metric and derivative gate are new. A native
check compares the full two generalized eigenvalue derivatives with central
differences on this actual 2e7 field before any optimization. The final global
Lipschitz estimate is separately evaluated with 90-digit upward Decimal
arithmetic on the exact binary coefficients, with a lower denominator bound.

## Actual computation definition

The initial material coefficients are zero. The source has 364 actual
material coefficients, 61-by-123 work and 101-by-211 guard interiors, protected
and near-pole rows, and independent 163-by-317 and 229-by-419 repricings.
Each candidate is checked on both complete nonlinear grids, with a construction
Lipschitz ceiling .8. Accepted maps, every proposed direction, the full progress
record and the exact physical ancestry are saved in native output. No old
physical optimization step or old sphere registration is repeated.

The comparison \(H\) remains a construction variable. A successful map here
does not supply the missing fixed-g closed time family, whole tube proof or
frozen refinement. Native run and outcome will be recorded after actual return.
