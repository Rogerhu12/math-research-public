# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0733f779af6324e7cb7e5062330699166673ab32。

## 近期已证明

- [**R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds**](results/R2119-concentration-of-actual-contact-boundaries-on-a-projective-line-forces-two-height-bounds.md) 已证明。固定真极点数上界且二元最小值至少 p^α（2/5<α<1/2）时，若同一扭曲同一射影边界线上有 b≥p^ν 个实际极化，则两边各有非挠有理点，高度至多 p^{1+o(1)}H/b²。第三坐标都是一个原始点的倍数。二元侧若短点不生成指定直线则有两个独立短点。不设秩上界。

- [**R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre**](results/R2119-thirty-five-over-ninety-six-for-the-entire-common-ideal-fibre.md) 已证明。对普通类群全部共值理想障碍，剔除 P>D^{35/96+ε}，允许共同剩余值不是单位。用任意短素理想列的三线性式，把跨组条件独立、两种角度分组和列处高阶插值合并。实际增强模数超过此界时，在 √D 与 P² 之间有固定指数余量的区间内，分裂素数个数必须有幂节省。

- [**R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table**](results/R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table.md) 已证明。在短素理想列上，每个固定行数可实现三者之一：所有多重仿射积独立、模数指数至多 A−β、或在有限参数上线性化后各组三行的最高次系数秩可相加。最后一种的主方向同时通过两个指定角度。用第二组基底先除去素范数公因子。

- [**R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column**](results/R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column.md) 已证明。在短理想列的仿射依赖分支，若每列有范数至少 D^σ 的可用因子，则增强模数指数至多 A−σ，A 为行坐标上界指数。用 d 次齐次式在列理想处消去到 d−r−1 阶，同时保留模 P 的高阶行列式整除，所得节省与固定参数个数 r 无关。

- [**R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms**](results/R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms.md) 已证明。对普通类群中一般的固定长行组，若每行方向由同一射影参数经有理分式线性变换给出且角度成比例，则正比例三元组上至少一条短整式沿该参数不恒零。由相对理想指数的联合计数及对角曲线三线性消失格的精确余体积证明。

- [**R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block**](results/R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block.md) 已证明。在稠密理想表所选每组三行上，构造三条独立整三线性式，系数至多 D^{23/100+o(1)}，求值可除列范数（至多损失次幂可忽略因子），且至少一条在任意稠密子列不恒零。临界列指数 1/4 下，若增强模数指数超过 221/600，则这些式的全部求值总秩至多二次量级。

- [**R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows**](results/R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows.md) 已证明。在普通类行与任意固定正指数的短本原理想列上，角度表没有稠密有界秩分解。可取任意固定条行和公共稠密列，任意两行的四个多重线性积独立，每三行的八个积至少六个独立，结论在稠密子列上保持。用列理想强制所有斜率关系同时经过零和无穷。

- [**R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields**](results/R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) 已证明。非整 j 的任意大最小值原 2p 图极化，若有 13 条普通双切的接触差能在有界次数域上提升通过 p 图，则在 Cartan 域与二挠域未同时全分裂的真极点总质量为 O(H/r^{1/3})，无穷处和各单个极点为 O(H/r^{1/5})。故其余情形至少 16 条接触差有非零连接类（计入超拐例外时相应扣除）。以退化图上的三角形、原始交比和高度加权证明。

## 当前缺口和工作文件

仍容许许多不同的扭曲和边界直线。高度接近 H 时也与现有下界相容。要使用接触的特殊几何或新增算术条件。

验证唯一有理双切在所有极点上的专门化及第三坐标，并把理想表的短基底替换用于进一步降低共值界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
