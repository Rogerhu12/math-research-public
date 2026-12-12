# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7aaa151bba99d8339fc0b4bb087f24097c887721。

## 近期已证明

- [**R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors**](results/R2119-the-integral-hecke-action-on-the-two-centre-graph-by-moving-target-divisors.md) 已证明。对所有 p≡1 mod4，在两中心半稳定图上用 Weil 配对和普通 étale 商定向，沿超奇异路径移动整条 Hecke 除子，得到图循环格上的整数等式 T_l=(l/p)B_l，确定全部符号和单条路径坐标。

- [**R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change**](results/R2119-rank-zero-for-joint-dihedral-markings-by-real-quadratic-base-change.md) 已证明。对两个不同虚二次域的实际二面体标记，用实二次基变换及 Nekovář 定理证明四维张量的中心非零推出相应 Mordell–Weil 重数为零，允许共同分歧和非平凡中心。两个权一 theta 形式的乘积给充分检验。

- [**R2119-no-degree-system-and-an-exact-factor-count-for-full-normalizer-cohomology**](results/R2119-no-degree-system-and-an-exact-factor-count-for-full-normalizer-cohomology.md) 已证明。非分裂正规化子曲线的普通一阶上同调也没有次数特征系，因而与超奇异点模完全不交。计算模 p 置换系数的全部简单因子，首提升方向的谱只在一次出现的 A₁ 中贡献。

- [**R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets**](results/R2119-dyadic-class-separation-and-affine-rank-of-the-actual-bad-height-targets.md) 已证明。p≡1 mod8 时，将实际坏纤维的超奇异差识别为图 Jacobian 半周期，恢复模二图 Hecke 作用。实际二次 Chabauty 靶区分二类群平方比的逆序对，给 n/4 个仿射独立靶。p≡9 mod16 且 n≥8 时增强为 n/2 个仿射独立靶，其中 n 是 h(−4p) 的二部。

- [**R2119-independent-initial-rows-of-the-first-brackets-by-short-words-and-residues**](results/R2119-independent-initial-rows-of-the-first-brackets-by-short-words-and-residues.md) 已证明。互补一阶 Rankin–Cohen 括号的前 c√(p/log p) 个正 Fourier 系数行模 p 线性独立。用扩张图将有限域两条有理差分升级成有理微分的群上恒等式，再由留数跳点的间距导出矛盾。

- [**R2119-the-signed-denominator-character-and-the-odd-four-frame-parity-at-all-eisenstein-levels**](results/R2119-the-signed-denominator-character-and-the-odd-four-frame-parity-at-all-eisenstein-levels.md) 已证明。两符号域均为 Q(√−3) 时，规范化后所有已达层的线性比较角色之三次方恰为同一带符号的极点乘积的二次角色，只取阶为 2 模 4 的极点。由此无额外三次因子的四阶奇中心联合标记对任意分母、任意这些层均为负号。

- [**R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre**](results/R2119-hecke-separation-of-the-entire-normalizer-cohomology-from-the-special-fibre.md) 已证明。原非分裂正规化子曲线整个模 p 抛物上同调与超奇异点模相交至多次数特征系。杀惰性 CM 迹的 Hecke 角边若仅依赖特殊纤维，必全零。仿射情形再由首个提升方向的有限迹检验控制。

- [**R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional**](results/R2119-the-entire-complementary-bracket-span-and-one-odd-period-functional.md) 已证明。互补一阶括号张成整个权 p+3 尖点空间，等价于权 p−1 的单个 Bernoulli 偶周期向量循环生成，也等价于每个奇周期特征向量有指定线性泛函非零。给出逐特征系判据，不假设模 p 半单。

## 当前缺口和工作文件

环面谱坏项现可精确用 Brandt 矩阵计算。要分离有理分量仍需限制在真实 Heegner 谱，或证明足够多其他特征系有非零导数。

结合图作用和真实扭转后的简单零点，检验能否读出有理超奇异点的奇类群分量，及完整图上的高度等价类。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
