# 大振幅闭面仍缺的命题

Astra-larger-c9e73f4a-20261205。课题未完成。[上轮缺口及原始材料](GAPS-Astra-larger-bbc97128-20261204.md)。

1. **同一固定度量的整闭族。** 构造连通闭材料面 $M$、固定 $g$、物理参数与 $[0,T]$ 上的强 $C^2$ 连续嵌入族 $F_t$。全部 $M\times[0,T]$（含极盘、腰及拼缝）有 $\|g^{-1/2}(F_t^*e-g)g^{-1/2}\|_{\rm op}\le10^{-6}$；保持输入的实际精化达到原 solver 或机器容差。严格等距存在性与数值收敛分别陈述。
2. **同一族的两种位移。** 对起始整像直径 $D$ 给有效上界；某一相位对全部 $E(3)$ 的材料最大位移至少 $.2D$，某相位的整像 Hausdorff 商严格为正。
3. **同一族的厚度及交付。** 全相位 reach 至少 $.1D$，包括近弦、远弦与曲率。提供若干共同材料索引的整网格，每份小于 5 MB，按根规则以可复现程序及工件交付。

## 哪些进展改变了这些缺口

R1306 对旧帽和旧 $g$ 的闭合给出真正排除。R1308 支付新帽、新腰的全域线性 Codazzi 条件；非线性 Gauss 和空间闭合仍开。原 2228f6f4 图有限网谱误差 .00544182；加密采样曲率本身不缩短第二、三项。[接手时完整交接](https://github.com/Rogerhu12/math-research-public/blob/b658b6b7c2d1bf971bef34e6f7afd406d9ce771d/topics/visible-flex-larger-amplitude/HANDOFF.md)。

[R1309](results/R1309-spherical-material-circle-actions-and-the-exact-full-orbit-metric-error.md)把静态球上**存在任意材料旋转**改写为真实整面保角因子给出的六维矩阵存在非零核，并给出每个候选流在整个区间上的最优固定度量误差。对于三镜、非常曲率的球，所有可能旋转的极点必须是三个实际空间坐标轴交点对中的一对；另外两对具有相同内蕴 Gauss 曲率。于是三个真实轴点对曲率各异便足以完全排除该固定像，且无需数值保角坐标。旧真滚盘的极点曲率零，2228 两个腰轴点的全二阶数值给异号；后两数尚需可靠包围才能用于严格排除。曲率不等本身不给 $10^{-6}$ 的误差下界。可改变整个空间图再寻找本征的旋转流；只重标相同图的整像位移始终为零，需在真正可搬运的标片接缝另付共同度量、整像区分及全时法管。

## 邻题与换物件

- [母题 R9036](../visible-flexible-closed-surface/results/R9036-a-complete-fixed-metric-numerical-family-with-free-deep-refinement.md)的固定输入、全时管和五网格可复用；[R9032](../visible-flexible-closed-surface/results/R9032-bf5e-all-time-material-and-image-upper-bounds.md)严证原命名族材料比小于 .171259。
- [邻题同轴同向双盘](../visible-flex-new-mechanism/results/R938-two-coaxial-evenly-oriented-planar-poles-on-a-rounded-u-shaped-sheet-have-a-strict-thickness-and-material-amplitude-budget.md)已有真闭球 $D<4.49$、reach $>.46699$；在两极实现相反材料角向即可用两单位圆得 $\delta_{\rm mat}\ge\sqrt2$。实际 U 形产品的前后内距失配排除直接重标；邻题正改变整个空间连接区。[进度](../visible-flex-new-mechanism/HANDOFF.md)。
- Hu (2026), *Smooth isometric bending of a closed sphere*, 定理 2.5、10.3，给出定性精确闭族；其选非径向解的 $q$ 改变设计度量，同一度量的变量是相位，内外平领均逐点固定；宏幅未付。[作者论文](https://hexagonmath.org/2611.00534v1)。
