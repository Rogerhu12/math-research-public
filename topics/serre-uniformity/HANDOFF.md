# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1c01ddafa24450541dadd16ebd1114ef2f50f19a。

## 近期已证明

- [**R2119-the-denominator-of-the-actual-cubic-direction-ramified-at-two-three-and-p**](results/R2119-the-denominator-of-the-actual-cubic-direction-ramified-at-two-three-and-p.md) 已证明。在 [u±1] 同时分歧于 2、3、p 的分支，C≤p^{1−δ} 时实际分母的对数及全高度均 ≪p^{1+ε}C，且每个真极点对所有耦合权的矩阵投影都必须有一列连续的高整除阶。与混合周期结合，任意有理 J 都需 C≥p^{1/3−o(1)}。

- [**R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient**](results/R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient.md) 已证明。在 p 分歧四元数的近线性导子范围，对所有 r≤p^{−σ}√(p/C)/O(1) 且与 30p 互素，有只用秩零系统的整微分，在 2r 前唯一可能非零的项是 r 次且可归一到 1。任意标记平移也保留此区间的其余零项，包含二处旧形式。

- [**R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label**](results/R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md) 已证明。每个精确惯性迹标号上，任意惰性基本判别式 D≤p^{2−δ} 有 ≫p^{1/2−ε}D^{−1/4} 个系统满足 L′(f,1)L(f⊗χ_{−D},1)≠0。对 D≈p^{2/3−δ} 整族能同时分配互异系统，并有同一批 Hecke 行满秩。

- [**R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p**](results/R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p.md) 已证明。在二挠符号为 −3 的分支，若固定方向 [u±1] 在 2、3、p 均分歧，去 6p 导子 C≤p^{1−δ} 则 log⁺|J|≪p^{3/2+ε}√C。故整 J 的每个这种方向均有 C≥p^{1−o(1)}。

- [**R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor**](results/R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor.md) 已证明。在 p、无穷分歧的四元数代数上，真实三次方向在 2、3、p 均分歧且 p 处为正则剩余标号时，去 6p 导子 C≤p^{1−δ} 即有 ≫p^{−ε}√(p/C) 个非零系统。共同导子处通过共同核邻格递归和迹的平均计数控制重叠。

- [**R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime**](results/R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime.md) 已证明。在 PGL₂(F_p) 尖点表示中使诱导标号为非平凡三次 η 乘几何环面权 λ 或其逆，遍历任一有界指数幂子群时，首频重叠平方和为 1/gcd(k,p+1)+O_k(p^{−1/2})。去掉小阶仍有对应的一对达到 ≫1/p。

- [**R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length**](results/R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length.md) 已证明。长度 r 的同一未分歧提升容纳两种不同 CM 作用时，交换子次数被 p^{2r−1} 整除。故模 p² 上有 p^{2−o(1)} 个惰性基本判别式的迹同时线性独立，且几乎每个类都有其独有提升。任意固定 r 的秩下界是 p^{(4r−2)/3−o(1)}。

- [**R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces**](results/R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md) 已证明。Frobenius 对称仿射提升函数精确分裂为特殊纤维函数与权 p−1 尖点形式的显式扭转副本。惰性 CM 迹在该副本上的秩至少 p^{2/3−o(1)}，通过小基本判别式碰撞计数与一阶插值证明。

## 当前缺口和工作文件

尚未证明同一真极点处所有这些投影不可能同时消失，也未处理在 p 不分歧的固定方向。

用有限 Weil 表示将耦合权拆成两个平面上的投影，检验有界多个物理频率能否排除真极点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
