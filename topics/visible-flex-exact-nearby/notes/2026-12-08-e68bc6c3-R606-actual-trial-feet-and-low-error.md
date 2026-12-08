# Actual trial feet and the complete low-error flow domain

At the same R596 Cauchy-matched field, the actual three reconstructed C2 meridian trials and the unresolved finite-47 low correction fit the complete complex acoustic domain:
\[
 D<6.510152\,10^{-6}<10^{-5}.
\]
This is the displacement budget used by the [new-label domain theorem](2026-12-08-e68bc6c3-R605-new-analytic-labels.md). The statement concerns this specified candidate. A remaining full-source inverse correction, a rotation reset, and any further northern label increment must still be added with their own prices.

For the three **actual** C2 trial fields, at fixed metric and on real angles, the two true feet separately have first-order absolute price below \(5.134193\,10^{-11}\) and complete quadratic remainder below \(9.015335\,10^{-17}\). Their total per-foot price is below \(5.134202\,10^{-11}\). The quadratic estimate includes both actual turning-circle endpoint terms. It is not a claim that the first variation vanishes.

## 1. Actual trial fields, not the old eight comparison waves

The inputs are the saved C2 reconstruction, run 48025282499/artifact 16150559781, of the unshifted three-source solve, run 48018531793/artifact 16149849698. The three columns are the left, middle **Bernstein coefficient**, and right coefficient. At each actual control the Bernstein weights are nonnegative and sum to one. The middle coefficient is not the function's midpoint value. Newton reverses the sign of the response; all positive prices below allow this reversal.

The new consumer reads the exact existing 4119-cell six material jets and eight physical jets, and the R592 original 2952 closed flow windows. Its coverage uses both closed endpoints and padding \(10^{-10}\). The hashes and all three-by-three quadratic matrices are in the receipt. It does not rebuild the scalar, the field bank, a matrix factorization or the previous eight-wave calculation.

Apply [R603, equations (4)--(11)](../results/R603-an-exact-first-jet-identity-for-the-true-nonlinear-acoustic-feet.md) with the actual three jet columns. In addition to the derivative price \(l_p\) in R603, retain the distinct first-value price
\[
 (l_p^{\rm value})_j=
 \int K_p(b_z|h_j|+b_p|(h_j)_\tau|+b_a|(h_j)_\theta|)
 +2\sup_\tau |V_p(h_j)_\theta|.
\]
The last term bounds both genuine root endpoints. For \(\sum|a_j|\le1\), put
\[
 (d_y)_j=(l_y)_j+\max_i(Q_y)_{ij},\qquad
 Q=Q_p+\operatorname{sym}(l_pd_y^T).
\]
Then \(|a|^TQ_y|a|\le\sum_j|a_j|\max_i(Q_y)_{ij}\), so the full partial-foot displacement is at most \(d_y\cdot|a|\), and the complete foot remainder is at most \(|a|^TQ|a|\). Taking the maximum entry of \(Q\) gives the claimed whole-family bound. The physical partial-foot price is below \(2.107918\,10^{-11}\); the largest \(l_p\) is below \(3.329998\,10^{-7}\). The signed two-foot mean remainder in cycles is below \(2.869671\,10^{-17}\).

These are real, fixed-metric first-jet prices. Their complex extension and the moving-root metric contribution are not inferred from this calculation. The complex domain in the next sections instead uses the already proved joint velocity densities, including the metric terms.

## 2. A time-L2 estimate for every unknown finite-47 low correction

Let \(y\) be the actual unresolved material field after the known three small center coefficients, with
\[
 \|y\|_{H^1_{\rm mat}\oplus\mathbb R^2}<Y=3.265\,10^{-12},
 \qquad |\delta\eta_y|\le Y/16 .
\]
The field norm is exactly \(\int(|y|^2+|y_\tau|^2+|y_\theta|^2)d\tau d\theta/(2\pi)\), as in R606. The angular orders are \(0,\ldots,46\) in \(\cos(3j\theta)\). On \(|\Im\theta|\le\sigma=.0009\), define
\[
 C_0^2=1+2\sum_{j=1}^{46}\cosh^2(3j\sigma),\qquad
 C_1^2=2\sum_{j=1}^{46}(3j)^2\cosh^2(3j\sigma).
\]
Cauchy--Schwarz in the exact cosine/sine masses gives evaluation bounds \(C_0\) and \(C_1\). In particular no pointwise bound on \(y_{\tau\theta}\) is assumed from \(H^1\).

Write \(x=(\|y\|_{L^2_\theta},\|y_\tau\|_{L^2_\theta},\|y_\theta\|_{L^2_\theta})\). For the seven acoustic slots \(y,y_\tau/w,y_\theta/w,H_{\tau\theta},H_{\theta\theta},y_\tau/w^2,y_\theta/w^2\), the row majorants on \(x\) are
\[
 (C_0,0,0),\ (0,rC_0,0),\ (0,0,rC_0),\
 (0,r^2C_1,r^2uC_0),\
 (0,r^2uC_0,r^2C_1),\
 (0,r^2C_0,0),\ (0,0,r^2C_0),
\]
where the actual compact bounds \(1/w<r=1.112,\ |u|<4.42\) are used. Thus the pointwise maximum \(e_7\) satisfies
\[
 \|e_7\|_{L^2_\tau}\le L Y,\qquad
 C_0<9.669030,\ C_1<780.335022,\ L<966.364640 .
\]
The seventh-slot description and the deletion of only the radial Hessian slot from acoustic velocities are those of [R605](2026-12-08-e68bc6c3-R605-seven-acoustic-jets.md). Gauss still requires that Hessian slot.

The reference root coordinate changes physical time by \(T_\eta\). At the actual parameter bound, \(64657|\delta\eta|<1.32\,10^{-8}\); the seven-slot connection conversion and the square root of the time-Jacobian price together are below \(1.000001\). This covers \(y\circ T_\eta\) and its material gradients without differentiating \(y\) three times.

For each saved middle row let \(a_i\) be its scalar velocity derivative times its northern reference weight, and \(d_i\) its upper time width. From artifact 16144769178, exact rational accumulation of the saved upper endpoints gives
\[
 M_{\rm middle}=\left(\sum_{2949\ {\rm rows}}d_i a_i^2\right)^{1/2}
 <132.117959 .
\]
The four root zones have scalar densities \(22\) times
\(9.624773,6.316520,9.898220,6.439686\), and lengths
\(.00008,.00008,.00006,.00006\), respectively. They give
\(M_{\rm roots}<3.030051\). The middle and root covers may overlap; the proof uses the sum of these two L2 norms and makes no disjointness assumption.

Cauchy--Schwarz now gives the complete complex low-field displacement price
\[
 D_{y,\rm scalar}
 \le(M_{\rm middle}+M_{\rm roots})L\,Y(1.000001)
 <4.264168\,10^{-7}.
\]
The independent metric price \(9959.481693(Y/16)<2.032357\,10^{-9}\) is added. Adding the [actual trial family's complete joint displacement](2026-12-08-e68bc6c3-R606-actual-trial-nonlinear-budgets.md), \(6.081702\,10^{-6}\), proves the displayed bound \(D<6.510152\,10^{-6}\). This is a whole-flow, whole-angle price on physical \(X=3\theta\) width .0027.

## 3. Pointwise state gates at both moving roots

The preceding integral estimate does not replace the pointwise state hypotheses. Those follow separately from the existing [one-sided mean formula](2026-12-08-e68bc6c3-R596-unresolved-meridian-weak-taylor.md), using \(Y_0=3.266\,10^{-12}\), \(|H_{ss}(y_0)|<.000030\), and
\[
 |y|<4.74\,10^{-12},\quad
 |y_\theta|<1.859\,10^{-10},\quad
 |y_{\theta\theta}|<1.834\,10^{-8}.
\]
The actual R539 middle radial receipt, blob b26531692607236a487af00c8df8553f5d5b4a28, has south group 33 covering [4.634581119672095,4.702598729359129] and north group 56 covering [6.198986142473858,6.267003752160892]. After the R596 metric inclusion use
\[
 (w_{\min},w_{\max},|u|)=(.999,1.004,.061),\quad(1.572,1.616,.391).
\]
Both root neighborhoods and their one-sided averaging intervals stay within these groups. Choose \(\ell_S=2^{-13},\ell_N=2^{-14}\). The full existing formula is
\[
 \left|{y_\tau\over w}\right|
 \le1.065\left({\sqrt{93}Y_0\over w_{\min}\sqrt\ell}
             +{w_{\max}(.000030)\ell\over2}\right)
       +{1.901\,10^{-12}\over w_{\min}}.
\]
It gives \(4.998819\,10^{-9}\) and \(4.308139\,10^{-9}\). Finite-angle Bernstein bounds give
\[
 |H_{\tau\theta}|\le{138\over w_{\min}}|y_\tau/w|
                     +{|u||y_\theta|\over w_{\min}^2},\qquad
 |H_{\theta\theta}|\le {|y_{\theta\theta}|\over w_{\min}^2}
                     +{|u|\over w_{\min}}|y_\tau/w|.
\]
The real seven-slot maxima are below \(6.905389\,10^{-7}\) and \(3.782249\,10^{-7}\). Multiplying by \(e^{138(.0009)}(1.000001)\), then adding the actual trial's \(4.324193\,10^{-8}\), gives south/north reference maxima
\[
 8.251001\,10^{-7},\qquad4.714845\,10^{-7},
\]
both below \(2\,10^{-6}\). The whole middle tube remains below .001 by the existing global strong correction box and the same finite-angle Bernstein factor. Thus the entire interpolating reference path satisfies the state gates used in section 2.

[Consumer](r508_physical_material_integral/r606_actual_trial_feet_and_low_error.py) · [Receipt](2026-12-08-e68bc6c3-R606-actual-trial-feet-and-low-error-receipt.json). Run 48035759445/job 147371982535 succeeded. The new calculation prices the actual saved fields and unknown low error; it proves neither an exact rotation nor a complete nonlinear zero.
