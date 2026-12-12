# A changed screw meridian fits its initial inward rolling balls below the diameter budget

For the rational trial radius `R=23/25` and prospective complete initial diameter at most `10R=9.2`, one globally consistent choice of inward centers for the whole initial positive-width strip has diameter below `7.271183`. The union of all its radius-`R` closed balls, and the convex hull of that union, consequently have diameter below `9.111183`. On the same moving material the two endpoint discrepancies, minimized over translations and respectively proper or reversed orthogonal motions, exceed `2.86771522` and `2.92508282`. Each clears the macroscopic threshold `2.76` for that full diameter budget.

## The actual family

Use `w` modulo `4π`, `|s|≤9/100`, and `0≤h≤1579/1000`. Set

```
j  = 2.684 + sin w − .079 sin(2w) + .007 sin(3w)
v  = 1.441 sin(w/2) (1 + .043 cos w + .004 cos(2w))
K  = j′² + v²
L  = .780 sin(w/2) + .699 sin⁷(w/2) + .241 cos(w/2) sin w + .225 sin(2w).
```

The last term of `L` is periodic under a half turn of the transverse parameter. The meridian and shear change the actual spatial image of the restricted strip. Put `f=j² j′²/[(j²−h²)K]`, `ω²=max f`, `α=argmax f` on the transverse circle of period `2π`. Define

```
r = √(j²−h²)/ω
Z′ = sign(sin((w−α)/2)) · j √[K(1−f/ω²)/(j²−h²)]
U′ = −h Z′/j²
u = s+L(w)+U(w)
X(s,w) = (r cos(ωu), r sin(ωu), Z(w)+hu).
```

The zero of `Z′` at `α` is removable after factoring the double zero of `ω²−f` and retaining the prescribed sign. Periodicity of `j,K,f` and antiperiodicity of `Z′,U′` over `2π` give periodic primitives on the full circle. At `h=0`, `ω=1, α=0, Z′=v`. The phase and vertical integration constants are immaterial rigid poses. Direct differentiation in coordinates `s+L,w` gives the same exact positive metric `j² d(s+L)² + K dw²` at every phase. The certificate verifies positivity of the denominators through interval operations.

For every `h` the log of `f` on `[-3/4,3/8]` has second derivative below `−.82429`. Its endpoint derivatives straddle zero strictly. Everywhere outside that core, `f` is below an actual value at a sampled point in the core by more than `.08983`. The directed proof covers 128 intervals of pitch and the full angular circle. Thus the global maximizer is unique, simple as a critical point, and varies analytically. At the last phase `−.339074617099<α<−.3390746170770` and `1.27201478114<ω<1.27201478129`.

## Initial inward balls and two endpoint measurements

Take the normal with local cylindrical components `(v,0,−j′)/√K` at the initial phase. The initial inward centers have radial and vertical coordinates `j−Rv/√K, Z+Rj′/√K`; their angles traverse all of `L(w)+[-.09,.09]`. The explicit primitive used for `Z` is

```
1.441 [−2cos(w/2) + .043(cos(w/2)−cos(3w/2)/3)
                       + .004(cos(3w/2)/3−cos(5w/2)/5)].
```

For every pair of the 1024 closed latitude cells the two angle intervals bound the cosine in the cylindrical squared-distance formula. Their radial factors are positive. All 524800 unordered cell pairs give the stated inward-center bound and an upper bound `7.454248` on the initial strip diameter.

The five and six signed witnesses are given with nonnegative integer weights in the receipt. Index `2j+d` denotes `w=4πj/96, s=(2d−1)·.09`. The terminal vertical and phase primitives use 49152 rigorous intervals over the full transverse circle. For each cloud the weighted Euclidean norm of the coordinate enclosure error bounds the change in weighted Procrustes distance. After recentering the boxes, positive interval LDL pivots for the four-dimensional quaternion form give the signed lower bounds above.

The new initial diameter and endpoint certificates allow for additional pieces with initial diameter up to `9.2`. The full closed surface, its all-time reach relative to its own initial diameter, its unmarked terminal discrepancy, and the compatibility of cap continuations remain open. The sampled all-time tests in the numerical receipt are diagnostic only.

[Directed checker](../scripts/r940_replace_the_screw_meridian_and_certify_the_initial_inward_center_hull_and_macroscopic_marks.js) · [Input and certificates](../computations/20261212-changed-screw-meridian-with-an-interior-ball-hull-below-its-completion-budget.json)
