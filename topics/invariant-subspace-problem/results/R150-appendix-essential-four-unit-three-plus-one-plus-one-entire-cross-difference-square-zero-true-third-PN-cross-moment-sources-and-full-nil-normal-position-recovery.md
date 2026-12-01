# R150：311 交差平方零层的真实 P3／N3 联立、第三法向二次与完整原误差

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯手推导；数学程序、import、AST、pilot、矩阵执行和新 FIRST 均为 0。

## 1. 原范围与新结论

只在原 essential-four、rank H5、3A+B+C 图的
$$
J=I+(\mathcal D),\qquad
\mathcal D=\kappa\delta^2,\qquad
\delta=r-\frac vu w
\tag{1}
$$
上工作，保持原非约化厚度。
I 仍含完整十六 P、十一 N、五 mean、真实固定 K、全部位置与尺度定义。

直接使用 4249 的最终正文
8bab52aa353788764ecad3a6fbb4451ecb689af5：
真实四框、全部 odd 一次误差、五 conic、实际三阶 germ 和原 P/N 运输。
其原 m、p 付款来自 4224；
整个 J 上的 ell 付款来自 4243，
fc7dc8a0d781063430e1769645f368a0bfd91000。
原 kappa、b、c、u、v、Delta=u-v 及物理尺度、支撑差的付款不变。
本文不将 p=0 的 4247 五 Gram/Phi 结论迁入本图。

定点去重：4197 的
R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-zero-first-mean-square-zero-odd-trace-true-third-sources-six-column-Gram-and-pure-position-cover.md，
canonical 7128371e5f4266d6f7e36e9ed848e8644514c1ce，
已经在原 mraw=0、nu_raw²=0 且先付 4192 的 kB 的条件面，
使用同一固定 K 的第三法向及纯 A 必要式，给出该面纯 A 度界 62、平方基界 124。
本文不把 canonical 法向或固定 K 的位置多项式本身称为首次结论，
也不把本篇保守的 68 次结构上界称为对该旧界的改进。
新的 ordinary 来源仅为整个 Dcal0 上的 P3/N3 到 Xi V 倍数、
全部 delta 一次校正及其条件 Phi/五 Gram 恢复。
4197 内部条件付款不迁入本篇。

记
$$
\begin{gathered}
S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3,\quad
m=\kappa p+bu+cv,\quad z=\kappa p,\\
V=m^2-S_2/2,\quad
P_0=m^3-\frac32mS_2+\frac12S_3,\\
\Xi=(m+z)(F-z/2)-m(bB+cC)-aV+\frac12bc(u+v)\ell .
\end{gathered}
\tag{2}
$$
本篇始终不预付 V 或 Xi。

新增的整图必要式来自实际 P3 和实际 N3 的同时使用。
它们给一个固定 K 的二次多项式 qA，使
Xi V qA(x)、Xi V qA(y) 属于 I+(delta)，并给出全部原乘子。
进而有一个明确有限公式定义的非零纯 A 多项式 H3，使
$$
(\Xi V\mathscr H_3(A))^2\in J.
\tag{3}
$$
这不是将 Xi 或 V 宣为单位，也不是说 J 为空。

另在条件开部 (Xi V)unit，两个 simple 位置经完整一次 nil 校正后的二次方程、
原 Phi 和五阶 Gram 都由同一 P3/N3 普通来源恢复。
该条件开部的结论不迁回 Xi=0 或 V=0 整厚面。

## 2. 同一固定 K 与 canonical 三阶正交投影

原有限 A 图及曲率单位已经由 4249 的实际 p 付款得到。
在同一 Sym5 平移帧，记
$$
\begin{aligned}
k&=K_A(E_0,E_2)=A^2(A-2)(A+6),\\
q_K&=K_A(E_1,E_2)=-2A^3-6A^2+12A,\\
s_K&=K_A(E_2,E_2)=54-24A-12A^2,\\
r_K&=K_A(E_1,E_3)=6A^2+12A-32,\\
t_K&=K_A(E_2,E_3)=-4-4A,\qquad
K_A(E_3,E_3)=-8 .
\end{aligned}
\tag{4}
$$
这里 qK 不是物理 Gram 坐标 q。
同一固定矩阵还给
$$
K_{03}=-q_K,\quad K_{04}=5,\quad K_{05}=-A-1,
\quad K_{14}=5(A+1),\quad K_{15}=-1,
\quad K_{24}=5,\quad K_{25}=K_{34}=K_{35}=0 .
$$
这些式子只来自原 K 的实际平移。

前三标准列的 Gram 和旧逆为
$$
H_3=
\begin{pmatrix}0&0&k\\0&-2k&q_K\\k&q_K&s_K\end{pmatrix},
\qquad
H_3^{-1}=
\begin{pmatrix}
-s_K/k^2-q_K^2/(2k^3)&q_K/(2k^2)&1/k\\
q_K/(2k^2)&-1/(2k)&0\\
1/k&0&0
\end{pmatrix}.
\tag{5}
$$
只反已付 k。令
$$
\begin{aligned}
a_2&=-q_K/k,\\
a_1&=-\frac{q_K^2+kr_K}{2k^2},\\
a_0&=\frac{q_Ks_K}{k^2}
+\frac{q_K^3}{2k^3}
+\frac{q_Kr_K}{2k^2}
+\frac{t_K}{k},
\end{aligned}
$$
$$
\boxed{N_A=E_3-a_0E_0-a_1E_1-a_2E_2.}
\tag{6}
$$
这是 E3 沿真实前三标准列的正交投影余项：
$$
K_A(N_A,E_j)=0\quad(j=0,1,2).
\tag{7}
$$
其 E3 坐标为 1，所以没有把 N_A 自身的范数预付为单位。

令
$$
\boxed{q_A(X)=K_A(N_A,v_{\rm hom}(X,1))
=q_2X^2+q_1X+q_0.}
\tag{8}
$$
由(7)，实际 degree 至多 2，允许二次头、一次头或常数项消失。
准确系数是
$$
\begin{aligned}
q_2&=-8+q_Ka_0-r_Ka_1-t_Ka_2,\\
q_1&=-5a_0-5(A+1)a_1-5a_2,\\
q_0&=(A+1)a_0+a_1.
\end{aligned}
\tag{9}
$$
又因 E3=N_A+span(E0,E1,E2)，
$$
\boxed{K_A(N_A,N_A)=q_2.}
\tag{10}
$$

记 J_A=K_A inverse。原 K 的整个逆给字面内容见证
$$
\boxed{(J_A)_{33}q_2+(J_A)_{34}q_1+(J_A)_{35}q_0=1.}
\tag{11}
$$
理由是 K_A N_A 的前三坐标为零、后三坐标为 (q2,q1,q0)，
而 N_A 的第3坐标为1。
(11)只支付整个三系数理想，不支付任何单头。

## 3. 实际三阶 germ 的完整分解

保持 4249 的同一五列和原尺度
$$
U^{\mathsf T}K_AU=G\,G_{\rm pr},\qquad
\widehat Q(X)=U^{\mathsf T}K_AX/G.
$$
实际局部 lift 写作
$$
\Omega(t)=\gamma\rho(t)v(\psi(t)),\quad
\rho(0)=1,\quad \psi(0)=0,\quad\psi'(0)=\lambda.
$$
这里 rho 可非恒定；没有将该 germ 假称为五次。
设
$$
\rho=1+\rho_1t+\rho_2t^2+\rho_3t^3+\cdots,\qquad
\psi=\lambda t+\psi_2t^2+\psi_3t^3+\cdots .
$$
则实际前三列和第三列为
$$
\begin{aligned}
U_0&=\gamma E_0,\\
U_1&=\gamma\lambda(E_1+\beta E_0),\\
U_2&=\gamma\lambda^2(E_2+\alpha E_1+d_gE_0),\\
U_3&=\gamma\lambda^3(E_3+A_3E_2+B_3E_1+C_3E_0),
\end{aligned}
\tag{12}
$$
其中
$$
\begin{gathered}
\beta=\rho_1/\lambda,\qquad
\alpha=\psi_2/\lambda^2+\rho_1/\lambda,\qquad
d_g=\rho_2/\lambda^2,\\
A_3=2\alpha-\beta,\quad
B_3=\psi_3/\lambda^3+\rho_1\psi_2/\lambda^3+\rho_2/\lambda^2,\quad
C_3=\rho_3/\lambda^3 .
\end{gathered}
$$
所有系数都是原实际 germ 的值。

实际 p、q 精确满足
$$
p=\frac{\gamma^2\lambda^2k}{G},\qquad
q=\frac{\gamma^2\lambda^3}{G}(q_K-A_3k).
\tag{13}
$$
定义
$$
\begin{aligned}
c_1&=\lambda^2\{B_3+a_1-\alpha(A_3+a_2)\},\\
c_0&=\lambda^3\{C_3+a_0-d_g(A_3+a_2)
-\beta[B_3+a_1-\alpha(A_3+a_2)]\}.
\end{aligned}
$$
由(6)(12)(13)得到完整字面式
$$
\boxed{
U_3=\gamma\lambda^3N_A-\frac qpU_2+c_1U_1+c_0U_0.}
\tag{14}
$$
其中 U2 的系数 -q/p 不能在未取商环先删掉。

令
$$
Z_A=\widehat Q(N_A),\qquad T_j=\widehat Q(U_j).
$$
(7)给出它的实际五坐标
$$
\boxed{Z_A=(0+0\epsilon+0\epsilon^2;\eta_B;\eta_C),\qquad
\eta_i=K_A(U_i,N_A)/G.}
\tag{15}
$$
因此
$$
T_3=\gamma\lambda^3Z_A-(q/p)T_2+c_1T_1+c_0T_0
\tag{16}
$$
同样是字面的原五列身份。

## 4. 原 P3 行：完整 Taylor 误差

沿 4249 保原 P、N 和未除二 BN。
记
$$
H_{11}=\frac12D^2P(T_0)[T_1,T_1],\quad
E_{P3}=D^2P(T_0)[T_1,T_2]+P(T_1).
$$
完整系数为
$$
P_1=DP(T_0)T_1,\quad
P_2=DP(T_0)T_2+H_{11},\quad
P_3=DP(T_0)T_3+E_{P3}.
\tag{17}
$$
定义下列具有原标签的实际线性余行：
$$
\boxed{
R_P=\frac{2}{3\gamma\lambda^3}
\left[P_3-E_{P3}+\frac qp(P_2-H_{11})
-c_1P_1-3c_0P_0\right].}
\tag{18}
$$
由(15)(16)及完整中央三次梯度，
$$
\boxed{R_P=bU\,\eta_B+cW\,\eta_C,}
\qquad
U=u^2-2mu+2V,\quad W=v^2-2mv+2V .
\tag{19}
$$
本节 W 只是这一显示二次系数；首 jet 位置行另写 Wjet。

为明确 R_P 的一次 odd 来源，令
$$
T_{10}=-2p\epsilon,\quad
Z_o=q\epsilon^2+we_B+re_C,\quad
T_{20}=T_2-q\epsilon.
$$
有 T1=T10+Zo，且 D²P(T0)[T10,T20]=P(T10)=0 字面。
故
$$
\begin{aligned}
E_{P3}={}&qD^2P(T_0)[T_{10},\epsilon]
+D^2P(T_0)[Z_o,T_2]\\
&+DP(T_{10})Z_o+\frac12D^2P(T_{10})[Z_o,Z_o]+P(Z_o).
\end{aligned}
\tag{20}
$$
每项都含 q 或 Zo。4249 的实际(9)
把 q、w、r、nu 写成 delta 倍加 Reta、Rk 原低误差。
于是(18)(20)明确给 R_P=I_P+delta D_P，I_P∈I。
这里既保 q H11，也保完整 T1²/T1³；未将其曲率项免费删除。

## 5. 原 N3 行及两个真实 simple 坐标

4249 的完整首行是
$$
B_N(T_0,X)=-\frac V2X_0-\frac{\Xi}{\Delta}
(\Delta X_0+vX_B-uX_C)+B_0(X)+\chi_oX_1,
$$
$$
B_0(X)=\frac{2N_0}{\Delta}(X_B-X_C)
+E_0\left[\frac{2a-1}{4}X_0+
\frac{(av-z)X_B-(au-z)X_C}{2\Delta}+\frac\kappa2X_2\right].
\tag{21}
$$
完整 N 系数为
$$
N_1=B_N(T_0,T_1),\quad
N_2=B_N(T_0,T_2)+N(T_1),\quad
N_3=B_N(T_0,T_3)+B_N(T_1,T_2).
$$
令
$$
R_N^0=N_3-B_N(T_1,T_2)
+\frac qp\{N_2-N(T_1)\}-c_1N_1-2c_0N_0 ,
$$
$$
\boxed{R_N=\Delta B_0(Z_A)-\frac{\Delta}{\gamma\lambda^3}R_N^0.}
\tag{22}
$$
从(15)(16)(21)直接得
$$
\boxed{R_N=\Xi(v\eta_B-u\eta_C).}
\tag{23}
$$
Z_A 的前三坐标字面为零，所以此处没有隐藏 chi_o X1 项。

N 的一次 odd 误差也完整可见。令
$$
Z_\epsilon(X)=B_N(\epsilon,X)-\kappa(m-F-z)X_1,
$$
其完整原式见 4249(17)，每个系数均为 q、w、r、nu 的线性式。
于是
$$
B_N(T_1,T_2)
=-2p\kappa(m-F-z)q-2pZ_\epsilon(T_2)+B_N(Z_o,T_2).
\tag{24}
$$
因此(22)给 R_N=I_N+delta D_N，I_N∈I。
q N(T1) 留在原式中，不因 N(T1) 含非零曲率主项而省略。

现在完整原 P0 给一个关键未取商身份
$$
\boxed{buU+cvW=2P_0-2zV.}
\tag{25}
$$
(19)(23)(25)立即给
$$
\boxed{\begin{aligned}
2z\Xi V\eta_B
 &=2\Xi P_0\eta_B-\Xi uR_P-cW R_N,\\
2z\Xi V\eta_C
 &=2\Xi P_0\eta_C-\Xi vR_P+bU R_N .
\end{aligned}}
\tag{26}
$$
只用已付 z=kappa p 的原逆。
这就是高 P3/N3 的整图联合来源，没有反 Xi 或 V。

由实际 Ui=Gamma_i vhom(xi,1)，
$$
\eta_i=\frac{\Gamma_i}{G}q_A(x_i),\qquad (x_B,x_C)=(x,y).
$$
Gamma_i 的逆也可直接用 ui=gamma Gamma_i k0(xi)/G 的旧单位产品付款。
所以(26)给明确
$$
\Xi Vq_A(x)=I_x+\delta D_x,\qquad
\Xi Vq_A(y)=I_y+\delta D_y,\qquad I_x,I_y\in I.
\tag{27}
$$
这里每个右端均按(18)(20)(22)(24)(26)和旧有限逆误差定义，
没有引入新的自由乘子。

## 6. 无单头逆的两个余式与一个纯 A 原行

令
$$
s=x+y,\quad \pi=xy,\quad q_{\rm pos}(X)=X^2-sX+\pi ,
$$
并记
$$
r_1=q_1+sq_2,\qquad r_0=q_0-\pi q_2 .
$$
因此
$$
q_A=q_2q_{\rm pos}+r_1X+r_0 .
$$
原 x-y 单位和(27)给
$$
\boxed{\begin{aligned}
\Xi Vr_1&=\frac{\Xi Vq_A(x)-\Xi Vq_A(y)}{x-y},\\
\Xi Vr_0&=\frac{x\Xi Vq_A(y)-y\Xi Vq_A(x)}{x-y}.
\end{aligned}}
\tag{28}
$$
右端均为 I+delta 的明确普通来源。
这一步保 q2=0、q1=0 及 x=0/y=0。

为得到真正纯 A 的一个低次定义行，正乘
$$
d_A=2k^3,\qquad Q_i=d_Aq_i,\qquad
Q(X)=Q_2X^2+Q_1X+Q_0 .
\tag{29}
$$
按(4)(6)(9)，三个 Qi 都在 ZZ[A] 中，
其次数分别不超过 12、11、10，次序是 Q2、Q1、Q0。
dA 只由已付 k 与非零有理常数组成。

下面全部是固定有限伪除法，不需要反 Q2。
写 A2=Q2、B2=Q1、C2=Q0，并定义
$$
\begin{aligned}
L_0&=k(B_2^2-A_2C_2)+q_KA_2B_2+5A_2^2,\\
M_0&=kB_2C_2+q_KA_2C_2-(A+1)A_2^2,\\
L_1&=-2k(-B_2^3+2A_2B_2C_2)
+q_KA_2(B_2^2-A_2C_2)-r_KA_2^2B_2+5(A+1)A_2^3,\\
M_1&=-2k(-B_2^2C_2+A_2C_2^2)
+q_KA_2B_2C_2-r_KA_2^2C_2-A_2^3 .
\end{aligned}
\tag{30}
$$
它们满足字面伪除式
$$
Q_2^2 k_0(X)=Q(X)H_0(X)+L_0X+M_0,\qquad
Q_2^3 k_1(X)=Q(X)H_1(X)+L_1X+M_1,
\tag{31}
$$
其中
$$
k_0=kX^3-q_KX^2+5X-A-1,\quad
k_1=-2kX^4+q_KX^3+r_KX^2+5(A+1)X-1 .
$$
H0、H1 由相同固定长除逐步正乘定义，(30)也可直接逐项验证。

定义完整一元多项式
$$
\boxed{\mathscr H_3(A)=M_0L_1-L_0M_1\in\mathbb Z[A].}
\tag{32}
$$
次数上界 68 直接来自
deg(L0,M0)≤28、deg(L1,M1)≤40；无需实际展开 H3。

沿 4249 的同一首一 qpos 短除，记
$$
k_0=\bar A_0X+\bar B_0+q_{\rm pos}\bar H_0,\qquad
k_1=\bar A_1X+\bar B_1+q_{\rm pos}\bar H_1,
$$
$$
W_{\rm jet}=\bar B_0\bar A_1-\bar A_0\bar B_1 .
$$
真实 w/r 和原 odd 恢复已经给 Wjet∈I+(delta)，全部费用见 4249(42)–(45)。
不能在这里重新把 w、r 或 q 当作字面零。

当 Q1=-sQ2、Q0=pi Q2 时，(31)分别是 Q2²、Q2³ 倍的同一首一余式。
故有固定有限差商 C0、C1，使
$$
\boxed{
\mathscr H_3-Q_2^5W_{\rm jet}
=C_0(Q_0-\pi Q_2)+C_1(Q_1+sQ_2).}
\tag{33}
$$
为使 C0/C1 不成为未经给出的存在性标签，
按以下顺序定义它们：先将(32)中的 Q0 改为 pi Q2，
再将 Q1 改为 -sQ2，每步用单项式身份
X^n-Y^n=(X-Y)sum(X^{n-1-j}Y^j) 定义差商。
因此它们是有限多项式，不反两差或 Q2。
(33)对 Q2=0 同样字面成立。

令 Xhead=Xi V。乘(33)，并用(28)(29)，得到
$$
\boxed{X_{\rm head}\mathscr H_3=I_H+\delta D_H,\qquad I_H\in I.}
\tag{34}
$$
其中右端明确由
Xhead Q2^5 Wjet、dA C0(Xhead r0)、dA C1(Xhead r1)
及其已列原父费用组成。

于是全厚度的普通平方返回是
$$
\boxed{
\kappa(X_{\rm head}\mathscr H_3)^2-\mathcal D D_H^2
=\kappa I_H(X_{\rm head}\mathscr H_3+\delta D_H)\in I .}
\tag{35}
$$
原 kappa 的单位费用再按有限乘积返回，得(3)。
并未从约化零集空性推原理想成员。

### 6.1 H3 确实不是零多项式

只在未局部化系数多项式上手核模3的 A=1。
此处
$$
k=2,\quad q_K=1,\quad s_K=0,\quad r_K=1,\quad t_K=1,
\quad d_A=1 .
$$
(6)给
$$
(a_0,a_1,a_2)=(2,0,1),\qquad
N_A=E_3+E_0+2E_2 .
$$
使用同一 K1，直接
$$
K_1N_A=(0,0,0,2,0,1)^{\mathsf T}.
$$
所以
$$
(Q_2,Q_1,Q_0)=(2,0,1).
$$
完整(30)逐项给
$$
(L_0,M_0,L_1,M_1)=(1,0,1,1),\qquad
\boxed{\mathscr H_3(1)=2\pmod3.}
\tag{36}
$$
故 H3 在 QQ[A] 中非零。
这里没有选择实际 x/y 或物理权，更没有把该模3代入称为原物理解。
没有执行任何系数展开、短除程序或因式计算。

## 7. 条件开部的二次头与完整一次 nil 校正

本节只在明确的条件开部 Xhead=Xi V 为单位时使用其逆；
不把该逆支付到整个 J。
将(28)已经给出的实际来源记成
$$
X_{\rm head}r_i=A_i+\delta B_i,\qquad A_i\in I,\quad i=0,1.
$$
置
$$
a_i=A_i/X_{\rm head},\qquad b_i=B_i/X_{\rm head},
\qquad r_i=a_i+\delta b_i .
\tag{37}
$$
本节的 ai、bi 只指这些余式费用，不是活动权。
特别，r0/r1 一般并不属于 J，delta bi 不能删除。

(11)字面重写为
$$
1=e_2q_2+(J_A)_{34}r_1+(J_A)_{35}r_0,\qquad
e_2=(J_A)_{33}-s(J_A)_{34}+\pi(J_A)_{35}.
$$
令
$$
A_{\rm inv}=(J_A)_{34}a_1+(J_A)_{35}a_0,\qquad
B_{\rm inv}=(J_A)_{34}b_1+(J_A)_{35}b_0.
$$
于是完整普通逆见证为
$$
\boxed{
1-e_2(1+\delta B_{\rm inv})q_2
=A_{\rm inv}(1+\delta B_{\rm inv})+\delta^2B_{\rm inv}^2.}
\tag{38}
$$
右端属 J。这支付 q2 的整厚度逆，而非先在约化商取逆。

现在定义实际位置的明确一次校正：
$$
\boxed{\begin{aligned}
\bar x&=x-\delta\,\frac{b_0+xb_1}{q_2(x-y)},\\
\bar y&=y+\delta\,\frac{b_0+yb_1}{q_2(x-y)}.
\end{aligned}}
\tag{39}
$$
只使用(38)的新条件逆与旧 x-y 逆。
例如 qA(x)=r0+xr1 且
qA'(x)=q2(x-y)+r1，故 qA(bar x) 的全部差恰为
a0+xa1、delta a1 的已显示倍数及 delta² 的有限倍数。
y 的式子完全同样。
因此
$$
q_A(\bar x),\ q_A(\bar y)\in J,\qquad
\bar x+\bar y+q_1/q_2\in J,\qquad
\bar x\bar y-q_0/q_2\in J.
$$
所得完整二次是校正后有序根的
$$
\boxed{
\bar x^2+\frac{q_1}{q_2}\bar x+\frac{q_0}{q_2}=0,\qquad
\bar y=-q_1/q_2-\bar x.}
\tag{40}
$$
不能把(40)不带校正地写给原 x/y。

反方向用同一 bi 在 bar x/bar y 代入：
$$
x=\bar x+\delta\,\frac{b_0(\bar x,\bar y)+\bar x b_1(\bar x,\bar y)}
{q_2(\bar x-\bar y)},\qquad
y=\bar y-\delta\,\frac{b_0(\bar x,\bar y)+\bar y b_1(\bar x,\bar y)}
{q_2(\bar x-\bar y)}
\quad\bmod J.
$$
这里所有其余原变量保持为同一实际变量。
bi 的有限差被 x-bar x、y-bar y 整除，外乘 delta 后为 delta²；
所有旧分母的逆差也按相同有限乘积身份返回。
所以正反校正没有隐函数选根或约化假设。

两个有序共轭、所有厚度及原 x=0/y=0 支撑均保留。
旧 x-y、k0(x)k0(y)、QBC 支持随(39)有限运输，
不能只检查校正前或校正后的某个约化点。
在全 J 而未反 Xhead 时，只使用(27)(28)(34)(35)的正乘式，
不把本节任何条件逆迁到 Xi=0、V=0 两面。

## 8. 同一条件开部的 Phi 与五阶 Gram

令
$$
f(T)=T^3-sT^4+\pi T^5,\qquad n_f=K_A^{-1}\operatorname{coef}f,
\qquad \Phi=f^{\mathsf T}K_A^{-1}f .
$$
这里 f 在二次式中表示其六个系数列。
由(8)直接有
$$
K_AN_A-q_2\operatorname{coef}f=r_1E_4+r_0E_5.
$$
置
$$
R_A=K_A^{-1}(r_1E_4+r_0E_5).
$$
则完整未取商式为
$$
\boxed{N_A=q_2n_f+R_A,}
$$
$$
\boxed{q_2-q_2^2\Phi
=2q_2K_A(n_f,R_A)+K_A(R_A,R_A).}
\tag{41}
$$
第二式用了(10)，保了全部 r0/r1 二次交项。
配(38)的真实 q2 普通逆，令 epsilonPhi=1-q2 Phi。
(41)的完整范数差给 epsilonPhi=Iphi+delta Dphi；
因而
$$
1-\Phi\,q_2(1+\epsilon_\Phi)=\epsilon_\Phi^2\in J.
$$
实际 Phi 逆采用 q2(1+epsilonPhi)，保留其一次 nil 校正。
这不是从物理 rank H5 的名称推 det Gpr 可逆。

具体地，五个实际列的 cof 向量是
$$
\operatorname{cof}U
=-\gamma^3\lambda^3\Gamma_B\Gamma_C(x-y)\operatorname{coef}f .
\tag{42}
$$
符号由删除第3行的五阶 minor 直接确定：
前三 jet 上三角头为 gamma³lambda³，
末两行的 simple determinant 为 GammaB GammaC(x-y)，
第3行 cofactor 带负号。
其余分量由同一完整 Hermite 身份给出。

Cauchy–Binet 的实际恒等式于是为
$$
\boxed{
G^5\det G_{\rm pr}
=\det K_A\,\gamma^6\lambda^6\Gamma_B^2\Gamma_C^2(x-y)^2\Phi.}
\tag{43}
$$
所有 Phi 以外因子都是本图旧单位。
所以只在本节的 Xhead 条件开部，由(38)(41)(43)普通支付 det Gpr。
独立 raw 列的误差按 cof 的有限多项式差商和(41)的二次式返回。
没有迁用另一个 p=0 图的付款。

## 9. 原 P4/P5、N4/N5 仍与同一恢复同时保留

上述 P3/N3 约束不能替代剩余真实高源。
为把它们接到相同两个 simple 坐标，定义
$$
N_j=E_j-[E_0,E_1,E_2]H_3^{-1}
\begin{pmatrix}K(E_0,E_j)\\K(E_1,E_j)\\K(E_2,E_j)\end{pmatrix},
\quad j=3,4,5.
$$
此处 N3 是(6)的 ambient 向量；原多项式系数仍写 N_j^{coef} 以免混名。
三向量连同 E0,E1,E2 构成 determinant 1 的完整六框，
每个向量只使用旧 k 的逆。

真实 germ 的三角展开唯一给
$$
U_j=\gamma\lambda^jN_j+\sum_{r<j}d_{jr}U_r,\qquad j=3,4,5.
\tag{44}
$$
对 j=3，这正是(14)；
j=4、5 的 djr 由同一 rho/psi 实际系数逐次消低坐标定义。
仅除原 gamma、lambda 的正幂，不取新 jet 头。
置
$$
Z_j=\widehat Q(N_j)=(0,0,0;\eta_{Bj};\eta_{Cj}).
$$

完整低 Taylor 项必须保为
$$
\begin{aligned}
\Pi_4={}&D^2P(T_0)[T_1,T_3]+\tfrac12D^2P(T_0)[T_2,T_2]
+\tfrac12D^3P[T_1,T_1,T_2],\\
\Pi_5={}&D^2P(T_0)[T_1,T_4]+D^2P(T_0)[T_2,T_3]\\
&+\tfrac12D^3P[T_1,T_1,T_3]+\tfrac12D^3P[T_1,T_2,T_2],\\
\Omega_4={}&B_N(T_1,T_3)+N(T_2),\\
\Omega_5={}&B_N(T_1,T_4)+B_N(T_2,T_3).
\end{aligned}
\tag{45}
$$
取 Pi1=0、Pi2=H11、Pi3=EP3，
Omega1=0、Omega2=N(T1)、Omega3=BN(T1,T2)。
定义原实际梯度值
$$
P_r^\nabla=
\begin{cases}3P_0&r=0,\\P_r-\Pi_r&r>0,\end{cases}
\qquad
N_r^\nabla=
\begin{cases}2N_0&r=0,\\N_r^{coef}-\Omega_r&r>0.\end{cases}
$$
然后
$$
\begin{aligned}
R_{P,j}&=\frac{2}{3\gamma\lambda^j}
\left(P_j-\Pi_j-\sum_{r<j}d_{jr}P_r^\nabla\right),\\
R_{N,j}&=\Delta B_0(Z_j)-\frac{\Delta}{\gamma\lambda^j}
\left(N_j^{coef}-\Omega_j-\sum_{r<j}d_{jr}N_r^\nabla\right).
\end{aligned}
\tag{46}
$$
字面仍有
$$
R_{P,j}=bU\eta_{Bj}+cW\eta_{Cj},\qquad
R_{N,j}=\Xi(v\eta_{Bj}-u\eta_{Cj}).
\tag{47}
$$
以及(26)相同的两个普通组合，逐一替换 j 即得。

对于 j=4、5，Pi/Omega 含真实非零低极式；
本文不把 R_Pj 或 R_Nj 免费标为 I+(delta)。
(45)(46)就是保留这些实际项的完整同行输入。
条件开部的恢复使用这些原高源、全部原低极式和同一实际六框；
没有用“自由两列”替代真实 K。

更高的 P6 至 P15、N6 至 N10、五 mean 及全部原定义继续原样保留。
若沿 4249 的十五步正常方向反演运输 P/N，
须使用其完整有限差商和实际 primitive 五次查询；
本篇不增加该原查询之外的高系数标签。

## 10. 所有单位、尺度与一次 nil 的 ordinary 回返

本篇的除式仅有两类：

1. 原图已付的 kappa、b、c、u、v、Delta、p、z、k、物理尺度和支撑差；
2. §7–§9 明确标出的条件开部 Xhead，以及该开部由(38)证明的 q2。

第二类不在全 J 上使用。
第一类若实际见证为
$$
1-te_t=\epsilon_I+\epsilon_D\mathcal D,
$$
则任何有限正幂的还费使用
$$
1-(te_t)^n=(1-te_t)\sum_{j=0}^{n-1}(te_t)^j.
\tag{48}
$$
因此所有显示 I+delta 余式都可以实际写成 I_part+delta D_part，
其中 Dcal=κdelta² 的费用并入 delta D_part；
没有用一个形式标签代替原父证书。

若原列、Gram 与实际 representative 的差为 DeltaU、DeltaG，
P 使用完整三次有限差，
N 使用
$$
N_{G+\Delta G}(X+\Delta X)-N_G(X)
=B_{N,G}(X,\Delta X)+N_G(\Delta X)+N_{\Delta G}(X+\Delta X).
\tag{49}
$$
最后一项的整个 X+DeltaX 必须保留。
(13)(14)(15)(42)(43)均按同一有限多项式差商回到原列定义。
全实际 rho/psi 到原最高系数的三角运输沿 4249(55)前的完整 P/N 原尺度，
未将 gamma、lambda、G 混为一个新自由幅度。

凡 F=I_F+delta D_F，都只用
$$
\kappa F^2-\mathcal D D_F^2=\kappa I_F(F+\delta D_F)
\tag{50}
$$
给全 J 的平方来源。
本文不把(50)改成 F∈J，也不删 delta 的一次厚度。

最终结论是(27)(28)(34)(35)的整图必要式，
以及明确条件开部的(37)–(47)完整真实恢复。
H3 非零由(36)纯手证明；没有展开它的全部系数，
没有矩阵运行、试算、因式分解、FIRST、或任何旧尾重播。
