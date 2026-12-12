# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：92558d0227b5f72b6fac6fe50fa8dee5cfefaeb1。

## 近期已证明

- [**R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label**](results/R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md) 已证明。每个精确惯性迹标号上，任意惰性基本判别式 D≤p^{2−δ} 有 ≫p^{1/2−ε}D^{−1/4} 个系统满足 L′(f,1)L(f⊗χ_{−D},1)≠0。对 D≈p^{2/3−δ} 整族能同时分配互异系统，并有同一批 Hecke 行满秩。

- [**R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p**](results/R2119-a-nearly-linear-bound-for-the-cardano-direction-ramified-at-two-three-and-p.md) 已证明。在二挠符号为 −3 的分支，若固定方向 [u±1] 在 2、3、p 均分歧，去 6p 导子 C≤p^{1−δ} 则 log⁺|J|≪p^{3/2+ε}√C。故整 J 的每个这种方向均有 C≥p^{1−o(1)}。

- [**R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor**](results/R2119-toric-nonvanishing-at-a-division-prime-with-nearly-linear-conductor.md) 已证明。在 p、无穷分歧的四元数代数上，真实三次方向在 2、3、p 均分歧且 p 处为正则剩余标号时，去 6p 导子 C≤p^{1−δ} 即有 ≫p^{−ε}√(p/C) 个非零系统。共同导子处通过共同核邻格递归和迹的平均计数控制重叠。

- [**R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime**](results/R2119-a-coupled-cuspidal-and-toric-first-frequency-at-the-original-prime.md) 已证明。在 PGL₂(F_p) 尖点表示中使诱导标号为非平凡三次 η 乘几何环面权 λ 或其逆，遍历任一有界指数幂子群时，首频重叠平方和为 1/gcd(k,p+1)+O_k(p^{−1/2})。去掉小阶仍有对应的一对达到 ≫1/p。

- [**R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length**](results/R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length.md) 已证明。长度 r 的同一未分歧提升容纳两种不同 CM 作用时，交换子次数被 p^{2r−1} 整除。故模 p² 上有 p^{2−o(1)} 个惰性基本判别式的迹同时线性独立，且几乎每个类都有其独有提升。任意固定 r 的秩下界是 p^{(4r−2)/3−o(1)}。

- [**R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces**](results/R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md) 已证明。Frobenius 对称仿射提升函数精确分裂为特殊纤维函数与权 p−1 尖点形式的显式扭转副本。惰性 CM 迹在该副本上的秩至少 p^{2/3−o(1)}，通过小基本判别式碰撞计数与一阶插值证明。

- [**R2119-the-class-number-cost-of-a-mixed-period-after-restriction-of-scalars**](results/R2119-the-class-number-cost-of-a-mixed-period-after-restriction-of-scalars.md) 已证明。若数域 F 上阿贝尔簇含虚二次域 K 的椭圆 CM 因子且几何重数为 m，则 [FK:K]m²≥h_K，类群像指数整除 m。单个周期生成的最小子簇只要碰到该 CM 部分就有 m=1，其定义域与 K 合成后包含 Hilbert 类域。

- [**R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve**](results/R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md) 已证明。自配对完全恢复模 p² 超奇异提升上的 Manin 边，包括两个缺失标量权。去平滑后边的尖点上同调类交织 Brandt 与原非分裂正规化子曲线的 Hecke 作用，杀全部惰性 CM 迹以及真实有理来源的整条同源轨之和。

## 当前缺口和工作文件

这扩大了有理秩一商和不同 CM 迹的独立方向。尚须把原有理非 CM 点及其所有同源像与这些方向比较。

利用整系数小子式在各剩余素数的平均损失，进一步扩大独立的 CM 轨族，并继续处理三次方向的非整极点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
