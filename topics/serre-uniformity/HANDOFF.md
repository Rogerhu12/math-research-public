# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1da1cb92c7bfdeceaab1431e7fbd0b3f50a0f154。

## 近期已证明

- [**R2119-the-regular-principal-spectrum-has-constant-bad-height**](results/R2119-the-regular-principal-spectrum-has-constant-bad-height.md) 已证明。对原曲线所有正则主系支撑的迹零 Hecke 方向，完整坏高度在半稳定图上恒定。于是新 CM 族提供 ≫p(log p)²/loglog p 个代数独立、坏项精确为零的二次 Chabauty 方程。

- [**R2119-short-joint-correspondences-on-linear-markings-with-unbounded-artin-fields**](results/R2119-short-joint-correspondences-on-linear-markings-with-unbounded-artin-fields.md) 已证明。在全线性标记上对有限类型、实际 Artin 表示及新形式的联合共轭轨做整数插值。用真实 Frobenius 矩阵消挠，允许任意分歧和非平凡中心特征。所得短对应的高度界不含 Artin 域次数与导子损失。

- [**R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series**](results/R2119-a-linear-family-of-simultaneous-cm-traces-from-prime-level-theta-series.md) 已证明。Gross 三元 theta 提升和 Kowalski–Michel 的自然计数给出 ≫p 个不同基本判别式的独立 CM 列，皆可配到互异素级中心值非零形式。原非分裂正规化子曲线获得维数 ≫p(log p)²/loglog p 的单个 CM 类生成的有理 Hecke 商，秩等于维数。

- [**R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces**](results/R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md) 已证明。首个提升方向若杀全部惰性 CM 迹，则其所有 Hecke 平移都在超奇异完美配对下正交于所有互补偶权的一阶 Rankin–Cohen 括号。利用两组三角 Hecke 作用的孤立分量，即使两权同时非正则也成立。

- [**R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction**](results/R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md) 已证明。对次数小于 p、在超奇异点模 p 消失且常数项为零的多项式，惰性 CM 迹除以 p 的加权生成级数是权 2p+3/2 的尖点形式。由此首个提升方向只需检验判别式绝对值 ≤p，特征形式更只需基本判别式。

- [**R2119-bounded-oscillator-detection-for-the-coupled-cubic-and-all-rational-denominators**](results/R2119-bounded-oscillator-detection-for-the-coupled-cubic-and-all-rational-denominators.md) 已证明。把耦合尖点表示写成两个振子平面，用有限个有界 Eisenstein 范数对应的频率在任意剩余特征 ℓ>p+1 命中一个非零投影矩阵元。由此 [u±1] 在 2、3、p 均分歧的每个方向都满足去 6p 支撑 C≥p^{1−o(1)}，允许任意有理分母。

- [**R2119-a-disjoint-allocation-of-simple-central-zeros-and-a-common-cm-generated-quotient**](results/R2119-a-disjoint-allocation-of-simple-central-zeros-and-a-common-cm-generated-quotient.md) 已证明。对每个大 p，有效选出 ≫p/log p 个 D≈p/log p 的惰性基本判别式，每个配 ≫log²p/loglog p 个互不复用的简单中心零点且匹配扭值非零。由这些小判别式的有界整数组合生成一个维数 ≫p log p/loglog p 的确切同秩商。

- [**R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality**](results/R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality.md) 已证明。有效选取 ≫p/log p 个惰性判别式，各精确惯性标号上的 CM 迹投影秩按不可约多项式在 2 的赋值加权后，平均至少为族大小的 3/4−o(1)。每个标号上有相应数量的互异简单中心零点。所得整行列式损失界也适用于每个子族。

## 当前缺口和工作文件

正则主系无需确定有理点落在哪个坏分量，但也不能从这些方向区分各分量。须控制辅助处共同根或者引入环面谱。

研究实际环面部分对坏图上的高度贡献，特别是经分歧扩张后的半周期与已有超奇异差的兼容。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
