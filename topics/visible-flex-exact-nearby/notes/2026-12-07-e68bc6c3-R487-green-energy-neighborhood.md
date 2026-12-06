# Green energy transfer to the actual nonlinear neighborhood

The final scalar is the R497 balanced C⁴ field of state hash `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Its complete annular trial is the mean-flux corrected pair in [the continuous Green certificate](2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing.md). This note transfers that pair's *energy* error to every real candidate in a stated joint neighborhood, including the full two polar ends. It requires no small Beltrami norm and no lower bound for the pointwise trial gradient. It does not assert that the scalar equation has a closed zero.

## Real matrix change on the entire annulus

Write V=2v, q=(P,A)=(vτ/w,vθ/w), W=V−|q|² and J for rotation by a right angle. The determinant-one conductivity of γ=(g−dr²)/r², r=√(2v), is
\[
 {\cal A}=\frac{N}{\sqrt{VW}},\qquad
 N=V I-(Jq)(Jq)^\top,\qquad
 \det{\cal A}=1.
\]
Its eigenvalues are √(V/W) and √(W/V). The certified real base bounds imply
\[
 V>1.17482,\quad V<4.42424,\quad W>.63157593,
 \qquad |P|<1.511,\quad |A|<.512.
\]
Let the perturbed metric be e^{2γ₀}g_b and let z=v−v_b. Assume the four quantities |z|, |zτ/w_b|, |zθ/w_b|, |γ₀| are at most e≤2×10⁻⁵ on the full annulus. For the R501 ball of scalar radius ε around v_b+c one may set e=ε+|c|. No angular analyticity is needed for this transfer.

Put G=√(1.511²+.512²). Since q_new=e^{−γ₀}(q_b+d), |d|≤√2e, a common bound is |q_new−q_b|≤D_g e, with
\[
 D_g=G\frac{e^{e_*}-1}{e_*}+\sqrt2\,e^{e_*},\qquad e_*=2\times10^{-5}.
\]
The positive series imply this is a bound for every 0≤e≤e_*. Both |δW| and ‖δN‖op are at most D_N e, where
\[
 D_N=2+2G D_g+D_g^2 e_*<11.603293.
\]
The new V and W stay above 1.17478 and .631343864. Let R=(VW)^{-1/2}. By the two scalar monotone factors,
\[
 \left|\frac{R_{\rm new}}{R_b}-1\right|
 \le eD_R,\qquad
 D_R=\frac{\big[(1-2e_*/1.17482)(1-D_Ne_*/.63157593)\big]^{-1/2}-1}{e_*}.
\]
For the possible negative increment use that the positive-coefficient expansion with negative denominator increments majorizes the absolute change in either direction. Also R_new<1.161152. Hence
\[
 \|{\cal A}_{\rm new}-{\cal A}_b\|_{\rm op}
 \le \big[R_{\rm new}D_N+D_R\sqrt{4.42424/.63157593}\big]e
 <40.045863e.
\]
The existing trial fixes ds=dτ/a with .84≤a≤2.15. The scaled conductivity is the congruence by diag(a^{-1/2},a^{1/2}); therefore
\[
 \|\widetilde{\cal A}_{\rm new}-\widetilde{\cal A}_b\|_{\rm op}
 <86.098605e<87e.                                      \tag{1}
\]
The [Q160 source](2026-12-07-e68bc6c3-R487-green-energy-neighborhood.mjs) computes all displayed scalar inequalities with directed rounding. In particular it does not use complex coefficient suprema to infer a real matrix comparison.

## A finite-energy Green coordinate and the complete polar fee

The [true polar support proof](2026-12-06-e68bc6c3-R487-low-schur-true-green-polar-support.md) gives the complete-cylinder variational construction. If H*,Φ* is the continuous trial, let
\[
 {\cal R}=\widetilde{\cal A}\nabla H_*-J\nabla\Phi_*,
 \qquad
 \|{\cal R}\|_{\widetilde{\cal A}^{-1},2}^2
 =\int {\cal R}^{\top}\widetilde{\cal A}^{-1}{\cal R}\,
                    ds\,d\theta/(2\pi).
\]
Its orientation is chosen so that J∇θ=(1,0). The Lax–Milgram correction u in the completion of compactly supported gradients solves
\[
 \int\nabla u^\top\widetilde{\cal A}\nabla\eta
 =-\int{\cal R}\cdot\nabla\eta.
\]
Consequently H=H*+u is harmonic, has axial flux one, and
\[
 \|d(H-H_*)\|_{L^2(\gamma,dA_\gamma/(2\pi))}
 \le\|{\cal R}\|_{\widetilde{\cal A}^{-1},2}.             \tag{2}
\]
The full Prager–Synge identity additionally includes the conjugate-coordinate correction, but the displayed inequality needs only the variational equation. It is valid for the genuine coefficients at the candidate under consideration. At a truly matched closed root, finite-energy removal of both polar singularities makes its normalized Green vector the global axial conformal Killing field. A piecewise base conductivity is sufficient for (2), without claiming it is a smooth closed metric.

The cited polar proof applies throughout the full admissible R484 trace domain, with a cut mean change below 10⁻⁵ and |δlog w|≤10⁻⁵. For each genuine cap, in its outward cylindrical coordinate τ≤0, it gives
\[
 |\mu|\le.000204e^{1.9994\tau},\qquad
 \|\mathcal A\|_{\rm op}<1.001.
\]
The trial is H*=τ+constant, Φ*=θ there. The exact identity
\[
 {\cal R}^{\top}{\cal A}^{-1}{\cal R}
 =\operatorname{tr}{\cal A}-2
 =4|\mu|^2/(1-|\mu|^2)
\]
gives a joint two-cap square root energy below .000288542858, for which use .000289. This is an absolute whole-cap fee. It does not transfer a value at the cut to the missing polar interior.

## The actual C⁹ frozen profile at the two cuts

The fixed KW coordinate H₀ is the positive convolution of the entire FE function, whose exterior mean slopes are one and exterior nonmean slopes are zero. It is not exactly constant on a cut after convolution: the adjacent FE slope jump contributes inside its smoothing radius σ=.002. Replacing this cut trace by a constant would introduce a jump, so retain the actual exterior convolution.

The first and last FE intervals are longer than 2σ. Let d_j be the relevant FE slope minus the exterior slope in mode j. On the exterior smoothing strip,
\[
 |(H_0-H_*)_\tau|\le\tfrac12\sum_j|d_j|,\qquad
 |(H_0-H_*)_\theta|
 \le\frac{\sigma(109395/65536)}{18}
                  \sum_{j>0}3j|d_j|.
\]
These use the exact even nonnegative kernel; its integrated positive-part value at zero is σ(109395/65536)/18. The two bounds decrease to zero at distance σ from the cut, and outside that strip the gradient difference vanishes. The mean integral added to H* only changes its exterior constant.

Using the same frozen harmonic blob as the prior gradient certificate, the directed endpoint computation gives south/north radial bounds .000023728403 and .000000640365, and angular bounds 5.956865×10⁻¹¹ and 1.964200×10⁻¹⁴. With the true cap operator bound 1.001, the sum of the two strip energies has square root
\[
 E_{\rm C9,cap}<.000001062084<.000001063.                \tag{3}
\]
No final scalar solve or previously successful certificate is repeated.

## A direct receipt-to-neighborhood test

From the completed continuous observer read L_b=conductivityOperatorUpper, a_min/a_max, H_max=trialBounds.maxH, the two full residual component bounds R_s,R_θ, and the maximum physical mean-derivative correction m. All these refer to the same exact final field. Define
\[
 L=L_b+87e,\qquad
 Q=\sqrt{\frac{LT}{a_{\min}}},\qquad T=11.969690529955187,
\]
\[
 R=\sqrt{R_s^2+R_\theta^2}+87eH_{\max},\qquad
 D=\sqrt{[a_{\max}(.014723707+m)]^2+.001245899^2}.
\]
Here T is the exact binary64 endpoint used in the field definition. The bounds .014723707 and .001245899 are the previously certified full-annular C⁹-versus-cubic gradient differences, rounded outward. Equation (1) adds the new matrix times the exact fixed trial gradient to the two residual components, so (2) gives
\[
 E_G:=\|d(H-H_0)\|_{L^2(\gamma,dA_\gamma/(2\pi))}
 \le Q(R+D)+.000289+.000001063.                         \tag{4}
\]
The annular length in s is at most T/a_min. The two distinct cap charges account respectively for the true Green flux and for the actual smoothed KW coordinate. Both use the real candidate's full polar admissibility.

The executable exports boundGreenEnergyFromReceipt to evaluate (4) with Q160 arithmetic. A finite result must still be compared with the whole-sphere KW energy criterion on actual closed augmented roots. Neither a successful real matrix transfer nor a finite residual price supplies a full nonlinear inverse, a scalar zero, or the final two-grip family.
