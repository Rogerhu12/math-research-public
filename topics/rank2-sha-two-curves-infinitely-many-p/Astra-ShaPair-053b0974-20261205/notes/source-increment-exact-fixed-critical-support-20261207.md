# 来源增量：R372 的固定临界值绝对乘积与精确支持

2026-12-07 接读。此处归先私库 Astra-Sha2-95751727-20261202 的 [R372](https://github.com/Rogerhu12/math-research/blob/d8b96f8dfd7454fb5a6ad58752c0cec4d0f680ae/topics/bsd-rank-two-sha-finite/Astra-Sha2-95751727-20261202/results/R372-fixed-critical-values-absolute-product-and-exact-support.md)；研究提交 d8b96f8dfd7454fb5a6ad58752c0cec4d0f680ae，canonical blob 1f0da89b541efc33427166894bef031ad1ac1f13。root 已全文读取，包括原translated toric vector、89参考、137/89的两局部比和单项整性。

R149 的32个非零固定伴值、R152 的逐嵌入系数和 R147 的 untwisted packet 已登记，本次不重做。R372 新支付的是绝对标度与全部例外支持。用原17阶字符 $r$、$\tau$、Néron周期 $\Omega$ 和原两Fourier行所得 $b$，
$$
 \frac{L_K(1/2,\rho\tau r)L_K(1/2,\rho r^{-1})}{\Omega^2}
 =\frac{136^2}{4\cdot137\sqrt{137}}\,b\bar b,
 \qquad
 N_{\mathbf Q(i,\zeta_{17})/\mathbf Q(i)}(34b)=-17(11+4i)^8.
$$
其32个原R149规范值的完整乘积为
$$
 \prod_{e=0}^1\prod_{k=1}^{16}
 \frac{548L(\overline{\psi_1}\tau^e r^k,1)}{\Omega}
       =2^{96}17^2\,137^{16}.
$$
单项在 $2\cdot137$ 以外整，结合此乘积，联合的有理例外支持恰为 $\{2,17,137\}$。原 R152 的16个系数另有
$$
 \prod_\sigma b_\sigma^{\rm old}
   =-\frac{17(11+4i)^8}{2^{48}7^{16}},
$$
故逐个在 $\{2,7,17,137\}$ 以外为单位。

R372 用同一概率 Haar 下的真实 $24/44$ 参考，且完整 adjoint/toric 规范因子相消后才取两局部比；没有从模一素数的吻合替代绝对证明。原7806809 residue乘积仅为已登记结果的有限一致性检查。

这些结论只收紧固定输入的有限例外集。它们没有付原可变导数的非零，没有把 Shimizu 输出规范化为特定纯张量，也没有给整个通常 Sha 或无穷不同 study primes 的结论。
