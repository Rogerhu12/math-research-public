# R260. 同一 988d 原材料帽从 $.2566$ 到 $R$ 的完整有限嵌入环领

存在一张显式 $C^2$ 环面图，覆盖 $\mathrm{fl}(.2566)\le r\le R=\mathrm{fl}(.295)$ 的所有材料角。它由 R255 的 988d 初始空间词构造，归一第一基本形式相对 R212 同一固定 $g_*$ 的谱误差小于 **$1.89538\,10^{-13}$**。其主曲率绝对值小于 $.632252$，原点支撑大于 $1.18239504$，原点半径小于 $1.25650208$。内外端各有自身确定的三行有限空间 Fourier 多项式。此环覆盖 R257 和 R258 之间全部 $.0234$ 径宽；两端与相邻准确图的空间导数仍需比较和拼接。

## 这个有限曲面如何定义

从八字段 SHA-256 为 `988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278` 的完整共边出发，按 R252 原 Gauss–Codazzi 和 Gauss–Weingarten 方程同步推进空间标架。使用 1024 个原曲线角点、224 个方程频率和最大 $.000035$ 的 RK4 步。原材料角为 $\theta=\psi+p(\psi)$，其中 $d\theta/d\psi=|G'|/\mu$。为保留小的有号修正，先减精确参考图 $(r\cos\theta,r\sin\theta,Z_0)$。在 91 个节点记录修正的三坐标与两阶物理径导。位置非零模从 $X_\theta/(ik)$ 得出，竖直零模直接积分；材料 Fourier 投影采用 $e^{-ikp}$ 的八阶展开。这些浮点操作用于定义候选，后面的度量结论针对所得确切有限函数。

三分量采用 $x$ 的奇余弦、$y$ 的奇正弦、$z$ 的偶余弦，最高奇频 255，偶频 256。每份节点有号值和一、二径导按 $2^{-110}$ 作为单位就近取整数，同一节点给两侧同一组数。用唯一五次 Hermite 多项式填满 90 跨，然后加回精确参考图。原窗端 $.280$、$.285$ 在函数定义中取实际有理数 $7/25,57/200$，其余径词用读回的二进制有理数。完整 91 节点的归档输入 JSON 连同末尾换行在本次执行的 SHA-256 为 `64c172799c2c89520ca91ea2e611dabfce906844de205349d5b01c2752c9658b`。重放器对实际重建的全部数组重新签名、实证全部盒。

## 原 Gram 的整域有理证

每跨令 $h=r_b-r_a$、$t=(r-r_a)/h$。直接构造三项的完整有号 Laurent–径向多项式
$$
 A=X_t\cdot X_t-h^2(1+w^2),\qquad
 B=X_t\cdot X_\theta,\qquad
 C=X_\theta\cdot X_\theta-r^2 .
$$
$w$ 是原 13 个有号宏窗在此径域的准确多项式。所有窗端均分割，相对宏窗保留乘原背景的项。用大整数带符号 Kronecker 乘法计算全部三项乘积。每个整数槽位数按最大输入位数、全部径次、系数项数取保守上界，以便直接还原整数系数。每个 Fourier 系数的径向幂系数准确转为 Bernstein 系数，取该频上最大绝对值再对正负所有频率求和。这给出整圈所有角、整个闭径跨的上界。相对原度量的二维谱范数由
$$
 \frac{\lVert B\rVert_\infty}{hr_a}
 +\max\!\left(\frac{\lVert A\rVert_\infty}{h^2},
                 \frac{\lVert C\rVert_\infty}{r_a^2}\right)
$$
控制，这里 $E=1+w^2\ge1$。三个绝对归一项的各跨最大上界分别小于 $1.37936\,10^{-13}$、$6.22880\,10^{-14}$、$1.96704\,10^{-14}$。先在每跨合成再取整个域的最大，最坏位于零起第 51 跨，左端 $r=0.2782608695652174$，得陈述上界。90 个实际有理上界的 JSON 数组及末行换行 SHA-256 为 `cd286622e391eeb4600d4935b945438b825839cd8f4e8de706993eace9a50262`。另在第 0、28、48、89 跨的 $t=2/7,\theta=\pi/4$，由六个实节点 Hermite 基独立算三项乘积，与完整 Laurent 展开逐行有理相等。

## 整环嵌入与两个实际端口

对修正图 $U$ 的每个分量及其导数，用每个角频率的精确 Bernstein 界估计。水平 Cartesian 一阶扰动的算子范数小于 $.00309153$。竖直图斜率由 $\lVert U_{z,r}\rVert+\lVert U_{z,\theta}\rVert/r$ 除以水平映射的最小奇异值下界控制。用原平面极坐标正交架，修正的 Hessian 三项分别为 $U_{rr}$、$U_{r\theta}/r-U_\theta/r^2$、$U_{\theta\theta}/r^2+U_r/r$。它们给出的法曲率商上界产生开头的曲率常数。实际单位法向竖直分量大于 $.99539120$，水平极角的行列式除以 $r$ 大于 $.25566806$。每个投影圈与水平圆同伦且极角严格递增，固定水平极角时投影半径随 $r$ 严格递增，故整环嵌入。

在 $r=\mathrm{fl}(.2566)$，有限图竖直两行与 R257 相同 97 个高度和 97 个径坡词逐项作有理 Fourier 差，按频率乘一次或二次再取绝对和。所得全角界为
$$
 |\Delta Z|<9.939\,10^{-16},\quad
 |\Delta Z_\theta|<9.499\,10^{-14},\quad
 |\Delta Z_{\theta\theta}|<1.994\,10^{-11},\quad
 |\Delta Z_r|<3.075\,10^{-13},\quad
 |\Delta Z_{r\theta}|<6.318\,10^{-11}.
$$
97+97 是输入迹，R257 准确 Dirichlet 解有自己的非零 Neumann 差。两者没有在此借用独立刚体相配。本条的有限外端也还需同一 988d 原曲线的准确 Frenet 二阶连接；R258 在外环提供准确解的存在，并不自动使两份端口逐字相等。

[全部节点构造](../scripts/resume_980f70e5/common_finite_collar_build.cjs) · [有理全域验证与独立点检](../scripts/resume_980f70e5/common_finite_collar_verify.cjs) · [完整重放](../scripts/resume_980f70e5/replay_common_finite_collar.cjs) · [988d 共同物理词](../scripts/resume_980f70e5/parameters/keep-shared-shoulder/joint-cbb-free-equator-axes.json) · [本曲线的准确外领](R258-the-exact-inward-collar-of-the-axis-constrained-common-curve.md)

~~~sh
node replay_common_finite_collar.cjs parameters/keep-shared-cap/raw-100.json parameters/null-original-returns/keep/annulus-final.json parameters/keep-shared-cap/joint-988d-free-equator-axes-cap.json finite-collar
~~~
