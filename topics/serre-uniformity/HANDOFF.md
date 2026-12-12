# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：995a7ac764672c41b85fa34c01e417aad3f24add。

## 近期已证明

- [**R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table**](results/R2119-conditional-multilinear-independence-on-the-short-prime-ideal-table.md) 已证明。在短素理想列上，每个固定行数可实现三者之一：所有多重仿射积独立、模数指数至多 A−β、或在有限参数上线性化后各组三行的最高次系数秩可相加。最后一种的主方向同时通过两个指定角度。用第二组基底先除去素范数公因子。

- [**R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column**](results/R2119-the-full-column-exponent-from-high-order-interpolation-at-the-ideal-of-each-column.md) 已证明。在短理想列的仿射依赖分支，若每列有范数至少 D^σ 的可用因子，则增强模数指数至多 A−σ，A 为行坐标上界指数。用 d 次齐次式在列理想处消去到 d−r−1 阶，同时保留模 P 的高阶行列式整除，所得节省与固定参数个数 r 无关。

- [**R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms**](results/R2119-proportional-angular-directions-cannot-annihilate-all-short-trilinear-forms.md) 已证明。对普通类群中一般的固定长行组，若每行方向由同一射影参数经有理分式线性变换给出且角度成比例，则正比例三元组上至少一条短整式沿该参数不恒零。由相对理想指数的联合计数及对角曲线三线性消失格的精确余体积证明。

- [**R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block**](results/R2119-a-strict-quarter-power-saving-in-every-selected-trilinear-ideal-block.md) 已证明。在稠密理想表所选每组三行上，构造三条独立整三线性式，系数至多 D^{23/100+o(1)}，求值可除列范数（至多损失次幂可忽略因子），且至少一条在任意稠密子列不恒零。临界列指数 1/4 下，若增强模数指数超过 221/600，则这些式的全部求值总秩至多二次量级。

- [**R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows**](results/R2119-angular-rank-and-six-independent-products-for-every-selected-triple-of-ideal-rows.md) 已证明。在普通类行与任意固定正指数的短本原理想列上，角度表没有稠密有界秩分解。可取任意固定条行和公共稠密列，任意两行的四个多重线性积独立，每三行的八个积至少六个独立，结论在稠密子列上保持。用列理想强制所有斜率关系同时经过零和无穷。

- [**R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields**](results/R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) 已证明。非整 j 的任意大最小值原 2p 图极化，若有 13 条普通双切的接触差能在有界次数域上提升通过 p 图，则在 Cartan 域与二挠域未同时全分裂的真极点总质量为 O(H/r^{1/3})，无穷处和各单个极点为 O(H/r^{1/5})。故其余情形至少 16 条接触差有非零连接类（计入超拐例外时相应扣除）。以退化图上的三角形、原始交比和高度加权证明。

- [**R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale**](results/R2119-polynomial-independence-on-the-translated-ideal-table-at-every-short-column-scale.md) 已证明。在完整普通类群与任意固定正指数的短理想列上，稠密图可选任意固定条不同的行，每行取一个整基坐标，使这些坐标任意预给固定次数以内的单项式在全部稠密子列上线性无关。用逐步保持的线性秩、三角方程和辅助素数行列式降维。

- [**R2119-simultaneous-contact-discriminants-and-local-binary-relations-over-the-actual-cartan-discriminant**](results/R2119-simultaneous-contact-discriminants-and-local-binary-relations-over-the-actual-cartan-discriminant.md) 已证明。同一原曲线上比例趋一的 2p 图极化，其有理双切接触域和四次半点域同时保留 Cartan 判别式 D 的全部素因子，所失乘积对数为 O_ε((log D)^{1/2+ε})。任取多条这样的极化，在共同保留的素数处，二下降类的偶和由合成扭曲字符模二挠符号精确给出。无极点数限制。

## 当前缺口和工作文件

把主方向按角度成比例关系分组，再用角度秩及对角消失格给三次总秩下界，和二次上界相撞。

合成短理想列上的无条件严格幂节省，再检验所需大分裂素数的迹输入可否同期降到新指数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
