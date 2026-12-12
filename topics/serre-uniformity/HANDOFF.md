# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：68d07afa39ef43c3911ad050f129173f64a2cdbb。

## 近期已证明

- [**R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length**](results/R2119-the-rank-of-inert-cm-traces-on-supersingular-lifts-at-every-witt-length.md) 已证明。长度 r 的同一未分歧提升容纳两种不同 CM 作用时，交换子次数被 p^{2r−1} 整除。故模 p² 上有 p^{2−o(1)} 个惰性基本判别式的迹同时线性独立，且几乎每个类都有其独有提升。任意固定 r 的秩下界是 p^{(4r−2)/3−o(1)}。

- [**R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces**](results/R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md) 已证明。Frobenius 对称仿射提升函数精确分裂为特殊纤维函数与权 p−1 尖点形式的显式扭转副本。惰性 CM 迹在该副本上的秩至少 p^{2/3−o(1)}，通过小基本判别式碰撞计数与一阶插值证明。

- [**R2119-the-class-number-cost-of-a-mixed-period-after-restriction-of-scalars**](results/R2119-the-class-number-cost-of-a-mixed-period-after-restriction-of-scalars.md) 已证明。若数域 F 上阿贝尔簇含虚二次域 K 的椭圆 CM 因子且几何重数为 m，则 [FK:K]m²≥h_K，类群像指数整除 m。单个周期生成的最小子簇只要碰到该 CM 部分就有 m=1，其定义域与 K 合成后包含 Hilbert 类域。

- [**R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve**](results/R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md) 已证明。自配对完全恢复模 p² 超奇异提升上的 Manin 边，包括两个缺失标量权。去平滑后边的尖点上同调类交织 Brandt 与原非分裂正规化子曲线的 Hecke 作用，杀全部惰性 CM 迹以及真实有理来源的整条同源轨之和。

- [**R2119-the-mixed-angular-test-on-every-supersingular-lift-modulo-p-squared**](results/R2119-the-mixed-angular-test-on-every-supersingular-lift-modulo-p-squared.md) 已证明。在未分歧二次环上、特殊纤维 q 次 Frobenius 为 [−p] 时，两条共轭曲线的加权自配对之和除以 2pβ 后只取决于模 p² 同构类。逐项确定了 Witt 变形中各次 Frobenius，允许特殊自同构。

- [**R2119-two-digits-of-the-short-equation-suffice-for-the-mixed-angular-test**](results/R2119-two-digits-of-the-short-equation-suffice-for-the-mixed-angular-test.md) 已证明。在有理好超奇异短模型上，任意 f_m 整指数乘积的加权自配对模 p² 已由模型模 p² 确定。变形的内部项由双重 Kronecker 关系消去，边界项由 Coleman 范数、首层 Miller 轨道与 Cartier 系数恒等式消去。

- [**R2119-three-lifting-digits-suffice-for-the-mixed-angular-test**](results/R2119-three-lifting-digits-suffice-for-the-mixed-angular-test.md) 已证明。两个输入允许取不同的归一化乘积。短模型模 p³ 相同时，在相同严格 Lubin–Tate 坐标下首层加权 Hilbert 和模 p² 不变。模 p 分母只有一项负次，模型变化的最后两项由 Cartier 与短式的二次项消失共同消去。

- [**R2119-two-divided-derivatives-for-the-first-full-precision-angular-test**](results/R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md) 已证明。在好超奇异局部模型上，真实加权 Hilbert 互反式的模 p² 值等于一个有限常数项。混合层项和两个除幂导数均已显式化；给出所需截断与精度。它的模 p 消失是自动的。

## 当前缺口和工作文件

提升上的原始迹数已接近模 p² 目标上同调维数的数量级，但提升空间自身还有约 p³ 维，须把低次变形或共同 Hecke 特征系纳入计数。

对同一特殊点上不同 CM 提升的参数做局部插值，保留每个判别式独有的提升，控制分次秩。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
