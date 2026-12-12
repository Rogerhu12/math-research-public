# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c605890e7e8145d2f5ddf9efa502e508491db0bb。

## 近期已证明

- [**R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime**](results/R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime.md) 已证明。二处分歧的固定虚二次域，任意充分大惰性层 p，在二处和二挠符号匹配且奇局部因子均二次时，真实导子必须使 p^{2−o(1)} 条标号特征线的模二检验失效。消去了 p≡3 模四的限制。二阶元有固定射影直线时改用完整单位和的像格，截断系数环保留全部径向幂零信息。

- [**R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification**](results/R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification.md) 已证明。对 p−1 上二或三的任意幂，证明全径向的角阶分离定理。只要合并后有线性多个有界度的非零图项，及每个低指数角的好系统数为对数级，便迫使失效维数和达到 p² exp(−C L₂ L₃)。允许左右角阶不同，不要求特征形的伽罗瓦作用经角群分解。

- [**R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring**](results/R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring.md) 已证明。剩余特征二或三整除 p−1 时，在截断圆分环中保留主系列特征的幂零部分。证明任意秩 r≥p exp(−C L₂ L₃) 的直和项，经径向作用及稠密角集投影后，平均像长度至少为 r 乘环长再除以 O(L₂³)。允许大素幂、重复角标签和稀疏右输入。

- [**R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field**](results/R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field.md) 已证明。p≡3 模四的二挠符号型主系列中，大奇阶惯性的模二不可约表示均为大像。用三次温扩张上的好约化及 Fontaine 上分歧界排除 Q(√±2)，用 p 惰性排除 Q(i)。故奇二次导子必须含小阶同余因子、相对密度 ≤exp(−p^ε) 的因子或 ≥p^{1−2ε} 个不同奇异因子。

- [**R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four**](results/R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md) 已证明。二处分歧的固定 Cartan 域、p≡3 模四，在二处与二挠符号匹配并消去全部三次惯性时，任意实际奇二次导子必须使模二 Hecke 检验在 p^{2−o(1)} 条主系列标号特征线上失效。奇导子允许三及任意多个大素因子。第四次接触相消的分支只需考察三和奇深真极点。

- [**R2119-the-two-ramified-ideal-contributions-in-characteristic-two**](results/R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md) 已证明。固定二处分歧的虚二次域、p≡3 模四，二处保留非平凡三次型。全类群模二配对在三个预选奇 Hecke 指数中至少一个有线性秩的中间矩阵。两种二理想贡献互为逆元，和为负一。高斯域先合并单位轨道再约化，并保留偶阶角标记。

- [**R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field**](results/R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field.md) 已证明。任意固定二处不分裂的虚二次 Cartan 域、p≡2 模三，在二挠符号或同域二挠三次角匹配且二与 p 外局部阶均整除三时，去 6p 导子必须击中 p^{2−o(1)} 条有不可约剩余表示的复特征线。故或含相对密度 ≤exp(−p^ε) 的因子，或有 ≥p^{1−2ε} 个不同奇异素因子。允许非平凡类群和三处野导子。

- [**R2119-protecting-the-leading-graph-from-every-lower-hecke-degree-at-three**](results/R2119-protecting-the-leading-graph-from-every-lower-hecke-degree-at-three.md) 已证明。任意固定的二处不分裂虚二次域 K≠Q(√−3) 中，三处的两边导子多项式可直接放入全类群分离引理。选三进范数赋值恰为最高次数的图，所有低次项均因三处局部整性而不能重合。覆盖三处分裂、惰性和分歧，并容许水平理想造成的额外平移。

## 当前缺口和工作文件

p≡1 模四时还要区分剩余不可约大像、Q(i) 二面体和可约主分量。两种同余类都缺少排除所有奇深真极点的论证。

在超奇异空间计算两个 Eisenstein 常数项同时为单位时的精确可约重数，寻找无需小阶同余例外的大像方向。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
