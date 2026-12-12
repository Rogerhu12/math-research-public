# A planar outlet with six rigid controls on the moving screw strip

The [tapered screw strip](./R940-all-ordered-normal-balls-of-the-actual-moving-tapered-screw-strip-pass-through-the-full-pitch-interval.md) can be changed at its unmarked outer edge so that a positive-width material patch lies in an actual plane at every pitch. A small accessory strip on this outlet realizes arbitrary sufficiently small changes of its outgoing rigid pose. The first form on the entire modified component remains fixed. Its ordered surface-normal balls, including pairs crossing the new seam, retain radius .715 throughout. The separate return annulus, the signed witnesses, the terminal diameter witness and the initial diameter bound for the two pieces survive. The size of the attainable pose neighborhood is local. The second boundary of a closing annulus still has to be fitted.

## Exact extension across a parabolic latitude

On the original strip use \(\xi=s+L(w)\), and near \(w=\pi\) set \(dv=-\sqrt{K(w)}\,dw\), \(v(\pi)=0\), with the preceding paper's positive transverse coefficient \(K\). The common metric is \(dv^2+j(v)^2d\xi^2\), where \(j=12/5+\sin w\). At the seam,
\[
 j=12/5,\qquad j_v=5/\sqrt{89},\qquad j_{vv}=0.
\]
For \(v\ge0\) continue \(j\) by this affine tangent, which gives zero Gaussian curvature on that side. The same genuine pitch \(h\in[0,5/4]\) and original spin \(\omega(h)\ge1\) give the world map
\[
 X=(r e^{i\omega(\xi+U)},\,\zeta+h(\xi+U)),\quad
 r=\sqrt{j^2-h^2}/\omega,\qquad
 U_v=-h\zeta_v/j^2,\quad
 \zeta_v^2=(1-r_v^2)/(1-h^2/j^2).
\]
Choose the actual inlet values and sign of \(\zeta_v\). For \(j\ge12/5\), \(|r_v|\le(12/5)(5/\sqrt{89})/\sqrt{(12/5)^2-(5/4)^2}<.622\). Thus the signed square root stays regular even at the endpoints of the pitch interval. Substitution proves the common first form, and the two jets of \(j\) show that the new world map joins the old one in \(C^2\). In these coordinates the original formulas are smooth on a two-sided neighborhood of this seam with uniformly bounded third derivatives. The differences in position and first derivative between the original and affine continuations on the new side are \(O(v^3)\) and \(O(v^2)\).

The developable ruling meets the inlet transversely. In the orthonormal frame \((X_\xi/j,X_v)\), the first curvature entry and mixed entry, up to the same choice of overall normal, are \(\omega(j^2-h^2)\zeta_v/j^3\) and \(-h\omega/j^2\). The absolute slope of its material ruling in \((\xi,v)\) is therefore
\[
 |d\xi/dv|=|h/((j^2-h^2)\zeta_v)|<.4 .
\]
By screw invariance it depends only on \(v,h\). The label of the ruling through a point is \(t=\xi-f_h(v)\), with \(f_h(0)=0\), \(|f_h(v)|<.4|v|\). A local system of straight world rulings takes the form \(C(t)+zD(t)\), with \(|D|=1\). The normal \(N(t)\) is constant on each ruling. Its derivative is perpendicular to both \(D\) and \(N\) because \(N\cdot D'=0\) on a developable.

Let \([D]_\times x=D\times x\). Set \(A'=A[cD]_\times\) and \(b'=-A[cD]_\times C\), starting at the identity. For \(Y=A(C+zD)+b\) both material derivatives are their old derivatives multiplied by \(A\). Choosing \(c=-\chi(t)N'\cdot(D\times N)\) gives \((AN)'=(1-\chi)A N'\). For \(0\le\chi\le1\) the nonzero principal curvature is multiplied by \(1-\chi\). On an interval where \(\chi=1\) this is a genuinely planar patch. No fixed inlet ruling is changed.

## All ordered pairs at the outlet

Near \(w=\pi\) the actual taper is exactly \(1/5\) and \(L\le1.1\). The positive outer edge therefore satisfies \(\xi\le A=1.17\), with equality at the seam. Take a fixed large \(L_1\), then a small positive \(d\). Inside this chart remove the original part with \(0<v<4d,\ \xi>A-4d\). Glue the affine tongue \(0\le v\le d,\ A-2d\le\xi\le A+(L_1+5)d\) to the remaining seam. It shares a positive-length interval of that seam. At \(v=0\) the two jets agree. Take the curvature-reducing cutoff zero for \(t\le A+L_1d\) and one for \(t\ge A+(L_1+2)d\). The outer portion of the tongue is planar. At a constant-\(\xi\) end it has a straight edge, since in the developed metric constant \(\xi\) is a radial geodesic. Corners on the material boundary may be rounded from within. The removed slot misses the original core and every marked witness.

Here are the uniform estimates for testing two different pieces of this construction. The extension of the old screw surface in the same small chart has both principal curvatures strictly below \(1/.75\). Short paths there give the ordered inequality at .75, leaving a fixed positive multiple of the squared chord at the target .715. For a point on the unsteered tongue at height \(v>0\), the old comparison chord to any nearby retained old foot has length at least \(c_0 v\). The old foot is at \(v\le0\), at \(v\ge4d\), or at \(\xi\le A-4d\). The estimate follows from these coordinate gaps and the uniform local inverse Lipschitz bound. Changing one foot to the tongue thus costs at most \(C(v^2 |\Delta X|+v^3)\) in the normal-chord test, which is \(O(d)|\Delta X|^2\) for either order.

On the steered end the additional change in position is \(O(d^2)\), and the change in tangent plane is \(O(d)\), uniformly in \(L_1\). Steering begins only at \(t=A+L_1d\); every changed foot lies within \(6d\) in ruling label and \(O(d)\) along its ruling from where the motion starts. The bound follows by integrating the bounded angular velocity and then the derivative difference. The same foot is at material distance at least \((L_1-.4)d\) from all nearby retained old points. The corresponding error divided by the squared comparison chord is \(O(1/L_1)+O(1/L_1^2)+O(d)\). Choose \(L_1\) large before shrinking \(d\). For pairs with both feet on the tongue, the continued developable charts cover the requisite short straight paths in the common developed plane. Their lengths are \(O((L_1+1)d)\), and the curvature bound below \(1/.75\) holds on these extensions by continuity at the old parabolic seam and the factor \(1-\chi\). All remaining old feet off this local chart have a uniform strict margin by compactness and the preceding complete ordered-pair proof. The same argument with the positional errors and the local inverse Lipschitz bound gives injectivity across the seam. Every estimate is uniform in the real pitch. The return annulus is strictly separated from this neighborhood. Finally take \(d\) small enough for the initial diameter to stay below 7.15.

## A positive-width material strip controlling its end pose

In a Euclidean rectangle of length \(21/25\) and half-width \(1/100\), use six oblique bending zones of thickness \(1/25\) measured perpendicular to their axes. Their axes meet the center line at \(x=3i/25\), \(i=1,\ldots,6\), and have the respective unit directions
\[
 (0,1),\ (3,4)/5,\ (-3,4)/5,\ (4,3)/5,\ (0,1),\ (-4,3)/5.
\]
The six zones are pairwise disjoint. Within each zone integrate the rotated transverse unit tangent \(R_a(\alpha S(u))b\), where \(b\) is the forward planar unit perpendicular to axis \(a\), \(u\) runs from 0 to 1 across the zone, and \(S=10u^3-15u^4+6u^5\). The map transports the axis unchanged. Planar pieces begin and end with the accumulated proper rigid pose. This gives a spatially \(C^2\) isometric immersion of the complete rectangle for six independently variable angles. At \(.020<\alpha_i<.028\) the maximum absolute curvature is at most \((15/8)(.028)/(.04)=1.3125<1/.75\). Every pair is joined by its straight material geodesic of length below .841. The short-path lemma prices both surface-normal balls at .75. The full differential rotates any material direction through less than .168 radians from its initial orientation, so its projection along the material chord also proves embedding.

For one hinge centered at \(p\), with thickness \(\ell\), the outgoing pose is \(p+R_a(\alpha)(x-p)+t\), where
\[
 t=\ell\int_0^1 R_a(\alpha S)b\,du-\tfrac12\ell (b+R_a(\alpha)b).
\]
Its infinitesimal twist has angular part \(a\) and linear part \(p\times a+t'-a\times t\). Transport each column by the preceding actual rigid poses. At the six angles \(\alpha_i=1/40\) the determinant is bounded by the following two integers divided by \(10^{36}\):
\[
[203931250116884737328790893188,\ 203931250116884737328790893246].
\]
The [integer checker](../scripts/r940_certify_six_rigid_controls_on_a_positive_width_flat_strip_with_rounded_oblique_hinges.js) integrates powers of the quintic exactly with outward rational bounds, encloses sine and cosine through degree 15 with their degree-16 Taylor remainder, and expands the six-column determinant. The inverse function theorem gives an open neighborhood of actual relative rigid poses.

For use on the true outlet, scale the rectangle by a fixed small factor \(q>0\). Keeping the angles fixed multiplies the twist determinant by \(q^3\). As a function of the common nominal angle, the determinant is real analytic and the verified value shows it is not identically zero. Consequently one can choose arbitrarily small nonzero nominal angles with full rank, in particular \(o(q)\) as \(q\) decreases. Take \(q\ll d\) and attach the inlet isometrically along a subinterval of the straight free edge, with the outlet tangent plane providing the frame. The small neighborhood of all six working angles can be chosen so that the material second derivative of the coupon is uniformly small. Where the coupon departs from its reference plane it is at least a fixed multiple of \(q\) past its entry; relative to the reference plane its displacement is \(o(q^2)\), with normal drift \(o(q)\). The remaining planar material near this entry lies on the opposite side of the entry line. These errors are absorbed by its strict normal-ball margin for cross pairs. The other feet on the tongue, old strip and return annulus have the strict margins just proved. Shrinking the working pose neighborhood if needed also preserves the initial diameter and the unchanged signed and terminal witnesses. A continuous path of sufficiently small outlet-pose adjustments lifts by the local inverse to continuous controls on this fixed reference rectangle. This construction supplies one positive-width outlet on the actual old component. Matching a second full boundary to it would require additional geometry.
