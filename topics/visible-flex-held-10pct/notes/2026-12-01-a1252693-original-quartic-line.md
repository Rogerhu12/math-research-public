# 冻结环原方程的可行牛顿线搜索

此说明配套 geometry/annulus_quartic_step.py。它给同一有限维原环、固定 $g$、固定 $H$、固定内圈仿射切口的一次状态校正选取步长。已有两组真实方向的二阶回代见 R172 与 R175 补记。以下算法尚未用于新的实际场。

设 $X$ 为所有径向节点上的 $Y,V$，$F$ 为节点、中点及两个边界的全体原行。残差同伦的一步可以有固定偏移 $o$。令 $r=F(X)-o$，给定有限精度计算的方向 $d$，在 $X-\lambda d$ 上组装 $L=F'(X)d$ 与齐次二次项 $Q=Q(d)$。Hermite 中点是节点量的线性函数，物理 Darboux 行在固定度量上是状态的二次多项式，运动学、外高度以及以真端为锚的内边界行均为仿射。因此对每一行都有

$$F(X-\lambda d)-o=r-\lambda L+\lambda^2Q.$$

即使 $Jd$ 与 $r$ 有原行误差，仍使用真实 $L$。令 $b=-L$、$c=Q$，平方残差的导数除以二恰为

$$ r\cdot b+(\|b\|^2+2r\cdot c)\lambda+3(b\cdot c)\lambda^2+2\|c\|^2\lambda^3.$$

每个原物理节点、中点、投影角的域指标为 $D=1-w^2(u^2+(1+p)^2/E)$，其中 $u=\partial_\theta U$、$p=P$。沿同一负方向，记 $\delta u=\partial_\theta dU$、$\delta p=dP$，则

$$D(\lambda)=D(0)+2w^2\bigl(u\,\delta u+(1+p)\delta p/E\bigr)\lambda-
w^2\bigl((\delta u)^2+(\delta p)^2/E\bigr)\lambda^2.$$

每个可行域沿线是包含零的区间。给定初始严格满足的下界，可遍历原节点、中点及所有原投影角，取首次触界步长的最小值，并在开端点处留明示的内部裕量。平方范数在所得闭区间的全局最小值只能出现在端点或上述三次式的实零点。实现用三次式导数的二次实根分隔单调区间，再分别解过零区间，保留转点以覆盖重根并用原 assemble 比较候选值。程序记录原域、各步真实平方范数和二次恒等式回差。只有原组装的严格下降和域正性同时成立才返回状态。

源接口为 quartic_step(model,t,state,direction,scale,residual_offset=offset)。方向符号遵循 annulus_node_nullspace.correction 的 $Jd=r$，候选是 $X-\lambda d$。此模块覆盖完整径向节点与中点的离散域；连续角、区间内其他径向位置、$S$、曲率界、深端重反馈和外肩接缝仍分别按对应原门检查。二阶路径 $X-\lambda d+\lambda^2z$ 会把残差提升至四次、平方范数提升至八次，不能套用这里的四次求最小值。


有限精度实现以浮点数构造域端点、三次式系数和候选根；近重根的分隔仍是数值计算。上述全局极小值的必要候选定理是精确代数结论，当前实现不提供区间认证的全局最优值。其接受保证来自每个候选在原 assemble 上重新计算的严格残差下降与原投影样本正域，源码同时保留恒等式回差。接口尚未在新的科学场上执行，不将此工具登记为一次新的收敛结果。

源码 Git blob 为 06dadfe3dde60aed493f01842b6f3c25ffa86e34，路径 scripts/resume_a1252693/geometry/annulus_quartic_step.py。本说明从原物理行逐式核过 $L$、$Q$、域二次式与三次导数。两条已实际求解方向的对照在[原二次响应](2026-12-01-a1252693-two-real-quadratic-directions.md)。
