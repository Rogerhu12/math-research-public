# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：fe98ca013c72f9326380e27e8e051942e53bafc3。

## 近期已证明

- [**R2119-everywhere-unramified-common-division-fields-and-relative-class-group-quotients**](results/R2119-everywhere-unramified-common-division-fields-and-relative-class-group-quotients.md) 已证明。匹配有理扭曲可同时在任意预选有限地点集上取平凡局部平方类和局部 n 倍点。加入原 n 挠点和两个扭曲符号后，公共 n 除点扩张在所有有限处不分歧、在指定处全分裂，给相对理想类群的满 E[n] 商，两条曲线的同一有理点对实现。对 X^{1/(g+1)}/log²X 量级的独立平方类可一起实现，并在共同合成域上得独立的类群商。

- [**R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists**](results/R2119-identical-division-point-fields-over-the-rationals-on-two-different-elliptic-twists.md) 已证明。给出有理数域上的等价命题。每个充分大的实际异常素数 p 都迫使无穷多对同 j、互为非平凡二次扭曲的有理曲线，各有一个有理点，其选定 p 除点在未加任何挠点时已生成同一个 p² 次域；满像时绝不可能。对同一 Cartan 域的所有真水平 n 同时给出 n² 次公共域和全部挠点域上的精确图关系。固定 n 有 ≫X^{1/(g+1)}/log²X 个独立平方类，g 为所构造超椭圆曲线亏格。

- [**R2119-a-rational-hyperelliptic-curve-through-the-full-cartan-graph-at-all-actual-depths**](results/R2119-a-rational-hyperelliptic-curve-through-the-full-cartan-graph-at-all-actual-depths.md) 已证明。对同一实际 Cartan 域 K 的任意充分大真水平 n（含合数及高次幂），在 E 与 E 的 K 扭曲的有理图商上构造几何整的有理除子。其正规化为有有理 Weierstrass 点的超椭圆曲线，亏格 Oε(n^{1/4+ε})，到图商的映射诱导全部 p|n 的模 p 同调满射。取 d=3(2N+1) 在每个 p|n 非剩余，用三平方表示指定二挠点重数，使 Kummer 曲面上严格变换为有理光滑负二曲线。适用于任何高度。

- [**R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion**](results/R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion.md) 已证明。固定 E 和同一 Cartan 二次域 K。真异常幂乘积的每个非平凡因子 n，都能在一个六次扭曲族和有限局部开条件下由同一对 K 点实现。对 n 中每个 p^r，加入全部挠点后的联合 p 进平移像恰为指定反辛 Cartan 元的模 p^r 图。还可同时指定有限个其他大素数上满平移。所有非零组合逐素仍取满，指数乘积可达真实深度乘积的平方。可取前条数量级的不同二面体扭曲。

- [**R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth**](results/R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md) 已证明。对任意非 CM 有理 E、二次域 K 和其上任意二次扭曲 B，加入 B 全部挠点后，任意 m 个模 p 独立的 K 点的 p 进联合平移像 W 含 p^e 倍全格。e 是原 E 在符号域 K 的真实 Cartan 深度，p>37。指数为平方，至多 p^{2e⌊m/2⌋}。两点时恰为模 p^r 的单个图关系，0≤r≤e。逐素分析证明加入所有其他挠点不再损失任何平移，包括其他异常素数同时存在的情形。

- [**R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect**](results/R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect.md) 已证明。在每个实际异常 p 的二亏格族上，相对判别式范数 ≤X 的扭曲中，至少 ≫_{E,p} X^{1/3}/log⁷X 个在全部非零组合上有同一 p² 次除点域。这些二次域与各自共轭域在 K(E[p]) 上一起线性无关，每个四次域的正规闭包是八阶二面体扩张。取共同合成域后，每对点的相同除点域与其他各对（含共轭）全部独立。无整性或高度限制。

- [**R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence**](results/R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence.md) 已证明。对每个实际异常 p>37 和任意非标量范数负一的 Cartan 元，在原 Cartan 二次域 K 上存在一个六次扭曲族及非空局部开集。开集中每个 K 参数的扭曲曲线都有两个模 p 独立的 K 点。加入 p 挠点后，所有非零线性组合的 p 除点域完全相同、次数均为 p²。反之若原残余满像，则所有二次域和全部二次扭曲上任意两个模 p 独立点的联合次数都是 p⁴。给出无高度和分母限制的双向归约。

- [**R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum**](results/R2119-subpower-multiplicity-of-a-fixed-contact-boundary-across-the-entire-large-minimum-spectrum.md) 已证明。固定原 j 分母素因子数上界。r≥c√p 的全部实际极化中，同一扭曲和同一接触边界（允许正负）至多出现 Oε,c(p^ε) 次。故有至少 p^{1/2−o(1)} 个不同的实际匹配类，且在同一三维簇的同一 Kummer 商上，不同极化合计至少这么多个互异非挠点，均在同一个 F 上有理。用模 p 同一直线内的短向量强制秩至多四，再由对偶格取值把各二元型限制到有界多整数的表示。

## 当前缺口和工作文件

有界分支集和局部整性没有排除随原 n 挠点域变化的二次相对类群。还要同时控制任大 p 和单个实际例外，不能把给定 p 的定性有限性当作绝对限制。

继续确定单个除点域的全部公共子域，研究形如 E[n] 的相对类群商必须来自两个不同扭曲有理点的额外后果。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
