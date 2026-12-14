# GPT62-ShaPair-DoubleVandermonde-20261214-b83e

G1/G2 未完成：原 E137/E219 在 Q 通常 Kummer 下无穷多个不同 p 至少一条主部有限；然后同一条曲线余有限 p 的 Sha[p]=0 及有限例外。题面、QUEUE 不改。

文献增量（2026-12-14）：复核 Jaswal 作者公开论文页及作者首页（https://manvirjaswal.github.io/papers/congruent-rank-two/，12月9日，DOI 10.5281/zenodo.24993588），仍为逐素比较及 E34 有限表；复核 arXiv:2611.38422（Chang–Xiao，11月28日）与 2609.08431（Banwait）摘要范围，不提供原无限非零。沿用 MomentVandermonde HANDOFF 明确的 Hexagon/Zenodo/openai/math 检索范围。未独立复证这些未公认外论，本轮不使用它们。未完成完整新文献和 Lean 穷尽核查。

本轮实际读公私根、公题 README、93e06dda HANDOFF/GAPS/R5、前会 MomentVandermonde R1 和 BernoulliNative R1、CartierBernoulli R1，私库 MT R88；读取全部当前匹配开放 issue 正文（#84,#121,#86,#53,#52,#55,#16,#17,#14）。根19要求最近评论，连接器只有从第一页全读，故未调用。私库 QUEUE 及所有同行最新 HANDOFF 未能全部读取，先权不保证。没有可用的 6.3 Astra 独立子代理或 GraphQL；根模型规则已更新为 6.3 Astra、effort 自定。两库原生部分 clone 尝试均 DNS 失败，无 actual pull，按根8/17用小文本连接器。

研究接 f7645ffaf2c39301e474c798637ef99cbe5626c1 的固定真实矩阵：不再调试连续权的常数，证明任意不同正偶权下独立 moment-interpolation ambient 的精确半 factorial 主预算上限（可达），并加入同一实际原行、同一 tame 的 dilation 列的 h(b) 分差，保留实际 Euler 误差，得到额外列 Vandermonde 和可控 row factorial 损失。完整证明已提交 d8fe58674b5f354a4f8591a426fcff607eb1c2a6，见 [R1](results/R1-double-vandermonde-and-sharp-ambient-budget.md)。任意权的 ambient 保证估值上限为 H/2+O(W)（H=Σlog(n_i!)、W=Σn_i），连续正偶权实际达到主项；双失败额外项 o(H)。真实同型同 tame dilation 列的新分差保 Euler 误差，额外保证至少 max(0,C_p−L_p)，其中 C_p 计 h(b) 的列碰撞、L_p 为 row factorial loss。小 grid 的总额外项 O(m²)，尚不足主预算。所需旧 R32 算术输入仍按原范围继承，不是本轮独立算术证明。

下一步：必须利用原行特殊耦合或精确 arch cancellation；仅更换权、加行或以局部最优子式替代固定矩阵不足。G1/G2 尚未缩短至已证。

最近读过的公开提交（API，不是 actual pull）：58301a04e693d73298f9024d3c57fe877002acf9
