# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ce1158ead9f3c16878b91917cf4e6a0ad3682a51。

## 近期已证明

- [**R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime**](results/R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md) 已证明。原 r≥13 射影满时，以几何好约化上所有直线 Frobenius 轨道乘积生成群的阶 N 为输入，实际自由负号的精确 rp² 级支撑有 Eisenstein 商 Z/n，n|(p−1)/2 且 N|48 num((r−1)/12) n。用 Mazur 素级指数及同步 Frobenius 近似去掉 p 旧分量。

- [**R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen**](results/R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen.md) 已证明。固定 13 级的自由负号范数商 n≫(log p)²，适用于所有原点。任一特征零曲线上，七对或六对加两个单点的所有轨道乘积模根单位秩至少二。有限及无穷对数向量没有相反射线，乘积公式排除秩一。

- [**R2119-the-ambient-thirteen-new-space-has-every-required-odd-inertia-order**](results/R2119-the-ambient-thirteen-new-space-has-every-required-odd-inertia-order.md) 已证明。整个 13 新负号 Hecke 代数总有 T_q↦q+1 的模 p(p−1)/2 商。用判别式 13 的单类 Brandt 集及对合不动点构造。每个 s|(p−1) 的奇主部所有允许的 s 幂阶都出现在该 Eisenstein 局部化，不能以全空间缺少某阶排除原点。

- [**R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support**](results/R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md) 已证明。实际 13 新负号自由 Hecke 商若 s^b 整除检测阶，奇 s 至少有 b 种互异 s 幂阶的偶主系列出现在实际支撑且在相应素位 Eisenstein 同余。二部至多损失两阶。各自贡献标准秩 ≥13φ(s^j)/2，并有两个降到 13p 的普通候选扭。

- [**R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part**](results/R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part.md) 已证明。所有原点的 13 新负号自由 Hecke 商模数统一加强为 n≫log p。对几何特殊纤维的 Frobenius 轨道乘积取关系格，将最短关系提升到总高度 O(λ₁) 的点，在另一条失败的短关系上用乘积公式。特殊剩余 j 用局部范数回到同一格。

- [**R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part**](results/R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part.md) 已证明。局部尖点范数在两个旧退化像的全部 M 有理点上恒零。下降后再作负号差及扭点消除，原直线差在 13 新负号自由 Hecke 子模上仍有 T_q↦q+1 的 Z/n 商，n|(p−1)/2 且 n≫√log p。整旧像不损失任何因子。

- [**R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer**](results/R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer.md) 已证明。任意不同的素数 r 与 p>3，从 X_ns⁺(p) 的两张退化拉回之和给出 Jacobian 平方到 Y_r 的闭浸入，连 2、3 初等部分也无核。沿 r 处格树拼接有限特征，用 Serre 同余子群定理，再用抛物和椭圆稳定子消去整个同余商。

- [**R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part**](results/R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md) 已证明。固定 r=13 时充分大实际 p 的射影群必满。原直线差的自由 Hecke 子模非零，纯为十三维标准表示，其整 Hecke 像有 T_q↦q+1 的 Z/n 商，n|(p−1)/2 且 n≫√log p。特殊剩余 j 上 n≫log p。X₀(13) 亏格零排除该级自身的来源。

## 当前缺口和工作文件

须同时让 N 快于 r 增长并在实际曲线上选择满射影像的 r。整源及极点很深时尚需统一的选择方式。

先在任意充分大的固定 r 放大轨道乘积的特征零秩，再处理常数对 r 的有效依赖。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
