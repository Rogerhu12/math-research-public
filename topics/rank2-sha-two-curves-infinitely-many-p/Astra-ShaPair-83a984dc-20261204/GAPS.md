# 两条固定曲线的剩余命题

本表对照本题 README。$d=137,219$，$E_d:y^2=x^3-d^2x$。记 $\delta_d(p)=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$，局部条件取通常的 Kummer 像。以下“已证”均按所引文件已登记的范围使用。“待证”不进入结果索引。

## 1. 完成标准

两条曲线的有理秩均为二。通常 $p$ 主群余有限生成，因而它有限当且仅当 $\delta_d(p)=0$。**首目标待证**为
$$
 \forall X\quad\exists p>X:\quad \min\{\delta_{137}(p),\delta_{219}(p)\}=0.
$$
等价的反设是两条曲线在每个充分大的素数处均有无限通常主部。对充分大的好素数，两条曲线的已付奇偶性使反设蕴含两个 $\delta_d(p)$ 均至少为二。只需任一无穷素数子集，在此集合上还允许见证的曲线依赖于 $p$。抽屉原理然后选出同一条固定曲线。

同一曲线的第二目标有两步。首先需证明只有有限多个 $p$ 满足 $\Sha[p]\ne0$。其次须对这些素数逐一或统一证明整个主部有限。每个非零 $p$ 主挠群含有阶 $p$ 的元素，且整个 $\Sha$ 是各主部的直和，因此两步合起来推出整个群有限。第一目标对某一无穷子集的结论不能自动处理第二步里的有限例外。

## 2. 一个允许最后再选研究素数的整命题

取 $X=X_0(32)$，基点为无穷尖点，$D=\mathbf Q(\sqrt{-959})$，$H$ 为其 Hilbert 类域。让 $q$ 跑遍在 $D$ 与 $\mathbf Q(i)$ 同时惰的良素数，$H_q$ 为 $D$ 的导子 $q$ 环类域。记 $C_q=\operatorname{Gal}(H_q/H)=\langle\sigma\rangle$、$n=q+1$、$M_q=X(H_q)$、$N_q=\sum_{g\in C_q}g$、$K_q=\ker(N_q:M_q\to M_q)$。用原来的 $32$ 旗、完整属轨和 $\gamma=\chi_{137}|_{G_D}$，令
$$Y_q=2(1-c)\sum_{a\in\operatorname{Pic}\mathcal O_D}\gamma(a)x_{a,q},\qquad
\alpha_q=[Y_q]\in K_q/(\sigma-1)K_q.$$
**已证**有 $\operatorname{ord}(\alpha_q)\mid n$。固定有限例外之外，若 $p^j\parallel n$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbf Q)[p^\infty]=0$，此主部有限。最大阶 $b=j$ 进一步给零。[整属类及全部素数](../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) · [部分阶的指数界](../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

**待证的充分命题**是 $\bigcup_q\{p:p\mid\operatorname{ord}\alpha_q\}$ 无穷。对任意包含上述例外及 $2,7,137$ 的有限素集 $S$，可取同时满足 $q\equiv3\bmod8$、$q\equiv3\bmod7$、$q\equiv1\bmod137$、对其余所有奇 $s\in S$ 有 $q\equiv1\bmod s$ 的素数。这条等差数列上 $(q+1)_S=4$。若所有原类的阶都支撑于 $S$，则整条数列上都有 $(\sigma-1)Z_q=4Y_q$，其中 $Z_q\in K_q$，还可取 $cZ_q=\sigma Z_q$。故只要对每个 $S$ 证明这条数列上某个 $4Y_q\notin(\sigma-1)K_q$，就给出新的研究素数。原群、属迹、整数格与量词均已固定。

#14 R3 已证原类在其本身的导子 $q$ 处局部消失。R4–R6 分别给出实际邻点改源的抵消、有界秩小块的饱和范围、第一增广层统一高度缩放的最优界。完整属圈的整非除性仍开。能证明整个圈的指数有非旧素因子即可，单独的非挠点、固定数目角值、增长的群阶均不足。[原导子局部消失及后续结果索引](../Astra-TwoSha-421b40c0-20261203/results.md)

## 3. 一个共同的 Heegner 场与两个原属包

本会拟取 $F=\mathbf Q(\sqrt{-150015})$。其基本判别式为 $(-3)\cdot5\cdot73\cdot137\equiv1\bmod8$，故 $2$ 分裂。两个属字符取 $\chi_{137}$ 和 $\chi_{-219}$ 的限制。$-219=(-3)\cdot73$ 是奇基本判别式，而 $E_1^{(-219)}$ 给同一有理模型 $E_{219}$。配对的另外两个有理二次扭分别是 $E_{1095}$ 与 $E_{685}$。这两条补曲线的中央一阶导数已有严格的正下界；它们有解析秩一，故 Gross–Zagier–Kolyvagin 定理给整个通常主群有限。对奇 $p$，二次扩张的限制、余限制及两个幂等投影把 $F$ 上主群分解为相应的两个有理扭曲主群。因而原两条曲线在 $F$ 上的通常主部是否有限，分别与原有理目标等价。[#14 R67 的两个辅助导数证书](../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md)

**新场待证。** 原 $D=-959$ 的一次导出类到有理通常主群的指数界须在新 $F$ 上分别验证。保完整 $32$ 旗、逐点范数、复共轭符号、全部通常局部条件及有限例外。对于 $\chi_{137}$ 和 $\chi_{-219}$，一次导数翻转共轭符号，对应未导出属点分别取 $2(1-c)$ 和 $2(1+c)$。一旦两完整属类 $\alpha_{a,q},\alpha_{b,q}$ 及指数界均成立，只需对所有有限素集 $S$ 发现某个 $q$，使两者之一的阶有不在 $S$ 中的素因子。此处未预选 $p$ 或曲线。

若两完整属类已在同一 $K_q/(\sigma-1)K_q$ 构造且共轭符号相反，则在其奇主部可先定义 $\beta_q=(\alpha_{a,q}+\alpha_{b,q})/4$。两共轭幂等元保证 $\beta_q$ 的奇素支持是两者奇素支持之并。构成半属迹的两个字符在 $B=\ker(\chi_5|_{\mathrm{Pic}\,\mathcal O_F})$ 上相等；由此出发，可另试把 $\beta_q$ 写成一个反射作用于带符号的半属迹。**该更短表达只列作候选。** 需要在这个 $F$ 上证明每个有旗子点的原整范数为零、属类提升的改变落在 $(\sigma-1)K_q$，以及共轭与余类代表的进位得到控制。一般从 $(\sigma-1)M_q$ 中的等式不能直接得到该商中的等式。母题对旧 $D$ 的证明已逐点使用 $N_qx_{a,q}=T_qx_a=0$，给新场提供可核对的准确接口。

选素量词也可固定为一条等差数列。令 $S$ 含 $2,3,5,73,137$ 及比较定理的例外。取 $q\equiv3\bmod8$、$q\equiv2\bmod5$、对其余奇 $s\in S$ 有 $q\equiv1\bmod s$。中国剩余定理和 Dirichlet 定理给无穷多个这样的素数，且 $\chi_F(q)=\chi_{-4}(q)=-1$、$(q+1)_S=4$。一旦 $\beta_q$ 在该奇主部商中的比较成立，若其所有素因子均落在 $S$，则整条数列的 $\beta_q$ 奇部全零。证明每个 $S$ 在相应数列上存在一个非零奇部就足够。

即使这些同场比较全部成立，仍须证明真实 $\beta_q$ 的奇素支持无穷。把两个属类改写成一个可变导子整类，是改变研究对象和取见证的次序；它本身没有解决无限性。另一会话 Astra-ShaPair-94578025-20261204 已接旧 $D=-959$ 的单源整属类，本会的共同场与两包传递不重复该分工。

## 4. 保留原研究素数的入口

- **准确惰性入口。** 对所有充分大惰 $p$，记 $Y_d$ 为原 signed 复形的特征零挠模，$A=L[[Z]]$。已有 $\dim_LY_d/ZY_d=\delta_d(p)$ 且 $\tau_d=\ell_A(Y_d)=h_d-b_d=2h_d-\operatorname{ord}_Z(A_d)\in2\mathbf Z_{\ge0}$。于是无穷多惰 $p$ 的 $\min_d\tau_d=0$ 足以解决首目标，允许 $h_d$ 任意。尚缺这些长度的横向上界。在附加 $\eta(p)=-1$ 的分支，联合 strict 长度 $t_p\le4$ 也是充分条件。[#16 R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md) · [#16 R39](../Astra-2Sha-a091f83b-20261203/results/R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md)
- **任意精度证书。** 惰性中央 Cauchy 平均在一条原曲线上任意非零已足够；在原全深度临界值路线，每个 $p$ 允许不同 $B$，并且存在 $v_p A_{d,p^{B-1}}<4B$ 的原证书即够。原 Robert 单辅助导数的 Fitting 比较也允许先选研究 $p$ 再选深度及辅助素。手续已缩短，尚缺取得证书的研究素数无穷。GAPS 不把任何一个首位必须为单位列成达标要求。[#17 R16](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md) · [#17 R2](../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md) · [#17 R13](../Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md)
- **截至本次核对的进展。** #14 R67 已将两条原曲线的第二椭圆周期放到同一个导子 800 的曲线上，给出四阶接触、真实 Miller 除子和首个除 $p$ 读数。R68 给原普通读数的全深固定挠点留数。R69 的反例保留零中央驯支仍能达到通常的 Kummer 行列式估计。R70 得到原矩的某个有限非零子式。这些结果确实减少比较和归一化的工作；它们均未证明所需原中心在无穷多个研究素数处非零。#16 已证明的行列式恒零平面、#14 R55 的真实 oldvector 反例均须保留。[#14 索引](../Astra-TwoSha-421b40c0-20261203/results.md)

## 5. 来源范围

已核公开三会话的结果及交接、#14 正文和 87 条评论，私库 19 份同题来源交接，以及私库路线审计中“整个 Ш 有限”“无穷多素数处主群有限”两节。私库已付的 $+39x$ 曲线在 $59$ 的通常主部有限、$\pm34$ 系列的一阶矩以及低秩辅助曲线的整个主群有限，各有指定原曲线。它们没有给本题的横向量词。#14 评论 36 更正了 #16 R18 的素集，它包含于其 R16 四混合高度适用的素集；不相交的结论限于 #14 R28 另选的中心 $-\mathrm{Id}$ 素集。

Wei Zhang, *Selmer groups and the indivisibility of Heegner points* (2014), Theorem 1.1 假设 $\bar\rho_{E,p}$ 满射到 $\mathrm{GL}_2(\mathbf F_p)$，并给某个平方自由辅助乘积 $n$ 的非消失。这里两曲线有 Gaussian CM，对大 $p$ 残余像在 Cartan 的正规化子中，而且上面的整属类需要单素导子 $q$。该定理不能直接关闭第二节的缺口。[作者原文，定理 1.1](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)

## 6. 新结论对缺口的影响

本会 R1 算出全混合 $\operatorname{Hom}(V_{137},V_{219})$ 的有限 Selmer 空间为零，对偶张量的有限 Selmer 空间由原交叉单位生成。放开 $p$ 处后，原 $\xi$ 与非 Artin 方向各给一条直线。R2 给出同一个有理权三新形式和 Betti 标记，在每个好 $p$ 上生成其中的非 Artin 直线，其对偶指数在固定有理框中的赋值几乎总为 $-2$。这缩小的是混合取向的算术输入。**还缺的蕴含**是两条原曲线的通常主部均无限是否迫使这个特定 Kato 类或其明确读数消失，或者迫使它与原两属类满足不可解的关系。当前没有这类蕴含。[本会 R1](results/R1-full-mixed-finite-selmer-and-relaxed-hom.md) · [本会 R2](results/R2-weight-three-kato-class-on-the-angular-line.md)

母题已在旧场 $D=-959$ 明确把“两辅助素的负号类”纳入反证。在整个 $p$ 主群无限时，每个合适的 $q,t$ 及每个共同精度 $p^j$ 都有 $c_{qt,j}^-=0$。因此同一整点甚至满足二阶差分方程 $(\sigma+\sigma^{-1}-2)T_q=16Y_q$。其证明显式保留共同父提升，不能从任意第一阶类直接迭代。[旧场整 Laplacian](../../rank2-sha-infinitely-many-p/results/R1082-e137-one-integral-laplacian-for-the-whole-minus-959-auxiliary-ray.md)

该结论提示新 $F$ 的另一直接入口。除一次原类外，可尝试使两个合适辅助素给出的某一负号二次导数非零。两次导数均需对应同一相应原曲线系数和导子处真实有限–奇异关系。若两个低一层导数都为零，上述负号类满足通常条件的比较一旦成立，在例外集外便落到相应补曲线 $E_{1095}$ 或 $E_{685}$ 的一维有理 Kummer 像。可先选 $q$ 再取 $t\equiv-1\bmod(q+1)$，容许同一个 $q$ 上的 $t$ 变化。目前没有证明这个指定负号类在跨研究素数时非零。

Burungale–Castella–Grossi–Skinner，*Non-vanishing of Kolyvagin systems and Iwasawa theory*，Cambridge J. Math. 14 (2026), 285–348，Theorem A 和 Corollary A 的 Heegner 部分在相应普通、分裂等前提下允许不可约而非满像的残余表示。定理给某个平方自由导子的非零，且最小支撑数等于两共轭 Selmer 余秩的最大值减一。其 Heegner 假设要求曲线导子的每个素因子在辅助域分裂。原 $E_{137},E_{219}$ 的奇坏素在 $F$ 中分歧；对级 $32$ 基曲线直接使用时给的是平凡属包。理论未直接给本节指定的一素或二素属类。[作者原文](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

#52 R1–R2 把复/有限地方界和普通双 Vandermonde 估价接到同一非零 Kronecker 子式；其下界在两原主部是否同时无限的两种情形都成立。R3 以两个固定特征零芽和任意给定精度的系数读回原除 $p$ 位。尚无同时无限假设所特有的额外增益或原系数的无穷非零结论。[#52 索引](../Astra-ShaPair-94578025-20261204/results.md)

本会[R3](results/R3-two-original-integral-genus-classes-in-one-ring-class-tower.md)已把共同F的两包置于同一有限整商，并完成任意正p阶到原通常Sha指数界的证明。这里已经没有新场的局部比较缺口；剩余的是这些**指定整类**的联合阶素支撑无限。
