# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：57a438eb1dfdf77a3a4c88ae2a14306d0e47b745。

## 近期已证明

- [**R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth**](results/R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth.md) 已证明。整 B2、3 恰整除 p+1 且 v₃u=1 的全部正深度 t 中，两条实际指定三分之一点都无需挠点平移，原来的三分域已在相应基域上处处不分歧。至少一个是真正的 Heisenberg 扩张，且至少一个指定纯三次域的唯一二进素理想有精确三阶，甚至不在理想类群的三倍中。

- [**R2119-a-cm-comparison-removing-the-shallow-third-at-three-in-the-second-aligned-family**](results/R2119-a-cm-comparison-removing-the-shallow-third-at-three-in-the-second-aligned-family.md) 已证明。整 B2、3 恰整除 p+1 且 v₃u=1 时，对全部 t=v₃d≥1 证明每个真实三次块的三进形式参数深度严格大于 1/3。两条指定有理三分之一迹的下降类在 3 处都是立方。t=1 时浅支特征检验中扩大生成空间的例外全部排除。

- [**R2119-primitivity-in-the-shallow-wild-b2-disc-by-a-rational-cubic-character**](results/R2119-primitivity-in-the-shallow-wild-b2-disc-by-a-rational-cubic-character.md) 已证明。整 B2、3 恰整除 p+1、v₃u=v₃d=1 时，两条实际三分之一迹中至少一条的三下降类不落在本曲线有理挠点的像内，故对应原迹可被 3 除而不可被 9 除。允许任意分裂缺陷和所有 p 处的惯性。若再把 2 加入两个挠点生成的子空间，可能的例外也只有指定形式。

- [**R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace**](results/R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md) 已证明。固定两素数的实际混合域 H 及同一非零标准张量 W 后，改换接收层 t。固定 H 中的 Frobenius 类 g 和允许的 t 模 p 余数，整个 W 都落入新 Selmer 群的相对密度恰为 p^(−dim W^g)，其余情形交集为零。通过时有同型的实际 Mordell–Weil 分量或在混合层消失的 Tate–Shafarevich 分量。

- [**R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares**](results/R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares.md) 已证明。取 s 非零且非 ±1 模 p 和 r≥p⁵(s+1)²。任一潜在超奇原点的实际交换方格必有一个四项交比在 p 处非 p 次幂。两素数满像时整个 rs 维标准张量在两条固定基本型商同时 p 饱和，给同一组在 p 外不分歧的二维提升。

- [**R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference**](results/R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference.md) 已证明。任意数域上同一个混合除子给两条完整二维 Kummer 类，按确定乘数归一后完全一致，且在 p 外处处不分歧。两辅助素数处还各在局部乘法直线上。两份模 p² 表示的差给出一个明确非零且与这条类杯积为零的伴随类。

- [**R2119-exact-intersection-of-two-actual-degeneracy-images**](results/R2119-exact-intersection-of-two-actual-degeneracy-images.md) 已证明。在两辅助素数的混合层上，两个差退化拉回的基本型 p 主挠群相交恰为整个二维剩余表示。两份实际尖点完全重合，诱导同构的 Weil 乘数为 (s−1)q_p(s)/((r−1)q_p(r))。证明在带完整射影标记的特殊纤维比较两条环面直线。

- [**R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime**](results/R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime.md) 已证明。每个正号真极点 q 都强制原点在经典旧部与其正交补的有理点和之外。两部分有理点的和在整个雅可比中所缺的商含完整秩 q 的模 p 标准表示。该障碍可在有序线对的小域上用 q 处赋值直接检出。

## 当前缺口和工作文件

纯三次域随原点变化，这些不分歧扩张尚未与原点的其他强制条件矛盾。须把非三倍的指定理想类同同一原点已有的二次层联系。

继续比较指定的局部分裂和实际类群，并追踪变层可见的 Tate–Shafarevich 分量。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
