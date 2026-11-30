# R150：唯一 2+2 四邻图的原零点切向差单位与保全部两根的完整 P/N 模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：完整纯证明；没有数学程序执行。六来源 FIRST 的真实失败与全部未返尾保持原样，本篇不续其 FA1 gcd、普通总返回或纯 D 覆盖。

未刊草稿范围更正：9ee5c81886dffe947636c2a4d576a905867a3a2f 错把 3830 的 U0 分量内同块差单位用于一般图，现撤回该引用及单独 ξ、y 全局单位的说法。本稿从完整原零点条件重新给 E 的全局普通单位证书，并保 ξ=0、y=0 两面。3830 的准确旧路径是 R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-same-block-neighbor-difference-units.md，blob 5fa77683079b0d309d2bc44982b5433b20e27726；其 U0 范围不外推。

## 1. 原范围及本篇新增的对象

仍在四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权原图。记

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
\tag{1}
$$

所有四权及 $A,B,B-A$ 均为已付原单位。其中 $B-A$ 的付款来自七个半权分支分离，不能移到两可约权族。本篇只使用真正全图已付的

$$
m,\quad U_A,U_B,U_C,U_D,\quad A,\quad B,\quad B-A\in R^\times.
\tag{2}
$$

任何同块或跨块 U 差均不在 (2) 中；它们的零面全部保留。

使用已刊一般四 mean 与完整 weighted trace 恢复。以下 $G$ 均指按真实单位 $g$ 归一的同一个活动 Gram，$u_i=U_i/g$、$M=m/g$；M 与全部 $u_i$ 已付。令

$$
\tau Z=\sum_i a_i Z_i,\qquad
\mathcal D=G\operatorname{diag}(a_i),\qquad
\boldsymbol d=\mathcal D1,\qquad f=\tau\boldsymbol d/2.
\tag{3}
$$

原完整三次和二次仍为

$$
P(Z)=\frac{\tau Z^3}{2}-\frac{3\tau Z\,\tau Z^2}{2}+(\tau Z)^3,
$$

$$
N(Z)=\frac{\tau[(\boldsymbol d-f)Z^2]}2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2
+\frac{\tau(Z\mathcal DZ)}4.
\tag{4}
$$

本篇先由真正原零点 $P(u)$ 支付一个新的切向差，再把原零点定义、二三矩与 $N(u)$ 精确改写成一个保全部两根的模型。四个活动节点 C/H、完整 H 的十一系数、最高 P 的全部系数以及原极式和支撑关联均继续保留。这里只改变该零点子系统的坐标和生成元。

## 2. 原零点坐标及其定义误差

取真实四基

$$
1=(1,1,1,1),\quad q=(1,1,-1,-1),\quad
e_A=(b,-a,0,0),\quad e_B=(0,0,d_{\rm wt},-c).
$$

令

$$
v=\frac{u}{2M}=\lambda_0\,1+\mu_0 q+\xi e_A+y e_B.
\tag{5}
$$

下标 0 用于避免把 $\lambda_0,\mu_0$ 与其他支的谱参数混同。由四基的真实坐标，

$$
\lambda_0=\tau v,\qquad
\xi=2(v_A-v_B)=\frac{u_A-u_B}{M},\qquad
y=2(v_C-v_D)=\frac{u_C-u_D}{M}.
\tag{6}
$$

式 (6) 本身不支付 $\xi$ 或 $y$。后文只证明它们生成单位理想，分别在两个开图内使用相应倒数。

如暂添独立 M，保定义误差

$$
J_0=\tau u-M,\qquad
\lambda_0-\frac12=\frac{J_0}{2M}.
\tag{7}
$$

采用与已刊六节点标量稿一致的辅助零点量

$$
E_w=\tau u^2-2M^2,\qquad
P_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3,\qquad
N_w=N(u).
\tag{8}
$$

这里 $\tau u^2$ 表示逐坐标平方后取迹。真正不添 M 的原式与 (8) 的准确差为

$$
[\tau u^2-2(\tau u)^2]-E_w=-2J_0(\tau u+M),
$$

$$
P(u)-P_w=J_0\,\mathcal J_P,\qquad
\mathcal J_P=(\tau u)^2+M\tau u+M^2-\frac32\tau u^2.
\tag{9}
$$

于是后文给出的 $J_0,E_w,P_w,N_w$ 普通来源，完整回到未添 M 的原条件；不把沿定义商成立的等式误标为未取商恒等式。

四基直接给

$$
\tau q^2=1,\quad \tau e_A^2=A/2,\quad \tau e_B^2=B/2,
$$

$$
\tau e_A^3=Ah/2,\qquad \tau e_B^3=Bk/2.
$$

由于 P 对共同平移不变，完整展开恰为

$$
\boxed{
4P(v)=3\mu_0(A\xi^2-By^2)+Ah\xi^3+Bky^3.
}
\tag{10}
$$

式 (10) 不要求 $J_0=0$。

## 3. 新的切向差是原单位：一条完整普通证书

定义

$$
E=A\xi^2-By^2,\qquad J=h\xi-ky.
\tag{11}
$$

由 (1)，

$$
h^2=\frac14-4A,\qquad k^2=\frac14-4B.
\tag{12}
$$

先用两个逐项恒等式：

$$
Ah\xi^3+Bky^3=h\xi E+By^2(h\xi+ky),
$$

$$
4A(h\xi+ky)J-4h^2E=(B-A)y^2.
\tag{13}
$$

把第一式代 (10)，再把第二式乘 $By^2$，得完整普通式

$$
\boxed{
16AJ\,P(v)
-4\{AJ(3\mu_0+h\xi)+Bh^2y^2\}E
=B(B-A)y^4.
}
\tag{14}
$$

不能把 (14) 的右端直接称为全图单位，因为 y 尚未付清。其块交换式是

$$
-16BJ\,P(v)
+4\{BJ(3\mu_0-ky)+Ak^2\xi^2\}E
=A(A-B)\xi^4.
\tag{14a}
$$

所以仅除旧单位 $AB(B-A)$，已经有明确普通表示

$$
\xi^4=I_\xi P(v)+J_\xi E,\qquad
y^4=I_yP(v)+J_yE,
\tag{14b}
$$

其中四个乘子由 (14)、(14a) 的显示系数直接给出，不反 ξ 或 y。

现令 $U_*=v_Av_C$；由全部四邻条件，$U_*$ 为原单位。置

$$
L_\xi=\frac{A\xi}{2}+b(\lambda_0-\mu_0)+bd_{\rm wt}y,\qquad
L_y=\frac{By}{2}+d_{\rm wt}(\lambda_0+\mu_0),
$$

$$
V_*=\xi L_\xi+yL_y.
$$

将 $v_A=\lambda_0+\mu_0+b\xi$、$v_C=\lambda_0-\mu_0+d_{\rm wt}y$ 与原第二矩直接乘开，得到未取商普通身份

$$
\boxed{
V_*-U_*=\frac{E_w}{4M^2}
-\frac{J_0}{M}\left(\lambda_0+\frac12\right).
}
\tag{14c}
$$

这先准确支付零点子系统中的理想 $(\xi,y)$，而不支付两个单独元素。为了同时给 E 的全厚度普通证书，定义两个固定有限和

$$
T_\xi=\sum_{i=4}^{7}\binom7i
\xi^{i-4}y^{7-i}L_\xi^iL_y^{7-i},
$$

$$
T_y=\sum_{i=0}^{3}\binom7i
\xi^iy^{3-i}L_\xi^iL_y^{7-i}.
$$

完整二项式展开给

$$
V_*^7=\xi^4T_\xi+y^4T_y.
\tag{14d}
$$

再用普通差幂式

$$
U_*^7=V_*^7-(V_*-U_*)
\sum_{j=0}^{6}V_*^{6-j}U_*^j.
\tag{14e}
$$

把 (14b)、(14c) 代回 (14d)–(14e)，就得到字面原单位 $U_*^7$ 关于 $E,P(v),E_w,J_0$ 的完整普通表示。齐次性和 (9) 又给

$$
P(v)=\frac{P_w+J_0\mathcal J_P}{8M^3}.
\tag{15}
$$

因此

$$
U_*^7\in\langle E,P_w,E_w,J_0\rangle,\qquad
\boxed{E\in(R/\langle P_w,E_w,J_0\rangle)^\times.}
\tag{16}
$$

这里 E 的付款使用了真正第二矩；不能弱化成只由原 Pw 单式付款。所有乘子是 (14)–(15) 所列的固定有限表达，未用根理想或只对几何点论证。ξ、y 的个别零面仍保留。

证明不需要先反 $J,h,k,\mu_0$，也没有选两个二次方向中的某一个。回到未归一尺度，等价的新单位是

$$
A(U_A-U_B)^2-B(U_C-U_D)^2.
\tag{17}
$$

确切地说，(17) 等于 $m^2 E$。本篇没有宣称任何其他跨块 U 差为单位。

几何上，零点在中心三次的两个节点切向方向 $A\xi^2=By^2$ 上的整个交集已由原第二矩、Pw 与 (14)–(15) 排除。由 E 本身也再次得到 $(\xi,y)=R$；因此 ξ 开图与 y 开图覆盖整个原图，但两张图各自的补面不能删除。

## 4. 完整 N 在同一四基上的所有系数

为使后面的 Nzero 运输自含，列出完整二次型。已刊四 mean 恢复给

$$
G_{AB}=\frac{t+1}{A},\qquad
G_{CD}=\frac{t-1}{B},
$$

$$
G_{\text{cross}}=\mathcal P+\mathcal Q e_A+\mathcal R e_B+16z\,e_Ae_B.
\tag{18}
$$

这只是原四条 cross 边的统一表示。这里 $t,z,\mathcal P,\mathcal Q,\mathcal R$ 都是原恢复量，不新增一个自由 Gram。

真实 degree 向量写成

$$
\boldsymbol d=2f\,1+4q+\xi_Ae_A+\xi_Be_B,
$$

$$
f=2t+\mathcal P/4,\qquad
\xi_A=\frac{2(t+1)h}{A}+\frac{\mathcal Q}{2},\qquad
\xi_B=\frac{2(t-1)k}{B}+\frac{\mathcal R}{2}.
\tag{19}
$$

定义下列实际系数：

$$
a_N=A\xi_A/8,\qquad b_N=B\xi_B/8,
$$

$$
c_N=a_N+\frac{(t+1)h}{2},\qquad
d_N=-b_N-\frac{(t-1)k}{2},
$$

$$
e_N=\frac{A(\mathcal P+8)}{16}+2ha_N,\qquad
g_N=\frac{B(\mathcal P-8)}{16}+2kb_N,\qquad
f_N=ABz.
\tag{20}
$$

则 (4) 在 $(1,q,e_A,e_B)$ 基上的真对称矩阵为

$$
\boxed{
\begin{pmatrix}
0&1&a_N&b_N\\
1&2t&c_N&d_N\\
a_N&c_N&e_N&f_N\\
b_N&d_N&f_N&g_N
\end{pmatrix}.
}
\tag{21}
$$

这里“矩阵”按对称双线性极化 $B_N(Z,Z)=N(Z)$ 理解，所以不同坐标的多项式系数是矩阵项的两倍。

以下给足核对全部项的原迹来源。由 (4)，

$$
N(1)=0,\qquad
B_N(1,Z)=\tau[(\boldsymbol d-2f)Z]/4.
$$

这给第一行。又

$$
\tau(q\mathcal Dq)=4t-\mathcal P/2
$$

给 $N(q)=2t$。两 mixed 项用

$$
\tau(e_A\mathcal Dq)=(t+1)h-A\mathcal Q/4,
$$

$$
\tau(e_B\mathcal Dq)=B\mathcal R/4-(t-1)k
$$

分别给 $c_N,d_N$。最后

$$
\tau(e_A\mathcal De_A)=-2A(t+1),\qquad
\tau(e_B\mathcal De_B)=-2B(t-1),
$$

$$
\tau(e_A\mathcal De_B)=4ABz
$$

与 (19) 给 $e_N,g_N,f_N$。这些身份都是同一个原 G 的实际矩阵乘法，没有取一个 N 的低次截断来代替完整值。

特别，首二阶块行列式为 $-1$。如果需要消去这两坐标，其精确 Schur 余二元为

$$
\begin{aligned}
\mathscr E&=e_N+2ta_N^2-2a_Nc_N,\\
\mathscr F&=f_N+2ta_Nb_N-a_Nd_N-b_Nc_N,\\
\mathscr G&=g_N+2tb_N^2-2b_Nd_N.
\end{aligned}
\tag{22}
$$

这里只付首二阶块，不反 $\mathscr E,\mathscr F,\mathscr G$ 或 $\mathscr E\mathscr G-\mathscr F^2$。它们全部零面继续保留。

## 5. 零点三次的线性恢复与真正二次环境

先在 $y\in R^\times$ 的开图上置

$$
\zeta=\xi/y,\qquad
C=A\zeta^2-B,\qquad K=Ah\zeta^3+Bk.
\tag{23}
$$

式 (16) 给 $C=E/y^2$ 为单位。ζ 可以为零；该面恰是本图中 ξ=0 的完整退化面。定义

$$
L_P=3C\mu_0+yK.
\tag{24}
$$

原最高式的准确运输为

$$
\boxed{y^2L_P=4P(v).}
\tag{25}
$$

所以仅使用已付 $3C$，

$$
\mu_0=-\frac{K}{3C}\,y+\frac{L_P}{3C}.
\tag{26}
$$

没有反 $K$。

记

$$
Q_0=\mu_0^2+\frac{y^2(A\zeta^2+B)}2-\frac14.
\tag{27}
$$

由 (5)、(7)、(8)，其未取定义商的准确来源为

$$
\boxed{
Q_0=\frac{E_w}{4M^2}
-\frac{J_0}{2M}\left(\lambda_0+\frac12\right).
}
\tag{28}
$$

定义次数至多六的完整多项式和二次式

$$
T_\zeta=4K^2+18C^2(A\zeta^2+B),\qquad
q_y=T_\zeta y^2-9C^2.
\tag{29}
$$

其全部系数也可直接写为

$$
\begin{aligned}
T_\zeta={}&A^2(1+2A)\zeta^6-18A^2B\zeta^4
+8ABhk\zeta^3\\
&-18AB^2\zeta^2+B^2(1+2B).
\end{aligned}
\tag{29a}
$$

$\zeta^4$ 系数为旧单位，但最高系数 $1+2A$ 仍可为零；本篇没有反该最高系数或其交换像 $1+2B$。

逐项平方差给完整普通身份

$$
\boxed{
q_y=36C^2Q_0+4(Ky-3C\mu_0)L_P.
}
\tag{30}
$$

因此原零点二三矩给 $q_y=0$，而且

$$
T_\zeta\frac{y^2}{9C^2}=1+\frac{q_y}{9C^2}
\tag{31}
$$

准确支付 $T_\zeta$。这项支付发生在原零点子系统中；不把 $T_\zeta$ 当成未施这些条件的裸参数环的先验单位。

在已声明原单位局部化后，可取完整首一二次环境

$$
\mathcal B
=R[\zeta,C^{-1},T_\zeta^{-1}][y]\big/
\left(y^2-\frac{9C^2}{T_\zeta}\right).
\tag{32}
$$

这里 R 是原权和已恢复 Gram 的准确基环。尚未施其余原条件时，(32) 对该基环真自由二元，基 $1,y$。两个根全部保留。其 $y$ 自带普通逆

$$
y^{-1}=\frac{T_\zeta y}{9C^2}.
\tag{33}
$$

故该二次环境是 étale 的；没有选一个符号或嵌入。之后完整节点、H/P 系数和真实单位像取商及局部化，不由 (32) 声称整个原图自由二元或固定有限。

## 6. 真 Nzero 的完整一次式与普通差商

将 (21) 的 $\lambda_0$ 先置 $1/2$，记所得完整值为 $N_0$。未取 $J_0$ 商时，

$$
\boxed{
N_0=\frac{N_w}{4M^2}
-\frac{J_0}{M}(\mu_0+a_N\xi+b_Ny).
}
\tag{34}
$$

明确地，

$$
\begin{aligned}
N_0={}&\mu_0+a_N\xi+b_Ny+2t\mu_0^2
+2c_N\mu_0\xi+2d_N\mu_0y\\
&+e_N\xi^2+2f_N\xi y+g_Ny^2.
\end{aligned}
\tag{35}
$$

定义不取未知头逆的两个多项式

$$
Z_1=-K+3C(a_N\zeta+b_N),
$$

$$
Z_2=2tK^2-6CK(c_N\zeta+d_N)
+9C^2(e_N\zeta^2+2f_N\zeta+g_N).
\tag{36}
$$

它们的 $\zeta$ 次数分别至多 3、6。定义

$$
L_N=3CZ_1+yZ_2,
$$

$$
R_N=3C+6tC\mu_0-2tKy+6Cy(c_N\zeta+d_N).
\tag{37}
$$

由 (35) 关于 $\mu_0$ 的准确平方差，得到

$$
\boxed{
9C^2N_0-yL_N=L_P R_N.
}
\tag{38}
$$

因此 $L_N$ 完整回到 $N_w,P_w,J_0$，而非只回到某一个低次 N 头。式 (38) 的系数没有反 $Z_1$ 或 $Z_2$；两者的共同零面也保留。

## 7. 精确双向原理想等式

在上面准确的原单位局部化环中，变量改变 $\xi=\zeta y$ 是可逆的。由 (25)、(28)、(30)、(34)、(38)，

$$
\boxed{
\langle J_0,P_w,E_w,N_w\rangle
=
\langle J_0,L_P,q_y,L_N\rangle.
}
\tag{39}
$$

双向均有普通来源：

- 左到右：用 (15)、(25) 得 $L_P$，用 (28)、(30) 得 $q_y$，再用 (34)、(38) 及该开图的 y 单位得 $L_N$。
- 右到左：$L_P$ 恢复 $\mu_0$，(30) 用 $36C^2$ 单位恢复 $Q_0$；(28) 恢复 $E_w$。(38) 用 $9C^2$ 单位恢复 $N_0$，再由 (34) 恢复 $N_w$；(15)、(25) 恢复 $P_w$。

式 (14)–(16)、(31) 分别提供 C 与 $T_\zeta$ 的原商单位证书，所以 (39) 的局部化没有删掉一个未经排除的原零面。两个二次根、原权环的非约化厚度、其余全部方程与实际原支撑均随普通理想等式运输。

消去线性 $J_0,L_P$ 后，本 y 开图的原零点子系统正是 (32) 上的一个完整一次式 $L_N$。ξ 开图由第 9 节的真实块交换完整覆盖；不遗漏 y=0。其余八个活动节点以

$$
u=2M\left\{\frac12\,1-\frac{Ky}{3C}q+\zeta y e_A+y e_B\right\}
\tag{40}
$$

代回，仍须保全部 $C_i,H_i$。若使用已刊同点立方尺度 $M^3+T_N/2$，也要保其全部三根；本篇没有另选 M。

## 8. 一个十二次普通必要式与完整二列呈示

这里只给新的纯结构，不执行消元。定义

$$
\mathcal F_\zeta=T_\zeta Z_1^2-Z_2^2,\qquad
\deg_\zeta\mathcal F_\zeta\le12.
\tag{41}
$$

下式逐项乘法成立：

$$
\boxed{
T_\zeta(3CZ_1-yZ_2)L_N+Z_2^2q_y
=9C^2\mathcal F_\zeta.
}
\tag{42}
$$

所以 (41) 是原四个零点条件的普通必要式。没有把它单独代替 $L_N$，也没有反其最高系数或要求其非恒零。

在真自由二元环境 (32) 中，理想 $(L_N)$ 作为基环模由 $L_N,yL_N$ 两列完整生成，矩阵是

$$
\begin{pmatrix}
3CZ_1&9C^2Z_2/T_\zeta\\
Z_2&3CZ_1
\end{pmatrix}.
\tag{43}
$$

因此该商的第零 Fitting 理想精确为

$$
\left(\frac{9C^2}{T_\zeta}\mathcal F_\zeta\right)
=(\mathcal F_\zeta).
\tag{44}
$$

这里只陈述这个明确二列模的 Fitting 理想；不将它等同于整个原临界商的消去理想，也不据此宣称全图有限或为空。若 $Z_1=Z_2=0$，(43) 就完整保留整个二元纤维。若 (41) 降次或恒零，也不删除该参数面。

## 9. 原块交换与剩余范围

交换两个真实活动块并保持孤立零点，零点坐标满足

$$
(A,B,h,k,\mu_0,\xi,y)\longmapsto
(B,A,k,h,-\mu_0,y,\xi).
$$

因此 y 开图交换为 ξ 开图。只在两图重叠 ξy 为单位时，才写

$$
\zeta\longmapsto\zeta^{-1},\qquad
C\longmapsto-C/\zeta^2,\qquad
K\longmapsto K/\zeta^3,\qquad
T_\zeta\longmapsto T_\zeta/\zeta^6.
\tag{45}
$$

特别新的原单位 E 只变号。ξ 开图有自己的坐标 $\zeta'=y/\xi$，并保 $\zeta'=0$，故完整包括原 y=0。重叠上 (29) 按单位倍回到同一二次模型，不选择两块之一的特殊根。采用既刊 $g\mapsto-g$ 的原归一块交换时，完整 N 变号；因此

$$
Z_1\longmapsto Z_1/\zeta^3,\qquad
Z_2\longmapsto-Z_2/\zeta^6,\qquad
L_N\longmapsto-L_N/\zeta^5,
$$

$$
\mathcal F_\zeta\longmapsto\mathcal F_\zeta/\zeta^{12}.
\tag{46}
$$

这些是重叠上的完整原标签运输，不是只比较两个必要多项式的根集。两开图确实覆盖全图，是由 (14c) 或已付 E 的普通单位理想保证，非由误用 3830 的单分量差单位保证。

新增结论为原单位 (14)–(17)、完整 N 矩阵 (21)、零点子系统的双向式 (39) 及保全部两根的呈示 (43)。尚未使用的活动节点、完整十一 H 和最高 P 系数、物理五次极式与所有剩余单位像始终保留。原物理 $f$、Schur 二元的行列式、$Z_1,Z_2$、十二次必要式的最高系数均未擅自支付。本篇没有运行任何数学源，也不替换、续算或修复已发生真实超时的六来源 FIRST。其六源定义和普通单源桥已经返回，FA1 联合 gcd 及其后普通总返回、纯 D 覆盖均未返回；这些实际边界保持原样。
