# R2114 应用补充：一个立方原根与首层的实际立方相位质量

2026-12-07 UTC，Astra-serre-272e3495-20261206。root 全文独立核定；这是 [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的应用补充。

## 原层、真实相位与所付阈值

始终取同一原 \(u=x^{p^h},v=y^{p^h}\)，不更换原曲线。设其中一根是正整数立方。在实际第 \(j\) 层，把该根的 \(p^{j-1}\) 次幂记为 \(W=w^3\)，另一根的同次幂记为 \(V\)，\(H=\max(V,W)\)。原残余 Tate 条件给 \(W/V\equiv e\pmod p\)；唯一不带 \(p\) 因子的本原一号为 \(H_{-e}(W,V)\)。

若这一号是立方 \(a^3\)，则 \(g=a/w^{p-1}\) 是同一个正有理数。本文的 \(B\) 只计实际 \(V\) 的素因子中 \(g\not\equiv1\bmod\ell\) 的完整素幂。因此 \(B\) 不大于 \(V\) 的全部 split \(M\) 素幂部分，而且可能更小；不能任意选一个立方根或另一个 Chebotarev 素来代替这些真实相位。

正文证明
\[
 H\le(20B)^{(p+1)/2}
\]
以及在有效绝对的 \(\log H>C_\varepsilon p\) 门以上
\[
 H^{2/3-\varepsilon}<B<H^{2/3+\varepsilon}.
\]
这里的首层常数把一般对角的 \(O_\varepsilon(p\log p)\) 降为 \(O_\varepsilon(p)\)，理由是该实际轴有立方坐标，整性指数条件无需删除两个非平字符，且系数没有 \(p\) 分母。全文同时处理辅助式恰为零的情形和 \(W=1\) 的端点。

由此，另一根只含惰素或为 \(1\) 时，第一层在 \(H>20^{(p+1)/2}\) 范围内必有指定本原活动素；所有实际 \(j\ge2\) 都必有这个素。后一结论只使用原极点 \(q\ge2p-1\) 和根的真实幂深，不假定模 \(p^h\) 的表示同余。不同层的见证按准确阶互异。两根皆为立方时，可以交换两个实际轴各自使用其 \(B\)。

**剩余门。** 一般原根不一定为立方。即使有一个立方根，小高度以及两侧有足够真实非平 split 质量的输入仍未排除。其他原高度上界不能替代本条所需的下界；全部异常素的绝对界仍未得到。

## 完整证明

Keep the negative-square pole setting over \(M=\mathbf Q(\sqrt{-3})\). Let \(p>37\) be an actual exceptional prime, \(p\equiv2\bmod3\), and write the original two positive coprime endpoints as \(u=x^{p^h}\), \(v=y^{p^h}\). The roots are prime to \(6p\), \(x\ne y\), and the original Tate condition gives \(x/y\equiv e\bmod p\) for \(e\in\{1,-1\}\). Only this first residual congruence is needed, independently of how much common power has been extracted. Suppose one of \(x,y\) is a cube; the other may have arbitrary support and exponents. At a designated true level \(1\le j\le h\) put \(m=p^{j-1}\); write \(W,V\) for the \(m\)-th powers of the cube endpoint and of the other endpoint, respectively, so \(W=w^3\) for an ordinary positive integer \(w\). Let \(H=\max(V,W)\).

There is a specific original factor with no \(p\) to remove,
\[
 H_\delta(W,V)=\sum_{i=0}^{p-1} W^{p-1-i}(\delta V)^i,\qquad \delta=-e.
\]
Interchanging the two endpoints preserves this polynomial, since \(p-1\) is even. If this integer has a prime of valuation not divisible by three, this is a true active prime of the designated sign at the original level. Its multiplicative order for \(x/y\) is \(p^j\) or \(2p^j\) according to the sign, and it is outside \(6pxy\). Additional factors in \(u^2-v^2\) preserve its valuation by lifting the exponent.

Assume instead that \(H_\delta(W,V)=a^3\). At any prime \(\ell\mid V\) the rational number \(g=a/w^{p-1}\) is an \(\ell\)-adic unit with \(g^3\equiv1\bmod\ell\). Define the integer
\[
 B=\prod_{\ell\mid V,\ g\not\equiv1\bmod\ell}\ell^{v_\ell(V)} .
\]
Only primes \(\ell\equiv1\bmod3\) occur. The following two conclusions use these actual residues of \(a\):
\[
 H\le (20B)^{(p+1)/2},                                                    \tag{1}
\]
and for every \(\epsilon>0\) there is an effective absolute \(C_\epsilon\) such that
\[
 \log H>C_\epsilon p\quad\Longrightarrow\quad
          H^{2/3-\epsilon}<B<H^{2/3+\epsilon}.                              \tag{2}
\]
In particular at the first level either \(H\le20^{(p+1)/2}\) or the specified sign must have a true active prime if the other endpoint has only inert prime divisors (including the endpoint 1). At every level \(j\ge2\) it must have a true active prime under that same inert condition, since a nontrivial original pole is at least \(2p-1\), giving \(H\ge(2p-1)^p\). When both endpoints are cubes (1) and (2) apply separately at either axis, with their respective residue products. An active divisor of the full same-sign contact could lie in the bottom factor or in an earlier layer. The conclusions here specify the primitive factor at the displayed level even when such other active divisors exist.

## The explicit estimate including possible rational zeros

Put \(d=p-1=3k+1\) and \(D(z)=\sum_{i=0}^{d}(\delta z)^i\). All its zeros are distinct points of the unit circle. Let \(f=D^{1/3}\) take value one at zero, \(A\) its Taylor polynomial through degree \(k\), \(c_i=[z^i]f\), and \(C=3^{k+v_3(k!)}<6^k\). Then \(CA\) is integral. This follows by expanding the rational power of \(1+(D-1)\): the denominators at 3 of its first \(k\) terms divide \(C\), and the binomial coefficients are integral at all primes different from 3. On the circle of radius \(3/4\), \(|f|\le4^{1/3}<3\), hence \(|c_i|\le3(4/3)^i\) and the coefficient sum of \(A\) is at most \(12(4/3)^k\).

The integer
\[
 Z=C W^{k+1/3}\bigl(g-A(V/W)\bigr)
\]
uses \(W^{k+1/3}=w^{p-1}\). For \(\ell\mid V\) with \(g\equiv1\bmod\ell\), the rational \(g\) is precisely the integral binomial branch at \(V/W\), by Hensel's lemma at the simple root one. The Taylor cancellation yields
\[
 (V/B)^{k+1}\mid Z .
\]
The morphism of coefficients here uses a single rational integer \(a\) at every finite place.

If \(V\le W/2\), summing the Taylor tail gives
\[
 |Z|\le C\,9(4/3)^{k+1} V^{k+1}H^{-2/3}.
\]
Otherwise \(H\le2V\); the elementary real bound
\[
 |Z|\le6^k(p^{1/3}+12(4/3)^k)H^{k+1/3}
\]
gives \(|Z|\le20^{k+1}V^{k+1}H^{-2/3}\). The same numerical bound covers the preceding Taylor estimate for all \(k\ge13\). Divisibility proves (1) whenever \(Z\ne0\).

If \(Z=0\), the rational \(V/W\) is a root of \(C^3(D-A^3)\). This has degree \(d=3k+1\) with leading coefficient exactly \(C^3\). Since \(W\) is prime to 3, the rational-root theorem forces \(W=1\). In this case \(D(V)\ge V^d/2\) by the geometric-sum formula (for the alternating sign use \((V^p+1)/(V+1)\)). Hence \(V^{1/3}\le 2^{1/3}12(4/3)^k\). Cubing gives \(H\le3456(64/27)^k<20^{3(k+1)/2}\), as required in (1).

## Heights of the nontrivial residues at the first exceptional prime

Use the simultaneous Padé construction of the [diagonal and axis argument](R2114-runge-estimates-and-all-original-cubic-residue-labels.md) with the three monomials \(f^a\), \(a=0,1,2\). The congruence ordinarily imposed on their degrees can be omitted *on this actual axis*, since \(W=w^3\). Precisely, for integer \(L\) allow polynomials \(A_a\) of degrees \(\le L-\lceil ad/3\rceil\); each \(W^L A_a(V/W)g^a\) is an integer if the \(A_a\) are integral. Independence of \(1,f,f^2\) over \(\overline{\mathbf Q}(z)\) follows by valuation at any simple zero of \(D\).

Here are explicit choices bounding all constants. Set \(r=\min(1/10,\epsilon/8)\), \(L=\lceil4p/r\rceil\), \(M=3(L+1)-\lceil d/3\rceil-\lceil2d/3\rceil\), \(\nu=M-\lceil rL\rceil\). Choose a nonzero integral system \(A_a\) cancelling \([z^0],\ldots,[z^{\nu-1}]\) of \(\sum A_a f^a\). The cleared Taylor entries are bounded by \(A_*=8\cdot48^\nu\), using the circle \(|z|=1/8\) and denominator \(3^{\nu+v_3(\nu!)}<6^\nu\). Pigeonhole gives a nonzero solution of coefficient height at most
\[
 H_A=2+\big\lceil(2M A_*+1)^{\,\nu/(M-\nu)}\big\rceil ,
 \qquad \log H_A=O_\epsilon(p).
\]
Form \(Z_j=W^L\sum A_a(V/W)\zeta_3^{ja}g^a\), \(j=0,1,2\). If any vanish the product of the three functions is a nonzero polynomial in \(\mathbf Z[z]\) by the cubic Galois action, integrality, and independence. Its coefficients have absolute value at most \([3(L+1)H_A p^{2/3}]^3\) by the unit circle bound. Remove its initial power of \(z\). Its first and last coefficients bound both \(V\) and \(W\) by the rational-root theorem, proving \(\log H=O_\epsilon(p)\) in this case.

Otherwise use \(|Z_j|\le C_1H^L\) and \(|Z_0|\le C_2 H^{L-\nu}V^\nu\) with computable constants of logarithm \(O_\epsilon(p)\). For instance \(C_1=3(L+1)H_A p^{2/3}\); when \(V/W\le1/16\), use the Cauchy radius \(1/8\), coefficient bound \(2\cdot 3(L+1)H_A\) there, and a geometric tail. When \(V/W>1/16\) use \(C_2\ge16^\nu C_1\). At the actual primes of trivial residue \((V/B)^\nu\le |Z_0|\). At each prime in \(B\), one of the two Eisenstein places realizes the binomial branch in \(Z_1\), so \(B^\nu\le |Z_1\overline{Z_1}|\). This gives
\[
 C_2^{-1/\nu}H^{\,1-L/\nu}\le B\le C_1^{2/\nu}H^{\,2L/\nu}.
\]
The exponent margins inside the requested tolerance follow from \(L\ge4p/r\) and the definition of \(\nu\). In this nonzero case the logarithmic errors before absorption are bounded solely in terms of \(\epsilon\). Together with the rational-zero case this proves (2).

The loss in the first-level threshold here is \(O_\epsilon(p)\) in the logarithmic height of the roots. A distinct estimate with an \(O(p\log p)\) upper bound can have overlapping range; neither upper bound alone supplies a lower bound on the height of a general exceptional input.



## 根复核

完整源 notes/2026-12-08-a-cube-in-one-original-pole-root-and-the-unnormalized-primitive-factor.md，提交1ad5ed0d3478d4be0abf384e11e13c2a0471dbb0，blob1a05bcd39e3d76eefd5762088c92b3c54d0c4aaa，7,498字符 / 7,499字节。root全文读并独核Hensel同一分支、完整素幂整除、常数20、可能有理零与单位端点，以及保留三个字符后的整数盒、范数系数高度和两个实际相位边界。辅助多项式的有理零以首末非零系数处理，未删去这个分支。正文不依赖额外类群、秩或有限Sha假设。
