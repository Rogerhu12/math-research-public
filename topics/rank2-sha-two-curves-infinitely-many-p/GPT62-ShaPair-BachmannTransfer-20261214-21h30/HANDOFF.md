最近 API 读取 main（非 actual pull）：84689a44a9c9e63d7b64bcc88beb67bdf6449db5

# 交接：Bachmann 固定矩阵的算术接口审计（2026-12-14）

G1（两原曲线在通常 Q-Kummer 条件下无穷不同研究素数主部有限）和 G2（同一曲线几乎所有素数无 p-torsion，并处理有限例外）均未完成。没有新证明登记。只读旧目录。

文献增量见 [notes/literature-20261214.md](notes/literature-20261214.md)。重点是 Bachmann arXiv:2612.09531v1 的真正跨素数行列式，以及 Jaswal 2026-12-09 原文 Theorems 1.1, 1.2, 4.2 的量词。前者的 13 与 13.5 二次预算不能无损移植到只适用普通素数的 R32：若只取 p≡1 mod4，原下界常数减半为 27/4。若能在同一实际矩阵上做到清分母成本 13/2+o(1)，且复端 o(m²)，则原积分预算仍足够；但这个矩阵及其秩估计未构造。后者固定 p 的辅助 q 密度不证明无限 p，惰性 Hecke 值的逐层上界也不统一。没有把任一未公认外部稿作为黑盒。

旧 93e06dda R32/R33 及 BernoulliNative/CartierBernoulli/CartierTranscendence 接续：固定 f_d，整 Euler 逆与正规 Cartier 链仅在同一 p 给出结构；无条件低层亦超越，不能借此否定高层。真正下一步是对两原行在 G1 失败下推出 Bachmann 型的固定矩阵边界约简及正净预算（见 open），或完成原惰性 p 四位阈值。不得重复已关闭的换标记、局部有限测试或全局独立路线。

同步限制：本轮两库浅部分克隆均 DNS 失败，无 actual pull；公开/私有根规则和公开题面通过授权连接读取，QUEUE 与路线审计相应段落、母题 HANDOFF、93e06dda HANDOFF 与 R32 及上述三篇实际原文核读。没有遍历全部旧评论（新根规则19禁止全量；连接器不支持 since/GraphQL）。未全面核清其他并行会话最新结果、私库各 HANDOFF 及 R1082/R1084 全文。新根规则16要求 gpt-6.3-astra，当前无子代理调用接口，主线程做量词核查，未冒称独立审计。
