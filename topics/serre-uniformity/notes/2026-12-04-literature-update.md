# 2026-12-04 文献核验：全素水平的一致量词仍须另证

记录日期：2026-12-04（Asia/Taipei）。本记录由接手会话的文献子代理整理，主代理统一提交。

## 状态及使用边界

**这是文献核验和路线分析，不是新的 Serre 一致性证明。** 已核验的一手资料继续把一般非分裂 Cartan 正规化子情形列为未解决的问题。下列固定层结果、算法和局部公式均不能代替本题 README 所要求的绝对常数。

题设要求：来源中尚未被公认的论证，必须在本仓库给出完整证明才能使用。因此，2026 年新预印本在下面仅作为待核验输入；特别是明确标注主要由 AI 生成的文稿，不可作为已经确立的定理黑箱。本文没有核验其全部计算证书或完整证明，也没有据其摘要升级任何结论。

## 1. 剩余像的精确分类

Lorenzo Furio、Davide Lombardo，*Serre's uniformity question and proper subgroups of C_ns^+(p)*，arXiv:2305.17780v2，2025-11-25 最终版本，文稿页面标注将刊于 *Algebra & Number Theory*。

- 原文摘要与导言的结论是：Zywina 分类留下的指数 3 子群 `G(p)` 对每个 `p>5` 均不能成为非 CM 有理椭圆曲线的剩余像。
- 与 Borel、分裂 Cartan 及例外像的已知排除合用，对 `p>37`，非满射像只能是**整个** `C_ns^+(p)`（共轭意义下），不是任意严格子群。
- 这没有排除整个正规化子。原文导言明确指出完整非分裂正规化子对应曲线不能直接应用其 Runge 方法。

原文：

- https://arxiv.org/abs/2305.17780
- https://arxiv.org/html/2305.17780v2 （导言、Question 1.1、Theorem 1.2 后续讨论）

2026 年同行评审论文 Genao–Mayle–Rouse 的导言式 (1) 后也明确重述：`ell>37` 时，或者 ell-adic 表示满射，或者 mod-ell 像等于 `C_ns^+(ell)`。可用该已刊来源交叉核对量词。

## 2. 小满射素数的统一界不能直接填 O6

Tyler Genao、Jacob Mayle、Jeremy Rouse，*A uniform bound on the smallest surjective prime of an elliptic curve*，*The Ramanujan Journal* **70**, article 22，2026-05-12，DOI 10.1007/s11139-026-01376-8。

**Theorem 2：** 每条无 CM 的 `E/Q` 的最小 ell-adic 满射素数不超过 7；除明确列出的六个有理 j 值外，该素数不超过 5。论文也推出每条此类曲线至少有一个 mod-2、mod-3 或 mod-5 表示满射。

这统一的是“存在一个小的满射**表示素数** ell”，不是“存在一个小的检测 **Frobenius 素数** q”。两种素数不能互换。论文的导言仍把最大非满射素数的统一界列为未解问题。

原文及代码：

- https://link.springer.com/article/10.1007/s11139-026-01376-8 （Theorem 2；导言式 (1)）
- https://github.com/maylejacobj/SmallestSurjectivePrime

**对 O6 的具体限制（本记录的推论分析）：** 对假想异常对 `(E,p)`，设 `epsilon_p` 是正规化子到其商 `{+1,-1}` 的二次角色。若 `q` 是所需的非分歧好素数且 `epsilon_p(q)=-1`，则 `a_q(E)=0 mod p`。若还能证明 `a_q(E) != 0`，Hasse 界给 `p <= 2 sqrt(q)`。所以 `q<p^2/4` 会构成所需矛盾。但 Theorem 2 既没有给这个 q，也没有给与 E 导子无关的首个此类 Frobenius 的界。用小 ell 的满射表示选取共轭类，还须处理与二次角色的相容性；随后有效 Chebotarev 的域判别式通常仍依赖 E。这一输入没有直接关闭 O6。

## 3. 非分裂 Cartan 曲线的整模型和 CM 交点公式

Jonathan Love、Élie Studnia、Jan Vonk，*Arithmetic intersections on non-split Cartan modular curves*，2026 年作者版本，28 页。

- **Theorem A：** 以 `Z_(p^2)/(p^n)` 在有限平坦群概形 `E[p^n]` 上的作用为模问题，构造光滑仿射粗模概形；在 p 的几何特殊纤维是若干条仿射直线的无交并。`n=1` 时分支由超奇异椭圆曲线的同构类标记。对 `p>7`，与 Edixhoven–Parent 极小正则模型的非尖光滑部分对应。
- **Theorem B：** 对互素负基本判别式 `Delta_1,Delta_2`，且 p 在两个二次域都惰性，给相应 Heegner 除子的全部有限位算术交数。求和指标由 `(Delta_1 Delta_2-t^2)/(4p^(2n))` 为正整数约束。
- **Theorem C：** 推广到混合分裂/非分裂 Cartan 层；仍要求两判别式满足所列 Heegner 条件。

直接来源：

- https://people.mpim-bonn.mpg.de/studnia/love-studnia-vonk.pdf （Theorems A、B 在 pp. 2–3；Theorem C 在 p. 21）

**边界：** 公式针对 CM 除子，不是任意非 CM 有理点的统一高度界。固定判别式时，层足够大使求和指标集为空，只说明这些指定 CM 除子在有限位不相交；不能推出没有另一个非 CM 有理点，也不能省掉无穷位或一般除子的贡献。该预印本如要承担主证明中的新关键输入，仍须按本题 README 完整证明其所用部分。

## 4. 免方程二次 Chabauty：两个不同的新输入

### 4.1 几何版本

Sachi Hashimoto、Guido Maria Lido、Davide Lombardo、Nicolas Mascot、Pierre Parent，*Equationless quadratic Chabauty for non-split Cartan modular curves*，arXiv:2608.10919，2026-08-11。

已核验作者个人主页、arXiv 检索摘要。方法面向素层 `N>=13` 的 `X_ns^+(N)`，通过椭圆曲线及 Cartan 层结构的模解释，结合几何二次 Chabauty 和 Makdisi–Mascot 除子算术。文稿展示的例子是重新确定 `X_ns^+(13)(Q)`。

- https://arxiv.org/abs/2608.10919
- https://sachihashimoto.github.io/research.html
- https://people.dm.unipi.it/lombardo/Publications.php

本次工具未成功取得该 arXiv 全文，因此**没有把摘要解释为已验证的全素层有理点分类定理**。即使每个固定素层都可运行算法，也仍缺终止于统一素层上界或对全部充分大层的统一证明。

### 4.2 模形式版本

Marius Leonhardt、Isabel Rendell，*Aspects of quadratic Chabauty via modular forms*，arXiv:2610.30703v1，2026-10-22。

核验到的作者摘要和 MPIM 报告说明：不用平面模型，以模形式构造 de Rham 上同调基及二次 Chabauty 所需的 Hodge 过滤矩阵。它完成的是算法中的这两个组成部分，不能据此声称已算完局部高度、所有 Selmer 条件或全部有理点。报告以层 25 和 29、亏格 14 和 24 的实现为例。

- https://arxiv.org/abs/2610.30703
- https://pure.mpg.de/rest/items/item_3738872_1/component/file_3738873/content
- https://www.mpim-bonn.mpg.de/node/23459 （2026-11-18 报告）

这些方法可能改善 O1/O4 相关真实上同调/过滤的计算表达，但没有自动给出指定原点处最后总量非零。不能把“可计算该矩阵”升级为“原共同零集为空”。

## 5. 固定幂层的新结果：49、25、121

### 5.1 Furio–Lombardo，层 49

*On 7-adic Galois representations for elliptic curves over Q*，arXiv:2507.17967v3，2026-03-05；2026 年刊于 *Proceedings of the London Mathematical Society*，DOI 10.1112/plms.70193。

原文摘要：亏格 69 的 `X_ns^+(49)` 没有非 CM 有理点。方法将其有理点与广义 Fermat 方程 `a^2+28b^3=27c^7` 的本原整数解联系，再降至若干亏格 3 曲线。该版本把完整 7-adic 像分类的余项降至一个平面四次曲线。7 是固定表示素数，该定理不排除趋于无穷的异常表示素数。

- https://arxiv.org/abs/2507.17967
- https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70193

### 5.2 Jaswal，层 25 与 121：须独立重证的预印本

Manvir Jaswal，*The rational points of the non-split Cartan modular curve of level 25*，2026-11-08，作者站及 Zenodo 预印本，DOI 10.5281/zenodo.24061910。

**作者主张的 Theorem 1.1：** 亏格 14 的 `X_ns^+(25)` 恰有九个有理点，全为 CM。方法先由模单位下降限制到辅助素数 1151 的九个 CM 剩余盘，再用两个对应的二次 Chabauty 条件逐盘排除额外点。`rank J(Q)=14` 是其 Proposition 10.1 的输入；Proposition 9.1 需要实际控制方程和指定盘的非零比较。本次未重跑其数值证书。

- https://manvirjaswal.github.io/papers/xns-25/
- https://manvirjaswal.github.io/papers/xns-25/jaswal-xns-25.pdf （Theorem 1.1；Proposition 9.1；§11；Declarations）

同作者的 *The rational points of the non-split Cartan modular curve of level 121*（2026-11，作者站；Hexagon 2611.00255v2）主张亏格 511 的 `X_ns^+(121)` 恰有七个 CM 有理点，使用辅助素数 17、43 处某 Hecke 块的对数/高度估值比较。

- https://manvirjaswal.github.io/papers/xns-121/
- https://hexagonmath.org/2611.00255v2

**可信度限制必须保留：** 上述作者文稿的声明明确说明主要文本和结果由其指导的 AI 研究系统产生，Hexagon 也标注主要 AI 生成。作者声称代理交叉核验和计算复核，不等于本会话已经验证，也不替代本题 README 对未公认输入的完整证明要求。两个结果即使成立，也只处理固定幂层，不直接提供本题的绝对 C。

## 6. 对当前主目标的实际影响

1. 已知像分类把目标进一步明确为排除全部充分大素层 `X_ns^+(p)(Q)` 的非 CM 点；不能继续把严格子群的排除当成主要目标进展。
2. 最新算法可帮助真实高度、上同调和有理点计算，但仍须证明对**所有充分大 p** 有效的非零性或全局排除。有限层、有限素数计算没有改变这个量词。
3. O6 的短辅助素数命题仍没有与 E 无关的文献输入；小满射表示素数定理没有支付首个检测 Frobenius 的大小费用。
4. CM 算术交点公式可能替代部分局部手算；它没有控制任意非 CM 点的高度/导子，因此目前不能以其直接断言一致性。

本次没有找到可以直接关闭主目标的已公认外部定理；这项结论只是核验所检索资料的范围，不是停止研究的理由。
