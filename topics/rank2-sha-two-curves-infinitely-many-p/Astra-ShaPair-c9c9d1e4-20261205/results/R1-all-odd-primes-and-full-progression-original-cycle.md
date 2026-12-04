# R1 — 原二次类的全部奇研究素数与完整算术级数

**已证明（中间结果）。** 本稿把已登记的通常 Selmer 余秩版 Mazur–Tate 弱消失与本题原绝对模符号类结合。它去掉研究素数必须普通、以及辅助模数中惰性素因子只能出现一次的限制。非零类本身的无限供应仍未证明，故不宣布主目标完成。

## 1. 已登记输入和本次新增内容

以下输入已阅读全文，按题面允许直接引用已登记结果。

1. 私有仓库 `topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md`，Astra-MT-2480423a-20261123，2026-11-24，(1.1)、§§2、4、7。在私库提交 [846c3ace](https://github.com/Rogerhu12/math-research/blob/846c3aceb378185b01e5fa31087e942fc88ba70c/topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md) 核对，文件 blob 为 `8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0`。它的指数是**通常 Selmer 群的总余秩**，不是仅 Mordell–Weil 秩。
2. 本题 94578025 会话 [R31 绝对类补篇](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md)，尤其原共同导子恒等式 (3)，blob `530041efb2d9d9beab83390546bccf4451f32b7f`。
3. 同会 [R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) §2 的全奇模原类、整数边界消去、两符号直和及全深比较，blob `9382cf381b973b0e7104e7f95b0f9f7e95a8e8d7`。其 §3 原来调用普通研究素数的 Fitting 结果；本稿替换这一步，保留其原类。
4. 较强的附加结论分别引用同会 [R37](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md) 与 83a984dc 会话 [R35 有理模符号补篇](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md)。

两条原曲线的有理秩均为二，采用题面指定母题的秩证书。本稿没有更换曲线、基域或 Kummer 局部条件。

## 2. 原二次类和定理

记 $A=137\cdot219$、$D_1=137$、$D_2=-219$、$t_i=|D_i|$，以及原始二次字符 $\eta_i=(D_i/\cdot)$。它们的导子分别为 $137,219$，符号分别为 $+1,-1$。令 $q\nmid2A$ 为满足 $q\equiv3\pmod4$ 的素数，$n=(q-1)/2$。选定循环群 $H_q=\mathbb F_q^\times/\{\pm1\}$ 的生成元和指标 $\operatorname{ind}_q:H_q\to\mathbb Z/n$。沿用原类

$$
C_q=\sum_{a\in(\mathbb Z/Aq)^\times}
 (\eta_1(a)+\eta_2(a))
 \binom{\operatorname{ind}_q(a)}2
 \{\infty,a/(Aq)\}
 \in H_1(X_0(32)(\mathbb C),\mathbb Z/n).
\tag{2.1}
$$

**定理。** 存在与 $q$ 无关的有限素数集 $S_0$，使：

(a) 对每个 $p^j\Vert n$ 且 $p\notin S_0$，若 $C_q$ 的 $p$ 分量非零，则对 $d=137,219$ 中至少一个，通常 $\Sha(E_d/\mathbb Q)[p^\infty]$ 有限。研究素数 $p$ 可以分裂或惰性于 $\mathbb Q(i)$，$j$ 没有上界。

(b) 若该分量有阶 $p^e$ 且 $e=j$，则其中至少一个通常主部为零。如果 $p\equiv1\pmod4$，一般的 $e>0$ 还给其中至少一个主部的界

$$
v_p\!\left(\#\Sha(E_d/\mathbb Q)[p^\infty]\right)\le j-e.
\tag{2.2}
$$

这里不把 (2.2) 推广到惰性 $p$。

(c) 对任意有限 $S\supset S_0$，设

$$
m_S=4\prod_{\substack{r\in S\\r\ {\rm odd}}}r.
$$

任意充分大的素数 $q\equiv-1\pmod{m_S}$ 都是合法的辅助素数，其 $n$ 的所有素因子均在 $S$ 外。这样的 $q\le X$ 有

$$
\frac{\operatorname{Li}(X)}{\varphi(m_S)}(1+o(1))
\tag{2.3}
$$

个。若这些 $q$ 中有一个满足 $C_q\ne0$，便得到本题要求的一个研究素数 $p\notin S$。

## 3. 奇循环群环的原二次项

先记录本稿实际使用的整群环计算。设 $N=p^j$ 为奇素数幂，

$$
R=\mathbb Z_p[g]/(g^N-1),\qquad I=(g-1).
$$

令 $T=g-1$。在 $\mathbb Z_p[T]$ 中关系是

$$
F(T)=(1+T)^N-1=NT+\binom N2T^2+\cdots.
$$

乘以 $T$ 可知 $NT^2\in I^3$。反之，若 $cT^2\in I^3$，在多项式环中写成 $cT^2=T^3u+Fv$；比较 $T$ 系数得到 $Nv(0)=0$，故 $v(0)=0$，再比较 $T^2$ 系数得到 $N\mid c$。于是

$$
I^2/I^3\simeq\mathbb Z/p^j,\qquad [T^2]\longmapsto1.
\tag{3.1}
$$

若 $\Theta=\sum_{a=0}^{N-1}c_ag^a\in I^2$，则其二次项为

$$
b(\Theta)=\sum_{a=0}^{N-1}c_a\binom a2\pmod{p^j}.
\tag{3.2}
$$

确实，常数项为零，线性项是 $N$ 的倍数；利用 $F$ 消去线性项时，二次项只改变 $\binom N2$ 的倍数。因 $N$ 奇，$N\mid\binom N2$，故 (3.2) 不变。这也解释为何这里保留 $q\equiv3\pmod4$，不直接在偶模数上使用同一二项式。

从较大的循环群向 $C_{p^j}$ 的群环投影保留每个增广幂。任何乘子 $U$ 在 $I^2/I^3$ 上只通过其增广 $\epsilon(U)$ 作用。

## 4. R88 对两条原曲线的准确应用

两曲线的几何自同态环均为 $\mathbb Z[i]$，判别式为 $-4$。私库 R88 §2 因而给出每个奇 $p$ 的剩余不可约性，并由其 (1.1) 得

$$
\theta_{E_d,M}\in I(G_M)^{s_d(p)}\otimes\mathbb Z_{(p)},\qquad
s_d(p)=\operatorname{corank}_{\mathbb Z_p}
 \operatorname{Sel}_{p^\infty}(E_d/\mathbb Q),
\tag{4.1}
$$

对所有 $M$ 成立。这里 $\operatorname{Sel}$ 使用通常的局部 Kummer 像。

将 $M=q$、原实群环映到 $P=C_{p^j}$，再延拓系数到 $\mathbb Z_p$，得到原元素

$$
\Theta_{d,q}\in I^{s_d(p)}.
\tag{4.2}
$$

R88 使用 Néron 半实周期及每个 $\pm$ 轨道一次；原模符号全和与此的 $2$ 倍约定在奇 $p$ 为单位。R88 §4 和原 R31 的固定周期比较同时保留真实微分。因此此处不是用一个尚未比较的有理倍数替换 $\Theta$；除 $2$ 和下节固定常数外，没有随 $q$ 或 $p^j$ 增长的分母。改变群元为逆元也保留增广滤过及二次项的单位性质。

通常 Kummer 正合列是

$$
0\longrightarrow E_d(\mathbb Q)\otimes\mathbb Q_p/\mathbb Z_p
 \longrightarrow\operatorname{Sel}_{p^\infty}(E_d/\mathbb Q)
 \longrightarrow\Sha(E_d/\mathbb Q)[p^\infty]\longrightarrow0.
\tag{4.3}
$$

所以 $s_d(p)\ge2$，并且

$$
s_d(p)=2+\operatorname{corank}_{\mathbb Z_p}
 \Sha(E_d/\mathbb Q)[p^\infty].
\tag{4.4}
$$

由 (4.2)，$\Theta_{d,q}\in I^2$。若其原二次项 $b_{d,q,p}$ 在 $I^2/I^3$ 非零，则 (4.2) 排除 $s_d(p)\ge3$，故 $s_d(p)=2$。通常 Selmer 群是余有限生成的 $\mathbb Z_p$ 模，故 (4.3) 的最后一项也是如此。其 Pontryagin 对偶是有限生成、秩零的 $\mathbb Z_p$ 模，因而是有限群。这证明

$$
b_{d,q,p}\ne0\quad\Longrightarrow\quad
\Sha(E_d/\mathbb Q)[p^\infty]\text{ 有限}.
\tag{4.5}
$$

本步完全没有普通约化假设，也不要求 $b$ 为单位。没有先假设整个 $\Sha$ 有限。

## 5. 回到同一个绝对类

(2.1) 的确是绝对类：整数二项式权重只依赖 $a\bmod q$；每个固定的 $q$ 坐标上，对旧导子 CRT 坐标求和时 $\sum\eta_i=0$。所有有限端点均表示 $X_0(32)$ 的 cusp $0$，所以两组整数边界分别为零。改变指标的整数代表 $k$ 为 $k+n$，权重改变 $nk+n(n-1)/2$，它被奇数 $n$ 整除。

复共轭把路径的 $a$ 换成 $-a$，保留 $H_q$ 指标而使两字符分别乘 $+1,-1$。由于 $n$ 奇，两符号部分是直和。$X_0(32)$ 的亏格为一，符号同调各秩一。

R31 原共同导子等式为

$$
\operatorname{pr}_i(\Theta_{1,Aq})
 =
 \prod_{r\mid A/t_i}
 \left(a_r(E_1)-\eta_i(r)([r]+[r]^{-1})\right)
 \eta_i(q)\tau_{t_i}(\eta_i)
 \frac{\Omega_{d_i}^+}{\Omega_1^{\epsilon_i}}
 [t_i]\Theta_{d_i,q}.
\tag{5.1}
$$

这是特征零群环恒等式，先于研究素数的选择。R31 原文虽然在普通研究素数情境下介绍它，其证明只用 Birch–Stevens、原范数关系及特征分离；这些恒等式无该约化限制。现在由 (4.2) 已独立取得任意奇 $p$ 的 $\Theta_{d_i,q}\in I^2$，所以所有乘子都可以在二次商上取增广。

额外 Euler 增广为 $a_r(E_1)-2\eta_i(r)$。对 $i=1$，$r=3,73$，其 $a_r$ 分别为 $0$ 和绝对值 $6$ 的整数；对 $i=2$，$r=137$，$|a_r|=22$。故这些增广均为固定非零整数。Gauss 和与周期比的组合、以及 $X_0(32)\to E_1$ 的模同源次数也都是固定非零常数；其准确有理周期比较已在 R31 及 R39 §2 给出。

选有限 $S_0$ 包含 $2,3,5,73,137$、这些常数的分子分母素因子、模同源次数的素因子，以及 R37/R35 附加强结论的固定例外。则在每个 $p^j\Vert n$、$p\notin S_0$ 上，选择两条整符号线的基后，有

$$
C_q\bmod p^j
 =
 \bigl(u_{137,q,p}b_{137,q,p},\
       u_{219,q,p}b_{219,q,p}\bigr),
\qquad u_{d,q,p}\in\mathbb Z_p^\times.
\tag{5.2}
$$

这是 R39 的同一个全深公式；(3.2) 验证其二次权重，(4.2) 补足它在惰性研究素数上的增广输入。故非零 $p$ 分量给至少一个非零 $b$，由 (4.5) 得定理 (a)。

如果该分量的阶为 $p^e$，约定零坐标的截断估值为 $j$，则

$$
\min_{d=137,219}v_p(b_{d,q,p})=j-e.
\tag{5.3}
$$

在普通研究素数处，R37 的通常 Selmer Fitting 理想界直接给 (2.2)。在任意研究素数处，若 $e=j$，至少一个 $b$ 模 $p$ 非零；R35 有理模符号补篇给该原曲线通常 $\Sha[p^\infty]=0$。其辅助局部条件确实成立：$q$ 惰性于 $\mathbb Q(i)$，所以 $a_q(E_d)=0$；$p\mid q-1$ 故 $\#E_d(\mathbb F_q)\equiv2$、$\#E_d(\mathbb F_{q^2})\equiv4\pmod p$。其余固定例外已并入 $S_0$。这证明 (b)。

## 6. 完整算术级数与准确的剩余命题

若 $q\equiv-1\pmod{m_S}$，则 $q\equiv3\pmod4$，而对任意奇 $r\in S$ 有 $q-1\equiv-2\pmod r$。于是 $n$ 为奇数且没有 $S$ 中的素因子。有限个小 $q$ 可删除。因 $(-1,m_S)=1$，固定模数算术级数的素数定理给 (2.3)。

如果 $C_q\ne0$，它在系数环 $\mathbb Z/n$ 的某个 $p^j$ 分量非零；该 $p$ 必在 $S$ 外，应用 (a) 即可。这证明 (c)。

因此，证明下述命题足以完成题面第一目标：

> 对每个有限 $S\supset S_0$，存在素数 $q\equiv-1\pmod{m_S}$，使 (2.1) 的原绝对类 $C_q$ 在模 $(q-1)/2$ 下非零。

本稿证明了这个辅助素数族具有正的相对素数密度，并使每个非零原类都能兑现为题面要求的通常主部有限性；**尚未证明族内存在非零原类**。固定 $p$ 的非零复扭值、整个群环行非零、有限算例或把类替换为别的导子的类，均不能填补最后一句。
