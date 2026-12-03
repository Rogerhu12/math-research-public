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


## 19:57 UTC 增量：有限层原矩与真实筛族

- [Ohshita II, arXiv:1710.04568](https://arxiv.org/pdf/1710.04568)，根核3.9、5.6、5.1及(6)：有限–奇异关系在literal N=1可用；直接由逆极限高Fitting等式降到任意N=1需另证，R25补篇提供独立双角色Chebotarev/互反证明。
- [Bley, Doc.Math.11 (2006), Th4.2/Cor4.3](https://ftp.gwdg.de/pub/EMIS/journals/DMJDMV/vol-11/04.pdf)；[BKS, Doc.Math.21 (2016), (24)/Th5.14/Th7.5](https://ems.press/content/serial-article-files/26320?nt=1)；[Bullach–Macías Castillo, MPCPS179 (2025), Lem2.3](https://doi.org/10.1017/S0305004125000283)；[Bullach–Hofer, Doc.Math.28 (2023), Ex2.3(c)](https://ems.press/content/serial-article-files/28566?nt=1)。逐项核CM split条件、真实Robert单位、finite complex与derived下降；root/global分别核用于R25的实际标记和剩余类jet。
- Fuchs–Hsu–Rickards–Schindler–Stange, *Primes represented by shifted quadratic forms: on primitivity and congruence classes*, Acta Arith.222 (2026),371–391，[刊本记录](https://doi.org/10.4064/aa250502-24-10)、[作者原文](https://arxiv.org/pdf/2504.20289)。根核§3.1定义及Prop3.8，其下界确计squarefree（除2、3）的primitive shifted values。取A=1,B=4,f=x²+y²与任意固定相容AP，给R26所用实际辅助族；没有用未公认GRH推广。
- 新检索复见Banwait/Chang–Xiao的逐素与有限表，未见覆盖本题的定理。Wills 2509.13641的固定p扩域定理有p整除约化群阶前件；Ramakrishnan 2407.20468的ordinary global symbol结果是absolute层。这些不替代原compact或无限研究素量词，未作为R25/R26证明输入。
