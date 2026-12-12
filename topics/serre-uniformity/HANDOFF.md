# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6a79055e76f3222c14a08044067d3e03974b4b0f。

## 近期已证明

- [**R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles**](results/R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles.md) 已证明。建立 Cartier–Kronecker 在 q=p 的除 p 边界恒等式及其转置。由此两位数字均非零的所有非平凡非圆分偶权上，局部本原性与对偶同时成立，配对仍自动消去。

- [**R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes**](results/R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes.md) 已证明。每个坐标子域上，实际单位指数商的旋转不动部分在 ℓ≥5 时恒零，原 K 的 ℓ 类群恰等于上层不动类群。D>4 时连 2、3 也确定，单位指数商的不动部分至多有一个由 j 和 p 决定的三阶例外。

- [**R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios**](results/R2119-the-full-interior-rectangle-of-tate-dual-local-coordinate-ratios.md) 已证明。在好约化及二次扭好约化的每个超奇异提升，两个 p 进数字都在 2 到 p−2 的偶权上，坐标差比局部非零与 Tate 对偶权非零等价。给出完整读数和全局饱和推论，全部这些互补 Hilbert 符号自动平凡，含末行。

- [**R2119-the-dyadic-saving-in-the-joint-angular-defect**](results/R2119-the-dyadic-saving-in-the-joint-angular-defect.md) 已证明。在前一联合计数中剥离两个伯努利族强制的 2 幂，局部及全局饱和奇角的统一下界提高为 1.49p/log p。

- [**R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows**](results/R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows.md) 已证明。在两个 CM 比较行，至少 (½ log(π²/√D₀)−o(1))p/log p 个奇角同时局部及全局饱和，两行都可取常数 0.79。无需伯努利正则性。

- [**R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index**](results/R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index.md) 已证明。加性约化的两类 CM 比较行上，奇 j≥3 局部饱和当且仅当 B_{p−j} B_{j,ε₀} 模 p 非零。解析计算辅助 CM 曲线的圆分单位乘子，无需实际符号域等于比较域。

- [**R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts**](results/R2119-the-local-odd-angular-index-test-and-its-variation-on-supersingular-lifts.md) 已证明。每个奇 j≥3 的实际角单位在 p 处饱和当且仅当 ℘ 展开的第 (p+1)j−2 项模 p 非零。给出随提升参数的精确多项式和次数界。其余加性约化行可直接用相应的 CM 方程作同一检验。

- [**R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal**](results/R2119-first-cartan-exit-and-the-two-divided-classes-of-the-actual-pole-ideal.md) 已证明。横坐标差比值在 t²、t^{2p} 两权上模 p 非零当且仅当实际正规化子深度恰一，含任意极点、全部 p 处局部类型。深度至少二时，同一极点理想的重数还能同时除以 p 后在两权消失。整点情形相应最高阶指数至少被 p² 整除。

## 当前缺口和工作文件

剩下零数字轨道含两个不同深度，较深读数超出通常的模 p 展开。在整体类群上还需额外限制。

分离零数字轨道的第二读数和浅层的原始回返项，检查是否给出非自动斜率。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
