# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f12fb564e463e29c7b5189aceef15ab54cbf7b03。

## 近期已证明

- [**R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case**](results/R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md) 已证明。在 p 处二次扭曲可得好约化时，对全部可用接收素数中相对自然密度一的固定 t，原塔不可除 Sha 维数除以域次数的下极限至少 (1−4/p)/(2(p+1))。以固定整体配对和两个局部 Laurent 级数项分开绝对障碍。

- [**R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ**](results/R2119-seven-residue-classes-from-the-primes-where-the-three-quadratic-ramification-sets-differ.md) 已证明。整立方 J 与模四非分裂正规化子条件下，若 2、3 外三个二次域分歧指标不全相同的素数之积 ≤100000，则该积只可能为 1 或 11，且至少两域相等。273416 组筛余七行 Pell 同余与对应 p 惰性条件。

- [**R2119-the-actual-cubic-unit-class-and-the-exact-two-part-of-the-reduction-order-at-its-detecting-primes**](results/R2119-the-actual-cubic-unit-class-and-the-exact-two-part-of-the-reduction-order-at-its-detecting-primes.md) 已证明。在整 B2 的奇 c 线上，原二挠三次域中 u=c+∛(1−c³) 的平方根给非平凡普通二次类域。全部 cD 与两条 −27 接触素位分裂，小分裂素上由约化自同态环导子的二部给出探测充要条件。

- [**R2119-large-taylor-orders-at-the-two-elliptic-fibers**](results/R2119-large-taylor-orders-at-the-two-elliptic-fibers.md) 已证明。双零分支在 1728 与零纤维的每一射影向量总权重分别 ≪H/min(p²,(pH/log p)^{2/5}) 与 ≪H/min(p²,(pH/log p)^{3/7})。同色指数格的极小值控制和多尺度变换的系数精度给出端点计数 ≫p^{4/3} 与 ≫p^{10/7}。

- [**R2119-escaping-two-local-laurent-series-contributions-in-the-principal-projective-tower**](results/R2119-escaping-two-local-laurent-series-contributions-in-the-principal-projective-tower.md) 已证明。在原射影野塔的分式环上，任意两个非零行的斜矩阵 Haar 配对几乎必然避开两个单变量 Laurent 级数项之和的闭包及任一固定平移。允许极阶无界，证明使用下一层主同余子群的非零平面陪集。

- [**R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles**](results/R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles.md) 已证明。双零分支在真极点用阶乘归一化与同色多项式插值，把泰勒秩推进到可比 p² 的阶。每个射影向量的总权重 ≪ H/min(p²,(pH/log p)^{2/5})，给出无指数损失的 H≫p^{7/3}log p。H≥p⁴log p 时所需向量占整个射影平面的正比例。

- [**R2119-disjoint-rational-supports-of-dyadic-class-characters-with-a-growing-splitting-range**](results/R2119-disjoint-rational-supports-of-dyadic-class-characters-with-a-growing-splitting-range.md) 已证明。对每个 h≥6 得次数 ≤6·4^h 的可解闭包基域，原 K 给非平凡普通二次类域。不同 h 能探测到各自类特征的有理素数集合逐对不交，非极点必有 v₂(a_q)=h 和 q≥4^{h−1}p²，真极点必有 v₂(q+1)=h。全部层可用同一二次改基删任意有限素集。

- [**R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings**](results/R2119-five-residue-classes-in-the-pell-sequence-for-the-aligned-integral-three-and-four-markings.md) 已证明。整 J、三个符号 K=D=K₃ 且模四在非分裂正规化子内时，Pell 指数模 26165522663340060 只余 0、1、−1、−2、−3，各行又强制 p 惰于相应的五个 CM 域之一。故 p≥167 在五域全分裂时排除此支，三不分歧只需后四域。

## 当前缺口和工作文件

仍需覆盖加性坏约化并把下极限提高到接近半次数，及限制其与实际原点的相容性。

考察同时除去各子域固定类之和后的维数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
