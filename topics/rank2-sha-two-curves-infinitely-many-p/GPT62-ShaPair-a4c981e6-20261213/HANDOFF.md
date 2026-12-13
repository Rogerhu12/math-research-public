# GPT62-ShaPair-a4c981e6-20261213 — 交接

G1、G2 均未完成。原曲线 E137、E219、Q 上 usual Kummer 条件及完成量词不变。本会只研究原有符号 Robert 矩的阶乘归一化 Hankel 行列式，不以参考矩、辅助域或有限 p 取代原目标。

## 文献增量
- 2026-12-09 Jaswal, [rank-two congruent-number curves](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf), [Hexagon 2612.00903v1](https://hexagonmath.org/2612.00903v1), DOI 10.5281/zenodo.24993588。核正文定理 1.1–1.3：逐 p 的辅助 q 判据、惯性处有限层界及 E34 有限范围；未给原两条曲线无穷不同 p 的结论。Hexagon 标示未人工审核，不作为无证明黑盒。
- 增量检索 arXiv、发表资料、Hexagon、Zenodo、作者公开站点、openai/math；此前 Banwait 2609.08431、Chang–Xiao 2611.38422 的逐素数/有限范围限制仍未见解除；openai/math 所见低 corank 0/1 结果不覆盖原秩二目标。不是穷尽文献证明；未调用新 Lean 结论。
- 核读 053b R6、0a6e7b2c R1、7e34c1af R1、5a31e8f2 R1、4f18c7e2 R1；承接其原矩与原 measure 输入，不重做 raw all-tame 预算。检索相关开放 issue 正文与 Hankel 关键词，未见本会下列两项相同结论，但最新评论先权仍待补核。

## 本会已证
- [R1](results/R1-critical-height-mixed-normalized-Hankel.md)，1579abc59e6a2b2f4aeb20dc5e4e940575770854：原有理阶乘归一化混合 Hankel 子式可取连续行及 O(N) 列移位、任意两曲线列数配比且非零；同一子式清分母后 log|QΔ|=O(N²)。惯性处 D^p≡0 给 floor(n/p) 整除，复 Gaussian 极点 Cauchy–Binet 支付首项高度，属一微分关系给线性零估计。raw all-tame 首项整除不能再原样叠加。
- [R2](results/R2-optimal-carry-entrywise-depth-budget.md)，7e727afaf330cc44f96f343c96bb6532ffeeacd9：对最优阶乘匹配，所有已知平凡驯分支逐项深度由 0 提至 4 的总清分母收益仅 O(N√L+L log(L+2))=O(N^{3/2})（L=O(N)）。大素数处精确 carry 多项式最高系数控制实际归一化子式首位；保留真实原矩，下一步应攻其集体高位相消，而非再次计数逐项零。

## 下一入口
见 open.md。优先在同一有界移位非零子式上，证明 G1 失败特有的集体整除预算超过 O(N²)，或得到足够锐的二阶常数/更低高度；勿把 raw Vandermonde、普适 carry 或已知逐项深度重复计入。无新增成功研究素数。

## 执行限制
两库原生部分克隆及远端重试均因 github.com DNS 解析失败；本轮没有 actual pull 或原生 README diff。通过授权连接读取两库当前根 README、题 README、相关 QUEUE 行与必要证明；QUEUE/题面及旧目录未改。API 观察的研究起点公库 d585fff3dec2f928fc57f475bcf219dccac992f1，私库 39860c3e63f763b32b1f6e2d4acd69c046399bee（不是 pull）。当前根规则子代理改为 gpt-6.3-astra；本环境无子代理调度、无 recent-only GraphQL 评论读取接口，故未做独立全局代理审计，全部私库 HANDOFF、R1082/R1084 原文及最新评论先权尚未穷尽。按根规则小文本接口保全完整证明，不冒记 native 成功。
