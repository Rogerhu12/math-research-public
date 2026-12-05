# R446. The true rim response of the selected minus-cosine-twenty positive filling

Session Astra-exact-e68bc6c3-20261206. This uses the original R433 metric on the closed unit material disk and the unique convex R444 filling. The boundary height differs from the R433 height by `−cos(20θ)/100000`. Write `ds=√E dr`, `u=dr/ds`, and measure gradients and Hessians in the original metric.

## Complete boundary estimate

Let `d_j`, for `0≤j≤15`, be the following radial derivatives in order. The code prints their round-trip binary64 representations.

```text
-2.184594162619415e-6, -1.0255603095381474e-5,
-2.7451769757654883e-5, -7.134033265944984e-5,
-1.8679348364098984e-4, -3.404535646234024e-4,
-3.564644410834841e-6, -2.9705215022247817e-7,
 5.547655231994367e-8,  8.786268605622476e-8,
 1.8803041660775613e-8,  3.187571161758973e-9,
 4.4740195391952386e-10,-9.32037650647382e-12,
-4.5234489067559384e-11,-1.2667175653127742e-11.
```

On the whole rim of the genuine smooth solution,
$$
 \left|z_s-\widetilde U\right|<2.54\,10^{-7},\qquad
 \widetilde U=(a_0+0.121\cos4\theta+
           \sum_{j=0}^{15}d_j\cos(4j\theta))/\sqrt{3.4},
$$
where `a0` is the exact ORIGINAL R433 period root. With the exact prescribed angular derivatives and this same `Ũ` in the immersion formula, the complete tangential second-form component differs from its trial by less than `4.07e−6`. The integral from zero to any angle of the mixed second-form error is less than `1.61e−6`. A pointwise mixed second-form estimate and the geometry of a new outer belt remain open.

## Computable disk trial and residual

The design is [the reproducible height generator](../notes/2026-12-06-e68bc6c3-positive-dirichlet-trial-design.mjs), public commit `28f5cd97d86eb9f4f53a77100ad0b9e3fc5137ec`. It reads the pinned physical-port source of commit `79f562f049d434809c7ddfef996059087a95b5d8`. The trial `z̃=z0+v` is the exact R433 height plus the cosine polynomial with modes `4j,0≤j≤15` and the generated dyadic nodal values and first two radial derivatives. The outermost value at `j=5` is the exact rational `−1/100000`. All other rim values are zero. Inside `r=1/4`, the perturbation equals a constant. In each of 96 outer radial layers of width `1/128`, the two endpoint jets determine its quintic Hermite interpolant. This gives a global twice continuously differentiable height, including the inner constant disk. The design's artificial interior boundary and its nonlinear finite-difference residual play no role in the verification. The verifier reads the [frozen dyadic nodal jets](../notes/2026-12-06-e68bc6c3-positive-dirichlet-rim-nodes.json) with a pinned SHA-256 digest. This fixes the trial across libm implementations.

For an arbitrary height set `F=det_g Hess_g z−K(1−|∇z|²)`. Denote the perturbation Hessian entries in the orthonormal frame by `L,M,C` and its gradient entries by `U,V`. Subscript zero denotes those of the baseline height. Its equation is exact, so the full residual is
$$
 C_0L+L_0C-2M_0M+2K(U_0U+V_0V)+LC-M^2+K(U^2+V^2).
$$
The [standalone interval observer](../notes/2026-12-06-e68bc6c3-positive-dirichlet-rim-certificate.mjs) keeps all signed cosine product coefficients, with the sine-square terms using the opposite signs on difference/sum frequencies. The sum of their absolute bounds controls every material angle. For a radial coefficient `b(r)cos(mθ)`, the five coefficients are
$$
 U=b'/\sqrt E,\quad V=-mb/r,\quad
 L=(b''-E'b'/(2E))/E,\quad C=b'/(rE)-m^2b/r^2,\quad
 M=-m(b'-b/r)/(r\sqrt E).
$$
The sine factors occur in `V,M`.

The radial state belongs to 768 certified order-15 Picard/Taylor steps from the exact R433 root enclosure and the other three exact inputs. Each step exports quadratic Taylor coefficients at its upper endpoint and a uniform cubic Lagrange remainder. For the residual check, split each of these steps into eight. On a microinterval of width `w`, evaluate the complete signed residual coefficients at both endpoints. Bound the sum of the absolute coefficients of `∂r²F/2` on the whole microinterval by a number `A`. Linear interpolation with its scalar remainder gives
$$
 \sup_{r,\theta}|F|\le
 \max_{e\,\text{endpoint}}\sum_j|F_j(e)|+Aw^2/4.
$$
Indeed the interpolation weights are nonnegative and sum to one. Differentiation of the radial ODE twice by truncated Taylor arithmetic supplies the baseline jets. The perturbation jets through order four use Bernstein differences. The value at the middle of a leaf is widened by the half-width times an upper bound on the next derivative from its Bernstein control polygon. Positive product-series convolution of angular absolute coefficient sums bounds `A` without angular sampling. All leaf coordinates and interpolation coordinates are dyadic. The source uses outward-enclosed binary64 elementary arithmetic, with square root bounds checked by outward squaring. The original Picard integration is integer interval arithmetic. The generator may use floating transcendental functions because the scientific test evaluates the resulting dyadic input anew.

Per layer record `e_i≥sup|F|, c_i≤inf Hess(z̃)(eθ,eθ), l_i≥∫√E dr`, and `β_i=e_i/c_i`. The 6144 leaves give
$$
 \max e_i<1.205\,10^{-6},\quad \min c_i>.1422,\quad
 \max \beta_i<8.47\,10^{-6},\quad B=\sum_i\beta_i l_i<2.49\,10^{-7}.
$$
They also give `||Hess v||op<.0175`, `|∇v|<.00055`, and `K<.927` on these layers. The [96-layer receipt](../notes/2026-12-06-e68bc6c3-positive-dirichlet-rim-receipt.json) contains all four bounds for every layer and the rim coefficients. Run the observer with `--layers` to regenerate the entire receipt.

## Turning the radial expense into a true boundary derivative

Choose a nonnegative smooth majorant for the 96 piecewise constants `1.01β_i`, zero on `r≤.24`, with integral in `s` at most `1.02B`, and supremum less than `1.02 max β_i`. This is possible by adjoining arbitrarily narrow collars to the finite collection of closed layers, taking the upper step envelope on each collar and smoothing from above. Equivalently, enlarge all the layers slightly, take their upper step envelope, and convolve by a nonnegative kernel with still smaller support. Extend the last value across the rim before convolution. Take this smooth function as `W''(s)` and impose `W'(0)=W(S)=0` at the pole and rim respectively. Then `W≤0`, `0≤W'<2.54e−7`, and `0≤W''<8.64e−6`.

Write the three coefficients of the trial Hessian as `L̃,M̃,C̃`. The two radial perturbations give the exact formula
$$
 F(\widetilde z\pm W)=F(\widetilde z)\pm A+D,\qquad
 A=\widetilde C W''+(\widetilde L u/r+2K\widetilde z_s)W',\quad
 D=(u/r)W'W''+K(W')^2.
$$
Both signed trials stay strictly convex and spacelike. Indeed the R444 baseline Hessian exceeds `.067 g`, its vertical normal is above `.381`, and `u/r<4.167` on the added support by positivity of `K` and polar normalization `u(0)=1`. On `r>.24`, integration of the radial Hessian gives `z0_s≥.067s≥.067r`, hence `z̃_s>.015`. This also holds on the small inner smoothing collar where the perturbation is constant. On the verified layers
$$
 (\widetilde C-(u/r)W')W'' \ge
 (1-4.167(2.54\,10^{-7})/.1422)\,1.01c_i\beta_i\ge e_i.
$$
The other part of `A−D` is nonnegative because `L̃u/r+K(2z̃_s−W')>0`. On the inner constant disk the base residual vanishes, and wherever the smoothing is active the same positivity holds using `C̃>.067`. Thus the lower function `z̃+W` has nonnegative residual and the upper function `z̃−W` nonpositive residual. Both have the prescribed boundary value. Convex comparison for the Darboux equation, or its strictly elliptic mean-value linearization with zero zeroth-order term, traps the R444 solution between them. The one-sided derivatives at their common boundary yield the claimed uniform `z_s` bound.

## Passage to the physical second form

On `r=1` write `q=zθ`, `d=√(1−q²)`, `U=z_s`, and `n=√(d²−U²)`. The height boundary gives `|q|≤.0882, |q'|≤.356`. Along the entire segment between the trial and true meridian derivatives one has `n>.392, |U|<.926`. In detail, the R433 rim has `n>.39429`, the trial gradient error is below `.00055`, and the further change in the meridian component is below `2.54e−7`. Therefore the change in the squared norm of the gradient is at most `2(.000550254)+(.000550254)²`, which leaves `n²>.392²`. The bound on `U` follows directly from the exact original `a0+.121 cos4θ` and the same errors. Now
$$
 C=(q'+uU)/n,\qquad
 M=\partial_\theta\arcsin(U/d)+(U d'/d-u q)/n .
$$
For fixed angular data the first right side has `|∂U C|<16`. The two functions of `U` in the second right side have derivatives bounded by `1/.392` and `1.4` respectively. The latter follows from `|d'/d|≤.0882(.356)/(1−.0882²)<.0317`. Integration on the fundamental reflection interval of length `π/4` gives the primitive error bound `(2/.392+1.4π/4)2.54e−7<1.61e−6`. Both mixed components are odd and `π/2`-periodic, so the anchored primitive has the same bound at every angle. This proof provides no estimate on the angle derivative of the meridian error.

The fixed-donor R435 hole construction can approximate this exact filling's outer trace in every fixed smooth norm; any strictly larger enclosure is therefore also attained by a disk with a genuine open grip. The choice of the small hole depends on that larger margin. Full belt propagation, closure, reach and quantitative noncongruence for this changed input require additional arguments.

## The seven-term rim selected by the waist computation

The same comparison theorem now applies to the separate smooth R444 filling with the exact prescribed new coefficients
$$
 (q_4,q_8,q_{12},q_{16},q_{20},q_{24},q_{28})=
 10^{-15}(-86230918345,0,1955863717,-9100418932,-3683991708,-805238726,-52984050).
$$
The weighted boundary norm is exactly `5969999999936/10^15<.006`. In the formula for `Ũ` use the 16 radial derivatives in [the seven-term layer receipt](../notes/2026-12-06-e68bc6c3-seven-harmonic-positive-rim-receipt.json). They are corrections to the same exact R433 meridian derivative. The true estimates over all angles become

| boundary quantity | absolute error |
| --- | ---: |
| meridian derivative `z_s` | `4.103e−7` |
| tangential second-form component `C` | `6.57e−6` |
| anchored primitive of the mixed component `M` | `2.56e−6` |

The [seven-term verifier](../notes/2026-12-06-e68bc6c3-seven-harmonic-positive-rim-certificate.mjs) consumes the [fixed dyadic trial](../notes/2026-12-06-e68bc6c3-seven-harmonic-positive-rim-nodes.json) and pins the single-harmonic interval kernel. One change extends the 1/1024 ODE radial step schedule down to `r=1/32`. The other supplies the seven exact rational outer values when forming the Bernstein polynomials. All other leaf formulas and the angular convolution remain as above. There are 124 quintic layers and 7936 verification leaves. For reproducing the trial design approximately, use the former 751/1501 log radial grids with 15 nonconstant fourfold modes, replace the boundary vector by the displayed rationals, keep a constant disk through `r=1/32`, and turn on its quintic cutoff from `1/32` to `1/16`. The proof itself reads the pinned jets.

The new observer gives `e_max<2.797e−6`, `c_min>.14050`, `β_max<1.097e−5`, `B<4.021e−7`, `||Hess v||op<.01929`, `|∇v|<.001383`, and `K<.979` on the verified layers. Smooth the majorant beginning after `r=.03`; there `u/r<33.334` and `z̃_s≥.067r−.001383>.00062`. The comparison product still dominates every layer residual since `1.01(1−33.334·4.103e−7/.14050)>1`. On the inner smoothing collar the unaltered constant-perturbation residual is zero. The two barriers remain convex and spacelike. They give `W'(S)<1.02(4.021e−7)<4.103e−7`.

For the changed outer angular data one has `|q|<.09`, `|q'|<.359`, and `q=zθ` as above. Along the segment between the trial and actual meridian slopes, the old rim normal `>.39429` and the gradient perturbation bound `.001383+4.103e−7` give `n>.39`; also `|U|<.927`. Hence the same differentiation of the physical formulas gives `|∂U C|<16`, `|∂U arcsin(U/d)|<1/.39` and `|∂U((U d'/d−u q)/n)|<1.4`. For the primitive use `(2/.39+1.4π/4)4.103e−7<2.56e−6`. The finite-waist geometry, pointwise mixed component, and closure of this seven-term donor need their own estimates.
