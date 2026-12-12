# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5d4323e50ca2915d92d2cc61def75de801ba2dd2。

## 近期已证明

- [**R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre**](results/R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) 已证明。p≡1 mod8 的实际整 j 满足 K=Q(√−|j−1728|)，判别式为奇数，二进赋值只可能为 0、4、至少 12。所有反射分歧素数 r≥5 共享同一四次射线符号。每个 1 mod4 的素因子 r∣j−1728，包括偶重因子，均为 A²+4p²B²。按实际域分裂型把两种符号检验延伸到偶重因子。

- [**R2119-the-quartic-ray-character-of-the-actual-1728-obstruction**](results/R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md) 已证明。对任意 p≡1 mod8，1728 上两个独立标记特征的反射符号可由 Q(√−p) 上任一指定局部阶的四次射线类特征算出，仅差一个共同常号。导子在 p 上指数一，在二上按 −4 是否八次幂恰为零或二。分裂素数上也得到无标记的显式禁号对。

- [**R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range**](results/R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range.md) 已证明。任一检出的非二次实际旋转投影，在所有联合嵌入、所有有限处均给出逐盘非恒定且每个尖点为简单零的配对方程。复乘局部型恰删去两个四阶权，其他阶用点空间上两个中心化子嵌入的互换证明标量对数单射。因此全部 p 在 h_K=o(p³) 时均有这种方程。

- [**R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field**](results/R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field.md) 已证明。对实际旋转特征 θ⁴≠1，即使新形式的复乘域包含在特征域内，非零 Heegner 投影也强制两个方向各恰为秩一。通过 σ² 分离两种权，σ 互换复乘直线，单个 Kolyvagin 素数的互反关系足以排除第二个独立点。因而不再损失最小非剩余因子，全部 p 的类数范围统一为 o(p³)。

- [**R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists**](results/R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists.md) 已证明。非 CM 模因子任一 Hecke 嵌入下的单个标量对数，在点模挠并沿该嵌入扩至代数数以后仍单射。满标记配对方程因此覆盖四阶及一切非二次特征，允许全部内扭，并在每个检出的联合嵌入和每个有限处同时有简单尖点。

- [**R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character**](results/R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character.md) 已证明。对 p≡9 mod16 的全部素级二进 Eisenstein 形式及其 p 扭，实际虚符号中允许一个二类投影阶恰为二的奇素数或判别式八，再添任意多权小于 e 的素数（e=1 另有互反条件）。所有这类虚扭的中心值均非零，实际符号域上不增秩。相应的实扭也得到精确秩。

- [**R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists**](results/R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists.md) 已证明。在非 CM 秩一旋转范围内，所有实际满标记在每个有限处都满足一个逐盘非恒定的对数方程，每个几何尖点均为简单零，并给出归一极点深度界。包括 p 处小惯性及 p² 级内扭，作用按同一实际特征匹配。

- [**R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings**](results/R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings.md) 已证明。令 κ_p 在 p≡1 mod4 时为 1，否则为最小正二次非剩余加一。实际符号域类数满足 12κ_p b h_K/w_K 小于满层 gonality 时，存在阶不整除四的实际旋转特征，在 p 或 p² 级非 CM 新形式上有非挠 Heegner 投影，两个方向都恰为秩一。对所有 p 覆盖 h_K≤p^{3−1/(4√e)−ε}。

## 当前缺口和工作文件

同一符号和表示条件已同时约束原点及其实际分歧域，但仍未强制出现取禁号的因子，也未处理全部 p 的绝对排除。

在反射素数自身的坏 CM 约化处校准共同符号、纳入三，并检验 j 的素因子与 j−1728 之间的相容性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
