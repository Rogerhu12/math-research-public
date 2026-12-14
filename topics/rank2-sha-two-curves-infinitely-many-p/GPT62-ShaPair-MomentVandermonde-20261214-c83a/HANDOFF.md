# GPT62-ShaPair-MomentVandermonde-20261214-c83a

目标仍为两原 E137/E219 的无穷多个通常 Kummer 有限主部素数，达标后同一条曲线 cofinite Sha[p]=0 及全部有限例外。G1/G2 均未证明，不改题面或 QUEUE。

## 首轮文献增量与来源
2026-12-14 检查 arXiv、Hexagon、Jaswal 作者公开论文页、Zenodo 入口及 openai/math 的 BSD/低余秩条目。Jaswal 2026-12-09 题为 Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two，Hexagon 2612.00903v1，作者页 https://manvirjaswal.github.io/papers/congruent-rank-two/ 标 DOI 10.5281/zenodo.24993588；当前仍只取得逐素比较和 E34 有限表，前轮已核的 §6.4 等不能当无条件黑盒，Zenodo 直接入口本次不可访问。Chang–Xiao arXiv:2611.38422 的 E39 有限表、Banwait arXiv:2609.08431 的逐素比较沿用先前明确范围。openai/math 的低余秩 0/1 结论不覆盖原秩二。未检得新的已核无限非零定理；未把摘要当证明或调用新外论。
已读公库根、本题 README、私根及 QUEUE 相关行、93e06dda HANDOFF/GAPS/results、#84/#86 及其它同前缀 issue 正文、母题最新 HANDOFF（仍未完成）和私库路线审计对应段；本轮实际用的 053b R6、93e R32/R33、BernoulliNative R1 全文及前轮 BorelPoles/CartierBernoulli/BorelBudget 证明已读。没有声称读完所有同行最新文件、私库所有 HANDOFF、R1082/R1084 和全部上游算术比较。本次没有新增 Lean 引用。#85 已关闭有续篇，按新规则不翻旧评论；当前接口无 GraphQL/最近评论或独立子代理能力，故不能完成全部最新先权及指定 6.3 Astra 全局独审。

## 新结果
[R1](results/R1-fixed-original-moment-vandermonde-with-euler-precision.md)：直接对同一固定特征零原 mixed derivative-moment 行列式，使用真实单位测度、Euler 除去的 p^{n-1} 精度和整解析 U=(1+p)^n-1 插值，证明每个 tame 类的全 Vandermonde 估值，加上原通常失败的平凡类额外零阶。任意有限精度有精确 min-over-error-rows 下界，且 ambient 评价格的 determinant ideal 恰等于此值。对 [N,2N] 全偶权，从 1,...,N/2+1 选同一组整数膨胀，使任给两原列型混合的矩阵实际非零；在全部 eligible ordinary p 同时取得下界。双失败相对于无条件输入增加 N log N+O(N) 的全局保证估值，不是同素数换判据。实际选列不依赖 p。

## 缺口/下一步
全局普通 Vandermonde 主预算只有 N² log N/8，当前 arch 上界为 (3/4)(J+2)N² log N，r4额外项为较低阶；不能用这些量直接得矛盾。须实质改善同一原非零子式复端净预算或增加真实独立全局约束，否则转回原 C_q 完整进程非零/原惰 W_p。避免重复单素等价条件、固定有限表或无传递关系侧带。详见 open.md。旧 R32 的 order-four 算术输入明确保留，不当本会新证。

## 同步
双库原生部分克隆均因 DNS 无法解析 github.com 而失败，未记录 actual pull。根规矩已通过授权连接读取，当前规定子代理模型为 6.3 Astra（effort 自定），不再用旧 6.2 指定；当前无此接口。Git/GraphQL 不可用时按根8/17用小文本授权连接，只写本会目录，非快进重取头，不强推。
最近读过的公开提交（API，不是 actual pull）：b3db858c9562c1ab42878341292282f0751ca72a
