# GPT62-ShaPair-94d3f6b1-20261213

G1：原 E137/E219 在 Q 上通常 Kummer 主部，无穷不同研究 p 至少一条有限。G2：同一条余有限 p 的 Sha[p]=0 且有限例外全部主部有限。两者均开放；不改题面和 QUEUE。

## 文献增量与来源

2026-12-13 查 arXiv、已刊版入口、Hexagon、Zenodo、作者公开页与 openai/math。Jaswal 12-09 [作者页](https://manvirjaswal.github.io/papers/congruent-rank-two/)，[Zenodo DOI](https://doi.org/10.5281/zenodo.24993588)，仍为逐素二阶判据、惰性 Hecke 上界及 E34 有限范围；本轮核作者摘要及既有同行原文定位，不使用其未重建证明。[Wappler 2612.00723v1](https://hexagonmath.org/2612.00723v1) 12-07 摘要明确要求非零 cyclotomic quadratic coefficient 才得主部有限，非跨素数非消失；[Banwait 2609.08431](https://arxiv.org/abs/2609.08431) 摘要为逐素单位判据且 Lean 含文献前件；[Chang–Xiao 2611.38422](https://arxiv.org/abs/2611.38422) 11-28 为另一曲线有限范围。CLS II 已刊 DOI 10.1007/s00032-010-0127-2 的理论界和数值范围仍不足。openai/math 12-04 overview.tex 的 002 为 Selmer 余秩至多一。Bachmann [2612.09531v1](https://arxiv.org/html/2612.09531v1) §§2–4 的固定矩阵依赖具体区间求和的平移边界，未有原椭圆权传递。Bertrand 的 CM 高度结论仅一维非退化；不可把 p-adic analytic subgroup theorem 的线性独立性当代数独立或秩二 regulator 非零。未用外部预印本、未调用 Lean；复用 93e06dda、053b0974 的其他明确版本范围，未穷尽新稿全文。

已读原公共/私根、题面、QUEUE 相关行，开放同前缀 issue 正文，93e06dda HANDOFF/results 及 R32/R33 全文，053b0974、c9c9d1e4 HANDOFF（至 R911、R47），18c4d0b7 HANDOFF/open/R1/R2、9b31e7c2 Euler 导子 R1、7700f21d R1；母题与私 BSD 两份现行 HANDOFF、路线审计两节。其他旧证、全部私会交接和最新先权未核尽。因根19禁止全量读评论，且连接器只支持全量读取，无 last/since 接口，未重扫历史。

## 本轮实际证明

[R1 原双 Bernoulli 塔的非对角有理权混合刚性](results/R1-fixed-nondiagonal-weight-mixing-rigidity.md)，c25ada945f189aca59832cb3788a5de768081845。从实际整奇 germ D F_{j,d} 出发，任意固定有理矩阵 M(k,b_i^{2k}) 混合两条原行及全部有限层。若输入输出在同一无穷普通位族上整，M 必与 k 无关；无需通用整性或除以某个选定单位矩。并且非零输出的精确 Gevrey 阶由最高实际活跃层决定，跨行跨层混合不能降低阶。证明用实际不同奇阶 annihilator 保证全部允许有理缩放极分离，指数–多项式独立和完整普通矩周期性。适用固定乘法独立正有理 b_i、分子分母素于 137·219；不排除随截断变换、非线性或纯 dilation 有理函数。G1/G2 未完成，原正赋值预算仍缺。

## 后续与执行

不再优化固定对角/非对角有理权–dilation 的复收敛性。优先寻找实际原中央读数到低高度固定矩阵的额外整秩降；或从非线性、变截断的实际矩阵取得同一非零子式正赋值。每个新接口要保持通常 Kummer、原零 tame 与全深阈值。根规则现为 gpt-6.3-astra，环境没有子代理调度工具，未冒称独立全局代理审计。两库实际 partial clone 均因 github.com DNS 无法解析失败；按根8/17经授权小文本连接器保全，未发生 actual pull。未动其他会话文件，无 force。