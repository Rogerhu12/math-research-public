# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e9fdbcb2a0da724f9e453e93fe79ab0160299bad。

## 近期已证明

- [**R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction**](results/R2119-the-minimum-analytic-base-and-uniform-obstructions-over-every-inert-quadratic-direction.md) 已证明。在所有有可解 Lie 代数的有理 Galois 解析底上，原分点塔存在无限未分歧且 p 全分裂商要求 p 处至多二次扭后好约化。此时底的最小维数在整点为一，在非整点为三。每个 p 惰性的不同虚二次域都能替代原反圆分方向，原射影相对群恰为 U(a,1)，由此得到不损失轴向层数的同时类群商。

- [**R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds**](results/R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds.md) 已证明。用三段平方根参数和四次加法平移，在每个固定剩余尖点对两种奇偶性证明乘法支撑的二重积集有正密度，支撑至少为 p 的平方根量级。两条适用二次行的原非整点去 p 导子至少 p^{5/2−ε}，有利二进型的虚符号 S3 三次域判别式至少 p^{1/2−ε}。

- [**R2119-one-radical-removes-all-pole-inertia-with-exact-finite-level-control**](results/R2119-one-radical-removes-all-pole-inertia-with-exact-finite-level-control.md) 已证明。在原剩余射影域合成反圆分第 m 层后，只加入 p^n 次单位根和原 j 的一个 p^n 次根，即可把未分歧且 p 全分裂商公式中 t 精确替换为 max(t,n)，其余参数不变。两塔取极限时，无论分母，存在无限商当且仅当 p 处至多二次扭后有好约化。

- [**R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups**](results/R2119-the-class-exponent-cost-of-the-initial-unramified-layers-and-exact-derived-groups.md) 已证明。取 k=min(2a,t)−1。若反圆分塔起始未分歧长度 s_K>0，符号域的类群有 p^{s_K+k} 阶循环商。起始全分歧时有 p^{k−h} 阶循环商。计入真极点的射线类群有更强的 p^{s_K+2a−1−h} 阶循环商。给出各层未分歧、p 全分裂商的阿贝尔化与全部导出群。

- [**R2119-exact-unramified-projective-quotients-at-every-finite-anticyclotomic-layer**](results/R2119-exact-unramified-projective-quotients-at-every-finite-anticyclotomic-layer.md) 已证明。对任意原异常对，在射影剩余域合成反圆分 Z_p 层的底上，精确计算原射影全塔内处处未分歧且 p 完全分裂的最大商。计入局部与全局 Cartan 深度、每个真极点的乘法惯性和反圆分塔的初始未分歧层。无限商存在当且仅当 j 整且 p 处至多二次扭后好约化。此时逐层对数次数最终是斜率三的精确一次式。

- [**R2119-a-dual-large-sieve-for-the-binary-rankin-moment-and-a-near-linear-density-one-bound**](results/R2119-a-dual-large-sieve-for-the-binary-rankin-moment-and-a-near-linear-density-one-bound.md) 已证明。按原二挠权一形式的真实尖宽分组，倒换尖点后用分数间距和大筛，将标准表示消失角数压至 C p^{o(1)}/L(1,χ)²。上一条两类有理原点的三次域判别式下界提高至 p^{1/3−ε}，密度一时为 p^{1−ε}。整点不需符号条件，只要二挠像为 S3 即有有效近线性下界。

- [**R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation**](results/R2119-an-original-cubic-discriminant-bound-from-the-binary-standard-representation.md) 已证明。对原二挠域为 S3、二次子域虚，且二不分歧并在二次域惰性或二处惯性二阶的所有曲线，证明一个非零二挠点所生三次域的判别式 C≥p^{1/6−o(1)}，有效指数 2/15。密度一时为 1/2 和 2/5。用标准表示对应的三次反圆分角色消去同一原点的投影，真极点的整首项和整点的 S 单位界分别完成两支。

- [**R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation**](results/R2119-a-simultaneous-first-moment-with-the-full-binary-artin-representation.md) 已证明。用整个 S3 标准表示作 Rankin 扭曲。二次子域为虚、二在二挠域不分歧且在符号域惰性，或二处惯性二阶时，对 C≤p^{1/4} 的标准表示导子，偶主系中未检出中心非零的角角色至多 Oε(C^{2+ε}p^ε)。保留二旧修正、真实局部符号和所有公因子。有效版本把 C 指数改为 5/2。

## 当前缺口和工作文件

这些条件同时落在每个不同辅助方向上，但底仍含实际剩余射影域和非整情形的根式。要证明无界反例不可能同时实现这些类群商。

判定维数三的最小底究竟必须包含什么方向，特别是原分母有多个真极点时能否消去圆分方向。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
