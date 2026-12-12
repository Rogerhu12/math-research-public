# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：acc0591fadab5d4296d2770cd270a59fdf49ada3。

## 近期已证明

- [**R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition**](results/R2119-an-explicit-eighth-power-for-the-ternary-radical-at-transition.md) 已证明。非立方近二次过渡时 T≥P^(1/8+ε)。用四循环跳变迫三循环卷积立方根的尾密度≤1，再用有符号三次 Hecke 核的正原函数作定量微分比较。

- [**R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure**](results/R2119-a-forced-gap-and-a-jump-in-the-four-cycle-prime-measure.md) 已证明。非立方二次过渡迫八面体正级数的归一化极限在 0 有质量 m≥1/2。四循环素数的对数加权密度在 1 前一段为零，右极限为 1/(2m)，且在 (0,1−log_H T² 的极限) 消失。

- [**R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower**](results/R2119-dyadic-contacts-force-strict-dihedral-classes-in-a-fixed-tower.md) 已证明。p≡3 mod 4 两有理源模四重合且 p 顶点不同，在指定块迫大量严格二面体 Selmer 类与固定扩张的二类群线性秩。二进普通时自动与 −7 或 −28 的 CM 源模四重合。

- [**R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs**](results/R2119-a-unary-theta-and-cartier-test-for-both-angular-trace-signs.md) 已证明。任一单符号权 2p+3/2 尖点形式，可经匹配二次符号的一元 theta 与 Cartier 单射到整权 p+1，超奇异值给出精确公式。尤其任一非平方 d 可测惰性核。

- [**R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition**](results/R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md) 已证明。非立方近二次时所有实际字段数绝对有界，至少四个各有 P^c 总层，M 必由大字段奇乘积给出。q≤T^(6/7+c) 的非零真迹在删去坏支撑后迫所有符号全正。

- [**R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign**](results/R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md) 已证明。非立方二次过渡时删去所有 M=Q(√−3) 层后，M 必为其余至少三个实际商域的奇乘积，其他非平凡组合导子≥T^(5/7+a)，非恒等负层积≥T^(3/7+a)。前三组之外仍有 P^a 总权。

- [**R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition**](results/R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md) 已证明。非立方 VT=P^(2+o(1)) 迫所有实际商域生成的群中有非平凡二次字符的导子 P^o(1)，允许无界秩。用三循环乘积作正下界，仅对非主项求和。

- [**R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold**](results/R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) 已证明。任意非立方 j 的三循环素数平方自由乘积，在 T²≤H^u 的每个固定窗 (H^u,H^v) 都有固定正倒数质量，可删多项式支撑。用极限支撑最小元上的圆周加法。

## 当前缺口和工作文件

尚余 1/8<log_P T<1 的可能范围。要联结符号码距离与更精确的三循环质量或排除四循环跳变。

研究最小负号权、判别式和临界三次核的联合限制，并继续二进严格上同调。 磁盘写满中断拉取，已恢复工作区并重试。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
