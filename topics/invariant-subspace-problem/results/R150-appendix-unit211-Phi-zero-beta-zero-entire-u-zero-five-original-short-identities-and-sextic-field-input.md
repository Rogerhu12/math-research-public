# 正确 Phi 的 beta 零面：整个 u 零支的五原短式、首一 lambda 一次与六次常数域入口

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇是新的纯原代数推导，不执行数学源，不重算旧 C37、H48、W71 或已冻结的同 Q 目标。
它处理当前正确 Phi、第二 NV 头、$\beta=b_N=0$ 图的整个 $u=0$ 分支，**不施加** $P_\Delta=0$。

结论是：真正 $E_2,E_1,N_1,E_{B,e},E_{B,o}$ 在这个整图有下述短式。
前两个独立的 $\lambda$ 条件给一个完整原六次 $F_6(\ell)$；
其上 $\lambda$ 唯一恢复，$t$ 保留真正首一二次。
所以后继可在 $F_6$ 的全部 QQ 因子域中用五原十列检查原单位或真实 $D$ 正幂。
本篇没有预报 $F_6$ 的因式、单位或整个 $u=0$ 的空性。

## 1. 整 u 零权图的双向恢复

沿[原 beta 零仿射图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)和[幺模三矩模型](R150-appendix-unit211-Phi-zero-beta-zero-unimodular-moments-and-exact-six-by-thirty-original-presentation.md)，原已付权环为
$$
A=\mathbb Q[u,Q,U^{-1}],
\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
s=u-1,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad \delta=1-Q,
$$
$$
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL .
$$
在整个 $u=0$ 上，写 $l=\ell$。则
$$
s=-1,\quad L=Q-4,\quad J=L,\quad T_0=-L,\quad
P_{02}=-2L,\quad m=-l,\quad M=-Ql^2,
$$
$$
\boxed{\quad
Q=\frac4{1-l},\qquad \delta=1-Q,\qquad
bc=-\frac{Ql^2}{4\delta}.
\quad}                                                    \tag{1}
$$
因为 $Q(1-l)=4$，这不是添加一个未知分母。
反向 $l=1-4/Q$ 恢复同一权图；全部旧单位的不可约支持正是
$$
l(1-l)(l+3)(3-2l).
$$
所以
$$
A/(u)\simeq
A_0:=\mathbb Q[l,\{l(1-l)(l+3)(3-2l)\}^{-1}].             \tag{2}
$$
未把 $2l-1$、未知新头、$\lambda$ 或 $D$ 放入 (2)。

原 beta 零恢复准确化为
$$
f=-2\lambda,\quad E=l-2\lambda,\quad
T=-\lambda-\frac l2,\quad
w=2\lambda+\frac l2-1,
$$
$$
\sigma=1-\left(1+\frac1l\right)\lambda,\quad
V=-l+bct,\quad W_1=-lQ/2,
$$
$$
\boxed{\quad
x=-\frac12+\kappa t,\qquad y=\frac12,\qquad
\kappa=\frac{bc}{l}.
\quad}                                                    \tag{3}
$$
还保留
$$
A_1=2(l-2\lambda),\qquad d_1=l-4\lambda-bct,\qquad F_2=-4\lambda .
$$
这些是同一个 $\lambda,t$ 点，不是只在某个均值为零时作的换元。
特别 $F_2$ 一般不为零，完整 $N_4$ 不能省略其两项。

物理二矩差仍为
$$
D=l(2\lambda^2-2\lambda+1)-(\lambda+l/2)^2.                \tag{4}
$$
后继若使用它，只允许真实分子的正幂目标；本篇不反演它。

## 2. 真正三均值的完整短式

设
$$
\rho^2=\delta,\quad
b=l/2-l\rho/(2\delta),\quad c=l/2+l\rho/(2\delta),
\quad p=1+\rho,\quad q=1-\rho,
$$
$$
X=x+\rho/2,\qquad Y=x-\rho/2,\qquad a=1-l.
$$
用真正 Gram 四行
$$
g_0=(0,0,p,q),\quad
g_1=(0,A_1,X-ap-ct,Y-aq-bt),
$$
$$
g_B=(p,X-ap-ct,0,t),\quad
g_C=(q,Y-aq-bt,t,0)
$$
以及 dual 乘法 $(vw)_1=v_0w_1+v_1w_0$、
$\tau(v)=av_0+v_1+bv_B+cv_C$。
直接展开原均值，得到
$$
\boxed{
\begin{aligned}
E_1={}&a_Et^2+2bc(4\lambda-1)t
       +32\lambda^2-8l\lambda-\frac{l^2Q}{2},\\
E_{B,e}={}&\left(\frac l2-l\kappa-2\kappa^2\right)t^2
       +[\kappa(2l+4-8\lambda)-l]t
       +12\lambda+1-\frac Q2,\\
E_{B,o}={}&-\frac{l(Q+2)}{4\delta^2}t^2
       +\frac l\delta t+4\lambda-1 ,
\end{aligned}
}                                                        \tag{5}
$$
其中
$$
a_E=-\frac{bc\,lQ}{2\delta}
=\frac{Q^2l^3}{8\delta^2}\in A_0^\times .
$$
故 $q_t=E_1/a_E$ 是旧单位来源的真正首一 $t^2$，无需反演 $Q+2$ 或任何剩余 $t$ 头。

例如用 $d_0=0$、$d_1=l-4\lambda-bct$ 可直接核
$$
\tau(g_0g_1)=L(\tfrac12-l)-2bct,
$$
$$
(DK\,d)_1=l(x^2-x+\delta/4)+(1-l)L/2-2bcxt .
$$
于是
$E_1=2\tau(g_0g_1)-2(DK\,d)_1+2F_2d_1$，
代入 (3) 即得到 (5) 第一式。
这使用真正的原均值定义，不恢复旧错误 compact 均值。

## 3. 完整 N1 极化与一个纯 lambda 二次

本篇 $N_1$ 始终是
$$
N_1=N_4(g_0+g_1)-N_4(g_0)-N_4(g_1)-4\lambda wP_{02}.       \tag{6}
$$
完整 $N_4$ 为
$$
N_4(v)=2\tau(dv^2)-F_2\tau(v^2)-4\tau(v)\tau(dv)
       +2F_2\tau(v)^2+\tau(vDKv).
$$
特别 $F_2=-4\lambda$，不能把完整式换为 $F_2=0$ 版本。

在当前 $u=0$ 中，
$$
\tau(g_0)=0,\quad \tau(g_1)=d_1,\quad
\tau(dg_0)=-L/2,
$$
$$
\begin{aligned}
\tau(dg_0g_1)
  &=-lLx+(1-l)L/2-bct(2x+\delta),\\
\tau(g_0DKg_1)
  &=-LA_1+bct[\,2x-\delta-2(1-l)Q\,].
\end{aligned}
$$
因此极化的全部非零项精确为
$$
4\tau(dg_0g_1)-4f\tau(g_0g_1)
-4d_1\tau(dg_0)+2\tau(g_0DKg_1).
$$
再减 (6) 的同点 $4\lambda wP_{02}$，得到完整原式
$$
\begin{aligned}
N_1={}&-\frac{4(bc)^2}{l}t^2-4bc(4\lambda-1)t\\
&+16L\lambda^2-4L(l+1)\lambda+2L(1-l).
\end{aligned}                                             \tag{7}
$$
与 (5) 相加，二次和一次 $t$ 项全消：
$$
\boxed{
N_1+2E_1=QG,\qquad
G=16\lambda^2-8l\lambda+l(2-3l).
}                                                        \tag{8}
$$
这是完整原 $N_1,E_1$ 的普通身份，不是仅最高项结论，也没有删除 $t$。

## 4. 真第二矩与原首一 lambda 一次

原第二矩取
$$
E_2=b(h_B-1)^2+c(h_C-1)^2-(2\lambda^2-2\lambda+1),
$$
$$
h_B=\lambda-\tfrac12-\rho\sigma,\qquad
h_C=\lambda-\tfrac12+\rho\sigma ,
$$
其中 sigma 正是 (3) 的同点值。
从 $m=-l$ 可先写成
$$
E_2=l(\lambda-\tfrac32+\sigma)^2-lQ\sigma^2
 -(2\lambda^2-2\lambda+1).
$$
使用 (1)、(3)，完整清分母为
$$
\boxed{
-4l(1-l)E_2
 =4C(l)\lambda^2-4l(5l+11)\lambda
       +l(l^2+11l+4),
\quad C(l)=2l^2+11l+3 .
}                                                        \tag{9}
$$
所有分母已经在 (2) 中。

定义
$$
A(l)=2l^2+l-19,\qquad
B(l)=6l^3+33l^2+31l+10 .
$$
将 (8)、(9) 相减，得到完整原一次关系
$$
\boxed{
\mathcal L=
-16(1-l)E_2-\frac{C(l)}{lQ}(N_1+2E_1)
=8A(l)\lambda+B(l).
}                                                        \tag{10}
$$
(10) 不反演 $A$，因此保留整个 $A=0$ 面。

事实上这个面由 (10) 本身排除。令
$$
d(l)=B(l)-(3l+15)A(l)=73l+295 .
$$
两个普通多项式满足
$$
\boxed{
5329A-(2d-1107)d=51264.
}                                                        \tag{11}
$$
在 $\mathcal L=0$ 商中，
$d=\mathcal L-(8\lambda+3l+15)A$，
所以 (11) 直接说明 $A$ 在原商中为单位。
这是完整原理想单位身份，不把某个未检查的多项式首项当作单位。
于是可以在同一原商中唯一恢复
$$
\lambda=-\frac{B(l)}{8A(l)}.                              \tag{12}
$$

## 5. 新六次纯权原式与全部域接口

定义
$$
\boxed{
F_6(l)=B(l)^2+4lA(l)B(l)+4l(2-3l)A(l)^2.
}                                                        \tag{13}
$$
它是总次数六的非零普通多项式，最高系数为 $36$。
有完整原乘子身份
$$
\boxed{
F_6=4A^2G+[\,4lA+B-8A\lambda\,]\mathcal L .
}                                                        \tag{14}
$$
故 $F_6\in(E_2,E_1,N_1)$，乘子只含旧系数环分母。
(14) 的展开在 $A=0$ 仍成立，不靠预先选取 (12)。

结合 (11)，$A$ 与 $F_6$ 没有共同零点：模 $A$，$F_6=B^2$，
而 $(A,B)=(1)$。所以将来在每个完整 QQ 因子域中，$A$ 的逆可由实际完整域乘回验证；
没有必须丢弃的 $A=0$ 分量。
本篇没有执行这个因式或逆，也不预报因式数和重数。

设未来对 (13) 的一次完整因式返回
$$
F_6=c\prod_j\phi_j^{m_j}.
$$
应保留全部 $\phi_j$ 和 $m_j$，对每个整体
$K_j=\mathbb Q[l]/(\phi_j)$，
用 (10) 的原标签恢复首一
$g_\lambda=\lambda+B/(8A)$，再用原 $q_t=E_1/a_E$。
真实代数
$$
\mathcal E_j=K_j[\lambda,t]/(g_\lambda,q_t)
$$
是 $K_j$ 上自由秩二的环境，不是原理想商自由。
原五式
$$
(E_2,E_1,N_1,E_{B,e},E_{B,o})
$$
各乘 $(1,t)$ 给完整十列。
全部原分母、首一除法的两个商和十列来源都必须保留。

若实际返回 $1$，须把整个 $K_j$ 身份提升成普通
$\mathbb Q[l,\lambda,t]$ 的五原分子加 $\phi_j$ 乘子恒等式。
若仅返回原 $D$ 分子的正幂，则只在当前物理 $D\ne0$ 范围排该域；
$\phi_j^{m_j}$ 的幂零层须按原来源提升，不能从模 $D$ 或只一个复嵌入推空。

这些是一个新的明确输入接口。本篇没有运行它，也没有因此关闭整个 $u=0$。

## 6. 与此前目标的区别

此前纯 $P_\Delta\cap u=0$ 原常数 $24457$ 只处理那个交支；
本篇从一开始保留全部 $Q$、全部等价参数 $l$，
没有代入 $Q=-2$ 或 $P_\Delta=0$。

新的 $F_6$ 来自 (8)、(9) 的真正二矩和完整 N1，
不再生旧 C37/H48/W71 的系数、原乘子、gcd 或投影。
(5)–(14) 均是普通原恒等式；后继是否得到原单位、是否保留某个域，
只能由首次实际完整返回决定。
