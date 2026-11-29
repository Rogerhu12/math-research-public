# R150：两半权四邻余图的完整节点表与相反权邻值和单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明，纯原普通身份；无数学程序执行。** 在四邻、$m\ne0$、权 $(a,-a,1/2,1/2)$ 的真实原图上，接续此前全 mean 正规形及两个精确中心排除，本文给完整同点八个 $P_i,N_i$ 的两参数表，并证明相反权两节点的邻值和 $U_A+U_B$ 为单位。全部剩余两根、碰撞、未知边和物理条件仍保留。

## 1. 已付范围与全部边恢复

引用[全四 mean 正规形与半权对边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-four-mean-normal-form-and-half-pair-edge-unit.md)及[原四循环中心排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-original-four-cycle-center-exclusion.md)。

令

$$
g=1-2a,\quad h=1+2a,\quad \Delta=gh,\quad
x=G_{AB},\quad \omega=a^2,
$$

$$
t=\frac{\eta}{ax},\quad v=1+t,\quad \zeta=\frac Zx.
\tag{1}
$$

已付单位为 $a,g,h,\Delta,x,m,U_i$；半权对边与四循环两个整面排除分别付 $t=v-1$ 和 $v$。全部 mean 后保留

$$
\zeta^2=\omega v(v-2)+\frac14.
\tag{2}
$$

(2) 是完整首一二次关系，$\zeta$ 自身未付单位，其判别式也未付。实际边准确为

$$
\begin{aligned}
G_{CD}&=-\Delta xt/4,\\
G_{AC}&=x\left[\frac h2(at+\zeta)+\frac{h^2}{4}\right],&
G_{AD}&=x\left[\frac h2(at-\zeta)+\frac{h^2}{4}\right],\\
G_{BC}&=x\left[-\frac g2(at+\zeta)+\frac{g^2}{4}\right],&
G_{BD}&=x\left[-\frac g2(at-\zeta)+\frac{g^2}{4}\right].
\end{aligned}
\tag{3}
$$

这只是此前真四 mean 的同一普通恢复，不是新假设。

## 2. 真 $N$ 的完整三中心坐标表达

保原

$$
D=G\operatorname{diag}(a,-a,\tfrac12,\tfrac12),\quad
d=D{\bf1},\quad F=\tfrac12\tau d,
$$

$$
N_a(X)=\frac12\tau((d-F)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(XDX).
\tag{4}
$$

对任意输入四向量定义

$$
\mu_X=\tau X,\quad
J=\frac{X_A+X_B}{2}-\mu_X,\quad
p_X=\frac{X_A-X_B}{2},\quad q_X=\frac{X_C-X_D}{2}.
$$

从完整 (4)、(3) 直接展开，得到

$$
\begin{aligned}
N_a(X)=ax\bigg\{&
\mu_X\left[\frac{at}{2}J+\frac{\Delta(t+2)}8p_X
                           +\frac{\zeta}{2}q_X\right]\\
&+\frac{a(t-1)}2J^2
+\left[\frac\Delta2+\frac{(1-12\omega)t}{8}\right]Jp_X
+\frac{\zeta}{2}Jq_X\\
&+\frac{a\Delta t}{4}p_X^2-a\zeta p_Xq_X+\frac a2q_X^2
\bigg\}.
\end{aligned}
\tag{5}
$$

同时原三次型仍为

$$
P_a(X)=a p_X(3J^2+\Delta p_X^2-3q_X^2).
\tag{6}
$$

例如 (5) 在 $t=0$ 时即给前篇的完整 $CD=0$ 二次型；但本篇保 $t$ 任意，不借该已闭分支作定义。

式 (5) 的原来源是先将四 mean 的普通标签用于边恢复，再在首一 (2) 下短除；未取商误差按相应多项式差商乘回四个 mean。没有以某个错误 singleton mean 替代原矩，也没有删除 $\tau(XDX)$ 中的任一项。

## 3. 完整四节点的两参数表

记

$$
H=6\omega v-1,\qquad Y=3av,
$$

$$
D_0=6\omega v-\frac{v+1}{2},\qquad
X_*=a[(3+4\omega)v-1],
$$

$$
k_\pm=a(v+1)\pm\zeta.
\tag{7}
$$

直接将原四行 $G_i$ 代入 (5)、(6)，得到

$$
\begin{aligned}
P_A&=\frac{a\Delta x^3}{8}(H+Y),&
N_A&=\frac{a\Delta x^3}{16}(D_0+X_*),\\
P_B&=-\frac{a\Delta x^3}{8}(H-Y),&
N_B&=-\frac{a\Delta x^3}{16}(D_0-X_*).
\end{aligned}
\tag{8}
$$

另两行完整为

$$
P_C=\frac{a\Delta x^3}{32}
 k_+(4k_+^2+3\Delta v),
\qquad
P_D=\frac{a\Delta x^3}{32}
 k_-(4k_-^2+3\Delta v),
$$

$$
N_C=\frac{a\Delta x^3}{64}
 [8avk_+^2+\Delta(3v+1)k_+-2a\Delta v],
$$

$$
N_D=\frac{a\Delta x^3}{64}
 [8avk_-^2+\Delta(3v+1)k_--2a\Delta v].
\tag{9}
$$

这里 $k_\pm$ 是同一个首一环境 (2) 的两个共轭表达式，不分别选根。

为检查 (9) 的降次，$C$ 行的真实中心坐标为

$$
J_C=\frac{x\Delta(v+1)}8,\quad
p_C=\frac{xk_+}{2},\quad
q_C=\frac{x\Delta(v-1)}8,\quad
\mu_C=x\left[ak_+-\frac{\Delta(v-1)}8\right].
$$

在 (5) 中 $\mu_C$ 的方括号化为
$\Delta v k_+/8$。将 $\mu_C$ 展开并合并其余项，完整得到

$$
\frac{N_C}{ax^3}
=\frac{a\Delta v k_+^2}{8}
 +\frac{\Delta^2(3v+1)k_+}{64}-\frac{a\Delta^2v}{32},
$$

这恰是 (9)。$D$ 行通过交换同权标签 $C,D$ 得到，保全部 $\zeta$ 重根。

原节点仍须施加

$$
C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2.
\tag{10}
$$

因 $U_i,m$ 为单位，全部 $P_i,N_i$ 均为原商单位。所以 (8) 的四括号，以及 (9) 的全部实际相应乘积，都只以真节点值的像付款。例如

$$
D_*=(D_0+X_*)(D_0-X_*)=D_0^2-X_*^2
\tag{11}
$$

为单位。本文不反演 $X_*$、$H$、$\zeta$ 或任何未知纯参数范数。

## 4. 一个含全部原乘子的 $D_0$ 单位证书

保持完整原定义

$$
Z_i=U_iH_i-mC_i=U_iN_i-mP_i,
$$

$$
F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i=N_i^3+m^3P_i^2.
\tag{12}
$$

于是同一点的普通组合

$$
T_{AB}=P_A^2F_B-P_B^2F_A
=P_A^2N_B^3-P_B^2N_A^3
\tag{13}
$$

有原四个 $A,B$ 节点值来源。令 $c=a\Delta x^3$，由 (8)

$$
S=(H+Y)^2(D_0-X_*)^3+(H-Y)^2(D_0+X_*)^3
=-\frac{2^{18}}{c^5}T_{AB}.
\tag{14}
$$

这是同一原 $m$ 的消去；没有拼接不同时点的立方根。

定义

$$
\mathcal A=(H^2+Y^2)(D_0^2+3X_*^2)-6HYX_*D_0.
$$

普通偶部展开给

$$
S=2D_0\mathcal A-4HYX_*^3,\qquad
H=D_0+\frac{v-1}{2}.
\tag{15}
$$

以 (11)，再定义

$$
\mathcal B=\mathcal A X_*-2YX_*^4
 -(v-1)YD_0(D_0^2-2D_*).
$$

则下列是完整未取商多项式身份：

$$
2(v-1)Y D_*^2=2D_0\mathcal B-X_*S.
\tag{16}
$$

核对只需
$X_*^4-D_0^2(D_0^2-2D_*)=D_*^2$。
式 (16) 左边由此前两个整面付款的 $v,v-1$、旧 $a$ 和真节点像 $D_*$ 为单位。代入 (14) 后，在完整原条件商中即得

$$
D_0\,
 \frac{\mathcal B}{(v-1)Y D_*^2}=1.
\tag{17}
$$

这是真正普通原单位证书，含所有 $T_{AB}$ 误差来源；证明没有为处理 $D_0=0$ 而暗倒 $X_*$。

## 5. 原邻值和的直接付款

由 (8) 与 (17)，

$$
N_A-N_B=\frac{a\Delta x^3}{8}D_0
\tag{18}
$$

为单位。原 $H_A-H_B$ 给

$$
m(U_A^2-U_B^2)
=H_A-H_B-(N_A-N_B).
\tag{19}
$$

故 $U_A^2-U_B^2$ 在原商中为单位，进而两个实际因子

$$
U_A-U_B,\qquad U_A+U_B
\tag{20}
$$

都为单位。前者与此前线性五次极式付款一致；后者是本篇新增结论。它是由完整原 $H_i=N_i+mU_i^2$ 推出的，若删除 $mU_i^2$ 就不能得到此结论。

## 6. 精确范围与下一接口

(2)、(8)、(9) 将全部原八个节点值写在真正的两参数 $(a,v)$ 与一个完整首一二次环境内；$x$ 仍是原边尺度。它们保 $\zeta=0$、全部未知四条 cross 边、$H=0$ 与 $X_*=0$。本篇没有给这些头单位，也不把该必要环境当整个物理临界商有限或自由。

全部原零节点矩、四个活动 mean、其余节点、完整十一 $H$ 系数、十六最高系数及五列真实物理条件仍须同时施加。本文的新增原闭面是 $D_0=0$，新增几何单位是 $U_A+U_B$。不存在数学程序运行、pilot、旧尾续算或重试。
