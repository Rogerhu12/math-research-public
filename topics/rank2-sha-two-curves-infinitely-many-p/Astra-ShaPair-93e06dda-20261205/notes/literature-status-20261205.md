# 固定两条秩二 CM 曲线的文献现状

2026-12-05 台北会话，查至 arXiv 12 月 4 日 UTC 公告。问题是固定 $E_d:y^2=x^3-d^2x$，$d=137,219$，证明在无穷个研究素数 $p$ 中至少一条曲线的通常 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。本次核对的原文与形式化项目没有给出这个结论。以下只陈述查到的版本与适用范围。

## 本轮新增核对

- 当天 math.NT 常规表有 35 项，含 2 条交叉列出。Burungale 与 Sangiovanni Vincentelli 的 *Theta classes on modular curves and Euler systems II*，2612.04472v1，Theorem C = (3.3.1) 取分裂奇素数 $p$、权 $k\ge2$ 的非 CM 新形式及无穷型 $(j,0)$ 的 Hecke 角色，假设 $L(f_{/K},\xi^{-1},1)\ne0$ 后得到两个 Bloch–Kato 群为零。紧随定理的说明明确指出权二、$f$ 有同一 $K$ 的 CM 时，相应的秩零蕴含亦已知。下面证明为什么在权二改变有限阶角色、再要求保留任一原曲线表示，仍不满足其解析前提。[当日目录](https://arxiv.org/list/math.NT/recent)；[原文 Theorem C 及其后说明](https://arxiv.org/html/2612.04472v1)
- Groutides，*Explicit denominator bounds for primitive Beilinson-Flach Euler systems*，2612.05691v1。Theorem A(2) 针对固定的两条普通经典新形式 $f_i$，权至少二，$p\ge5$ 且不整除任一层级。由坏处的原始测试数据得到与层数 $m$ 无关的分母界。Theorem B = 6.3.6 要求二进超尖局部分量是二面体型，并按局部表示给最优分母指数的上下界。它处理四维张量 $(V_{f_1}\otimes V_{f_2})^*$ 的 BF 类；没有识别 #53 R23 的角向首项与 R28 同一完整扭环面投影，也未证明 R31 的指定带权和非零。测试数据、形式、层级变动时，要重新计入各因子。[原文 Theorems A、B 与 §6.3](https://arxiv.org/html/2612.05691v1)
- Burungale 与 Kezuka，*Rubin’s conjecture at the prime 2*，2612.05177v1。Theorem 1.1 给未分歧二次局部域上反圆分 $\mathbf Z_2$ 塔的带符号局部单位分解。应用是导子 27、CM 域 $\mathbf Q(\sqrt{-3})$ 的曲线及其反圆分角色。研究素数固定为 2。[原文 Theorem 1.1 与 §§1、7](https://arxiv.org/html/2612.05177v1)
- Chen，*Special values of zeta functions, higher Fitting ideals and the Birch–Tate formula for tori*，2612.06070v1。其相对 CM 与高阶 Fitting 理想访问的是数域的 Tate 权、相应代数 $K$ 群与环面；Yamazaki 应用的环面由全实域分裂。这里缺少到 $V_pE_d$ 通常局部条件的比较。[原文 §§4.6、5、6](https://arxiv.org/html/2612.06070v1)

## 与 R39 同模数的比较

R39 的对象是在指定单个素导子 $q$ 处，把带固定旧二次特征的完整模符号轨道，按同一指标的 $\binom{\operatorname{ind}_q(a)}2$ 作相关，最后模 $(q-1)/2$ 取值。前会话 R31 补篇已经排查下列前两篇，本次复用其界限并对照原文。另列两项相关的导数与首项公式。[R31 整对称除法补篇](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-real-integral-division-and-one-real-order-p-value.md)

1. Constantinescu–Nordentoft，*Residual equidistribution of modular symbols and cohomology classes for quotients of hyperbolic $n$-space*，Theorem 1.1 与 (1.3) 给固定剩余素数时，对所有分母至 $Q$ 且被层级整除的单个有理尖点取平均，模符号向量与实位置联合等分布。它没有给同一个筛得素导子 $q$ 内的有关联的整行轨道求和，或随 $q$ 变化的模数；即使知道单点的边际分布也不决定完整相关。[原文 Theorem 1.1 与 (1.3)](https://arxiv.org/pdf/2010.12403)
2. Kriz–Nordentoft，*Horizontal $p$-adic $L$-functions*，v3，Theorem 1.4 在假设相应秩 $r$ 的模 $p$ Kurihara 非消失后，对许多阶 $p$ 的 Dirichlet 角色给出 $p$ 进估价至多 $r/(p-1)$。§5.3 用不同辅助素数的一阶导数的乘积，底层 $p$ 固定；导子可为多个素数之积。其 Definition 5.11 的 Kato 素数要求 $a_q\equiv2\pmod p$，而本题 R39 的惰 $q$ 有 $a_q=0$。Theorem 1.6 把既有非零测度的最小估价传播给许多角色；其前提不自动在这两个秩二 CM 源上提供 $r=2$ 或一个单独素导子的指定二阶系数。Corollary 1.5 的密度一素数陈述取非 CM 曲线。[原文 Theorems 1.4、1.6 及 §5.3](https://arxiv.org/pdf/2310.20678)
3. Castella–Sano，*On refined nonvanishing conjectures by Kurihara and Kolyvagin*，§1 的 $(\mathrm{sur})$ 假设要求 $E[p]$ 满像。对这两个 Gaussian CM 源，在 $G_{\mathbf Q(i)}$ 上像落在 Cartan，在 $G_{\mathbf Q}$ 上落在其正规化子，$p\ge5$ 时为真子群。其不同辅助素数的 Kurihara 导数也与 R39 的同一指数二次项不同。[作者原文](https://web.math.ucsb.edu/~castella/Kurihara.pdf)

4. 已发表的 Burns–Kurihara–Sano，*On derivatives of Kato’s Euler system and the Mazur–Tate Conjecture*（IMRN 2025），Theorem 1.1(c)–(e) 要求各相关剩余表示满像、$E/\mathbf Q$ 满足 BSD、正秩时还需广义 Perrin–Riou 猜想。其无条件 Corollary 1.2 限解析秩一、平方自由导子及相关超奇异素数。因此不能由两个实际已知有理点直接把 R39 的二阶模符号读数等同为一个已知非零的高度行列式。[出版记录](https://doi.org/10.1093/imrn/rnaf012)；[作者原文 Theorem 1.1、Corollary 1.2](https://nms.kcl.ac.uk/david.burns/web_page/bks5.pdf)

## 权二秩零扭曲的直接表示比较

令 $M=\mathbf Q(i)$，令 $\delta$ 为 $E_b$ 相对 $E_a$ 的二次扭曲特征，其中 $a,b\in\{137,219\}$；同一行时 $\delta=1$。固定任意虚二次域 $K$、任意素数 $p$，系数扩张至 $\overline{\mathbf Q}_p$。对 $G_K$ 的有限阶特征 $\chi$，有
$$
 \operatorname{Hom}_{G_K}(V_pE_b,V_pE_a\otimes\chi)\ne0
 \quad\Longleftrightarrow\quad
 \chi\delta|_{G_K}\text{ 在 }G_{KM}\text{ 上平凡}.
$$
此处左边的两份 $V_p$ 均限制到 $G_K$。为避免记号歧义，右边角色是 $\chi\cdot(\delta|_{G_K})$。

证明。在 $G_M$ 上，$V_pE_a$ 为 CM 特征 $\psi,\psi^c$ 的直和，且 $V_pE_b=V_pE_a\otimes\delta$。$\psi/\psi^c$ 的两标记 Hodge–Tate 数为 $1,-1$（交换约定只交换符号），限制到有限扩域 $KM$ 后仍有非零标记 Hodge–Tate 数，因而不是有限阶特征。把给定同态限制到 $G_{KM}$。非零矩阵项不可能从一条 CM 线指向其共轭线，因为两边相差的 $\chi\delta$ 是有限阶。一个非零同线项就迫使 $\chi\delta$ 在 $G_{KM}$ 上为一。反之，若 $K=M$，则只能是 $\chi=\delta|_{G_K}$。若 $K\ne M$，$KM/K$ 二次，额外的可能为乘以 $\eta_{M/\mathbf Q}|_{G_K}$；$V_pE_a$ 是由 $G_M$ 诱导的表示，自扭 $\eta_{M/\mathbf Q}$ 后同构。于是每种允许情况均给整个表示的同构。证毕。

对这些有限阶 $\chi$，原始基变换乘积为
$$
 L(E_{a/K}\otimes\chi,s)=L(E_{b/K},s)
 = L(E_b,s)L(E_b\otimes\eta_{K/\mathbf Q},s).
$$
已知有理秩为二，由秩零定理的逆否命题 $L(E_b,1)=0$，故上述中心值为零。此计算仅排除直接保留一个原特征零表示的有限阶秩零扭曲；仍容许真正的导数、余同调扩张、变形，或另有证明的模 $p$ 比较。

## 已发表文献、公开仓库与存档

- CLS I（2009）Theorem 2.2 的比较含实际变权临界值的估价。CLS II（2010）Theorem 1.1 在所有充分大普通素数给 $t_p\le(\frac12+\epsilon)p-\mathrm{rank}\,E(\mathbf Q)$，此上界允许固定秩二曲线有 $t_p=2$；其后对指定曲线给有限素数范围的计算。Stein–Wuthrich（2013）Theorem 6.1 的零阶判据保留通常主部有限与高度非退化，摘要中的计算定理限 $N\le30000$ 的非 CM 曲线、$5\le p<1000$ 的好普通满像素数。Castella 作者稿（2026-02-13）Theorem B 假设正偶解析消失阶、相应 Hecke 三元组满足 (1.5) 及 Theorem A(i)–(ii)，以指定广义 Kato 类非零推出 Selmer 维二。Theorem C 已假设通常主部有限。Katz 插值和 Rubin 主猜想的逐素用途按 #53 R27 与其所引母题原文保留；仍须证明有无穷多个不同的 $p$ 使两条原曲线的指定类至少一个非零。[CLS I](https://arxiv.org/pdf/0901.3832)；[CLS II](https://arxiv.org/pdf/1005.4206)；[Stein–Wuthrich 出版稿](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)；[Castella Theorems B、C](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)
- Banwait 2609.08431v1 Theorem A 的二阶单位判据逐个普通 $p$ 应用。作者 GitHub 的总接口与语句 blobs 仍分别为 6b47130f6f876f9870fc6422a0282239c6eca0b5、3965ad0595818dd22e0fdc2001a4c26d0894dbf2。主定理以 ClassicalInputs 为参数，没有本题的无限量词。Chang–Xiao 2611.38422v1 的 1632 个超奇异素数是 $y^2=x^3+39x$ 上的 $7\le p<30000$。Kim 2609.15328v2 §1 开头明确要求无 CM、剩余满像。[Banwait](https://arxiv.org/html/2609.08431v1)；[作者形式化说明](https://github.com/BarinderBanwait/rank2sha/tree/main/formalisation)；[Chang–Xiao](https://arxiv.org/html/2611.38422v1)；[Kim](https://arxiv.org/html/2609.15328v2)
- openai/math 的完整目录与 Lean 清单 blobs 分别仍为 7d4a8770643439016a70f23a4524d0ebacc78900、94045f5f34d8f2bdf8da17fca9a06632170efa14。目录有 375 族共 730 稿。002 要求某个 $q$ 的**完整** Selmer 余秩至多一，两原曲线由 Kummer 正合列在每个 $q$ 上至少为二。006 让二次扭参数变动。032 的 CM 阿贝尔簇 Hodge 类也不提供通常 Selmer 维二上界。指定 Alpöge 存档的五个定理适用对象沿用前会话的核查；这里没有将 Dirichlet GRH 用作一般 Kummer 扩域的 Dedekind GRH。[目录](https://github.com/openai/math/blob/main/CONTENTS.md)；[Lean 清单](https://github.com/openai/math/blob/main/lean/formalization.yaml)；[前会话核查](../../Astra-ShaPair-371d49f5-20261204/notes/literature-status-20261204.md)
- Hexagon 最新 math.NT 列表和 2612.00109v2 原始页已核。该文要求 $L(E,1)\ne0$、$p\ge7$ 好普通非 anomalous，研究循环扩域上的不变部分，且其 Lean 只在给定算术输入下证明有限步骤。Zenodo 23102070 作者明列三个开放步骤，正文受限，此次只读公开记录。另核 23130789v2，作者计算指定有限群、讨论行列式线的归一，并将与 Bloch–Kato 的算术比较单列为外部输入。精确检索网页有访问限制，以上均为可打开的原始记录和实际浏览范围。[Hexagon math.NT](https://hexagonmath.org/search?subject=math.NT)；[Hexagon 原文页](https://hexagonmath.org/2612.00109v2)；[Zenodo 23102070](https://zenodo.org/records/23102070)；[Zenodo 23130789](https://zenodo.org/records/23130789)

## 接续记录

已依序读取原 #17 全部 132 条和 #53 全部 39 条评论，亦读取 371d49f5 的完整交接、日志与开工文献记录。#17 R16 的原惰素中央平均非零足以给通常主部有限，R29 等固定混合读数没有取得此中央非零。#53 R3 的普通判据是对依赖 $p$ 的某个深度成立的充要条件；R27 与 R28 已分别确定原 Kato 类和带标记的相对投影，未据此证明横向非消失。R39 的一个实际新素数仍须来自同一个真实二次循环在其自身的奇模数上的非零。
