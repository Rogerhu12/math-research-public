# 真 W / b0 / f0：四完整 N/P 的新 C7、同点 CNP–C7 二元呈示与十原普通标签

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯代数证明，没有数学执行。** 本篇继续已刊完整四 N/P 的五源四次 $C_{NP}$，从同一个 $\sigma$ 上的两条完整 N/P 线性组合得到新式 $C_7$。它对几何变量总次至多七，不反演两个新线性头。再把 $C_{NP},C_7$ 一起放入已刊真三个均值的首一 $\lambda^2$ 环境，给出四个新必要标量及全部十条普通原式来源。

这四个标量始终使用同一 $\lambda$；两范数并不被当作两个原式具有同根的充分条件。本文没有执行投影、gcd、因式、秩或整域目标，没有预告任何新标量非零，也不继续旧 096、旧均值 36 类投影或 peer 的 $G_\nu=0$ 冻结尾。

## 1. 原环、同点变量与完整原来源

系数环 $A$ 是当前真 W/b0/f0 的纯权环，只局部化已经发表的纯权单位及实际原分母。可以在特征 $1009$ 的已定义剩余图中使用本篇；恒等式本身也适用于相应特征零原环。本文不把模结论自动提升到特征零。

沿用
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad
m=u-\ell,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad P=P_{02}.
$$
记
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
a_0=(T+\ell)/\ell,\quad \gamma=m/\ell,\quad
\alpha=a_0+\gamma\sigma .
\tag{1}
$$
$\rho^2=\delta$ 的两个标签完整保留，singleton 谱值为
$$
h_B=a_0+(\gamma-\rho)\sigma,\qquad
h_C=a_0+(\gamma+\rho)\sigma .
$$
使用[完整五源四次稿](R150-appendix-unit211-W-b0-f-zero-full-singleton-NP-five-original-sigma-elimination-and-quartic.md)中相同的完整 Gram、N4、P2 和原方向。裸值
$$
\mathscr N(g_B)=N_e+\rho N_o,\qquad
\mathscr P(g_B)=P_e+\rho P_o
$$
不依赖 $\sigma$，共轭值交换 $\rho$ 符号。四条完整原误差为
$$
\begin{aligned}
F_{Ne}&=N_e-2\lambda P(\alpha^2+\delta\sigma^2),&
F_{No}&=N_o+4\lambda P\alpha\sigma,\\
F_{Pe}&=P_e-P(\alpha^3+3\alpha\delta\sigma^2),&
F_{Po}&=P_o+P(3\alpha^2\sigma+\delta\sigma^3).
\end{aligned}
\tag{2}
$$
它们来自两个 singleton 各自完整的 N/P，同时保留同一 $\sigma$。

另保留
$$
A_2=2\lambda^2-2\lambda+1,\quad
B_3=4\lambda^3-6\lambda^2+3\lambda-1,\quad D=\ell A_2-T^2,
$$
$$
E_2=(M\sigma^2-D)/\ell,\qquad
E_{3,c}=(T^3+3TM\sigma^2+2mM\sigma^3)/\ell^2-B_3 .
\tag{3}
$$
三个真均值记为 $E_1,E_{B,e},E_{B,o}$。$E_1$ 必须使用 dual 的
$2\tau(g_0g_1)-2\tau(dg_1)-4d_0d_1+2F_2d_1$；
$f=0$ 不会把它改成普通第 1 行平方。

## 2. 两条同根线性式与新七次 C7

定义
$$
\mathcal R_e=\alpha F_{Ne}-\delta\sigma F_{No}-2\lambda F_{Pe},
\qquad
\mathcal R_o=\alpha F_{No}-\sigma F_{Ne}-2\lambda F_{Po}.
$$
由 (2) 中的谱目标直接相消，
$$
\mathcal R_e=\alpha N_e-\delta\sigma N_o-2\lambda P_e,\qquad
\mathcal R_o=\alpha N_o-\sigma N_e-2\lambda P_o .
\tag{4}
$$
置
$$
A_e=a_0N_e-2\lambda P_e,\quad B_e=\gamma N_e-\delta N_o,\qquad
A_o=a_0N_o-2\lambda P_o,\quad B_o=\gamma N_o-N_e.
$$
于是 $\mathcal R_e=A_e+B_e\sigma$、$\mathcal R_o=A_o+B_o\sigma$。**不反演 $B_e$ 或 $B_o$。**

新的必要式定义为
$$
\boxed{C_7=B_o\mathcal R_e-B_e\mathcal R_o=B_oA_e-B_eA_o.}
\tag{5}
$$
它完全不含 $\sigma$，显示式为
$$
\boxed{
C_7=a_0(\delta N_o^2-N_e^2)
+2\lambda\big[(\gamma N_e-\delta N_o)P_o-(\gamma N_o-N_e)P_e\big].
}
\tag{6}
$$
完整四原身份是
$$
\boxed{
C_7=(B_o\alpha+B_e\sigma)F_{Ne}
+(-\delta B_o\sigma-B_e\alpha)F_{No}
-2\lambda B_oF_{Pe}+2\lambda B_eF_{Po}.
}
\tag{7}
$$
所以即使两个一次头同时为零，(5)–(7) 仍是普通原关系。本文不由 $C_7=0$ 宣称两线性式同根，更不删除原四 N/P。

为把谱分母全部写清，令
$$
\widetilde B_o=mN_o-\ell N_e,\qquad
\widetilde B_e=mN_e-\ell\delta N_o,
$$
$$
D_{Ne}=(T+\ell)\widetilde B_o-MN_o\sigma,\qquad
D_{No}=-(T+\ell)\widetilde B_e+MN_e\sigma,
$$
以及
$$
G_{Ne}=\ell^2F_{Ne},\quad G_{No}=\ell F_{No},\quad
G_{Pe}=\ell^3F_{Pe},\quad G_{Po}=\ell^2F_{Po}.
$$
利用 $\gamma^2-\delta=-M/\ell^2$，(7) 等价于普通式
$$
\boxed{
\ell^4C_7
=D_{Ne}G_{Ne}+\ell D_{No}G_{No}
-2\lambda\widetilde B_oG_{Pe}
+2\lambda\ell\widetilde B_eG_{Po}.
}
\tag{8}
$$
其它真实 Gram 的纯权分母再统一乘回，即得普通多项式环中的完整四分子身份。这里没有取消未付几何头，也不要求 $\mu$ 或 $\sigma$ 非零。

## 3. 与旧加权目标的区别及次数边界

在尚未代入 Gram 的裸四值环中，旧两个加权和具有形式
$$
N_e+\gamma N_o=n,\qquad P_e+\gamma P_o=p,
$$
其中 $n,p$ 是原谱目标除以 $\ell$。代入 (6) 后得到
$$
\begin{aligned}
C_7={}&a_0\big[(\delta-\gamma^2)N_o^2+2n\gamma N_o-n^2\big]\\
&+2\lambda(\gamma^2-\delta)N_oP_o
-4\lambda\gamma pN_o+2\lambda np.
\end{aligned}
\tag{9}
$$
$N_oP_o$ 的系数为 $-2\lambda M/\ell^2$，在当前已付 $\lambda,M,\ell$ 图中是单位。因此 (6) 不是旧两个加权和的普遍推论，也不是把旧 NS/PS 改名。这个判断只说明新增原来源；它**不**证明在进一步代入真实 Gram 后，$C_7$ 或其余式必定非零。

同样，本文不把
$2mD N_o+8\lambda Pm^2D^2/(\ell M)+4\lambda Pa_0K_3$
登记为新目标：它就是旧 $2mN_{\rm low}$。本篇新目标只有完整四原 (5) 与已刊五源 $C_{NP}$ 的同点组合。

在自由 $(\lambda,t)$ 的 f0 真恢复中，完整 Gram 行和 $d,DK$ 对 $(\lambda,t)$ 仿射，四裸值的总次至多三。因 $a_0$ 对 $\lambda$ 一次，
$$
\deg_{(\lambda,t)}C_7\le7,\qquad
\deg_{(\lambda,t)}C_{NP}\le4 .
\tag{10}
$$
两个上界都保全部降头和恒零可能，不表示已算出的次数。

## 4. 两式都保留普通 Pjet 差商

使用正确的固定 T 原图
$$
S=\frac{(1-u)T_0-\lambda P}{Q},\quad V=S+bct,
\qquad
L_P=P(T+\ell)+T_0S+bc\Phi t,
$$
$$
P_{\rm err}=3L_P,\qquad
t_P=-\frac{P(T+\ell)+T_0S}{bc\Phi}.
\tag{11}
$$
$bc\Phi$ 是原已付单位，且 $L_P=bc\Phi(t-t_P)$。这里的常数仍为 $(1-u)T_0$。

对 $F=C_{NP},C_7$，以普通幂差商定义
$$
F(\lambda,t)-F(\lambda,t_P)=(t-t_P)Q_{t,F}.
$$
记
$$
C(\lambda)=C_{NP}(\lambda,t_P),\qquad
Z(\lambda)=C_7(\lambda,t_P).
$$
则
$$
\boxed{C=C_{NP}-\frac{Q_{t,C_{NP}}}{3bc\Phi}P_{\rm err},\qquad
Z=C_7-\frac{Q_{t,C_7}}{3bc\Phi}P_{\rm err}.}
\tag{12}
$$
不除 $t-t_P$。结合 (7)、(8) 和已刊 $C_{NP}$ 五源式，(12) 分别有完整六原、五原来源。$t_P$ 仿射，故
$\deg_\lambda C\le4$、$\deg_\lambda Z\le7$。

为了统一标签，固定十原顺序
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},E_2,E_{3,c},
F_{Ne},F_{No},F_{Pe},F_{Po},P_{\rm err}).
\tag{13}
$$
(12) 给出明确向量 $\tau_C,\tau_Z$ 使
$C=\tau_C\mathbf F$、$Z=\tau_Z\mathbf F$。
这里仍是未删 $\sigma$ 的普通原身份，向量系数可以含 $\sigma$。
通过相应纯权分母乘回，可逐项转成十个原分子身份。

## 5. 只复用必要定义的真均值首一 lambda 二次

使用已刊[原均值单位二次头与首一 S 环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)。
这里只复用它的三条纯权乘子定义，不重做旧均值头检验、十二列、36 类 minor 或任何旧投影。

具体地，在 $(V^2,Vt,t^2)$ 上的真三个均值头矩阵为
$$
B_H=
\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},
$$
其中 $V_2=2u-\ell Q$、$\theta=u-\ell Q$。该头阵直接来自三条完整均值的二次部分；用 $\theta^2-\delta u^2=-QM$ 及 $\delta u\ell-\theta m=M$ 展开行列式，得到 $\det B_H=-Q/\delta^2$。
令
$$
\Gamma=(1,-2bc,(bc)^2)\frac{\operatorname{adj}B_H}{-Q/\delta^2},
\qquad \gamma_i=(Q/P)^2\Gamma_i.
\tag{14}
$$
三个乘子均只依纯权，分母全旧已付。定义
$$
q_\lambda=\sum_{i=1}^3\gamma_i E_i(\lambda,t_P)
          =\lambda^2+a\lambda+b,\qquad
(E_1,E_2^{\rm mean},E_3^{\rm mean})=(E_1,E_{B,e},E_{B,o}).
\tag{15}
$$
本文的 $a,b$ 只是首一二次的两个系数，不是 Gram 权 $1-\ell,b$。

首一性来自已刊 $S^2$ 组合和
$S=(1-u)T_0/Q-(P/Q)\lambda$；其比例 $(Q/P)^2$ 恰好使 $\lambda^2$ 头为 1。$\gamma_i$ 不依 $\lambda,t,\sigma$。

令 $D_i$ 为 $E_i(\lambda,t)-E_i(\lambda,t_P)$ 的普通 $t$ 差商，则普通原标签为
$$
\boxed{
q_\lambda=\sum_{i=1}^3\gamma_iE_i
-\frac{\sum_i\gamma_iD_i}{3bc\Phi}P_{\rm err}
=\tau_q\mathbf F.
}
\tag{16}
$$
这写清从原三均值到同点环境的反向来源，不把代入当成未说明的原恒等式。

## 6. 两个新余式、四列与四个必要权标量

在 $A[\lambda]$ 中作首一普通除法：
$$
C=U_Cq_\lambda+R_C,\quad Z=U_Zq_\lambda+R_Z,\qquad
R_i=A_i+B_i\lambda \quad(i=C,Z).
\tag{17}
$$
$U_C,U_Z$ 总是普通多项式，不倒 $C,Z$ 的首项。明确十原标签为
$$
\tau_i=\tau_{C_i}-U_i\tau_q,\qquad R_i=\tau_i\mathbf F.
$$
乘 $\lambda$ 的第二列还满足
$$
\lambda R_i-B_iq_\lambda=-bB_i+(A_i-aB_i)\lambda,
\qquad
\tau_i^+=\lambda\tau_i-B_i\tau_q.
\tag{18}
$$
因此真正自由二元代数 $A[\lambda]/(q_\lambda)$ 中的新四列为
$$
c_C=\binom{A_C}{B_C},\quad
\mathsf M_\lambda c_C=\binom{-bB_C}{A_C-aB_C},\quad
c_Z=\binom{A_Z}{B_Z},\quad
\mathsf M_\lambda c_Z=\binom{-bB_Z}{A_Z-aB_Z},
\quad
\mathsf M_\lambda=\begin{pmatrix}0&-b\\1&-a\end{pmatrix}.
$$
四个固定的必要标量可以取
$$
\begin{aligned}
N_C&=A_C^2-aA_CB_C+bB_C^2,\\
N_Z&=A_Z^2-aA_ZB_Z+bB_Z^2,\\
X_{CZ}&=A_CB_Z-A_ZB_C,\\
Y_{CZ}&=A_CA_Z-aA_CB_Z+bB_CB_Z.
\end{aligned}
\tag{19}
$$
每一个都有完整的普通原乘子：
$$
\begin{aligned}
N_i&=(A_i-aB_i-B_i\lambda)R_i+B_i^2q_\lambda,\\
X_{CZ}&=B_ZR_C-B_CR_Z,\\
Y_{CZ}&=A_CR_Z-B_Z(\lambda+a)R_C+B_CB_Zq_\lambda.
\end{aligned}
\tag{20}
$$
将 (16)–(18) 代回，得到四个标量各自的十原标签。这里 $\sigma$ 的所有系数必须在最终原返回中完整消掉；不能只核一个余式分量。

其它两个 $2\times2$ minor 分别为
$$
\det(\mathsf M_\lambda c_C,c_Z)=-Y_{CZ}-aX_{CZ},\qquad
\det(\mathsf M_\lambda c_C,\mathsf M_\lambda c_Z)=bX_{CZ}.
\tag{21}
$$
所以 (19) 生成这四列的全部六个 minor；没有除 $b$、$B_C$ 或 $B_Z$。

每个标量都实质使用新增 $C_{NP}$ 或 $C_7$ 的原来源。若某个余式或标量为零，完整零面保留，不能更换未预定的目标来补算旧尾。

## 7. 精确模呈示、必要性和不能省略的原条件

首一普通除法给
$$
(q_\lambda,C,Z)=(q_\lambda,R_C,R_Z).
$$
利用 $\mathsf M_\lambda^2+a\mathsf M_\lambda+bI=0$，原理想在自由二元环境中的像由上述四列完整生成。因此有准确的 $A$ 模同构
$$
A[\lambda]/(q_\lambda,C,Z)
\simeq\operatorname{coker}(c_C,\mathsf M_\lambda c_C,c_Z,\mathsf M_\lambda c_Z).
\tag{22}
$$
这是新增三式子系统的完整呈示，不是整个物理系统的充分性判据。

在固定权剩余域上，子系统非零恰等价于四列秩小于 2，也恰等价于 (19) 四式同时为零。两条 norm 单独为零只分别表示乘法非可逆，不能据此拼成同一个 $\lambda$ 根。对一般底环，minor 理想是此模的第零 Fitting 理想，不将它与原理想或其消元理想直接混同。

三个原均值、原 $E_2,E_{3,c}$、四个完整 N/P，以及原系统已有的 N1、NV、$q_2$ 和其它同点条件，仍全保留。构造 (19) 只给必要权支持，不删去这些原关系，不宣称 $C_{NP},C_7$ 足以恢复全部原式。

## 8. 全 sigma 保留的四维环境与头零范围

若后续要在必要权支持上检查完整原条件，可以把 $\sigma$ 作为原变量保留。先对已定义的 $D(\lambda)$ 作首一除法：
$$
D=D_{\rm red}+d_2q_\lambda,\qquad \deg_\lambda D_{\rm red}\le1.
$$
因 $M$ 是原已付单位，定义
$$
\boxed{
q_\sigma=\sigma^2-D_{\rm red}/M
=\frac{\ell}{M}E_2+\frac{d_2}{M}q_\lambda .
}
\tag{23}
$$
反向也有
$E_2=(M/\ell)q_\sigma-(d_2/\ell)q_\lambda$。
所以 $(q_\lambda,E_2)=(q_\lambda,q_\sigma)$，两向都是同点普通来源。

$A[\lambda,\sigma]/(q_\lambda,q_\sigma)$ 是真正自由四元环境，基为
$1,\lambda,\sigma,\lambda\sigma$。这里只用两层首一关系，保留 $q_\lambda$ 和 $q_\sigma$ 的所有根与幂零。它不是完整原商的自由性声明。

随后若固定某个纯参数不可约域和一条必要的、首一的 $k$ 多项式，必须保其全部根、重数和原分母像。任何 $\lambda$ 或 $\sigma$ 依赖的旧几何单位，可以用普通正幂目标及原来源处理；它的 norm 若出现，不能无证当成新的参数单位。所有未知权分母零面、同时降头、$C=0$、$Z=0$ 和两式共同余头零面都保留。

## 9. 本篇提供的增量

本篇实际证明了新式 (5)–(8)、两式各自的 Pjet 差商 (12)、同一真 $\lambda^2$ 环境的四个标量及十原返回 (16)–(20)，以及保全 $\sigma$ 的四维接口 (23)。这些是纯恒等式和精确模论结论。

没有新的数学运行、试点、投影或常数域计算。特别不恢复旧 q2/R6 投影，不重生旧 36 类作为新目标，不继续 $G_\nu=0$ 的任何未返子式或 same-k 尾。后续源若采用本篇，需在第一次执行前固定目标与预算；实际是否非零、是否获得纯参数覆盖、是否有整域返回，只能依该新源真实输出登记。
