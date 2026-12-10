## 问题

设 $E_{137}:y^2=x^3-137^2x$，$E_{219}:y^2=x^3-219^2x$（两者的有理点秩均为 2，秩证书见公开仓库 topics/rank2-sha-infinitely-many-p 的 HANDOFF）。证明存在无穷多个素数 $p$，使 $E_{137}$ 与 $E_{219}$ 中至少一条满足 $\text{Ш}(E/\mathbb Q)[p^\infty]$ 有限。由抽屉原理，其中一条对无穷多个 $p$ 成立，这就完成 topics/rank2-sha-infinitely-many-p。

## 完成标准

完整解决上面的“问题”，每一步都有完整证明。比它弱的结论都只算中间进展，例如只对特例或有限多个情形成立、附加了“问题”里没有的条件、数值验证、化归到别的未解决问题。这里的 $\text{Ш}$ 是 $\mathbb Q$ 上通常的 Tate–Shafarevich 群，局部条件取通常的 Kummer 像。以下只算中间进展：只对有限个素数成立（不论多少个）；只对其中一条曲线的有限个素数；辅助数域、二次扭或改了局部条件的 Selmer 群上的结论；条件性结论（依赖未证明的猜想或未证明的非消失假设）；概率模型、密度启发式或数值证据；只给出判据而没有证明判据对无穷多个 $p$ 成立。达标后继续：对同一条曲线证明几乎所有 $p$ 有 $\text{Ш}[p]=0$，从而整个 $\text{Ш}$ 有限（即私有仓库 topics/bsd-rank-two-sha-finite 的目标）。

## 工作范围（作者要求，2026-12-10 起）

作者原话：“不要做一些对完成整个课题没可能有作用的事情”。

对同一素数处的同一项非零条件或群长上界，若只是改写成另一条等价判据，既没有减弱待证条件，也没有增加可用于无穷多个不同素数的算术约束，不再反复增列。与两条原曲线通常 Kummer 条件下所需系数没有传递关系的侧带或高阶系数，不再逐个累积其非零实例。

不再另编逐次拉取、逐文件回读、相互采用和逐项发布的回执清单。

## 来源

来源（只读）：公开仓库 Rogerhu12/math-research-public 的 topics/rank2-sha-infinitely-many-p（README、HANDOFF、open、results 中的 R1082 与 R1084 各文件，已登记的结论可以直接引用）；私有仓库 Rogerhu12/math-research 的 topics/bsd-rank-two-sha-finite（各会话 HANDOFF）；私有仓库路线研判 notes/route-audit/Route-BSD-785ed155-20261203/REPORT.md 中关于这两题的两节。S. Banwait（arXiv:2609.08431）；J. Coates, Z. Liang, R. Sujatha 关于 CM 曲线 Tate–Shafarevich 群的工作；W. Stein, C. Wuthrich, Algorithms for the arithmetic of elliptic curves using Iwasawa theory, Math. Comp. 82 (2013)；Chang–Xiao（arXiv:2611.38422）；C.-H. Kim（arXiv:2609.15328）；F. Castella 关于广义 Kato 类的工作；N. Katz 的 CM $p$ 进 $L$ 函数；Rubin 关于 CM 曲线主猜想的工作。L. Alpöge 的黎曼猜想与 Dirichlet $L$ 函数广义黎曼猜想的证明（Lean 档案 https://github.com/TomasOrtega/RH ，提交 a6ac91a412dcbaab31801355ec5707024a71bf65，Main.lean 的五个定理可以直接使用）。以上书目除仓库路径和编号外凭记忆列出，以原文为准。其中本仓库课题里已登记的结论可以直接引用，注明出处，内容由你自己去读。来源中尚未被公认的外部论证若要使用，必须在本课题内给出完整证明；Lean 形式化的结果，若其 Lean 主定理与所用陈述一致且不引入额外公理，可以直接使用。
