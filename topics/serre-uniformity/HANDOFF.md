# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1f29e892ceacfc1683dbeca6cf73f7f7c1ae173f。

## 近期已证明

- [**R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods**](results/R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md) 已证明。实际 K=Q(√−3)，三挠分划与大旋转的乘积可再含同域二挠三次角，要求乘积在二、三处未歧。若去 p 导子全由指定惯性类的任意多个三次素数组成，则 2^{v₂(p+1)}≪3^{2v₃(p+1)}4^{ω(p+1)}log⁷p。越过此门槛时连整点也已排除，不限制导子大小，且无需限制任何 Hecke 域的圆分部分。

- [**R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles**](results/R2119-a-rank-conflict-between-two-prescribed-residue-classes-of-primitive-angles.md) 已证明。原始角的支撑随 Galois 作用同步平移时，若每角仅有 t 个系统，在二幂模数 B>4t² 的两组角之间，能找到一块配对秩至多 t(p+1)B/2^{v₂(p+1)}。固定主系列的非正规化子扭转配对在每一对指定余类上反有秩至少 (p+1)/(gB·2^{ω(d)})²−2。两界不依赖 Hecke 域及圆分域的交。

- [**R2119-joint-residual-rank-forces-large-cyclotomic-subfields-in-the-actual-good-systems**](results/R2119-joint-residual-rank-forces-large-cyclotomic-subfields-in-the-actual-good-systems.md) 已证明。在可删任意多个三次素数的各实际分支，若余因子为多对数且 p+1 的去三部分 n_*≥p^δ，则每个原始主系列有至少 n_*/p^{o(1)} 个不同系统在某一实际共轭角上中心值非零。其中至少一半以上述量级计的系统，Hecke 域与 Q(ζ_{p+1}) 的交次数也达到 n_*/p^{o(1)}。证明在同一不变空间中先逆掉随角变化的剩余 Hecke 因子。

- [**R2119-integrality-through-unbounded-ternary-conductors-with-a-polynomial-initial-factor**](results/R2119-integrality-through-unbounded-ternary-conductors-with-a-polynomial-initial-factor.md) 已证明。在三挠分划与大旋转的三种实际匹配下，p+1 的去三部分大于 216 时，去 6p 导子包含任意多个指定类的三次分歧素数，余因子 c₀≤p^{1−ε} 即足以迫使原 j 整，且 h(j)≪p²(log(2c₀)+log log p)。因而任何非整反例去掉所有这类三次素数后，余因子仍 ≥p^{1−o(1)}。可用各素数的剩余 Hecke 可逆性代替指定类。

- [**R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products**](results/R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md) 已证明。在 K=Q(√−3) 且 p+1 的去三部分充分大的全部层，取 p 处一个惯性元的共轭类，使全部所需主系列的模三 Hecke 迹为 2 而剩余环类角值非 1。去 6p 的初始导子为多对数时，可加入该类任意多个三次导子素数，仍在同一对主系列与实际角上有 ≫log p/log log p 个非零中心值。适用于三处未歧和两种野分歧二进匹配。

- [**R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series**](results/R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series.md) 已证明。在任意与 p−1 互素的特征，固定非二次角后对主系列特征作差分。若各行的有向极点互异，且 2^{ω(p−1)}k!∏s_i≤p/10，则存在同一原始主系列使 k 行独立，s_i 为行内项数。允许逆向重合和任意非零剩余权。特别在特征三、多对数项数时得到 ≫log p/log log p 行。

- [**R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types**](results/R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md) 已证明。K=Q(√−3) 时把三处野分歧角放进 Hurwitz 序的完整三标记，在指数一、二两种环导子上同时得到有序极点独立性。标准二型且乘积在二处未歧，或符号二型且乘积在二处温三次时，去 6p 导子 c 都满足 c≫p/(log²p·log log(9p))。容许实际二挠符号域不同的第二行，也无需 p 处三次相消。

- [**R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor**](results/R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md) 已证明。当实际 Cartan 域为 Q(√−3) 时，在三挠分划角与大旋转的乘积中可再插入同域二挠三次角。只要乘积在三处未歧，去 p 环导子 c 满足 c≫p/(log²p·log log(9p))，允许任意分母、任意二进惯性。尖点只见到一个三次方向，利用指定模三指数的原始频率检测避免反向丢失。

## 当前缺口和工作文件

还须跨过指定类以外的任意大导子，去掉二主与三主部分的相对大小条件，并处理未匹配的二三进角。

用 Hurwitz 序中非正规化子的双陪集替换范数五算子，并考察多个角余类同时配对能否摆脱大二幂条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
