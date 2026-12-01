# Directed six-jet criterion for a complete toroidal normal tube

This is a continuous geometric criterion for the actual position field. It can be applied after adding the full Cartesian correction to the native six jets. The criterion by itself does not assert that the unprocessed material domain has been covered.

Let F:T²→R³ be C², with a consistently oriented unit normal n, and let R>0, r>0. Write rho=|(F_x,F_y)|, e_rho=(F_x,F_y,0)/rho and
\[
 W=F-R e_\rho,\qquad
 C=F_x n_y-F_y n_x.
\]
Subscripts x,y in this display denote world Cartesian components, not material derivatives. Suppose, at every material point,
\[
 \rho>r,\qquad |\kappa_i|<1/r,\qquad
 W\cdot n>r,\qquad
 \frac{R C^2}{(\rho-r)^3}<2.
\]
Also suppose the two-angle map
\[
 \pi(F)=\big(\arg(F_x+iF_y),\ \arg((\rho-R)+iF_z)\big)
\]
has degree of absolute value one. These conditions imply that F is an embedding and that its reach is at least r.

## Proof for every normal offset and every pair of points

For a fixed material point set F_s=F+s n, |s|<r. The curvature bound makes I−sS invertible, so every F_s is an immersion with the same oriented normal n. The axis cannot be reached, since rho_s≥rho−r>0.

Set f(s)=W_s dot n, with W_s=F_s−R e_rho_s. Along this straight normal segment the scalar C is unchanged. Direct differentiation gives
\[
 f'(s)=1-\frac{R C^2}{\rho_s^3}.
\]
For negative s, f'(s)≤1 implies f(s)≥f(0)+s>0. For positive s, the assumed offset factor and rho_s≥rho−r give f'(s)>−1, so f(s)>f(0)−s>0. Thus W_s is never zero, and every offset is transverse to the radial fibers of the two-angle projection.

The composition pi∘F_s is consequently a local diffeomorphism of compact connected tori. It is a covering map. Its degree is unchanged along s, so absolute degree one makes it a global diffeomorphism. In particular every F_s is embedded.

It remains to exclude intersections of different offsets; separate embeddedness is not enough. Fix one pair of angular coordinates. Its unique point on F_s lies on one radial fiber, with positive radial coordinate a(s). Differentiating while keeping the angular coordinates fixed and taking the inner product with n yields
\[
 a'(s)\,\frac{W_s\cdot n}{|W_s|}=1.
\]
Therefore a'(s)>0. Every normal offset is strictly ordered along every fiber. The complete normal map (p,s)↦F(p)+s n(p) is injective for |s|<r, including pairs with unrelated material labels. Every point at distance below r from a compact surface has a nearest point and its displacement is normal. Injectivity therefore gives unique nearest points and reach(F(T²))≥r.

For a time-dependent C² family, the same uniform inequalities and degree condition apply independently at every time. This covers all intermediate surfaces, not just endpoint or vertex tests.

## How to retain degree one under a complete correction

Assume a native parent P already has absolute degree one. Let its distances from the z-axis and from the core circle {rho=R,z=0} be at least a0>0 and b0>0. If
\[
 \sup_p|F(p)-P(p)|<\min(a_0,b_0),
\]
the straight position homotopy P+lambda(F−P), 0≤lambda≤1, avoids both singular sets of pi. This follows from the fact that distance to any closed set is 1-Lipschitz. Hence pi∘F has the same degree as pi∘P. The intermediate homotopy is not assumed embedded. A parent lower bound on W dot n is also a lower bound on its distance |W| to the core circle.

This permits the actual full correction to move every original material point, including marker neighborhoods and seams. The complete C0 bound and native distance margins must belong to that same field and that same parent.

## Exact local predicates from one actual position and its derivatives

Write v=partial_x F and u=partial_theta F in one material chart. The input consists of F,v,u,F_xx,F_xθ,F_θθ with directed component intervals. With the prescribed orientation, put A=±(v cross u), J=|A|, let g be their Gram matrix, and let Q_ij=A dot F_ij. Then |kappa_i|<1/r is equivalent to positive definiteness of both
\[
 Jg-rQ,\qquad Jg+rQ.
\]
This avoids estimating a floating eigenvalue or differentiating a separately fitted shape operator. The consumer checks g positive, J>0, both two-by-two Sylvester inequalities, rho>r, W dot n>r and the offset factor below 2. Every term is evaluated using the same actual six-jet box. A false interval verdict is unresolved or failed input, not proof that the exact inequality is false.

Source: scripts/3f95_root_complete_normal_tube_predicates.cjs, commit 76bfd9dd0201b5ec245a3dce51308c3541da14b1, SHA-256 c14e36246f2f3dbc6e1adf701167698e70a80167d6f0cdac490132ea4a3866fe. Its default R=69/80 and r=59/160 match the current R447 native geometry; both may instead be supplied explicitly as outward intervals for the chosen geometric bound. The original six-chart orientation uses minus the cross product.

Actual V8 algebra checks used the four cardinal meridian points of the exact round torus with R=69/80 and minor radius 2/5. All four pass at r=59/160. All four reject the curvature predicate at r=41/100, above the exact focal radius, and all four reject the support predicate with the reversed normal. These are exact consumer checks, not a certificate for an optimized R447 field.

A complete receipt must additionally record an exhaustive original material/time cover, every unresolved cell resolved, the common degree-one homotopy and the source/field identities. The local CLI explicitly does not assert completeness of a supplied list of boxes.

## Diameter and the ten-percent condition

If the actual initial field has a certified bound sup|F_0−c|<Dcap/2, then its diameter D is below Dcap. Taking r≥Dcap/10 gives reach≥.1D. The radius should therefore be compared with the same corrected field's certified diameter, not automatically with a larger historical parent bound.

For example, the current 665ab discovery field has a separate finite 17-phase observation with diameter sample 3.6648379742866477 and maximum curvature sample 2.7203009277897445. These samples do not prove a tube. They do motivate testing its actual continuous diameter against 3.67, and then r=.367 with curvature cap 1/.367. That would be a geometry bound on the unchanged physical field and unchanged metric, not a rescaling of either. Until those complete inequalities are proved, the historical larger-radius search failure remains only a failed numerical budget.
