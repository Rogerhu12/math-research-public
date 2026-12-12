# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ec9801bf54d36037d075640bb8c405683ba2e099。

## 近期已证明

- [**R2119-a-disjoint-allocation-of-simple-central-zeros-and-a-common-cm-generated-quotient**](results/R2119-a-disjoint-allocation-of-simple-central-zeros-and-a-common-cm-generated-quotient.md) 已证明。对每个大 p，有效选出 ≫p/log p 个 D≈p/log p 的惰性基本判别式，每个配 ≫log²p/loglog p 个互不复用的简单中心零点且匹配扭值非零。由这些小判别式的有界整数组合生成一个维数 ≫p log p/loglog p 的确切同秩商。

- [**R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality**](results/R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality.md) 已证明。有效选取 ≫p/log p 个惰性判别式，各精确惯性标号上的 CM 迹投影秩按不可约多项式在 2 的赋值加权后，平均至少为族大小的 3/4−o(1)。每个标号上有相应数量的互异简单中心零点。所得整行列式损失界也适用于每个子族。

- [**R2119-the-denominator-of-the-actual-cubic-direction-ramified-at-two-three-and-p**](results/R2119-the-denominator-of-the-actual-cubic-direction-ramified-at-two-three-and-p.md) 已证明。在 [u±1] 同时分歧于 2、3、p 的分支，C≤p^{1−δ} 时实际分母的对数及全高度均 ≪p^{1+ε}C，且每个真极点对所有耦合权的矩阵投影都必须有一列连续的高整除阶。与混合周期结合，任意有理 J 都需 C≥p^{1/3−o(1)}。

- [**R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient**](results/R2119-integral-toric-differentials-with-a-prescribed-isolated-fourier-coefficient.md) 已证明。在 p 分歧四元数的近线性导子范围，对所有 r≤p^{−σ}√(p/C)/O(1) 且与 30p 互素，有只用秩零系统的整微分，在 2r 前唯一可能非零的项是 r 次且可归一到 1。任意标记平移也保留此区间的其余零项，包含二处旧形式。

- [**R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label**](results/R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md) 已证明。每个精确惯性迹标号上，任意惰性基本判别式 D≤p^{2−δ} 有 ≫p^{1/2−ε}D^{−1/4} 个系统满足 L′(f,1)L(f⊗χ_{−D},1)≠0。对 D≈p^{2/3−δ} 整族能同时分配互异系统，并有同一批 Hecke 行满秩。

- [**R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p**](results/R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p.md) 已证明。在二挠符号为 −3 的分支，若固定方向 [u±1] 在 2、3、p 均分歧，去 6p 导子 C≤p^{1−δ} 则 log⁺|J|≪p^{3/2+ε}√C。故整 J 的每个这种方向均有 C≥p^{1−o(1)}。

- [**R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor**](results/R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor.md) 已证明。在 p、无穷分歧的四元数代数上，真实三次方向在 2、3、p 均分歧且 p 处为正则剩余标号时，去 6p 导子 C≤p^{1−δ} 即有 ≫p^{−ε}√(p/C) 个非零系统。共同导子处通过共同核邻格递归和迹的平均计数控制重叠。

- [**R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime**](results/R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime.md) 已证明。在 PGL₂(F_p) 尖点表示中使诱导标号为非平凡三次 η 乘几何环面权 λ 或其逆，遍历任一有界指数幂子群时，首频重叠平方和为 1/gcd(k,p+1)+O_k(p^{−1/2})。去掉小阶仍有对应的一对达到 ≫1/p。

## 当前缺口和工作文件

同一商上每个有理点都对应唯一的有理 Hecke 代数系数。尚未迫使原点在指定因子非零，也未限制系数的分母与局部接触。

继续检验真极点处的有界频率命中，研究提升迹与原有理点在共同商上的比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
