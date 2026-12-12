# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d23ac0b4575902c3e60978d8dc4de85861bc230f。

## 近期已证明

- [**R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height**](results/R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height.md) 已证明。对近临界增强乘积的公共平移理想，构造同一有理列格及 K 行空间 V，使 D^{1/2−o(1)} 个不同类的行各自在稠密子集上延拓到 V。用子格指数和最大子式的同步稳定，把可变类的理想范数下界转入 V 的加权射影高度，额外节省 D^{1/4}。

- [**R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals**](results/R2119-nonproportional-rows-and-bounded-rank-for-the-translated-dual-ideals.md) 已证明。若增强乘积 P≥D^{2/5}，把公共读数理想乘以范数 D^β 的原始小理想，可取任意固定多行、D^{β−o(1)} 列共同标记。任意两行在 K 上不成比例，即使删到任一同指数列子集。整数列秩 t 和 K 秩 s 满足显式上下界，统一排除 t≤2 和 s=t。

- [**R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths**](results/R2119-two-short-linear-forms-on-the-full-connecting-ideal-and-seven-sixteenths.md) 已证明。同时处理连接理想的两个坐标。借助两条短线性形式和三维不定二次型，证明同一非主实际域全部增强层乘积 P≪_ε D^{7/16+ε}，整 j 时 P₀≪_ε D^{7/32+ε}。仅排除少量能用小平方范数代表的差类，保留任意复合模数和公因子。

- [**R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching**](results/R2119-the-two-relative-cubic-conductors-at-doubled-depth-including-bad-coefficient-matching.md) 已证明。实际二挠 S₃ 的二次域等于 Cartan 域且二处惰性时，精确给出三次相对方向在本位和二处的两个检验。每个相消方向均有 1≪(DZU_s)^ε h_K√D(p^{-n}+ZU_s/p^{2n+k})。两方向都相消、小判别式、所有极点双深时，D²U≥p^{(8n−2)(1−o(1))}，其中 U 是全部非立方正接触素数乘积。

- [**R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product**](results/R2119-below-the-square-root-discriminant-for-the-entire-enhanced-product.md) 已证明。任意同一实际非主 Cartan 域 K 的全部异常层，增强乘积 P≪_ε D^{9/20+ε}。特别整 j 或全部极点双深时原层乘积 P₀≪D^{9/40+ε}。取任意可变曲线和不同素数的不同深度，无相对同余假设。由跨类对偶理想配对突破平方根界。

- [**R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value**](results/R2119-many-small-dual-ideals-sharing-one-enhanced-artin-value.md) 已证明。若同一变化实际域的增强乘积 P≥D^{2/5}，则至少 D^{1/2−o(1)} 个不同普通理想类各有范数 ≤D^{1+o(1)} 的整理想，其增强 Artin 读数与范数同余由同一小整数确定。保留分母，不要求其与 P 互素。用 Burgess 把实际分裂迹样本压到 D^{0.79} 以内。

- [**R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes**](results/R2119-a-conic-count-for-dual-norms-in-two-different-trace-planes.md) 已证明。比较两个迹平面的对偶理想范数。固定本原连接理想 J 和生成元模 P 的读数后，用 J 的整除性和配重有理逼近把候选数压到 D^{o(1)}(1+√(DL)/P)(1+D/(P^{3/2}L^{1/4}))，L=NJ≤O(√D) 非平方。允许复合 P、迹分母与 P 不互素。

- [**R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception**](results/R2119-a-true-pole-only-conductor-at-twice-the-original-depth-with-no-coefficient-prime-exception.md) 已证明。二处分歧且符号相消时，任意原深度 n，奇深真极点和深度未达 2n 的真极点并集乘积 C 满足 1≪(DC)^ε h_K√D(p^{-n}+C/p^{2n+k})，k 是最浅 p 深度截到 2n−1。无本位约化和同余例外。若 D≤p^{(1−δ)n} 则 DC≥p^{(2n+k)(1−o(1))}，只含真极点。

## 当前缺口和工作文件

还要证明 V 与共轭的交具有足够大的高度，并在所有允许秩同时比较两个界。

用分歧处的不同理想因子和每一有理行的整除性压缩允许的增强判别式指数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
