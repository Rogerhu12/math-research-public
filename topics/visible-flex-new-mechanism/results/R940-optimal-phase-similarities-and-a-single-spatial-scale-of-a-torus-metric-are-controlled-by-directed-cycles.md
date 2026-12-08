# World similarities and a shared spatial metric scale on the marked torus

Let \(G_t(p)=dF_t(p)^\top dF_t(p)\), let \(H(p)\) be a positive spatial metric and let \(\ell_t(p)\le h_t(p)\) be the logarithms of the two eigenvalues of \(H^{-1/2}G_tH^{-1/2}\). Apply a space-independent similarity of ratio \(\exp(a_t/2)\) at each phase and multiply \(H\) by \(\exp b(p)\). The two log eigenvalues each increase by \(a_t-b(p)\).

## Eliminating the spatial scale

For fixed time controls \(a\), a worst absolute log error at most \(z\) is equivalent to
\[
 \sup_t(h_t(p)+a_t)-z\ \le b(p)\le\
 \inf_s(\ell_s(p)+a_s)+z
\]
at every material point. Thus the sharp condition is
\[
 a_t-a_s\le 2z-D_{ts},\qquad
 D_{ts}=\sup_p\{h_t(p)-\ell_s(p)\}.
\]
At finitely many phases these are difference inequalities. Give edge \(s\to t\) cost \(2z-D_{ts}\). A feasible time scale exists exactly when each directed cycle has nonnegative total cost. Necessity follows from telescoping. For sufficiency add a source with a zero-cost edge to each phase, take shortest-path distances as \(a_t\), then subtract \(a_0\). Without further restrictions the optimum is half the maximum cycle mean of \(D_{ts}\), including loops at one phase. The loop values incorporate anisotropy that these scalar changes cannot remove.

Fix \(a_0=0\). Each allowed interval \(l_t\le a_t\le u_t\) adds edges \(t\to0\) of cost \(-l_t\) and \(0\to t\) of cost \(u_t\), omitting infinite bounds. They count zero times in the coefficient of \(2z\). A cycle with \(k>0\) spectral edges consequently gives a lower bound by dividing its total constant deficit by \(2k\). A cycle with no spectral edges checks the bounds alone. The program outputs actual times, material maximizers and the spectral log values on the extracted cycle. Its rational evaluation treats the stored binary log values as exact input. Enclosing the true surface eigenvalues would be required to turn that arithmetic into a continuum certificate.

If the final residual log range is \([m,M]\), an additional constant metric scale \((\exp M+\exp m)/2\) exactly balances the ordinary relative errors. The resulting maximum is \(\tanh((M-m)/2)\). The sphere normalization \(D_0\) stays fixed throughout this calculation because \(a_0=0\).

## Restrictions from the physical surface

A similarity of ratio \(s_t\) multiplies the true reach and diameter at that phase by \(s_t\). Taking \(a_t\ge0\) preserves any established per-phase lower bounds on reach. For a separate lower bound \(r_t>0\), the sharper condition is \(a_t\ge2\log(D_0/(10r_t))\). A sampled radius used as \(r_t\) only gives a sampled diagnostic. The physical run here uses nonnegative controls throughout and separately tests the resulting shape. It never bounds terminal diameter by initial diameter.

For fixed material witnesses with weights \(w_i\), center the initial and terminal world positions to \(A_i,B_i\) in their respective weighted means. The exact all-\(O(3)\) and translation quotient of weighted squared displacement at terminal scale \(s\) is
\[
 U_A+s^2U_B-2s\left\|\sum_i w_i A_i B_i^\top\right\|_*,
 \qquad U_A=\sum_i w_i|A_i|^2,\quad U_B=\sum_i w_i|B_i|^2 .
\]
Its square root bounds the full material supremum from below. The component of the allowed quadratic inequality containing \(s=1\) supplies terminal scale bounds. This preserves the same witnesses while their endpoint world positions move. Initial and terminal image diameters are repriced on the new shape.

## Continuous physical and metric representatives

Between neighboring knots interpolate \(a\) using \(10v^3-15v^4+6v^5\), \(0\le v\le1\). This gives a \(C^2\) time function that stays in the closed interval between its endpoint values. In particular nonnegative nodal controls imply exact absence of shrinking at every time. Sampled spectral constraints still require independent tests between knots. For a compact continuous family, the midpoint of the two optimal envelopes above is continuous in \(p\). Uniform smoothing gives a smooth spatial log scale with a loss bounded by its sup approximation error.

The actual numerical metric uses a specified odd periodic Fourier polynomial. On the \(97\times49\) work grid, compute the log-sum-exp approximation to each envelope at power 8192. Center the two approximations, balance the ordinary relative range, then interpolate this one fixed scalar in both material coordinates. Exponentiation preserves positivity everywhere. The independent time and space grid tests the resulting analytic spatial metric directly. The return archive contains its coefficients, the time knots, the actual world six-jets, all spectral generator values for the cycle certificate and the moving material witnesses.

This experiment starts from [the eleven-step physical movie](R940-a-single-spatial-torus-metric-is-eliminated-jointly-with-every-physical-phase-and-both-material-coordinate-directions.md). Its continuous reach still needs proof. The continuous reach and macroscopic certificate of the earlier rational cropped movie belongs to that earlier geometry.

## Prices of the eleven-step parent

Run 48055898880, job 147441200208, returned artifact 16167635713 of 27,774,631 bytes, SHA-256 `4cc71d82a15cc7ab497e5200f26eccfb82846b5538de901590ba7f96b18ce481`. For 99 sampled phases the unrestricted log optimum was .1383595125756517, attained in the dual by a single-phase loop. Enforcing nonshrinking ratios throughout the family gave .14339924253768244 with a two-edge witness. One active spectrum came from material (.12371134,.44897959). The secondary minimum-variation solution has **all time controls exactly zero**. The integer-fraction scores certify lower bounds for the stored finite binary log values. The original dyadic integers and the material index of each edge are in the return.

On 125 independent times, a fixed smooth spatial scalar alone changed the ordinary relative maximum from .14469077794 to .14368949672 and log RMS from .05890443 to .05971220. Adding the selected physical similarities produced the same values because all ratios equal one. The eight-point material lower bound is 2.92652730. Geometry on the study grid gave D₀=9.48277126, terminal diameter 12.05376059, focal radius .94860408 and minimum remote signed radius .94887481. This scalar family is retired on the eleventh parent. A new full matrix world deformation must be evaluated on its own actual input.
