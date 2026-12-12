# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5e8cd30ec6fc1818b30bbce98eba65dc145d7a48。

## 近期已证明

- [**R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor**](results/R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md) 已证明。若另一原非裂素数 r≥5 在原大素数 p 的 Cartan 域中分歧，且去 r 后的判别式小于 (pr)^{1/2−η}，则 j 必整。更一般地控制多素数的实际外号乘积。无需各二次域相同，也无需实二次关系。

- [**R2119-a-single-matrix-transfer-for-the-entire-transverse-smoothed-symbol**](results/R2119-a-single-matrix-transfer-for-the-entire-transverse-smoothed-symbol.md) 已证明。在椭圆曲线平方上，用一张行列式为 p 幂的矩阵推前 Sharifi–Venkatesh 的基本边，得到到任一较低层的整系数转移公式。横向 p 挠偏移的所有平滑符号在任意深度逐值自动为零，不仅其上同调类为零。

- [**R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point**](results/R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md) 已证明。只要有一个充分大异常素数，则所有达到的非裂正规化子素数幂层（包括小素数）在阿贝尔闭包和任一互素本原点之上同时给出完整范数一群。各单点域的最大阿贝尔子域恰为范数角色域。全部大素数的完整塔也同时保留各自在阿贝尔闭包上的像。

- [**R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime**](results/R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md) 已证明。存在绝对常数 B。若有理非 CM 曲线有一枚超过 B 的非满素数，则在每一个正整数 n 的所有本原挠点上同时传递，不论 j 是否有分母。每个单点域、横坐标域和循环子群域均达到最大次数。证明在同一真实尖以投影交项的精确平均排除所有辅助层失败。

- [**R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character**](results/R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character.md) 已证明。固定 m>1，非整 j 的大异常素数迫使原 Galois 像在每个真实 Tate 标架下所有偶中心的 m 阶本原协向量不变函数，其仿射本原加法 Fourier 系数精确为零。采用对偶标记，使中心与模曲线上的钻石算子相符。

- [**R2119-every-fixed-auxiliary-nebentypus-with-a-prescribed-even-principal-pair**](results/R2119-every-fixed-auxiliary-nebentypus-with-a-prescribed-even-principal-pair.md) 已证明。对任意固定 m>1、任意模 m 的偶角色 χ（可非本原），每个充分大素数 p 的每个正则偶主系都在某个精确级 t p²、t|m、中心为 χ 的解析秩零新形式上出现。全 m 标记的首频因此能带非平凡标量角色。证明只用两个尖的 Mellin 积分。

- [**R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower**](results/R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower.md) 已证明。任意好超奇异短式的系数模 p² 同时确定所有深度 n≥2、所有 [m]P_n+R（R 为 p 挠点）的横向坐标差比值及相容判别式函数的 p-Hilbert 符号。非本原倍数由加法缺陷恒等式和奇数次 Cartier 化到同一权二消失。

- [**R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels**](results/R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels.md) 已证明。对每条有理非 CM 曲线，任意分母，所有按整除关系极小的本原挠点不传递次数皆有绝对上界，包括偶数和任意重数。给任一已传递的层添入任意个充分大素数及其幂，仍然传递。

## 当前缺口和工作文件

无交叉分歧或去掉交叉素数后的导子过大时仍须寻找新限制。孤立大素数上的单个外号在自身素数处未分歧。

把此实际导子条件与全阶传递和完整塔的交域计算结合，寻找变化外号能够强制的分歧。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
