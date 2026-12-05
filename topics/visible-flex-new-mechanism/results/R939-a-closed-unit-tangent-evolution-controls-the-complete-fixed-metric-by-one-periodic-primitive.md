# A closed unit-tangent evolution controls the complete fixed metric by one periodic primitive

**Proved, conditional on the displayed fields and residual bounds.** This is a way to construct and certify all three rows of one common material metric while changing the actual closed spatial sections. It neither supplies a solution of the resulting nonlinear boundary problem nor supplies a normal tube. The transverse curves may be nonplanar, and the fixed metric need not have a circle symmetry.

## Fixed material and the two choices of transverse direction

Work on a closed annulus in coordinates `(s,u)`, with `u` of period `2π`. Let `a=a(s)>0`, `L=L(s,u)>0`, and `S=S(s,u)` be fixed smooth real functions. They define
```
g = (L²+S²) ds² + 2aS ds du + a² du².
```
These same three functions are used at every motion parameter `τ`.

Let `e=e(s,u,τ)` be a sufficiently regular real vector field satisfying
```
|e|=1,                 ∫₀²π e du=0.
```
The second condition is actual vector closure of each complete section. Put `p=e_u`, `q=|p|`, and
```
μ = (S_u−a′)/L.
```
On a region where `q>|μ|`, choose a sign `σ∈{−1,1}` that is constant on each connected region and set
```
T = μ p/q² + σ sqrt(1−μ²/q²) (e×p)/q,
V = S e + L T.                                                  (1)
```
Then `|T|=1`, `T·e=0`, and `T·e_u=μ`. These are exactly the two possible unit vectors perpendicular to `e` with the specified last inner product. The strict inequality is a regularity condition for this formula; a zero of `q²−μ²` is not covered by this chart.

Define the full vector compatibility residual
```
r = (ae)_s − V_u
  = a′e + a e_s − ∂u(S e+L T).                                 (2)
```
It has zero angular mean. Moreover, differentiating the unit constraints and using (1) gives
```
e·r = a′−S_u+L e_u·T = 0.                                      (3)
```
Thus the residual has two pointwise components, but is the derivative compatibility of one actual vector map.

## Reconstruction and an exact identity

Let `I_u` be the zero-mean periodic primitive: for every zero-mean periodic vector field `f`,
```
∂u(I_u f)=f,                  avg_u(I_u f)=0.
```
Choose one actual starting center `C(s₀,τ)`, solve
```
C_s = avg_u V,
```
and define the entire spatial annulus by
```
X(s,u,τ) = C(s,τ) + a(s) I_u e(s,u,τ).                           (4)
```
This is a single periodic map. The exact derivatives are
```
X_u = ae,                     X_s = V + I_u r.                 (5)
```
Indeed `(ae)_s=r+V_u`, and the zero-mean primitive of `V_u` is `V−avg_u V`. Consequently
```
r=0  ⇒  X*g_Euclidean=g.                                      (6)
```
Writing (2) as an evolution makes its complete content explicit:
```
a e_s = (S_u−a′)e + S e_u + L_u T + L T_u.                      (7)
```
An exact periodic solution preserves vector closure if it is initially closed, since `∂s(a∫e du)=∫V_u du=0`. The reconstruction avoids an independent, incompatible choice of two material tangent fields.

Conversely, let an actual immersion already have metric `g`. Set `e=X_u/a` and `T=(X_s−S e)/L`. Its complete angular section is closed, and differentiation of `X_u·X_u=a²` and `X_s·X_u=aS` gives
```
T·e_u = (S_u−a′)/L.
```
Where `|e_u|>|μ|`, it therefore has exactly one of the branches (1) and satisfies (2) with `r=0`. Thus (7) represents the full local isometry equations in this regular angular arclength gauge, rather than just the angular row.

## A finite residual controls the whole relative Gram tensor

The fixed `g`-orthonormal frame is
```
E₁ = (∂s−(S/a)∂u)/L,          E₂ = ∂u/a.
```
By (5), its two actual images under `DX` are
```
T+w, e,                       w=(I_u r)/L.                    (8)
```
The matrix with columns `T,e` is an isometric embedding of the Euclidean two-plane, and the perturbation with columns `w,0` has operator norm `η=|w|`. Hence the two relative squared singular values lie in
```
[max(1−η,0)², (1+η)²].
```
In particular the complete relative metric error, including the mixed row, obeys the pointwise bound
```
||g^(-1/2)(X*g_Euclidean−g)g^(-1/2)||op ≤ 2η+η².                (9)
```
If `η<1` everywhere, (8) also proves that `X` is an immersion. It does not prove global injectivity.

For completeness, the exact difference matrix in this orthonormal frame is
```
[ 2T·w+|w|²     e·w ]
[    e·w          0  ].
```
The angular metric remains identically `a²` before the residual is made small.

There is a sharper exact two-variable test. Put `A=2T·w+|w|²` and `B=e·w`. The two eigenvalues of the displayed difference matrix give
```
relative metric error = (|A|+sqrt(A²+4B²))/2.                   (9a)
```
For every `ε>0`, error at most `ε` is equivalent to
```
B²+ε|A| ≤ ε².                                                (9b)
```
To verify the equivalence, (9b) first implies `|A|≤ε`, so the right side of `sqrt(A²+4B²)≤2ε−|A|` is nonnegative; squaring yields precisely (9b). This exact test can be much less restrictive than (9). For example, if `w` is perpendicular to both `T` and `e`, the exact error is `|w|²`, not a first-order quantity. Thus a search should retain (9a) or (9b) on its actual complete fields instead of rejecting every state that fails the sufficient norm bound (11). The normal component is still part of the actual spatial derivatives and curvature budget.

With ordinary, unnormalized angular integration the kernel of the periodic primitive is
```
K(v)=(π−v)/(2π),              0<v<2π.
```
Its jump at zero and ordinary derivative give `∂v K=δ₀−1/(2π)`, and `∫|K|dv=π/2`. Thus for real vector fields
```
||I_u r||∞ ≤ (π/2)||r||∞.                                    (10)
```
This does not introduce another division by `2π`. If `L≥Lmin>0` on the whole annulus and every phase, a sufficient complete metric tolerance `ε` is
```
||r||∞ ≤ (2Lmin/π)(sqrt(1+ε)−1).                              (11)
```
A sharper certificate uses the actual primitive in (8) with the local `L`. In either case the bound must cover the entire material annulus and the entire phase range. A finite grid residual alone does not establish (11).

## Exact hard collars and the other end

If a prescribed actual collar `Y` has the same fixed metric, take `e=Y_u/a` there and choose the branch (1) equal to `(Y_s−S e)/L`. Then `r=0` on that whole collar. Matching the mean position at one of its sections makes (4) agree with `Y` on the collar, preserving its spatial two-jet. This is a statement about a whole collar, not a single circumference.

If the two required end curves have centers `C₀(τ)` and `C₁(τ)`, their actual vector closure condition is
```
∫ₛ₀ˢ¹ avg_u V ds = C₁(τ)−C₀(τ).                              (12)
```
Their tangent fields, material angular origins, and the correct branch must also match. Formula (12) alone is not full cap matching. It identifies the three translational constraints that cannot be supplied by relabeling the section.

Regularity at a pole, if the annulus is extended until `a=0`, requires a separate polar chart. A `C²` annular map can be read directly from (4) and its actual derivatives; controlling the metric residual does not bound the second derivatives, curvature or reach. The time dependence must be continuous in the required `C²` topology.

## Use in the present complete-body constructions

The earlier [R935 physical support evolution](R935-an-inverse-curvature-evolution-of-the-real-waist-and-a-three-dimensional-metric-correction.md), blob `18aed0aeddf9925cc04efc6c1829085c666b5632`, keeps the angular row and, in its untapered planar part, the mixed row while exposing the radial error. It also contains the restrictions on planar higher harmonics. It is not rerun here. Equations (1)–(12) allow the actual sections to be nonplanar and retain an angularly varying `L,S`, including the metric of a curved Bishop tube.

The new finite nonplanar section construction being developed on the full-time branch can provide exactly closed unit fields `e`. Equation (7) then identifies the actual spatial compatibility still to solve, and (9) certifies all three rows from its residual with one fixed metric. This does not assert that the nonlinear evolution is a well-posed radial initial-value problem across positive and negative Gaussian curvature, that both hard ends can be met, or that its solutions retain the required normal tube or large quotient displacements. Those remain concrete obligations for the actual closed family.

The signs, zero-mean identity, orthonormal frame and the `π/2` bound were independently checked by the exact-jet branch. In particular the lower singular-value bound is clipped at zero unless `η<1` is assumed. No scientific numerical experiment or old physical input is repeated for this proof.
