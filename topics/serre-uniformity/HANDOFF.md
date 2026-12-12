# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f70ce94965daed0cbaa441c85fb814efdfc1f3bd。

## 近期已证明

- [**R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist**](results/R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist.md) 已证明。对 p≡3 mod 4、B 平方、U 变换非零且 ψ(a₀)=1 的轨道，若实际 Cartan 判别式的素因子没有在 ψ 子域全分裂者，则实际定向扭曲上整个 f 维轨道给出分裂方向，无阶损失，整点有 H≪p⁴。只取两实轴都不出现的带符号颜色，尖点领先项为一，原点值通过实际二次扩张上的平方范数下降。

- [**R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions**](results/R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md) 已证明。写 (p−1)/2=Nm，N 为二部且 N≥2。若 m 有因子 k>1 满足 p>(2Nk)^{Nk}，则不论实标记和二进约化，所有整点都有 H≪p⁴，包括充分大的 p≡13 mod 24 及每个固定 N、固定 k 的相应素数。平方分母有至少 b(k)−1 个同时分裂方向和质量限制，b(k) 是 k 阶循环群的全部二进特征轨道数。由加法 Fourier 变换与同时缩小频率证明小支撑平移独立。

- [**R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes**](results/R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes.md) 已证明。对 p≡1 mod 4、实际 a₀ 满足 ψ(a₀)=1 的每个可用非平凡轨道，保留颜色群的一个二次分量后得到 f 维匹配空间，f 为轨道大小。至多损失一个阶条件，故单轨已足以给分裂方向。普通二进情形覆盖此前排除的 ψ(7)=1。整点仅需一侧 Uₒ 变换非零，给 H≪ord(ψ)p³。非整点在相应偶赋值条件下也有联合质量限制。

- [**R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period**](results/R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) 已证明。对任一可用非零分裂方向，令 d 为支撑特征阶的最小公倍数。若对应符号的质量偏差超过 δH，则 H≪δ^{−2}dp³。特别有分裂方向的整点统一有 H≪p⁴，有有界阶方向时 H≪p³。把消失条件分给 s/d 个同符号尖点，在固定半径控制所有系数并只清除二幂分母。

- [**R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative**](results/R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative.md) 已证明。在全部已获分裂方向上，若某一非零线性标记的有符号质量绝对值超过 δH，则 H≪δ^{−2}p⁴ log p。特别整点有方向时 H≪p⁴ log p。使用 2pj(j−1728)d/dj 保持各处整性，除 H≪δ^{−2}p² log p 外强迫辅助函数在原点至少 p+1 重消失，由范数多项式的重数改进高度上界。

- [**R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime**](results/R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md) 已证明。对所有充分大 p，用颜色群最大奇阶商的半区函数给出统一分裂检验。条件满足时整点 H≪p⁵ log p，任意分母有 H≪δ^{−2}p⁵ log p 或每个非零标记的有符号质量 ≤δH。J 为二进单位时可只用 p 和分母奇偶条件检验，其他情形用实际实标记。证明把小极阶基先在全水平上插值再取迹，并给出全部尖点阶的确定性总界。

- [**R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles**](results/R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md) 已证明。用 Greither 定理的精确二部修正证明已选符号成分上的半除子类自动为零。另对 p≡3 mod 4 且 J 为二进单位，任何分母下，每个 ψ(2)=1、ψ(7)≠1、上下半区函数在 ψ 及逆特征同时非零的轨道都给出一个独立分裂方向，适用 H≪δ^{−2}p⁵ log p 或同时质量平衡。由二处的首个 Fourier 系数证明所有新覆盖几何独立。

- [**R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts**](results/R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md) 已证明。分裂检验通过的奇整点满足 h(J)≪p⁵ log p。更一般地，p≡3 mod 4、J 为二进单位且分母为平方时，匹配空间先取实际半除子类的核，设维数 r。则 H≪δ^{−2}p⁵ log p 或实处和所有真极点的每个非零线性标记的有符号质量 ≤δH。特别 ω(B)+1≥(2^{−r}+δ²)^{−1}。用单支高阶消失和辅助函数范数控制零点。

## 当前缺口和工作文件

若要在此类实标记上保留超四次高度，实际 Cartan 判别式须有指定全分裂素因子。要控制这些素数对平方类的贡献，并处理所有尚未被消去的高度。

继续把无分裂时不同特征所需的分歧条件合并到同一个实际判别式上。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
