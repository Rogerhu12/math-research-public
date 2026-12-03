# Polo–Rivero 的 irregular Eisenstein 退化：本题接口核查

2026-12-03，专职全局审计。实际读取 Javier Polo、Óscar Rivero，*Irregular weight-one Eisenstein series and Euler systems*，[arXiv:2611.17210v1](https://arxiv.org/html/2611.17210v1)（2026-11-12），特别引言、§7.5、§8.1–8.5；[PDF](https://arxiv.org/pdf/2611.17210v1)。没有把该新预印本作为本题未证外部论证的黑箱。

Theorem A 的新结论是共同本原导子条件下的 compact modular-symbol 因子化。它不自动辨认 open cohomology 的周期，也不自动给 Euler-system 类在 irregular 点的规则特化。

§8 的两个退化点明确是全局可约的 `f=E1(1,εK)` 与 `h=E1(ψ1,ψ2)`；第三条 cusp 家族保留。Prop. 8.2 假设 enlarged Selmer 在分式域秩一及指定 triple-product 函数非零。Prop. 8.4 另保留第二点的规则特化、局部商两分量的兼容、tame 条件与 global regulator 注入性。Th. 8.7 合并为带两个 period、Atkin–Lehner、Euler 因子的加权 BF/Kato/diagonal 等式，且先在剩余家族分式域成立。§8.1 明确先要在模块中合法特化，不能把一个 meromorphic 等式直接代入。

Remark 7.12 明确指出两个 Katz 标量相等不够识别两条全球上同调线。Remark 8.9 亦未把 (1,1,1) 当作同一经典 diagonal→circular-unit 比较。

因此，这一结果不直接适用于 #16 R18/R19 的不可约权一 theta 形式两条 CM 分支，也未补上固定经典 BF 单位与原 Robert 低 jets 之间的提升。若尝试另行引入 Eisenstein 路线，必须逐项证明上述特化、局部及注入性前件；不能据摘要把这些前件删掉。当前 G0 不变。

查重范围：本次完整母题树 4508 项、当前双曲线树 139 项未定位此编号；本地已取的 639 份母题 Markdown 与现有本会文献稿中未检得该编号。此为明确检索范围，不声称已经通读全部 4508 项。母题已登记的 `notes/2026-11-27-fixed-highest-line-and-coprime-beilinson-flach-input.md` 核的是 Alonso–Omil-Pazos–Rivero 已刊 IMRN 2026 rnag236，保留互素 tame levels、rank-one 和非零前件；其原 j0 最高字符对象与本题不同。
