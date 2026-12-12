# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6d77027cf76159908a86b40422224bf4e66da1e9。

## 近期已证明

- [**R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character**](results/R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character.md) 已证明。对 p≡9 mod16 的全部素级二进 Eisenstein 形式及其 p 扭，实际虚符号中允许一个二类投影阶恰为二的奇素数或判别式八，再添任意多权小于 e 的素数（e=1 另有互反条件）。所有这类虚扭的中心值均非零，实际符号域上不增秩。相应的实扭也得到精确秩。

- [**R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists**](results/R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists.md) 已证明。在非 CM 秩一旋转范围内，所有实际满标记在每个有限处都满足一个逐盘非恒定的对数方程，每个几何尖点均为简单零，并给出归一极点深度界。包括 p 处小惯性及 p² 级内扭，作用按同一实际特征匹配。

- [**R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings**](results/R2119-forcing-a-non-cm-rank-one-rotation-on-full-markings.md) 已证明。令 κ_p 在 p≡1 mod4 时为 1，否则为最小正二次非剩余加一。实际符号域类数满足 12κ_p b h_K/w_K 小于满层 gonality 时，存在阶不整除四的实际旋转特征，在 p 或 p² 级非 CM 新形式上有非挠 Heegner 投影，两个方向都恰为秩一。对所有 p 覆盖 h_K≤p^{3−1/(4√e)−ε}。

- [**R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve**](results/R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) 已证明。所有 p≡1 mod8 时，1728 上被四阶自同构保持的各非分裂标记按旋转奇偶恰给出两个独立二次 Kummer 特征。即使预先规定全部高斯射影除法数据及任意有限个有理二次符号，完全分裂类仍排除恰 1/4，符合条件的反射类排除恰一半。整 j 时反射素因子的允许值只剩三个共同符号参数。

- [**R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings**](results/R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md) 已证明。全射影标记模曲线有一个几何上等于 X(p) 的有理模型，CM 标记仍在同一个导子 p 环类域上。取 5 处 Frobenius 精确杀挠，以单个下降 5 同源靶点排除主除子抵消。由此 h_K=o(p³) 已强制某个非二次实际旋转特征有非挠 CM 投影，h_K≤p^{3−ε} 可取满阶 m。

- [**R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet**](results/R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet.md) 已证明。实际 p>37 取 b 为 p≡3 mod4 时的因子 2 与 p≡2 mod3 时的因子 3 之积。m=(p+1)/b 阶旋转子扩张包含于导子 p 环类域，p 处全分歧。若 4b h_K/w_K 小于 X₀(p) 的 gonality，则不假定导数非零便有非二次实际旋转特征可用配对对数检验。更给出指定阶 d 的判据，h_K≤p^{1−ε} 时可取满阶 m。

- [**R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field**](results/R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field.md) 已证明。固定实际射影除法域的非二次旋转特征，若相应素级 Heegner 投影非挠，两项相反 Fourier 对数与固定 Heegner 对数的行列式必须为零。其微分在每个满基分支非恒零，所有尖点均为简单零，给出真极点归一深度的局部显式上界。

- [**R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions**](results/R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md) 已证明。p≡1 mod8 时给出任意有理点对的有理二挠 Kummer 平方类。符号由实周期两端决定，p 指数由有理超奇异类在二类群中模四的位置决定。特别 p≡17 mod24 时，整 j 也须在每个 v_r(j) 非三倍的 r≥5、r≠p 上满足同一个显式二次检验。

## 当前缺口和工作文件

两个及以上重素因子或二类投影平凡的素因子仍可能出现。尚须强制原点在相应反不变部分给出非挠点，或把不增秩与标记的局部约束结合。

把 1728 相遇符号降到 Q(√−p) 的射线类特征，检验其对重素因子的限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
