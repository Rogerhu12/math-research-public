# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：08ccb2a1baad60ee44e41fe0434d948ce981ceb9。

## 近期已证明

- [**R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain**](results/R2119-two-tests-over-the-prime-field-and-a-single-orbit-test-for-the-split-rational-division-chain.md) 已证明。用不变微分恒等式把分裂异常素数下的除点幂次检验化为素域上两式。第一式的系数由一阶递推给出，第二式抽取普通 p 分点多项式的稀疏系数。整条链必须留在同一组公共根内，末步落到原超奇异值。

- [**R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths**](results/R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths.md) 已证明。固定 17 与 19 两条非复乘辅助曲线，预选同一组局部生成元后，不论原标记是否可除，普通类群按范数的逆极限都有指定的秩 72 商。任意加入原曲线的分点层及去掉 p 与全部真极均保留，有限层的损失由两个实际可除指数精确截断于所构造的商。

- [**R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences**](results/R2119-a-sharp-local-multiplicative-cutoff-for-high-full-differences.md) 已证明。非循环第三层起末轴八次差分使任意完整类在 pD 以上无分歧。对满足此界且乘法有限的类，完整 Kummer 条件等价于乘法单位深度严格超过 (p+2)D。未达新门槛时精确算出加性误差的最后跳。

- [**R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step**](results/R2119-a-global-power-equation-and-a-small-polynomial-test-at-the-split-exceptional-prime-for-every-rational-division-step.md) 已证明。分裂异常素数的每个原 Mordell 除点满足显式 Eisenstein 域 p 次幂方程，整链只需同一组二三进修正指数。由真实极点符号另得模 p² 的范数限制。对固定修正数据，每个除点的立方横坐标模 p 都落在同一 (p−1)/6 次非零多项式的根中。

- [**R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails**](results/R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md) 已证明。固定 17 或 19 的椭圆商标记不可被 p 除时，预先只依 r,p 选定一个次数为 p 的多项式量级上界的域，与原 r 射影域合成后，普通类群即便去掉 p 和所有真极仍有维数 34 或 38 的指定模 p 商。不需 p 处接触假设。

- [**R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves**](results/R2119-uniform-complete-splitting-from-division-on-the-two-fixed-non-cm-elliptic-modular-curves.md) 已证明。固定取 17、19 的 X₀(r) 非复乘椭圆曲线。若原来的增强标记在自身射影分点域上可被 p 除，除去 o(H) 的真极质量，原 r 射影域与固定曲线的 p 分点域同时完全分裂。两商都可除时这些极中 q<p⁴/16 还强迫两条曲线迹相同。

- [**R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line**](results/R2119-two-prescribed-cubic-nonresidues-on-the-direct-part-of-the-odd-unit-line.md) 已证明。在奇纯三次单位线浅层，直接支撑中整除 c²+c+1 的素数对 2 与 p 的加权立方剩余和精确为 a 与 ma。除 c≡1 模九外二者都在此支撑非立方。全部该类素数对 3 的加权和也有显式公式。

- [**R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers**](results/R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers.md) 已证明。原点可被分裂异常素数 p 的 t 次幂整除时，对每个 0≤b<a≤t 的非对称复乘零化理想，A、A−1728B、B 三处对应部分的对数均为 12φ(p^a)φ(p^b) 乘除点典范高度，绝对误差 O((a−b+1)log p)。至少强迫 3t(t+1)/2 个相异素数。

## 当前缺口和工作文件

尚需排除随 p 变化的公共根和可行末边。即使无末边，也只推出原标记在 p 处本原。

在惰性素数上分别计算全 p 分点多项式的第一阶退化和末步 Frobenius，再比较超奇异条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
