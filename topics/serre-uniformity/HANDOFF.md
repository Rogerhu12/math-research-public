# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：fb31226594b50bbaff4072ae3c964e93e0b26d9b。

## 近期已证明

- [**R2119-all-dyadic-depths-at-actual-gaussian-collisions**](results/R2119-all-dyadic-depths-at-actual-gaussian-collisions.md) 已证明。p≡1 mod8 时，整点在 1728 上的 i 稳定标记碰撞通过前 k−1 层检验后，第 k 层仍有正密度的严格新排除，允许事先指定有限阿贝尔完全分裂。对固定附加域，在相应单位根式分裂素数中可通过比例为 O_p,L(2^{−k})。

- [**R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field**](results/R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field.md) 已证明。固定实际温和商后，对分裂与惰性两型各有正密度的单个浅导子使满标记迹被任意预定 p 次幂整除。若 p 不除类数，还能同时实现指定 p 处野特征与该浅处分歧的二面体扩张。故仅用低层整除及这些域条件不能去掉浅极点。

- [**R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors**](results/R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors.md) 已证明。首个双倍层的野投影全消失，强制原层满标记迹扣尖点后在实际温和域上可被 p 整除。浅极点恰给出算子 T_q−1−χ_K(q)，没有未知的类群平移。推到原正规化子，整 j 时得到最大阶复乘迹在有理点群上的整除性。

- [**R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps**](results/R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md) 已证明。在首个双倍层 p²、h_K>1、任意浅极点导子下，野差 (σ−1)D 的类只要是挠点就精确为零。用补偿复乘基变换后的惯性在全部尖点上传递，迫使这条类下降，再排除下一层的两个可能剩余特征。故 t<gonality 即有野支撑。

- [**R2119-a-torsion-free-wild-difference-after-one-adjacent-rotation**](results/R2119-a-torsion-free-wild-difference-after-one-adjacent-rotation.md) 已证明。当 h_K>1，若野旋转 σ（阶 p）方向的 CM 投影全消失，则 (1+τ)(σ−1)D 精确为主除子，τ 为任一旋转生成元，D 为 CM 迹。消除了 Hecke 邻点和平移常数，未相加时最多余一个 p 阶二次特征。故野支撑的条件可降至 2t<gonality。

- [**R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound**](results/R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md) 已证明。双倍深度的秩一投影必在匹配的新层 p^{4n} 上。选取联合共轭后，在任一给定尖点两个 Fourier 方向的指标分属 ±1 mod pⁿ。实际极点 q 处固定 Heegner 对数之差 v_q(B₋)−v_q(B₊) 至少为 (pⁿ−2)(−v_q(j))/p^{2n}，包括极点阶恰为 pⁿ 和 q=2pⁿ−1 的边界。整点也有逐盘非恒定方程。

- [**R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth**](results/R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md) 已证明。原像只在 pⁿ 层正规化时，对 n≤k≤2n 在 pᵏ 层除去反线性方向，得到 gonality ≫p^{2n+k} 且保留同一实际旋转的有理曲线。若极点阶都被 p^{2n} 整除（包括整 j），h_K=o(p^{4n}) 即有野特征的非挠 CM 投影及两个秩一方向。浅极点的代价精确计为环类数乘子。

- [**R2119-rank-over-the-actual-sign-field-and-a-single-reciprocity-product-at-weight-two**](results/R2119-rank-over-the-actual-sign-field-and-a-single-reciprocity-product-at-weight-two.md) 已证明。p≡9 mod16 时，若实际符号域使指定素级二进 Eisenstein 因子或其 p 扭增秩，则判别式须含一个二类投影平凡的素数或两个二类投影阶二的素数。n=4 另容一个阶二素数 u 且 (u/(D/u))=−1。整点且 n≥16 时必有八次幂素因子 ≥4p²+1。n=8 时或有这种素因子，或至少两个四次非八次素因子。

## 当前缺口和工作文件

此比例相对于变化的分裂域，不能直接推断全部素因子的密度。还须处理反射素数和任意标记，并把不同素数联立。

取二次特征的单位，将所有碰撞约束在同一个全局指数上。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
