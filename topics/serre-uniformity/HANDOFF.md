# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1bcc2d7bb5bc37cf3f24fccb4e498cfb83e80f59。

## 近期已证明

- [**R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field**](results/R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field.md) 已证明。对实际旋转特征 θ⁴≠1，即使新形式的复乘域包含在特征域内，非零 Heegner 投影也强制两个方向各恰为秩一。通过 σ² 分离两种权，σ 互换复乘直线，单个 Kolyvagin 素数的互反关系足以排除第二个独立点。因而不再损失最小非剩余因子，全部 p 的类数范围统一为 o(p³)。

- [**R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists**](results/R2119-one-scalar-logarithm-detects-all-relations-even-with-inner-twists.md) 已证明。非 CM 模因子任一 Hecke 嵌入下的单个标量对数，在点模挠并沿该嵌入扩至代数数以后仍单射。满标记配对方程因此覆盖四阶及一切非二次特征，允许全部内扭，并在每个检出的联合嵌入和每个有限处同时有简单尖点。

- [**R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character**](results/R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character.md) 已证明。对 p≡9 mod16 的全部素级二进 Eisenstein 形式及其 p 扭，实际虚符号中允许一个二类投影阶恰为二的奇素数或判别式八，再添任意多权小于 e 的素数（e=1 另有互反条件）。所有这类虚扭的中心值均非零，实际符号域上不增秩。相应的实扭也得到精确秩。

- [**R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists**](results/R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists.md) 已证明。在非 CM 秩一旋转范围内，所有实际满标记在每个有限处都满足一个逐盘非恒定的对数方程，每个几何尖点均为简单零，并给出归一极点深度界。包括 p 处小惯性及 p² 级内扭，作用按同一实际特征匹配。

- [**R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings**](results/R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings.md) 已证明。令 κ_p 在 p≡1 mod4 时为 1，否则为最小正二次非剩余加一。实际符号域类数满足 12κ_p b h_K/w_K 小于满层 gonality 时，存在阶不整除四的实际旋转特征，在 p 或 p² 级非 CM 新形式上有非挠 Heegner 投影，两个方向都恰为秩一。对所有 p 覆盖 h_K≤p^{3−1/(4√e)−ε}。

- [**R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve**](results/R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) 已证明。所有 p≡1 mod8 时，1728 上被四阶自同构保持的各非分裂标记按旋转奇偶恰给出两个独立二次 Kummer 特征。即使预先规定全部高斯射影除法数据及任意有限个有理二次符号，完全分裂类仍排除恰 1/4，符合条件的反射类排除恰一半。整 j 时反射素因子的允许值只剩三个共同符号参数。

- [**R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings**](results/R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md) 已证明。全射影标记模曲线有一个几何上等于 X(p) 的有理模型，CM 标记仍在同一个导子 p 环类域上。取 5 处 Frobenius 精确杀挠，以单个下降 5 同源靶点排除主除子抵消。由此 h_K=o(p³) 已强制某个非二次实际旋转特征有非挠 CM 投影，h_K≤p^{3−ε} 可取满阶 m。

- [**R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet**](results/R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet.md) 已证明。实际 p>37 取 b 为 p≡3 mod4 时的因子 2 与 p≡2 mod3 时的因子 3 之积。m=(p+1)/b 阶旋转子扩张包含于导子 p 环类域，p 处全分歧。若 4b h_K/w_K 小于 X₀(p) 的 gonality，则不假定导数非零便有非二次实际旋转特征可用配对对数检验。更给出指定阶 d 的判据，h_K≤p^{1−ε} 时可取满阶 m。

## 当前缺口和工作文件

秩一的类数范围已统一，仍须验证复乘直线分裂后单个对数投影的代数独立性，并约束实际点上对数方程的零点。

在实际旋转域上的复乘因子使用同一平方旋转分离对数，再合并二进符号与射线类检验。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
