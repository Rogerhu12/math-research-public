# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：400c5bdec6258a9a8eb5bc920739cfd2161901e2。

## 近期已证明

- [**R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue**](results/R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue.md) 已证明。单个原域 D，层积≥D^δ，归一化 L 值趋零。二挠号异域时 dU 超任意 D 幂，同域时 U 与实际首脱层极点根基 V_{m−1} 的乘积超任意幂，整 j 时同域仅付正分子 U

- [**R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue**](results/R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md) 已证明。归一化二次 L 值趋零且最小负层积是导子 D 的固定正幂以上时，所有异号实际域判别式都超任意 D 幂，含有界系数。非立方时 T 也超任意幂，后者仅需限制 M 上的负层积

- [**R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value**](results/R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) 已证明。归一化 L(1,λ) 趋零时，含该二次域的任意有界次多项式判别式 Galois 扩张，在每个固定正幂窗的 Frobenius 倒数质量恰按负陪集均匀分布。无高维 Artin 全纯假设

- [**R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue**](results/R2119-a-fourth-power-for-the-ternary-radical-alone-at-a-small-normalized-quadratic-residue.md) 已证明。非立方 j，任意实际符号乘积在 M 上非平凡，log D=O(log W) 且归一化 L 值趋零或 (1−β)log D→0 时，T 单独超过 W^(4+b)。任意大 D 给显式 A log A 损失

- [**R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales**](results/R2119-a-linear-logarithmic-profile-at-all-but-boundedly-many-dyadic-scales.md) 已证明。实际增强乘积指数 θ≥1/4+ξ 时，除有界个二倍尺度外，归一化 log|L| 在任意固定圆盘上接近 b(−Re z)₊，零点沿虚轴密度 b/(2π)，2θ−1/2+cξ≤b≤1/4。上端还可改成因子差分阈值

- [**R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol**](results/R2119-the-odd-period-obstruction-is-a-ramified-quadratic-central-symbol.md) 已证明。权 p−1 奇周期上的唯一互补括号障碍恰为导子 p 二次扭中央符号经 T_p 逆变换。显式公式 𝒟(λ)=2(−1)^(h−1)L(T_p P) 在整个模 p 格成立

- [**R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power**](results/R2119-many-nonreal-zeros-at-every-scale-above-the-enhanced-quarter-power.md) 已证明。实际增强乘积 P≥D^(1/4+ξ) 迫每个 C/log D≤r≤1/8 上至少 cr log D 个计重非实零点，ar≤|Imρ|≤r 且 1−Reρ<η|Imρ|，η 任意固定。也排除距离 1 为 o(1/log D) 的实零点

- [**R2119-a-second-dyadic-test-from-four-blocks-of-p-lines**](results/R2119-a-second-dyadic-test-from-four-blocks-of-p-lines.md) 已证明。p≡7 mod 8 在 2 可扭好超奇异且 p 在导子二非高斯块时，若无相应严格类，两个相邻半块的模四坐标须等于给定 CM 迹，所有角色共用一次交换。用同一惰性元的平方区分列

## 当前缺口和工作文件

二挠同号时首脱层极点或三次分子可能承担任意大分歧，异号二挠域本身也可很大

用实际其他旋转号与行列式排除近实零点在多个域上同时生成的可能性

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
