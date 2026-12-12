# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e17e97a5ca76d6692c07ca90473cf1e6054c05e0。

## 近期已证明

- [**R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows**](results/R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows.md) 已证明。在两个 CM 比较行，至少 (½ log(π²/√D₀)−o(1))p/log p 个奇角同时局部及全局饱和，两行都可取常数 0.79。无需伯努利正则性。

- [**R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index**](results/R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index.md) 已证明。加性约化的两类 CM 比较行上，奇 j≥3 局部饱和当且仅当 B_{p−j} B_{j,ε₀} 模 p 非零。解析计算辅助 CM 曲线的圆分单位乘子，无需实际符号域等于比较域。

- [**R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts**](results/R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md) 已证明。每个奇 j≥3 的实际角单位在 p 处饱和当且仅当 ℘ 展开的第 (p+1)j−2 项模 p 非零。给出随提升参数的精确多项式和次数界。其余加性约化行可直接用相应的 CM 方程作同一检验。

- [**R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal**](results/R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md) 已证明。横坐标差比值在 t²、t^{2p} 两权上模 p 非零当且仅当实际正规化子深度恰一，含任意极点、全部 p 处局部类型。深度至少二时，同一极点理想的重数还能同时除以 p 后在两权消失。整点情形相应最高阶指数至少被 p² 整除。

- [**R2119-one-ideal-in-the-whole-torsion-coordinate-field-and-three-integral-annihilators**](results/R2119-one-ideal-in-the-whole-torsion-coordinate-field-and-three-integral-annihilators.md) 已证明。在整个横坐标域内，以 Tate 线性泛函定向全部真极点。用实际重数形成的同一个理想在 t²、t^{p+1}、t^{2p} 三个整 p 进类群分量同时为零。每个子域上的共轭理想比生成群阶又有只依赖 p、次数的统一整除式。

- [**R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field**](results/R2119-all-exact-order-class-numbers-on-the-actual-torsion-coordinate-field.md) 已证明。整点在整个 p 挠横坐标域上，所有非平凡旋转角的实对数同时具有 pH 量级，各精确阶都有整指数公式。h_K>1 且 H≤p^{2+o(1)} 时，每个在 p 分歧的精确阶类数因子几何均值至少 p^{2/3+δ}，相对类数至少 p^{(2/3+δ/2)(p²−1)/2}。

- [**R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side**](results/R2119-a-common-tate-normalization-and-simultaneous-ray-orders-on-the-odd-side.md) 已证明。在实际 K(μ_p) 最大实子域的奇角各层，统一配对根和 Tate 根可精确消掉坐标差的首单位。所有余下共轭方向的射线类群直积中，极点理想比共同生成群的阶仍整除同一个 Δ_m，不按模数数目重复支付。

- [**R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders**](results/R2119-the-odd-pole-ideal-with-the-exact-multiplicities-and-simultaneous-class-orders.md) 已证明。非整点在 K(μ_p) 的最大实子域内，可对每个极点统一选一处上方素理想。保留实际重数 −v_q(j)/p 后，其乘积在 ω ε_K 整 p 进类群分量严格为零。所有奇角子域上相反理想的共轭生成群阶同时整除只由 p 与子域次数决定的显式整数。

## 当前缺口和工作文件

有许多饱和角仍允许全部必要的类数增长。须把非零局部化同其它必要同余联立。

以全部坐标差比间的局部 Hilbert 符号检测随提升变化的剩余限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
