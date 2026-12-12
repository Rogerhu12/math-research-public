# R243 — 共享节点精确 C² 四角规范形的全片非平面性

## 结论及对象

本条证明一个有限、明确指定的精确规范形性质，并给出已经在公开仓库
Actions 完成的实例。它不是把原浮点 renderer、严格等距非线性极限和该
规范形认作同一个曲面。

取径向区间 $I=(r_{\rm cuff},r_{\rm cut})$，四角
$\theta_j=j\pi/2$，$j=0,1,2,3$。给定三个向量值差分迹

\[
D_j(r)=F(r,\theta_j)-F(r,0),\qquad j=1,2,3.
\]

以下精确规范形用原节点二进制数的**精确有理值**指定 $D_j$ 的共享
0/1/2 径向 jets，以精确 quintic Hermite 插值连接，加入有限内 collar
及外端径向 correction。径向小段上每个 $D_j$ 都是至多五次多项式。

**定理。**设 $I$ 有有限径向分割，三个差分迹在每个开小段上为上述多项式。
若每个小段的多项式

\[
P(r)=\det\big(D_1(r),D_2(r),D_3(r)\big)
\tag{1}
\]

均不恒为零，则任何满足以下两项的场 $F:I\times S^1\to\mathbb R^3$
都没有映入某个仿射平面的非空参数开集：

1. 对每个固定 $r$，$\theta\mapsto F(r,\theta)$ 为周期实解析函数；
2. 其四角差分正好等于上述 $D_j(r)$。

本结论不以等距性或嵌入性为前提。如果另有正则嵌入的输入，它即给出
R238 所用的活动 tail 与 collar 没有平面开片。三个差分迹由共享节点精确
Hermite 构成时，在径向接点处 C²；它们允许 C² 且角解析的场实现。

**本次实例。**run `43584222071` 的 `cardinal` lane 对 `9245` 个原节点、
`9244` 个 tail 区间及 collar/correction 分界形成的 `9246` 个小段，逐段
用精确有理运算取得 (1) 的非零值，未覆盖小段为空。因此本定理的全部
径向小段条件已经在这个有限规范形上验证，所获结论覆盖整个参数开片，
不是仅报告有限采样点不共面。

## 一、四角行列式为何排除整个平面开片

反设有非空参数开集 $U$ 的像包含在固定仿射平面

\[
\Pi=\{x\in\mathbb R^3:n\cdot x=b\},\qquad n\ne0.
\]

径向分界只有有限个，故 $U$ 内存在非空开矩形 $J\times V$，其中
$J$ 完全位于一个径向小段的内部，$V$ 为角向开弧。固定任意 $r\in J$，
实解析函数

\[
\theta\longmapsto n\cdot F(r,\theta)-b
\]

在 $V$ 上为零。实解析函数的恒等定理使它在整个连通圆周上为零。所以
四个 $F(r,\theta_j)$ 都属于同一个平面 $\Pi$，三个差分 $D_j(r)$ 都在
$n^\perp$ 中，从而 $P(r)=0$。这对每个 $r\in J$ 成立。

该小段上 $P$ 是多项式。多项式在非空实开区间恒为零，便是零多项式，
与假设矛盾。证毕。这个论证不要求四个点在每一个半径都不共面；允许
$P$ 有有限个零点。也无需先猜测平面法向或排除每一种平面。

有限径向接缝本身是一维参数集，不能容纳二维参数开集。因此结论也
排除跨接缝的平面开片。平帽内部不在 $I$ 中，本条不排除也不应排除它。

## 二、精确共享节点 Hermite 的定义和 C² 性

设相邻节点为 $a<b$，$h=b-a>0$，在两端给定同一向量差分的 jets
$(y_0,v_0,w_0)$ 与 $(y_1,v_1,w_1)$。令 $t=(r-a)/h$，设

\[
\begin{aligned}
c_0&=y_0,&c_1&=hv_0,&c_2&=h^2w_0/2,\\
A&=y_1-c_0-c_1-c_2,\\
B&=hv_1-c_1-2c_2,\\
C&=h^2w_1-2c_2,\\
c_3&=10A-4B+C/2,\\
c_4&=-15A+7B-C,\\
c_5&=6A-3B+C/2.
\end{aligned}
\tag{2}
\]

多项式 $H(r)=\sum_{k=0}^5c_kt^k$ 在左端满足
$(H,H_r,H_{rr})=(y_0,v_0,w_0)$；将 $t=1$ 代入及逐项求导，右端得到
$(y_1,v_1,w_1)$。所有运算在 $\mathbb Q$ 中进行，等式没有浮点容差。
每个节点的同一组三个 jets 被左右两段重复使用，故分段迹精确 C²。
对三个 $D_j$ 的三个坐标同时应用 (2) 即得检查器的矩阵 Hermite。

这还不是整个曲面的 C² 接缝证明：差分迹消去的共同角无关分量也须有
相容的 C² 定义；整场的其他角值须按同一场定义。四角迹本身可以实现：
取任意 C² 的 $u(r)$，令

\[
L_j(\theta)=\tfrac14\{1+2\cos(\theta-\theta_j)
                         +\cos(2(\theta-\theta_j))\},
\]

则 $L_j(\theta_k)=\delta_{jk}$，并可定义

\[
F(r,\theta)=u(r)+\sum_{j=1}^3L_j(\theta)D_j(r).
\tag{3}
\]

(3) 为 C² 且角解析的一个实现，满足所需四角差分。它只说明本条规范形
条件有实际函数意义，不宣称 (3) 等于原 tail、保留其度量或是嵌入。
原完整角节点的精确三角插值若使用相同共享 jets，也具有这些四角迹。

## 三、原节点到四角规范形的完整约定

输入是已存原 tail 节点中四个角的原始 `float64` 字节和各径向节点的
精确值；字节提取器没有先做 FFT 或重新采样。原每角 12 列的顺序为

\[
(d_x,d_y,h,d_{x,r},d_{y,r},u_r,
 d_{x,\theta},d_{y,\theta},u_\theta,u_{rr},u_{r\theta},u_{\theta\theta}).
\]

检查器把每个有限二进制数当作精确有理数，再以角 $j$ 的值减去角 0。
记该差分算子为 $\Delta_j$，上半片高度反射符号为 $\sigma=-1$。三个
平圆背景位置差分别是 $rB_j$，其中

\[
B_1=(-1,1,0),\quad B_2=(-2,0,0),\quad B_3=(-1,-1,0).
\]

由此节点位置与一阶 jets 定义为

\[
\begin{aligned}
D_j(r_i)&=(\Delta_jd_x,\Delta_jd_y,\sigma\Delta_jh)+r_iB_j,\\
D'_j(r_i)&=(\Delta_jd_{x,r},\Delta_jd_{y,r},\sigma\Delta_ju_r)+B_j.
\end{aligned}
\tag{4}
\]

二阶高度差定义为 $\sigma\Delta_j u_{rr}$。二阶 XY 差采用现有
RefinedTail 的同一非均匀网格速度差公式，但在本规范形中精确运算：
对一阶差分 $V_i$，内部节点 $h_-=r_i-r_{i-1}$、$h_+=r_{i+1}-r_i$，

\[
W_i=\frac{h_+(V_i-V_{i-1})/h_-+h_-(V_{i+1}-V_i)/h_+}{h_-+h_+}.
\tag{5}
\]

两端分别用相邻一侧的商。这里 (5) 是**规范形的定义**，不把离散速度差
未经误差分析称为原严格解的精确二阶导数。选定后，它在共享节点被两侧
完全复用，故不妨碍 (2) 的 C² 结论。

共同高度背景、其径向导数 $w,w_r$ 以及共同小均值都在 $\Delta_j$ 中
精确相消。没有把实际曲面的绝对高度或均值改为零；本条的行列式对
四点同时作任意随半径变化的平移都不变。

内 collar 用 (2) 从 cuff 的平圆差分 jets
$(r_{\rm cuff}B_j,B_j,0)$ 接到最内 tail 节点的共享 jets。外 correction
令 $r_*=r_{\rm cut}-W$，这里减法在 $\mathbb Q$ 中进行；在
$[r_*,r_{\rm cut}]$ 用 (2) 从零 2-jet 接到
“提供的外端 target 2-jet 减去未修补 tail 外端 2-jet”。在 $r<r_*$
将 correction 定义为零。因此它在 $r_*$ 精确 C²，在 cut 等于提供的
target 2-jet。若 $r_*$ 落在某个原 tail 区间内部，必须在那里再分段；
这是本次计数中额外小段的来源。

本次 target 来自直接 prefix Fourier 径向 jets 的二进制系数，在四个
角精确求值和取差。它未补付从原 prefix 到这些二进制 target 的径向
转换舍入误差；这个接口在回执中明确保持未完成。

## 四、有限有理计算为何是全片证明

在每个分割后的小段上，原 Hermite 与启用的 correction 都是至多五次
的向量多项式；即使它们使用不同的仿射径向坐标，换回 $r$ 后次数仍至多
为五。因此 (1) 的次数至多为 $15$。

检查器逐段精确计算半径

\[
r=a+(b-a)t,\qquad
t\in\{0,1,\tfrac12,\tfrac1{15},\tfrac2{15},\ldots,\tfrac{14}{15}\}.
\tag{6}
\]

这些是 17 个不同的有理点。找到任意一个非零值即证明该段多项式不恒零；
若全部为零，则次数不超过 15 的多项式有 17 个不同根，只能恒零，此时
检查器将该段列为 `uncovered`，不会反推曲面必然平面。本次每个小段都
找到了非零值，所以没有触发这个未覆盖分支。

见证文件保存小段名称、精确有理端点、见证半径、相对位置、行列式符号、
精确整数分子/分母的位数与 SHA256。分子分母由已绑定输入和检查器重新
计算，哈希用于核对所得整数；见证哈希本身不替代有理行列式计算。
整个证据不使用“非零大于某浮点阈值”的判断。

## 五、公开 Actions 的实际实例与可复现输入

公开仓库：`Rogerhu12/math-research-public`。run `43584222071`，源码提交
`a47c0f96b7a5843deb8d8ffea181beab6eb6696e`，lane `cardinal`，artifact
`14109383592`，名称 `visible-mainline-cardinal-43584222071-1`。
计算与 publisher 均成功；实际计算用时 `9.842972846999999 s`。

已执行项目|结果
-|-
原节点和字节索引绑定|`9245` 个节点全部验证
原 tail 区间|`9244`
含 collar 与 correction 分界的小段|`9246`
非零有理行列式见证|`9246`
`uncovered`|`[]`
共享节点四角径向 C²|由精确 (2) 成立
外端四角 2-jet|等于提供的 target
cuff 四角差分 2-jet|等于平圆的差分 2-jet

绑定散列如下，每个均为 SHA256。

对象|SHA256
-|-
检查器 `geometry_20261114_cardinal_tail_exact_check.py`|`1d33b952d539ae9fbbff6807f8b61c73fc65c1b85bb9514fe3d29fc0f507af8e`
四角小包 manifest|`29c7799e77147a763903d66dfbb9848f336058247fb0646207b7f8378e5c9660`
原完整 readout manifest|`2f27e53cc6880cade99ebd52eb137d1d3fd6e901c4faa2e04c2571f3ad73f118`
原闭组装 plan|`f8f508ab1c6de0463663b3124494a3350435e9e844851a09e585e90e40350c2e`
原 A checkpoint|`917d859e8a73fa663db1839e354909ae4f174bad1895f8717c20705cdd702aaf`
原 port|`7d3f77821453ccd81ca8eaba9634c899127455b76ec1b95ba27fb130503d4100`
本次压缩见证 JSON|`9029fc8dd1961e1b02a781af05a86d2d8c215adf3c013792f97ef1d8ca840433`
本次解压见证 JSON|`47f4c595d7c394b92cd9e1b1d1ea84a015efc7e2cce073af704fd90b9f24a64f`

源目录恢复和输入路径采用该 run 的 `public-source-preparation.json`，
具体小包来源与命令接口见
`../notes/2026-11-14-public-cardinal-tail-normal-form.md`。此检查只消费
已有小包，没有把旧本地数值计算冒充为新的公开 Actions 执行。

## 六、未包含的结论

1. 原 renderer 先做浮点 FFT 和浮点 Hermite 系数运算；本条先取节点精确
   有理值，再共享节点精确重建。两者未证明完全相同，也未给出差的统一界。
2. 四角差分的 C² 和 target 等式不补付整个角场、共同高度均值及 prefix
   原场之间的精确 C² 接缝。
3. 任一非零见证可以很小。本条没有给出加密或严格非线性极限下保持非零的
   统一界，也不从有限 Fourier 场直接推断极限仍角解析。
4. 本条不证明嵌入、全时 reach、真正整面幅度门或当前 `delta_E > 0`。
   将它用作 R238 输入时，必须在同一个几何对象上另付这些所需前提。

因此回执中 `literal_previous_renderer_binary_field_identity`、
`exact_prefix_seam_and_common_mean_C2_paid`、
`exact_nonlinear_limit_nonplanarity_certified`、`actual_delta_E_certified`
和 `task_completed` 均保持 `false`。R242 可在其严格等距且角解析前提下
为精确极限提供另一条结构性无平面开片证明；本条没有混用这两种对象。
