# A new initial screw phase and meridian fit the inward hull and marked displacement after the four-ball obstruction

The earlier motion at pitch 1.579 has a closed-completion obstruction from four genuine signed ball centers. This new motion changes the physical meridian, shear, width, initial pitch and terminal pitch. With trial `R=.87`, its whole initial inward-center diameter is below `6.914943`, and the union and convex hull of those radius-`R` balls have diameter below `8.654943`. Against the complete initial diameter budget `8.7=10R`, both actual material endpoint measurements exceed `2.73`, with required threshold `2.61`.

Use the screw immersion and the definition of `f,ω,U,Z,r` from [the first changed meridian](./R940-a-changed-screw-meridian-fits-its-initial-inward-rolling-balls-below-the-closed-diameter-budget.md). Its new rational data are

```
j = 2.674 + sin w − .050 sin(2w) + .003 sin(3w)
Z′ at h=0 = 1.483 sin(w/2) [1 + .117 cos w + .030 cos(2w)]
L = .655 sin(w/2) + .874 sin⁷(w/2) + .123 cos(w/2)sin w + .353 sin(2w)
|s| ≤ .046, h ∈ [−.245,1.557].
```

The qualification of the initial phase matters. It already has nonzero screw pitch, azimuthal normal component, and a nonconstant phase primitive. The exact common metric at all phases is `j²d(s+L)²+[j′²+(Z′ at h=0)²]dw²`. On the entire pitch interval the maximizer is unique and nondegenerate. Its core logarithmic second derivative is below `−.892555`, with the outside strictly lower than an attained core value by over `.10816`. The initial and terminal maximizers are close to `−.00329852430` and `−.29897179920`.

For the actual initial phase let `g=j²−h²` and use local cylindrical normal components `N=(√g Z′,h r′,−√g r′)/(j√K)`. Its inwards-center horizontal coordinate is the complex number `(r−R N_r−iR N_φ)exp(iω(s+L+U))`, its height is `Z+h(s+L+U)−R N_z`. The checker integrates the real primitives over 196608 intervals and keeps the complete ranges across each of 2048 closed latitude cells. It uses the true phase change from the azimuthal component of the normal, including a directed arctangent. Across every pair of cells it includes every pair of independent longitudinal coordinates. These 2098176 cell pairs prove the inward diameter bound. The terminal phase uses 98304 intervals. Five positive-sign and seven negative-sign material feet, with integer weights, have directed discrepancy floors `2.7369181359` and `2.9563373363` after subtracting the weighted position uncertainty. The material indexing in the receipt is `2j+d` for `w=4πj/96, s=(2d−1)·.046`.

As a diagnostic, at each endpoint a separate 72-latitude grid with the two material interval ends checked every pair of positive-center and negative-center two-point clouds with weights from `.2,.4,.5,.6,.8` and included singletons. The terminal four stations responsible for the previous obstruction now have negative excess about `−1.100` at equal weights. None of the finite scans detected a positive excess. The continuous multi-center problem, complete signed and ordinary foot bounds, joining both boundaries on a compact body, and that body's actual diameter remain open.

[Directed checker](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js) · [Actual two-phase receipt](../computations/20261212-second-changed-screw-actual-two-pitches-metric-and-interior-hull.json) · [Prior four-center obstruction](https://github.com/Rogerhu12/math-research-public/commit/373e05b5e85f943eb6a790ba934f9be8a81115a4)
