# R557 working lemma: full fractional transport through the current near-identity corrections

For either R540 field use its actual R545 inverse curvature label \(\psi\), and put
\[
 \mathcal C=(1+|D_x|^2)^{1/2},\qquad
 T_bu=(\psi')^b u\circ\psi,\quad b=5/6.
\]
In normalized period \(2\pi\), with **all** Fourier modes retained,
\[
 \boxed{\ \|\mathcal C^{1/3}T_b\mathcal C^{-1/3}\|
       <3.541253\quad(S),\qquad <2.005418\quad(N).\ }\tag{1}
\]
The respective squared bounds are \(12.540472\) and \(4.021701\).
This is a full change-of-space bound, not a Fourier high compression and not yet a bound for the complete cap graph. The actual R556 nonlinear field has not been substituted.

## A quantitative fractional multiplier

For \(0<s<1\), let \(h\) be real Lipschitz with \(\|h\|_\infty\le\delta\), \(\|h'\|_\infty\le L\). The Bessel semigroup representation shows that the off-diagonal kernel of \(\mathcal C^s\) is bounded in modulus by the periodization of
\[
 c_s|r|^{-1-s},\qquad
 c_s=\Gamma(1+s)\sin(\pi s/2)/\pi .
\]
Indeed insert the periodized heat kernel into
\[
 \mathcal C^s u=u+\frac{s/2}{\Gamma(1-s/2)}
 \int_0^\infty e^{-t}(u-e^{-tD^2}u)t^{-1-s/2}\,dt;
\]
dropping \(e^{-t}\) only increases the positive kernel. The elementary heat integral gives the displayed Riesz coefficient. The identity term commutes with multiplication.

The commutator kernel is bounded by
\(c_s\min(2\delta,L|r|)|r|^{-1-s}\). Its two Schur integrals are at most
\[
 \frac{2c_s}{s(1-s)}(2\delta)^{1-s}L^s .
\]
This integrates over the **whole** real line before periodization, so no circular tail is omitted. Since \(\|\mathcal C^s u\|_2\ge\|u\|_2\),
\[
 \|\mathcal C^s M_{1+h}\mathcal C^{-s}\|
 \le1+\delta+\frac{2c_s}{s(1-s)}(2\delta)^{1-s}L^s. \tag{2}
\]
At \(s=1/3\), log convexity between \(\Gamma(1)=\Gamma(2)=1\) gives
\(c_s\le1/(2\pi)\), hence the coefficient in (2) is at most \(9/(2\pi)\).

For a degree-one increasing map \(\varphi\), \(m<\varphi'<M\), its unweighted composition \(U_\varphi u=u\circ\varphi\) has
\[
 \|U_\varphi\|_2\le m^{-1/2},\qquad
 \|\mathcal C U_\varphi\mathcal C^{-1}\|
       \le\max(m^{-1/2},M^{1/2}).
\]
Interpolate these exact two estimates. To bound the weighted pullback take
\[
 h=(\varphi')^{5/6}-1,\quad
 \delta=\max(M^{5/6}-1,\,1-m^{5/6}),\quad
 L=(5/6)\|\varphi''\|_\infty m^{-1/6}
\]
and multiply the composition bound by (2).

## The exact current factorization

R550 and R551 give
\[
 \chi_m=C\circ\chi_o\circ R,\qquad
 \psi_m=R^{-1}\circ\psi_o\circ C^{-1}.
\]
Thus the weighted pullbacks factor in the reverse composition order:
\[
 T_b(\psi_m)=T_b(C^{-1})\,T_b(\psi_o)\,T_b(R^{-1}). \tag{3}
\]
All three act between normalized circles with the same \(\mathcal C\)-scale.

For the old corrections, the defect derivative is at most
\(d_1=(2.306\,10^{-10})/.0027122\). The new correction derivatives lie above
.976457, and the extra odd-clock map has derivative above .9999. Therefore
\[
 C'>\frac{.976457(.9999)}{1.00002714(1+d_1)}>.97633.
\]
Together with the already paid \(C'<1.02383,\ |C''|<54\), this gives
\[
 .9767<(C^{-1})'<1.0243,\qquad |(C^{-1})''|<58.1 .
\]
The other near-identity change satisfies
\[
 .99999989<(R^{-1})'<1.00000011,\qquad
 |(R^{-1})''|<.001000001
\]
from \(|R'-1|<10^{-7},\ |R''|<.001\). All five gate inequalities are evaluated with directed Q160 integers.

Using (2), the two **whole-space** factors in (3) are respectively below
\[
 1.655401982,\qquad 1.000004497. \tag{4}
\]
For the old true inverse labels, use R516's exact triples
\[
 (.81348742,1.52339064,7.414657)_S,\qquad
 (.90493466,1.13516476,.474707)_N.
\]
Their weighted pullback has \(L^2\) norm at most \(L_0=M^{1/3}\). A direct derivative bound is
\[
 H_1=\left[M^{2/3}+M^{8/3}
             +\big((5/6)B m^{-2/3}\big)^2\right]^{1/2}.
\]
Interpolation gives
\(\|\mathcal C^{1/3}T_b(\psi_o)\mathcal C^{-1/3}\|
 \le L_0^{2/3}H_1^{1/3}\),
below 2.139200621 and 1.211433157. Multiplication with (4) proves (1).

This uses the actual current-to-old map, not the old label in place of the new one. Its small amplitude and derivative are priced together in the commutator. The full constant channel and all intermediate frequencies survive each factor in (3).

[Current exact factorization](../results/R550-complete-current-raw-cap-reflections-in-the-true-locked-labels.md) · [Current higher jets](../results/R551-current-inverse-label-jets-and-complete-conformal-impedance-remainder.md) · [Old full label jets](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) · [Directed source](2026-12-07-e68bc6c3-R557-near-identity-fractional-pullback.mjs) · [Short receipt](2026-12-07-e68bc6c3-R557-near-identity-fractional-pullback-receipt.json).

This lemma is being used to assemble the remaining complete physical cap terms in the actual Fourier space. It does not by itself supply a finite Schur inverse or a full nonlinear zero.
