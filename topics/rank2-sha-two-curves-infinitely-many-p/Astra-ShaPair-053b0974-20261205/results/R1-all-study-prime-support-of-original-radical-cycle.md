# R1 — 全部研究素数的原 radical 类支撑与固定椭圆曲线挠点

**状态：已证明的中间结果。** 本稿把已经登记的逐素双向比较合成一个不预选研究素数的原对象。所得无限性命题强于题面的“主部有限”；本文没有证明该无限性。

## 1. 已读输入与固定例外

取题面的两条原曲线 $E_d$，$d=137,219$，以及 $A=137\cdot219$。两条有理秩二的证书采用母题已登记结果。使用以下本题结果：

- 94578025 会话 [R31 原绝对类补篇](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md)，特别是共同导子恒等式 (3)、两个符号线及固定周期比较；原全奇模版本见该会 [R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) §2。
- 83a984dc 会话 [R35 有理模符号补篇](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md)，提交 3c8f64fd2e558af9306d6c8fb7275f43bb142fba，尤其 (1)、最后一段的整对称除法。其长度计算同时适用于分裂、惰性研究素数。
- 94578025 会话 [R36 最小实范数补篇](../../Astra-ShaPair-94578025-20261204/results/R36-supplement-central-nonvanishing-and-the-minimum-real-norm.md)，(1)、§4；它给两个原曲线在同一正 Dirichlet 密度惰辅助族上的实际最小值。
- 同期 c9c9d1e4 会话 [R1](../../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md)，提交 e1b840d4ecba5f2f75e19a84fb725579849d92bb，§§4–5。其私库 R88 原件也已阅读：通常 Selmer 总余秩版弱消失使共同导子原二次比较适用于所有奇研究素数，不限普通约化。

固定一个有限素数集 $S_*$，包含上述结果对两条曲线的全部固定例外：$2,3,5,73,137$，R35/R36 的充分大界以下素数、固定模符号分母 $D_d$ 的素因子、原模同源次数和共同导子周期/Gauss 比较常数的分子分母范数素因子，以及所用旧坏处和挠点的固定例外。这里只需存在这样的固定有限集，**没有声称它恰等于列出的五个素数**。

令 $\mathcal Q$ 为所有 $q\nmid2A$、$q\equiv3\pmod4$ 的素数，$n_q=(q-1)/2$。只删除有限个 $q$ 不影响以下集合等式，因为反向使用正密度族。

## 2. 同一个原类及其 radical 商

取原始二次字符 $\eta_+=(137/\cdot)$、$\eta_-=(-219/\cdot)$。选 $H_q=\mathbb F_q^\times/\{\pm1\}$ 的生成元，记指标为 $k_q\in\mathbb Z/n_q$。沿用原全奇模绝对类

$$
 C_q=\sum_{a\in(\mathbb Z/Aq)^\times}
 (\eta_+(a)+\eta_-(a))
 \binom{k_q(a)}2\{\infty,a/(Aq)\}
 \in H_1(X_0(32)(\mathbb C),\mathbb Z/n_q).
 \tag{2.1}
$$

因为 $n_q$ 为奇数，$\binom{k+n_q}2-\binom k2$ 被 $n_q$ 整除，所以权重定义无歧义。每个固定的 $q$ 坐标上，旧导子 CRT 坐标的字符和为零；所有有限端点在 $X_0(32)$ 上为 cusp $0$。故两个字符部分的整数边界各自为零。复共轭分别作用为 $+1,-1$，两符号投影在任何奇模数上有定义。

现在定义

$$
 m_q=\prod_{\substack{p\mid n_q\\p\notin S_*}}p,\qquad
 \overline C_q=C_q\bmod m_q,\qquad
 \overline C_{137,q}=\operatorname{pr}_+\overline C_q,\quad
 \overline C_{219,q}=\operatorname{pr}_-\overline C_q.
 \tag{2.2}
$$

空积取一，此时相应类为零、阶取一。这里保留**全部**允许的研究素数，既不要求 $p\equiv1\pmod4$，也不要求 $n_q$ 本身无平方因子。$\overline C_q$ 仍是 (2.1) 的系数约化，未改字符、辅助层、曲线或局部条件。

记

$$
 \mathcal Z_d=\{p\notin S_*:\Sha(E_d/\mathbb Q)[p^\infty]=0\}.
 \tag{2.3}
$$

任何 $p$ 主挠群非零便有阶 $p$ 元素，所以 (2.3) 也可以写成 $\Sha(E_d/\mathbb Q)[p]=0$，不需预先假设 $\Sha$ 有限。

**定理 1。** 对 $d=137,219$ 分别有精确集合等式

$$
 \boxed{\quad
 \mathcal Z_d
 =\bigcup_{q\in\mathcal Q}
       \{p:p\mid\operatorname{ord}(\overline C_{d,q})\}.
 \quad}
 \tag{2.4}
$$

此外，对每个固定 $p\notin S_*$，存在同一正 Dirichlet 密度的 $\mathcal Q(p)\subset\mathcal Q$，$p\mid q-1$，使两个 $d$ 同时满足

$$
 \overline C_{d,q}\bmod p\ne0
 \quad\Longleftrightarrow\quad p\in\mathcal Z_d
 \qquad(q\in\mathcal Q(p)).
 \tag{2.5}
$$

这是逐个固定 $p$ 的族；不声称这些族在 $p$ 上有统一密度下界。

## 3. 证明：保留原 Kummer 群的双向比较

固定 $p\notin S_*$ 和 $q\in\mathcal Q$、$p\mid q-1$。令 $\Theta_{d,q}$ 是原有理模符号元素在 degree-$p$ 实圆分商中的投影。其增广为零，原中心化之后

$$
 S_{d,q}=(g+g^{-1}-2)H_{d,q}(g+g^{-1}-2).
 \tag{3.1}
$$

这是 R35 末段的整数 Chebyshev 除法；固定分母已经在 $S_*$ 外为单位。设 $b_{d,q}=H_{d,q}(0)\bmod p$。等价地，$b_{d,q}$ 是原 $\Theta_{d,q}$ 在 $I^2/I^3\simeq\mathbb F_p$ 中的二次系数。平移中心化在这个商上增广为一，不改该系数。

共同导子原等式在特征零群环中成立；其额外 Euler 增广、固定 Gauss/周期比及模同源因子在 $S_*$ 外均为单位。旧等式的证明不使用研究素数的普通约化性；所有奇 $p$ 的 $I^2$ 成员性已由上引 R88 及同期 R1 付清。因此有精确的非零等价

$$
 \overline C_{d,q}\bmod p\ne0
 \quad\Longleftrightarrow\quad b_{d,q}\ne0 .
 \tag{3.2}
$$

现在取阶 $p$ 的非平凡字符 $\chi$。以相同原周期和中心化定义实范数 $R_{d,q,p}$；允许一个固定 $p$ 单位的差异，它不影响下列估值。由 (3.1)，实圆分局部域的均匀化元为 $Y=\zeta_p+\zeta_p^{-1}-2$，其范数的 $p$ 估值为一。$H_{d,q}(Y)$ 为单位恰当且仅当 $H_{d,q}(0)\not\equiv0\pmod p$。所以

$$
 b_{d,q}\ne0
 \quad\Longleftrightarrow\quad
 R_{d,q,p}\ne0\ \text{且}\ v_p(R_{d,q,p})=1 .
 \tag{3.3}
$$

R35 使用实际 degree-$p$ 迹核 $B_d$ 及通常 Kummer 局部条件，证明

$$
 \operatorname{Sel}_p(E_d/\mathbb Q)=\Sha(B_d/\mathbb Q)[\sigma-1],
 \qquad
 \log_p|\Sha(B_d/\mathbb Q)[p^\infty]|=2v_p(R_{d,q,p})
 \tag{3.4}
$$

当范数非零时成立，而且右侧来自有限群。辅助处假设满足：$a_q(E_d)=0$ 且 $q\equiv1\pmod p$，故 $\#E_d(\mathbb F_q)\equiv2\pmod p$，在 $K$ 的惰性剩余域中为 $4\pmod p$。其他固定例外已移入 $S_*$。

若 (3.2) 左边非零，则 (3.3)–(3.4) 使 $|\Sha(B_d)[p^\infty]|=p^2$，其 $(\sigma-1)$ 核的 $\mathbb F_p$ 维数至多二。因此通常 $\operatorname{Sel}_p(E_d/\mathbb Q)$ 的维数至多二。秩二的原 Mordell–Weil 群给反向下界二，通常 Kummer 正合列遂给 $\Sha(E_d/\mathbb Q)[p]=0$。这证明 (2.4) 的右边包含于左边。

反过来，设 $p\in\mathcal Z_d$，则通常 Kummer 正合列给

$$
 t_{d,p}:=\dim_{\mathbb F_p}\operatorname{Sel}_p(E_d/\mathbb Q)=2.
 \tag{3.5}
$$

R36 最小实范数补篇提供一个两个曲线共用的正密度惰辅助族 $\mathcal Q(p)$，其中

$$
 R_{d,q,p}\ne0,\qquad
 v_p(R_{d,q,p})=t_{d,p}/2
 \quad(d=137,219).
 \tag{3.6}
$$

所以 (3.5) 推出 (3.3)，继而推出 (3.2)。这给左边包含于右边。若另一条曲线的 $t$ 大于二，则 (3.6) 和 (3.3) 同时使其二次系数为零；因此还得到 (2.5)。证明完毕。

## 4. 无界阶与固定曲线上的几何重述

**推论 2。** 下列条件等价：

1. $\mathcal Z_{137}\cup\mathcal Z_{219}$ 无限。
2. $\{\operatorname{ord}(\overline C_q):q\in\mathcal Q\}$ 无界。
3. 不存在非零整数 $M$ 使 $M\overline C_q=0$ 对所有 $q\in\mathcal Q$ 成立。

对一个固定 $d$，把 $\overline C_q$ 换成 $\overline C_{d,q}$，也得到对应的等价命题。

**证明。** 奇模下两符号为直和，故合类的阶是两符号阶的最小公倍数。每个阶整除平方自由的 $m_q$，本身亦无平方因子。若这些阶只含有限个素数，则都整除这些素数的乘积，故有共同零化整数、阶有界。反过来，阶有界时只能出现有限多个素数。再用 (2.4) 即得等价；固定符号完全相同。由有限并的抽屉原理，条件 1 还等价于至少一个固定 $d$ 的 $\mathcal Z_d$ 无限。此处无平方因子是在商 (2.2) 中保证，未对辅助素数作筛法假设。

设 $X=X_0(32)$、$J=\operatorname{Jac}(X)$。它的亏格为一。选非零全纯微分 $\omega$，令
$\Lambda=\{\int_\gamma\omega:\gamma\in H_1(X,\mathbb Z)\}$。对 $\overline C_q$ 任取整数同调提升 $\gamma_q$，定义

$$
 P_q=\frac1{m_q}\int_{\gamma_q}\omega \pmod\Lambda
       \in J(\mathbb C)[m_q].
 \tag{4.1}
$$

改变提升只改变一个周期；同调到周期格是同构，故 (4.1) 与
$H_1(X,\mathbb Z/m_q)\simeq J[m_q]$ 相容，且
$\operatorname{ord}(P_q)=\operatorname{ord}(\overline C_q)$。
这些是固定代数椭圆曲线的代数挠点，因为 $[m_q]P_q=0$。

于是推论 2 的条件还等价于：$\{P_q:q\in\mathcal Q\}$ 为无限集，或在 $J$ 中 Zariski 稠密，或没有一个共同非零整数零化这组点。理由分别是 $J[M]$ 有限，以及代数曲线的真闭子集有限。经固定的 $J\to E_1$ 模同源，若将其次数素因子并入 $S_*$，各点阶不变。

这没有识别 $P_q$ 的算术定义域或 Frobenius 作用。特别没有证明 $P_q$ 定义在 $\mathbb Q(\zeta_q)$，不能从辅助模数自行推出这种断言。改变 $H_q$ 生成元会改变点，但只把二次类乘一个单位平方，故各阶、素支撑及上述等价条件不变；这是 $I^2/I^3$ 上代换 $g\mapsto g^u$ 的直接计算。

## 5. 对题面目标的准确含义

本稿提供原集合的精确素支撑和固定椭圆曲线上的非显式存在性表述。**推论 2 的任何一个无限性条件尚未证明。** 证明其中一个将给无穷个零主部研究素数，因而足以完成题面第一目标，但它强于第一目标所需的“有限而可非零”主部。

同期 c9c9d1e4 的 R1 已给全部奇 $p$ 的全 $p^j$ 非单位非零入口，且有限集外的辅助素数可取完整算术级数；该入口不要求本稿的 radical 类非零。原全深 $C_q$ 仍必须保留，不能因研究 (2.2) 而丢弃有限正阶的主部。

有限样本、辅助素数本身的密度、所有高阶复扭值非零，以及各点分别为挠点，均未证明这组原点无限。后续仍需针对 (2.1) 的实际系数或同一通常 Selmer 群，取得真正跨研究素数的非零性。
