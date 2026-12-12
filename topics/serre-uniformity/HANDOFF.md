# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：41c0696e5fd723765e555d3de383434cd7ef1667。

## 近期已证明

- [**R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module**](results/R2119-one-reducible-line-from-two-binary-sums-in-the-dyadic-sign-module.md) 已证明。p≡3 模四、主系列标号为非平凡奇阶。若其平方特征及逆特征的两个显式模二有限和都非零且平方特征在二处非平凡，4p² 符号型每个该标号恰有一条模二可约的复特征线。直接用 Weierstrass 横坐标构造两个常数项，以 Hasse 正合列控制整个主分量。

- [**R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime**](results/R2119-quadratic-conductor-multiplicity-without-a-congruence-condition-on-the-inert-prime.md) 已证明。二处分歧的固定虚二次域，任意充分大惰性层 p，在二处和二挠符号匹配且奇局部因子均二次时，真实导子必须使 p^{2−o(1)} 条标号特征线的模二检验失效。消去了 p≡3 模四的限制。二阶元有固定射影直线时改用完整单位和的像格，截断系数环保留全部径向幂零信息。

- [**R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification**](results/R2119-separating-two-angular-sets-of-unequal-orders-through-the-entire-radial-ramification.md) 已证明。对 p−1 上二或三的任意幂，证明全径向的角阶分离定理。只要合并后有线性多个有界度的非零图项，及每个低指数角的好系统数为对数级，便迫使失效维数和达到 p² exp(−C L₂ L₃)。允许左右角阶不同，不要求特征形的伽罗瓦作用经角群分解。

- [**R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring**](results/R2119-averaging-the-full-radial-character-in-a-truncated-cyclotomic-ring.md) 已证明。剩余特征二或三整除 p−1 时，在截断圆分环中保留主系列特征的幂零部分。证明任意秩 r≥p exp(−C L₂ L₃) 的直和项，经径向作用及稠密角集投影后，平均像长度至少为 r 乘环长再除以 O(L₂³)。允许大素幂、重复角标签和稀疏右输入。

- [**R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field**](results/R2119-excluding-every-dihedral-residue-in-characteristic-two-by-the-tame-cubic-good-reduction-field.md) 已证明。p≡3 模四的二挠符号型主系列中，大奇阶惯性的模二不可约表示均为大像。用三次温扩张上的好约化及 Fontaine 上分歧界排除 Q(√±2)，用 p 惰性排除 Q(i)。故奇二次导子必须含小阶同余因子、相对密度 ≤exp(−p^ε) 的因子或 ≥p^{1−2ε} 个不同奇异因子。

- [**R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four**](results/R2119-a-quadratic-conductor-obstruction-in-characteristic-two-at-every-inert-level-three-modulo-four.md) 已证明。二处分歧的固定 Cartan 域、p≡3 模四，在二处与二挠符号匹配并消去全部三次惯性时，任意实际奇二次导子必须使模二 Hecke 检验在 p^{2−o(1)} 条主系列标号特征线上失效。奇导子允许三及任意多个大素因子。第四次接触相消的分支只需考察三和奇深真极点。

- [**R2119-the-two-ramified-ideal-contributions-in-characteristic-two**](results/R2119-the-two-ramified-ideal-contributions-in-characteristic-two.md) 已证明。固定二处分歧的虚二次域、p≡3 模四，二处保留非平凡三次型。全类群模二配对在三个预选奇 Hecke 指数中至少一个有线性秩的中间矩阵。两种二理想贡献互为逆元，和为负一。高斯域先合并单位轨道再约化，并保留偶阶角标记。

- [**R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field**](results/R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field.md) 已证明。任意固定二处不分裂的虚二次 Cartan 域、p≡2 模三，在二挠符号或同域二挠三次角匹配且二与 p 外局部阶均整除三时，去 6p 导子必须击中 p^{2−o(1)} 条有不可约剩余表示的复特征线。故或含相对密度 ≤exp(−p^ε) 的因子，或有 ≥p^{1−2ε} 个不同奇异素因子。允许非平凡类群和三处野导子。

## 当前缺口和工作文件

还需在能检测原点的主系列阶上找到足够多这样的标号，或把一个这样的标号与同一原点处的大秩下界直接相交。

计算两个二元和的乘积在乘法群上的反变换，给出可核实的高阶双非零条件，再用于任意奇二次导子的实际非整原点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
