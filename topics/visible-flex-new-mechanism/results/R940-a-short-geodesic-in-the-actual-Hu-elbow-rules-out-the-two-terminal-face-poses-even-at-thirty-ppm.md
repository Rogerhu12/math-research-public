# A material geodesic excludes the specified Hu terminal face pose at 30 ppm

For the [changed Hu elbow with terminal pitch .55 and yaw −.3](./R940-moving-the-two-Hu-rigid-faces-together-resolves-a-cross-face-contact-before-refitting-the-complete-transverse-section.md), the two complete rigid faces admit **no intervening surface** with reach at least .270259 and initial and terminal first forms within 30 ppm of one common tensor. The far face may undergo any additional spatial translation. The argument uses two physical markers of each face and a rectangular material strip. It makes no assumption about the other caps or the geometry of the two transition bands. The pitch and orientation of the far face are part of this result.

Write `s` for the longitudinal material coordinate and `v` for the initial meridian arclength. The initial form is `g₀=J(v)² ds²+dv²`. The initial bend turns monotonically through π, so its planar displacement from the near face gives `J≥1`. The near straight meridian has length `b=.064`, each curved bend `B=.4π`, and the midpoint of the far straight meridian is `vₘ=B+1.5b`. Put `L=vₘ−b=B+.032`, `η=.060`, and `S=.392`. The terminal near face is the actual flat patch `(s,0,v−b/2)` on `0≤v≤b`.

Write `ε=30×10⁻⁶`, `α=√((1−ε)/(1+ε))`, `β=1/α`. The two comparisons with a common metric imply `α²g₀≤g₁≤β²g₀`. Fix the upper material route from `A₀=(−S,b−η)` to `B₁=(−S,vₘ)`. Among paths in the rectangle `[−.4,.4]×[0,vₘ+.005]` choose a length minimizer for the terminal form. Its length is at most `βD` by the original coordinate path, where `D=L+η`. No point of the minimizing path is on the rectangle boundary. Indeed, its length there would be bounded below by α times the least Euclidean broken length via that side. On either longitudinal side this is at least `√(D²+4(.4−S)²)`. On either meridian side it is at least `D+2δ` with `δ=.004` or `.005`. The three lower bounds after multiplication by α each exceed `βD`. Thus every such minimizer is a true interior geodesic. This also prevents shortcuts through either longitudinal end from entering the argument.

From `A₀` to its first crossing of `v=b`, the geodesic is a straight segment in the planar terminal face. Its length `l` is at least η. The remaining path, even with a changed longitudinal station at the crossing, must have length at least `αL` by its material meridian displacement. It follows that `l≤βD−αL` and that the tangent at the crossing makes angle at most `θ<.052` with the positive vertical, since its vertical component is `η/l`. The remaining length is at most `Λ=βD−η`.

The Euclidean curvature of a unit-speed interior geodesic is its normal curvature, bounded by `1/R` if `R=.270259` is a lower bound for reach. Its projection along the *downward* vertical, starting at the crossing, therefore grows at rate at most `cos(max(0,π−θ−u/R))` at arclength `u`. The primitive of this nondecreasing rate is convex and zero at zero. Since `Λ≥πR`, the maximum allowed drop over all final arclengths in `[0,Λ]` is at most the larger of zero and

\[
 \Lambda-R(\pi-\theta-\sin\theta)\;\le\;\Lambda-R(\pi-.104)<.467745 .
\]

The lower meridian route is obtained by the true half-turn `(s,v)↦(−s,b−v mod 2(B+b))`. It gives the same upper bound for the opposite vertical drop. Only the unshifted face positions and the initial metric have to respect this symmetry. The unknown interior surface can be entirely asymmetric, since the two minimizing paths are found separately.

At the far meridian midpoint both screw primitives vanish. In the [actual open screw formula](./R940-the-positive-side-of-the-Hu-elbow-has-an-exact-variable-pitch-immersion-and-a-single-normal-tube-across-both-parabolic-meridians.md) let `p=.55`, `γ=−.3`, `r=√(J_F²−p²)/ω`. The unshifted upper and lower drops are equal to

\[
  d_*=.032+\sin(.3)\,r\sin(\omega S)+\cos(.3)\,pS .
\]

The initial curvature profile is symmetric across the midpoint of a bend. Its turn therefore satisfies `ϑ(B−v)=π−ϑ(v)`. Integrating the horizontal tangent `−sin ϑ` gives `J_F=2C−1`, where the established estimate is `1.901<C<1.923`. At the parameters used here the stationary root lies in `(.043,.048)` by checking the two endpoints in its equation. Directed interval evaluation then gives **`d_*>.4693015`**. Any fixed translation of the far face changes the two signed drops to `d_*−h_z` and `d_*+h_z`. Their maximum is at least `d_*`, strictly above the geodesic bound.

This explains the apparent opening in the earlier five-time finite contact test. The surviving sampled windows did not include this vertical constraint. With the protected faces as specified, additional physical coefficients inside the transitions cannot recover the required geometry and fixed metric. Pitch, orientation or the physical faces themselves must change. [Directed integer-interval verification](../scripts/r940_certify_the_two_opposite_Hu_chord_drops_with_a_constrained_material_geodesic_at_thirty_ppm.js)
