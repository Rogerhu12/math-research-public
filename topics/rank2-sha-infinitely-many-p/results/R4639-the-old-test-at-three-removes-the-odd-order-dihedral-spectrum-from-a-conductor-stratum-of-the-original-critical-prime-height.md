# R4639 — The old test at three removes the odd-order dihedral spectrum from a conductor stratum of the original critical-prime height

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-old-test-at-three-removes-the-odd-order-dihedral-spectrum-from-a-conductor-stratum-of-the-original-critical-prime-height.md)。以下保留全部证明正文。

# The old test at three removes the odd-order dihedral spectrum from a conductor stratum of the original critical-prime height

Keep the actual signed Fermat norm-one row for \(q=19\) or \(37\). Write \(K=\mathbf Q(\sqrt{-3})\), \(\delta=\sqrt{-3}\), \(\epsilon=\epsilon_K\), \(C\) for the character on the first place over \(q\), and \(\phi=C|_{\mathbf A_\mathbf Q^\times}\) for its rational cubic character. Use \(\bar C=C^{-1}\). In the differentiated \(C\) term of the [split-valuation series, (4)–(5)](../notes/2026-12-14-the-sharp-mean-denominator-exponent-of-the-original-fermat-norm-one-products-and-their-genuine-determinantal-columns.md), the distinguished theta is \(F=F_C\) and the spectator is \(B=F_{\bar C}\). Both are primitive at three. Keep the actual \(U_q+1\), old index dilations, and the depletions of the original \(f_0=\theta(D)\). The indices of the old shell multipliers are prime to three and \(1\bmod 3\). The numerator \(f_0\) is already 3-depleted. In the [critical-prime Gram formula](../notes/2026-12-14-discrete-cuspidal-spectrum-at-the-critical-exterior-primes-of-the-integral-fermat-heat-product.md) all the testing vectors in the \(f_0\) representation therefore have their original conductor-\(27\) newvector at three. Indeed the numbering projection can be applied to each such dilate of \(f_0^{[M]}\) and acts identically, since its nonzero indices are \(1\bmod 3\). The three-adic level of all the other inputs divides \(27\).

Let \(\eta\) be a finite-order Hecke character of \(K\) trivial on \(\mathbf A_\mathbf Q^\times\), whose local conductor at the place over three is \((\delta)^2\). Put
\[
 T=\operatorname{AI}_{K/\mathbf Q}(\eta)\otimes\phi^{-1}.
\]
The local character is nontrivial on the order-three principal-unit quotient at three. Conjugation inverts it. Hence \(T_3\) is supercuspidal, of rational conductor exponent \(1+2=3\). The conjugate of the holomorphic weight-one \(T\) is the weight-minus-one isotype tested against \(F\) in the Gram formula. All conclusions concern this isotype whenever it occurs at the other specified levels. On interchanging \(C,\bar C\) use the conjugate rational character instead.

**Result.** In this isotype the complete old test at three multiplies the contribution with the two undilated theta legs by
\[
                         \eta_3(\delta)-1.                              \tag{1}
\]
This formula applies separately to each old term away from three, at each horocycle height, before summing isobaric constituents. The sign \(\eta_3(\delta)\) is real because \(\delta^2=-3\). In particular every such odd-order \(\eta\) makes zero contribution. For the other sign the local scalar is exactly \(-2\). The corresponding undilated global projection can still vanish.

## The paired local self-twists

Consider the global trilinear period with factors \(\overline{f_0}, B,T\), using the two holomorphic weight-one lines at infinity. Their central characters multiply to one. If this period is identically zero there is nothing to check. Otherwise local uniqueness factors its values on pure tensors into local invariant trilinears, up to a common scalar. At a place \(v\), both of the last two representations are self-twists by \(\epsilon_v\). Use the same Whittaker character on these two factors and normalize their self-intertwiners by
\[
                      I_v W(g)=\epsilon_v(\det g)W(g).
\]
Thus the product of the two operators commutes with the diagonal group, and acts on the local trilinear by a sign. The product of the signs is \(+1\). Indeed on each global cuspidal representation the tensor of these operators acts by multiplication by \(\epsilon(\det g)\), as follows directly from the Whittaker expansion and \(\epsilon|_{\mathbf Q^\times}=1\). The two global multipliers cancel pointwise in the trilinear period.

All signs away from three are \(+1\). At split places the character is trivial. At an inert finite place both Whittaker newvectors of \(B,T\) are fixed: the twisting character is unramified, so the level and its unit character are preserved, and the value at the identity stays one. There is a nonzero test with these two vectors simultaneously. Here \(f_0,B\) are unramified, including at two. If \(T\) is ramified one translates the **first**, \(f_0\), vector by \(\operatorname{diag}(\varpi^{-c(T)},1)\); otherwise take all three spherical. This is the two-unramified test-vector theorem of [Nyssen](https://arxiv.org/abs/0710.4791) and [Dimitrov–Nyssen, Section 4.4.1 of the two-principal-series paper](https://arxiv.org/abs/0810.1807). The unramified calculation and the test-vector criterion are applied to the trilinear itself, so these auxiliary choices determine its sign on *all* other old vectors at that place. At infinity both holomorphic minimal types have Whittaker support on the same determinant component, hence the signs on them multiply to \(+1\). Their product pairs nontrivially with the antiholomorphic weight-two minimal type: pointwise multiplication in the holomorphic disk models maps the two lowest vectors to the lowest vector of weight two, with nonzero value at the center. Thus the local trilinear at three satisfies
\[
           \ell(v,I_3 u,I_3 w)=\ell(v,u,w).                            \tag{2}
\]

## Relative Fricke factors on the two actual vectors

At three \(B\) and \(T\) are reciprocal unramified determinant twists of \(B^\circ=\operatorname{Ind}(1,\epsilon_3)\) and \(T^\circ=\operatorname{AI}(\eta_3)\). Indeed, writing \(c=C_3(\delta)\), the two twist values at 3 are \(c^{-1}\) and \(c^{-2}=c\), since \(c^3=1\). Strip these twists together in the trilinear. Both resulting representations are self-dual with central character \(\epsilon_3\). Write \(u,w\) for their normalized newvectors, \(\gamma=\operatorname{diag}(1/3,1)\), and \(w_{3^a}=\left(\begin{smallmatrix}0&1\\-3^a&0\end{smallmatrix}\right)\). With a common additive character of conductor zero on the two factors, the Whittaker newvector identity gives
\[
       w_3u=e_B I_3u,\qquad w_{27}w=e_T I_3w,\qquad
       e_T/e_B=\eta_3(\delta),\qquad e_B^2=-1.                       \tag{3}
\]
For the first two identities see S. Zhang, [*Gross–Zagier formula for GL(2)*, (2.3.4)–(2.3.5)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9131-gl2-ajm.pdf#page=15). The factors are the central local epsilon factors. In their quotient the induction constant from \(K_3/\mathbf Q_3\) cancels. The remaining factor is the epsilon factor of \(\eta_3\) relative to that of the trivial character, with additive character composed with the trace. This is exactly \(\eta_3(\delta)\) by [Fröhlich–Queyrut, Theorem 3](https://doi.org/10.1007/BF01404061). For the square, \(w_3^2=-3I\), \(\epsilon_3(3)=1\) since \(3=N(\delta)\), and \(\epsilon_3(-1)=-1\).

In the spectator test \(-B+3B^{9\mid}\), the second term is \(3\bar C(3)B(9z)\). With the unitary weight-one action its coefficient before stripping is \(\bar C(3)\gamma^2\). The reciprocal twists contribute \((c^{-1})^{-2}\) on \(\gamma^2\), canceling \(\bar C(3)=c^{-2}\). Thus the vector after stripping is precisely \((\gamma^2-1)u\). This normalization also follows from the [Kirillov computation of the old three-mask](../notes/2026-12-14-each-of-the-four-single-input-derivatives-with-the-other-artin-form-fixed-gives-half-the-original-inert-fermat-regulator.md).

Let \(v\) be the original \(f_0\) newvector. It has \(w_{27}v=-v\), as follows from its positive global root number and its weight two. Since \(w_{27}=9\gamma^2w_3\), the scalar \(9I\) has trivial central action on \(B^\circ\). The operator \(I_3\) commutes with \(\gamma^2\). Simultaneously translate the three entries in \(\ell(v,u,w)\) by \(w_{27}\). Equations (2) and (3) give
\[
 \ell(v,u,w)=-e_Be_T\ell(v,\gamma^2u,w)
            =\eta_3(\delta)\ell(v,\gamma^2u,w).
\]
Subtracting the unshifted term proves (1) for the spectator mask.

There is still a third term \(3F^{9\mid}B\) in the physical mask. Its horocycle integral vanishes on the stated isotype at every height. The \(3\)-part of the level is exactly the conductor of \(T_3\), so it supplies a single new line. Its standard local Euler factor is one, and its Fourier coefficients at all indices divisible by three vanish. This remains true for arbitrary old vectors at the other primes. The distinguished \(F^{9\mid}\) is supported on multiples of nine. Integrating round the full horizontal period matches equal indices and gives zero. This completes the proof for the full Gram term. It retains every \(q\)-chart and every fixed prime-to-three marked dilation, without requiring cancellations between distinct scales.

## The rank-zero cubic tests and the opposite local sign

For an inert prime \(l\equiv2,5\bmod9\) noncubic modulo both \(19,37\), let \(\kappa_l\) cut out \(K(\sqrt[3]l)\). Its conductor at three is \((\delta)^2\), for instance by the conductor-discriminant formula and \(\operatorname{disc}(\mathbf Q(\sqrt[3]l))=-27l^2\). The four Hecke central factors of \(\overline{f_0}\times B\times T\) with \(\eta=\kappa_l\) are those of \(F_{q^a l^b}\) with \(a,b=1,2\). Indeed, writing \(\kappa_q=C/C^c\), the characters from \(B\) times the rational twist \(\phi^{-1}\circ N\) are \(\bar C(CC^c)^{-1}=\kappa_q\) and its conjugate. Tensoring with \(\kappa_l^{\pm1}\) gives all four twists. These centers are simultaneously nonzero for all sufficiently large such \(l\) by the [eight cubic twists theorem](../notes/2026-12-14-eight-cubic-twist-selmer-groups-vanish-at-the-varying-inert-prime-and-the-same-physical-fermat-angle-has-a-unit-constant.md). Yet \(\kappa_{l,3}(\delta)=1\), so the actual critical contribution of this dihedral test vanishes whenever its level occurs.

The opposite local sign is realized by \(\eta=\kappa_l(\chi_d\circ N)\) with \(d\) a fundamental discriminant prime to \(3ql\) and \(\chi_d(3)=-1\). The added character is trivial on rational ideles embedded in \(K\), and changes \(\eta_3(\delta)\) by \(\chi_d(N\delta)=-1\). Thus this local mask multiplies the undilated term by \(-2\). A lower bound for the full critical Gram would still require the corresponding undilated global projection, the remaining old tests and their signed constituent sum. The calculation removes a family from the actual discrete height term. It gives no height bound for the other discrete constituents or for the full usual primary.
