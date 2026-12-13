# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：21922cf721d0519344ce62928e6087d434032ddd。

## 近期已证明

- [**R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors**](results/R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors.md) 已证明。退化号 ψ 的理想范数在秩三域的每个 ψ 正类上，指数超过 max(a/2,b/4) 即有满指数素数，a 为 ψ 导子指数、b 为其余三对最大和。双行列式临界时 a 仅余 0、1

- [**R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold**](results/R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md) 已证明。双行列式的四次临界序列上，三个辅助号中恰有一个归一化 L 值趋零，其余六个非主号（含原乘积号）趋一。辅助值有正下界则四次幂严格增强

- [**R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff**](results/R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff.md) 已证明。秩 m≥3 多二次域任意非恒等 g，令 H 为在 g 取负的角色导子积。若正列非主归一化 L 值有正下界，g 的素数在 H^δ 至 H^(1/4−δ) 有固定正质量。竖线平移比和两个 L² 因子给出最大单项支撑以后连续性

- [**R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue**](results/R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue.md) 已证明。单个原域 D，层积≥D^δ，归一化 L 值趋零。二挠号异域时 dU 超任意 D 幂，同域时 U 与实际首脱层极点根基 V_{m−1} 的乘积超任意幂，整 j 时同域仅付正分子 U

- [**R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue**](results/R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md) 已证明。归一化二次 L 值趋零且最小负层积是导子 D 的固定正幂以上时，所有异号实际域判别式都超任意 D 幂，含有界系数。非立方时 T 也超任意幂，后者仅需限制 M 上的负层积

- [**R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value**](results/R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) 已证明。归一化 L(1,λ) 趋零时，含该二次域的任意有界次多项式判别式 Galois 扩张，在每个固定正幂窗的 Frobenius 倒数质量恰按负陪集均匀分布。无高维 Artin 全纯假设

- [**R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue**](results/R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md) 已证明。非立方 j，任意实际符号乘积在 M 上非平凡，log D=O(log W) 且归一化 L 值趋零或 (1−β)log D→0 时，T 单独超过 W^(4+b)。任意大 D 给显式 A log A 损失

- [**R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales**](results/R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales.md) 已证明。实际增强乘积指数 θ≥1/4+ξ 时，除有界个二倍尺度外，归一化 log|L| 在任意固定圆盘上接近 b(−Re z)₊，零点沿虚轴密度 b/(2π)，2θ−1/2+cξ≤b≤1/4。上端还可改成因子差分阈值

## 当前缺口和工作文件

a=1 时余因子恰在 Burgess 界下，a=0 时必有两个几乎全导子的扭

利用各系数两两配对时目标正核的交集，消除有多个小系数的退化支

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
