# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e94aff7700c345142c4c71c5a540807633656d2f。

## 近期已证明

- [**R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings**](results/R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md) 已证明。惰性一阶核强制 Gross 格与对偶格上的二次调和 theta 同时模 p 消失，后一个由无损 Fricke 迹降到 p/2+3 后作 Shimura 谱排除

- [**R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition**](results/R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition.md) 已证明。用 ker χ_M 的逐次最小负权基与对偶子空间的导子和，证明非立方近二次时正权实际二次域至少有五个线性无关

- [**R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections**](results/R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections.md) 已证明。正二进赋值中除至少十五的三倍数外，实际标记点模四必与五个指定 CM 截面之一重合，含野稳定子及赋值十二情形

- [**R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields**](results/R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields.md) 已证明。近二次时四个最大商域以外的层积≥T^(1/6+a)≥P^(1/48+a/8)，至少五个域各承担固定正权。用两组三字符导子预算与补符号切断四域集中。

- [**R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field**](results/R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field.md) 已证明。p≡1 mod 4 且模四重合而 p 顶点不同，奇类数 m 强制固定 HF 的二类秩≥2m/3−1。用二进非分歧倍点与惯性不变量的正合性。

- [**R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition**](results/R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md) 已证明。非立方近二次过渡时 T≥P^(1/8+ε)。用四循环跳变迫三循环卷积立方根的尾密度≤1，再用有符号三次 Hecke 核的正原函数作定量微分比较。

- [**R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure**](results/R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure.md) 已证明。非立方二次过渡迫八面体正级数的归一化极限在 0 有质量 m≥1/2。四循环素数的对数加权密度在 1 前一段为零，右极限为 1/(2m)，且在 (0,1−log_H T² 的极限) 消失。

- [**R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower**](results/R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) 已证明。p≡3 mod 4 两有理源模四重合且 p 顶点不同，在指定块迫大量严格二面体 Selmer 类与固定扩张的二类群线性秩。二进普通时自动与 −7 或 −28 的 CM 源模四重合。

## 当前缺口和工作文件

双格消失尚未推出系数 f 为零，需要从退化处的混合项反演或控制原格的 p 进可除性

用对偶格在分歧二次序的迹及乘子关系分离修正项，再检验一阶角方向是否仍可能消失

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
