# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6e1a0610792e1c1ab097218cd93ef9daf5e72088。

## 近期已证明

- [**R2119-trace-rank-and-the-two-fifths-threshold-with-both-dyadic-types**](results/R2119-trace-rank-and-the-two-fifths-threshold-with-both-dyadic-types.md) 已证明。同一标记的 Gram 矩阵只需控制迹和平方迹，得到每个主系列、每个指定旋转角的非零复系统数 ≫ (p/h_c²)^{1/3}。在共同二次域的分歧混合支和两条无共同域要求的二进支上，必要界统一提高为 M D^{3/2} log⁶(2D) log²(2M) ≫ p/log³ p，所以 M≫p^{2/5}/log^{22/5}p。

- [**R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field**](results/R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md) 已证明。无需二挠与 Cartan 共用二次域。令 W 为 2p 外二挠符号分歧而 Cartan 域未歧的素数积。二处 Cartan 域分歧且符号限制到该域未歧时取 C=W，对全部 p 成立。二处惰性、二挠符号未歧且有三阶惯性、p 处满惯性时取 C=W 乘 6p 外非三倍正接触的素数积。两支 M=DC² 均有 MD² log⁸(2D) log²(2M) ≫ p/log⁴ p，M≤c₀p/log²p 时原 j 整。

- [**R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order**](results/R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) 已证明。对任意阶环类角，若二处惰性且该处为非平凡温三次，或二处分歧且该处未歧，在 Hurwitz 序上同时保留 F₄× 与全部 p 标记。每个正则主系列的准确层 4p² 二处符号型非零中心值数 ≫ (p/M)^{1/4}/√log(2M)，M=Dc² 只取 2p 外环导子 c。在该下界趋于无穷时成立。

- [**R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system**](results/R2119-the-dihedral-selmer-comparison-for-each-coupled-binary-sign-system.md) 已证明。对准确层 4p² 的二处符号型与 p 处正则主系列，所有此型无 CM。对 K 之上的有限阶反圆分 θ，只要其在 p 的角阶大于二且 θ² 的阶大于二，中心值非零就消去同一系数嵌入下对应的有理点分量。允许 θ 在 2 与 p 同时分歧以及非有理角。

- [**R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters**](results/R2119-rational-shift-operators-for-coupled-hecke-and-high-order-rotation-characters.md) 已证明。对任意奇数 d>1 整除 p+1，使用 X₀(4p²) 上二挠有序对的符号和 p 挠有序对的旋转标号。若每个正则主系列和每个原始角都有 t 个相应实际有理点分量为零的复系统，则原 j 整且高度 O(p² log p/t)。整格与有理算子同时保留 Hecke 和角的嵌入，不要求单个系统同时满足所有共轭角。

- [**R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order**](results/R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md) 已证明。在 θ=βψ 于 p 分歧、于 2 未歧且 2 在共同 K 惰性的分支，写 M=Dc² 为去 p 后的导子。证明 MD² log⁸(2D) log²(2M) ≫ p/log⁴ p，即 M≫p^{1/3}/log^{14/3} p，固定域 M≫_K p/log⁶ p。对有序线对的真实尖差用两个小的分裂素数杀挠，每个主系列保留同一尖首频率。

- [**R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch**](results/R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md) 已证明。二挠 S₃ 与 p 旋转三商共用 K，2 在 K 惰性，任一混合三次 θ 在 p 分歧而在 2 未歧。写原始导子 pc，M=Dc²。上篇 N≥3 即迫使原 j 为整数，特别 M≤c₀p/log²p 即可。所有有序 p 线对的轨道使主系列投影不损失，全部 α 在同一真尖首项的乘法反演给出矛盾。

- [**R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime**](results/R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) 已证明。K 在 2、p 惰性，三次环类字符原始导子 pc，(c,2p)=1。M=Dc²。在每个正则主系列 α、每个二处符号中，中心值非零的准确层 2p² 复系统数在 (p/M)^{1/4}/√log(2M) 趋于无穷时至少为其绝对常数倍。二处分歧四元数全 p 标记上，四次多项式模的 Weil 界给任意两条不同取向环面投影的相关界。

## 当前缺口和工作文件

若 M 接近 p，个别主系列的逐项相关界已不够。实际两域也可能完全无关，且二进型仍有遗漏。

考察无需任何三次旋转的实际二挠三次标记，按原点所给的二挠域作环面积分，并检查平凡角的反向重合。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
