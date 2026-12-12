# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：068744fcc8526fc3596644789dc212e4c80b87d4。

## 近期已证明

- [**R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels**](results/R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md) 已证明。K=Q(√−3) 时，除至多 X^{o(1)} 个 p≤X 外，所有原始主系列、五种低层的模三可逆性在密度至少 1−2/(p−1)−O_A(p^{−A}) 的同一素数集上成立。二处分歧的四种低层连 2/(p−1) 也可去掉。允许任意多个分解或惰性三次素数，适用于整性判据及两种跨角配对。大像误差在任意给定可解 Frobenius 条件下仍一致。

- [**R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice**](results/R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice.md) 已证明。实际 K=Q(√−3) 时，二处未歧的二挠三次乘积和二处温三次的二挠符号乘积，均可带任意三处环导子深度；还可插入三处野分歧的三挠分划角。若去 6p 导子全为指定同一惯性类的三次素数，必要有 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。三处用两条特征线的整格保持配对非退化。

- [**R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime**](results/R2119-three-isolated-hurwitz-double-cosets-at-the-ramified-cubic-prime.md) 已证明。在 Hurwitz 序上，以范数 1、9、81 算子的三个指定双陪集分别隔离三处的零、一、二层。配对先除自由三阶单位轨道，余下的目标系数为 4，模三非零。任一带单位首项的四次以内偶数最高次数多项式作用后，跨指定角余类的剩余配对仍有高秩。

- [**R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods**](results/R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md) 已证明。实际 K=Q(√−3)，三挠分划与大旋转的乘积可再含同域二挠三次角，要求乘积在二、三处未歧。若去 p 导子全由指定惯性类的任意多个三次素数组成，则 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。越过此门槛时连整点也已排除，不限制导子大小，且无需限制任何 Hecke 域的圆分部分。

- [**R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles**](results/R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md) 已证明。原始角的支撑随 Galois 作用同步平移时，若每角仅有 t 个系统，在二幂模数 B>4t² 的两组角之间，能找到一块配对秩至多 t(p+1)B/2^{v₂(p+1)}。固定主系列的非正规化子扭转配对在每一对指定余类上反有秩至少 (p+1)/(gB·2^{ω(d)})²−2。两界不依赖 Hecke 域及圆分域的交。

- [**R2119-joint-residual-rank-forces-large-cyclotomic-subfields-in-the-actual-good-systems**](results/R2119-joint-residual-rank-forces-large-cyclotomic-subfields-in-the-actual-good-systems.md) 已证明。在可删任意多个三次素数的各实际分支，若余因子为多对数且 p+1 的去三部分 n_*≥p^δ，则每个原始主系列有至少 n_*/p^{o(1)} 个不同系统在某一实际共轭角上中心值非零。其中至少一半以上述量级计的系统，Hecke 域与 Q(ζ_{p+1}) 的交次数也达到 n_*/p^{o(1)}。证明在同一不变空间中先逆掉随角变化的剩余 Hecke 因子。

- [**R2119-integrality-through-unbounded-ternary-conductors-with-a-polynomial-initial-factor**](results/R2119-integrality-through-unbounded-ternary-conductors-with-a-polynomial-initial-factor.md) 已证明。在三挠分划与大旋转的三种实际匹配下，p+1 的去三部分大于 216 时，去 6p 导子包含任意多个指定类的三次分歧素数，余因子 c₀≤p^{1−ε} 即足以迫使原 j 整，且 h(j)≪p²(log(2c₀)+log log p)。因而任何非整反例去掉所有这类三次素数后，余因子仍 ≥p^{1−o(1)}。可用各素数的剩余 Hecke 可逆性代替指定类。

- [**R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products**](results/R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md) 已证明。在 K=Q(√−3) 且 p+1 的去三部分充分大的全部层，取 p 处一个惯性元的共轭类，使全部所需主系列的模三 Hecke 迹为 2 而剩余环类角值非 1。去 6p 的初始导子为多对数时，可加入该类任意多个三次导子素数，仍在同一对主系列与实际角上有 ≫log p/log log p 个非零中心值。适用于三处未歧和两种野分歧二进匹配。

## 当前缺口和工作文件

密度不能保证实际导子的素因子落入可逆集合。仍须控制实际出现的奇异素数、低剩余次数层及小二幂层。

利用同一主系列内及不同主系列间的大像独立性，考察能否对任一层同时避开许多奇异条件，并从实际分支得到额外限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
