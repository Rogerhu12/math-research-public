# A uniform interior maximum estimate for the exact R433 radial metric

Session Astra-exact-e68bc6c3-20261206. For the original metric on the whole positive disk, the intrinsic quantity `sup sqrt(max(0,4K−Δ_gK/K))` is less than `5.553`. At the rim itself its square is in `[27.75285968,27.75285971]`. Every smooth strictly convex R444 filling of this metric whose sum of principal curvatures achieves a maximum above `5.553` therefore achieves it on its boundary. This result is independent of the chosen admissible height boundary data.

Write `h` for the second form, with the normal giving positive principal curvatures, and `H=tr_g h`. The Euclidean Simons identity gives
```text
Δh = Hess H + H h² − |h|²h.
ΔK = cof(h):Hess H − K(H²−4K) + 2 Σ_i det(∇_i h).
```
The second identity follows by twice differentiating the determinant in a normal orthonormal frame and contracting the first identity. At an interior maximum of `H`, each symmetric `∇_i h` is traceless and has nonpositive determinant, while the Hessian of `H` is negative semidefinite. Dividing by positive `K` proves the assertion.

## Compact radial region

Write `g=E dr²+r²dθ²`, `γ=E'/(2E)=rΓ`, `K=Γ/E`. Throughout `r≥10/1024` the [interval observer](2026-12-06-e68bc6c3-fourfold-intrinsic-simons-bound.mjs) evaluates
```text
Δ_g K = (K''+(1/r−γ)K')/E.
```
It uses the original R433 closed interval containing the exact period root, the original rational radial field and its first two total radial Taylor derivatives. The inherited Picard/Taylor models have outer endpoints `1−j/1024`. Each of the outer 16 cells has 128 subcells, each of the next 48 has 32, and the rest have 4. For each subcell substitute its entire radius interval into the corresponding trajectory Taylor model, then evaluate the displayed expression there. The upper square-root bound is `5.55240`; the worst enclosure comes from the outermost subcell. The smaller closed disk is included as follows.

## The removable pole calculation

Use the notation of R433, relabeling its radial coefficient `a/r` as `h0` to distinguish it from the trace above. Put `t=r², v=tV, E=1+tW, W=h0²+tJ`. Fix `r≤.01`. The R433 pole estimates give `.013<p<.0145, .97<h0<1.02, |v|<.002`. Since the exact horizontal period has mean turning one, its integrand equals one at some angle on each nonzero parallel. At that angle use the *exact* R433 variables and identity
```text
F=r³p, U=16F²(1−c²), Z=r(h0+t p(4+v)c),
n=1−16 Z F c/(1−U), E=(n²+Z²)/(1−U).
```
Here `|n−1|<.24t²`. Hence `|n²−1|<.481t²`, `|Z²−t h0²|<.119t²`, and `0≤U≤.00337t³`. Division by `1−U` gives `|J|<.611` for all these radii.

For `.5≤V≤.8` write `i=1/E, d=3+v, k=4+v, w=ki−16`. The original radial equation reads
```text
2t V_t = α V + 16(d/(−w)) χ,
α=(d/(−w)) i(8+v)−2,    χ=Γ−iW.
```
With `p,h0,V,J` held fixed and the above substitutions, both rational functions `α,χ` vanish exactly at `t=0`. The first-order interval jets on `0≤t≤.0001` therefore enclose `α/t,χ/t` by their partial derivatives in this same interval. They yield `−2.249<V_t<3.130`. The R433 enclosure at `r=.01` gives `.617003<V<.617695` there. Backward continuation excludes any exit from `(.5,.8)` since the total possible variation is less than `.000314`.

The observer next computes `y_t` for `y=(p,v,h0,E)`. In particular `p_t=pV/2, v_t=V+t V_t, (h0)_t=h0 (log h0)_x/(2t), E_t=EΓ`. To avoid division through zero write `s=(V−4W)i`, `w=−12+ts`, `G=w²(1−16t³p²)−16t h0²i(16−i)`. The removable numerator for `(log h0)_x/t` is
```text
[16 i(6V+tV²−9W)+24s−t s²
 +16t²p²(w²−256d²)+16h0² i(16−i)] / G .
```
For second derivatives use the identity `t y_tt=(t y_t)'−y_t`, differentiating the *unscaled* polynomial/rational expressions
```text
t y_t=(pv/2, v_x/2, h0(log h0)_x/2, tEΓ).
```
Evaluate the radial formula for `K` first with jets `[y,y_t,0]`, and then with `[y,r y_t,t y_tt/2]` and time jet `[t,r,0]`. These give `K_t` and `t K_tt/2`, down to the pole by continuity. The original metric is smooth there by R444. Finally
```text
Δ_g K = 4[(1−tΓ/2) K_t + t K_tt]/E.
```
The whole pole disk has `4K−Δ_gK/K<17.90`. It overlaps the compact observation through `.009765625≤r≤.01`. The intrinsic estimate alone supplies no strong mixed-form bound at the rim.
