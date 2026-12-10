# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：adfbd9794f81aef0a4ced0a602fb768fb69e6318。

## 近期已证明

- **R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant**（已证明）：[完整证明](results/R2119-the-squareclass-of-the-actual-gaussian-quartic-target-at-small-binary-discriminant.md)。p≡11 mod 24 且 K=I，二标导子去 p 后 ≤p^{1−ε}，实际高斯四次靶参数 b 的平方类只能是 ±1 或 ±disc F；p 在 F 歧只余后两类。反向二挠差异还钉死普通约化自同态环的二部。

- **R2119-the-three-halves-scale-by-dual-conics-and-two-cosets-at-each-discriminant**（已证明）：[完整证明](results/R2119-the-three-halves-scale-by-dual-conics-and-two-cosets-at-each-discriminant.md)。固定 d,w 的离实双范数方程在所有剩余方向上 N(H)/H ≪ p^ε(p^{-1/3}+(H/p^{3/2})^{2/3})。对偶截面的每个非零判别式只给两个陪集，配合三元锥界达到 H≤p^{3/2−ε}。

- **R2119-a-rational-oldform-at-the-sole-pole-of-a-true-elliptic-cm-comparison**（已证明）：[完整证明](results/R2119-a-rational-oldform-at-the-sole-pole-of-a-true-elliptic-cm-comparison.md)。若二扭后整 W 层与固定有理 CM 椭圆曲线真同构且 CM 参照在 p 好超奇异，分母根积有效 ≫W²。唯一极点两种分裂型均允许。

- **R2119-ramified-binary-cm-periods-for-the-negative-discriminants-minus-four-d-and-minus-eight**（已证明）：[完整证明](results/R2119-ramified-binary-cm-periods-for-the-negative-discriminants-minus-four-d-and-minus-eight.md)。p≡5 mod 8 的实际带号 4p Steinberg 系统，在真极或高斯接触触发降层时排除二标判别式 −8 和 −4d（d 为正素判别式且 (d/p)=−1）。二进局部角色与取向相消。

- **R2119-a-pole-free-odd-witness-for-a-single-actual-normalizer-coefficient**（已证明）：[完整证明](results/R2119-a-pole-free-odd-witness-for-a-single-actual-normalizer-coefficient.md)。不含于 F(i) 的单个实际商域，若 n 是分母素因子数，层深 W 有效 ≤2²²(1+n)²√D。以高斯整数基在非平凡射线类内同时避开全部极点。

- **R2119-the-four-thirds-scale-for-two-norms-by-primitive-directions-on-isotropic-slices**（已证明）：[完整证明](results/R2119-the-four-thirds-scale-for-two-norms-by-primitive-directions-on-isotropic-slices.md)。任意模 p 方向、任意变动类代表范数 w，离实生成元双范数方程的点数 ≪p^ε(√w H/√p+wH²/p^{4/3}+dwH²/p^{3/2})。特别把固定域中心权的绝对误差从略高于 p 推到 p^{4/3−ε}。

- **R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field**（已证明）：[完整证明](results/R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field.md)。R1947 任一可用行对全部 p 强制二标导子去 p 后 D′≫p/log³(2p)。非高斯 K 改为 D′≫p²/log⁶(2p)；小于 c p²/log⁴ 时只余 K=F 或 K 与 F 差高斯号，且 ξ 行不可能。非高斯不包含时，无符号条件已有 D′≫p^{3−ε}。

- **R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed**（已证明）：[完整证明](results/R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md)。二标符号域 F 的绝对判别式为 D。对 F(i) 上任一可实现的同时负号集，全部负号对应的原层深积 ≪D^{1/4+ε}；所有不含于 F(i) 的实际商域对应层深积 ≪D^{1/2+ε}。不限制极点数和高度。

## 当前缺口和工作文件

正三次接触活跃时尚需控制原曲线与这个同一四次靶的三次差。

在高斯小支上合并共轭 CM 投影与高度下界。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端恢复后再次离线，使用远端稀疏检出续推。
