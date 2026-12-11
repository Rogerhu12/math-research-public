# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5e7a4bf37ea137bf41c5461353dc30316d3c203a。

## 近期已证明

- [**R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts**](results/R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md) 已证明。分裂检验通过的奇整点满足 h(J)≪p⁵ log p。更一般地，p≡3 mod 4、J 为二进单位且分母为平方时，匹配空间先取实际半除子类的核，设维数 r。则 H≪δ^{−2}p⁵ log p 或实处和所有真极点的每个非零线性标记的有符号质量 ≤δH。特别 ω(B)+1≥(2^{−r}+δ²)^{−1}。用单支高阶消失和辅助函数范数控制零点。

- [**R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound**](results/R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md) 已证明。在相同分裂检验下把奇整点的高度上界改进为 h(J)≪p⁶ log p。按直线构造相对 j 的完整函数域基，所有尖点极阶 ≤p²。用二次特征平移的平方和选择同一平方类的代表，使尖点绝对阶总和 ≪p³，再缩小 Runge 线性系统。

- [**R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits**](results/R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits.md) 已证明。对 p≡3 mod 4 的奇整点，若有至少两个检测轨道或单轨迹位为零，则 h(J)≪p⁸ log p，绝对有效，不要求 (p−1)/2 有小因子。只在尖点域取一个分裂二次覆盖，以 j,t,Z 显式构造 Runge 函数，包含辅助函数在原点恰好为零的情形。界不含同时覆盖的指数次数。

- [**R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point**](results/R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md) 已证明。对 p≡3 mod 4 的奇整点，在符号自相关非零且能检出 7 的特征中任选 l 个 Frobenius 轨道，总大小 f。原点有次数 2^f 的几何连通有理提升，至少有 2^{l−1} 个有理尖点轨道。这样的特征总存在，单轨时给出再分裂的显式迹条件。用实际单位符号与同一尖点的领先系数匹配，其他尖点的阶证明几何独立性。

- [**R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit**](results/R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit.md) 已证明。对 p≡1 mod 4，令 N 为颜色群阶的二部。在原点归一化后，把降到次数 N 子域的所有相邻比值同时开平方，几何次数为 N=2 时的 2 或 N≥4 时的 2^{N−2}，但全部尖点仍只有一个有理轨道。通过领先系数符号向量在 1 的重数精确求出几何核及尖点局部核。

- [**R2119-one-index-controls-the-total-small-order-contact-with-a-fixed-cm-marking**](results/R2119-one-index-controls-the-total-small-order-contact-with-a-fixed-cm-marking.md) 已证明。对 p≡1 mod 4 的整点，与任意有理 CM 标记相交的所有 ℓ≥5、ℓ≠p 共同满足 dℓ|M，M 为唯一指数差，dℓ 为基本单位平方的剩余阶。超出首层的接触总量 ≤log M，阶 ≤L 的全部接触 ≪RLτ(M)+log M。p≡5 mod 12 时直接控制 3 不整除 vℓ(J) 的全部实际赋值。除 Oη(H^{1−η/2}) 外各素数落在 H^{o(1)} 个大模数的指定剩余类中。

- [**R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field**](results/R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field.md) 已证明。对任意 p 惰性的虚二次基本判别式 D，定向直线乘积在全部理想类的带符号对数和精确等于 −w(D)h(Δ₊)h(Δ₋)R(Δ₊)/4，其中 Δ₊,Δ₋ 来自 p* 与 p*D。类数一时确定单点指数。对实际 Cartan 域，整点指数与 CM 总和之比 ≥cH/(√|D| log²(p|D|))。

- [**R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points**](results/R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points.md) 已证明。对 p≡1 mod 4 的普通二进分支，两个有理 CM 标记在 Q(√p) 中的有符号单位指数满足 ν₃=(3(2/p)−2)ν₁。对 p≡5 mod 8 的奇整点，用实际指数差精确确定两个 v₂(J−Jᵢ)，特别 2^{v₂(J−Jᵢ)}≪pH/log p。关键是二同源分布关系、p 处定号与二进单位导数。

## 当前缺口和工作文件

仍允许大量极点近似均匀分布。奇数阶极点又会阻碍全局平方类，整点高度窗口仍非空。

研究标记空间和分母的同时作用，尝试降低辅助函数范数开销并覆盖未检出的实型。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
