# Continuous Green coefficients, an integrated trial conjugate, and signed low forcing

This supplements the [complete-cylinder Beltrami proof](2026-12-06-e68bc6c3-R487-true-green-beltrami-and-angular-tail.md). It specifies a continuous certificate on the single final field of SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. The complete observation is now recorded in [R506](../results/R506-the-completed-continuous-green-signed-source-and-complex-coefficient-certificate.md): run 47682212711 passed all 11906 closed cells and both input hashes. The complete Beltrami norm is below .296645195; the whole-neighborhood Green energy is below .230704292; the signed low body-plus-cap source is below 6.662e−11. The detailed scope and remaining nonlinear problem are stated in R506.

## Actual functions and a time-polynomial certificate

The scalar is the exact balanced C⁴ field: the frozen acceleration jets define quintic Hermite polynomials, integrated twice from the two ends, with the two central moment corrections on [5.05,6]. The common closed cells contain every original scalar node, metric subdivision, and frozen harmonic knot. The [field visitor](2026-12-06-e68bc6c3-R487-green-field-models.mjs) gives the full real angular Taylor models of v,p,q,vθ,vθθ,pθ,W,Bss,Bst,Btt,F in the actual Möbius angle, with a coefficientwise uniform remainder. Its metric primitive and flat-switch fees are the same exact definitions as R497. A six-power time model is used for the signed residual; evaluating a Green coefficient at order four explicitly adds **all** omitted time powers to the uniform error.

A time ball consists of a finite polynomial P(x) with dyadic coefficients and a proved uniform error e on −1≤x≤1. Addition and multiplication charge every elementary rounding and every omitted product power. For the reciprocal square root, a finite candidate Y is selected by the formal recurrence; correctness does not rely on that recurrence or on the hardware square root. The executable computes the entire degree-3d polynomial P Y²−1, including omitted powers. If q≥q₋>0 and Y≥y₋>0, then
```
|Y−q^(-1/2)| ≤ |qY²−1|/(q₋ y₋).
```
The residual includes e‖Y‖² and the outward arithmetic error. Squaring this certified inverse square root gives an inverse. The [time-ball module](2026-12-06-e68bc6c3-R487-green-time-ball.mjs) uses binary64 centers solely as frozen dyadic candidates and propagates the uniform radii.

The [angular module](2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs) constructs exact algebraic roots of unity with Q160 half-angles and quarter rotations. For z on the physical circle, the Möbius basis is the exact rational function (z−a)/(1−az), with a the actual dyadic .43. All angular basis values are interval-enclosed. Each FFT butterfly propagates Euclidean input-error balls, exact-unit-modulus twiddle errors, and arithmetic error. Thus each retained time/Fourier polynomial encloses the actual Fourier coefficient on the entire closed radial cell.

## Complete angular tail and aliasing

The existing R496 certificate supplies the whole strip |Im(3θ)|≤s=.017. On that strip
```
|A11|<16.7,  |A12|<1.311,  |A22|<20.1,
```
where
```
A=(2vW)^(-1/2) [[2v−vθ²/w², pvθ/w²],
                [pvθ/w², 2v−p²/w²]],       det A=1.
```
The values follow directly from its Re v, Re W, |v|, |p/w| and |vθ/w| bounds. Choose any frozen positive cellwise scale a in [.84,2.15], ds/dτ=1/a. Then
```
Ã=[[A11/a,A12],[A12,a A22]]=I+B
```
has the complete strip bounds |B11|<20.817, |B12|<1.311, |B22|<44.16. The choice of a from approximate means is merely a definition of a positive coordinate change; its near-optimality is not assumed.

If |f|≤M on this complete strip, then its exact complex coefficient obeys |f̂j|≤M e^(−s|j|). For an N-point DFT, the full retained alias at j has bound
```
M [exp(−s(N−j))+exp(−s(N+j))]/[1−exp(−sN)].
```
The cosine or sine coefficient at j>0 is twice the complex coefficient, so its alias price is doubled. For the strong norm Σ exp(σj) supτ |fj(τ)|, the omitted real coefficients beyond J cost
```
2M exp(−(s−σ)(J+1))/[1−exp(−(s−σ))].
```
These include every angular mode; the denominator is not replaced by a finite sum. At N=2048, J=1023, σ=.001, the tail factor per M is <.000009658262 and the **summed retained alias** factor per M is <.000008440384. Thus even the largest displayed B bound spends less than .000799237 on their sum. The earlier 4096/1536 prices remain valid independent inputs; this smaller new run pays its own larger complete tail.

## A trial pair continuous across both polar cuts

The frozen FE harmonic values, degree 24 in physical angle, determine a new C¹ piecewise cubic Hermite trial H*. Each interior slope is the weighted mean of the two frozen secants, then interpreted as an exact dyadic. The endpoint slopes are one in the mean and zero in every nonmean mode. This base trial is exactly constant on each endpoint circle. On every actual common cell, choose a frozen finite polynomial δ by formal division of the midpoint time coefficients of (1−〈Ps〉)/〈A11〉. This is only a choice of a trial polynomial; no accuracy of the division is presumed. Add ∫₀ᵗδ to the mean of H*. The actual fluxes are then recomputed as Ps+A11δ and Pt+A12δ with complete certification. The new H* is continuous and W¹,∞ even when its derivative jumps at a cell boundary; it has constant endpoint traces and continues as s+constant on each true cap. Its total mean offset is the exact integral of all chosen δ polynomials. No distributional first-derivative term occurs. This changes neither the scalar field nor the frozen C⁹ border profile. The true cap trial residual remains −μ.

Write the physical fluxes
```
Ps=A11 H*τ+A12 H*θ,    Pt=A12 H*τ+A22 H*θ.
```
The Fourier/time centers of Pt on each cell define an **exact finite polynomial** p̂t, with only the sine modes 1,…,J. Set C(θ)=∫₀ᵀ p̂t dτ. Define
```
Φ*=θ−∫₀ᵗ p̂t dτ+(τ/T)C
   =θ+∫τᵀ p̂t dτ−(1−τ/T)C.
```
This is the same continuous function in both expressions. Its periodic part is exactly zero at both cuts, so Φ*=θ extends continuously over each cap. Possible jumps of its derivative at cell boundaries create no delta in its weak first derivative. The two hemisphere calculations of the primitive are merged at τ=6, not treated as independently chosen conjugates.

The residual in the scaled coordinate is
```
Rs=Ps−Φ*θ,        Rθ=a(Pt−p̂t+C/T).
```
All primitive centers are exact finite coefficients; their interval integration errors certify this definition. The approximation error Pt−p̂t is paid in Rθ, not integrated again as an artificial uncertainty in the trial itself. South and north partial primitives enclose the same exact C. The coefficientwise Rs bound adds max(6/T,1−6/T)‖Cθ‖. All unretained Ps and Pt modes use the complete strip tail above.

For the Beltrami coefficient μ, the actual complex defect of H*+iΦ* is
```
r=1/2 [(1+μ)Rs+i(1−μ)Rθ].
```
If b11,b12,b22 are the three certified strong annular norms, then
```
m_ann ≤ (b11+b22+2b12)/(4−b11−b22).
```
Add the two true-cap Beltrami norms, <.000023190671 and <.0000006015473, both in the stronger angular weight 1.01. The cap trial defect is exactly −μ there. When the resulting m<1/3, the earlier complete-cylinder theorem gives
```
‖∇H−∇H*‖ ≤ 4‖r‖/(1−3m).
```
Every quantity here is a whole-radial, complete-angular norm. The [observer](2026-12-06-e68bc6c3-R487-continuous-green-observer.mjs) also pays the angular gaps between its samples for h*ᵀÃh* and tr Ã using complete first Fourier moments. This yields a genuine pointwise positive denominator and an operator upper bound if the reported lower bound is positive.

## Signed physical forcing and true polar source convention

The full R497 F time model is evaluated on 1024 certified physical-angle nodes. The actual metric weight w²W^(-3/2) is enclosed by the time-ball algebra; no absolute-value replacement is made before taking the first eight physical moments
```
fj(τ)=〈w²W^(-3/2)F cos(3jθ)〉,       0≤j≤7.
```
For j>0 the moment equals the complex coefficient, not the full cosine amplitude. On the complete physical strip .017, R497 and R496 give |w²W^(-3/2)F|<2×10^(-7), so the retained aliases have their own explicit bound even though only eight moments are needed.

The [signed field observer](2026-12-06-e68bc6c3-R487-signed-physical-field-observer.mjs) sends each closed-cell polynomial and uniform error to the exact [time-primitive observer](2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.mjs). Consecutive intervals are joined algebraically even when supplied in the south/north/central order. Actual signed cap moments come from [the two full polar sources](2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs). With Ij=∫fj, Pj(τ)=∫₀ᵗ(fj−Ij/T), outward cap moments bSj,bNj, set
```
Mj=(Ij+bSj+bNj)/T,
P̃j=Pj+bSj(1−τ/T)−bNj τ/T.
```
The exact low functional is Mj∫z−∫P̃j z′, and its squared H¹-dual bound is
```
Σ cj^(-1) [T Mj²/(1+9j²)+∫|P̃j|²],  c0=1, cj=1/2 (j>0).
```
The source sign is consistent with +w²W^(-3/2)F; the Newton right side can then be multiplied globally by −1. The frozen KW term is not included in this new Gauss moment and retains its already certified separate weak price.

For the Gauss-area projection, the exact physical average of cos(jy) is (−a)^j. This gives ∫ann F dA/(2π) directly from the same true F models and w². Dividing by 2(us−un) gives the exact annular constant c_F which cancels that mean, because F(v+c)=F(v)−2Kc. This is a separate constraint from optical shooting; no equality between the two constants is assumed.

## Execution and scope

The initial joint run **47680244956**, triggered by **089940352ca6f9f6fb4b131a20a8668c324e490d**, is replaced during its unfinished scalar regeneration by the mean-flux version. No successful certificate is rerun. The next short receipt records the replacement run's source head and ID. It checks the exact state/time hashes and does not rerun the successful R497 maximum-residual gate. Its same traversal also applies the independently written correlated complex observer of −Btt/W^(3/2) on the full physical strips .017 and .012. Only source, parameters, hashes, and short receipts are retained.

Manufactured exact tests check the rational Möbius first harmonic, reciprocal square-root enclosures, and the bidirectional primitive on a truly constant cylinder. These are arithmetic/interface checks with known exact answers; they do not substitute for the final field's inequalities. In particular the constant-cylinder 2048/1023 trial has a complete posterior gradient bound <.000653 solely because this intentionally conservative test pays the general analytic tail. Actual final-field and KW conclusions must use the completed run's own output.


A second exact manufactured check uses A=diag(2/√3,√3/2). Its uncorrected mean flux defect is 2/√3−1. The new finite mean choice selects H*τ=√3/2 up to certified arithmetic, and the full 2048/1023 posterior is <.000749, including all general analytic tails and aliases. This tests the actual flux update and derivative continuity convention, not merely an identity matrix.

## Completed observation

Run 47682212711 completed the new independent parts in 3618.219 seconds at source head df49ad11acba5306219588a70360e986f249ecb4. See the [full short receipt](2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json), [directed whole-neighborhood energy receipt](2026-12-07-e68bc6c3-R487-actual-green-energy-receipt.json), and [R506](../results/R506-the-completed-continuous-green-signed-source-and-complex-coefficient-certificate.md). The pointwise gradient posterior .828261469 does not establish a positive true gradient lower bound. The energy route includes both true polar ends and the natural exterior C9 convolution. The new complete high-angular body-source observation is separate and does not repeat these passed gates.
