# The actual full coset, its bilinear trace, and polarized Cartier equality

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

固定 E=389a1、充分大超奇异 p≥11 及原合法 q。使用真实完整 frame 的 Y→X=Y/H、原 U 陪集、原指标 I 和所有 Weil 分支。h、J、H=J−2Lh、ζ、U(v)=C(vζ)/ζ 均为[原第二微分](R1084-native-second-differential-corrected-cartier-nonzero.md)中的规范对象；C 是绝对 Cartier，标量须取逆 Frobenius。目标完整 Picard 平均仍待证。

## A polarized Cartier equality for the genuine unindexed coset

Let T_U=sum_(i in Ui0) d_i^* f, Z_F=h_(T_U), Z_H=H_(T_U), where U is the entire prime-to-p complement of H in the nonsplit torus at q. Both have H-norm zero by the linear integral construction and the genuine all-lines a_q norm. With D=sum j sigma^j we have F_I=D Z_F, H_I=D Z_H. For any true AS coordinate y with sigma y=y+1,
  Tr_H(y Z_H)=H_I,          Tr_H(y Z_F)=F_I .
One may take the actual normalized Hasse incidence y'=-(sum I_i K_i d_i^*f)/(c f_*), which has the required difference by the true unit section. Further poles of this coordinate, including cusps and coarse ramification of the displayed frame maps, are treated by the enlarged twist of the complete fixed-point calculation. On a horizontal l-edge the pulled-back source and target AS coordinates differ by an H-invariant function; in Tr_H against the zero-norm target Z_F this difference drops exactly. Thus the complete corrected pointwise term H_I plus its whole horizontal correction has a bilinear trace on Y with the original numerator. This statement takes the H trace before the proper Picard trace. It uses no division by p and does not discard the target-dependent K_l in the horizontal terms.

There is another native Hodge-domain test on this coset. For two genuine linear combinations eta,nu of prime-to-p arrows put v=h_eta h_nu. On the ordinary tame curve
  C(H_nu eta+H_eta nu)=-dU(v)+2C(v dL),
  C^2(H_nu eta+H_eta nu)=2C^2(v dL).
To check the signs, in the two Tate terms giving a Cartier index m write n_1+n_2=pm with both n_i units. The equalities j(n_2)=j(n_1)-m/n_1 and n_2=-n_1 mod p give
  j(n_1)/n_1+j(n_2)/n_2 = m/n_1^2 = -m/(n_1 n_2).
This is exactly the coefficient of -dU(v), also over the cusp coefficient field with absolute inverse-Frobenius on both sides. Integral exponents in a width-e parameter give the same identity after replacing every n by n/e and using zeta=e dlog t. Finally h_nu eta+h_eta nu=dv, so -2C(L dv)=2 C(v dL). Equality can first be checked on the second Igusa cover and then descends by separable pullback. If v has base pole at most 2p then v zeta has first-Igusa u-order at least -2p^2+3p. The smallest surviving Cartier exponent is of the form pj-1, so C(v zeta)/zeta has order at least -3(p-1) and U(v) has base pole at most three. The differential C(v dL) likewise has base pole at most four, since ord(v dL)>=-3p-2. Cusps are regular by the original cusp expansions. The second Cartier output has at most simple poles, whereas the first has poles at most four. In particular at the unmarked fixed level their m-parts enter the actual finite Hodge windows already proved. In the case nu=T_U, eta=f_* the first input is literally Z_H f_* + H_f T_U, keeping both cross terms. Using only Z_H f_* would change the identity. These Hodge and pole formulas leave the nonvanishing of the complete corrected, marked Picard moment as a separate arithmetic problem.


The Artin--Schreier coordinate used here comes from [the unprojected integral Hasse section](R1084-single-q-unprojected-integral-hasse-section.md); the full source-mass convention and horizontal correction are those of [the corrected coherent trace](R1084-complete-proper-corrected-coherent-trace.md) and [the full-frame Frobenius separation](R1084-full-frames-cm-frobenius-index-separation.md). In particular the H-trace identity is followed by the entire proper Picard trace. No particular CM class, horizontal line, or one of the two bilinear cross terms is selected in place of that full trace. The bounds refer to the genuine fine supersingular divisor and actual cusp parameters.
