# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：372a8425809b0be71e15889f3fb13c0495a6fb6e。

## 近期已证明

- [**R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths**](results/R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths.md) 已证明。同时处理连接理想的两个坐标。借助两条短线性形式和三维不定二次型，证明同一非主实际域全部增强层乘积 P≪_ε D^{7/16+ε}，整 j 时 P₀≪_ε D^{7/32+ε}。仅排除少量能用小平方范数代表的差类，保留任意复合模数和公因子。

- [**R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching**](results/R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching.md) 已证明。实际二挠 S₃ 的二次域等于 Cartan 域且二处惰性时，精确给出三次相对方向在本位和二处的两个检验。每个相消方向均有 1≪(DZU_s)^ε h_K√D(p^{-n}+ZU_s/p^{2n+k})。两方向都相消、小判别式、所有极点双深时，D²U≥p^{(8n−2)(1−o(1))}，其中 U 是全部非立方正接触素数乘积。

- [**R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product**](results/R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product.md) 已证明。任意同一实际非主 Cartan 域 K 的全部异常层，增强乘积 P≪_ε D^{9/20+ε}。特别整 j 或全部极点双深时原层乘积 P₀≪D^{9/40+ε}。取任意可变曲线和不同素数的不同深度，无相对同余假设。由跨类对偶理想配对突破平方根界。

- [**R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value**](results/R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md) 已证明。若同一变化实际域的增强乘积 P≥D^{2/5}，则至少 D^{1/2−o(1)} 个不同普通理想类各有范数 ≤D^{1+o(1)} 的整理想，其增强 Artin 读数与范数同余由同一小整数确定。保留分母，不要求其与 P 互素。用 Burgess 把实际分裂迹样本压到 D^{0.79} 以内。

- [**R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes**](results/R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes.md) 已证明。比较两个迹平面的对偶理想范数。固定本原连接理想 J 和生成元模 P 的读数后，用 J 的整除性和配重有理逼近把候选数压到 D^{o(1)}(1+√(DL)/P)(1+D/(P^{3/2}L^{1/4}))，L=NJ≤O(√D) 非平方。允许复合 P、迹分母与 P 不互素。

- [**R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception**](results/R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception.md) 已证明。二处分歧且符号相消时，任意原深度 n，奇深真极点和深度未达 2n 的真极点并集乘积 C 满足 1≪(DC)^ε h_K√D(p^{-n}+C/p^{2n+k})，k 是最浅 p 深度截到 2n−1。无本位约化和同余例外。若 D≤p^{(1−δ)n} 则 DC≥p^{(2n+k)(1−o(1))}，只含真极点。

- [**R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line**](results/R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line.md) 已证明。对 p 处匹配的原始野超尖点型，在所有变化二次域上给出全角族的中心非消失判据。若二处符号型或 Steinberg 匹配且全部中心值为零，则 1≪s(Dc)^ε h_K√D(1/m+c/(rm²))，其中 s 是方向核大小，m|r|m²/p。无类数、导子次数或分歧重合限制。

- [**R2119-direction-and-norm-counting-for-all-pairs-of-moving-quadratic-ideal-classes**](results/R2119-direction-and-norm-counting-for-all-pairs-of-moving-quadratic-ideal-classes.md) 已证明。任意变化的二处不分裂虚二次域和任意奇导子 c，对每一对普通理想类任意指定一个 p 进方向，证明模 m 的嵌入重合且模 r 的方向相同的非平凡有序对至多 (Dc)^ε h_K²√D(c/m+c²/(rm²))，m=p^n，m|r|m²。适用于非平方自由导子和分歧素数。

## 当前缺口和工作文件

同一稠密理想集合的每一对都受约束，但对固定差类的计数仍允许判别式远超原层。需利用多个差类同时成立或转向上界。

检查多个连接理想形成的三角关系及原迹平面的短向量。继续寻找适用于任意判别式的全局约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
