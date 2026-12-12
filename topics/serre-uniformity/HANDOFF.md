# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3e2396fb5674b8eda914167c0ee824958a17a722。

## 近期已证明

- [**R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps**](results/R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md) 已证明。在首个双倍层 p²、h_K>1、任意浅极点导子下，野差 (σ−1)D 的类只要是挠点就精确为零。用补偿复乘基变换后的惯性在全部尖点上传递，迫使这条类下降，再排除下一层的两个可能剩余特征。故 t<gonality 即有野支撑。

- [**R2119-a-torsion-free-wild-difference-after-one-adjacent-rotation**](results/R2119-a-torsion-free-wild-difference-after-one-adjacent-rotation.md) 已证明。当 h_K>1，若野旋转 σ（阶 p）方向的 CM 投影全消失，则 (1+τ)(σ−1)D 精确为主除子，τ 为任一旋转生成元，D 为 CM 迹。消除了 Hecke 邻点和平移常数，未相加时最多余一个 p 阶二次特征。故野支撑的条件可降至 2t<gonality。

- [**R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound**](results/R2119-separated-wild-fourier-progressions-and-a-one-sided-heegner-logarithm-bound.md) 已证明。双倍深度的秩一投影必在匹配的新层 p^{4n} 上。选取联合共轭后，在任一给定尖点两个 Fourier 方向的指标分属 ±1 mod pⁿ。实际极点 q 处固定 Heegner 对数之差 v_q(B₋)−v_q(B₊) 至少为 (pⁿ−2)(−v_q(j))/p^{2n}，包括极点阶恰为 pⁿ 和 q=2pⁿ−1 的边界。整点也有逐盘非恒定方程。

- [**R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth**](results/R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md) 已证明。原像只在 pⁿ 层正规化时，对 n≤k≤2n 在 pᵏ 层除去反线性方向，得到 gonality ≫p^{2n+k} 且保留同一实际旋转的有理曲线。若极点阶都被 p^{2n} 整除（包括整 j），h_K=o(p^{4n}) 即有野特征的非挠 CM 投影及两个秩一方向。浅极点的代价精确计为环类数乘子。

- [**R2119-rank-over-the-actual-sign-field-and-a-single-reciprocity-product-at-weight-two**](results/R2119-rank-over-the-actual-sign-field-and-a-single-reciprocity-product-at-weight-two.md) 已证明。p≡9 mod16 时，若实际符号域使指定素级二进 Eisenstein 因子或其 p 扭增秩，则判别式须含一个二类投影平凡的素数或两个二类投影阶二的素数。n=4 另容一个阶二素数 u 且 (u/(D/u))=−1。整点且 n≥16 时必有八次幂素因子 ≥4p²+1。n=8 时或有这种素因子，或至少两个四次非八次素因子。

- [**R2119-octic-residues-and-ideal-classes-of-the-actual-ramified-primes**](results/R2119-octic-residues-and-ideal-classes-of-the-actual-ramified-primes.md) 已证明。p≡1 mod8 时，四次射线符号等于模 p 八次特征乘 Q(√−p) 导子二环类群上的任一八次特征。以 h 为剩余指数、i 为理想类指数，所有实际反射分歧素数都须满足 (2/h)(2/i)=同一常号乘 η(r)^{(p−1)/8}。整点中 1 mod4 分歧素数若为模 p 四次幂，必有 h≡i mod8。特别 n≥8 时二类投影平凡强制八次幂。

- [**R2119-the-ramified-cm-trace-calibrates-every-reflection-sign**](results/R2119-the-ramified-cm-trace-calibrates-every-reflection-sign.md) 已证明。反射素数 r 的判别式 −r 最大阶 CM 迹在其自身分歧素数 r 的形式约化模二恰等于 1728 上由 Frobenius 给定的标记。由此每两个射线符号之比等于同一对 CM 迹在 p 和无穷处的两个标记差之积。纳入 r=3 后可由任一反射素数与原点的两位直接定标。

- [**R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre**](results/R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) 已证明。p≡1 mod8 的实际整 j 满足 K=Q(√−|j−1728|)，判别式为奇数，二进赋值只可能为 0、4、至少 12。所有反射分歧素数 r≥5 共享同一四次射线符号。每个 1 mod4 的素因子 r∣j−1728，包括偶重因子，均为 A²+4p²B²。按实际域分裂型把两种符号检验延伸到偶重因子。

## 当前缺口和工作文件

大类数下剩下单个差是主除子的可能。此条件还会迫使原层的同一标记迹具有 p 除点，须保留实际导子限制。

把刚得到的不变性用于 D 自身，研究原层除点及实际浅极点作用。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
