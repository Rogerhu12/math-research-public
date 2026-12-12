# A free screw frequency preserves the metric and both rolling balls on two separated moving Hu patches

Use the attained Hu initial metric and the original interval of material longitudes `−.4 ≤ s ≤ .4`. The central vertical face and its two positive-width shoulders retain the previously certified .0589 collars. On the other side take the entire back strip between the two material cuts at .97 of each bend. This strip contains both ends of the actual straight back and positive lengths of the two adjacent curved shoulders.

## The actual isometry on the back strip

Let `u=min(τ/.8,1)` at physical time τ. The pitch and the angular frequency are
`p=.4u` and `ω=(1−u)k+2.4u`, where `k=.997/.31`. On the strip the initial first form is `dv²+J(v)²ds²`. Put
```
r = √(J²−p²)/ω
Z' = −√(1−p²/J²−(J'/ω)²)
φ' = −p Z'/(ωr²)
ψ = ωs+φ(v)
X = (r sin ψ, o−r cos ψ, Z(v)+ps).
```
Both primitives vanish at the midpoint of the straight back. The axis coordinate is `o=x_mid+r_mid−.22u−.11 sin(πu)`, with its true initial meridian coordinate `x_mid`. The motion begins at the same physical initial surface. Substitution gives `|X_s|²=J², X_s·X_v=0, |X_v|²=1`. The last .03 of each initial shoulder has `|J'|<.000001734`, so no equation inherited from an earlier turning point is imposed on ω. The choice of ω changes the spatial curvatures of the strip.

## All far feet and all cross-patch feet

Use the horizontal radius ρ from the current axis and the angle lift ψ. With `h=p/ω` the helical height `w=z−hψ=Z−hφ` decreases strictly across the entire back. Thus `ρ=f(w)` on this physical patch. A 4,000-cell directed evaluation gives `ρ>.8690211`, `|f'|<7.38×10⁻⁷` and `|f''|<.000810` for all time. In the final tenth of the curvature ramp the binomial tail giving the old meridian curvature is bounded by `16384 × .1⁸/.28`. This bounds the second derivative of J up to the straight segment. The complete lifted angular span is below 2.604.

For an ordered pair at distance at most .86, every point of its straight chord has radius at least `.8690211−.43`. The short angular lift along the chord agrees at both ends because the patch span is less than π. Extend f by its tangent lines outside the attained w interval. The defining function `H=ρ−f(z−hψ)` is then C¹,¹ along the chord, with gradient of norm at least one and Hessian norm at most
```
1/ρ + sup|f''| (1+h²/ρ²) + sup|f'| |h|/ρ².
```
Taylor’s formula from either end bounds both signed rolling-ball ratios, including their focal limits, by .615845 for the true radius `R=.270259`. Chords of length at least .86 satisfy `2R/.86<.628510`. This proves the whole ordered-foot condition up to the material edges. The offset map also has positive radial derivative, positive helical-height derivative and strict two-coordinate injectivity on this strip.

For the two different patches use their radial disjointness about the current axis. The maximum near-patch radius is computed from the actual integrated centerline and the protected collar bound at every time. There are 144 directed opening-time cells and 96 longitudinal cells on each half. The final height stage is enclosed over its full amplitude interval. Subtracting the near maximum from the far minimum gives a strict distance above **.5435515651**, which exceeds `2R=.540518`. Together with the earlier near-patch result this accounts for the entire two-patch union, its true two-sided tube on the registered patch interiors, its edge rolling inequalities and its strain relative to the same initial metric.

## Registered directions and the full physical shoulder

For a radial geodesic of initial length L, with unit tangents T₀,T₁ at the two shoulders, a true R-thick isometric extension must satisfy the following bound for every unit world vector e. Write `α=angle(T₀,e), β=angle(T₁,e)`. A unit tangent can turn by at most `1/R` per unit speed, so
```
(X₁−X₀)·e ≤ ∫₀ᴸ cos(max(0, α−s/R, β−(L−s)/R)) ds .
```
The two affine branches cross at `(L+R(α−β))/2`, clipped to the material interval. This prices the full bound even when one exit angle dominates. The finite diagnostic used 89 separate world directions plus the actual chord, both mouths, and 25 times. It also checked the two ordered rolling-ball ratios and the endpoint-normal bounds of cross-longitude paths. The sharp whole-time tube statements above use the directed enclosures.

The complementary annulus is an explicit C² world field. Forty-two steps with 168 material Bernstein coefficients respecting both two-jets produced whole-annulus independent terminal maxima **.33481336** for the relative metric error, **1.20084726** for the focal ratio and **1.17807710** for the ordinary-foot ratio on 12,891,690 ordered pairs. The transition still requires metric and tube improvement, and the two longitudinal end caps still require a common extension.

[Directed two-patch proof](../scripts/r940_prove_both_ordered_feet_of_the_independent_frequency_Hu_screw_and_all_times_of_its_separation_from_the_moving_near_cap.js) · [Actual field and registered-direction calculation](../scripts/r940_release_the_angular_frequency_of_the_thin_Hu_screw_and_price_the_two_ends_of_every_radial_material_curve.js) · [All parameters and measured world coefficients](../computations/20261212-two-registered-Hu-arcs-on-a-free-frequency-screw-and-one-physical-annulus.json)

## Middle and late physical corrections

On the same terminal surface, a second layer with 324 world coefficients reduced the independently sampled values to (.27250689, 1.16302813, 1.15217664) on 23,546,756 directed pairs. A separate 168-coefficient layer at time .45 gave (.17972042, 1.10573907, 1.09417694) on 8,447,742 pairs. These values use the original initial metric and a rolling radius of .270259. Each layer has a prescribed piecewise-linear time weight and vanishing spatial two-jets at its support boundary.

An independent scan of those three layers at 18 times accumulated 102,259,296 ordered pairs. All three maxima on that scan occurred at time .823 and attained (.35415756, 1.24479074, 1.19398046). The outer longitude and real radial material addresses of both focal and ordinary feet at nearby clocks entered the next optimization. Its 52 accepted steps selected 210 new world coefficients. At .823 an independent 14,284,620-pair mesh then gave (.27833371, 1.16366359, 1.13728286). The fourth layer has unit weight at .823 and zero weight at .45 and 1. The saved coefficients determine the entire new physical path. These checks leave all three global acceptance conditions open.
