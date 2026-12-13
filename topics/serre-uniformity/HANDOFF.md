# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：21cebe544e833b1777ce2307adaca2ade824a9e7。

## 近期已证明

- [**R2119-one-calibration-for-all-dyadic-sources-in-the-conductor-two-block**](results/R2119-one-calibration-for-all-dyadic-sources-in-the-conductor-two-block.md) 已证明。p≡7 mod 8 在 2 扭好超奇异，若严格类为零，导子二块的全部三列必按 eχ(a) 比例变化，高斯点全零。至多 log₃h 个 CM 迹即可统一校准

- [**R2119-simultaneous-support-of-a-small-value-on-actual-coefficient-pairs**](results/R2119-simultaneous-support-of-a-small-value-on-actual-coefficient-pairs.md) 已证明。有实际偶号 λ=χ₁χ₂、Wλ≥X^ν 且 Dλ 多项式时，每个多项式系数对的两行列式正核必须包含小归一化值的角色。两域各有两系数即无此退化，一域有两系数则另一域被钉住

- [**R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors**](results/R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors.md) 已证明。退化号 ψ 的理想范数在秩三域的每个 ψ 正类上，指数超过 max(a/2,b/4) 即有满指数素数，a 为 ψ 导子指数、b 为其余三对最大和。双行列式临界时 a 仅余 0、1

- [**R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold**](results/R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md) 已证明。双行列式的四次临界序列上，三个辅助号中恰有一个归一化 L 值趋零，其余六个非主号（含原乘积号）趋一。辅助值有正下界则四次幂严格增强

- [**R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff**](results/R2119-continuous-convolutions-beyond-the-largest-individual-burgess-cutoff.md) 已证明。秩 m≥3 多二次域任意非恒等 g，令 H 为在 g 取负的角色导子积。若正列非主归一化 L 值有正下界，g 的素数在 H^δ 至 H^(1/4−δ) 有固定正质量。竖线平移比和两个 L² 因子给出最大单项支撑以后连续性

- [**R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue**](results/R2119-the-two-division-sign-and-the-first-escaping-dyadic-level-at-small-normalized-residue.md) 已证明。单个原域 D，层积≥D^δ，归一化 L 值趋零。二挠号异域时 dU 超任意 D 幂，同域时 U 与实际首脱层极点根基 V_{m−1} 的乘积超任意幂，整 j 时同域仅付正分子 U

- [**R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue**](results/R2119-superpolynomial-separation-of-every-other-actual-field-at-small-normalized-residue.md) 已证明。归一化二次 L 值趋零且最小负层积是导子 D 的固定正幂以上时，所有异号实际域判别式都超任意 D 幂，含有界系数。非立方时 T 也超任意幂，后者仅需限制 M 上的负层积

- [**R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value**](results/R2119-all-frobenius-classes-at-a-vanishing-normalized-quadratic-value.md) 已证明。归一化 L(1,λ) 趋零时，含该二次域的任意有界次多项式判别式 Galois 扩张，在每个固定正幂窗的 Frobenius 倒数质量恰按负陪集均匀分布。无高维 Artin 全纯假设

## 当前缺口和工作文件

相邻两列是否真带来独立约束须在同一个 2 进特殊纤维上验证

取权一 theta 形式沿整提升的一阶项，直接在模四上比较各列

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
