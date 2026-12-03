# 文献现状：2026-12-04 台北

这是开工核对记录；不把检索不到写成不存在。前会已完整核对的部分按原记录直接使用，外部未公认稿未作为新无条件定理调用。

## 继承的核验

- ../Astra-2Sha-a091f83b-20261203/notes/LITERATURE-20261203.md（从本 notes 目录须先上两级）。
- ../Astra-ShaPair-4ec5e805-20261203/notes/literature-status.md。
- ../Astra-TwoSha-421b40c0-20261203/notes/LITERATURE-20261203.md 及其 leading-term 增量。

以上记录覆盖 arXiv、已刊本、Hexagon、Zenodo、作者公开 GitHub、openai/math、指定 TomasOrtega/RH 提交。已核范围是逐素判据/低秩/变角色/有限表，或保留原非消失假设。本轮不重新抄录全目录。

## 本轮实际打开的主要原文

1. B. S. Banwait, *Second derivatives of p-adic L-functions and the Shafarevich–Tate group of rank-two CM elliptic curves*, arXiv:2609.08431v1 (2026-09-08), [官方PDF](https://arxiv.org/pdf/2609.08431)。Theorems A/B（pp.3–4）为单个好分裂素数的归一二阶系数单位判据。第6页与Part3区分Lean的结构输入和未形式化分析比较；作者 [主页](https://barindersbanwait.com/math/) 标为submitted。作者仓库 BarinderBanwait/rank2sha 的主定理带ClassicalInputs。没有横向无穷性。
2. X. Chang, Y. Xiao, *The p-primary Tate–Shafarevich groups of the rank-two CM elliptic curve y²=x³+39x for primes p<30000*, arXiv:2611.38422v1 (2026-11-28), [原文](https://arxiv.org/html/2611.38422v1)。Theorem A覆盖1632个惰素数的有限范围；曲线也不是本题两条。其原文明确不声称整个Sha有限。
3. C.-H. Kim, arXiv:2609.15328v2，[原站](https://arxiv.org/abs/2609.15328)，本轮从 [原稿镜像](https://arxiv.cnoctave.top/pdf/2609.15328) 核pp.1–2。全篇large image定义为模p表示满GL₂，Theorem1.1明确non-CM。这两条Gaussian CM曲线不满足。
4. [openai/math 当前目录](https://github.com/openai/math) 实际打开；原已列BSD类命中处于低Selmer余秩或变化twist族，本轮未见固定两条秩二原曲线的无限素集定理。

## 新的已刊邻近来源

- L. Marannino, Research in the Mathematical Sciences 13,70 (2026), [刊本](https://link.springer.com/article/10.1007/s40687-026-00651-w)。Assumption1.1(i),(v)、Definition3.30及Corollary3.34要求non-CM/big image，不能用于本题。
- H. Jia, Acta Arith.224 (2026),99–116, DOI10.4064/aa241210-23-10，[原稿](https://arxiv.org/pdf/2412.05867)。Theorem1控制固定有限分歧集中的变动反圆分有限阶角色；不处理本题平凡角色的通常主部。
- H. Li, R. Xu, J. Number Theory, DOI10.1016/j.jnt.2026.06.001，[原稿](https://arxiv.org/pdf/2502.12648)。TheoremA/Theorem1.1为固定p的反圆分塔高层MW秩增量，不能将非平凡高角色的结论放到底层。
- J. Newton, J. A. Thorne, *Adjoint Selmer groups of automorphic Galois representations of unitary type*, JEMS25 (2023),1919–1967，DOI10.4171/JEMS/1228；[刊本](https://ems.press/content/serial-article-files/32858?nt=1)，[作者稿](https://arxiv.org/pdf/1912.11265)。Theorem5.5(2)包含CM elliptic curve且CM域不在实基域的p圆分扩张；这是本会mixed Hom计算可直接使用的已刊输入，不是原E_d的Selmer秩上界。

## 本题使用界线

RH/Dirichlet GRH的指定五项Lean主定理不能改名为CM变权值的p进估值或原调节子非零。本会目前未以这些主定理作为新结果依赖。后续外部结果只按准确前件使用；未公认外部论证若要使用，须在本题补完整证明或核匹配且无额外公理的Lean主定理。
