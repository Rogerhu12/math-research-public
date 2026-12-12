# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6462cc127b9b67494ec1d67fb5496cadd0dcc454。

## 近期已证明

- [**R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections**](results/R2119-supersingular-dyadic-contacts-with-five-canonical-rational-sections.md) 已证明。正二进赋值中除至少十五的三倍数外，实际标记点模四必与五个指定 CM 截面之一重合，含野稳定子及赋值十二情形

- [**R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields**](results/R2119-a-sixth-of-the-ternary-log-conductor-below-the-four-largest-fields.md) 已证明。近二次时四个最大商域以外的层积≥T^(1/6+a)≥P^(1/48+a/8)，至少五个域各承担固定正权。用两组三字符导子预算与补符号切断四域集中。

- [**R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field**](results/R2119-dyadic-contacts-when-two-ramifies-in-the-dihedral-field.md) 已证明。p≡1 mod 4 且模四重合而 p 顶点不同，奇类数 m 强制固定 HF 的二类秩≥2m/3−1。用二进非分歧倍点与惯性不变量的正合性。

- [**R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition**](results/R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md) 已证明。非立方近二次过渡时 T≥P^(1/8+ε)。用四循环跳变迫三循环卷积立方根的尾密度≤1，再用有符号三次 Hecke 核的正原函数作定量微分比较。

- [**R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure**](results/R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure.md) 已证明。非立方二次过渡迫八面体正级数的归一化极限在 0 有质量 m≥1/2。四循环素数的对数加权密度在 1 前一段为零，右极限为 1/(2m)，且在 (0,1−log_H T² 的极限) 消失。

- [**R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower**](results/R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) 已证明。p≡3 mod 4 两有理源模四重合且 p 顶点不同，在指定块迫大量严格二面体 Selmer 类与固定扩张的二类群线性秩。二进普通时自动与 −7 或 −28 的 CM 源模四重合。

- [**R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs**](results/R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs.md) 已证明。任一单符号权 2p+3/2 尖点形式，可经匹配二次符号的一元 theta 与 Cartier 单射到整权 p+1，超奇异值给出精确公式。尤其任一非平方 d 可测惰性核。

- [**R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition**](results/R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md) 已证明。非立方近二次时所有实际字段数绝对有界，至少四个各有 P^c 总层，M 必由大字段奇乘积给出。q≤T^(6/7+c) 的非零真迹在删去坏支撑后迫所有符号全正。

## 当前缺口和工作文件

模四接触现覆盖所有非极深二进整支，仍需排除严格类群成分或同一顶点，另有深三倍数与极点

在无稳定子的深三倍数分支按 Frobenius 对合固定的标记分析可用的特殊除子，并追查类群在 p 的分歧

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
