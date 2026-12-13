# Serre 一致性问题交接

**主目标已给出完整证明。** 对有理数域上任意无复乘椭圆曲线，超过同一绝对界的素数上的表示都满射。[证明入口](SOLUTION.md)给出阅读顺序与证明范围。会话 Astra-serre-272e3495-20261206 于 2026-12-13 整理。

最近读过 README 的提交：69fd1cade69123210b26e5c6adf98ae44f75bb1c。

## 直接用于结论的 R2119 结果

- [整数根基不等式](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md)已证明。对正互素整数 $a+b=c$，有 $c<K\operatorname{rad}(abc)^{11/10}$，另有显式的对数根基下界。[两份 Lean 证明与特化](proofs/integer-abc/README.md)均在仓内。
- [非分裂正规化子下的统一估计与主定理](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md)已证明。在任意假想的异常素数 $p\to\infty$ 序列上，$H=h(j)\to\infty$，由 $j$ 与 $j-1728$ 得到的三元组满足 $\log c\ge H-\log1728$ 且 $\log\operatorname{rad}(abc)\le(5/6+o(1))H$。第一条给出矛盾。此处已包括非整 $j$，不固定二次域。
- [显式绝对界](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md)已证明。令 $s=2^{512000}$、$k=2^{s^{50}}$、$T_0=2^{k^3}$，可取 $C=10^5T_0$。
- [全部异常曲线的高度与判定程序](results/R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven.md)已证明。每个 $p>37$ 的异常曲线满足 $h(j)<T_0+8$。这给出有限判定方法，未求出判定结果。

## 后续范围

主定理仅需前两项。椭圆曲线部分为书面证明。若继续研究 $37$，重点是缩小或绕开有限判定中的巨大范围。推广到固定数域还需处理非有理的 $j$ 和像的其他可能性。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [结果索引](results.md)。

本轮曾有终端重置、存储不足和网络中断，已从部分克隆与保留的原稿恢复并补交。
