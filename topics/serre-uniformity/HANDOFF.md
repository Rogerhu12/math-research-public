# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7666cc51528ac7145b7f526dbc77a0f742579a6f。

## 近期已证明

- [**R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph**](results/R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) 已证明。每个实际异常素数 p>37 给出同一个有理三维簇，其全部有理主极化按有理同构计恰有 h(−8p)/4+(1−(2/p))/4 个，在代数闭包上仍互异，全部是光滑三亏格曲线的几何 Jacobian。各曲线都有有理模型，Jacobian 允许二次扭曲。给出每条曲线到任意椭圆曲线的最小几何次数，除至多两个极化外几何极化自同构群仅正负一。

- [**R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test**](results/R2119-a-super-square-threshold-for-the-ramified-prime-selected-by-the-dyadic-unit-test.md) 已证明。对 p≡3 mod 4 的实际退化实标记，若整点超过四次界、所有检出 2 的轨道都有非零半区变换及同一唯一分裂分歧素数 q，且每轨有一个非零原点乘积在二进模四为平方，则 q≥4p²/3−2p+1。包含 q≡3 mod 4，无需普通约化。用平方剩余迫使 μ_p 中任意不同两点的和同属一个平方类，再对稀疏多项式的相邻系数比插值。

- [**R2119-exact-ramified-ideal-relations-and-a-dyadic-test-on-the-actual-oriented-twist**](results/R2119-exact-ramified-ideal-relations-and-a-dyadic-test-on-the-actual-oriented-twist.md) 已证明。对 p≡3 mod 4、实际 ψ(a₀)=1 且 H 超过四次界的整点，在对应 f 维单分量上，实际定向域 E 的所有单位到 F 的范数模平方为零。设 t 个判别式素因子满足 ψ(q)=1，分歧理想给出的二类群子空间恰有 (t−1)f 维，全部 f 维关系由实际原点产生。t=1、ψ 忠实且正反变换非零时给出二进初等条件与 q 处圆分单位平方剩余的等价，后者在 q≡1 mod p 中相对密度 2^{-f}。

- [**R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception**](results/R2119-density-one-uniform-height-and-mass-bounds-and-the-actual-ramification-exception.md) 已证明。有一组相对密度一的素数，所有实际奇整点在其上有同一上界 H≪p⁴。平方分母且 H/p⁴ 趋于无穷时，每个真极及实处的质量比例一致趋零，唯一保留的情形须同时满足 p≡3 mod 4、J 在二处非单位、实际 a₀=1、某 q 整除 Cartan 判别式且 q≡1 mod p。用稀疏群环投影强制忠实轨道存在，小子群的全部特征提供任意多个方向。

- [**R2119-a-faithful-character-and-a-fourth-power-bound-in-the-odd-ordinary-progressions**](results/R2119-a-faithful-character-and-a-fourth-power-bound-in-the-odd-ordinary-progressions.md) 已证明。对 p≡3 mod 4、v₂(J)=0、B 平方，若无分裂方向则唯一有效特征轨道必忠实且自逆，实际 a₀²=7 或 1/7，ord_s(2)≫(log p)²/loglog p，s=(p−1)/2 无满足 p>(4k)^{2k} 的非平凡因子 k。因此充分大 p≡7 mod 12 的全部奇整点均有 H≪p⁴。另给 p≡1 mod 4 小二部时单轨的忠实性和阶下界。

- [**R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist**](results/R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist.md) 已证明。对 p≡3 mod 4、B 平方、U 变换非零且 ψ(a₀)=1 的轨道，若实际 Cartan 判别式的素因子没有在 ψ 子域全分裂者，则实际定向扭曲上整个 f 维轨道给出分裂方向，无阶损失，整点有 H≪p⁴。只取两实轴都不出现的带符号颜色，尖点领先项为一，原点值通过实际二次扩张上的平方范数下降。

- [**R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions**](results/R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md) 已证明。写 (p−1)/2=Nm，N 为二部且 N≥2。若 m 有因子 k>1 满足 p>(2Nk)^{Nk}，则不论实标记和二进约化，所有整点都有 H≪p⁴，包括充分大的 p≡13 mod 24 及每个固定 N、固定 k 的相应素数。平方分母有至少 b(k)−1 个同时分裂方向和质量限制，b(k) 是 k 阶循环群的全部二进特征轨道数。由加法 Fourier 变换与同时缩小频率证明小支撑平移独立。

- [**R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes**](results/R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes.md) 已证明。对 p≡1 mod 4、实际 a₀ 满足 ψ(a₀)=1 的每个可用非平凡轨道，保留颜色群的一个二次分量后得到 f 维匹配空间，f 为轨道大小。至多损失一个阶条件，故单轨已足以给分裂方向。普通二进情形覆盖此前排除的 ψ(7)=1。整点仅需一侧 Uₒ 变换非零，给 H≪ord(ψ)p³。非整点在相应偶赋值条件下也有联合质量限制。

## 当前缺口和工作文件

须限制这个有理三维簇上的曲线总数或最小椭圆映射次数。Torelli 下降的二次特征可以变化，不能假设所有有理 Jacobian 同构。

继续比较同一簇上所有曲线的最小次数及共同的有理扭曲数据，研究能对单个任大异常素数给出排除的上界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端曾中断，其间远程稀疏检出逐条推送，现已恢复本地部分克隆。
