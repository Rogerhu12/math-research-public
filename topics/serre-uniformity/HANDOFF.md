# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6f656643ea972b8004967fd02f81d9fa0b3f8f8b。

## 近期已证明

- [**R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient**](results/R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md) 已证明。在任意实际 Cartan 深度 n，原点一旦有真极点，每个 p 处匹配的野超尖点新形式在指定联合嵌入的实际角特征中都有非零 Mordell–Weil 分量。适用 p^{4n} 及 4p^{4n} 二挠符号型，不限判别式、极点素数和分母深度。靠有限型互异、最优商饱和与分点域无挠处理 q=2p^n+1 的边界。

- [**R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field**](results/R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field.md) 已证明。对任意实际 Cartan 深度 n、任意真极点 q，原 2p^{2n} 分点域不含 q 次单位根域。由 p 处野超尖点惯性在模 q 下保持绝对不可约，所有匹配深度新形式的有理商在该分点域上均无 q 阶挠。包括 q=2p^n+1 且极点深度恰为 p^n 的边界。

- [**R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit**](results/R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md) 已证明。任意实际 Cartan 深度 n，在模 p^{2n} 的 Cartan 线性部分上有匹配特征。其导出超尖点型在每一条有序尖点的幺幂作用下各原始加法频率重数一，匹配直线恰占模 p^n 的一个可逆剩余类。归一化投影的首项系数为 1/p^n，其余非零系数之比为单位根。真极点处野角阶也精确确定。

- [**R2119-density-one-rare-true-poles-uniformly-over-every-prescribed-subpower-range-of-fields**](results/R2119-density-one-rare-true-poles-uniformly-over-every-prescribed-subpower-range-of-fields.md) 已证明。在 p≡3 模四的相对密度一素数层，对任意预定 p^{o(1)} 判别式范围和二处分歧、二挠符号相消的所有实际 Cartan 域，必须有奇深真极点落在相对任何可解 Frobenius 条件密度 ≤exp(−p^{1/√loglog p}) 的同一集合。无小阶同余例外。固定少量层损失可改用固定正幂的判别式和指数。

- [**R2119-a-five-term-identity-and-the-period-of-the-paired-binary-sums**](results/R2119-a-five-term-identity-and-the-period-of-the-paired-binary-sums.md) 已证明。模二双有限和的乘法自相关满足五项恒等式。只要自相关非零，全部双非零特征的阶的最小公倍数 d 满足 d⁴≫p 及 d³R≫p，其中 R 是双非零特征个数。对 p≡3 模四的相对密度一素数，存在满足二处非平凡和双非零条件、阶大于 p^{1/√loglog p} 的特征。

- [**R2119-a-uniform-physical-rank-bound-at-true-poles-for-moving-fields-and-every-large-principal-order**](results/R2119-a-uniform-physical-rank-bound-at-true-poles-for-moving-fields-and-every-large-principal-order.md) 已证明。非整 j、二处不分裂的变化 Cartan 域，在二挠标记匹配和奇导子局部同为二次或三次时，任取大阶主系列标号 m 及可删因子乘积 Q，只要 m>(2DQ)^C·2^{ω(p−1)+ω(p+1)}τ(p+1)，其余导子必须击中 ≥p/(2DQ)^C 条复线。所有 p 同余类均可，C 绝对，允许三处野导子。含双有限和与三处剩余不可约判据。

- [**R2119-one-forbidden-split-prime-per-ideal-class-uniform-separation-for-moving-cartan-fields**](results/R2119-one-forbidden-split-prime-per-ideal-class-uniform-separation-for-moving-cartan-fields.md) 已证明。对变化的二处不分裂虚二次域，证明全类群分离的绝对多项式界。相同普通类中两个小的平移候选之比落入有界角核，故其分裂赋值差完全一致。每类只须避开一个分裂素数，用四维筛一次选出小范数代表。含任意移动奇导子乘积、模二与模三、单一主系列权重及正规化子。

- [**R2119-an-exponentially-rare-true-pole-is-required-at-many-inert-levels-with-no-congruence-exception**](results/R2119-an-exponentially-rare-true-pole-is-required-at-many-inert-levels-with-no-congruence-exception.md) 已证明。任取 η<1/8，在每个充分大二倍区间有 ≫X/log²X 个 p≡3 模四的素数层，使固定二处分歧域、二挠符号与旋转在二处相消的实际异常对必须有奇深真极点，且某个此类素数落在相对任意可解 Frobenius 条件密度 ≤exp(−p^η) 的集合。无 q 模 p 同余例外。可预设 p+1 含任意固定二三幂。

## 当前缺口和工作文件

真实匹配特征在浅极点本身有 p 幂导子。要在同一匹配型上无条件给出一个零秩系统，且仍需处理整原点。

将野超尖点匹配的有理非零分量传到每个联合 Rankin 中心值，继而在定四元数上做全标记碰撞估计。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
