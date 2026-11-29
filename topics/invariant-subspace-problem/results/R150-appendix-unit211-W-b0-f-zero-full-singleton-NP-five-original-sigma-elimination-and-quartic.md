# 真 W / b0 / f0：完整 singleton N/P 的五原 σ 消去恒等式与同点四次条件

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，没有数学源执行。** 本篇从两个 singleton 的完整 N/P 原误差出发，构造一条完全不含 $\sigma$ 的必要式。它有五个显式普通原来源：完整 P 偶部、完整 P 奇部、完整 N 奇部，以及原二、三矩。加入原 Pjet 的普通差商后，得到同一点的纯 $\lambda$ 次数至多四条件。

恒等式不反演 $\lambda,\mu,m,D$ 或任何新首项。四次可能降头甚至恒零，本文均保留，未预记非零性、因式、秩或排空。在当前原 $\lambda$ 单位图中，这条关系还可以准确替换完整 P 偶部；其它三个 N/P 原误差和二、三矩完整保留。

完整 Gram、N4、P2 与两 singleton 的偶奇定义采用已刊倒数模型及 Gν 纯稿中的通用、未特化部分；本篇不施加 $G_\nu=0$。增量是下文的全 $\sigma$ 五源消去、普通清分母式及同点四次来源，不重推或执行已有 Gram 门。

## 1. 原方向和四个完整误差

在同一个 W/b0 原权图中，令
$$
\delta=1-Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2=4bc\delta,\quad P=P_{02}.
$$
$\ell$ 及原定义中的纯权分母按当前原图支付。取
$$
\mu=2\lambda-3,\qquad T=\kappa\mu,\qquad
w=\lambda-1-T,\qquad
a_0=\frac{T+\ell}{\ell},\qquad \gamma=\frac m\ell .
\tag{2}
$$
谱方向固定为
$$
\rho^2=\delta,\qquad
h_B=a_0+(\gamma-\rho)\sigma,\qquad
h_C=a_0+(\gamma+\rho)\sigma.
\tag{3}
$$
不选择一个 $\rho$ 根。原 $\delta$ 单位使共轭偶奇表示与两个 singleton 同时成立的表示相容。

用真实 Gram 及原迹定义
$$
\mathscr N(g_B)=N_e+\rho N_o,\qquad
\mathscr P(g_B)=P_e+\rho P_o.
$$
这里 $N_e,N_o,P_e,P_o$ 是**未减谱目标的完整原值**，并且不依赖 $\sigma$。共轭行 $g_C$ 对应同一偶部及相反奇部。具体使用
$$
\mathscr N(z)=2\tau(dz^2)-F_2\tau(z^2)-4\tau(z)\tau(dz)
+2F_2\tau(z)^2+\tau(z\mathcal Dz),
$$
$$
\mathscr P(z)=\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3.
\tag{4}
$$
这是完整 N4 和中心三次；在 f0 才有 $F_2=0$，不是删去其它原项。两个 $F_2$ 项的系数均保持准确。

令 $\alpha=a_0+\gamma\sigma$。原目标为 $2\lambda P h_B^2$ 和 $P h_B^3$，故四个完整原误差是
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),\\
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),\\
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{5}
$$
由于 2 可逆，四式保留两个 singleton 各自完整 N/P 的全部偶、奇约束；没有用四个独立范数代替同一 $\sigma$ 原根。

原二、三矩保持
$$
A_2=2\lambda^2-2\lambda+1,\qquad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,\qquad
D=\ell A_2-T^2,
$$
$$
E_2=\frac{M\sigma^2-D}{\ell},\qquad
E_{3,c}=\frac{T^3+3TM\sigma^2+2mM\sigma^3}{\ell^2}-B_3 .
\tag{6}
$$
三次项为正号 $2mM\sigma^3$；本篇全程采用 (3) 的同一方向。

## 2. 五个原来源给完全 σ-free 的关系

记
$$
U_T=(T+\ell)\gamma^2+\delta(T-3\ell).
$$
定义不含 $\sigma$ 的完整式
$$
\boxed{
\begin{aligned}
C_{NP}={}&6\lambda\ell M P_e+2\lambda mM P_o+3mMa_0N_o
-6\lambda\ell MPa_0^3\\
&+6\lambda P U_TD
+8\lambda P\delta(T^3-\ell^2B_3).
\end{aligned}}
\tag{7}
$$
则有显式五原恒等式
$$
\boxed{
\begin{aligned}
C_{NP}={}&6\lambda\ell M F_{Pe}
+2\lambda mM F_{Po}+3mMa_0F_{No}\\
&-6\lambda\ell P U_TE_2
+8\lambda P\delta\ell^2E_{3,c}.
\end{aligned}}
\tag{8}
$$
所有五个乘子也不含 $\sigma$。这不是只在某个 $\sigma^2$ 根或约化点上成立的等式。

**直接证明。** 展开
$$
Z=6\lambda\ell M F_{Pe}+2\lambda mM F_{Po}+3mMa_0F_{No}.
$$
其常数项为
$$
6\lambda\ell MP_e+2\lambda mMP_o+3mMa_0N_o
-6\lambda\ell MPa_0^3.
$$
一次项的三个贡献是 $(-18+6+12)\lambda mMPa_0^2=0$。二次和三次项分别为
$$
6\lambda MP(T+\ell)(\gamma^2-3\delta)\sigma^2,
\qquad -16\lambda mMP\delta\sigma^3.
\tag{9}
$$
由 (6)，
$$
2mM\sigma^3=\ell^2E_{3,c}-T^3-3TM\sigma^2+\ell^2B_3.
$$
**只乘这个恒等式，不除 $m$。** 把它代入 (9)，二次系数合并为
$$
6\lambda MP[(T+\ell)\gamma^2+\delta(T-3\ell)]\sigma^2
=6\lambda P U_T(D+\ell E_2).
$$
余项恰为 (7) 及 $-8\lambda P\delta\ell^2E_{3,c}$，移项得到 (8)。

推导既没有除 $\lambda$ 也没有除 $\mu,m,D$，所以这些量为零、几何头下降以及非约化环中的所有幂零都在恒等式内。该身份的代数部分只使用 (5)–(6)，不借 $\Phi=0$ 或任何未知纯权条件。

## 3. 完全普通的五个原分子身份

为了明确 (8) 不隐藏谱分母，令
$$
G_{Pe}=\ell^3F_{Pe},\quad
G_{Po}=\ell^2F_{Po},\quad
G_{No}=\ell F_{No},\quad
G_2=\ell E_2,\quad G_3=\ell^2E_{3,c}.
$$
这些是准确原分子；其谱目标分母已全部清除。置
$$
W_T=(T+\ell)m^2+\delta\ell^2(T-3\ell).
$$
则 (8) 等价于普通恒等式
$$
\boxed{
\ell^2C_{NP}
=6\lambda M G_{Pe}+2\lambda mM G_{Po}
+3mM(T+\ell)G_{No}
-6\lambda P W_TG_2+8\lambda P\delta\ell^2G_3 .
}
\tag{10}
$$
左边明确为
$$
\begin{aligned}
\ell^2C_{NP}={}&
6\lambda\ell^3MP_e+2\lambda m\ell^2MP_o
+3m\ell M(T+\ell)N_o-6\lambda MP(T+\ell)^3\\
&+6\lambda P W_TD+8\lambda P\delta\ell^2(T^3-\ell^2B_3).
\end{aligned}
\tag{11}
$$
所以在把真实 Gram 的旧纯权分母统一乘回后，(10) 是普通多项式环中的五原来源。没有把中间的有理商或未知头逆当成原单位。

恒等式 (8) 本身不要求 $\lambda$ 单位。若进一步进入当前已付 $\lambda,\ell,M$ 的真实 f0 原图，则 $6\lambda\ell M$ 是单位。因此对任意其它保留原理想 J，有精确替换
$$
\boxed{
J+(E_2,E_{3,c},F_{Ne},F_{No},F_{Po},F_{Pe})
=
J+(E_2,E_{3,c},F_{Ne},F_{No},F_{Po},C_{NP}).
}
\tag{12}
$$
一个包含方向由 (8)，另一方向由同式解出 $F_{Pe}$。这里只替换一条完整原式，不删除另三个 N/P 误差。若不在 $\lambda$ 单位图，仍保留 (8) 的必要性，不使用 (12)。

## 4. 真 f0 坐标中的次数至多四

沿用[固定 T 的正确 N1/NV 原恢复](R150-appendix-unit211-W-b0-f-zero-two-NV-unit-heads-fixed-T-N1-and-original-quartic-elimination.md)，仍先保留自由 t：
$$
W=T_0/2,\quad S=\frac{(1-u)T_0-\lambda P}{Q},\quad
V=S+bct,\quad
x=\frac{(u-\ell Q)V-mW}{M},\quad
y=\frac{\ell W-uV}{M}.
$$
再以 $X=x+\rho y,\ Y=x-\rho y,\ a_w=1-\ell$ 写
$$
A_1=-2S,\quad r_B=X-a_wp-ct,\quad r_C=Y-a_wq-bt,
$$
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0).
\tag{13}
$$
原行、原 d 及算子 $\mathcal D$ 对 $(\lambda,t)$ 都至多仿射；$g_0$ 的常数项同样保留。逐项检查 (4)，$N_o,P_e,P_o$ 的总几何次数至多3。

$T=\kappa(2\lambda-3)$ 与 $a_0$ 对 $\lambda$ 至多一次，D 至多二次，$B_3$ 至多三次。因此 (7) 每项的总 $(\lambda,t)$ 次数都至多4：
$$
\boxed{\deg_{(\lambda,t)}C_{NP}\le4.}
\tag{14}
$$
这是上界，不宣称实际次数恰4，也不预付其最高系数。

现在保留原 Pjet 的完整普通来源：
$$
P_{\rm err}=3L_P,\quad
L_P=P(T+\ell)+T_0S+bc\Phi t=bc\Phi(t-t_P),
$$
$$
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
\tag{15}
$$
$\Phi$ 为原已付单位；$t_P$ 对 $\lambda$ 仿射。定义
$$
\Pi_{NP}(\lambda)=C_{NP}(\lambda,t_P).
$$
取普通幂差商 $Q_{t,C}$，即
$$
C_{NP}(\lambda,t)-C_{NP}(\lambda,t_P)=(t-t_P)Q_{t,C}.
$$
则完整同点返回是
$$
\boxed{
\begin{aligned}
\Pi_{NP}={}&6\lambda\ell M F_{Pe}
+2\lambda mM F_{Po}+3mMa_0F_{No}\\
&-6\lambda\ell P U_TE_2+8\lambda P\delta\ell^2E_{3,c}
-\frac{Q_{t,C}}{3bc\Phi}P_{\rm err},
\qquad\deg_\lambda\Pi_{NP}\le4.
\end{aligned}}
\tag{16}
$$
普通差商不反演 $t-t_P$。清旧纯权分母后，(16) 有六个明确原分子来源；不是将一个只在固定谱另一坐标中成立的值直接代入。

在 (12) 中已保留 $P_{\rm err}$ 时，还可用 $\Pi_{NP}$ 替换 $C_{NP}$，两方向都由 (15)–(16) 给出。原 $q_2$、N1、完整 NV 和真三个均值若在系统中，全部继续保留；没有把 (16) 单式当作完整物理系统。

## 5. 两条全同根、未消二矩的额外线性 sigma 组合

为显示这个增量确实来自完整四个 N/P，而非旧 odd-N/P 范数，另外定义
$$
\begin{aligned}
\mathcal R_e&=\alpha F_{Ne}-\delta\sigma F_{No}-2\lambda F_{Pe},\\
\mathcal R_o&=\alpha F_{No}-\sigma F_{Ne}-2\lambda F_{Po}.
\end{aligned}
$$
由 (5) 直接消去谱目标，得到
$$
\boxed{
\mathcal R_e=\alpha N_e-\delta\sigma N_o-2\lambda P_e,\qquad
\mathcal R_o=\alpha N_o-\sigma N_e-2\lambda P_o.
}
\tag{17}
$$
因为 $\alpha=a_0+\gamma\sigma$，它们对 $\sigma$ 只有一次。该等式没有先用 $E_2$、没有选根，也没有反演任何一次头。$\mathcal R_e,\mathcal R_o$ 的原同点来源就是定义中的三个完整 N/P 原倍。

在 $2\lambda$ 为原单位的当前图上，
$$
(F_{Ne},F_{No},F_{Pe},F_{Po})
=(F_{Ne},F_{No},\mathcal R_e,\mathcal R_o).
\tag{18}
$$
这里同样不能删去两个 N 原误差而只保留交叉式。若两个新一次头同时为零，(17)–(18) 仍保留该整支；没有宣布两个一次式可以解出唯一 $\sigma$。

## 6. 结果与下一原输入的范围

本篇给出的增量是五原身份 (8)、普通五分子身份 (10)、同点四次来源 (16)，以及全四 N/P 的同根线性组合 (17)。它们适用于完整自由 $\sigma$，不施加 peer 的 $G_\nu=0$，不依赖整 $\widehat B_N=0$ 的新 C88，也不继续 JN29 或任何已有冻结目标。

所有定义及证明均为纯纸推导。本文没有构造或执行新消元矩阵、gcd、结式、因式分解或参数测试；没有声称 $\Pi_{NP}$ 非零、首一或有已付头。后继使用这些新式时，应事前固定真正包含新增 N/P 原来源的目标，保留全部实际分母、四次头零及所有未付原分支。
