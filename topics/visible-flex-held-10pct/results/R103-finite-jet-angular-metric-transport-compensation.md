# R103：原角向度量传输的有限 jet 补偿与截断差频诊断

**可信度：已证明的条件恒等式。** 理想一致场的固定材料角传输、特征积分和相应度量充分界已经登记于 [R56 §6](../results/R56-c2-jet-range-continuous-metric-certificate.md) 的式 (25)–(27)，同一 Frenet 残差公式亦见 [2026-11-20 full-frenet 说明 §4 式 (9)](../notes/2026-11-20-n4-full-frenet-residual-metric-bound.md)。原径向残差与角补空间残差拆分已经登记于 [2026-11-20 readonly full-residual 入口 §2](../notes/2026-11-20-n4-readonly-full-residual-shell-entry.md)。本文不重新登记这些结论。新增内容是独立返回的有限 jets 所需的 $c,\zeta$ **精确补偿项**，以及第一遗漏向量模与低模点积后落在 scalar bin $3M$ 的差频机制和局部诊断合同。没有据当前最高 bin 推断累计误差的唯一原因，也没有重算原 BVP、旧审计或已通过的参考几何门。

## 1. 原计算角、物理材料角与完整返回字段

在原图中 $\theta=\theta(s,\psi)$ 是物理材料角，$\psi$ 是计算角。设

$$
\rho=\theta_\psi>0,\qquad v=\theta_s/\rho,
\qquad \rho_s=(v\rho)_\psi,\qquad a(s)>0.
\tag{1}
$$

原有限表示的完整返回角向一阶和二阶字段记为

$$
d=g_{p1}+q B_\psi Y,\qquad
\widehat d_\psi=g_{p2}+qB_{\psi\psi}Y.
\tag{2}
$$

这里 $B$ 是全部保留的 Cartesian Fourier 基，$Y(s)$ 是同一实际 physical PPoly 的全部状态，$q$ 是冻结 gauge。$g$ 包括原完整核心 lift，不是只有旋转背景。

原径向字段及一阶角字段的实际径向导数为

$$
\mathcal X_s=g_{s1}+qB Y_s+\mu_s(s)e_z,
\qquad d_s=g_{sp}+qB_\psi Y_s.
\tag{3}
$$

定义两个不能省略的不一致项：

$$
\zeta=\partial_\psi d-\widehat d_\psi
       =\partial_\psi g_{p1}-g_{p2},\qquad
c=d_s-\partial_\psi\mathcal X_s
       =g_{sp}-\partial_\psi g_{s1}.
\tag{4}
$$

在真正一致的光滑场中它们都为零。原有限查询的 position、Ft、Ftt 可以来自不同有限积分表达式，所以不能未经支付把 $c,\zeta$ 设为零。本文只要求 $g_{sp}=\partial_sg_{p1}$，且 (1) 成立。原 `exact_core_lift` 中 H1 固定于该源角网格、径向乘子 h/hp 严格对应，因此这个 s 导数关系保留；核心在角向的积分误差则显式留在 (4)。在有限分片边界可分别采用相应单侧导数。

更具体地，原基背景的 jets 一致，`exact_core_lift` 给 `pos,p1,p2` 分别增加 $hH,hH_1,hH_2$，给 `s1,sp` 分别增加 $h'H,h'H_1$；$H,H_1,H_2$ 固定于同一源角图，$h=a\chi_{\rm radial}$ 是原径向 lift 乘子。因此

$$
c=h'(H_1-\partial_\psi H),\qquad
\zeta=h(\partial_\psi H_1-H_2).
\tag{4a}
$$

$H_1$ 来自独立返回的 `Ft`，这一来源名称并不证明 $H_1=\partial_\psi H$。式 (4a) 正是应用于该有限表达时新增的责任；$\chi_{\rm radial}$ 也不是材料核心的平坦窗。

## 2. 原 Frenet 字段与完整传输式

设 $\ell=|d|>0$、$T=d/\ell$，并由原返回二阶字段定义

$$
\nu=|\widehat d_\psi-(\widehat d_\psi\cdot T)T|>0,
\quad N=\frac{\widehat d_\psi-(\widehat d_\psi\cdot T)T}{\nu},
\quad B_F=T\times N,\quad\kappa=\nu/\ell^2.
$$

在原域门 $1-\alpha^2>0$ 内取

$$
\alpha=-\frac{a'}{a\kappa},\qquad
V_n=\alpha N+\sqrt{1-\alpha^2}\,B_F,
\qquad W=V_n+v d,
\qquad e=\mathcal X_s-W.
\tag{5}
$$

则 $|V_n|=1$，$d\cdot V_n=0$，且

$$
\widehat d_\psi\cdot V_n=\alpha\nu=-\frac{a'}a|d|^2.
$$

记原审计中的归一角向误差为

$$
E_G=\frac{|d|^2}{a^2\rho^2}-1.
\tag{6}
$$

它对应原 `G/a**2 - 1`，而不是计算图下未经除 $\rho^2$ 的 $|d|^2/a^2-1$。完整恒等式为

$$
\boxed{
(\partial_s-v\partial_\psi)E_G
=\frac{2d\cdot\partial_\psi e+2d\cdot c-2\zeta\cdot V_n}
       {a^2\rho^2}.}
\tag{7}
$$

**证明。** 对 $d\cdot V_n=0$ 求实际 $\psi$ 导数，并用 (4)，得到

$$
d\cdot\partial_\psi V_n
=-(\widehat d_\psi+\zeta)\cdot V_n
=\frac{a'}a|d|^2-\zeta\cdot V_n.
$$

再由 $d_s=\partial_\psi(W+e)+c$，令 $h=|d|^2$，得到

$$
(\partial_s-v\partial_\psi)h
=2\left(\frac{a'}a+v_\psi\right)h
 +2d\cdot e_\psi+2d\cdot c-2\zeta\cdot V_n.
$$

而 (1) 直接给

$$
(\partial_s-v\partial_\psi)(a^2\rho^2)
=2\left(\frac{a'}a+v_\psi\right)a^2\rho^2.
$$

对商 $h/(a^2\rho^2)$ 求导即为 (7)。没有舍弃均值、参数、背景、lift 或一个误差交叉项。

由于 $\theta_s+\theta_\psi\psi'=0$ 的特征曲线满足 $\psi'=-v$，(7) 左侧正是沿固定物理材料角的 s 导数。在同一特征上有准确积分式

$$
E_G(s,\psi(s))=E_G(s_0,\psi(s_0))+
\int_{s_0}^s
\frac{2d\cdot e_\psi+2d\cdot c-2\zeta\cdot V_n}{a^2\rho^2}\,du.
\tag{8}
$$

因此完整角向度量误差不是只由当前径向 collocation residual 决定。即使后者很小，原角投影的未保留速度频率仍可能通过 (8) 累积。

## 3. 保留原分辨率和原 mean 的实际误差拆分

令 $f_M(s,Y)$ 是该实际来源使用的**原** physical-s 右端（完整 3M+1 状态、原 solver angular 数和原全部核心）。它不是已经乘了 $ds/dt$ 的计算坐标右端。定义

$$
\begin{aligned}
e_{\rm radial}&=q B(Y_s-f_M),\\
e_{\rm angular}&=g_{s1}+qB f_M+\mu_s e_z-W.
\end{aligned}
\tag{9}
$$

于是 $e=e_{\rm radial}+e_{\rm angular}$ 恒等成立。精确区分原离散投影的输出类型：若 $\mathscr P^{\rm coeff}_{M,N_{\rm solver}}$ 表示原 `project` 采用原角节点数输出的**系数向量**，则

$$
qf_M=\mathscr P^{\rm coeff}_{M,N_{\rm solver}}(W-g_{s1}),
\qquad B(qf_M)\ \text{才是重建的 Cartesian 场。}
\tag{9a}
$$

这里不把有限采样规则等同于连续正交投影。在更密的诊断角网格评价 (9) 时，应保持这个原 $f_M$，不能换成更密角投影后仍声称诊断原求解。

代入 (7)，有四个可单独读谱的完整项：

$$
S_r=\frac{2d\cdot(e_{\rm radial})_\psi}{a^2\rho^2},\quad
S_a=\frac{2d\cdot(e_{\rm angular})_\psi}{a^2\rho^2},\quad
S_c=\frac{2d\cdot c}{a^2\rho^2},\quad
S_\zeta=-\frac{2\zeta\cdot V_n}{a^2\rho^2}.
\tag{10}
$$

原高度均值 $\mu_s(s)e_z$ 的角导数为零，所以它不直接影响 $E_G$ 或式 (10)。这不允许从完整 E/F、位置、尾缝或几何审计删掉均值；这里只是 G 分量的严格不变性。

对实际一格可以同时用原 supplied fields 算 $d_s$ 与原 $a',\rho_s$，用同一高密角网格的 Fourier 微分作 (4)、(10) 的诊断。有限 FFT 的 alias、舍入和未解析角尾仍须单独报告；一次离散恒等式小 residual 不是连续界。若最终要把 (8) 用作严格充分界，可直接付

$$
|E_G(s,\psi(s))|\le |E_G(s_0,\psi(s_0))|+
\int_{s_0}^s\frac{2|d|\,|e_\psi|+2|d|\,|c|+2|\zeta|}{a^2\rho^2}\,du,
\tag{11}
$$

其中分母正下界、全部全角/全径向上界及积分都必须真实支付。本文没有从一个点的 FFT 直接给 (11) 的全域常数。

## 4. 为什么最高 scalar bin=3M 不等于保留方程没有解好

原柱坐标 Fourier 变量的第 j 组有 planar 复频率 $1+3j$、$1-3j$，height 频率 $3j$。第一遗漏组 $j=M+1$ 的 planar 绝对频率为 $3M+2$、$3M+4$，height 绝对频率为 $3M+3$；它们分别与完整 $d$ 中低阶频率 $2,4,3$ 在实点积中产生差频 $3M$。特别地，$M=32$ 的第一遗漏组 $j=33$ 给 $98,100,99$，三者均能通过这样的乘积落到 scalar bin $96$。

因此 (10) 的投影误差项 $S_a$ 可以在 scalar bin $3M$ 显著，即使原全部保留系数的 ODE residual 已经很小。还有 $\rho^{-2}$ 和非多项式完整背景参与乘积，不能只从最大 bin 定义一个精确截断阶。

还须区分固定计算角的 Fourier 系数与固定物理材料角的特征导数。令 $S=S_r+S_a+S_c+S_\zeta$，在固定 $\psi$ 网格按连续 Fourier 定义取系数时，(7) 给

$$
\partial_s\widehat{E_G}_k
=\widehat{v\,\partial_\psi E_G}_k+\widehat S_k.
\tag{12}
$$

因此单一 $s$ 处的四项谱只分解该点的局部材料导数来源。即使 $\widehat{S_a}_{96}$ 在该点占优，也不能据此断言已经累积的 $\widehat{E_G}_{96}$ 全部由它造成；累计归因须支付式 (12) 的 convection 项并作径向积分，或直接采用固定 $\theta$ 的式 (8)。有限 FFT 版本仍另有其 alias 与舍入误差。

针对新 R87 实际 $\lambda=.256/M32$ 的原 G 最高 bin 96，同一真实最坏径向位置、同一源字段的 (10) 分解是有信息的新增局部诊断。它可以区分下一步应处理的径向项、角截断项和 finite-jet 不一致项，但尚不支付上述累计归因。原完整 RHS、域、RMS、physical BC 和 metric 门都不改。

## 5. 真实来源与本次范围

上述字段和投影顺序直接对应实际恢复来源的 `scripts/950f-prefix-adaptive-chart-bvp-v2.py` 中 `Flow.geo/frame/adapt_fun/velocity_s` 和 `audit`（SHA `958a9e2e428f8d64dfc786bed515bad77a208433fa16af7cbbe6f03b1bcc7ebe`），以及公开冻结的 `resume_m3/round_raw_lib/exact_core_lift.py`（SHA `28936553078df9d1a2c6486fab1613c20fd7cfdb9b4134d4c95e1d60fa5623f5`）。本次只读它们，不改变其数学或资源源码。当前 .256 真返回但 metric 未过的结果由 design 的独立实际回执记录；本文不把它改成 accepted，也不复制旧低幅场的连续证书。

本条只新增式 (4)/(4a)/(7) 的 supplied-jet 补偿以及 §4 的差频与局部诊断合同。$c=\zeta=0$ 时的式 (7)/(8) 和式 (9) 的残差拆分分别沿用开头所列 R56 与两条 2026-11-20 已登记结论。本文没有新执行的物理探针；实际单格结果另由它自己的来源与真实执行回执记录，没有新完整 J、native、BVP、M 升阶或全图结论。
