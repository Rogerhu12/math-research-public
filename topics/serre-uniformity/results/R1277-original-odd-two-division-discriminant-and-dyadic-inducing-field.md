# R1277：奇二挠判别式强制的实际商域及虚类数一、三的自动纠缠

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 为原非 CM、$p>37$、$p\equiv1\bmod3$ 的非分裂正规化子异常曲线。写 $k_2=\mathbf Q(\sqrt{\Delta_E})$ 为有符号二挠判别式域，$k_N$ 为模 $p$ 正规化子商域。若 $k_2$ 的基本判别式 $d_2$ 是奇数，则
$$
 k_N=\mathbf Q(\sqrt{-m}),\qquad
 m>0\text{ 奇、平方自由},\quad m\mid |d_2|,\quad 3\nmid m.       \tag{DF.1}
$$
特别地，若 $d_2=-q$ 是负的奇素基本判别式，则 $k_N=k_2$ 或 $k_N=\mathbf Q(i)$。若 $k_2$ 是虚二次、且 $h(k_2)=1$ 或 $3$，则对任意 $j(E)$ 均必有
$$
                              k_N=k_2 .                           \tag{DF.2}
$$
故 R1276 的整 $j$ 排除在这两种类数下不再要求事先指定纠缠。这里所有类数都是 $k_2$ 的普通理想类数，不以 $k_N$ 的类数作为输入。

## 1. 所有奇处及二处的惯性群

由 R5，$k_N$ 虚二次且 $p$ 在该域中惰性。由 R15，$q=3$ 不能在 $k_N$ 中分歧，因为 $(-p/3)=-1$。对任一奇 $q\ne p$、$q\nmid d_2$，R1271 说明实际 $E[2]$ 在 $q$ 不分歧。若 $E$ 潜在乘法，R2 给模 $p$ 惯性为标量。若潜在好，由 R1272 §1 的奇处论证，$3\nmid |J|$，完整有限惯性 $J$ 为阶 $1,2,4$ 的循环群；阶四时生成元在 $T_2(E)$ 上平方为 $-1$，所以其模二作用是非平凡换位，违反 $E[2]$ 不分歧。阶一、二的惯性仅给标量。因此 $k_N$ 的奇分歧素数均整除 $d_2$；没有假设 $p\nmid d_2$。

在二处 $E$ 潜在好，因为若 $2$ 是 $j$ 分母素数，则 R1115 的 $2\equiv\pm1\bmod p$ 不可能。按 Serre–Tate 的有限好约化惯性分类，$J$ 循环或为 $Q_8,\mathrm{SL}_2(\mathbf F_3)$；循环阶只可能为 $1,2,3,4,6$。$J$ 在 $E[p]$ 上忠实且落在 $N\cap\mathrm{SL}_2$，后群阶 $2(p+1)$ 与三互素，所以只余 $1,2,C_4,Q_8$。由 $d_2$ 奇，$v_2(\Delta_E^{\min})$ 偶。Freitas–Kraus Proposition 6、Table 5 的 C4 行给 $e=4$ 时赋值九或十五，排除 $C_4$。若 $J$ 阶至多二，则 $k_N$ 在二不分歧。若 $J=Q_8$，其非循环性使正规化子商在二必分歧，且 $8\mid2(p+1)$，故 $p\equiv3\bmod4$，即本题的 $p\equiv7\bmod12$。见 [Freitas–Kraus，Proposition 6、Table 5](https://arxiv.org/pdf/1607.01218#page=31)。

## 2. 将真正的二次诱导域从模 p 还原

设 $J=Q_8$，且 $K/\mathbf Q_2$ 是**给定的** $k_N$ 在二处的完备化。取 $T_p(E)$ 上的二进处 Weil 群表示，记为 $\rho$；本处剩余特征为二、$p>37$，潜在好给单值算子零。有限惯性在 $T_p(E)$ 及其约化上都忠实，且 $Q_8$ 的中心负元作用为 $-I$。几何特征零下两维惯性不可约：否则其半单化为两个一维特征，每个一维特征都杀掉 $[Q_8,Q_8]=\{\pm1\}$，与忠实性矛盾。

令 $g$ 为算术 Frobenius 的一个提升，$P\rho$ 为射影表示。因 $\operatorname{Aut}(Q_8)$ 阶为 $24$，$\rho(g)^{24}$ 中心化整个 $J$，由上面的绝对不可约性是标量。因此 $P\rho(W_{\mathbf Q_2})$ 有限：其惯性为 $V_4$，Frobenius 在惯性商的阶整除 $24$，故其阶整除 $96$。射影整矩阵的模 $p$ 主同余核为 pro-$p$；在 $p>37$ 下，射影约化在这整个有限像上单射。于是**同一** $W_K$ 在特征零的射影像同构于它在模 $p$ 中的射影像。后者处在循环群 $C/\mathbf F_p^\times$ 内。其阶至少二，因为 $J\cap C$ 为 $Q_8$ 中的四阶群，提升的非标量四阶元有两个不同特征值。

取 $P\rho(W_K)$ 的一个生成元的矩阵提升；$\rho(W_K)$ 的每个元素是此矩阵的幂乘标量。该生成元在几何特征零具有两条相异特征线（射影阶有限且大于一），所以 $\rho|_{W_K}$ 分为两个特征线，且在 $I_K$ 上已不同。全 $W_{\mathbf Q_2}$ 因惯性不可约，指标二外元必交换这两条线。因此其 Weil 表示在特征零由 $W_K$ 的一个特征诱导，惯性型不可约。这里无需任选某个四阶惯性子群来猜测 $K$；$W_K$ 是准确的模 $p$ 正规化子商号之核在 Weil 群的限制。

Dembélé–Freitas–Voight 的 Proposition 6.3.1 对每个能这样给出不可约惯性型的二次扩张 $K/\mathbf Q_2$，证明 $K$ 未分歧或其导子指数为二。当前 $K$ 分歧，故其局部判别式指数恰二；相应局部域仅为 $\mathbf Q_2(\sqrt{-1})$ 或 $\mathbf Q_2(\sqrt{-5})$。该命题的量词已涵盖我们实际得到的 $K$，无须假定只凭抽象惯性群可以辨认全局域。见 [Dembélé–Freitas–Voight，§6.3 Proposition 6.3.1 及 §6.5](https://jvoight.github.io/articles/inertial-types-042325.pdf)。

虚二次域写为 $\mathbf Q(\sqrt{-m})$，$m>0$ 平方自由。若 $m$ 偶，其基本判别式在二处赋值三，与上述两种局部结论均矛盾。所以 $m$ 奇，再由 §1 对奇素数的约束即得 (DF.1)。若 $m\equiv3\bmod4$，二不分歧、$J$ 阶至多二；若 $m\equiv1\bmod4$，二分歧、$J=Q_8$、$p\equiv7\bmod12$。$d_2=-q$ 为奇素判别式时 $q\equiv3\bmod4$，(DF.1) 中 $m=1$ 或 $q$，从而得所列两域。

## 3. 若商域为 Gaussian，变参数 CM 比较确实可用

继续假设 $d_2=-q$。现取 $k_N=\mathbf Q(i)$；由 §2 已有 $p\equiv7\bmod12$。R21 §6–7 对实际满正规化子取 $\mathbf Q(i)$ 上的 Cartan 特征 $\lambda$ 和 $A:y^2=x^3-x$ 的匹配 CM 特征 $\psi$：其十二次幂之比处处不分歧，普通类数一使之平凡；行列式再给 $\nu=\lambda/\psi$ 的阶整除 $\gcd(12,p+1)=4$，复共轭取逆。$\mu_4$ 的四次 Kummer 下降将这个真正的差特征吸收为**可变**有理四次扭，而非令它平凡。R24 §1 接着作共同二次扭，给原 $E$ 的有理二次扭 $E_0$ 和某个有符号平方自由整数 $t$，满足
$$
          E_0[p]\simeq A_t[p],\qquad A_t:y^2=x^3-tx .
$$
这里未固定 $t$，未排 $p\mid t$，也未要求 $j$ 整。R24 (24.3)–(24.8) 在同一模型给 $j=A^3/B^p$、$(B,6tp)=1$ 及全部奇坏处。因二次扭不改模二表示，R40 (40.4) 的 $F=\mathbf Q(E_0[2])^{A_3}$ 正是本篇给定的 $k_2$。故 R40 的界作用于 $D_F=-q$，而不是 $t$ 或 $k_N$。

若 $e_A=v_2(A)=1,2$，R40 (40.7) 给
$$
                   q\ge\pi^2 p^4/1024 .                         \tag{DF.3}
$$
若 $e_A=3$，实际 $H=\mathbf Q(E_0[2])$ 对 $F$ 的三次扩张在二温和全分歧，准确导子为 $(2)$，原三次 Artin 特征 $\chi$ 在 $\mathbf F_4^\times$ 上非零；而 R40 §3、§6 保证所有 $\ell\mid tB$、$\ell=p$ 的相关素理想 Artin 值为零，且每个其它奇 $\ell<p^2/16$ 的素理想也有零值。这最后一点对惰性、分歧处是直接的理想或分解群条件，对分裂好素数来自同一个 $E_0[p]\simeq A_t[p]$ 及原两边整数迹，而非由外加的全局类群假设推出。R40 (40.11) 给某个素数
$$
    \ell\mid(q+1)/4,\qquad \ell\ge p^2/16,\qquad
    \ell\equiv3\bmod4\ \Longrightarrow\ \ell\ge p^2/4.          \tag{DF.4}
$$
特别 $4(q+1)\ge p^2$。此处保留 $e_A=3$ 与 $q\equiv3\bmod8$ 的射线导子分支。

## 4. 虚类数一、三时排去另一个候选域

若 $h(k_2)=1$，R1271 对二挠域本身的三次扩张迫二惰性，且 $k_2=\mathbf Q(\sqrt{-3})$ 因全局单位排除。因此仅余 $q=11,19,43,67,163$。若 $h(k_2)=3$，R91 (91.3) 的十六个域全是素判别式 $-q$ 且 $q\le907$。两种情形都符合 §2 的素判别式二选一。对这全部 $q$，当 $p\ge43$ 时 (DF.3) 的右侧大于 $907$，所以不存在 Gaussian 普通类群支。类数一所有 $q$ 还有 $4(q+1)\le656<43^2$，射线支也排除。

对类数三，射线界 $p^2\le4(907+1)$ 与 $p\equiv7\bmod12$ 使 $p=43$。再由 $4(q+1)\ge43^2$，原十六个 $q$ 中只余
$$
                     499,547,643,883,907 .
$$
对 $q=499,643,883$，$(q+1)/4$ 分别为 $125=5^3,161=7\cdot23,221=13\cdot17$，所有素因子均小于 $43^2/16$。对 $q=907$，唯一素因子 $227\equiv3\bmod4$ 小于 $43^2/4$。各与 (DF.4) 矛盾。

当 $q=547$，沿 R40 §8 改取同一射线群的实际主理想
$$
              \alpha=(5+\sqrt{-547})/2,\qquad
              N(\alpha)=143=11\cdot13 .
$$
因 $2$ 惰性，$\alpha$ 在 $\mathcal O_{k_2}/2=\mathbf F_4$ 中与 $(1+\sqrt{-547})/2$ 相等，是单位群的生成元。准确导子为 $(2)$ 的三次 $\chi$ 在该惯性群非零，故 $\chi((\alpha))\ne1$，其中取逆的 Artin 约定不影响非平凡性。另一方面，$(\alpha)$ 的所有素因子都在 $11$ 或 $13$ 上方，均严格小于 $43^2/16$，故 R40 §3、§6 的原分裂检验使其 Artin 值全部为一，包括它们若整除 $tB$ 的情形。这给最后所需的矛盾。于是 Gaussian 候选在上述两种类数和所有 $j$ 全部排除，证明 (DF.2)。

原非整 $j$、$h(k_2)=1,3$ 还允许真正的 $k_N=k_2$ 分支；此处只排去另一商域。对整 $j$，R1276 已排这两类纠缠情形，故其排除现适用于只规定二挠域的原曲线。本文未把一个固定 CM 参考的同余外推到任意二次域，也未给变化的 $k_2$ 一个绝对界。

来源为 [R2](R2-exact-tate-local-criterion.md)、[R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R21](R21-twelfth-power-signature-and-cm-twists.md)、[R24](R24-quartic-parameter-and-discriminant-rigidity.md)、[R40](R40-variable-quartic-cubic-class-fields.md)、[R91](R91-unramified-cubic-class-number-three-prime-bound.md)、[R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)、[R1271](R1271-original-full-two-division-image-and-anticyclotomic-cubic-conductor.md)、[R1272](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md)、[R1276](R1276-original-entangled-small-class-numbers-and-good-reduction-support.md)。所有引用的有限分类均为原文读取，全文未运行数学程序。
