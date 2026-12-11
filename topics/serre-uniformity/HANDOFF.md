# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：40d7a202f07ba91ac568f40e67db59eb3c4087e6。

## 近期已证明

- [**R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels**](results/R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels.md) 已证明。对 r 不等于 0、±1 模 p 的基本分裂 Eisenstein 系统，只要非空，完备好 Hecke 迹环是全分歧离散赋值环，可约理想正是极大理想。二挠层对每个 p>67 无条件只有一个有理轨道和其上一个系数位。证明以同源格实现两种非对角剩余扩张，闭包判别式排除 p 赋值和常值自扩张，再用 VF 排除循环 p² 商。

- [**R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces**](results/R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces.md) 已证明。虚二次域 K 在二处分裂、p 不分歧时，水平 CM 轨道之差的二进除子恰为 ±12eh_K 倍两素理想之差。检测非零等价于 p 不除倒置二的类数，允许 p 整除普通类数。故任一非零原标准检测均有共同基本商，其未扭中心值非零、虚扭曲为单零，两侧完整 Sha 有限。K 可固定为 Q(√−7)。

- [**R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place**](results/R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place.md) 已证明。任意实、虚二次域各有唯一二进位且 p 不分歧、不除两类数时，两扭曲分别有一阶和零阶中心值、相同算术秩及有限 Sha，可同任一原二挠非零检测共用一个基本商。两域在二处都分歧时改用向上的二同源，目标格的特征和恰消失。非 Wieferich 时同一商同时适用于全部这些域。

- [**R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference**](results/R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference.md) 已证明。非循环第二层以上，对每个 m≥3，把最后差分模平方的局部有限性充要地化为前一层各父顶点 Hasse 形变参数上一条至多单极点的亚纯函数之和的微分权检验。用 Weil 配对导数归一与相对不同精确计算阈值，某个辅助输入确实有单极点。

- [**R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line**](results/R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line.md) 已证明。整 B2 奇纯三次单位线且 3 恰除 p+1 时，在固定域 Q(ω,∛2) 以显式单位作三次互反。3 整除 c 时 p 和反向支撑 L 的剩余符号乘积必须为 ω²。c≡1 时用中心 CM 点自身作同一互反计算，精确消去 p 项，L 的乘积必须为一。

- [**R2119-exact-analytic-and-arithmetic-ranks-on-both-sides-of-a-binary-genus-character**](results/R2119-exact-analytic-and-arithmetic-ranks-on-both-sides-of-a-binary-genus-character.md) 已证明。实际属特征 CM 轨道的实投影在基本分裂商上非挠、两扭曲域在 p 不分歧且至少一者在二处惰性时，每个系数嵌入的实扭曲中心有单零，虚扭曲中心值非零。对应算术秩为一和零，两侧完整 Sha 有限。涵盖共同 Eisenstein 商和无类数假设的二进无平方因子积构造。

- [**R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower**](results/R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md) 已证明。非循环第二层以上，任意 m≥3 的局部有限加法类都属于 ΔB_m，Δ=τ^(p^(m−2))−1。模 Δ² 后按初始线求和再乘相应轴平移量，这些行和必须全部相同。故这些类在所有素数处均满足全局 Selmer 条件，其 Weil–Châtelet 像来自前一层的限制。

- [**R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit**](results/R2119-a-shared-fundamental-eisenstein-factor-for-the-original-binary-detection-and-every-real-quadratic-unit.md) 已证明。对任意仅一个二进位、p 不分歧的实二次域 F，用固定 Q(√−3) 的范数拉回构造实际 CM 除子，模单位值为基本单位的 ±8ew_ch_F 次方（相差符号，p 不除 ew_c）。若 p 不除类数，它和任一非零原二挠标准检测有共同基本 Eisenstein 商，在 F 上秩恰一。若 2 在 p 非 Wieferich，该商对所有 F 与原曲线相同。

## 当前缺口和工作文件

全分歧次数可能大于一。唯一轨道不等于唯一嵌入，且标准正秩仍需排除。

由离散赋值环确定实际整格、统计分歧次数，把此前依赖非 Wieferich 的同商结论改成无条件的统一量词。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
