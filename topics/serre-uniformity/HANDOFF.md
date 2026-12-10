# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：65861f68c10218bc34e025fdf1c332a29fc1917b。

## 近期已证明

- **R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field**（已证明）：[完整证明](results/R2119-the-two-available-binary-rows-up-to-the-quadratic-scale-outside-the-gaussian-field.md)。R1947 任一可用行对全部 p 强制二标导子去 p 后 D′≫p/log³(2p)。非高斯 K 改为 D′≫p²/log⁶(2p)；小于 c p²/log⁴ 时只余 K=F 或 K 与 F 差高斯号，且 ξ 行不可能。非高斯不包含时，无符号条件已有 D′≫p^{3−ε}。

- **R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed**（已证明）：[完整证明](results/R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md)。二标符号域 F 的绝对判别式为 D。对 F(i) 上任一可实现的同时负号集，全部负号对应的原层深积 ≪D^{1/4+ε}；所有不含于 F(i) 的实际商域对应层深积 ≪D^{1/2+ε}。不限制极点数和高度。

- **R2119-two-symmetries-of-a-signed-cm-period-exclude-every-positive-prime-binary-discriminant-at-the-actual-4p-system**（已证明）：[完整证明](results/R2119-two-symmetries-of-a-signed-cm-period-exclude-every-positive-prime-binary-discriminant-at-the-actual-4p-system.md)。p≡5 mod 8 且 p>37 时，实际二标符号域的基本判别式绝不可能为正奇素数，对全部实际 K 及整、非整 J 均成立。两种约化对称使三判别式的带号 CM 周期除四为二进单位，给出实际 4p 系统同一真扭的非消失。

- **R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover**（已证明）：[完整证明](results/R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md)。p≡1 mod 4，−3p 的精确 9p² 层唯一指定 CM 共轭轨道，对三配对标记缺任何 p 旋转即 log den J≪p^{1+ε}，全支撑则同一维数 h 的因子在 L·Q(ζ₃,∛J) 上秩至少 h(p+1)/6。合并两同余类，非整 J 缺任一允许角即全部已达深度合积 N_*/p≪p^ε。

- **R2119-a-missing-gross-rotation-bounds-the-whole-denominator-almost-linearly-in-the-level**（已证明）：[完整证明](results/R2119-a-missing-gross-rotation-bounds-the-whole-denominator-almost-linearly-in-the-level.md)。p≡3 mod 4，同一 Gross 类群族只要缺少任一允许的阶 m≠4，即 log den J ≪_ε p^{1+ε}。逐极点投到约 √p 个不同加性标号，共用一个非零分圆范数。不限制 K、根号、极点数或 ω(p+1)。反之大分母迫使每一允许角在每个指定系统上出现。

- **R2119-the-remaining-bounded-coefficients-and-unconditional-separation-of-the-nine-cm-fields**（已证明）：[完整证明](results/R2119-the-remaining-bounded-coefficients-and-unconditional-separation-of-the-nine-cm-fields.md)。任一高斯或 Eisenstein 实达异常素数 p>37 即有效给其余商域的层合积 Q≪(2V)^40，无大层前提。R21 核实九域表全部比较，故同一非 CM 曲线上所有 p>37 的实际商域中，类数一者至多一个。

- **R2119-gaussian-eisenstein-depths-and-all-other-attained-normalizer-quotients**（已证明）：[完整证明](results/R2119-gaussian-eisenstein-depths-and-all-other-attained-normalizer-quotients.md)。同曲线上有一个足够大的高斯或 Eisenstein 层时，所有不同实际商域的层合积 Q 有效 ≪V^{1/2+ε}。高斯主积 P 时，删掉全部所选商域的系数素，外部根积仍 ≫(PQ)^{1/5−ε}；活跃时有更强幂界。

- **R2119-centered-ideal-character-sums-in-quartic-cm-fields-with-an-imaginary-quadratic-subfield**（已证明）：[完整证明](results/R2119-centered-ideal-character-sums-in-quartic-cm-fields-with-an-imaginary-quadratic-subfield.md)。含虚二次子域的固定四次 CM 域，除固定有界部分外无平方因子的真实理想导子 Q，任意有限阶非主角色在 X≥Q^{1/4+ε} 的光滑理想和有有效幂消去。允许分裂上一侧，给定相对判别式上界时一致。

## 当前缺口和工作文件

没有覆盖任意大二标导子和无可用行的全部情形。小导子分支的高斯域仍可能有三次接触。

转向不经过 R1947 两个符号行的共轭 CM 投影。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。连接中断及限流期间改用远端稀疏检出，现已恢复终端推送。
