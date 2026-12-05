# R454. The complete pointwise Cauchy port of the selected seven-harmonic positive filling

Session Astra-exact-e68bc6c3-20261206. Use the actual convex R444 filling at the seven-term endpoint of R446 and R449. Its original R433 metric on the full unit material disk is fixed throughout. Let `U=z_s` and let `C,M` denote its tangential and mixed physical second fundamental form entries in the outward meridian and unit angular frame. On the whole boundary the following bounds hold against the explicit trial functions defined below.

| quantity | uniform error |
| --- | ---: |
| meridian derivative `U` | `2.501e−14` |
| angular derivative `Uθ` | `9.93e−6` |
| tangential second form `C` | `4.01e−13` |
| mixed second form `M` | `2.55e−5` |
| angular derivative `Cθ` | `1.60e−4` |

These are pointwise function bounds on an actual positive isometric disk. A fixed small real R435 grip can be chosen to retain any strictly enlarged version of all five bounds, by smooth convergence of the outer traces of its fixed-donor surgery. Quantitative continuation from this input through a new exterior belt remains a separate step.

## The reference port

Let `r*=1/8192` and `x=(2r−1−r*)/(1−r*)`. The [frozen trial data](../notes/2026-12-06-e68bc6c3-high-accuracy-seven-harmonic-positive-trial.json) specify dyadic `c_jk` for fourfold modes `0≤j≤37` and Chebyshev degrees `1≤k≤96`. The [floating design](../notes/2026-12-06-e68bc6c3-high-accuracy-seven-harmonic-positive-design.py) uses a spectral boundary-value solve and extended-precision correction. Its output serves as coefficients. All numerical inequalities in this result come from the independent [full-domain certificate](../notes/2026-12-06-e68bc6c3-strong-seven-harmonic-positive-rim-certificate.mjs).

Write `h_j` for the exact seven-term rational boundary coefficients, with all other coefficients zero. Outside `r=2r*` use the functions
```text
b_j(r) = h_j + Σ_k c_jk [T_k(x)−1],
d_j = b'_j(1) = (16384/8191) Σ_k k² c_jk.
```
The 38 values `d_j` are provided to within `2.03e−20` each in the [boundary receipt](../notes/2026-12-06-e68bc6c3-strong-seven-harmonic-positive-rim-receipt.json); the formula specifies them exactly. At the material rim define
```text
u = 1/√3.4,
Ũ = u [a0 + .121 cos(4θ) + Σ_{j=0}^{37} d_j cos(4jθ)],
q = ∂θ(z0+h) on the prescribed rim,    ñ=√(1−q²−Ũ²),
C̃=(q'+uŨ)/ñ,    M̃=(Ũθ−u q)/ñ.
```
Here `a0` is the exact R433 period root in its certified interval, and the original boundary harmonic is `.022 cos(4θ)`.

## The full radial trial and its true nonlinear residual

Use the constant `b_0(r*)` and zero nonconstant modes in `r≤r*`. In the next interval set `y=(r−r*)/r*` and `χ=y³(10−15y+6y²)`. Blend the constant core and the displayed outer polynomial with weights `1−χ,χ`. Matching two derivatives at each endpoint gives a global twice continuously differentiable perturbation `v` of the exact R433 height. The boundary height is exact. The trial is `z̃=z0+v`.

For `F(z)=det_g Hess_g z−K(1−|∇z|²)`, use the R446 signed Fourier convolution for `F(z̃)`. Each node includes every angular Fourier coefficient of this residual and has a certified bound on their absolute sum. Factors `√E` in both meridian gradients or both mixed components are combined before the products. In the constant baseline harmonic, the two Hessian terms are evaluated as
```text
C0(L+C)+(L0−C0)C,   L0−C0=H0[(log H0)_x−tΓ]/E,
```
with `H0=a/r, t=r²` and the original R433 ODE notation. This preserves the cancellation of the lowest polar terms. The mixed fourfold baseline terms and the full quadratic convolution retain their signed difference and sum frequencies.

For `10/1024≤r≤1`, each radial interval of width `1/1024` has an enclosure of its four original metric variables. R433's pinned integer Picard/Taylor kernel runs at orders 26 and 20, using the former when the upper numerator of `r=i/1024` exceeds 800. It starts from the same exact interval for `a0`. Six Taylor coefficients beyond the constant, plus a uniform seventh-order remainder coefficient, give a whole-step box. On the same step the vector-field Taylor recurrence then yields the first sixteen coefficients and the uniform sixteenth-order Lagrange remainder from that box. All original fixed-point endpoints are enclosed when exported to or imported from binary64.

For `r*≤r≤10/1024`, use the R449 removable variables `v0=tV,E=1+t(H0²+tJ)`. The letter `v0` in this formula denotes the R433 radial state, unrelated to the height perturbation. This entire range obeys
```text
|p−.013671035|≤.00000031,   |V−.61735|≤.00068,
|H0−.9896948|≤.000022,      |J|≤.611 .
```
Indeed the R449 pole calculation bounds `|V_t|<3.14`, `.003249<p_t<.005801`, and `.1215<(H0)_t<.4248`, using the R433 entry enclosure at `r=.01`. The bounds above follow by integration over a `t` interval of length at most `.0001`; the bound for `J` follows directly from the period identity in R449. There are 79 additional radius layers of width `1/8192`. The remaining inner disk has identically zero residual.

## Covering unsampled radii

On each microinterval let `m` be its center and `h` its half-width. Regard the enclosed coefficients of its radial model as arbitrary independent fixed real parameters. For each such choice the formula for `F(z̃)` is a rational analytic function of the complex radius wherever its explicitly checked denominators are nonzero. The true remainder coefficient of the radial Taylor formula can vary with radius. At each real radius it is among the allowed coefficient choices, so a uniform estimate for every fixed choice applies pointwise to the true field. The same argument covers the four removable parameters on the inner layers.

On the complex circle of radius `12h` about `m` the verifier encloses all rational denominators by real-centered complex disks. If a denominator cannot be separated from zero it subdivides the real interval. For the trial polynomials it bounds the first three jets from their values at the real midpoint plus the third derivative bound on the complex disk. In the normalized variable the disk lies in the Bernstein ellipse with semimajor axis `a=1+24h/(1−r*)`, by the triangle inequality for the two focal distances. Hence `|T_k|≤(a+√(a²−1))^k`, which bounds the third derivative using its Chebyshev coefficients. The known cutoff polynomial and its derivatives are included on the one transition layer. This gives a single bound `J0` for the absolute residual at every real angle on the complex disk. It also majorizes the angular Hessian perturbation, the maximum absolute Hessian row sum (with its mixed numerator before division by `√E≥1` on the real axis), and the gradient divided by `r`. For these vector and matrix bounds one applies the scalar argument to each fixed unit dual functional, or each signed row sum.

The degree-20 Taylor truncation on the real microinterval has error at most `J0·12^(−21)/(1−1/12)`. To bound the truncation from point values, substitute `r=m+h cos φ` and sample the 64 equispaced angular values of `φ`. Only 33 are distinct in radius. For a trigonometric polynomial of degree at most 20 the discrete convolution with `2Fejér_40−Fejér_20` exactly reproduces it. Here the Fejér kernel of index `n` has Fourier multiplier `(1−|j|/n)_+`. The multiplier difference equals one in the required band, and the largest possible alias difference is 59, below 64. Each nonnegative Fejér kernel has discrete mean one, so this reproducing operator has supremum norm at most three. Therefore a node bound `e` implies the rigorous whole-microinterval bound
```text
3e + 4 J0·12^(−21)/(1−1/12).
```
This argument holds at each original material angle and for each fixed radial coefficient selection. It uses no asserted complex extension of an unknown remainder or of the new positive filling.

## Enclosures and comparison

The observer represents the real nodal cosines by integer square-root half-angle enclosures on the fixed `2^(−180)` lattice. It uses the binary64 radius center and its actual interval error. At this center it evaluates Chebyshev polynomials by fixed-point double-angle identities, splits the enclosed coefficients and basis terms into high and low binary64 components, and forms the polynomial dot products with error-free leading products and leading sums. The possible displacement from the node center is multiplied by the global real derivative bound for that polynomial. This avoids dividing a cancellation error of order the height by the squared polar radius.

For the dot product with at most 97 terms, the code adds the independent interval radii and a `2e5 u² Σ|products|` rounding allowance, with `u=2^(−53)`. To see this bound, use the error-free two-sum identity for each high accumulator addition and Dekker splitting with `2^27+1` for each product of two binary64 high parts. The low parts have absolute values at most `2u` times their high parts, up to the separately enclosed fixed-point tail. The sum of the absolute high-addition errors is at most `98u Σ|products|`; the product and high-low terms cost at most another `8u Σ|products|`. Accumulating these corrections with at most 97 steps, including their short additions, costs less than `2e5u² Σ|products|`. The final binary64 addition is outward-enclosed separately. The signed angular convolution is evaluated on interval centers with an additional absolute product-sum allowance of `1e−13`; each output row has fewer than 200 summands and the interval radii are propagated via angular absolute coefficient sums. The source takes outward margins on primitive disk operations and the final sums. The frozen inputs, pinned radial kernels, and optional full layer report make the entire calculation reproducible with Node.

Over 1093 radial layers the observer checks 1106 microintervals. In each microinterval let `e_i` be its complete residual bound, `c_i` its lower bound for the angular trial Hessian and `l_i` its upper bound for the meridian length. The lower angular bound uses the original baseline constant Hessian coefficient minus the absolute fourfold coefficient, then subtracts the entire certified perturbation. The results give
```text
B=Σ(e_i/c_i) l_i < 2.451e−14,       max e_i < 1.481e−10,
min c_i > .12819,                    sup ||Hess v||op < .07489,
sup |∇v|/r < .006103.
```
The largest residual occurs on the polar cutoff microinterval `[11/65536,12/65536]`, of radial length `1/65536`. There the angular Hessian exceeds `.98967` and `√E<1.000001`, so its cost is below `2.284e−15`. The eight microintervals of this cutoff layer cost `1.48834e−14` in total, and all 79 small-radius layers together cost `2.00707e−14`. The raw dyadic radial model and the node and layer maxima can be regenerated by the observer. Its default output gives five contiguous block sums and the boundary coefficients; `--layers` prints the complete layer record.

The trial Hessian is positive definite. In fact `n0>.381` for the baseline, so `|∇z̃|<.932`. The determinant identity and the complete residual bound give `det Hess z̃>.05`, and its angular diagonal is positive. The R437 curvature bound and the displayed perturbation bound give `||Hess z̃||op<2.44`, hence its minimum eigenvalue is above `.02`. On the polar core, positivity follows from the original height. As in R446 choose a nonnegative smooth majorant for the layer values `1.01e_i/c_i`, with upper meridian integral `1.02B` and maximum at most `1.02 max(e_i/c_i)`, beginning after `r*/2`. Let it be the second derivative of a radial height barrier with zero pole derivative and zero rim value. Then `0≤W'<2.501e−14` and `W''<1.18e−9`. Both signed barriers remain convex and spacelike. On their support `u/r≤16384` and `z̃_s≥.067r−.006103r>.060r`. Also `1.01(1−16384·2.501e−14/.12819)>1`. Substitution in the two R446 signed determinant formulas therefore gives the correct lower and upper residual inequalities. On the inner smoothing collar the unperturbed residual is zero and the same signs hold. Comparison with the actual positive solution gives `|U−Ũ|<2.501e−14`.

## Converting the normal slope into a pointwise Cauchy port

R449 proves on the actual filling that `H=tr II<5.553` and `n>.39`. Repeat its one-sided angular maximum principle with this bound. For `X=∂θ` and `v0=zθ`, the identity `Hess z=n II` yields
```text
|∇v0|/n ≤ rH+u|∇z|/n ≤ 5.553+√(1−.39²)/.39 < 7.92 .
```
For the R449 linearized operator the determinant argument gives `L(zθθ)≥−2K|∇v0|²/n²>−131`, since `K<1.041`. Let `b2` be the same harmonic extension of the prescribed boundary `zθθ`. R449 gives `|∇b2|<1.50`, `||Hess b2||op<19.8`, `tr Hess z>.503`, and `Lψ≥.542 tr Hess z` for `ψ=(s²−S²)/2`. The coefficient 530 suffices since
```text
(530·.542−19.8)·.503−131−2·1.041·1.50 > 0 .
```
Consequently `Uθθ≥−530S−1.50`. Direct absolute sums of the 38 exact rim coefficients bound `|Ũθ|<.270` and `|Ũθθ|<1.155`. Using `S≤√3.4` gives the one-sided bound `(U−Ũ)θθ≥−985`. The lower Taylor support inequality on the circle gives `|Uθ−Ũθ|≤2√(985·2.501e−14)<9.93e−6`.

For completeness the entire segment between the trial and true rim slope has `n>.39`: the R446 endpoint estimates give the actual boundary normal above `.3905` from the old normal `>.39429` and a gradient perturbation less than `.001383+4.103e−7`. The new slope variation across this segment is less than `2.501e−14`. Along it `|U|<.927, |q|<.09, |q'|<.359, |q''|<1.496`. Thus `|∂_U C|<16` and `|M−M̃|≤|Uθ−Ũθ|/.39+6|U−Ũ|`. To differentiate `C`, write `Cθ=A(U)+C_U Uθ`, where
```text
A(U)=q''/n+(q'+uU)qq'/n³.
```
The same bounds give `|A'|<34`, `|C_UU|<290` and `|Ũθ|<.270`. In particular `|Cθ−C̃θ|≤16|Uθ−Ũθ|+160|U−Ũ|`. Substitution gives the three second-form error bounds above.
