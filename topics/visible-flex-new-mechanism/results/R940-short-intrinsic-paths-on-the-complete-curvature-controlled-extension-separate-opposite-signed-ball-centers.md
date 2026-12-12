# A short intrinsic path separates two ball centers of opposite orientation on the complete extension

On the actual revised screw meridian the full two-sided curvature radius is strictly greater than `.92`. The same [curvature polynomial](./R940-the-changed-screw-meridian-has-a-two-sided-focal-margin-through-every-pitch-including-the-turning-latitudes.md) at radius `.92` certifies all 253078 material–pitch rectangles, including 9683 accepted by a directed second derivative at the turning latitude; 126795 positive leaves and zero unresolved. This stronger radius applies throughout the complete smooth immersed screw cylinder. The intended closed-body radius is `.87`.

The following geometric conclusion now handles both ordered ordinary balls and balls on opposite sides whenever a pair of retained feet admits a path in the complete extension of length at most `.92`. No injectivity of the complete extension in the ambient space is needed.

Let a complete, cooriented immersed surface in Euclidean three-space satisfy `|S|≤1/r`. Let `p,q` admit a connecting path of length at most `r`, and let `0<R≤r`. Then

```
|p−q ± R(Np+Nq)| ≥ 2R .
```

Take a unit-speed minimizing geodesic of length `l≤r` and its midpoint `o`. Over the open disk of radius `r` in the tangent plane at `o` there is one graph of the immersion containing `o`. To construct it, lift horizontal rays from the origin using the inverse differential of the projection. Up to intrinsic arclength `s<πr/2` the normal turns by at most `s/r`. Thus the projected distance covered is at least `r sin(s/r)`. Completeness gives the lift as long as the projected radius is less than `r`; smooth dependence on the ray supplies a single graph. A point of the graph above radius `ρ<r` lies within intrinsic distance `r asin(ρ/r)` of `o`. Both halves of the chosen geodesic stay in this graph by local uniqueness of projection lifts.

Both endpoints and their entire normal segments of length `R` project into the concentric disk of radius at most `l/2+R sin(l/(2r))<r`. Every graph point over the segment between the balls' centers has distance at most `l/2+πr/2<πr` from each foot. For completeness, a length-`L≤πr` minimizing geodesic in the immersion has ambient curvature at most `1/r`. Write `α=L/(2r)`. The chord has length at least `2r sin α` by projecting onto its midpoint tangent. Its angle to the initial tangent is at most `α`: for every initial normal unit vector `u`, let `v=sinα T₀−cosα u`. The geodesic tangent at arclength `s` has scalar product with `v` at least `sin(α−s/r)`, by its turning bound and `0≤s/r≤2α`. Integration gives a nonnegative scalar product between the chord and `v`. This proves the angle bound and hence `2r|N₀·(q−p)|≤|q−p|²` for these short geodesics, also in reverse order. Accordingly both open balls avoid every point of the intervening graph.

Starting at each foot, the corresponding open normal segment goes to its prescribed side of the graph, since it stays inside its tangent ball and above the projection disk. Opposite ball centers are on opposite sides. If their distance were less than `2R`, the segment between them would lie entirely in the union of the two open balls. Its projection stays inside a convex subdisk, so it must cross the separating graph. This proves the stated inequality including equality by continuity.

The result provides a certified neighborhood of the diagonal for the new positive-width strip even when the shortest path leaves the strip. Other pairs and the global closing surface remain to be checked.

[Stronger-radius interval receipt](../computations/20261212-stronger-curvature-slack-of-the-revised-moving-screw-meridian.json) · [Checker, run with argument 92](../scripts/r940_cover_both_curvature_signs_of_a_screw_meridian_without_dividing_by_the_turning_principal_entry.js)
