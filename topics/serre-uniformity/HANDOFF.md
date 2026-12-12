# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：575384521e87a374163c69d304885c50e9e3d17d。

## 近期已证明

- [**R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point**](results/R2119-the-joint-image-at-every-attained-normalizer-level-over-any-complementary-point.md) 已证明。只要有一个充分大异常素数，则所有达到的非裂正规化子素数幂层（包括小素数）在阿贝尔闭包和任一互素本原点之上同时给出完整范数一群。各单点域的最大阿贝尔子域恰为范数角色域。全部大素数的完整塔也同时保留各自在阿贝尔闭包上的像。

- [**R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime**](results/R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md) 已证明。存在绝对常数 B。若有理非 CM 曲线有一枚超过 B 的非满素数，则在每一个正整数 n 的所有本原挠点上同时传递，不论 j 是否有分母。每个单点域、横坐标域和循环子群域均达到最大次数。证明在同一真实尖以投影交项的精确平均排除所有辅助层失败。

- [**R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character**](results/R2119-no-primitive-auxiliary-frequency-at-a-true-pole-with-any-even-central-character.md) 已证明。固定 m>1，非整 j 的大异常素数迫使原 Galois 像在每个真实 Tate 标架下所有偶中心的 m 阶本原协向量不变函数，其仿射本原加法 Fourier 系数精确为零。采用对偶标记，使中心与模曲线上的钻石算子相符。

- [**R2119-every-fixed-auxiliary-nebentypus-with-a-prescribed-even-principal-pair**](results/R2119-every-fixed-auxiliary-nebentypus-with-a-prescribed-even-principal-pair.md) 已证明。对任意固定 m>1、任意模 m 的偶角色 χ（可非本原），每个充分大素数 p 的每个正则偶主系都在某个精确级 t p²、t|m、中心为 χ 的解析秩零新形式上出现。全 m 标记的首频因此能带非平凡标量角色。证明只用两个尖的 Mellin 积分。

- [**R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower**](results/R2119-precision-two-at-every-transverse-depth-in-the-original-point-tower.md) 已证明。任意好超奇异短式的系数模 p² 同时确定所有深度 n≥2、所有 [m]P_n+R（R 为 p 挠点）的横向坐标差比值及相容判别式函数的 p-Hilbert 符号。非本原倍数由加法缺陷恒等式和奇数次 Cartier 化到同一权二消失。

- [**R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels**](results/R2119-an-absolute-cutoff-for-all-primitive-torsion-transitivity-including-even-levels.md) 已证明。对每条有理非 CM 曲线，任意分母，所有按整除关系极小的本原挠点不传递次数皆有绝对上界，包括偶数和任意重数。给任一已传递的层添入任意个充分大素数及其幂，仍然传递。

- [**R2119-one-steinberg-place-and-every-even-product-of-principal-types**](results/R2119-one-steinberg-place-and-every-even-product-of-principal-types.md) 已证明。任意奇无平方 M>1 的各个指定正则主系，局部符号乘积为正。再指定任意互素素数 s（含 2,3）为乘法约化型。sM 充分大时，精确级 sM² 上必有 W_s=−1 且中心非零的新形式。第二尖的误差为 O_ε((sM)^{−1/2+ε})。

- [**R2119-precision-two-for-all-transverse-hilbert-symbols-at-level-p-squared**](results/R2119-precision-two-for-all-transverse-hilbert-symbols-at-level-p-squared.md) 已证明。好超奇异短式上，p² 阶点加任意 p 挠偏移的所有坐标差比值及相容判别式函数的 p-Hilbert 符号，仅依赖方程模 p²。关键残数由两次 Cartier 化为全级一权二形式，故为零。

## 当前缺口和工作文件

完整互补分点域与一个互补点域仍有区别。尤其小素数的额外层可能通过共同可解商与某些大素数纠缠。全阶向量传递本身不排除孤立大素数。

分析所有阶传递后的完整互补塔及跨素数分歧的实际二次角色。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
