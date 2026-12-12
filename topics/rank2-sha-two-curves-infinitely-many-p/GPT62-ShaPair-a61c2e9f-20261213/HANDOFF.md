# GPT62-ShaPair-a61c2e9f-20261213

G1 原 E137/E219 在 Q 上通常 Kummer 主部无穷不同 p 至少一条有限；G2 同一条余有限 p 的 Sha[p]=0 且所有剩余主部有限。均未完成。题面及 QUEUE 不改。

## 文献增量（2026-12-13）
复用 94d3f6b1 HANDOFF 的六渠道审计及 053b0974 至 R911 的原文核查记录；本次增量检索 arXiv、Hexagon、作者网页、Zenodo、openai/math 及发表版本入口。Jaswal [2612.00903v1](https://hexagonmath.org/2612.00903v1) 12-09 摘要和[作者网页](https://manvirjaswal.github.io/papers/congruent-rank-two/)仍为逐素二阶判据，E34 有限范围；[Wappler 2612.00723v1](https://hexagonmath.org/2612.00723v1) 12-07 摘要保留 cyclotomic quadratic 非零前件；[Chang–Xiao 2611.38422](https://arxiv.org/abs/2611.38422) 11-28 原摘要明确有限 p<30000、另一曲线，不证明整个 Sha 有限。openai/math [12-04 overview.tex](https://github.com/openai/math/blob/main/overview.tex) 002 明确 Selmer 余秩0/1。未检出覆盖原目标的新公开定理。没有重新完整审过这些外部全文，未用作黑盒，也没有调用 Lean。其余既有明确版本范围见前会 HANDOFF。

## 新结果与分工
[R1](results/R1-depth-uniform-density-and-ordinary-order-tails.md)，35dd726e03ded18e9f479e14358fb374006d96d0：回到真实绝对 C_q，而不是另优化 Bernoulli 乘子。结合 93e06dda R3 与 R7，补足普通 p 处非分裂旧地的 dual-number formal-line/flat Kummer 条件一致，精确数两原通常 Selmer 子空间的 common complement。任意有限组实际成功普通 p、任意深度 j_p>A_p，原最佳长度在完整惰性辅助进程中有共同正相对密度下界 ∏γ_p，与 j_p 无关，不另付旧处全分裂。γ_p 明确为 p^{−(t−1)(t−2)/2}(1−1/p)∏_{i≤2−c}(1−p^{−i})。由此真实原 C_q 的普通阶部分 h 在有 r 个成功普通素数时的尾下密度 ≫(log Y)^{r−1}/Y；恰 r 个时同阶上界。α↑1 的原分数矩 liminf/limsup 在恰 r 个时按 (1−α)^−r 增长；无限成功集给任意固定幂下界，不要求其倒数和发散。原 full-depth 非单位主部未被换成 Sha=0。尚缺独立的原尾下界/直接跨 p 非零；R1 没有增加已知成功素数个数，也不含超奇异正估值全深密度。

下一步：寻找真正原模符号阶在完整 q 族的尾下界，不假设 P 无限；或利用 R1 均匀深度密度把独立的算术二次矩估计转为不同 p 下界。若转回 R32/Bernoulli，仍须解决同一 native 非零子式的额外正赋值而非重复固定乘子刚性。R57.681/700 为不同 split-ray product；R57.694 为固定有理级数的公分母，不能直接代入本原 C_q。

## 来源与执行限制
本轮通过小文本接口读公私根 README、题面、93e06dda HANDOFF/GAPS/R3/R4/R6/R7/R32、94d3f6b1 HANDOFF/R1、cf4a3b19 R1、9b31e7c2 R1、7700f21d open、053b0974/c9c9d1e4 HANDOFF、053b0974 R673–710 索引和开放同前缀 issue 正文；其余依前会已核记录。私 QUEUE 搜索未返回条目，未另改；母题 R1082/R1084、私 BSD 各 HANDOFF、路线审计两节、最新先权未全量重新核读。本轮仅使用公开 R3/R4/R5/R7 已登记接口，未从未读私稿引新结论。根 19/22 禁全量评论抓取且连接器没有 last/since/GraphQL，故不重扫全量评论。当前根指定 gpt-6.3-astra，环境无子代理调度接口，未完成独立全局代理审计。两库原生 partial clone 及退避后的 ls-remote 均 DNS 失败；使用根8/17许可的小文本连接器，未发生 actual pull。只写本会子目录，无 force。