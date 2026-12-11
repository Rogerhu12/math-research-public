# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e833bced25589536e8c982048e9b77e48b8418b6。

## 近期已证明

- [**R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical**](results/R2119-a-strict-half-power-probe-at-seven-modulo-twelve-for-any-rational-cubic-radical.md) 已证明。任意非立方有理数的三次分歧支撑为 R（略去 2、3）。证明存在 q≡7 mod12，q∤6R，使该数在 q 处不是立方，且 q≪(20+R)^(1/2−c)，c>0 绝对有效。用六阶扭曲的非负有理系数，在指定剩余类中保留严格指数。

- [**R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period**](results/R2119-twice-the-induction-precision-for-split-traces-and-the-dyadic-tate-period.md) 已证明。在 Q(√−2) 诱导深度为 s 的二处分裂基本型商上，Tate 周期的 log₂(q)/(4ord₂(q)) 与 2 同余至深度 2s。每个好素数 ℓ≡1 mod8 的迹也确定至 2s，符号由固定二次剩余符号给出。只用 2p² 层的局部型，无需 Eisenstein 同余。

- [**R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type**](results/R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md) 已证明。固定基本型的一个二进嵌入，对全部分裂 Eisenstein 新形式及其上方嵌入同时求和。各嵌入取所有 Frobenius 固定标记的最小斜率赋值 b 截至一，则 Σ(1−b)≤1。故每个轨道的平均 b 至少为 1−1/[F:E]。任一单位斜率迫使恰一个分裂提升且没有反号提升。

- [**R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level**](results/R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level.md) 已证明。在 Q(√−2) 诱导的基本型二进系统上，非分裂正规化子加二级的雅可比簇 Tate 格在好 Hecke 代数上自由秩二。排除旧部后用满射影层的图留数及两种有限环面的不变量比较，约化到一个尖点的首个系数。负号商的每条 p 惯性线因而在对应整代数上自由秩一。

- [**R2119-a-second-lift-forces-dyadic-classes-even-at-full-induction-depth**](results/R2119-a-second-lift-forces-dyadic-classes-even-at-full-induction-depth.md) 已证明。当基本型商在模 2 上已完整诱导时，任何另一相同剩余系统、相同 p 型的提升都给出非零 Sha[2]，同号也可以。对原整系数模型及两个负扭曲，若同余深度为 t≤1，则每个相应素位的维数至少为剩余次数乘 ⌈et/2⌉。没有此类只可能在单一分裂提升且局部系数域等于型域时。

- [**R2119-opposite-steinberg-signs-and-the-ramification-module-at-two**](results/R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md) 已证明。在固定基本型和二进剩余系统内，二处分裂新形式数减非分裂数恰为零或一。仅 Q(√−2) 诱导系统多一个，且任意多个好 Hecke 算子的联合特征多项式模 2 只差指定的 CM 一次因子。由此得到全部反号同余深度之和的下界。

- [**R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class**](results/R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class.md) 已证明。在同一基本型 Eisenstein 有理同源类内，二主 Sha 的大小下界适用于每个原始商。整化同源的局部比为 2^(3a+c−4m) 且指数非负。因而 log p>10^7 时原商的二主 Sha 大小至少 2^(0.00075φ(p+1))，允许群本身无穷。

- [**R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists**](results/R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md) 已证明。对 p≡2 mod3、二处分裂且含指定 Eisenstein 同余的基本型商，取整系数环作用的同源模型。该模型及 −1、−2 两个扭曲的 Sha[2] 维数均至少为系数次数的 0.0015 倍（log p>10^7），p 分裂于 Q(√−2) 时直接有四分之一的下界。无需假设整个 Sha 有限。

## 当前缺口和工作文件

还要证明这个探测素数必在实际同余的 Hasse 界之外，尤其要处理 q 整除 j 但不在所选支撑的情形。

把两条二挠根式以判别式指定的符号相乘，比较四挠 Frobenius 与在 j=0 处约化的两条曲线。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
