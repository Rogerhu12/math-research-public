# 开工文献核查：2026-12-03

只记录实际核对范围；未找到覆盖本题目标的完整外部证明，不声称文献已穷尽。已登记仓库结果可直接引用；未公认外部论证若使用须在本课题完整证明。

## 1. CM与逐素算法

J. Coates, Z. Liang, R. Sujatha, The Tate–Shafarevich group for elliptic curves with complex multiplication, J. Algebra 322 (2009), 657–674，[原文](https://arxiv.org/pdf/0901.3832)，DOI 10.1016/j.jalgebra.2009.04.039。Thm2.2保好分裂、排除$w\alpha(E)$及秩奇偶条件，$g=\operatorname{rank}E(\mathbf Q)$ 时 $v_p(c_p^+)<g+2$ 给CM域主群有限。等于$g$加非异常和$p\nmid6$才给零。本题rank2不必把阈值加强为2。

同作者 Part II, Milan J. Math.78 (2010),395–416，[原文](https://arxiv.org/pdf/1005.4206)。Thm1.1给随$p$增长的界，Thm1.3为五条$y^2=x^3-Dx$、$D=-14,17,-33,-34,-39$、好分裂$p<30000$。不含本题参数。

W. Stein, C. Wuthrich, Algorithms for the arithmetic of elliptic curves using Iwasawa theory, Math.Comp.82(2013),1757–1792，[作者PDF](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf)，DOI10.1090/S0025-5718-2012-02649-4。Thm6.1的等号阶判据含高度非退化和主群有限；Algorithm11.1不证明跨$p$成功。§3起的非CM满像假设不能移除。

## 2. Banwait及Lean真实范围

Barinder S.Banwait,[arXiv:2609.08431v1](https://arxiv.org/html/2609.08431v1),2026-09-08，ThmA/3.8、B/6.7为单素二阶系数判据。§1.1、§13仍留横向无限性。

实读[formalisation/README](https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/README.md)与[Interface/Global.lean](https://github.com/BarinderBanwait/rank2sha/blob/main/formalisation/FinShaRank2/Interface/Global.lean)，后者blob6b47130f6f876f9870fc6422a0282239c6eca0b5。prop_consequence/prop_dictionary带 H:ClassicalInputs；dataAt供应analytic/Selmer/Iwasawa/height/Katz接口，并未构造实际通常Sha。另固定torsSqOverTam=1与p%4=1；B的解析等价分支未完整形式化。本轮没有重跑lake/comparator，无额外axiom的参数化证明不消除未实例化假设。

## 3. 近期文章

Kim，[arXiv:2609.15328v2](https://arxiv.org/html/2609.15328v2)，2026-10-24，Thm1.1明确非CM、满模$p$像，超奇异另要求半稳定。本题不适用。检查[aghitza/kurihara_numbers](https://github.com/aghitza/kurihara_numbers)为较早计算程序，不是本题证明。

Chang–Xiao，[arXiv:2611.38422v1](https://arxiv.org/html/2611.38422v1)，2026-11-28。ThmA对正号39曲线1632个超奇异素数，Prop3.5为plus二次系数单位判据，ThmB合并已有输入仍限$p<30000$。§1.4、10明列限制，程序在ancillary files。[aiXiv:2612.00091](https://aixiv.online/abs/2612.00091)仅第三方索引，非arXiv新版。

F.Castella，Generalised Kato classes on CM elliptic curves of rank2，当前2026-02-13[作者稿](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)，主页列AJM to appear。ThmB/6.3.1以原$\kappa_p\ne0$推V-Selmer维二；无穷辅助特征是固定$p$后的选择。旧Kato-cm.pdf编号不混用。

M.Calonge Fabregat，[arXiv:2611.09192v1](https://arxiv.org/html/2611.09192v1)，2026-11-06。§9.1–9.3区分结构恒等式、辅助假设、数值证据；$q_p=q_\infty\in\mathbf Q$明列猜想，5520对模$p^3$不是证明。数据DOI10.5281/zenodo.23982770直接获取失败，未读内容不作输入。

## 4. 指定平台

- Hexagon：搜索Shafarevich/rank-two CM/137 219；[2612.00109v1](https://hexagonmath.org/2612.00109v1)要求$L(E,1)\ne0$，研究循环扩域固定群，网页声明未专家审查，不能用于本题秩二原群。
- Zenodo：搜索两参数及CM/Sha；[23102070](https://zenodo.org/records/23102070)元数据保留三个开放环节且正文受限。未获取档案不视作已读。
- 作者GitHub：Banwait接口已实读，Kim相关代码已核；Chang–Xiao无独立作者仓库链接，未将未经验证的同名账号当来源。
- [openai/math](https://github.com/openai/math)及[overview.tex](https://github.com/openai/math/blob/main/overview.tex)：002要求某$q$完整Selmer余秩≤1；006处理变动二次扭密度，都不覆盖固定秩二曲线对。

## 5. 新增已刊类群输入

D.De,D.Majumdar,S.Mondal，Relative p-class groups and p-Selmer groups，Journal of Pure and Applied Algebra230(4)(2026),108222，DOI10.1016/j.jpaa.2026.108222。[原文v1§2](https://arxiv.org/html/2412.13022v1#S2) Thms2.3/2.4与Prop2.7给指定除点域类群multiplicity与通常有限层Selmer的关系；[出版页](https://www.sciencedirect.com/science/article/abs/pii/S0022404926000538)。其对象随$p$变化，无水平上界。本会话新同场及全深推导与原刊假设分别列证。

用户允许的TomasOrtega/RH固定提交尚未用于本会话证明；若用则核对Main.lean精确陈述与公理。

## 2026-12-03增量：BLV反圆分主猜想的实际适用范围

亲读[Bertolini–Longo–Venerucci, arXiv:2306.17784v2](https://arxiv.org/pdf/2306.17784)，2026-02-05，§1 pp.2–3，Hypothesis 1.1(3)要求G_Q在E[p]上的表示满GL₂(F_p)。本题四条Gaussian CM曲线的像在Cartan正规化子内，p≥5时不满GL₂，故不能由其Th A–C直接得到原τ的界。另原CM基域K=Q(i)与E的导子在2共同分歧，不满足介绍中(N,disc K)=1。换辅助虚二次域不消除G_Q满像失败。该文inert局部Th5.2采用BKO原局部结果；本会R42已保留相同已知局部输入。刊本DOI：[10.1007/s00208-026-03381-0](https://doi.org/10.1007/s00208-026-03381-0)。这项增量未提供无穷研究p的结论。


## Agboola：已刊两变量 Katz 值公式（2026-12-03续核）

已全文核对引言及Theorems A–E：A. Agboola, On values of the Katz two-variable p-adic L-function, Annales mathématiques du Québec，2026-05-21，[出版社原文](https://link.springer.com/article/10.1007/s40316-026-00273-2)。Theorem A要求完整restricted regulator非零；B的localization无限可给两轴零阶差，但零阶识别仍需所述调节子；D明示相应Katz值非零，原rank2中心不满足；E亦有简单零点和对应值/调节子的非零假设。该已发表结果没有取消本题原中心的非消失缺口。
