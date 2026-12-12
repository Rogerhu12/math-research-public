# Both principal curvatures of the changed screw meridian stay strictly below the focal bound at every pitch

On the [actual changed meridian with pitches from −.245 to 1.557](./R940-a-new-initial-screw-phase-and-meridian-fit-the-inward-hull-and-marked-displacement-after-the-four-ball-obstruction.md), all principal curvatures have absolute value strictly below `1/.87` everywhere. This includes both turning latitudes, every material latitude in between, and all longitudinal parameters of the complete analytic screw-cylinder extension. Of 90926 real material–pitch rectangles, 45719 are positive terminal rectangles and none remains undecided. The initial inward-center diameter and endpoint material discrepancies previously certified on the restricted positive-width strip apply to this same family.

Write the metric as `j²dξ²+dρ²`, with `dρ=√K dw`. Put `a=j², u=j_ρ², T=h², y=ω², k=−j_ρρ/j`. In the orthonormal frame tangent and orthogonal to the screw orbit, the first diagonal entry `q` of the second fundamental form satisfies

```
a² q² = y(a−T)−a u
a² m² = y T
q trace(S) = k+q²+m² = (ak−u+y)/a .
```

Let `R=.87`. The directed checker verifies `−1<R²k<1` and, away from the simple turning points, positivity of

```
P = (1/R + Rk)² [y(a−T)−a u] − (ak−u+y)² .
```

This is `a²q²[(1/R+Rk)²−trace(S)²]`. It makes `det(I±RS)>0` for both signs, and the curvature bound follows from the sign of the determinants and `|R²k|<1`.

The frequency is the maximum of a smooth function of `w,T` on the angular circle. The initial proof gives one nondegenerate maximum `α(T)` in a fixed core with `j′>0`; implicit differentiation shows that `α` decreases and `y` increases with `T`, with `dy/dT=y/(j(α)²−T)`. This gives directed enclosures for the correlated first derivative of `P` throughout each rectangle, including rectangles with `T=0`. On a neighborhood of a turning latitude, `q` vanishes simply as a signed function of `w` and the physical immersion is smooth. Hence `P(α)=P_w(α)=0`. The checker verifies `P_ww>0` on a single interval containing both the entire rectangle's latitudes and every possible maximum at its pitches. The resulting lower bound on `P/(w−α)²` is strictly positive. Since `a²q²=O((w−α)²)`, the positive margin transfers to the limiting actual curvature at the turn. Of all accepted terminal rectangles, 4221 use this argument and 41294 use the joint centered first-order enclosure. Angular periodicity gives the second half of the transverse period.

The result covers focal obstruction on an infinite complete extension. Ordinary nonlocal feet, balls on opposite sides of a closed completion, the completion itself and its diameter are separate questions.

[Reproducible certificate](../scripts/r940_cover_both_curvature_signs_of_a_screw_meridian_without_dividing_by_the_turning_principal_entry.js) · [Complete interval counts](../computations/20261212-full-two-sided-curvature-check-on-the-revised-screw-motion.json)
