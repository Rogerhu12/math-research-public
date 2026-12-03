# R53 与 R33–36：原分母、规范中心差及第三变形的全局范围

核读日期：2026-12-03。以下四份登记正文已全文读取；不以模 p 的零代替 p-adic 数的零。

## R53：每个充分大支持系数非零，实际高度仍有阶乘账单

提交 9405f3804c122664981778c287709e128b248533，blob 44540431937055f8b98eca38f06c1b7aa1ee9d97，文件 Astra-TwoSha-421b40c0-20261203/results/R53-nonzero-signed-theta-coefficients-and-factorial-denominators.md。

对两个原 signed theta 行，Greenberg 的已发表定理与四个原 CM 角色的根号计算给出所有充分大 4|m 的 κ_m≠0。量词已覆盖每个支持指标，不只是原先 m=(p+1)p^ν 的序列。固定 A 使 A^(m+1)m!κ_m 整。在 S_n={(n+1)/2<m≤n,4|m} 上，大素 p>n 处的正估价加权总和至多 3n²log n/32+O(n²)，小素 p≤n 处的负估价总质量除以 n² 则趋于无穷。

因此 R47 不能再把这些大支持 κ_s 可能精确为零列为未付。尚未付的是它们在特定非中央 primitive 大素因子上的可除性。复 C^m 界没有变成原 κ_m 的 Weil height O(m)，固定多角的二次分母质量也尚未超过上述 n²log n 上界。R53 的小素结论在固定 X 展开中；变回 Hα(t) 时还要处理实际 period/参数变换，不能据此自动断言该 Hα 不可能满足某种 lcm 型分母条件。

## R33：η(p)=−1 上的 canonical Xi 已有精确 p-unit 坐标

提交 6ce89d95dc32e17e298efc73ad187dc05b1abe45，blob 3e568eb6cbef7a84da7be944e2b74985b8f4f315，文件 Astra-2Sha-a091f83b-20261203/results/R33-the-original-normal-as-the-valuation-of-a-canonical-imaginary-quadratic-p-unit.md。

原未除两源沿全反圆分轴，在各自完整正 (c,z) 盘取 primitive，中心差 Xi_p(T) 唯一，落固定 J=Q(√−30003) 的反 p-unit 线。令 e_q=(1/h)κ(π/barπ)，其 q 估价为1，则 Xi=e_q ν_p(T)，原 normal Q_p(T)=b_p ν_p(T)，b_p≠0。只需原 ν 的前六项有一项非零，不要求 b_p 为单位。

§5进一步付清有限局部接口：两真实 one-sided cups 在 L[T]/T⁶ 与 (c,z)²=0 上的任意局部 primitive 中心差 d，按原 J-Artin character 投影
loc Xi=d−κ(p)λ_J(d)/λ_J(p)。
两个 moving first derivatives 是输入的一部分，任意中央 primitive 不够。这里系数仍在 L[[T]]，没有统一整分母结论。欲用固定代数几何除子提供跨 p 非零，必须实际代表这个规范差及其 q−barq 估价，不能用水平实单位 U 替换。

## R36：原 normal 确已进入一个第三变量的全局 determinant

提交 5c1e0f2da4cf59340411068a859b0c8d6c23dee5，blob 21b263a6f25a568e27b5eca30610c5371b82d279，文件同会话 results/R36-the-three-variable-global-determinant-and-the-original-gaussian-normal.md。

由 J 的第三反圆分变量 H 得到实际 G_F 表示，在 H=0 的两个诱导分量恰为原两 Gaussian 椭圆角色。strict-at-w/full-at-w′ 全局复形的 square determinant D 在该平面为原两 Robert localized columns 的 determinant 乘单位，原 Q_p 与 ∂C D(0,Z,0) 相差一个 Z 盘单位，且总阶保持。因而 usual Sha 的返回接口已在原 P 上付清；没有套用 J-ordinary/Katz 主猜想。

非零 off-diagonal 全局切向及非零局部 unramified 方向已给，但它们不自动使指定 determinant 导数非零。后续已全文读到的 R39（b18eefa48bbdb560918bc914ed163294487e9949）进一步证明 D(0,Z,H)=0 整个反圆分平面恒等式，因此 H 导数的非零不再是待证入口。当前原 normal 只读取纠正后的 unramified-at-w 方向；另有无需高度非零的真实 torsion length t_p≤4 充分条件，详见 GAPS-supplement-r39-length-r53-residual-r54-theta.md。

## R35：η(p)=+1 的原 cubic 有完整 Hilbert 测度式

提交 68e4bbe3cc40bcd1f180fc0a974f17a696c2a25e，blob 44322238d213e651dd36f2db91401e1409991774，文件同会话 results/R35-the-original-cubic-as-two-ramified-hilbert-measures.md。

固定正密度进程 p≡−1 mod(20·137·219) 上，两个原 moving Hilbert 测度之差准确读取完整 pure cubic。深度 k≥1 环带有 p^(4k−3) 整除，故模 p 只余非 Fp 斜率的 level-two Hilbert 符号有限和。这是保持原角字符、主权、Norm(u)及两边界行的公式。

Γ5 与独立 diagonal boundary 的交数 U^600 有 vertical U^(−600) 精确抵消，不是 Xi 的值。余下有限和模 p 非零足以推出原 cubic 非零；其模 p 为零不能推出原 p-adic cubic 为零。正文未给无穷 p 的非零。

本轮没有新增完成主目标的素数量词，但两个 canonical target 和原高度账单已比旧 GAPS 更精确，应直接复用而不重复建立。
