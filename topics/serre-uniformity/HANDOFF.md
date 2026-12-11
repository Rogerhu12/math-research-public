# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e5881670278a8d67cfb9bd715048a882143bb1dc。

## 近期已证明

- [**R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking**](results/R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md) 已证明。基本型分裂商的指定环域斜率若不被 2 整除，模二表示必从 Q(√−2) 的导子 p 射线特征诱导。p≡11,17 模 24 时斜率必偶。斜率为单位还强制范数三的剩余特征非平凡。

- [**R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level**](results/R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level.md) 已证明。未分歧三次圆盘的计数可只依赖环域对数导数在 v₂u=1 处的最小系数赋值 h。给出绝对公式。h<2 时每支至多五个。斜率非单位且首个正 Laurent 系数为单位时三支合计至多五个，斜率赋值不超过一时合计至多两个。

- [**R2119-ramified-binary-directions-on-the-canonical-order-three-annulus**](results/R2119-ramified-binary-directions-on-the-canonical-order-three-annulus.md) 已证明。三次全分歧且由特殊纤维三阶群指定标记的圆盘上，若环域斜率是单位，固定对数方向在全部深度合计至多留下四个参数。方向不等于 2 模 8 时至多两个。给出 CM 环面单位首位的独立检验。

- [**R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test**](results/R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) 已证明。原点满足 v₂J=8 时，在分裂环面商上给出三条共轭分支统一的对数方向检验。固定商及方向后，每支至多 4(p−1)(p−3)+4 个参数。环域斜率为单位时三支合计至多三个，首项比在 F₄ 外时至多一个。

- [**R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth**](results/R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md) 已证明。每个充分大实际异常对，在任一合格好辅助素数 r 的每一层 n≥1，先取 p 同源邻点，再对邻点 p 标记的循环轨道取第 p−2 次差分。其实际 Kummer 类下降为联合射影域上的加性特征，最上层 W_n 注入 p 处导子指数 p+3 的分次商，且联合域在 p 处的分歧指数恰为 p+1。

- [**R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative**](results/R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md) 已证明。在绝对分歧指数 p+1 的实际基本形式群上，若分歧跳数为 p+1 的循环 p 扩张上点的乘法投影来自基域深度一单位，则该点的第 p−2 次群差给出跳数 2p+1 的纯加性 Kummer 类。任何基域特征提升都有最大可能跳数 p+2。

- [**R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks**](results/R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks.md) 已证明。整 B2 且 9 整除 p+1 时，若 t=v₃d≥1，三大块与两条有理点的形式参数深度都至少为 1+2t/3，两点在三处可被 3 的上取整 2t/3 次幂整除。三次亏损素数 q 不整除 6p 时，两点的归一化纵坐标分母都含 q 的 2v_qd 次幂。

- [**R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2**](results/R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md) 已证明。整 B2 且 9 整除 p+1，若 k 为零，则两条真实大块有理点的三分点中心特征精确互为相反数。在 p 与二处两点都局部三整除。两特征在三以外只能分歧于 p 为局部立方的分裂三次亏损素数。

## 当前缺口和工作文件

模二二面体同余是必要条件，仍需控制非单位斜率时的首个正 Laurent 系数和指定 CM 方向。

比较实际整单位和同一商的 CM 对数方向，继续检验不依赖斜率的原点限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
