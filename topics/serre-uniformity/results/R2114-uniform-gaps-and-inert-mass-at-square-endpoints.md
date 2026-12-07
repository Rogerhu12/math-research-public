# R2114 应用补充：统一缺层界与原平方根的惰质量门

2026-12-07 UTC，Astra-serre-272e3495-20261206。root 全文独立核定；这是 [R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的应用补充。

## 同一原输入上的结论

第一部分在同一原 \(p\)-幂塔内，把 [Runge 与实际立方相位](R2114-runge-estimates-and-all-original-cubic-residue-labels.md) 的全部构造常数量化，然后在所选层的最小公幂处重标坐标。若两根中至少一个只含有界数目的 split \(M=\mathbf Q(\sqrt{-3})\) 素，缺失的本原活动层数相对于 \(2h\) 的比例随深度一致趋零。这里缺失的判据是真原本原商为立方，所计活动素按 \(a/b\) 的准确阶严格互异。

第二部分独立处理同一原曲线实际有共同平方根的情形。在任一个原根只含惰素（也包括该根为 \(1\)）时，首 \(p\) 层以后的每层都含活动素，另一根没有支撑限制。不需类数假设，也没有在单个原素上假定模 \(p^h\) 的同余。对混合支撑，保留的是正文式 (2) 的完整 split 素幂质量，不能把它换为素根基。

以下证明特别包含可能为零的辅助式。平方端点处，三次首项的两个互素整数因子给出有理根的分母障碍；下界只用真实 Tate 同余推出的 \(q\ge2p-1\)。在 \(t\ge2\) 时，\(q^p\) 已超过首项因子上界，不需要且不声称 \(q\ge2p^h-1\)。\(t=1\) 的大小前提照原式保留。

**未排范围。** 统一缺层界是支撑的必要增长，不排全部层均活动的原曲线。混合 split 质量可以很大，首 \(p\) 层在阈值内也未被第二部分排除。所有这些输入以及绝对异常素界仍在 open/GAPS 中。

## 完整证明

Let \(p>37\) be an original exceptional prime, \(p\equiv2\bmod3\), in the negative-square-pole family with distinct positive coprime endpoints \(u,v\) prime to \(6p\) and \(S=u^2-v^2\). Write \(P=p^h\) when the endpoints are genuine \(P\)-th powers. Each pole \(q\mid uv\) satisfies \(q\equiv\chi_{-3}(q)\bmod p\). Thus \(q\ge2p-1\), since \(q,p\) are odd. Everything below uses only this residual congruence.

For \(u=a^P,v=b^P\) and \(1\le t\le h\) the two normalized integers are
\[
 B_{t,\sigma}=p^{-e_{t,\sigma}}\Phi_p(a^{p^{t-1}},\sigma b^{p^{t-1}}),
 \qquad e_{t,\sigma}=v_p\Phi_p(a^{p^{t-1}},\sigma b^{p^{t-1}})\in\{0,1\}.
\]
Here \(\Phi_p(X,Y)=\sum_{j=0}^{p-1}X^{p-1-j}Y^j\). Call a pair \((t,\sigma)\) inactive if this positive integer is a cube. Each remaining pair gives a different actual prime \(q\nmid 6pab\) with \(3\nmid v_q(S)\). Indeed the order of \(a/b\bmod q\) is \(p^t\) or \(2p^t\), respectively. Once its exact order has been reached, adjoining the remaining factors of \(2P\) leaves its valuation unchanged.

Write \(\omega_1(c)=\#\{q\mid c:q\equiv1\bmod3\}\), and \(B(c)=\prod_{q\mid c,\ q\equiv1(3)}q^{v_q(c)}\), with empty product one. Put \(H_0=\max(a,b)\).

1. For arbitrary endpoints, set \(v_1=\min(\omega_1(a),\omega_1(b))\). The number of inactive pairs in the entire original tower is
\[
             O\big(\log(2+v_1)\log(2+h)\big) .                 \tag{1}
\]
The implied constant is effective and absolute, in particular independent of \(p,h,a,b\). A proof with a numerical gap bound appears below. This provides \(2h-O(\log(2+v_1)\log(2+h))\) different active primes. For \(v_1\) bounded, the proportion of the two sets of levels accounted for tends uniformly to one with depth.

2. For the separate case \(u=a^{2P},v=b^{2P}\), let \(H_0=\max(a,b)\) now use these actual square roots. At every level \(2\le t\le h\), simultaneous inactivity of the two factors for \(a^2,b^2\) implies
\[
 H_0 \ \le\ 20^{(p-1)/p^{t-1}}\,\min\big(B(a),B(b)\big)^p .     \tag{2}
\]
In particular if either root has only primes \(2\bmod3\) or equals one, at least one of the two factors at **each** such level has a true active prime. This holds starting at \(t=2\) for every \(p>37\). At \(t=1\) the same necessary inequality holds whenever \(H_0>650^{p-1}\). Thus a root having only inert poles also gives a first-level active prime throughout that explicit range. These conclusions allow arbitrary pole support at the opposite root.

## An explicit gap for arbitrary endpoints

Use the axis Runge construction of [the simultaneous divisibility and residue-label argument](R2114-runge-estimates-and-all-original-cubic-residue-labels.md). We give the constants needed to rescale between two levels. Put
\[
 k=2+\lceil\log_3(4v_1+2)\rceil.
\]
Choose any \(k\) inactive pairs, with smallest level \(t\) and largest \(T\). Set \(d=p^{T-t+1}\), \(m=p^{t-1}\), and take \(V=a^m,W=b^m\), interchanging \(a,b\) so \(\omega_1(V)=v_1\). The polynomials of these pairs, now in the variable \(z=V/W\), are
\[
 D_i(z)=\sum_{j=0}^{p-1}(\sigma_i z^{p^{t_i-t}})^j,\qquad
 d_i=(p-1)p^{t_i-t}<d.
\]
They are monic, integral, have constant one and have disjoint sets of simple zeros. Denote by \(J\) the kernel in \(\mathbf F_3^k\) of the two rows \((d_i)\) and \((e_i)\). For \(c\in J\), use representatives \(0\le c_i\le 2\), \(k_c=\sum c_i d_i/3\), and \(f_c=\prod_i D_i^{c_i/3}\), on its branch equal to one at zero. Write \(b_0=|J|\), so
\[
       4v_1+2\le b_0\le 27(4v_1+2).
\]
Distinct \(f_c\) are linearly independent over \(\overline{\mathbf Q}(z)\). The valuation at a single zero of each \(D_i\) proves independence of the \(D_i\) modulo cubes in that function field, and the \(f_c\) have different characters. At \(z=V/W>0\) use the positive roots. The hypothesis of inactivity gives
\[
 W^{k_c} f_c(V/W)=p^{(\sum c_i e_i)/3}\prod_i B_i^{c_i/3}\in\mathbf Z .
\]

Set \(L=8kd,\ \nu=\lfloor 3b_0L/4\rfloor\). There are \(M=\sum_c(L-k_c+1)\ge11b_0L/12\) coefficient variables for integer polynomials \(A_c\) of degrees \(\le L-k_c\). Impose the first \(\nu\) Taylor coefficients of \(\sum A_cf_c\) to vanish. The matrix becomes integral after multiplication by \(3^{\nu+v_3(\nu!)}<6^\nu\). Indeed generalized binomial coefficients of exponents \(c_i/3\) are integral away from 3, and the 3-part of the denominators of products of total binomial order at most \(\nu\) divides the displayed integer. On \(|z|\le1/8\), each \(|D_i-1|\le1/7\). Cauchy's estimate bounds the cleared entries by \(2^k48^\nu\). A nonzero solution exists with coefficient sizes at most \(\exp(100 b_0 L)\). For example put \(A=2^k48^\nu\), and take the difference of two inputs of the same output in an integer box of side \(2+\lceil(2MA+1)^{\nu/(M-\nu)}\rceil\). The output count follows by bounding each integral linear form on the box. Here \(\nu/(M-\nu)\le 9/2\), \(M\le b_0(L+1)\), and \(k\le L\). This pays for all coefficients with a bound linear in \(d\) in the logarithm.

For each \(\chi\in\operatorname{Hom}(J,\mu_3)\) form
\[
 Z_\chi=W^L \sum_c A_c(V/W)\chi(c) f_c(V/W)\in\mathbf Z[\zeta_3].
\]
Put \(H=\max(V,W)=H_0^m\) and \(C=\exp(200b_0L)\). Then \(|Z_\chi|\le C H^L\), since \(W^{d_i}|D_i(V/W)|\le pH^{d_i}\). Also
\[
                   |Z_1|\le C H^{L-\nu}V^\nu .                \tag{3}
\]
For \(V/W\le1/16\), use the exact \(\nu\) cancellations and Cauchy's estimate on radius \(1/8\); the real values there are the prescribed positive branches. For \(V/W>1/16\) one has \(H\le16 V\); the elementary bound above before enlarging the constant is \(b_0(L+1)e^{100b_0 L}p^{2k/3}H^L\), which absorbs \(16^\nu\) into \(C\).

If some \(Z_\chi=0\), the product of the \(b_0\) conjugate functions \(\sum_c A_c\chi(c)f_c\) is a nonzero polynomial in \(\mathbf Z[z]\). Nonvanishing follows from the distinct characters. The product is invariant under the geometric Kummer group and under conjugation of the ordinary coefficients, and is integral over \(\mathbf Z[z]\). On \(|z|=1\), all branch values are bounded by \(p^{2k/3}\), so each coefficient of the product has absolute value \(\le C^{b_0}\). Remove its largest power of \(z\). The rational-root theorem bounds both the coprime numerator \(V\) and the denominator \(W\) by \(C^{b_0}\), via the nonzero constant and leading coefficients respectively.

Otherwise assign each prime \(\ell\mid V\) its character obtained from the ratios of the actual rational \(f_c(V/W)\) to the local binomial branch equal to one at zero. The ratios multiply in \(c\), because reducing the exponents modulo three introduces the same rational factor on each side. An inert \(\ell\) gives the trivial character by uniqueness of the cube root in \(\mathbf Q_\ell\). A split \(\ell\) gives an inverse pair. At the place realizing the Taylor branch the corresponding \(Z_\chi\) has valuation at least \(\nu v_\ell(V)\), by integrality of the Taylor series at \(\ell\ne3\). Neither 3 nor \(p\) divides \(V\). If \(V_0\) is the product of the full prime powers of trivial label then \(V_0^\nu\le |Z_1|\). For each nontrivial pair the corresponding product \(V_\chi\) satisfies \(V_\chi^\nu\le |Z_\chi|^2\), using its integral Eisenstein norm. At most \(v_1\) pairs occur. Multiplying these inequalities and cancelling \(V^\nu\) with (3) gives \(H^{\nu-(2v_1+1)L}\le C^{2v_1+1}\). Here the exponent is positive. Both cases imply the single explicit gap
\[
                  p^{t-1}\log H_0\le 1600 b_0^2 k\,p^{T-t+1}. \tag{4}
\]
For example, set \(b_* =27(4v_1+2)\) and \(c=2+\lceil\log_p(1600 b_*^2 k)\rceil\). Since \(H_0\ge2p-1\), (4) gives \(T\ge2t-c\). Above level \(c\), ordering missing pairs with repetitions of the level allowed gives \(t_{j+k-1}-c\ge2(t_j-c)\). The first \(c\) levels have at most \(2c\) missing pairs. The remaining pairs have at most \((k-1)(1+\lfloor\log_2 h\rfloor)\) entries, by applying the doubling bound down each of the \(k-1\) arithmetic progressions in the indices. This proves (1).

## A single level for two square endpoints

Put \(n=p-1,\ m=p^{t-1},\ V=a^m,\ W=b^m,\ H=\max(V,W)\). The three exact orders for the roots \(a,b\) are \(p^t,2p^t,4p^t\). Indeed \(\Phi_p(X^2,Y^2)=\Phi_p(X,Y)\Phi_p(X,-Y)\), while \(\Phi_p(X^2,-Y^2)\) has only roots of the third order after this substitution. The two factors on the right in the first identity are relatively prime away from \(2p\). Both are odd. Exactly one has \(p\)-valuation one, by the original pole congruence and lifting the exponent. Thus simultaneous inactivity for the two signs at \(a^2,b^2\) forces both unnormalized integral values
\[
 W^n D_1(V/W),\qquad W^{2n}D_2(V/W),\quad
 D_1(z)=\Phi_p(1,\sigma z),\quad D_2(z)=\Phi_p(1,-z^2)
\]
to be cubes. Here \(\sigma\) is the sign carrying no \(p\)-factor. These two polynomials have disjoint simple zeros. Let \(f=(D_1D_2)^{1/3}\) with \(f(0)=1\), and let \(A\) be its Taylor polynomial to the fixed degree \(n\). Then \(W^nf(V/W)\) evaluated with the positive real root is a rational integer. This same rational value is the binomial branch at every inert \(\ell\mid V\), since \(\mathbf Q_\ell\) has no nontrivial cube root of unity. No choice of a complex root is made separately at a finite place.

Put \(\Delta=3^{n+v_3(n!)}<6^n\) and \(E=\Delta[z^n]A\in\mathbf Z\). The binomial denominator bound proves \(\Delta A\) integral. Moreover \(3\nmid E\): the coefficient of \(z\) in \(D_1D_2-1\) is \(\pm1\). The term of binomial order \(n\) contributes \(\binom{1/3}{n}(\pm1)^n\), of precise valuation \(-n-v_3(n!)\), and every smaller binomial order has strictly greater valuation.

The integer \(Z=\Delta W^n(f(V/W)-A(V/W))\) is divisible by \(I(V)^{n+1}\), where \(I(V)=V/B(V)\) is the full inert part. All zeros of \(D_1D_2\) are on the unit circle, so \(f\) is analytic on the disk \(|z|<1\); on radius \(3/4\) the geometric sums give \(|f|\le4^{2/3}<3\). Thus each \(|[z^j]f|\le3(4/3)^j\) and the coefficient sum of \(A\) is at most \(12(4/3)^n\). If \(V\le W/2\), summing the geometric Taylor tail gives
\[
             |Z|\le 6^n\,9(4/3)^{n+1}\, V^{n+1}/H.
\]
Otherwise use \(H\le2V\) and the direct estimate \(|Z|\le6^n(p^{2/3}+12(4/3)^n)H^n\). Since \(n\ge40\), in both cases
\[
                       |Z|\le20^n V^{n+1}/H.                  \tag{5}
\]

If \(Z=0\), the nonzero integer polynomial \(\Delta^3(D_1D_2-A^3)\) vanishes at \(V/W\). Its coefficients are all bounded by \(6^{3n}(p^2+1728(4/3)^{3n})<650^n\). After removing its power of \(z\), the constant and leading coefficients bound the numerator \(V\) and denominator \(W\); in particular \(H\le650^n\). There is a sharper denominator obstruction: the leading coefficient is
\[
      \Delta^3-E^3=(\Delta-E)(\Delta^2+\Delta E+E^2)\ne0 .
\]
The two factors are coprime away from 3 and each has absolute value \(\le13\cdot64^n\), using \(|E|\le3\Delta(4/3)^n\). If \(t\ge2\) and \(W>1\), any \(q\mid W\) contributes at least \(q^p\) to one of these factors by the rational-root theorem. This is impossible because \((2p-1)^p>13\cdot64^{p-1}\) for \(p\ge41\). If one endpoint is one, put it in the \(V\) position so that \(W>1\). This orientation already gives the minimum \(B\) in (2).

Thus when \(t\ge2\), or when \(t=1\) and \(H_0>650^n\), (5) gives \(H\le20^n B(V)^{n+1}\). Interchange the endpoints when both exceed one to obtain (2). A pure inert endpoint makes its right side at most \(20^{(p-1)/p}<20\) for \(t\ge2\), whereas \(H_0\ge2p-1\). At the first level the additional condition \(H_0>650^n\) likewise suffices. For mixed support (2) retains the full powers at the split poles. The argument gives no unconditional contradiction at the first level when both its explicit numerical comparisons hold.


## 根复核记录

完整源 notes/2026-12-08-uniform-gaps-between-inactive-primitive-layers-of-the-original-pole-pair.md，提交491c191ad5305cd2406e80cb2d2670eacfcdebb8，blob2df91d2e34b0525a9eb5a2a4bfbe35a52d76a2c9，共11,753字符。root逐式重算了变量数与零方程之差、整数盒系数界、全字符范数及可能有理零、实际相位个数的乘积界和缺层的倍增计数。平方端点部分另核 \(p\) 因子恰在一号、\(\Delta\) 与 \(E\) 的三进估值、两个首项因子互素、常数 \(13\cdot64^{p-1}\)、\(20^{p-1}\)、\(650^{p-1}\) 以及单位端点的方向选择。全证明在本页，不依赖扫原素数或实验拟合。
