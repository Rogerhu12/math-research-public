# R449. A uniform curvature bound on the entire seven-harmonic Dirichlet path

Session Astra-exact-e68bc6c3-20261206. Let `zλ` be the actual positive R444 filling of the original R433 metric with boundary height equal to the R433 boundary plus `λh`, where `h` is the seven-term rational trigonometric polynomial in R446, and `0≤λ≤1`. Orient the second fundamental form `II` positively. On the **whole closed disk for every λ**,
```text
H = tr_g II < 5.553.
```
On the rim the stronger bound `H<2.216` holds. For the explicit quadratic trial path below the true meridian derivative differs by less than `7.335e−7` in the supremum norm on the full rim. Here `H` is the sum of the two principal curvatures. The height Hessian is `A=Hess_g z=n II`, where `n>0` is the vertical component of the unit normal. The result bounds its largest eigenvalue and gives a uniform lower ellipticity bound from `det A=K n²`. It does not give a pointwise mixed-form error of `2e−4` relative to the terminal numerical trial.

## A true bound on every boundary value in the path

Use the same radial metric, coordinates, and scalar operator `F(z)=det Hess_g z−K(1−|∇z|²)` as R446. Let `v` be the endpoint perturbation of the trial height and `v½` the trial perturbation at half amplitude, specified by the [fixed dyadic midpoint jets](../notes/2026-12-06-e68bc6c3-seven-harmonic-half-positive-rim-nodes.json). Both have the same meshes as the seven-term R446 trial and are constant on `r≤1/32`. The exact midpoint rim has all seven rationals halved. Define
```text
w=2v−4v½,    z̃λ=z0+λv+λ(λ−1)w.
```
The new term `w` has zero boundary value. For two height perturbations let `Q(f)=det Hess f+K|∇f|²`, and `B(f,g)=(Q(f+g)−Q(f)−Q(g))/2`. The residual is a polynomial of degree at most four in λ. Direct expansion, or interpolation at `0,1/2,1` followed by comparison of its top two coefficients, gives the exact identity
```text
F(z̃λ) = 4λ(1−λ) F(z̃½) + λ(2λ−1)F(z̃1)
       + λ(λ−1/2)(λ−1) [2B(v,w)+(λ−1/2)Q(w)] .
```
The first two coefficients have absolute value at most one, the cubic factor less than `.049`. The pointwise bound for `2|B|` is `2||Hess v||op ||Hess w||op+2K|∇v||∇w|`. The analogous square bound applies to `|Q(w)|`.

The [whole-path verifier](../notes/2026-12-06-e68bc6c3-seven-harmonic-curvature-path.mjs) consumes the fixed endpoint jets, endpoint receipt and new midpoint jets. It runs the R446 all-angle midpoint residual and the additional signed jet differences for `w`. Every scientific inequality uses enclosing arithmetic; the fixed midpoint values have precisely the same status as the endpoint jets in R446. Each of 124 radial layers receives its own residual upper bound and meridian length from that metric. In R446 `dn` is the outward sum of the absolute values of every angular Hessian coefficient of the endpoint perturbation. Its `cmin` is the lower baseline constant coefficient minus the absolute baseline fourfold coefficient minus `dn`. It therefore already bounds the angular Hessian of `z0+λv` for all `0≤λ≤1`, even if the endpoint perturbation increases that Hessian at some angles. The present observer uses `mc=down(q.minc−up(.25*w.h))`, subtracting one quarter of the layer bound for `||Hess w||op` from that common lower bound. Across all layers the observer gives
```text
midpoint integrated residual cost < 1.999e−7
||Hess w||op < .000418,  |∇w| < .00000625
minimum uniform angular Hessian > .14039
maximum uniform residual / angular Hessian < 2.222e−5
sum of (uniform ratio × meridian layer length) < 7.191e−7.
```
The R446 smooth radial majorant now gives `W'(S)<1.02·7.191e−7<7.335e−7`. Indeed `u/r<33.334` on its support, `1.01(1−33.334·7.335e−7/.14039)>1`, and the uniform perturbation in the radial first derivative is less than `.001383+.00000625/4`. The untouched inner disk and both signs of the comparison remain strictly convex and spacelike, by the same directly positive terms in R446. Thus each actual `Uλ=(zλ)_s` and its quadratic trial `Ũλ` differ by this amount on the complete boundary. The changed edge data and R433 rim normal give `n>.39` there. Throughout the disk the same lower bound holds since a strictly convex smooth height can have no nonzero interior maximum of its gradient norm. The height at the pole is a critical point by fourfold symmetry.

## Excluding an interior maximum above 5.553

For the original metric the independently certified [intrinsic curvature-Laplacian estimate](../notes/2026-12-06-e68bc6c3-fourfold-intrinsic-simons-bound.md) gives `4K−Δ_gK/K<5.553²` on the entire disk and `.4168<K<1.041`. Its [observer](../notes/2026-12-06-e68bc6c3-fourfold-intrinsic-simons-bound.mjs) includes the removable pole. At an interior maximum the Simons identity contracted with the cofactor of `II` gives `H²≤4K−Δ_gK/K`; the proof in that note includes the signs of both derivative terms. Hence any first occurrence of a maximum equal to six would have to be on the material boundary.

## A one-sided estimate for the second angular derivative of the normal slope

Assume at one parameter value that `H≤6` on its disk. Let `A=Hess z` and define
```text
L b = cof(A):Hess b + 2K <∇z,∇b>.
```
Rotations preserve the metric. Differentiating the equation in their material angle gives `Lzθ=0` and, with `v0=zθ, w0=zθθ`,
```text
L w0 = −2 det Hess v0 − 2K|∇v0|² .
```
Normalize `Hess v0` on both sides by `A^(−1/2)` and apply `det B≤(tr B)²/4` to that real symmetric two-by-two matrix. Use `L v0=0` and `det A=Kn²` to obtain `det Hess v0≤K|∇z|²|∇v0|²/n²`. The rotational Killing field `X=∂θ` has length `r` and its covariant derivative has operator norm `u=dr/ds≤1`. Thus `|∇v0|≤r||A||op+u|∇z|≤7`, since `A=nII`. It follows that `L w0>−672`.

Let `b2` extend the exact boundary value of `zθθ` by its individual harmonics `r^m cos(mθ)`. If `q_m` includes the original coefficient at mode four, the rational boundary data imply `Σm³|q_m|<1.496` and `Σm⁴|q_m|<7.181` uniformly in λ. Therefore `|∇b2|<1.50`. For one harmonic the largest Hessian row sum is bounded by `2m²+3.55m` times its amplitude, using `γ=rEK<3.55` in the meridian component and `E≥1`. It follows that `||Hess b2||op<19.8`.

Set `ψ=(s²−S²)/2`, where `S` is the rim arclength radius. Convexity from the critical pole gives `z_s≥0`. Since `s/r≥1`, `u≥1/√3.4>.542` and `tr A≥2√K n>.503`, one has `Lψ≥.542 tr A`. Thus
```text
L(w0−b2+2600 ψ) ≥ (2600·.542−19.8)tr A−672−2·1.041·1.50 > 0 .
```
The function vanishes at the boundary and is nonpositive inside by the maximum principle. At the rim `Uθθ=(w0)_s≥(b2)_s−2600S`, with `S≤√3.4`. The trial has `|Ũθθ|<1.07` by the finite angular observer. Hence the periodic slope error `e=U−Ũ` satisfies `e''≥−4900`. Applying this lower Taylor support inequality at both displacements `t=±2√(δ/4900)` with `δ=7.335e−7>|e|∞` gives `|e'|≤2√(4900δ)<.121`.

## Boundary cells and continuity in λ

The same observer covers `cos4θ∈[−1,1]` by 512 closed intervals and `λ∈[0,1]` by 16. In each of the 8192 paired cells the cosine and sine recurrences for modes `4j` give intervals including every angle. With `q=zθ` and `u=1/√3.4`, evaluate on the same cell
```text
U ∈ Ũ ± 7.335e−7,  Uθ ∈ Ũθ ± .121,  n=√(1−q²−U²),
C=(q'+uU)/n,   M=(Uθ−uq)/n,   H=C+(K+M²)/C .
```
Here `C,M` are physical second-form entries. The original rim value of `K` lies in `[.48848,.48850]`. Every cell gives `C>.37012` and `H<2.216`. The estimate for the trace uses the common angular and parameter cell throughout the formula.

At each of the actual R444 solutions the positive definite linearized Dirichlet operator is elliptic with zero zeroth-order term and invertible with homogeneous boundary data, by the maximum principle and the smooth Dirichlet Schauder theory. The local implicit function theorem, together with uniqueness of the R444 solution for each λ, gives continuity of this already existing family in the closed-disk twice differentiable norm. The baseline `λ=0` has `H≤2·2.361<6` by R433 and R437. At a first parameter attaining six, the above interior and boundary bounds both exclude the maximum. It follows that the boundary estimate holds at every λ. Taking the maximum once more on each disk gives the claimed `H<5.553`. The [numeric receipt](../notes/2026-12-06-e68bc6c3-seven-harmonic-curvature-path-receipt.json) records the mesh sizes, full-path expense and worst boundary cell.

The conclusion applies to the positive donor. The small real-grip transfer and any external continuation use their separate hypotheses. Quantitative propagation of the changed Cauchy fields, a closed noncongruent family and its global reach remain outstanding.
