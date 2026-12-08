# R940：原真腰的共享喷C²芯已在完整4096矩形上直接满足1ppm度量与局部几何条件

**状态：已证明，有向区间覆盖。** 本结论针对一张明确的共享节点五次Hermite位置函数；不是独立PDE喷的拼表，也不把理想Gauss–Codazzi解的几何界直接转移给数值插值。

## 定理与对象

以原第十九条解析闭腰$\Gamma$为弧长曲线，$P$为它的真实周期，$R=P/(2\pi)$。
$\Gamma$及其有向Taylor余项是原工件中的同一对象
`06a3eaff339310bd6cc213b337636152b18c66b56328f3ac8cf39c63b82bea98`。
令
$$
 \lambda=3/25,\qquad J(z)^2=1+\lambda^2z^4/6,\qquad
 \ell(z)=\int_0^zJ(v)^{-1}\,dv.
$$
$h$取实际第十七物快照中的`exact_Cauchy_height`，作为精确dyadic数。
从原131072轨迹按脚本提取同一组修正喷，冻结每个深度节点、精确角节点
$u_i=2\pi i/1024$上的$\partial_z^a\partial_u^b\delta$，$0\le a,b\le2$。
六项来自原保存六喷减去解析基项的原浮点计算，余下三个混合导来自原位置算法的同一角向周期三次插值。
**冻结的是这些实际计算得到的共享dyadic参数**；并不声称它们等于理想PDE的精确喷。
$z=0$行全部置零，与原位置算法的明确初喷投影相同。

在各节点矩形上取共享数据的精确张量五次Hermite函数$\delta$，定义
$$
 X_H(u,z)=\Gamma(Ru)+(h+\ell(z))e_y+\delta(u,z).
$$
令$z_c$为快照中`blend_core`的精确二进制值，即浮点$.02$表示的dyadic数。
它不小于$1/50$。在整个
$\mathbb R/(2\pi\mathbb Z)\times[0,z_c]$上，$X_H$是$C^2$浸入，且对
$$
 g_*=R^2J^2du^2+J^{-2}dz^2
$$
满足
$$
 (1-\varepsilon_*)g_*\prec X_H^*e\prec(1+\varepsilon_*)g_*,
 \qquad \varepsilon_*=3.158060\times10^{-7}<10^{-6}.
$$

取$r=.952905$、$D=8.9$及
$A=\operatorname{diag}(30545,148552,2966631)/2^{20}$。
以第十七物固定的外向符号取法向$N$，并令$\mathrm{II}_{ab}=N\cdot X_{ab}$。
整个芯同时有：
$$
 G-r\mathrm{II}\succ0,\qquad G+r\mathrm{II}\succ0,
$$
$$
 N\cdot A(X_H-rN)>.09011885,\qquad
 D^2/4-|X_H|^2>1.4405805 .
$$
共同缩放$\operatorname{diag}(R^{-1},1)$后的两个焦矩阵，最小特征值分别大于
$.46720927$、$.0015338206$。这两个数是缩放后矩阵的特征值下界，不冒充直接的$1-r|\kappa|$余量。

## 相容性及完整Gram证明

一维区间长$h_0$的五次Hermite Bernstein控制严格为
$$
 v_0,\quad v_0+\frac{h_0}5v'_0,\quad
 v_0+\frac{2h_0}5v'_0+\frac{h_0^2}{20}v''_0,\quad
 v_1-\frac{2h_0}5v'_1+\frac{h_0^2}{20}v''_1,\quad
 v_1-\frac{h_0}5v'_1,\quad v_1 .
$$
先角向、再深度向应用该公式。相邻块共享同一三乘三节点喷，故在公共边上值、首导和全部二导的Hermite多项式一致。
末角列与首角列取同一数据，周期边也一致。因此$\delta$全域$C^2$。
在$z=0$，所有修正二喷为零，而$\ell'(0)=1,\ell''(0)=0$，所以它以精确二喷接原柱带。

记$T=\Gamma'(Ru)$，$U=\delta_u$，$V=\delta_z$。
原解析腰严格有$|T|=1,T_y=0$，故完整误差为
$$
 \Delta G_{uu}=2RT\cdot U+|U|^2-R^2(J^2-1),
$$
$$
 \Delta G_{uz}=RT\cdot V+J^{-1}U_y+U\cdot V,\qquad
 \Delta G_{zz}=2J^{-1}V_y+|V|^2.
$$
因此相对对称矩阵$E=g_*^{-1/2}(G-g_*)g_*^{-1/2}$的三个分量是
$$
 E_{11}=\frac{\Delta G_{uu}}{R^2J^2},\qquad
 E_{12}=\frac{\Delta G_{uz}}R,\qquad E_{22}=J^2\Delta G_{zz}.
$$
$\|E\|_2$不超过最大绝对行和。
本次在每一个完整节点矩形上以224位Arb和Bernstein凸包直接包住这些表达式，
全部4096个矩形的最大有向行和上界为
$3.1580595355462654\times10^{-7}<\varepsilon_*$。
故上述双边谱不等式在完整芯上成立，并蕴含秩二。

任何共同可逆坐标拉回都保持这对不等式。
若将本结论用于完整比较靶，仍须明确证明其固定尾按同一数学定义等于$g_*$；
旧浮点坐标桥的小误差不单独代替该恒等式。

## 同一位置导数给出的局部几何

令$C=X_u\times X_z$，并分离其解析主项：
$$
 C=RJ^{-1}(T\times e_y)+C_1,\qquad
 C_1=R(T\times V)+J^{-1}(U\times e_y)+U\times V .
$$
由原弧长曲率$\kappa_\Gamma=T_x\Gamma''_z-T_z\Gamma''_x$，
$$
 X_{uu}\cdot C=R^3J^{-1}\kappa_\Gamma+
 R^2\Gamma''\cdot C_1+\delta_{uu}\cdot C,
$$
$$
 X_{uz}\cdot C=\delta_{uz}\cdot C,\qquad
 X_{zz}\cdot C=\ell'' C_y+\delta_{zz}\cdot C.
$$
以同一$\sigma/\sqrt{\det G}$乘这三项得到完整$\mathrm{II}$。
程序对$\operatorname{diag}(R^{-1},1)(G\pm r\mathrm{II})\operatorname{diag}(R^{-1},1)$
检查两个对角元及行列式严格为正，并以$\det/\operatorname{tr}$给出上述特征值下界。
这严格推出两个主曲率的$r|\kappa|<1$。

同一法向代入正流支持函数，位置中的积分以
$z/J(z)\le\ell(z)\le z$包住。
逐盒所得最小有向支持下界为$.09011885696508433$，最小有向球余量为$1.440580512692775$。
因此定理所列局部几何条件全部成立。

## 覆盖、数学定义与实际回执

原芯由1024角列、4深度条构成。
本次**4096原矩形全部直接通过，4096个访问，4096已证块，未决0、未访问0**。
没有仅按网点判断，没有用省略的网格或细分预算补结论。
真实周长乘有理角分数得到每个$\Gamma$区间；与所有相交Taylor单元取交并保留已证余项。
四分之一反射覆盖全腰；深度区间使用真实二进制端点。故接缝和端点均包含在覆盖内。

共享喷文件SHA-256：
`713ad11e459444ab7d63d68c5595e105bc5c4de6cf0868848d9a6af7cfabdeb6`。
完整分区SHA-256：
`2f5f5b51fb70fb277153c17e62416a8cba6318bbf70d8b97f1640d7395ef0dcc`。

与原独立舍入BPoly控制在匹配归一化单元上的六喷控制差，上界依次为
$$
(1.861{\times}10^{-21},\,1.586{\times}10^{-18},\,4.375{\times}10^{-19},
\,1.613{\times}10^{-15},\,3.965{\times}10^{-16},\,4.024{\times}10^{-16}).
$$
这记录两个系数定义的接近程度；不是整个浮点执行的统一误差界，也不把原舍入段自动当作精确$C^2$对象。
$\max|\delta_i|<7.005553\times10^{-8}$同样由完整块得到。
初行原$\partial_{uu}$残差$1.9877117986288884\times10^{-8}$已按对象定义明确置零，其余初行槽为零。

复现入口：

- 源：`scripts/r940_certify_the_literal_shared_jet_cauchy_core_directly_without_a_PDE_error_transfer.py`，blob `69f715e131e382eb7897addc72614dcaca1aecad`。
- 参数：`computations/20261208-direct-whole-core-Gram-and-geometry-on-the-exact-shared-jet-Cauchy-interpolant.json`，SHA-256 `72706b4cc5f6907e2946c00bde40919483132ed01153a1f96c82bd3fdba13098`；所有依赖及三份原工件均逐一固定哈希。
- [原生48188239046](https://github.com/Rogerhu12/math-research-public/actions/runs/48188239046)，job `147908885272`，trigger `625ba8641d9c344c6a391b63b28a9cecbdc01caf`，attempt 1。
- 科学核实际4.287899057秒；外层含导入4.787859341秒。未重解原PDE、旧面积或任何物理优化。
- Artifact `16230161606`，630372 B，SHA-256 `dfe0d4fbe1e2b3ea924a5a6542035aaa07c89d23a8d8005889e78f91b436ea10`。
- [完整小文本回执](../computations/20261208-directed-complete-shared-jet-C2-core-certificate-result.json)保留全部有向数值及来源。

本结论只支付明确开放芯的一项完整度量和局部几何缺口。
软混合与外帽须使用同一共享喷数学对象继续检查；整个闭面reach、全时间共同度量及冻结后机器精度尚未由此得到。
