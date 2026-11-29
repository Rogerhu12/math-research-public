# R1399　原 Fourier–Padé 既约分母的两个局部留数与统一重数界

2026-11-29。会话 Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明。** 对 $p=6N+5>37$，令 $d=\operatorname{ord}_0\mathsf Q$ 为 R1305.1 的原 $\mathsf P,\mathsf Q,q_N,r_N$ 共同重数。则
$$
 \boxed{\qquad d\le\left\lfloor (N+1)/3\right\rfloor .\qquad}             \tag{1399.1}
$$
当 $d\ge1$，既约分母次数 $T$ 还满足 $3T\ge2N-1$。以下在每个普通简单分母根上同时使用原函数的两个留数。先前的界是 $d\le\lfloor N/2\rfloor$。

## 1. 原逼近阶和残式次数

R1330.5 给 $\gcd(\mathsf P,\mathsf Q)=x^d$。记 $P=\mathsf P/x^d,\ Q=\mathsf Q/x^d,\ R=P/Q,\ n=N-d,\ T=\deg Q$，则 $\gcd(P,Q)=1,\ P(0)Q(0)\ne0,\ \deg P=n\ge T$。R1137(T47–51) 与 R1284.2 对同一原行给
$$
 F(0)=1,\quad 3xF'+F=(1-x)^{-1/2},\quad R-F=\lambda x^r+O(x^{r+1}),
 \qquad r=2N+1-d,\quad\lambda\ne0 .
$$
这里撇是 $\partial_x$。算子
$$
 M=[2(1-x)\partial_x-1](3x\partial_x+1)
   =6x(1-x)\partial_x^2+(8-11x)\partial_x-1
$$
满足 $MF=0$。清分母得
$$
 Q^3 MR=x^{2N-d}E(x),\qquad E(0)=2r(3r+1)\lambda Q(0)^3\ne0,\qquad
 e_0:=\deg E=2T-N .                                                  \tag{1399.2}
$$
确实 $r<p,\ 3r+1\le6N+4<p$。若 $R\sim ax^{n-T}$ 于无穷，则 $MR$ 的 $x^{n-T}$ 系数是 $-(3(n-T)+1)(2(n-T)+1)a\ne0$，故左边实际次数 $n+2T$。特别 $e_0\ge0$。

在 $Q$ 的 $j$ 重根 $\xi$，有 $\xi\ne0,\ 1\le j\le T$。若 $R\sim c_\xi(x-\xi)^{-j}$，则普通点 $\xi\ne1$ 的 $MR$ 首项系数为 $6\xi(1-\xi)j(j+1)c_\xi\ne0$，阶 $-j-2$；在 $1$ 则系数 $-3j(2j+1)c_\xi\ne0$，阶 $-j-1$。因此在分母根上恰有
$$
 \operatorname{ord}_\xi E=
 \begin{cases}2j-2&\xi\ne1,\\2j-1&\xi=1.\end{cases}                 \tag{1399.3}
$$
其它 $E$ 根不预设简单性。

## 2. 每个普通单极的两条 Laurent 关系

取 $t^2=1-x$，本节以后撇均表示 $\partial_t$。写
$$
 q(t)=Q(1-t^2),\quad B(t)=t(3x\partial_xR+R),\quad G(t)=-x^{2N-d}E(x).
$$
则
$$
 B'=G/q^3,\qquad wB\,dt=-\tfrac32 d(uR),\quad u^3=x,\quad w=u^{-2}.  \tag{1399.4}
$$
首式由 $M$ 的分解，第二式由 $3u^2du=-2t\,dt$。在 $x\ne0$ 的有限点三次根局部 étale。其对数导 $b=w'/w=4t/(3x)$ 在 $t$ 线上与分支无关。设
$$
 l=G'/G,\quad A=(2l+b)/3,\quad C=(l-b)/3,\quad
 V=(q''-Aq')/q,\quad H=C'-C(C+b).
                                                                      \tag{1399.5}
$$
全部是几何 $t$ 线上的有理函数。

每个普通分母简单根 $\xi\ne1$ 上方有两个不同的 $t_0\ne0$，且 $G(t_0)\ne0$、$q$ 单零。写 $s=t-t_0$ 及
$$
 G/q^3=a_{-3}s^{-3}+a_{-2}s^{-2}+a_{-1}s^{-1}+O(1),\qquad a_{-3}\ne0 .
$$
$B$ 至多有二阶极，故 $B=-a_{-3}/(2s^2)-a_{-2}/s+O(1)$。由 $wB\,dt$ 留数零得 $2a_{-2}/a_{-3}+b(t_0)=0$。另一方面 $B'$ 的留数给 $a_{-1}=0$。在 $t_0$ 展开单根分母，
$$
 \frac{a_{-2}}{a_{-3}}=l-\frac{3q''}{2q'},\qquad
 \frac{2a_{-1}}{a_{-3}}=\frac{G''}{G}-3l\frac{q''}{q'}+
     3\left(\frac{q''}{q'}\right)^2-\frac{q'''}{q'} .
$$
依第一式 $q''/q'=A$ 于 $t_0$，故 $V$ 正则。将 $q''=Aq'+Vq$ 求导，再在该点取值有 $q'''/q'=A'+A^2+V$。由第二式
$$
 V(t_0)=\left(G''/G-3Al+2A^2-A'\right)(t_0)=H(t_0).
$$
末次代换用 $G''/G=l'+l^2$ 及 (1399.5)。所以每个普通简单分母根的两个提升都给 $Z=V-H$ 的零点。

## 3. 非零端点及所有允许的极

先取 $d\ge1$。在 $t_0=\pm1$，$x$ 是简单局部参数、$q$ 为单位、$G$ 的阶是 $2N-d$。用 $t-t_0$ 计，$b$ 和 $C$ 的简单极系数分别为 $-2/3$ 和
$$
 C_0=(3(2N-d)+2)/9=-(d+1)/3\quad\text{于 }\mathbf F_p .
$$
所以 $H$ 的二阶极系数 $-C_0(1+C_0-2/3)=-d(d+1)/9$ 非零，因 $1\le d\le N<p-1$。$V$ 在这两点至多单极。因此 $Z$ 非零，在这两点各恰有二阶极。

其余有限极仅可能在 $E(1-t^2)=0$。确实 $l,b$ 只在 $G$ 的零或 $x=0$ 处可能有至多简单极；$q''/q,q'/q$ 分别至多二阶、一阶极。分母根若不在 $E=0$，由 (1399.3) 必为已处理的普通单根。在 $E$ 每个零点的提升，无论 $E,q$ 重数如何，$V,H,Z$ 全都至多二阶极。在 $t=0$（$x=1$），若 $E(1)\ne0$ 则 $q(0)\ne0$，所有函数正则；若 $E(1)=0$，只计一个可能的二阶极，因为这里只有一个提升。在 $t=\infty$，$l,b,q'/q=O(t^{-1}),\ q''/q=O(t^{-2})$，故 $Z=O(t^{-2})$，至少有二阶零。形式导数因特征消去某首项时，以上阶界仍成立。

令 $g$ 为 $Q$ 在 $\xi\ne1$ 的不同简单根数，$u_E$ 为 $E$ 在 $\xi\ne1$ 的不同根数，$\epsilon={\bf1}_{E(1)=0}$；$E(0)\ne0$。比较 $Z$ 的总零数和总极数，得
$$
 2g+2\le4+4u_E+2\epsilon,\qquad g\le1+2u_E+\epsilon.                \tag{1399.6}
$$
对 $E$ 的每个根 $\xi$ 写 $j_\xi=\operatorname{ord}_\xi Q$，允许 $j_\xi=0$。普通 $E$ 根若 $j_\xi=0$ 则 $2+j_\xi\le2\operatorname{ord}_\xi E$；若 $j_\xi>0$ 则由 (1399.3) 有 $j_\xi\ge2$ 且 $2+j_\xi\le4j_\xi-4=2\operatorname{ord}_\xi E$。若 $\epsilon=1$，$1+j_1\le2\operatorname{ord}_1 E$ 也成立：有分母根时用 $2j_1-1$，否则用 $\operatorname{ord}_1 E\ge1$。因此
$$
 T=g+\sum_{E(\xi)=0}j_\xi\le
 1+\sum_{\substack{E(\xi)=0\\\xi\ne1}}(2+j_\xi)+\epsilon(1+j_1)
 \le 1+2e_0=1+2(2T-N).
$$
得到 $3T\ge2N-1$，合 $T\le N-d$ 即为 (1399.1)。在 $d=0$ 时 (1399.1) 直接成立，无需端点二阶系数。R1305 的原最高导阶因而满足 $p-2-3d\ge p-2-3\lfloor(N+1)/3\rfloor$。该界在部分范围仍容许 $d\ge2$。全文为纸面证明。

原来源为 R1137(T47–51)、[R1284](R1284-original-Fourier-Pade-common-zero-and-distinct-pole-bound.md) §§1–2、[R1305](R1305-original-all-order-Fourier-Pade-Dixon-defect-and-first-coefficient.md) 与 [R1330](R1330-original-Fourier-complete-branch-scheme-and-Pade-gcd.md)。
