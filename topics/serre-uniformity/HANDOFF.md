# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cb0d7132ca85ca7de84b0cfdfbf147cb6504f8da。

## 近期已证明

- [**R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace**](results/R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md) 已证明。固定两素数的实际混合域 H 及同一非零标准张量 W 后，改换接收层 t。固定 H 中的 Frobenius 类 g 和允许的 t 模 p 余数，整个 W 都落入新 Selmer 群的相对密度恰为 p^(−dim W^g)，其余情形交集为零。通过时有同型的实际 Mordell–Weil 分量或在混合层消失的 Tate–Shafarevich 分量。

- [**R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares**](results/R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares.md) 已证明。取 s 非零且非 ±1 模 p 和 r≥p⁵(s+1)²。任一潜在超奇原点的实际交换方格必有一个四项交比在 p 处非 p 次幂。两素数满像时整个 rs 维标准张量在两条固定基本型商同时 p 饱和，给同一组在 p 外不分歧的二维提升。

- [**R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference**](results/R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference.md) 已证明。任意数域上同一个混合除子给两条完整二维 Kummer 类，按确定乘数归一后完全一致，且在 p 外处处不分歧。两辅助素数处还各在局部乘法直线上。两份模 p² 表示的差给出一个明确非零且与这条类杯积为零的伴随类。

- [**R2119-exact-intersection-of-two-actual-degeneracy-images**](results/R2119-exact-intersection-of-two-actual-degeneracy-images.md) 已证明。在两辅助素数的混合层上，两个差退化拉回的基本型 p 主挠群相交恰为整个二维剩余表示。两份实际尖点完全重合，诱导同构的 Weil 乘数为 (s−1)q_p(s)/((r−1)q_p(r))。证明在带完整射影标记的特殊纤维比较两条环面直线。

- [**R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime**](results/R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime.md) 已证明。每个正号真极点 q 都强制原点在经典旧部与其正交补的有理点和之外。两部分有理点的和在整个雅可比中所缺的商含完整秩 q 的模 p 标准表示。该障碍可在有序线对的小域上用 q 处赋值直接检出。

- [**R2119-a-linear-height-over-conductor-gain-from-binary-vanishing-alone**](results/R2119-a-linear-height-over-conductor-gain-from-binary-vanishing-alone.md) 已证明。只要两条 Legendre 类全零，原曲线适当二次扭与 Cartan 扭的对数导子、Cartan 判别式对数都为 O(H/p)。任意 m 的两扭分点合成域的对数根判别式为 O(H/p+log(2m))。两类椭圆接触中非整除部分的全深度也受 H/p 控制。

- [**R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight**](results/R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight.md) 已证明。两枚非 Wieferich 辅助素数均非 ±1 模 p 时，权 p−1、剩余迹 1+ℓ⁻¹ 的两素数层尖点代数若非零就是全分歧离散赋值环。由此任一特征零重数一的稳定整格都只有一维同时剩余特征空间。权二对应的 1+ℓ 尖点系统不存在。

- [**R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole**](results/R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole.md) 已证明。每个正号分母素数 q 的额外尖点层在去旧商及其对偶上给两个确切有理 p 阶点。两者配对为 [q] 的非零倍，原点上的整个检测也由同一对偶点给出。高阶自配对在 p 处恰有 p² 阶。

## 当前缺口和工作文件

在同一个 H 上有无穷多个接收层，但接收的模形式商不同。仍须约束这些商上的实际点或可见的 Tate–Shafarevich 类。

继续寻找固定域上的独立性或排除条件，并处理整 B2 的浅层三进分支。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地终端已恢复。两库均用部分克隆，逐条提交并推送。
