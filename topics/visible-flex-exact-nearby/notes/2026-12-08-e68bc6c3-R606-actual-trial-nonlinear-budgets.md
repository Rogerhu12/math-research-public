# Complete nonlinear prices for the actual three reconstructed reference trials

For the actual dyadic \(C^2\) meridian trials attached to [R606](../results/R606-a-continuous-355-mode-inverse-at-the-cauchy-matched-material-lock.md), the complete raw Gauss Taylor remainder at the R596 anchor is below
\[
 1.210172\,10^{-19}
\]
for the whole three-coefficient Bernstein family. This includes the two free annular cut fluxes, both original complete polar primitives, the northern scale and the two parameter coordinates. Both actual nonzero cut heights are retained. Reversing the trial and parameter signs gives the same estimates.

The result concerns these explicit reference trials. The unresolved low-center difference \(y\), the further correction needed for the entire physical source, the type-fixed/raw first-differential difference, and the subsequent true phase reset have separate prices. No exact Cauchy-tangent or full Newton-convergence assertion is made.

## Actual inputs and the complete family

Use the 4119-cell reconstruction from run48025282499, artifact16150559781; physical-jets.npy has SHA256
2867e7993b7d7a2ecffdcf3ffa94f0ad5145c4cde5fc93cf46cf15761dddd551.
The original complete nodal response and both parameter rows are in run48018531793, artifact16149849698. Every file is checked against its generating summary. The two summary SHA256 values are recorded in the receipt.

The scalar trial has all355 physical cosine orders. The original five interior shape functions, selected dyadic nodal first and second derivatives, and original endpoint heights define the exact \(C^2\) polynomial. The three coefficient fields are Bernstein coefficients in the recorded control interval; the middle coefficient is not a function sample at the midpoint.

The cellwise component array has axes
\[
 [4119,\ {\rm original}/C^2,\ {\rm full}/{\rm low46}/{\rm high47},
   \ \tau/\theta/{\rm value}\ L^2,\ 3].
\]
Its entries are already directed \(L^2(d\tau\,d\theta/(2\pi))\) norms, including the cosine masses and actual cell widths. The separate local-H1 array has angular subspaces on its third axis, not complex angular strips.

## Volume, both free cuts, and both genuine caps

On each actual cell use the [R600](../results/R600-a-joint-scalar-and-metric-weak-taylor-bound-with-the-original-polar-rows.md) gradient and value coefficient bounds
\[
 e_i(367E_{1,i}+6.72G_{1,i}),\qquad
 e_i(12930E_{0,i}+831G_{1,i}+45466G_{0,i}).
\]
Here \(e_i\) is the maximum of the local six physical scalar jets and the actual three metric-jet bounds. The existing physical frame is widened by an additional factor1.00000001. The exact trial parameter obeys \(|\delta\eta|<8.171480\,10^{-18}\). For \(\gamma=\delta\eta\,g\), use \(|g|<1.235,\ |g'|<22.87,\ |g''|/w_A^2<2500\). The first derivative is supported in [4.6473,6.757], and \(g=0\) on its southern side. Integrate these actual support intersections against the exact dyadic time nodes. All strong radii are below .001.

Square and sum the two coefficient bounds over the disjoint cells. No artificial cell indicator is differentiated. For the entire Bernstein family take independent maxima of the positive jet, energy and parameter inputs before forming the quadratic majorant. Merely taking the largest of the three individual quadratic outputs would not justify the family assertion.

At the original cuts the exact retained values and selected first and second derivatives are used directly. With \(p_e=h_\tau|_e\), the annular boundary price is
\[
 1.26\left[\sum_{e=S,N}
   \left(367e_e\|(p_e,h_\theta|_e)\|_{L^2_\theta}\right)^2
 \right]^{1/2}.
\]
The metric-slope boundary term vanishes on the two genuine metric germs. The slope itself is not set to zero and no cancellation with an unproved Cauchy condition is assumed.

For each true cap use the [R597](../results/R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md) full norm
\[
 \epsilon_e=\max\left\{
 \sum_{j\ge1}1.01^j\frac{n(n-u_e)|h_j|}{w_e\rho_e|d_e|},
 \frac{|h_0|}{d_e^2},
 \frac{\|p_e\|_{1.01}}{w_e\rho_e|d_e|},
 |\gamma_e|\right\},\qquad n=3j .
\]
The southern scale is fixed. The checker uses the actual lower cut radii, \(|d_e|>2.09\), \(u_e>.9997\), and lower ratios .99799 and .63429 for \(\rho_e/w_e\). All355 input modes enter the exact rational Wiener sum. The complete cap outputs remain infinite-dimensional. Their radii satisfy
\[
 \epsilon_S<1.077499\,10^{-13},\qquad
 \epsilon_N<4.887037\,10^{-14}.
\]
Apply the primitive constants6 at the south and34 at the north, with the two actual \(w_e\rho_e|d_e|\) upper bounds and the complete trace-pair bound1.26. The auxiliary profile and both material gauges are affine.

| Complete whole-family contribution | Strict upper bound |
|---|---:|
| Gradient-test volume coefficient norm | \(1.205901\,10^{-19}\) |
| Value-test volume coefficient norm | \(1.015883\,10^{-20}\) |
| Combined volume | \(1.210172\,10^{-19}\) |
| Both free annular cut fluxes | \(7.315553\,10^{-30}\) |
| Both full raw polar rows | \(6.376978\,10^{-29}\) |
| Complete raw Taylor remainder | \(1.210172\,10^{-19}\) |

## Actual strong input to the true-foot domain

The existing real and physical-\(\theta\)-strip .00225 eight-jet envelopes, with the additional frame guard above, give by three-lines interpolation
\[
 \|{\cal J}_{\rm acoustic}h\|_{|\Im\theta|\le.0009}
 \le (J_0^3J_{.00225}^2)^{1/5}
 <4.324193\,10^{-8}.
\]
This is the required \(X=3\theta\) width .0027. Dropping the \(ss\) slot is legitimate only for the [seven acoustic jets](2026-12-08-e68bc6c3-R605-seven-acoustic-jets.md); the full \(ss\) slot was retained in the Gauss calculation.

At the actual metric increment the root alignment multiplies these seven jets by less than1.000000000001. The complete [R605](../results/R605-a-common-nonlinear-domain-and-full-joint-hessian-for-both-true-feet.md) first prices therefore give, for either true foot,
\[
 D\le140.643614(1.000000000001)(4.324192870\,10^{-8})
       +9959.481693|\delta\eta|
 <6.081702\,10^{-6}<10^{-5}.
\]
The root seven-jet radius is below \(2\,10^{-6}\). This verifies the whole nonlinear foot-domain gate for the explicit trial itself. It is a displacement budget, not the error of an exact prescribed-rotation conjugacy; the full field and its eventual phase correction still must meet all the remaining conditions.

[New consumer](r508_physical_material_integral/r606_reference_trial_budgets.py) · [Short receipt](2026-12-08-e68bc6c3-R606-actual-trial-nonlinear-budgets-receipt.json). The consumer embeds input binary64 upper bounds exactly into rational arithmetic and rounds every square/fifth root upward at256 bits. Run48031327124/job147356786576 succeeded without rerunning any trial construction or physical producer. Artifact16154157811 contains the exact rational outputs and local volume prices, SHA25610bdb673f9011936b91a6391a5961e537bebc29a0a239699b0a0a17e6dff03a2. Its actual pull at09:37:42.305887 UTC readcc16acb4cf47e9aaf4f08c5d920b798d37e3ec5a with both README blobs unchanged.
