# 文献状态（2026-12-05）

状态：文献范围核查，非原无限素数命题的证明。

| 来源 | 本次核对的范围 |
|---|---|
| Banwait, arXiv:2609.08431v1, Theorems A/B, §§1.2–1.4 | 秩二CM逐素二阶单位判据；regulator单位本身不推出Sha消失。 |
| Coates–Liang–Sujatha I/II, J.Algebra322(2009), Milan J.Math.78(2010), arXiv:0901.3832 / 1005.4206v2 | 随p增长的余秩界、逐素特殊值判据和有限表。 |
| Stein–Wuthrich, Math.Comp.82(2013),1757–1792 | 逐素严格计算算法；有限范围不能代替无穷性。 |
| Chang–Xiao, arXiv:2611.38422v1 | y²=x³+39x, p<30000；明确未证整个Sha有限。 |
| Kim, arXiv:2609.15328v2, §1 / Thm1.1 | 正文non-CM和large-image排除本题两曲线。 |
| Castella, arXiv:2204.09608v3, Thms B/C | B需原广义Kato类非零；C自身假设通常主部有限。 |

原文链接：
https://arxiv.org/html/2609.08431v1
https://arxiv.org/pdf/0901.3832
https://arxiv.org/pdf/1005.4206
https://wstein.org/papers/mcom2649-iwasawa-alg.pdf
https://arxiv.org/html/2611.38422v1
https://arxiv.org/html/2609.15328v2
https://arxiv.org/html/2204.09608v3

Banwait作者仓库 https://github.com/BarinderBanwait/rank2sha 的主定理接收 ClassicalInputs。计算和第三项Hecke比较不全在形式化范围；本轮未执行其本地Lean编译，不能声称无假设的完整算术认证。

openai/math及其 https://raw.githubusercontent.com/openai/math/main/CONTENTS.md 已检。002以完整Selmer余秩≤1为前提，006为变化二次扭密度；由Kummer单射，本题完整Selmer余秩≥2。

Castella作者页 https://web.math.ucsb.edu/~castella/ 的Darmon.pdf、Kurihara.pdf、GKC-IMC.pdf保留满像、有限性或原类非零前件。Hexagon搜索Shafarevich/BSD/Selmer/rank two并核 https://hexagonmath.org/2612.00036v1，其变化扭族order25类和解析rank0输入不覆盖本题。Zenodo https://zenodo.org/records/23102070 、https://zenodo.org/records/23130789 自陈开放障碍或不证明BSD，未作为新数学输入。

作者身份只按论文/主页链接确认；Chang–Xiao可确认程序是arXiv ancillary files，不把同名GitHub用户当作者。指定TomasOrtega/RH的五个主定理范围复用旧记录，本轮暂未调用。

新增实际研究文献：Dasgupta–Khan, *Upper bounds for analytic ranks of elliptic curves over cyclotomic fields*, IMRN2025 rnaf137, Thm1.2，https://arxiv.org/html/2502.19566v1 ，提供高阶字符的复非零，仍不提供原二次增广项。Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Asian J.Math.21(2017),721–774，https://web.math.princeton.edu/~shouwu/publications/cn.pdf ，用于原dyadic toric模型，未以辅助曲线秩替换原问题。

未检得覆盖结论不等于证明不存在这样的文献；实际采用未公认外部论证时仍须在课题内给完整证明。
