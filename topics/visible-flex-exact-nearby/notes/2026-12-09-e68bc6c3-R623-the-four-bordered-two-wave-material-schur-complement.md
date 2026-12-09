# An invertible two-wave material Schur complement with the four original physical borders

Use the complete R608 meridian with all radial modes on angular orders \(0,\ldots,354\), both true positive wings and regular polar boundary maps, the two physical parameters \(16\eta,\kappa\), and the two original gauges. Enlarge it by the two actual R623 trial directions \(H_F,H_R\). Their two-dimensional Schur complement \(S_4\) in the original \((F,R)\) basis is invertible, with
\[
 \det S_4<-1.7141098\,10^{-8},\qquad \sigma_{\min}(S_4)>.00010172485 .
\]
This proves invertibility of this enlargement after eliminating the original continuous four-bordered block. The displayed lower singular value applies to the remaining two coefficients in their original Euclidean basis. Adding the compact metric pulse \(\xi\) and the physical rotation row gives a different Schur complement. Its positive directional value is bounded below by \( .00001572905\) in the first comparison below. The corresponding two-direction determinant remains unresolved with the current fifth-border prices.

Let \(B_4=\left(\begin{smallmatrix}B&P\\G&D\end{smallmatrix}\right)\), with symmetric scalar form \(B\). Set \(V_i=H_i-U_i\) on each ray. The low field \(U_i\) is the shared scalar trial and its continuous turning correction. It has zero parameter coordinates. Write \(b_i=B(V_i,\cdot)\), \(\gamma_i=G(V_i)\), \(\pi_i=P^*V_i\) and \((x_i,p_i)=B_4^{-1}(b_i,\gamma_i)\). The test and trial use the identical \(U_i\) in the normal and transposed directions. This change of basis preserves the Schur complement of the full low block. The high trial classes are independent modulo that block by their physical northern turning traces. The continuous \(B_4\) inverse and the two physical classes are the ones in [R608](../results/R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md) and the [two-wave domain construction](2026-12-09-e68bc6c3-R623-seventeen-neighbouring-polar-tests-and-a-positive-two-dimensional-material-form.md).

## The signed four-border calculation

Before the remainder is applied, the actual normalized quadratic values on \(w_+=(33/64,1)\) and \(w_-=(1,-5/8)\) obey
\[
 K'_U[\widehat w_+]>.00017326609518,\qquad
 K'_U[\widehat w_-]<-.00081005713004 ,
 \qquad \widehat w=w/|w| .
\]
Use the signed quadratic entries in the [turning-corrected trial form](2026-12-09-e68bc6c3-R623-measured-turning-corrections-and-their-signed-inverse-actions.md). Its subsequent inverse-comparison table is not needed for this initial step. The [complete uncertain scalar prices](2026-12-09-e68bc6c3-R623-the-complete-uncertain-scalar-material-source.md) are \(\Gamma_i\) per unit ray, with both positive-wing errors, all retained orders and the complementary zero-node derivative price. The four physical observations used here are the actual \((\pi_i,\gamma_i)\) of \(V_i\). The compact control and the phase are independently measured on the same fields. Artifact \(16283584944\) of run \(48304504595\) contains the six signed intervals for each unnormalized ray; JSON SHA-256 `d1b74b5f3b54f02961a04e9ba0fe1b6c9f9c6f4ebc0877b27946795b1150d7d6`. The two gauge rows keep the actual cut means on the original polar lifts and the signed amplitude at the meeting node.

For a ray \(w=(a,b)\) set \(d=(-a,-b,a,b)\). To bound the upper diagonal correction from the 14-variable native comparison, use passive load \((d,0)\) and active source \((\pi,\gamma)\). For the opposite orientation use \((0,-d)\) and \((-\pi,\gamma)\). These follow by writing the two field faces as half the sum and half the difference of the transposed and normal loads. Their uncertain scalar components therefore cost \(\Gamma_i|w_i|^2\) once on the indicated face. The native signed load \(d\) remains in the quadratic form. Use both ends of the common \((1,3)\) witness error of the [original signed corners](2026-12-09-e68bc6c3-R623-signed-witness-corners-and-the-native-turning-rows.md). For each end eliminate its four physical and two witness variables exactly. Expand the resulting affine quadratic at the center of each measured four-coordinate box. Bound its linear error by the sum of absolute linear coefficients times radii, and the quadratic error by the absolute matrix on the two radius factors. Thus correlations involving a common physical column enter the signed center before the radii are paid. The normalized upper charges for these two physical bordered and encoded terms are \(1.036436\,10^{-8}\) and \(1.760702\,10^{-8}\). All sixteen normal and unit-gauge calibration identities between the separate scalar frames and the ten-variable observable form pass as exact rational equalities.

Write \(p=\widehat w_+^*S_4\widehat w_+\), \(n=-\widehat w_-^*S_4\widehat w_-\), and \(e=\frac12|\widehat w_+^*(S_4-S_4^*)\widehat w_-|\). For \(e\) use the exact scalar symmetry identity
\[
 k_4=\tfrac12\{p_+\cdot(\pi_--P^*x_-)-p_-\cdot(\pi_+-P^*x_+)\}.
\]
Here \(p_i\) with a subscript is a physical parameter pair, distinct from the scalar directional lower bound \(p\). The [joint four-observable comparison](2026-12-09-e68bc6c3-R623-joint-skew-and-phase-trials-on-the-original-material-reactions.md) gives the signed response center \(2U_{oi}v_i\) and simultaneous ellipsoid \(2\sqrt{U_{ii}[v_i]+\Gamma_i|w_i|^2/2}\,S_o^{1/2}\overline{\mathbb B}_4\). The encoded and active input is \(v_i=(d_i,\gamma_i)\) in pure normal orientation. Subtract the actual \(\pi_i\) on the last two center entries. The term with two uncertain vectors uses all four pairings of the two endpoint forms via the exact \(8\times8\) Schur bound. The term with one uncertain vector uses the maximal support of its ellipsoid on the signed center of the other. This includes the measured active and encoded source, its uncertainty and both real turning circles.

| Scalar reserve | \(p\), lower | \(n\), lower | \(e\), upper | Original-basis \(\sigma_{\min}\), lower |
|---|---:|---:|---:|---:|
| \(4.79154174\,10^{-10}\) | .00011284006919 | .00015738931346 | .00002478945926 | .00010172485 |
| \(2.43\,10^{-10}\) | .00011140417781 | .00014446382863 | .00002530033288 | .00009764007 |

For the original Euclidean basis, the magnitude of its skew entry is \(k=e\sqrt{461465}/677\). This is the inverse absolute determinant of the normalized ray basis. The symmetric part of \(S_4\) has one eigenvalue at least \(p>0\) and one at most \(-n<0\) by the two Rayleigh tests. In its orthogonal eigenbasis the matrix has entries \(\left(\begin{smallmatrix}A&k\\-k&-B\end{smallmatrix}\right)\) up to the sign of \(k\). Thus \(\det S_4\le-pn+k^2\). For \(k^2<pn\) its smaller singular value obeys
\[
 \sigma_{\min}\ge
 \frac{p+n-\sqrt{(p-n)^2+4k^2}}2
 =\frac{2(pn-k^2)}{p+n+\sqrt{(p-n)^2+4k^2}} .
\]
Indeed the two exact singular values are the half sum and half difference of \(A+B\) and \(\sqrt{(A-B)^2+4k^2}\); the smaller expression increases in each of \(A,B\). Substitution of the outward endpoints above, or squaring the positive comparison with \(p+n-2\sigma_{\min}\), gives the table. At the second reserve the corresponding determinant is below \(-1.5449387\,10^{-8}\).

## Adding the original phase

The full remaining two-wave reaction is exactly \(S_4-c\phi^*/s_\xi\), where \(s_\xi=d-\ell B_4^{-1}g\),
\[
 c_i=P_\xi V_i-(b_i,\pi_i)^*B_4^{-1}g,\qquad
 \phi_i=\ell V_i-\ell B_4^{-1}(b_i,\gamma_i).
\]
[R618](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md) and its [real-foot refinement](2026-12-08-e68bc6c3-R618-resolved-real-phase-and-locked-response.md) give \(-.009818896<s_\xi<-.0047141229\). Both ends of the reciprocal bracket are used.

Evaluate the literal R618 calibrated pulse and phase adjoint on the encoded loads and their four active coordinates. The original signed gauge coordinates of \(q_0\) are \((.00006884134683812727,-.014669611352384874)\). The physical coordinates of \(p_0\) are \((.000008860492687696134,5.634053794318613\,10^{-11})\). These are the binary64 values from run \(48071506968\), job \(147495260581\). Use the reported two-sided bounds for the calibration coefficients. The independently solved unit-\(16\eta\) adjoint and two normal cut-mean trials give their signed auxiliary coordinates in run \(48090913784\), job \(147578954429\), after division by the distinguished column scales. Each calibration coefficient multiplies its entire signed action.

Complete the two input squares in their own orientations. For the transpose square its encoded load occupies both scalar faces with \(d/2,d/2\); \(\pi\) acts on the first two active variables. For the normal square use the calibrated ten-variable comparison previously measured. In each case add the appropriate retained and zero-node cost, evaluate the pulse residual on both independent gauge coordinates, and retain the phase residual on the curvature coordinate. For the full half-skew the code computes both a direct enclosure and the joint two-copy ellipsoid against the three skew pairs. The copy scale is positive and constant across both rays. Only the smaller independently certified bound is used.

At the larger reserve this gives
\[
 |c_+|<1.676983\,10^{-7},\quad |c_-|<2.797441\,10^{-7},
 \qquad |\phi_+|<3.455651,\quad|\phi_-|<10.974603
\]
on the unnormalized rays. After normalization the full half-skew is bounded by .000249193402. The positive directional value of the complete five-bordered Schur complement is strictly above .00001572905. The enclosure of its other direction permits a positive value up to .000310926391. At the second reserve the full half-skew bound is .000312566588. These full phase bounds preserve the true direct six observations and the original full-field inverse. At present they do not give a two-direction determinant for the original five-bordered block. The other finite material and optical directions remain independent.

The exact rational [full two-ray reader](r508_physical_material_integral/r623_joint_material_reaction.py) is pinned at `93e88b3f2972555a7878e350ef848c0f9f0180e0`. Run `48306243329`, job `148311269830`, artifact `16284884745`, ZIP SHA-256 `b6325f0d13c2c84776b59f037ddf8dc30e60aa84f0bd4de9f490f493cc7d7fbb`. Actual pull `12:53:07.765745832Z`, head `9f7978b2e42c628f0fbc43cb5ddff8ed10efcb7d`, root and topic rule blobs unchanged.
