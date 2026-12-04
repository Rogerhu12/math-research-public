# 原 supersingular 首位和固定点的椭圆 Wieferich 判据

取充分大的原惰素数 $p>5$，令 $M=p+1$。两原分子是在 $A:y^2=x^3-5x$ 的同一自守表示中带有不同有限环面特征的两份映射 $F_d$；$F_d(O_b)$ 都是挠点。经平移和固定整倍数后得到 $P_d(O_b)=0$。分母的 $G_d(O_b)$ 非挠，在另外两条参考曲线 $A'_d$ 上。其 $p$ 进对数非零已经用于保证相除有意义。

固定代数点 $P\in E(K)$ 的椭圆 non-Wieferich 条件为 $[N_v]P\in E_1(K_v)\setminus E_2(K_v)$，其中 $N_v=\#E(k_v)$，$E_i$ 是形式群的逐阶滤过。$v$ 无分歧、$p>2$ 时，等价于 $p^{-1}\log([N_v]P)\bmod p\ne0$（以局部 Néron 微分为标度）。对好素且 $p$ 不整除挠点阶时，归约在该挠群上单射，因此 $[N_v]P=0$。特别地，把两份实际的 $F_d(O_b)$ 代入这种判据，二者在所有充分大的素数都给零；基于 $P_d(O_b)=0$ 时恒等为零。

[R40 (1), (4), (8)](../../Astra-ShaPair-94578025-20261204/results/R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md) 给的是 $j_{d,M}/p\bmod p$ 乘已知单位，其中 $j_{d,M}=[X^M]\log_A P_d(t(X))$（固定单位倍数按原定义），等价于第二次除过 $p$ 的 $R^p f_d(x_0)$。导数的阶 $p$ 和 Hasse 提升 $E_{p-1}$ 随素数改变。[R67 除椭圆范数](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fixed-normal-function-and-divided-elliptic-norm.md) 用 $z^p=Y$ 上真椭圆范数的 $\epsilon Y$ 混合系数实现它。[R67 Miller 公式 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md) 给 $K_{d,p}(x_*)/p^2\equiv-x_* j_{d,M}/p\bmod p$；该端值是 $V_d\,d\log \Phi$ 的二重积分，底下的平均、第一层点及 Miller 除子均依赖 $p$。

**同一中心可同时改变两个 Taylor 读数。** 令 $p=4k+3$，在同一标记坐标 $u=\kappa X$ 写 $c_{d,j}=[u^j]J_d$。以 $b$ 表示共同的补向量变换 $\eta\mapsto\eta+b\omega$。按 R40(8)，变换后 $[u^{p+1}]J_d(u/(1+bu))/p$ 的归约为 $H_d(b^4)$，其中
$$
 H_d(Y)=\overline{c_{d,p+1}/p}+
 \sum_{s=1}^{k}\frac{\bar c_{d,4s}}{4s-1}\,Y^{k+1-s}.
$$
取足够大的 $p$ 排除两行固定四阶系数的坏素。两式均有次数 $k$，首项系数为 $\bar c_{d,4}/3\ne0$。$\mathbf F_p^\times$ 的四次幂集 $U$ 有 $2k+1$ 个元素，$H_{137}H_{219}$ 在 $U$ 至多有 $2k$ 个根，故对每个这样的 $p$ 都有同一个 $b\in\mathbf F_p^\times$ 使两份变换后首位同时非零。两原标记要求 $b=0$。若想由全体变换恢复原值，有限域中的恒等式是
$$
 \frac1{|U|}\sum_{y\in U} H_{137}(y)H_{219}(y)
 =H_{137}(0)H_{219}(0).
$$
这是逐幂求和且 $2k<|U|$ 的直接结果，允许非零项互相抵消。中心曲线和中心点在整条补向量纤维上固定，原位算术仍在指定分裂上的取值；若另构造只在该指定分裂上成立的固定点比较，须另证。

**已核原文的量词。** Silverman（1988）Theorem 2 对 $j=0,1728$、一个固定有理非挠点，在 $\mathrm{abc}/\mathbf Q$ 下给无限多 non-Wieferich 素数。Kühn–Müller（2015）Proposition 1.10 把它推广到任意 $j$，前提是其 Conjecture 1.1 的高度界；Theorem 1.3 由数域一致 $\mathrm{abc}$ 导出该高度界。Voloch（2000）Theorem 1(ii) 的无条件数域结论为：若几乎处处在第二层，则无穷多处在第三层（用 $n_v=\mathrm{ord}(\bar P)$ 且 $(n_v,q_v)=1$）；Theorem 2 的有限性属于正特征函数域。检得的这些结果未给数域上两个给定独立点在指定惰素族的无条件非 Wieferich 无限性；即便能另证，它也须先与原首位建立算术等式。[Silverman](https://doi.org/10.1016/0022-314X(88)90019-4)；[Kühn–Müller](https://arxiv.org/pdf/1210.6543)；[Voloch 作者稿](https://www.math.canterbury.ac.nz/~f.voloch/Pdfs/wief.pdf)

在固定的 $p$，Fuchs–Pham Theorem 2.1 控制代数点的真正椭圆对数的特征零线性关系，分别按各椭圆曲线的自同态域计算。即使两对数线性独立，将它们同乘 $p$ 仍线性独立，却可使两数均落入 $p^2\mathcal O_v$。故定性的独立性本身无法给归一化首位的非零。此处的两份真分子中心点又都是挠点，其对数都等于零。现有比较没有把两个 $K_{d,p}$ 端值表示为固定代数点的非零线性对数。[Fuchs–Pham](https://arxiv.org/pdf/1412.1248)
