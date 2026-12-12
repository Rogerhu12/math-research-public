# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：edae919cf18c8ba152afc9e0a6b5f20c36f2c591。

## 近期已证明

- [**R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts**](results/R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts.md) 已证明。非整 j 的指定有理接触点中取 m=p^{1/2+o(1)} 个整数独立点，若模 p 秩 d=o(m)，则任何承载固定正比例高度的极点集至少含 p^{2−o(1)}/(d+1) 个素数。惰性极点总质量和无穷处质量分别至多 H(d+1)p^{−1+o(1)}。因而真极点数 ≤p^{3/2−ε} 时模 p 秩至少 p^{1/2−o(1)}。用 Bernoulli 正傅里叶级数的相邻奇偶次矩比较，允许任意多扭曲。

- [**R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count**](results/R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) 已证明。每条非整 j 的原异常曲线在实际有理双切给出的多二次域上都有至少 p^{1/2−o(1)} 个线性无关点，无 Cartan 类数、极点数、可提升性或扭曲个数假设。S 个不同首项深度的整数关系，最浅非零系数被整个分母的 p 次根整除。另在真极点数 ≤p^{1/10−δ} 时，相应扭曲直和的模 p 秩也至少 p^{1/2−o(1)}。

- [**R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole**](results/R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md) 已证明。非整 j 时除 O_η(p^η) 个 2p 图极化外，有理接触差的第三投影非挠。在每个真极点 q，其二倍的 Tate 代表 u 满足 v_q(u−1)=min(⌊n/2⌋,l₁,l₂)·(−v_q(j))/p。用对数微分在两条短平行边的乘法常数消去全部低阶误差，比较两个首项。无需可提升假设。

- [**R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre**](results/R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) 已证明。普通类群共值理想障碍的精确临界指数为 1/4，允许任意非单位共同值。对整坐标的高次多重线性式，抽出部分槽位换成列乘积理想的两条短基向量，保持列整除和其余位置的模 P 降秩。达界构造证明只靠此假设不能再降。

- [**R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift**](results/R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md) 已证明。非整 j 时唯一有理双切在每个真极点的两个接触各自有理，精确确定退化图位置。若这一条的接触差能在有界次数域上提升，大最小值时第三因子有高度 O(H/p) 的有理非挠点，所有 Cartan 惰性极点总质量为 O(H/p^{1/3})，单个极点及无穷处为 O(H/p^{1/5})。用两条平行边的周期排除奇数长度时可能的移动。

- [**R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds**](results/R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds.md) 已证明。固定真极点数上界且二元最小值至少 p^α（2/5<α<1/2）时，若同一扭曲同一射影边界线上有 b≥p^ν 个实际极化，则两边各有非挠有理点，高度至多 p^{1+o(1)}H/b²。第三坐标都是一个原始点的倍数。二元侧若短点不生成指定直线则有两个独立短点。不设秩上界。

- [**R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre**](results/R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre.md) 已证明。对普通类群全部共值理想障碍，剔除 P>D^{35/96+ε}，允许共同剩余值不是单位。用任意短素理想列的三线性式，把跨组条件独立、两种角度分组和列处高阶插值合并。实际增强模数超过此界时，在 √D 与 P² 之间有固定指数余量的区间内，分裂素数个数必须有幂节省。

- [**R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table**](results/R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table.md) 已证明。在短素理想列上，每个固定行数可实现三者之一：所有多重仿射积独立、模数指数至多 A−β、或在有限参数上线性化后各组三行的最高次系数秩可相加。最后一种的主方向同时通过两个指定角度。用第二组基底先除去素范数公因子。

## 当前缺口和工作文件

残余秩小时仍能有很多分裂极点，秩大时缺少实际扭曲上的统一上界。整 j 没有有限极点供上述证明选取不同深度。

把同一个矩估计用于整点的复退化，先求有理接触第三投影的复解析首项及对 p 一致的余项。继续检查实际可变 Cartan 域的分裂素数供应。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
