# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5072a7d1fabbaa669a270c047c7362d6b72ef322。

## 近期已证明

- [**R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue**](results/R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md) 已证明。归一化二次 L 值趋零且最小负层积是导子 D 的固定正幂以上时，所有异号实际域判别式都超任意 D 幂，含有界系数。非立方时 T 也超任意幂，后者仅需限制 M 上的负层积

- [**R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value**](results/R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) 已证明。归一化 L(1,λ) 趋零时，含该二次域的任意有界次多项式判别式 Galois 扩张，在每个固定正幂窗的 Frobenius 倒数质量恰按负陪集均匀分布。无高维 Artin 全纯假设

- [**R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue**](results/R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md) 已证明。非立方 j，任意实际符号乘积在 M 上非平凡，log D=O(log W) 且归一化 L 值趋零或 (1−β)log D→0 时，T 单独超过 W^(4+b)。任意大 D 给显式 A log A 损失

- [**R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales**](results/R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales.md) 已证明。实际增强乘积指数 θ≥1/4+ξ 时，除有界个二倍尺度外，归一化 log|L| 在任意固定圆盘上接近 b(−Re z)₊，零点沿虚轴密度 b/(2π)，2θ−1/2+cξ≤b≤1/4。上端还可改成因子差分阈值

- [**R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol**](results/R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol.md) 已证明。权 p−1 奇周期上的唯一互补括号障碍恰为导子 p 二次扭中央符号经 T_p 逆变换。显式公式 𝒟(λ)=2(−1)^(h−1)L(T_p P) 在整个模 p 格成立

- [**R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power**](results/R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md) 已证明。实际增强乘积 P≥D^(1/4+ξ) 迫每个 C/log D≤r≤1/8 上至少 cr log D 个计重非实零点，ar≤|Imρ|≤r 且 1−Reρ<η|Imρ|，η 任意固定。也排除距离 1 为 o(1/log D) 的实零点

- [**R2119-a-second-dyadic-test-from-four-blocks-of-p-lines**](results/R2119-a-second-dyadic-test-from-four-blocks-of-p-lines.md) 已证明。p≡7 mod 8 在 2 可扭好超奇异且 p 在导子二非高斯块时，若无相应严格类，两个相邻半块的模四坐标须等于给定 CM 迹，所有角色共用一次交换。用同一惰性元的平方区分列

- [**R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction**](results/R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md) 已证明。全部权 p−1/2 的 tame plus 测试精确等价于权 p/2 的分歧 Shimura 测试。证明两权均可提升、U_p 互换，额外整权导数分量的留数和自动消失

## 当前缺口和工作文件

仍可能只有一个实际商域，且实际高度、三次分歧和分母都无界

对二挠、首脱层和负陪集行列式条件继续去掉多项式判别式代价

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
