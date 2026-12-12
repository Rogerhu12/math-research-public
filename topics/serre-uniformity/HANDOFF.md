# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：06a56c77b90d072cd06014da3e4bbfc22dad474b。

## 近期已证明

- [**R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole**](results/R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md) 已证明。非整 j 时除 O_η(p^η) 个 2p 图极化外，有理接触差的第三投影非挠。在每个真极点 q，其二倍的 Tate 代表 u 满足 v_q(u−1)=min(⌊n/2⌋,l₁,l₂)·(−v_q(j))/p。用对数微分在两条短平行边的乘法常数消去全部低阶误差，比较两个首项。无需可提升假设。

- [**R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre**](results/R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) 已证明。普通类群共值理想障碍的精确临界指数为 1/4，允许任意非单位共同值。对整坐标的高次多重线性式，抽出部分槽位换成列乘积理想的两条短基向量，保持列整除和其余位置的模 P 降秩。达界构造证明只靠此假设不能再降。

- [**R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift**](results/R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md) 已证明。非整 j 时唯一有理双切在每个真极点的两个接触各自有理，精确确定退化图位置。若这一条的接触差能在有界次数域上提升，大最小值时第三因子有高度 O(H/p) 的有理非挠点，所有 Cartan 惰性极点总质量为 O(H/p^{1/3})，单个极点及无穷处为 O(H/p^{1/5})。用两条平行边的周期排除奇数长度时可能的移动。

- [**R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds**](results/R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds.md) 已证明。固定真极点数上界且二元最小值至少 p^α（2/5<α<1/2）时，若同一扭曲同一射影边界线上有 b≥p^ν 个实际极化，则两边各有非挠有理点，高度至多 p^{1+o(1)}H/b²。第三坐标都是一个原始点的倍数。二元侧若短点不生成指定直线则有两个独立短点。不设秩上界。

- [**R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre**](results/R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre.md) 已证明。对普通类群全部共值理想障碍，剔除 P>D^{35/96+ε}，允许共同剩余值不是单位。用任意短素理想列的三线性式，把跨组条件独立、两种角度分组和列处高阶插值合并。实际增强模数超过此界时，在 √D 与 P² 之间有固定指数余量的区间内，分裂素数个数必须有幂节省。

- [**R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table**](results/R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table.md) 已证明。在短素理想列上，每个固定行数可实现三者之一：所有多重仿射积独立、模数指数至多 A−β、或在有限参数上线性化后各组三行的最高次系数秩可相加。最后一种的主方向同时通过两个指定角度。用第二组基底先除去素范数公因子。

- [**R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column**](results/R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column.md) 已证明。在短理想列的仿射依赖分支，若每列有范数至少 D^σ 的可用因子，则增强模数指数至多 A−σ，A 为行坐标上界指数。用 d 次齐次式在列理想处消去到 d−r−1 阶，同时保留模 P 的高阶行列式整除，所得节省与固定参数个数 r 无关。

- [**R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms**](results/R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms.md) 已证明。对普通类群中一般的固定长行组，若每行方向由同一射影参数经有理分式线性变换给出且角度成比例，则正比例三元组上至少一条短整式沿该参数不恒零。由相对理想指数的联合计数及对角曲线三线性消失格的精确余体积证明。

## 当前缺口和工作文件

不同深度已被形式群严格区分，须把它们转为同时的高度、秩与 Kummer 限制。同一极化的扭曲可变，不能预先设它们落在单条有理曲线上。

用最浅深度项对整数关系系数施加全部分母素数的整除，再以格点计数给共同多二次域上的秩下界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
