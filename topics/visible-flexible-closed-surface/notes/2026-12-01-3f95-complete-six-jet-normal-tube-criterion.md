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


## Polynomial curvature predicates and correlated rotation, 08:46 UTC

The current local predicate source is commit eecde0d14d45389c1e801e000078a86aab3c0430, SHA-256 ea0992b3087e2f55448202ce45f11918a102d3ba68c688bd0dc2066893b379a9. In addition to the original two Sylvester tests it accepts an equivalent exact scalar formulation, which can give a tighter interval enclosure. Put G=det(g)=J², T=g_22 Q_11−2g_12 Q_12+g_11 Q_22 and B=det(Q). Then tr(S)=T/G^(3/2) and det(S)=B/G². With S0=G²+r²B the three sufficient inequalities are

\[
 r^2T^2<4G^3,\qquad S_0>0,\qquad S_0^2-r^2T^2G>0.
\]

For completeness, the latter two say that both characteristic values det(Id+rS) and det(Id−rS) are positive: their sum is positive and their product is positive. Since S is self-adjoint for the positive definite g, its roots are real. The first inequality excludes the two alternatives where both roots lie above 1/r or both lie below −1/r. Thus both principal curvatures lie strictly between −1/r and 1/r. The trace condition is essential; the determinant product alone does not give the claimed curvature bound.

The implementation still first checks positive area and positive g on the same actual six jets. Its curvature test accepts either the original Sylvester proof or these three polynomial inequalities. A rejection by both directed formulations does not prove failure of the exact geometry. The new polynomial formula was executed against 1250 exact rational spectrum cases: both eigenvalues range over the 25 quarter-integers from −3 through 3, with each pair represented in two material bases, the identity and the nonsingular matrix ((2,1),(1,3)). Every strict inside/outside decision agrees with the exact roots, including roots exactly ±1 and cases with two roots beyond the same endpoint. These are consumer checks, not a cover for any fitted surface. The CLI now emits bounded counts and digests only; complete box arrays stay temporary on the runner.

The complete correction evaluator now has the API sixAtRelativeAzimuth(qjets,theta,h), at commit 6f5eb4ec26090dcaa4f7ef354d1ed11d7b31ddb0 and SHA-256 338a4cf1354bd27c693551b649a740284480bfc2ee60f7644e68875d5573732c. Here theta=u−rotation_rate*h is supplied directly by a correlated chart. Both returned rotating and world six jets retain all radial, Fourier and temporal controls; world jets still rotate by the same Q(rotation_rate*h). Material derivatives are taken with h fixed, so partial_u=partial_theta. The original six(qjets,u,h) API is an unchanged wrapper around this core.

Six legacy requests with phase and meridian intervals were compared bit for bit with the prior d5cbc implementation, and six exact phase requests compared the old and relative-angle APIs. All 432 scalar intervals agree. In a separate exact single-harmonic field at rotation rate one, theta in [−1/1024,1/1024] and h in [0,1/4], the rotating position's y interval has width 0.000001907348935977415 through the correlated API versus 0.0004953509312081341 through (theta+h)−h. This only removes interval dependency; it neither changes nor approximates the physical field.

## An actual corrected candidate has now paid its own diameter

The [actual three-step field](2026-12-01-3f95-r262-actual-three-step-r447-diameter.md), coefficient SHA-256 6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b, has its own complete directed initial bound D≤3.6685086914405443, paid on 1,536,000 exterior cells plus the unchanged native inner regions and its own full correction. Its frozen initial metric is 03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8. Consequently a proved tube r=.367 for this same field would meet reach≥.1D. That field's full corrected tube remains a separate computation. This diameter is not assigned to the six-step 665ab field or to later fixed-metric corrections.


## Exact-input reuse in the correction evaluator

The later evaluator at d2c65f451f85338cbe535ae671c820d624a77da3, SHA-256 aba7709007c9366f4dcdfcc26b7f78643b7c315d4045c1aba8ee9af3d1398e57, caches only functions of exact interval endpoints and immutable copied controls. Meridian/time Bernstein contractions use the same sequence of directed arithmetic as before. The time endpoint is part of the cache key. Angular sine/cosine pairs are reused for the three spatial derivative orders, and the same phase rotation pair is reused for all six vectors. The control cache contains at most 16 entries and at most 65,536 scalar intervals; oversize entries are evaluated without caching.

The executed comparison used a nonzero 12-span, nine-mode, time-degree-two field with literal controls c_i=(((73i+29) mod 137)−68)/2^19, phase endpoint the binary64 value Math.PI/3, and rotation rate one. The two radial intervals were [1/8,17/128] and [127/512,129/512], with q_x=1/3 and q_xx=−1/11. Each was evaluated at 12 angles k*pi/6 and on the closed phase interval [1/8,1/4]. All 864 scalar intervals from 24 full six-jet queries are bit-identical to the prior 6f5eb4ec source. In the same V8 execution the prior version used 4521 ms and the reused version 657 ms, with 22 control-cache hits, 12 angular-cache hits and 23 rotation-cache hits. These timings describe that test only. They are not a new surface, proof of a geometric predicate, or change to any frozen production run.

The independently executed [R453 complete tube](../results/R453-three-step-corrected-complete-normal-tube.md) uses its already frozen f0de99f0 tree, not this later cache version. Its 28,008,504 tested boxes, 26,043,441 certified terminal leaves and total mass 16 were independently checked against the completed log before indexing.
