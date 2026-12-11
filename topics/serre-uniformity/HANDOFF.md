# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：fa23224d9646ea1e1c1b2bb3fb98e071aefca3d6。

## 近期已证明

- [**R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative**](results/R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative.md) 已证明。在全部已获分裂方向上，若某一非零线性标记的有符号质量绝对值超过 δH，则 H≪δ^{−2}p⁴ log p。特别整点有方向时 H≪p⁴ log p。使用 2pj(j−1728)d/dj 保持各处整性，除 H≪δ^{−2}p² log p 外强迫辅助函数在原点至少 p+1 重消失，由范数多项式的重数改进高度上界。

- [**R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime**](results/R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md) 已证明。对所有充分大 p，用颜色群最大奇阶商的半区函数给出统一分裂检验。条件满足时整点 H≪p⁵ log p，任意分母有 H≪δ^{−2}p⁵ log p 或每个非零标记的有符号质量 ≤δH。J 为二进单位时可只用 p 和分母奇偶条件检验，其他情形用实际实标记。证明把小极阶基先在全水平上插值再取迹，并给出全部尖点阶的确定性总界。

- [**R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles**](results/R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md) 已证明。用 Greither 定理的精确二部修正证明已选符号成分上的半除子类自动为零。另对 p≡3 mod 4 且 J 为二进单位，任何分母下，每个 ψ(2)=1、ψ(7)≠1、上下半区函数在 ψ 及逆特征同时非零的轨道都给出一个独立分裂方向，适用 H≪δ^{−2}p⁵ log p 或同时质量平衡。由二处的首个 Fourier 系数证明所有新覆盖几何独立。

- [**R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts**](results/R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md) 已证明。分裂检验通过的奇整点满足 h(J)≪p⁵ log p。更一般地，p≡3 mod 4、J 为二进单位且分母为平方时，匹配空间先取实际半除子类的核，设维数 r。则 H≪δ^{−2}p⁵ log p 或实处和所有真极点的每个非零线性标记的有符号质量 ≤δH。特别 ω(B)+1≥(2^{−r}+δ²)^{−1}。用单支高阶消失和辅助函数范数控制零点。

- [**R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound**](results/R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md) 已证明。在相同分裂检验下把奇整点的高度上界改进为 h(J)≪p⁶ log p。按直线构造相对 j 的完整函数域基，所有尖点极阶 ≤p²。用二次特征平移的平方和选择同一平方类的代表，使尖点绝对阶总和 ≪p³，再缩小 Runge 线性系统。

- [**R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits**](results/R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits.md) 已证明。对 p≡3 mod 4 的奇整点，若有至少两个检测轨道或单轨迹位为零，则 h(J)≪p⁸ log p，绝对有效，不要求 (p−1)/2 有小因子。只在尖点域取一个分裂二次覆盖，以 j,t,Z 显式构造 Runge 函数，包含辅助函数在原点恰好为零的情形。界不含同时覆盖的指数次数。

- [**R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point**](results/R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md) 已证明。对 p≡3 mod 4 的奇整点，在符号自相关非零且能检出 7 的特征中任选 l 个 Frobenius 轨道，总大小 f。原点有次数 2^f 的几何连通有理提升，至少有 2^{l−1} 个有理尖点轨道。这样的特征总存在，单轨时给出再分裂的显式迹条件。用实际单位符号与同一尖点的领先系数匹配，其他尖点的阶证明几何独立性。

- [**R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit**](results/R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit.md) 已证明。对 p≡1 mod 4，令 N 为颜色群阶的二部。在原点归一化后，把降到次数 N 子域的所有相邻比值同时开平方，几何次数为 N=2 时的 2 或 N≥4 时的 2^{N−2}，但全部尖点仍只有一个有理轨道。通过领先系数符号向量在 1 的重数精确求出几何核及尖点局部核。

## 当前缺口和工作文件

四次高度窗口仍与已知下界相容，平衡分母和没有分裂方向的点仍须排除。

研究高重零的线性系统和其余标记上的同点约束，寻求与原点的高度下界冲突。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
