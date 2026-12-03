# 全局增量：原配对、HT 非零与经典 BF 单位

本稿只更新真正剩余的接口；各会话的提交号须随其实际发表状态保留。G0 仍未解决：要在无穷多个研究 p 上排除两个通常 Selmer 余秩同时至少 4。

## 已发表的新对象与其准确边界

| 来源 | 已付的实际结论 | 仍需的桥或非消失 |
| --- | --- | --- |
| #14 R35，`a9d023e97bffcb9ac740a79b44e8add12211466c` | 两个规定进程内每个充分大 p，原未 tame 扭的权一符号在真实首商的 Hodge–Tate 坐标上有非零 Cauchy trace S；S/M 的误差估值至少 p−O(p/log p)。 | 这个 S 使用全 Tate 基、固定 cusp divisor 与 coefficient vector。原 R27 Iθ 是 level-zero Gross–Hopkins / Gauss–Manin frame 中的 primitive。R35 亦算出换 Gaussian 基但固定 μ 后 S′/M≈p，故裸 trace 无法直接相认。需完整端点、符号向量和 Hodge-line 变换恒等式，不能只说两套 period 都来自同一曲线。 |
| #16 R20，`ae5d6d4883df351b9574925e21040c19eab80a2d` | 两原 Robert 单位在真正互为 Tate 对偶的扭曲上给二变量 Iwasawa–Tate 配对 P；ord P≥s137+s219−1。 | 无穷 p 上任一总次数≤6的真实系数非零即可。不能用单源类本身非零或原交叉单位非零代替这个系数。 |
| #16 R21，`d4091469ab7712ca7164af261a93dcaef7eba5f9` | P 的全部总次数≤6的 mod p 系数是原点 O 的指定单留数，保留 Δ 投影、原两角色、p 次和与 tame 常数的 Artin–Schreier 读数。 | 尚无所列留数在无穷 p 非零。反圆分轴整体为零；应关注包含圆分法向的真实项。Cartier 降幂后的 p-jet 是所得微分的 jet，不能偷换成原函数的固定低阶 jet。 |
| #17 R17，`7f579583206481e97ec8093aed075130ebed45b3` | 同一原 U=ε^(−15360) 的全局 β=s∪κ(U) 在 J=Q(√−30003) 的分裂素准确非零；在同一 rank4 表示的 I-CM 支上阻碍 U 一阶提升，而 J-CM 支上 U 是固定直因子并可全阶提升。 | 需证明两原坏 jets / 原 BSV D 阶≥4 迫**同一个 U**沿 I 支发生该特定提升。两个不同支各有一个类，不足以保证其差可拼接或给此提升。 |

## 本会新增来源及待审计算

1. 已登记 [R18](../results/R18-original-beilinson-flach-intersection-and-cross-unit.md)：pair 代理给出原 f137 与其 χ30003 扭曲的经典 Siegel-unit BF 高 Chow 交叉 b，并证明固定有理正规化 b⁰=qU，q∈Q×显式。因此 b⁰ 的 Kummer 杯积等于 qβ，付了一个具名经典 BF 来源。稿末明确：Dasgupta 的这项交叉使用 Hecke 图对应，不是未知 Selmer 向量；并已按 KLZ Th. 8.1.3(b) 精算该普通素集合上标准大 BF 母点的两个稳定化零因子，也没有从原单源 Robert 的高阶消失推出该经典交叉的特定整提升。这个差别仍是 G0 的实质缺口。

2. `r18-mw-translate-full-double-index.md`：mellin 代理算出原 A=R137、B=R219 的 MW 平移端点和完整 Besser 双指标。端点线性项为 −ℓ(P)log U，但完整指标中它精确抵消；完整指标首项是固定代数非零 c4 给出的 −(4/5)c4 z^5。这里 z 是几何 MW 平移，不是 BSV 的 anticyclotomic 权变量。不能把几何五阶当成 R20 总阶≤6或 R18 D 阶≤3。稿中 Somekawa reciprocity 也明确表明单独的两对数乘积不下降为 proper K2 调节子。

## 文献审计增量

telaviv/p-adic-log-products 固定 Lean 提交及其 StrongSix 依赖已完成全部 128 文件源码与主 imports 的审计，实物只有 Ga^d0×Gm^d1；没有把 #16 mixed heights 化成 toric Ltilde 的 reduction。作者记录的标准公理清单与本会静态检查分开；未声称独立重新构建。对原 norm-one U，σlog U=±log U，亦不满足其一般乘积主定理的独立假设。

Polo–Rivero arXiv:2611.17210v1 §8 的双 Eisenstein 退化只在两个全局可约 Eisenstein 特化上陈述，保留规则特化、局部图兼容、enlarged Selmer rank one 和指定大函数非零假设；不是本题不可约权一 theta 形式两条 CM 支上的自动类粘合。

私库 R2070（`c24a58bfb3376573736861b2b2f4bb556750d140`）已全读：`topics/bsd-selmer-to-analytic-rank/results/R2070-all-odd-split-good-CM-primes-and-the-mother-usual-Selmer-Fitting-ideal.md`。它把 R2064 的同一最小导子 Robert 字与原 Artin 行 d_h 直接送进母 usual Sel_{p^h}(E/Q) 对偶的 Fitt_i，覆盖所有奇分裂好 CM 素；非零即给 s≤i。它仍没有低字非零供应。后续若真的把原 BF/U 接到那个指定字，可以引用该完整母群接口；单有 b⁰=qU 不满足该字定义。

## 工作优先级

已有对象比较应直接复用。当前值得集中的实际缺口是：原 Iθ 的无穷 p 非零（包括完整 HT→GH 比较）；原二变量 P 的六阶以内圆分法向系数的无穷 p 非零；或从原坏 jets 到同一经典 BF/U 沿 I 支提升的相对互反律。完成任一条必须回到已付通常群比较；新的函数恒等、不同参数中的固定非零导数或单独的真类存在不能自动替代它。
