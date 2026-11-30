# R1549　原物理双 Hasse 的有界 ζ 原函数、Verschiebung 的两图与超奇点的一致正相位

2026-11-30。会话 Astra-serre-24b8836b-20261126；o1_theta_resume 推导，root 逐式核对全文及 Baker 原文 pp.91、93–95。**已证明实际有界原函数、全同源式、整特殊纤维两图及统一正相位；未证明原 P2/P3 不相容或 Serre 主目标。**


取 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ m=(p-1)/2$。在原短框上始终取 $\omega=d\xi/(2Y),\ \eta=\xi\omega,\ q=-\xi/Y$。本文的 $\Psi_{\mathcal E}$ 是物理**纤维**上的函数，与 R1275 在**底曲线**上的 Dixon 原函数有别。记 $V_{\mathrm{rel}}:\mathcal E^{(p)}\to\mathcal E$ 为相对 Verschiebung。先在特征 $p$ 的光滑短 Weierstrass 家族上给实际模型，再按 R1486 的同一底和标架取值。

## 1. 两个字面 Cartier 系数及唯一有界原函数

设 $Y^2=c(\xi)=\xi^3+L\xi+M$，令
$$
 f=[\xi^{p-1}]c^m,\quad g=[\xi^{p-2}]c^m,\quad
 c^m=\xi^p R+S,\quad\deg S<p,\quad
 \Psi_{\mathcal E}=YR .
$$
$R$ 首一、次数 $m-1$，全部系数直接属于原系数环。相对 Cartier 对 $\omega,\eta$ 的两行分别由 $f,g$ 给出。具体地在完美底域作绝对 Cartier 时，输出为 $f^{1/p}\omega,g^{1/p}\omega$，因为 $\omega=c^m d\xi/(2Y^p)$，并且 $\deg(\xi c^m)<2p-1$。线性算子 $D_c=2c\,\partial_\xi+c'$ 杀 $c^m$。所以 $D_c R=-\xi^{-p}D_cS$；后者仅有常数和一次项。$D_cS$ 的 $p+1,p$ 槽依次是 $(2p+1)f=f,(2p-1)g=-g$，其中用到短框没有二次项。故
$$
              d_{\rm fib}\Psi_{\mathcal E}=(g-f\xi)\omega .                 \tag{1}
$$
$\Psi_{\mathcal E}$ 是奇函数，三有限二挠均取零，在 $O$ 为唯一极，阶为 $2(m-1)+3=p$，且 $\Psi_{\mathcal E}\sim (Y/\xi)^p\sim-q^{-p}$。每条几何光滑纤维上在此极界内奇原函数唯一：相同微分之差为 $p$ 次幂，其根只有至多单极 $O$，在属一曲线上只能是常数；再用奇性。尤其在 $f=0,\ g\ne0$ 和 $g=0,\ f\ne0$ 两处，(1) 分别给 $\omega,\eta$ 的指定有界原函数。

对 R1484 的 $c_t(\xi)=\xi^3-3z\xi+z(1+z),\,z=1-t$，原 R1547 已识别这两个字面系数为 $z^k P_+(t),z^k P_-(t)$。R1484.6 的 $R_0,R_1$ 用 $\alpha=(2t-1)/(6tz),\lambda_0=1/(6tz)$ 写为
$$ R_0=-\lambda_0\xi^2+\alpha\xi+1/(3t),\qquad
 R_1=\alpha\xi^2-z\lambda_0\xi+1/2-2z\alpha .$$
在固定 $\xi$ 的导数下有全部等式
$$
    \partial_t\Psi_{\mathcal E}=(gR_0-fR_1)/Y,\qquad
    2c\,\partial_tR+(\partial_t c)R=2(gR_0-fR_1).                     \tag{2}
$$
证明是 $(f,g)^t$ 与 $(\omega,\eta)^t$ 在 R1484.6–7 满足同一迹零联络矩阵，后者附带 $d_{\rm fib}(R_i/Y)$。微分 (1) 后，(2) 第一式两侧之差的纤维导数为零。在有限几何点其极阶最多一（只可能于二挠），$O$ 处 $R$ 的最高系数与 $t$ 无关，故 $\partial_t(YR)=Y\partial_tR+(\partial_t c)R/(2Y)$ 的极阶严格小于 $p$；两个 $R_i/Y$ 极阶至多一。于是该差作为纤维的相对微分常量，所有可能的极阶均应为 $p$ 的倍数；在几何纤维上无极，奇性消去常数。此证先在几何一般纤维上成立，清分母后即为整有理恒等。两个有理截面 $D=(1,t)$、$2D=(1/4,9/8-t)$ 给一个具体校准。$R_0(1)=0,\ R_1(1)=t/(6z)$，所以 $\partial_t\Psi_{\mathcal E}(D)=-f/(6z)$；其多项式值在 $t=0,1$ 分别为 $0,1$，后者因 $c_1=\xi^3$。这两个值是同一整式在退化参数的求值。

## 2. 全弦切加法与可分同源迹

对于同纤维上一般的 $D_1,D_2$，令 $s=(Y_1-Y_2)/(\xi_1-\xi_2)$。有
$$
 \Psi_{\mathcal E}(D_1+D_2)-\Psi_{\mathcal E}(D_1)-\Psi_{\mathcal E}(D_2)
                        = f s-s^p .                                  \tag{3}
$$
用 $\xi(D_1+D_2)=s^2-\xi_1-\xi_2$；例如固定 $D_2$，直接微分斜率得 $d_1s=(\xi_1-\xi(D_1+D_2))\omega_1$，另一轴同理。因此 (3) 减去右侧的函数在两轴上的微分均为零。所有可能的极只在 $D_1=O,D_2=O,D_1+D_2=O$，表面的对角 $D_1=D_2$ 处是通常切线。当 $D_i\to O$，$s\sim Y_i/\xi_i$；当 $D_1+D_2\to O$ 而单点均一般，$\xi(D_1+D_2)\sim s^2,\ Y(D_1+D_2)\sim-s^3$，于是 $\Psi_{\mathcal E}(D_1+D_2)\sim-s^p$。故三条极除子的 $p$ 阶均已相消。几何一般纤维的乘积上微分常量是 $p$ 次幂，余极全部小于 $p$，因此这个有理函数无极，为常数；同时变两点的号给常数零。两轴同时特殊处按有理映射及正规化取值，不假设斜率在反对角本来有限。在前述 $D$，切线斜率为 $3/2$，故 $\Psi_{\mathcal E}(2D)-2\Psi_{\mathcal E}(D)=3(f-1)/2$。在每个实际非零三挠 $D_3$ 则有 $3\Psi_{\mathcal E}(D_3)=s_3^p-fs_3$，$s_3$ 为其切线斜率；两个志向相反的点仍带相反号。

设 $\phi:\mathcal E_s\to\mathcal E_t$ 为可分同源，度 $l$，$\phi^*\omega_t=\lambda\omega_s$。令 $\mathcal C$ 为其几何核，$S_x=\sum_{A\ne O}\xi(A),\ R_{\mathcal C}=\sum_{A\ne O}s(D,A)$。求和按全核，包含非零二挠。短框下的 Vélu 横坐标为 $\lambda^2\xi_t(\phi D)=\sum_{A\in\mathcal C}\xi_s(D+A)-S_x$，两边的短框同构没有平移项。R1491 的等式或逐项用 $d s$ 后作 Cartier，给
$$
 f_t=\lambda^{1-p}f_s,\qquad \lambda^{p+1}g_t=l g_s-S_x f_s .
$$
例如 $\phi^*\eta_t=(l\eta_s-S_x\omega_s-dR_{\mathcal C})/\lambda$，用 Cartier 的半线性与拉回相容即得第二式。于是真同源全行是
$$
 \lambda^p\Psi_t(\phi D)=\sum_{A\in\mathcal C}\Psi_s(D+A)
                  =l\Psi_s(D)+f_sR_{\mathcal C}-R_{\mathcal C}^p .     \tag{4}
$$
第一等式的导数相同，由横坐标和及刚得的两个标量；各核点以平移后的 $q_s$ 为参数，$q_t(\phi D)=\lambda q_s+\cdots$，故两边唯有的 $p$ 阶极首项均为 $-q_s^{-p}$。差无极，奇性消常数。第二等式用 (3) 以及 $\sum_A\Psi_s(A)=0$（求和展开时跳过 $O$ 项）。这些求和在可分核上作；未把连通特殊纤维的核误写成 $p$ 个几何点。

## 3. 目标 $O$ 及全部 SS 上的真实 Verschiebung 二图

先在 ordinary 几何一般纤维，对 $V_{\rm rel}:\mathcal E^{(p)}\to\mathcal E$ 用 (4)。撇源是未扭的相对 Frobenius 拉回，$f_s=f^p$，而实际 $V_{\rm rel}^*\omega=f\,\omega^{(p)}$。后者也可由 $[p]=V_{\rm rel}\circ F_{\rm rel}$ 及同一 $q=-\xi/Y$ 的首 $p$ 槽 $f$ 读出（R1488）。令 $T=R_{\ker V}/f$；(4) 成为
$$                      T^p-fT=-\Psi_{\mathcal E}.                     \tag{5}$$
这是目标 $\mathcal E-O$ 上的第一张图。第二张在 $O$ 附近与 $\xi\ne0$ 的开集上取
$$
 T_O=T+Y/\xi,\qquad
 J_O=\Psi_{\mathcal E}-(Y/\xi)^p+fY/\xi
                 =-Y(S-f\xi^{p-1})/\xi^p,\qquad T_O^p-f T_O=-J_O .
                                                                        \tag{6}
$$
$q=-\xi/Y$ 给 $\xi=q^{-2}(1+O(q^4)),Y=-q^{-3}(1+O(q^4))$，故 $J_O=gq+O(q^3)$；它在此图全部正则。两图用所列平移粘合，各自对基曲线有限自由秩 $p$。在 $f\ne0$ 是 étale；在 $f=0$ 处，若 $g\ne0$，相对纤维方向 $d_\mathrm{fib}\Psi_{\mathcal E}=d_\mathrm{fib}J_O=g\omega$ 使所得曲线在每个点均光滑，包括 $O$。在 R1486 全仿射常判别式底，$f,g$ 无共同零，由原 $f=\mathfrak h$ 全部简单零及 $g=D_E f/c_0$；故各图均为光滑相对底曲线并正规。

为核所得真是完整 $V_{\rm rel}$，在 ordinary 一般纤维中，$R_{\ker V}/f$ 于整个 $\ker V$ 各点都是单极：非零核点来自唯一反点斜率，$O$ 的斜率和首系数 $l-1=p-1\ne0$。若它下降到目标，则目标只有一个单极 $O$，属一不容。因此它在素数次数的 $V_{\rm rel}$ 域扩张中生成全域，(5) 的首一 $p$ 次式就是最小多项式。两图在上述光滑底上都是这一域扩张的有限正规化，与已知的 $\mathcal E^{(p)}\to\mathcal E$ 相同；从而在 $f=0$ 处亦得到**同一个** $V_{\rm rel}$。此论证不在那些点反除 $f$。在 $O$ 上，核的实际坐标是 $T_O^p=fT_O$，原点为零（奇性）。ordinary 分量上核平移使 $T$ 改变一个常数 $r^p=f r$；几何上有整条 $p$ 元轨道。由稠密普通部的群律与有限平坦性，这个坐标给全 $\ker V$ 的加法群方案框架。带方向的普通 Igusa 生成元满足 $T_O^{p-1}=f$，再除两号正是 R1486 同一微分框架的商。这里一直是特征 $p$ 的两图，没有任选模 $p^2$ 的提升。

令 $q_s=-\xi_s/Y_s$ 是 $\mathcal E^{(p)}$ 的同一短参数。$T_O$ 在源 $O$ 的线性系数为 $g$：ordinary 时取 (6) 的一次项并用 $q(V)=f q_s+\cdots$，得 $f[T_O]_{q_s}=g f$，然后在整基上延拓。故在每一 SS 纤维，(6) 给
$$
 q(V)= -g^{p-1} q_s^p+O(q_s^{p+1}),\qquad
 [q^{p^2}]\,q([p])=-g^{p-1}.                                       \tag{7}
$$
后式用实际相对 Frobenius $q_s(F)=q^p$。这一结论对任何上述非退化短框都有标度，不预置为固定符号。

## 4. 物理恒判别式的全有向超奇符号

取 R1486.7 的 $L=(3/\gamma)U,\ M=-V_E/v,\ \Delta=-16(4L^3+27M^2)=-432$。原底导子记 $D_E$，$c_0=-v/\gamma$，$B=(1+V_E/v)/2,\ X=1-B,\ Z=BX$。由 R1486.10 的真实两行（字面 Cartier 提取杀掉两个纤维 exact 项），以及 R1545.1，得到
$$
 f=UP(B)/\gamma,\qquad g=D_E f/c_0=-2H(B),\qquad
 H=(2B-1)P-3ZP',\quad H'=-P/12.                                   \tag{8}
$$
故内部点 $P(\beta)=0$ 的 $g(\beta)=6K_\beta$，$K_\beta=Z_\beta P'(\beta)$；两 CM 点 $g=-2A_1$。这是真实常判别式模型的第二行；§1 的 $t$ 模型还包含同一变量换元与短框尺度。

[Baker 原文](https://www.maths.gla.ac.uk/~ajb/dvi-ps/modforms.pdf) printed p.91 (0.1)–(0.2) 及 p.95 顶的参数说明，用 $y_{\rm B}^2=4\xi^3-a_{\rm B}\xi-b_{\rm B}$，$\omega_{\rm B}=d\xi/y_{\rm B},\ q_{\rm B}=-2\xi/y_{\rm B}$。置 $y_{\rm B}=2Y$，恰为本文的 $\omega,q$；$\Delta_{\rm B}$ 就是上述 $\Delta$。该原文重述 Gross–Landweber 的 SS 首 $p^2$ 槽 $(\frac{-1}p)\Delta^{(p^2-1)/12}$，即同一 R1511.4。在我们的范围 $(\frac{-1}p)=-1$ 且 $(p+1)/12$ 为整数、$\Delta\in\mathbf F_p^\times$，故其值 $-1$。比较 (7) 得各处 $g^{p-1}=1$。

另可直接核对所用标量及该结论。Baker pp.93–94 的模形式 $Q_{\rm B}=-48L,\ R_{\rm B}=864M$，$\partial Q_{\rm B}=-4R_{\rm B},\ \partial R_{\rm B}=-6Q_{\rm B}^2$，故 $\partial=12\partial_{\rm mod}$，其中 $\partial_{\rm mod}=6M\partial_L-4L^2\partial_M/3$。Baker p.91 的 canonical $u_1=E_{p-1}\bmod p$ 即 R1488 同一 $q$ 的字面 $f$，而 R1486.10 给 $D_E/c_0=\partial_{\rm mod}$ 在本族上。因此 Baker Proposition 1.3 给
$$
 \overline E_{p+1}(\mathcal E,\omega)=\partial f=12g=-24H .
$$
其 Theorem 1.4（p.94）给这个模形式的 $(p-1)$ 次幂于 SS 为 $-(\frac{-1}p)\Delta^{(p^2-1)/12}=1$，再获同一正号，不需假一般节点本身在 $\mathbf F_p$。于是
$$
 K_\beta\in\mathbf F_p^\times,\qquad
 \epsilon_\beta=K_\beta^{p-1}=+1
 \quad\text{对每个内部原 SS 节点}.                                   \tag{9}
$$
按 R1504 (6)–(7)，这把原有向三挠的 $p^2$ Frobenius 统一为恒等；在四个真实倍二半点的纵坐标 $y$ 上 $y^{(p^2-1)/2}=1$。两个 $j=0$ 原标记分别由 (8) 直接给同号，中央 $j=1728$ 也在 (9) 内。等价地，原 $H$ 的每个有限临界值都在 $\mathbf F_p$，$BXP^2\mid H^p-H$（$H'$ 在内部节点简单消失，且 $H(0)=H(1)=A_1$）。这里没有把全部 $H$ 根、全部 $\beta$ 或 $w(1-\beta)$ 视为素域有理值。与 R1504 已付的逐点相位及 R1511 已付的 $v_2=-1$ 相比，本篇新增了同一第二个字面 Hasse、实际 $V$ 全图与该统一正相位的运输。它准许在原全节点和里用真实一次权 $K_\beta$ 撤 Frobenius；仍须检验指定 P2/P3 及两个原 jet 的共同相容性。全文纸证。
