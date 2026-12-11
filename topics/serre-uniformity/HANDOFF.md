# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a20e13054ca35271a05009b1e6f9d7de693a5de7。

## 近期已证明

- [**R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third**](results/R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third.md) 已证明。整 B2 奇纯三次单位线、3 恰除 p+1 时，另一条实际三分之一点的 Kummer 特征仅能在正向分裂支撑分歧，二和 p 处为零。3 整除 c 时在三处的 Frobenius 值为 −a_p−m，若非零则正向分裂支撑上 3 的三次剩余向量不在 2 和 p 的张成内。

- [**R2119-a-primitive-original-generator-the-residual-cm-ratio-and-finite-sha-over-the-ramified-coefficient-ring**](results/R2119-a-primitive-original-generator-the-residual-cm-ratio-and-finite-sha-over-the-ramified-coefficient-ring.md) 已证明。复三次域仅一个二进位且 p 不分歧时，若实际原单位检测非零且同商有非挠标准 CM 点，则原点生成整个局部化标准格，每条 CM 迹相对原点的比例模 π 正是单位指数比。普通类群的加法特征嵌入有限标准 Sha 的 π 核。p 除类数时所有整 CM 迹必在 π 倍格，均无非 Wieferich 限制。

- [**R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections**](results/R2119-the-two-integral-lattices-the-ramification-criterion-and-one-binary-factor-for-all-detections.md) 已证明。基本 Eisenstein 系统恰有两个稳定格位似类，实际二挠格在常值子线方向，另一个方向为 [r]。系数位分歧当且仅当 r 在 p 为 Wieferich。每个 p>67 均有同一个基本商同时承载全部原二挠和相应 CM 非零检测。未扭中心非零，对 p 不分歧且局部化类数与 p 互素的全部虚二次域，扭曲中心阶数等于二处分裂指标，完整 Sha 有限。

- [**R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels**](results/R2119-a-single-totally-ramified-fundamental-eisenstein-orbit-even-at-wieferich-auxiliary-levels.md) 已证明。对 r 不等于 0、±1 模 p 的基本分裂 Eisenstein 系统，只要非空，完备好 Hecke 迹环是全分歧离散赋值环，可约理想正是极大理想。二挠层对每个 p>67 无条件只有一个有理轨道和其上一个系数位。证明以同源格实现两种非对角剩余扩张，闭包判别式排除 p 赋值和常值自扩张，再用 VF 排除循环 p² 商。

- [**R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces**](results/R2119-the-untwisted-central-value-and-all-split-imaginary-twists-from-horizontal-binary-traces.md) 已证明。虚二次域 K 在二处分裂、p 不分歧时，水平 CM 轨道之差的二进除子恰为 ±12eh_K 倍两素理想之差。检测非零等价于 p 不除倒置二的类数，允许 p 整除普通类数。故任一非零原标准检测均有共同基本商，其未扭中心值非零、虚扭曲为单零，两侧完整 Sha 有限。K 可固定为 Q(√−7)。

- [**R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place**](results/R2119-paired-twists-for-arbitrary-real-and-imaginary-quadratic-fields-with-one-dyadic-place.md) 已证明。任意实、虚二次域各有唯一二进位且 p 不分歧、不除两类数时，两扭曲分别有一阶和零阶中心值、相同算术秩及有限 Sha，可同任一原二挠非零检测共用一个基本商。两域在二处都分歧时改用向上的二同源，目标格的特征和恰消失。非 Wieferich 时同一商同时适用于全部这些域。

- [**R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference**](results/R2119-a-lower-level-meromorphic-differential-for-the-last-additive-difference.md) 已证明。非循环第二层以上，对每个 m≥3，把最后差分模平方的局部有限性充要地化为前一层各父顶点 Hasse 形变参数上一条至多单极点的亚纯函数之和的微分权检验。用 Weil 配对导数归一与相对不同精确计算阈值，某个辅助输入确实有单极点。

- [**R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line**](results/R2119-a-fixed-sextic-unit-and-cancellation-of-the-cm-contribution-on-the-odd-pure-cubic-unit-line.md) 已证明。整 B2 奇纯三次单位线且 3 恰除 p+1 时，在固定域 Q(ω,∛2) 以显式单位作三次互反。3 整除 c 时 p 和反向支撑 L 的剩余符号乘积必须为 ω²。c≡1 时用中心 CM 点自身作同一互反计算，精确消去 p 项，L 的乘积必须为一。

## 当前缺口和工作文件

该必要条件允许较大的正向支撑且有特征值为零的例外，需要以反向支撑进一步约束同一特征。

用固定六次域中 p 的范数生成元求全部惰性反向素数的字符值，并检验联合线性条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
