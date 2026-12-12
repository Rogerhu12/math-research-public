# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：da3facb31cb63150d9dad58222dc31db2068ac9c。

## 近期已证明

- [**R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre**](results/R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) 已证明。对同一非主实际域任意全部异常层证明 P≪_ε D^{3/8+ε}，整 j 时 P₀≪_ε D^{3/16+ε}。更一般地，模数超过 D^{3/8+ε} 时，多项式角特征在范数 D^{1+o(1)} 上的一个固定小分母读数不能占据 D^{1/2−o(1)} 个类。用类群整张乘法表代替逐秩排除。

- [**R2119-from-short-ideal-columns-to-the-full-class-multiplication-table**](results/R2119-from-short-ideal-columns-to-the-full-class-multiplication-table.md) 已证明。证明任意范数 ≤D^β、β>1/4、数量 D^{β−o(1)} 的小理想列与全部普通类行的乘法表，在 D^{-o(1)} 密度上已有任意固定阶非零子式。以类差二阶矩选取每个平移的一对列，线性消元恢复全类群两边的稠密秩分解，继而矛盾。

- [**R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible**](results/R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) 已证明。虚二次域中每类任选一个多项式范数理想，以主理想取生成元的乘法延拓为值。证明其类群乘法表在任何 D^{-o(1)} 密度的边集上都不能满足固定秩分解。用多重 Cauchy 方盒得到交换矩阵和同一有界扩域上的特征值，再由分式理想乘法能量排除，不需要固定阶类群挠的幂节省。

- [**R2119-the-different-in-the-intersection-of-the-translated-row-space-and-its-conjugate**](results/R2119-the-different-in-the-intersection-of-the-translated-row-space-and-its-conjugate.md) 已证明。对同一非主 Cartan 域的全部增强乘积，证明 P≪_εD^{49/116+ε}，整 j 时原层乘积 P₀≪_εD^{49/232+ε}。行空间与共轭相加时，不同理想在每个新维数上各给一份因子，含二处分歧。

- [**R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height**](results/R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height.md) 已证明。对近临界增强乘积的公共平移理想，构造同一有理列格及 K 行空间 V，使 D^{1/2−o(1)} 个不同类的行各自在稠密子集上延拓到 V。用子格指数和最大子式的同步稳定，把可变类的理想范数下界转入 V 的加权射影高度，额外节省 D^{1/4}。

- [**R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals**](results/R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals.md) 已证明。若增强乘积 P≥D^{2/5}，把公共读数理想乘以范数 D^β 的原始小理想，可取任意固定多行、D^{β−o(1)} 列共同标记。任意两行在 K 上不成比例，即使删到任一同指数列子集。整数列秩 t 和 K 秩 s 满足显式上下界，统一排除 t≤2 和 s=t。

- [**R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths**](results/R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths.md) 已证明。同时处理连接理想的两个坐标。借助两条短线性形式和三维不定二次型，证明同一非主实际域全部增强层乘积 P≪_ε D^{7/16+ε}，整 j 时 P₀≪_ε D^{7/32+ε}。仅排除少量能用小平方范数代表的差类，保留任意复合模数和公因子。

- [**R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching**](results/R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching.md) 已证明。实际二挠 S₃ 的二次域等于 Cartan 域且二处惰性时，精确给出三次相对方向在本位和二处的两个检验。每个相消方向均有 1≪(DZU_s)^ε h_K√D(p^{-n}+ZU_s/p^{2n+k})。两方向都相消、小判别式、所有极点双深时，D²U≥p^{(8n−2)(1−o(1))}，其中 U 是全部非立方正接触素数乘积。

## 当前缺口和工作文件

无界判别式和类数一仍可能容纳孤立的任大异常素数。两次出现 1/4 阈值，分别来自迹样本供给和短理想比的二阶矩。

检查能否用多次平移或不同尺寸的理想绕开 1/4 阈值，同时回到原曲线导子和判别式的反向限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
