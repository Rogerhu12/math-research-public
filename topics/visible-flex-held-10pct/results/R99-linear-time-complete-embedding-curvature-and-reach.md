# R99：理想线性时间插值的完整嵌入、曲率与 reach 传递

正式登记：2026-11-28，Astra-held10-7c4e33ee-20261128。沿用 [R98 的同场时间误差界](R98-linear-time-refinement-complete-c2-and-relative-metric.md)与 [R23 的全局正支持量引理](R23-shared-jets-closed-c2-geometry.md)。[原完整记录](../notes/2026-11-28-tail-linear-time-geometry-transfer.md)及其 JSON 保留原字节；下列是条件证明，不是新数值场的实际证书。

## 1. 本条实际完成的范围

本条证明并实现一个完整条件命题：从**同一实际闭图、同一固定度量、同一公共 atlas**的零至二阶误差，给出线性时间插值及其整条直线同伦的支撑、主曲率和 reach 下界。它使用 R23 已证明的全局正支撑引理，不把局部正 Gram 矩阵当作嵌入性证明。

完整证明如下。纯 `Fraction` 源为 `scripts/resume_20261128/tail/linear_time_geometry_transfer.py`；独立有理点 jet 检查为同目录的 `check_linear_time_geometry_transfer.py`。本条没有真实 own fixed 场输入，没有重新计算 prefix、tail、mean、native J 或旧 R90 证书，也没有声称当前已得到新实际图的全时 reach。

一个具体尚欠输入是基础场的**完整坐标二阶 jet**上界。现有几何叶的法向二阶形式及曲率 PSD 标量不能替代它。这里将这个缺项单独写清，并给出可从真正完整场系数支付的量；不把 R98 的时间二阶导数界误当基础场空间 Hessian 界。

## 2. 完整场与坐标合同

设 $M$ 是已通过公共两阶接缝核验的定向闭 $C^2$ 球面，$g$ 是固定正定度量。所有映射使用同一个与时间无关的 atlas；坐标变化不能随时间插值另行改变。设真实族 $Y_t:M\to\mathbb R^3$ 的外向单位法线为 $n_t$，并对全部材料点及 $t$ 有

$$
|Y_t-c(t)|\le R,\qquad
(Y_t-c(t))\cdot n_t\ge\sigma>0,\qquad
|\kappa_i(Y_t)|\le K,
$$

以及同一 $g$ 下的全域相对度量界

$$
\left\|g^{-1/2}(DY_t)^TDY_tg^{-1/2}-I\right\|_{\rm op}\le\eta<1.
$$

$c(t)$ 可以是实际 held frame 的移动中心；在比较 $Y_t+uE_t$ 时，始终使用同一个 $c(t)$，不通过改变中心隐藏位置误差。

给定 $C^2$ 误差 $E_t$，令

$$
|E_t|\le e_0,\qquad
\|DE_tg^{-1/2}\|_{\rm op}\le e_1.
$$

在每个指定坐标图中，对每个该点的 $g$ 单位向量 $v$，再要求

$$
|D^2_{\rm coord}Y_t[v,v]|\le B_2,\qquad
|D^2_{\rm coord}E_t[v,v]|\le b_2.
$$

这里 $D^2_{\rm coord}$ 是向量值普通坐标二阶导数，**不是**协变 Hessian。$B_2,b_2$ 已经按 $g$ 单位向量归一；它们必须统一控制选定 atlas 的全部图域和全部公共接缝两侧。

若实际程序更方便提供普通坐标 Frobenius 界

$$
\|D^2_{\rm coord}Y_t\|_F\le H_2,\quad
\|D^2_{\rm coord}E_t\|_F\le h_2,\quad
\|g^{-1}\|_{\rm op}\le\gamma,
$$

则可取

$$
B_2=\gamma H_2,\qquad b_2=\gamma h_2.
$$

确切因子是 $\gamma$，不是 $\sqrt\gamma$：$g$ 单位向量满足 $|v|^2\le\gamma$，而二阶量是双线性的。对二维对称向量 Hessian，所用完整 Frobenius 范数为

$$
\sqrt{|Y_{11}|^2+2|Y_{12}|^2+|Y_{22}|^2}.
$$

混合二阶项的系数 $2$ 必须保留。归一化是在一个点对坐标向量求值，不对随点变化的 $g$ 正交标架求导，因此不漏标架导数项。

## 3. 整条同伦的浸入与方向

记 $a=\sqrt{1+\eta}$、$s=\sqrt{1-\eta}$、$\mu=e_1/s$，并假设 $\mu<1$。固定一点，以 $g$ 正交标架表示

$$
A=DY_tg^{-1/2},\qquad B=DE_tg^{-1/2}.
$$

$A$ 的最小奇异值至少 $s$。故对所有 $0\le u\le1$，

$$
|(A+uB)v|\ge(s-ue_1)|v|>0.
$$

所以整个 $Y_t+uE_t$ 都是浸入。它们保留原公共两阶 atlas，因为取线性组合不会改变相同坐标下的两侧接缝恒等式。

方向同样可以直接核对：$\|A^\dagger uB\|<1$，所以 $I+uA^\dagger B$ 的行列式沿 $u\in[0,1]$ 不过零并从 $1$ 开始为正。由

$$
\det\bigl(A^T(A+uB)\bigr)
=\det(A^TA)\det(I+uA^\dagger B)>0
$$

可知两组切向量的叉积点积为正。所取 $n_{t,u}$ 是同一外向方向的连续法线，而非任选符号。

## 4. 法向、位置和支撑的显式误差

两切列的叉积差满足

$$
|(A_1+uB_1)\mathbin\times(A_2+uB_2)-A_1\mathbin\times A_2|
\le 2ae_1+e_1^2=:d.
$$

原面积因子 $|A_1\times A_2|=\sqrt{\det(A^TA)}\ge1-\eta$。对任意非零向量 $v,w$，有

$$
\left|\frac v{|v|}-\frac w{|w|}\right|
\le\frac{2|v-w|}{|w|}.
$$

结合上一节已支付的新叉积非零性，得整个同伦的统一法向界

$$
|n_{t,u}-n_t|\le
\nu:=\min\left(2,\frac{2d}{1-\eta}\right).
$$

因此可统一取

$$
R_* =R+e_0,\qquad
\sigma_* =\sigma-R\nu-e_0,
$$

使 $|Y_t+uE_t-c(t)|\le R_*$ 且

$$
(Y_t+uE_t-c(t))\cdot n_{t,u}\ge\sigma_*.
$$

这是对全部 $u$ 和全部 $t$ 的连续界，不是端点或节点采样结论。

## 5. 完整主曲率传递

对 $g$ 单位向量 $v$，原第二基本形式给出

$$
|n_t\cdot D^2_{\rm coord}Y_t[v,v]|
\le K|DY_tv|^2.
$$

新法向对完整坐标二阶 jet 求值，得到

$$
\begin{aligned}
|n_{t,u}\cdot D^2_{\rm coord}(Y_t+uE_t)[v,v]|
&\le K|DY_tv|^2+\nu B_2+b_2,\\
|D(Y_t+uE_t)v|&\ge(1-\mu)|DY_tv|,\\
|DY_tv|^2&\ge1-\eta.
\end{aligned}
$$

由正定第一基本形式下的 Rayleigh 商，整条同伦的两条主曲率绝对值均不超过

$$
K_*=
\frac{K+(\nu B_2+b_2)/(1-\eta)}{(1-\mu)^2}.
$$

该式不需要三阶空间导数。它也没有把固定坐标 Hessian 换成仅含法向分量的协变量：普通坐标加速度在第二基本形式中的额外项是 $D(Y_t+uE_t)\Gamma$，被同一个新法线消去。计算 $B_2$ 时保留切向二阶分量，正是支付法向改变所需的成本。

误差全为零时，$\nu=\mu=b_2=0$，公式准确回到原 $K$，不会凭空引入 $(1+\eta)/(1-\eta)$ 的固定曲率膨胀。

## 6. 全局嵌入与 reach，而非局部正则性

若 $\sigma_*>0$，则每个完整 $Y_t+uE_t$ 都满足 R23 的同一正支撑闭球面引理。于是它们全部嵌入，且

$$
\operatorname{reach}(Y_t+uE_t)
\ge r_*:=\min(\sigma_*,1/K_*).
$$

此处使用的全局机制是 R23 已证的法向偏移层：对 $|v|<r_*$，偏移映射仍正则、仍正支撑，径向投影是球面的一层覆盖，偏移层沿每条径向射线严格有序，故最近点法向表示唯一。它同时排除自交和不同局部片的近距碰撞，不只排除局部奇点。

所有 $t,u$ 的直径统一不超过 $2R_*$。因此一个完全保守、对各种初始或全族直径上界都适用的比例为

$$
\frac{\operatorname{reach}}D
\ge\frac{\min(\sigma_*,1/K_*)}{2(R+e_0)}.
$$

若归一化直径严格取初始图直径，时间网格包含 $t=0$ 时该初始图根本不变，可以另用原已证初始直径上界；本源没有借这个更紧选择减少任何成本。

## 7. 接 R98 的真实线性时间误差

令 $Y_t^{\rm lin}$ 是同一真实族在时间网格上的分段线性插值，最大网格间隔为 $h$，并取 $E_t=Y_t^{\rm lin}-Y_t$。R98 的同 atlas 真常数给出

$$
e_0\le\frac{h^2M_2}{8},\qquad
e_1\le\frac{h^2M_{g,2}}8,\qquad
b_2\le\frac{\gamma h^2M_2}{8}.
$$

这里 $M_2$ 同时控制向量位置、一阶 Jacobian Frobenius 及对称坐标 Hessian Frobenius 的时间二阶导数；最后一个式子使用上一节明确的二次型归一化因子 $\gamma$。它不能从有限 GL 位置查询返回的一组 jet 推断。

全图相对 metric 可以直接使用 R98 更强的端点 Gram 恒等式，统一上界为

$$
\eta_{\rm lin}\le\eta+\frac{h^2V_{g,1}^2}{4}.
$$

对 $h=1/n$，源同时检查该 metric 门和上一节完整 reach/直径门。`minimal_time_grid` 用严格有理比较倍增再二分，返回**这组充分界**第一次通过的整数 $n$，并核 $n-1$ 未过；它不称这是实际图的最小时间网格或最佳比例。

若原几何有严格比例余量，$\eta$ 对 metric 目标有严格余量，且这里全部常数有限，则存在有限 $n$ 通过这些门。代码使用严格验证的有理平方根上下界，法向、奇异值、曲率及比例计算没有浮点比较。

时间插值保留原所有时间节点，故保留 $t=0,1$ 的两个端点、端点的 $\delta_{\rm hold}$ 和 $\delta_E$。如果同一非空 held 区域在所有真实时刻逐点固定，则在每个区间的凸组合中仍逐点固定。分段线性族在 $C^2$ 拓扑连续；它不必对 $t$ 为 $C^1$，也不需要把这个额外性质列入完成标准。

## 8. 对实际 own fixed 场还须付什么

已准备的 `qr_fixed_complete_time_bounds.py` 只有在同源 prefix/cut/柱、完整 finite tail、deep collar、inner annulus、Cartesian 盘共 11 个组件全部覆盖后才输出 R98 三常数。它没有输出、也没有宣称这里的基础场 $H_2$ 或 $B_2$。

真实付账可以直接沿同一完整系数与角表进行，不需新的 BVP 或 native J：prefix/cut 使用真正物理 $(s,\theta)$ 二阶 jet，$g=ds^2+a(s)^2d\theta^2$ 使 $\gamma\le\max(1,a_{\min}^{-2})$；圆柱使用其同源中心单位材料角；尾部、深领及极盘可使用已经在 R98 完整 atlas 中出现的 Cartesian $(x,y)$ 图。其旋转背景目标为 $I+w^2dr\otimes dr\ge I$，帽盘目标为 $I+Df\otimes Df\ge I$，所以这些 Cartesian 图可以取 $\gamma=1$。不能把延伸到 $R=0$ 的极坐标图说成具有有限逆 metric 上界。

基础场尾部 $H_2$ 必须保留完整高度零模及真实背景高度的导数；它们虽在时间导数中消失，在基础场空间 Hessian 中并未消失。该项与真实完整几何、完整 metric、R98 三常数及 atlas 身份必须属于同一个 final physical-H 场。

目前没有这样的实际 own fixed 输入，因此本条不替当前数值场填写 $H_2$、$n$、reach 或完成比例。对空间层也变化的序列，仅有 $h_n\to0$ 不够；必须用各层真实常数让 $e_{0,n},e_{1,n},b_{2,n}$ 及 $\nu_nB_{2,n}$ 按所需余量趋小。R99 不补证尚欠的空间同 $g$ Cauchy 性或精确解存在性。

## 9. 实际核验记录

两源已实际 `py_compile` 返回 0。独立检查入口实际返回 0，完成 46 项确切有理检查：六组含切向二阶量、非共形第一 jet 和完整新法线的点 jet，分别核两侧曲率 PSD；18 项新总法线下完整坐标加速度消去；零误差严格回原曲率；充分整数层的前驱失败与加密单调；无 metric 余量及无浸入余量不伪称通过；浮点字面输入拒绝默认为精确界。

该代数夹具的充分整数为 1415，**只属于源中显式形式有理输入**，不是任何接受场或新方案的时间层数。实际小 receipt 为 `held10-tail-preparation/linear-time-geometry-20261128/algebra.json`，SHA-256 为 `87c4c03185f6dc65e8efe5c8557429091bac11bbba47b651086ac4fd1e26e0f8`。源、完整命令与各范围旗标见同名小 JSON。

本结果不改变课题的原数值与完成门。全部实际场输入和空间精化责任仍按第8节保留。
