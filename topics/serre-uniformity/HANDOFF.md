# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：31cce6a5f7daa5f63d3576496d1534b74de86910。

## 近期已证明

- [**R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime**](results/R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md) 已证明。在 p 处二次扭后良好时，对每个 m≥1 的原 p^m 同源层和所有 r 深度 j≤N，同时检出至少两条长度 φ(p^m) 的野惯性块。所得实际点在联合射影域上给出秩至少 2φ(p^m)((r+1)r^(N−1)−1) 的 p 饱和格。

- [**R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height**](results/R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) 已证明。复三次二分点域只有一个二进位时，除绝对有限多个整 J，原二挠单位只能是正基本单位的一、二、三或四次幂。给出所有非本原行的显式参数。二惰性时仅余一次或 J=−256b³ 的三次行。

- [**R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking**](results/R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md) 已证明。基本型分裂商的指定环域斜率若不被 2 整除，模二表示必从 Q(√−2) 的导子 p 射线特征诱导。p≡11,17 模 24 时斜率必偶。斜率为单位还强制范数三的剩余特征非平凡。

- [**R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level**](results/R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level.md) 已证明。未分歧三次圆盘的计数可只依赖环域对数导数在 v₂u=1 处的最小系数赋值 h。给出绝对公式。h<2 时每支至多五个。斜率非单位且首个正 Laurent 系数为单位时三支合计至多五个，斜率赋值不超过一时合计至多两个。

- [**R2119-ramified-binary-directions-on-the-canonical-order-three-annulus**](results/R2119-ramified-binary-directions-on-the-canonical-order-three-annulus.md) 已证明。三次全分歧且由特殊纤维三阶群指定标记的圆盘上，若环域斜率是单位，固定对数方向在全部深度合计至多留下四个参数。方向不等于 2 模 8 时至多两个。给出 CM 环面单位首位的独立检验。

- [**R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test**](results/R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) 已证明。原点满足 v₂J=8 时，在分裂环面商上给出三条共轭分支统一的对数方向检验。固定商及方向后，每支至多 4(p−1)(p−3)+4 个参数。环域斜率为单位时三支合计至多三个，首项比在 F₄ 外时至多一个。

- [**R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth**](results/R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md) 已证明。每个充分大实际异常对，在任一合格好辅助素数 r 的每一层 n≥1，先取 p 同源邻点，再对邻点 p 标记的循环轨道取第 p−2 次差分。其实际 Kummer 类下降为联合射影域上的加性特征，最上层 W_n 注入 p 处导子指数 p+3 的分次商，且联合域在 p 处的分歧指数恰为 p+1。

- [**R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative**](results/R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md) 已证明。在绝对分歧指数 p+1 的实际基本形式群上，若分歧跳数为 p+1 的循环 p 扩张上点的乘法投影来自基域深度一单位，则该点的第 p−2 次群差给出跳数 2p+1 的纯加性 Kummer 类。任何基域特征提升都有最大可能跳数 p+2。

## 当前缺口和工作文件

取迹至第一层仍保留最高导子。尚未控制高秩部分对原点的反向约束，且不能把不同 m 的模 p 饱和性直接相加。

继续分解其余驯性特征，检验能否在单一 m 层达到所有标记给出的秩上界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
