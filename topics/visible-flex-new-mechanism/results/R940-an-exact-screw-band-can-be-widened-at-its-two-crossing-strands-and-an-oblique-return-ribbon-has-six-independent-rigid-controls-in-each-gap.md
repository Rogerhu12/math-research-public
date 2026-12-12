# A wider screw crossing and independently movable finite-width return arcs

The screw annulus now has an initial clear distance greater than 3.27186 between its two original crossing strands. A single fixed metric still holds exactly at every pitch. Its diameter is below 6.976110 initially. Four and six actual quadratic marks certify discrepancies greater than 2.47151 and 2.37932 for the proper and reversed rigid poses respectively. Its unmarked endpoint discrepancy exceeds .00954. A finite-width return annulus with oblique rulings gives exact local control of the relative rigid pose of marked arc blocks. Its placement must respect the initial distances between the original strands and the inserted material.

## Why the initial return point matters

In the previous rigid return example let x be circle station 122/128, and P and Q the old material points (95/128,+7/20) and (33/128,−7/20), writing the first coordinate as a fraction of the old transverse period. Direct rolling-metric short-chord comparison on any complete surface of reach r gives intrinsic distance at most 2r asin(d/(2r)) for each Euclidean chord d<2r. Concatenating at x and comparing the two bilipschitz endpoint metrics implies

    |P₁−Q₁| ≤ sqrt((1+ε)/(1−ε)) · Σ 2r asin(|x−Pᵢ|/(2r)),

where the summands are the two initial legs. Here the required r exceeds .6959 by the initial diameter lower bound of the old annulus. Directed calculations give initial leg lengths below 1.093985072 and .649327881 and a terminal original chord above 3.958573790. The elementary bound asin(t)≤πt/2 gives an upper bound 2.738395060 at one part per million. Every point in the closed .29-neighborhood of x likewise has both legs shorter than 2r, and their enlarged sum times the same factor is below the terminal chord. This excludes any placement containing even one such initial point, independently of its later pose. The two positive-width exact pieces and the reach-free closed torus in the previous construction retain their stated properties.

## Changing the actual screw strip

Use the meridional frequency, r, ζ, U and pitch h of the original construction. Replace U by U+(2/5) sin⁷(w/2), with the same material interval |s|≤7/20. The new boundaries in space move with the added angular shift. In the static first fundamental form replace l by l+(7/5)sin⁶(w/2)cos(w/2), leaving E and K unchanged. The signed transverse primitive remains periodic on the original 4π period. All-pitch checks of the three possible equal-radius partners use 48 pitch intervals and 1,024 transverse cells. The full angular span is below .964675 turns. The 98,616 remaining pairs have positive separation in (Δζ,ΔU); the other 48,840 pairs are handled by strict monotonicity on a meridional branch or the local radius reflection. At pitch zero the two positions over (r,z)=(2.4,3.2) have angular centers ±1.1 and vary by ±.35 on each arc. Their closest physical distance is 4.8 sin(.75)>3.27186.

The initial/terminal proof encloses 147,456 genuine transverse cells and uses a quaternion eigenvalue bound for each of the two finite marked measurements. The terminal radius cover uses |sin⁶(w/2)cos(w/2)|≤(6/7)³/√7<1/4. It gives initial diameter at least 6.968447300 and terminal diameter below 6.949363897. Smoothly restricting to a thinner material interval between fixed marked stations also preserves the whole metric, all retained material witnesses and the endpoint comparison when the two diameter-lower-bound feet are retained. Quantitative rolling for a closed connector remains open.

## Actual finite-width control of ruled return blocks

In the circle frame of the previous result let C=a e(u), T=e′(u), n=e cosβ+t sinβ, V=T×n, with its published a=2.21424 and six Fourier coefficients for β. Change the ruling to L=V+qT with q=1/16. For a scalar field c(u) integrate

    A′=A[cL]×,    d′=−A[cL]× C,    Y=A(C+vL)+d.

Here [v]× is cross product by v. Direct differentiation gives Y_u=A(C′+vL′) and Y_v=AL. Thus every entry of the metric agrees with the same static return metric for every transverse coordinate v. For controls supported away from endpoints, both A and d are constant near them. At c=0 the derivative of the terminal proper rigid motion is the integral of c(L,C×L). The signed determinant of the six rows at u/(2π)=(131,52,176,80,18,162)/192 belongs to [.18632590860,.18632628192]. Since the rows are real analytic on the circle, their span on each nonempty open angular interval is six-dimensional. Six sufficiently small, disjoint smooth control bumps within that same interval give a locally invertible endpoint map. This yields exact independent small rigid placements on finitely many marked disjoint blocks with positive intervening gaps. In the last gap impose the actual residual rigid inverse to close both the position and frame. Smooth compact support gives matching end derivatives. This yields genuinely noncongruent registered return worlds when two nonempty marked blocks have different assigned poses.

At v=0, in the orthonormal tangent frame T,V with the normal n, the second form multiplied by a is

    [−cosβ, β′; β′, q² cosβ−2qβ′] + c (1,−q)ᵀ(1,−q).

On 16,384 angular intervals the uncontrolled focal fraction at radius .714 is below .82197725. The complete two-sign curvature window holds uniformly for −.82264832<c<1.73425683, by the rank-one determinant test against both signs. Any compact control family strictly inside that interval has a common positive transverse width with strict focal clearance. The embedded core circle and strict focal slack give a positive-width self-rolling ribbon for sufficiently small controls near zero, using the compact off-diagonal margin and the local graph criterion. The admissible initial placement of this ribbon relative to the widened screw strip and the metric of the connecting material are separate geometric requirements.

[Published screw source](./R940-an-exactly-isometric-screw-annulus-with-a-closed-figure-eight-quotient-attains-both-macroscopic-signs.md) · [Original return shape and poses](./R940-a-rigid-twisted-return-band-links-the-exact-screw-strip-and-keeps-one-common-metric-on-two-positive-width-parts-of-a-closed-torus.md) · [Reproducible interval checks](../scripts/r940_open_the_actual_screw_crossing_and_certify_the_oblique_return_rulings_and_a_three_point_shortcut.js) · [Actual witnesses](../computations/20261212-widened-screw-crossing-and-finite-width-ruling-controls.json)
