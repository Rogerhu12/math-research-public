# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：dd3169a644356c6eabe75e69475bc9993e7d29e6。

## 近期已证明

- [**R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test**](results/R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) 已证明。原点满足 v₂J=8 时，在分裂环面商上给出三条共轭分支统一的对数方向检验。固定商及方向后，每支至多 4(p−1)(p−3)+4 个参数。环域斜率为单位时三支合计至多三个，首项比在 F₄ 外时至多一个。

- [**R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth**](results/R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md) 已证明。每个充分大实际异常对，在任一合格好辅助素数 r 的每一层 n≥1，先取 p 同源邻点，再对邻点 p 标记的循环轨道取第 p−2 次差分。其实际 Kummer 类下降为联合射影域上的加性特征，最上层 W_n 注入 p 处导子指数 p+3 的分次商，且联合域在 p 处的分歧指数恰为 p+1。

- [**R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative**](results/R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative.md) 已证明。在绝对分歧指数 p+1 的实际基本形式群上，若分歧跳数为 p+1 的循环 p 扩张上点的乘法投影来自基域深度一单位，则该点的第 p−2 次群差给出跳数 2p+1 的纯加性 Kummer 类。任何基域特征提升都有最大可能跳数 p+2。

- [**R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks**](results/R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks.md) 已证明。整 B2 且 9 整除 p+1 时，若 t=v₃d≥1，三大块与两条有理点的形式参数深度都至少为 1+2t/3，两点在三处可被 3 的上取整 2t/3 次幂整除。三次亏损素数 q 不整除 6p 时，两点的归一化纵坐标分母都含 q 的 2v_qd 次幂。

- [**R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2**](results/R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2.md) 已证明。整 B2 且 9 整除 p+1，若 k 为零，则两条真实大块有理点的三分点中心特征精确互为相反数。在 p 与二处两点都局部三整除。两特征在三以外只能分歧于 p 为局部立方的分裂三次亏损素数。

- [**R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together**](results/R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together.md) 已证明。双零分支在每个尖点对所有射影向量同时得到带显式常数和中心的二次矩上界，任意固定比例的极点质量至少分散在常数倍 min(p²,H/(p log p)) 个不同向量及素数上。

- [**R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch**](results/R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch.md) 已证明。整 B2 且 9 整除 p+1 时，若原点在 p 处的 k 非零，则 p 在所有 6p 外整除 J(J−1728) 的素数处均为局部立方。两个椭圆接触的全部深度都受检验，包括无三次亏损的素数。

- [**R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one**](results/R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one.md) 已证明。整 B2 且 9 整除 p+1 时，按三大块求和后，未经挠点平移的有序提升直接给出两条形式群有理点。它们的实际下降类恰为 ±k[p]，其中 k 由 p 处约化给出。在每个 6p 外三次亏损素数处两点都约化为原点。

## 当前缺口和工作文件

复三次域满足唯一二进位及秩一条件时，可使用同域 CM 分量的方向。仍需在变化域上排除留下的候选，并控制斜率和 CM 对数首项。

继续处理三次全分歧圆盘，在相同分裂环面上分别比较各深度的原点与 CM 点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
