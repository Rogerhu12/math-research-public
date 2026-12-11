# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：fb73c3fcfe0c6d11a6a68971267e73484424b721。

## 近期已证明

- [**R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference**](results/R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference.md) 已证明。任意数域上同一个混合除子给两条完整二维 Kummer 类，按确定乘数归一后完全一致，且在 p 外处处不分歧。两辅助素数处还各在局部乘法直线上。两份模 p² 表示的差给出一个明确非零且与这条类杯积为零的伴随类。

- [**R2119-exact-intersection-of-two-actual-degeneracy-images**](results/R2119-exact-intersection-of-two-actual-degeneracy-images.md) 已证明。在两辅助素数的混合层上，两个差退化拉回的基本型 p 主挠群相交恰为整个二维剩余表示。两份实际尖点完全重合，诱导同构的 Weil 乘数为 (s−1)q_p(s)/((r−1)q_p(r))。证明在带完整射影标记的特殊纤维比较两条环面直线。

- [**R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime**](results/R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime.md) 已证明。每个正号真极点 q 都强制原点在经典旧部与其正交补的有理点和之外。两部分有理点的和在整个雅可比中所缺的商含完整秩 q 的模 p 标准表示。该障碍可在有序线对的小域上用 q 处赋值直接检出。

- [**R2119-a-linear-height-over-conductor-gain-from-binary-vanishing-alone**](results/R2119-a-linear-height-over-conductor-gain-from-binary-vanishing-alone.md) 已证明。只要两条 Legendre 类全零，原曲线适当二次扭与 Cartan 扭的对数导子、Cartan 判别式对数都为 O(H/p)。任意 m 的两扭分点合成域的对数根判别式为 O(H/p+log(2m))。两类椭圆接触中非整除部分的全深度也受 H/p 控制。

- [**R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight**](results/R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight.md) 已证明。两枚非 Wieferich 辅助素数均非 ±1 模 p 时，权 p−1、剩余迹 1+ℓ⁻¹ 的两素数层尖点代数若非零就是全分歧离散赋值环。由此任一特征零重数一的稳定整格都只有一维同时剩余特征空间。权二对应的 1+ℓ 尖点系统不存在。

- [**R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole**](results/R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole.md) 已证明。每个正号分母素数 q 的额外尖点层在去旧商及其对偶上给两个确切有理 p 阶点。两者配对为 [q] 的非零倍，原点上的整个检测也由同一对偶点给出。高阶自配对在 p 处恰有 p² 阶。

- [**R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime**](results/R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime.md) 已证明。对每个 q≡1 模 p 的实际分母素数，q 层的原点差在 p^{1+v_p(q−1)} 阶尖点配对中给出完整的秩 q 增广模。去掉经典 X₀(q) 旧部后仍有模 p 注入，并有真正精确层 q p² 的非挠标准分量，a_q=1。允许 p 整除辅助伽罗瓦群阶。

- [**R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality**](results/R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality.md) 已证明。无界性问题可等价限制到每条非 CM 曲线的最大异常素数 p。对这种全部原点，区间 [p⁸,2p⁸] 内除零比例外的每个预选辅助素数 r 都给同一个事先确定的基本型新形式商上的实际、p 饱和且在 p 处可检测的标准分量。无整性、高度、分母或类群限制。

## 当前缺口和工作文件

对实际交换同源方格，须判定这个共同类有多大。仅有一个自动成立的提升条件仍不能给出全局矛盾。

继续在原点的实际方格上检验非消失，并用同一消失条件对比不同素数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
