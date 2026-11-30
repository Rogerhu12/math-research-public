# unit211 一般 R 的完整原 N 与 mean：六个真实 Gram 数的普通逆、同一二次标量与十三条线性相容式

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行0次。** 本篇接一般 R 的完整十六最高系数 nilpolar 恢复，继续同一个真实固定 K、活动代数 $2\mathsf A+\mathsf B+\mathsf C$、光滑 $(1,4)$、单位点在曲线上、精确二重 ruling 图。原 $R=0,\infty$ 的已闭端面不被换坐标搬到一般 R；没有继续任何旧有限计算或冻结尾。

新结果有三部分：

1. 完整原二次型 N 对六个真实 Gram 数有一个只用旧 $d,b,c$ 单位的普通左逆；其像准确由三个显示的线性极化关系刻画。零总权和半权面都保留。
2. 四个活动 mean，包括双点的真实一次项，准确等于 N 在 Hermite 元与原 Gram 行之间的二阶极化。它们不是在外部 R 新加的 mean。
3. 真正九维二次乘法有一个保整个 H 的普通分裂。结合最高梯度已恢复的迹，全部 N 和四个活动 mean 可以放在同一个二次标量的十三条线性式中；还须保真实零点第二矩和完整二次余式。这十三式的前九个标量头有一个明确单位组合，因而不需要倒任何未知单头。

最后给出新的实际几何必要单位：最高几何三次在真实平方零方向的 Hessian 行列式是单位，且有显示的普通付款式。本文没有据这些条件宣称一般 R 图为空。

## 1. 同一个物理图、尺度与来源

主要来源如下。

- [一般 R 的十六最高系数及 nilpolar 恢复](R150-appendix-unit211-general-R-complete-sixteen-highest-original-nilpolar-trace-recovery-and-six-geometric-equations.md)，发表 copy blob **b67633c1e975b6513a2d65d672b9f12d56ea3158**，main **884b160f65220581626515183e3e54e8e5d11f89**。其全部 ordinary 恢复差和换图误差继续保留。
- 《unit211 真实物理曲线上的完整最高、二阶梯度：Hermite余式与十七个商系数》，blob **e0aecf8e987eebcf2de25d7df242d0685a0ce2c7**，§3(9)–(12) 给本篇完整 N 与全部十一系数的原来源。
- 《unit211 真实物理层的完整六均值梯度与十七个 Hermite 商系数》，准确完整 blob **e335e14741b31331dc08085f895b28ba92943d6b**；其 §2(6)–(10)、§3(15)–(16)、§4(17)–(21) 给真 mean、真实五列左逆和两方向原返回。
- [同根三次与完整 P/N](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，blob **3da43c8664ddb71b8362c3e689d868a55fec0ae6**。
- [第二原中心与整个相位恢复](R150-appendix-unit211-one-four-double-contact-second-original-center-phase-descent-and-third-contact-position-model.md)，blob **c43abc1d8415df4ab1ca01ef0589f3000767de85**。

所有式子在原参数环及其已付单位局部化中成立，底环可非约化、不整、非平坦。

沿前篇的真实 Hermite 基
$$
1,\quad n=n_{\mathsf A},\quad e_B,\quad e_C,\qquad e_A=1-e_B-e_C
$$
工作；这里 1 始终是全局单位 $e_A+e_B+e_C$。有
$$
n^2=ne_B=ne_C=e_Be_C=0,\quad
e_B^2=e_B,\quad e_C^2=e_C.
\tag{1}
$$
迹为
$$
\tau(v)=a\,v(\mathsf A)+d\,v'(\mathsf A)
+b\,v(\mathsf B)+c\,v(\mathsf C),\qquad a+b+c=1.
\tag{2}
$$
$d,b,c$ 为原单位；$a$、$1-2b$、$1-2c$ 均不反演。

实际六维列仍是 $w(T)=u(T)/L(T)$，双点导数为完整 $\partial_Tw(\mathsf A)$，包含 $L'$。令
$$
q(z;T)=w(T)^{\mathsf T}Ku(z),\qquad
U(z)=k(z,Z),\qquad \rho=\nu_Z/2,
$$
$$
U_{\rm act}=q(Z;\cdot),\qquad m=\tau(U_{\rm act}).
\tag{3}
$$
本篇不把零列预先乘立方尺度。以这个规范，完整原梯度正是
$$
\mathscr P(z)=P_\tau(q(z))+\rho U(z)^3,\qquad
\mathscr N(z)=N_\tau(q(z))+\rho m U(z)^2.
\tag{4}
$$
确切地，原尺度 $\gamma_Z^3=\rho$ 下 $U_{\rm old}=\gamma_ZU$、$m_{\rm old}=\gamma_Zm$，所以旧 $m_{\rm old}U_{\rm old}^2$ 正好是 (4) 的 $\rho mU^2$。在当前 exact e2 图，旧 $m_{\rm old}$ 已付单位，故 m 也是单位；不从本篇迁移到未说明的其它图。

前篇已由完整十六最高系数唯一恢复 $a,d,b,c,\rho$。本篇可以先保这些原变量；使用恢复值时，每个差仍按前篇有限差幂回最高原理想。以下几何数据始终包含同一原 K、实际位置、活动 L 值及真实 germ，不引入自由对称矩阵。

## 2. 六个真实 Gram 数与完整 N

原核在曲线对角线上恒为零。因而在实际 value/derivative/B/C 坐标中，Gram 矩阵准确为
$$
G=
\begin{pmatrix}
0&0&p&q\\
0&r&s&t\\
p&s&0&l\\
q&t&l&0
\end{pmatrix}.
\tag{5}
$$
$p,q,r,s,t,l$ 都是同一原列的实际配对。特别 r 可以为零；本篇不反 p、q、r、s、t 或 l。

定义原算子
$$
(Dv)(S)=\tau_T\bigl(G(S,T)v(T)\bigr),\qquad
\mathbf d=D1,\qquad f=\tau(\mathbf d)/2.
\tag{6}
$$
为避免与迹导数权 d 混淆，原 mean 向量始终写作 $\mathbf d$。记
$$
u=\mathbf d(\mathsf A),\quad v=\mathbf d'(\mathsf A),\quad
x=\mathbf d(\mathsf B),\quad y=\mathbf d(\mathsf C).
$$
直接由 (2)、(5) 得
$$
\boxed{
u=bp+cq,\quad
v=dr+bs+ct,\quad
x=ap+ds+cl,\quad
y=aq+dt+bl,
}
\tag{7}
$$
$$
2f=au+dv+bx+cy.
\tag{8}
$$
字母 v 在 (7)–(8) 只表示 $\mathbf d$ 的一次系数；一般活动元另写 h、j。

使用全部原式
$$
N(h)=\frac12\tau((\mathbf d-f1)h^2)
-\tau(h)\tau(\mathbf dh)+f\tau(h)^2+\frac14\tau(hDh).
\tag{9}
$$
令 $\mathsf B_N(h,j)=D^2N[h,j]$，不除以2。普通展开给
$$
\begin{aligned}
\mathsf B_N(h,j)={}&
\tau((\mathbf d-f1)hj)
-\tau(h)\tau(\mathbf dj)-\tau(j)\tau(\mathbf dh)\\
&+2f\tau(h)\tau(j)+\frac12\tau(hDj).
\end{aligned}
\tag{10}
$$
末项用了 D 对 Frobenius 配对自伴，不能删去。还有
$$
N(1)=0,\qquad
\mathsf B_N(1,h)=\frac12\tau(\mathbf dh)-f\tau(h).
\tag{11}
$$
这些身份不要求 mean 已为零。

对任一二次型 V 满足 $V(1)=0$，取其九个完整坐标
$$
\begin{array}{lll}
A_V=V(n),&
H_V=\mathsf B_V(1,n),&
J_B(V)=\mathsf B_V(1,e_B),\\
J_C(V)=\mathsf B_V(1,e_C),&
X_B(V)=\mathsf B_V(n,e_B),&
X_C(V)=\mathsf B_V(n,e_C),\\
Y(V)=\mathsf B_V(e_B,e_C),&
V_B=V(e_B),&
V_C=V(e_C).
\end{array}
\tag{12}
$$
它们是二次型空间 $V(1)=0$ 的九个普通坐标。对真实 N，(9)–(10) 精确成为
$$
\boxed{
\begin{aligned}
A_N&=d^2(f-u),& H_N&=\frac d2(u-2f),\\
J_B(N)&=\frac b2(x-2f),&
J_C(N)&=\frac c2(y-2f),\\
X_B(N)&=db(2f-x-u+p/2),&
X_C(N)&=dc(2f-y-u+q/2),\\
Y(N)&=bc(2f-x-y+l/2),\\
N_B&=b(1/2-b)(x-f),&
N_C&=c(1/2-c)(y-f).
\end{aligned}}
\tag{13}
$$
例如 $Dn=d(0,0,p,q)$、$De_B=b(p,s,0,l)$，直接返回 (13) 的混合项。$N_B$ 在这里是 $N(e_B)$，不是原节点值 $N(g_B)$。

## 3. N 的完整普通左逆与三个线性相容式

对任意上述 V，按固定顺序定义
$$
\begin{aligned}
f_V&=-A_V/d^2-2H_V/d,&
u_V&=-2A_V/d^2-2H_V/d,\\
x_V&=2f_V+2J_B(V)/b,&
y_V&=2f_V+2J_C(V)/c,\\
p_V&=2X_B(V)/(db)+2(x_V+u_V-2f_V),\\
q_V&=(u_V-bp_V)/c,\\
l_V&=2Y(V)/(bc)+2(x_V+y_V-2f_V),\\
v_V&=(2f_V-au_V-bx_V-cy_V)/d,\\
s_V&=(x_V-ap_V-cl_V)/d,&
t_V&=(y_V-aq_V-bl_V)/d,\\
r_V&=(v_V-bs_V-ct_V)/d.
\end{aligned}
\tag{14}
$$
每个表达式都线性依赖 V。关键是 $q_V$ 使用真实 $u=bp+cq$；不把尚待检验的 $X_C(V)$ 当成另一条自由定义。

记
$$
\mathcal R(V)=(p_V,q_V,r_V,s_V,t_V,l_V).
$$
它只反旧 $d,b,c$。由 (13)–(14)，对任一 (5) 的真实矩阵，
$$
\boxed{\mathcal R(N_G)=G.}
\tag{15}
$$
右侧表示六个独立 Gram 数，非矩阵求逆。

定义三个线性形式
$$
\boxed{
\begin{aligned}
T_B(V)&=V_B-(1-2b)J_B(V)-b(1/2-b)f_V,\\
T_C(V)&=V_C-(1-2c)J_C(V)-c(1/2-c)f_V,\\
T_\Sigma(V)&=(2a-1)(A_V+dH_V)
+2d^2(J_B(V)+J_C(V))+d(X_B(V)+X_C(V)).
\end{aligned}}
\tag{16}
$$
对真实 N，全部为0。最后一式在不先代 $u=bp+cq$ 时，准确等于
$$
\frac{d^2}{2}(bp+cq-u),
\tag{17}
$$
所以它的源是实际 mean 向量定义，而非一个新增假设。

更强地，对形式活动元
$$
h=z_0\,1+z_n n+z_Be_B+z_Ce_C
$$
有完整未取商误差
$$
\boxed{
V(h)-N_{\mathcal R(V)}(h)
=T_B(V)z_B^2+T_C(V)z_C^2+\frac{T_\Sigma(V)}d z_nz_C.
}
\tag{18}
$$
证明只需逐项比较九坐标：$A,H,J_B,J_C,X_B,Y$ 按 (14) 原样恢复；$X_C$ 的误差是 $T_\Sigma/d$；两平方误差分别是 $T_B,T_C$。因此没有遗漏半权或零首项。

对于固定的实际六数 $G_{\rm phys}$，令 $\Delta=N_{G_{\rm phys}}-V$。从 (15)、(18) 得准确普通理想等式
$$
\boxed{
([\Delta])=
\bigl(T_B(V),T_C(V),T_\Sigma(V),
G_{\rm phys}-\mathcal R(V)\bigr).
}
\tag{19}
$$
右侧后三字母表示六个实际 Gram 差。一个方向由 $\mathcal R$ 和 (16) 作用于 $\Delta$ 给出；反向用 N 对 G 的线性和 (18) 给出。全部分母只是 $d,b,c$ 的正幂，可以一次普通清除。这里始终比较同一物理 G，没有让其六个数脱离固定 K。

## 4. 四个真实 mean 的二次极化身份

原活动 mean 为
$$
E(S)=\tau_T(G(S,T)^2)-2(D\mathbf d)(S)
-2\mathbf d(S)^2+4f\mathbf d(S).
\tag{20}
$$
写 $E_0,E_1,E_B,E_C$，其中 $E_1$ 是双点的真实一阶系数。

四个原行在 Hermite 基中的准确表示为
$$
\begin{aligned}
g_A&=pe_B+qe_C,\\
g_1&=rn+se_B+te_C,\\
g_B&=p1+sn-pe_B+(l-p)e_C,\\
g_C&=q1+tn+(l-q)e_B-qe_C.
\end{aligned}
\tag{21}
$$
完整身份是
$$
\boxed{
\begin{aligned}
E_0&=\frac2d\,\mathsf B_N(n,g_A),\\
E_1&=\frac2d\bigl(\mathsf B_N(e_A,g_A)+\mathsf B_N(n,g_1)\bigr)
-\frac ad E_0,\\
E_B&=\frac2b\,\mathsf B_N(e_B,g_B),\\
E_C&=\frac2c\,\mathsf B_N(e_C,g_C).
\end{aligned}}
\tag{22}
$$
这四式在任何满足 (5) 的真实 dual-Gram 数据上成立，不先使用 $E=0$。

为核双点交叉项，令
$$
e_0=bp^2+cq^2,\qquad e_1=2(bps+cqt).
$$
则
$$
\begin{aligned}
(D\mathbf d)_0&=bpx+cqy,\\
(D\mathbf d)_1&=dru+bsx+cty,\\
(D\mathbf d)_B&=apu+d(su+pv)+cly,\\
(D\mathbf d)_C&=aqu+d(tu+qv)+blx.
\end{aligned}
\tag{23}
$$
由 (10) 分别得
$$
\mathsf B_N(e_A,g_A)
=\frac a2E_0+d(e_1/4-uv),
$$
$$
\mathsf B_N(n,g_1)
=d(e_1/4-(D\mathbf d)_1-uv+2fv).
\tag{24}
$$
相加正是 $(aE_0+dE_1)/2$。这展示 (22) 的一次来源，不把 $g_1$ 改成一个简单点平方。

简单节点的证明同样完整：$g_B(B)=0$，故 (10) 的第一项为0；其余三部分正好是
$$
-b(D\mathbf d)_B-bx^2+2fbx+\frac b2\tau(g_B^2)=\frac b2E_B.
$$
C 点相同。

若将 N 换成任意 V，(22) 右边的误差是 $\mathsf B_{N-V}$ 在所显示真实元上的值。因此每个误差都是 $[N-V]$ 的普通线性组合，并由 (19) 回到那九个原相容式。

零点 mean 仍须另保。以 (3) 的不带立方尺度规范，记
$$
E_Z=\tau(U_{\rm act}^2)-2m^2.
\tag{25}
$$
旧完整六 mean 向量准确变成
$$
\frac13K^{-1}\nabla_y\mathcal Q_3
=\frac{\tau(E)}8\,y-\frac14\tau(wE)-\frac{\rho}2E_Zu(Z).
\tag{26}
$$
这里 $y=\tau(w)$ 是同一物理一阶矩。为显示一般导数权 $d$ 下的普通反向，置 $h=\tau(E)1/8-E/4$，把(26)沿真实五列的系数记作 $\beta_0,\beta_1,\beta_B,\beta_C,\beta_Z$。逐项双点乘法给
$$
\beta_0=ah_0+dh_1,\quad \beta_1=dh_0,\quad
\beta_B=bh_B,\quad\beta_C=ch_C,\quad\beta_Z=-\rho E_Z/2.
$$
因此
$$
h_0=\beta_1/d,\quad
h_1=(\beta_0-a\beta_1/d)/d,\quad
h_B=\beta_B/b,\quad h_C=\beta_C/c,\quad E_Z=-2\beta_Z/\rho.
$$
再用 $\tau(h)=-\tau(E)/8$，准确恢复
$$
E=-4h-4\tau(h)1.
$$
全部只反旧 $d,b,c,\rho$；没有以非零点或半权假设替代普通逆。

实际五列 $(w_A,w_A',w_B,w_C,u(Z))$ 的 confluent 左逆只用原位置差和 L/germ 单位。它与 $d,b,c,\rho$ 的旧单位一起，反向恢复四个 E 值和 $E_Z$。故
$$
(\text{全部6个原 mean 梯度})=(E_0,E_1,E_B,E_C,E_Z)
\tag{27}
$$
仍是整理想等式。本文从未在 R 评价 mean，也没有把 (20) 推成全部参数的恒零多项式。

## 5. 真九维二次乘法及所有余式

沿最高恢复稿中的同一真实可逆四基，记
$$
q_{\rm rul}=(XF,YF,XY^2H,Y^3H),\qquad U=YV.
\tag{28}
$$
$F=F_{\rm can}$ 是纯位置四次，H 是同一个整个二次；$F(R),H(R),\operatorname{Res}(F,H)$ 已付，H 可以二重。四基回实际 Hermite 基的 GL 变换及逆仅用原单位。

在 $Y=1$ 图，以 T 表示 $X/Y$，将 H 以旧头首一化，令 $F_0=[T^4]F$。保准确 Bézout 式
$$
I_FF+I_HH=1,\qquad \deg I_F<2.
\tag{29}
$$
九维乘法是
$$
\mathcal M_2(A_2,B_2,C_2)=F^2A_2+FHB_2+H^2C_2,
\qquad \deg A_2,B_2,C_2\le2.
\tag{30}
$$
对任何 $\deg W\le10$，固定线性步骤为
$$
\begin{aligned}
&A_{\rm rem}=\operatorname{rem}_H(I_F^2W),\\
&W_1=\operatorname{quo}_H(W-F^2A_{\rm rem}),\\
&a_2=[T^8]W_1/F_0^2,\qquad W_2=W_1-a_2F^2,\\
&B_{\rm rem}=\operatorname{rem}_H(I_FW_2),\\
&W_3=\operatorname{quo}_H(W_2-FB_{\rm rem}),\\
&b_2=[T^4]W_3/F_0,\\
&A_2=A_{\rm rem}+a_2H,\qquad B_2=B_{\rm rem}+b_2H,\\
&C_2=\operatorname{trunc}_{\le2}(W_3-b_2F).
\end{aligned}
\tag{31}
$$
若 W 本来是 (30)，首两次模 H 分别取回 A、B 的一次余式；$[T^8]W_1$ 与 $[T^4]W_3$ 准确取回它们的 H 倍数。因此
$$
\mathcal L_2\mathcal M_2=1.
\tag{32}
$$
全部底环厚度被保留。

对任意输入定义
$$
r_0=W-F^2A_{\rm rem}-HW_1,\quad
r_1=W_2-FB_{\rm rem}-HW_3,\quad
r_{\rm high}=W_3-b_2F-C_2.
$$
则有准确普通返回
$$
\boxed{W-\mathcal M_2\mathcal L_2W=r_0+Hr_1+H^2r_{\rm high}.}
\tag{33}
$$
所有高项保在 $r_{\rm high}$，不把失败的整除商当成关系。

设 ruling 四坐标为 $(x_0,x_1,x_2,x_3)$。三组二次 A、B、C 对应
$$
\begin{array}{c|ccc}
&X^2&XY&Y^2\\ \hline
A_2&x_0^2&x_0x_1&x_1^2\\
B_2&x_0x_2&x_1x_2&x_1x_3\\
C_2&x_2^2&x_2x_3&x_3^2.
\end{array}
\tag{34}
$$
固定没有 $x_0x_3$ 的代表。唯一核准确为
$$
Q=x_0x_3-x_1x_2.
\tag{35}
$$
若 $\lambda_Q(W)$ 表示任意二次型 W 的 $x_0x_3$ 系数，则
$$
\boxed{\mathbf L_2(W(q))=W-\lambda_Q(W)Q.}
\tag{36}
$$
这里 $\mathbf L_2$ 是 (31) 按 (34) 运输后的左逆。等式先直接验证全部十个二次单项式，再用 (32)；不借仅几何点的维数计数。Q 在真实 Hermite 基中也始终指这个实际拉回的原唯一 quadric。

## 6. 全部 N 的普通分解与同一个标量

定义纯几何数据
$$
B_{\rm geom}=\mathbf L_2(U^2),\qquad
J_N=U^2-B_{\rm geom}(q).
\tag{37}
$$
$J_N$ 保全部十一系数；不因已有最高关系猜测它自动为零。按固定代表，
$$
\lambda_Q(B_{\rm geom})=0.
$$
又 $U(R)=0$，(31) 的最高系数给 $B_{\rm geom}(1)=0$，因为全局单位向量在 ruling 基中是第一坐标方向的旧单位倍；同样 $Q(1)=0$。

令
$$
\chi_0=\lambda_Q(N),\qquad
\mathcal E_N=N+\rho mB_{\rm geom}-\chi_0Q.
$$
由 (4)、(36) 有完整原返回
$$
\boxed{
\mathcal E_N=\mathbf L_2(\mathscr N),\qquad
\rho mJ_N=\mathscr N-\mathcal E_N(q),\qquad
\mathscr N=\mathcal E_N(q)+\rho mJ_N.
}
\tag{38}
$$
$\rho m$ 的逆已有当前图来源。因此全部十一 N 系数准确等价于 $\mathcal E_N$ 的九代表系数及 $J_N$ 的全部系数。某些代表系数可字面为0，仍可保留作普通标签。

也可临时加入一个标量 $\chi$ 并令
$$
V_\chi=\chi Q-\rho mB_{\rm geom}.
\tag{39}
$$
此时要求 $N=V_\chi$ 的 $x_0x_3$ 系数恰是
$\chi=\chi_0$。故加入它只是图呈示，不产生额外分量或根。

把前篇已恢复的 $a,d,b,c,\rho$ 和 $m=\tau(q(Z))$ 代入。此后 Q、$B_{\rm geom}$、实际 G、所有迹权及 m 都是同一几何数据的已定有理函数，分母全部有前篇和本篇显示的旧原付款。于是下列十三式全部对同一 $\chi$ 一次：
$$
\boxed{
\begin{array}{ll}
\text{三个 N 像关系：}&
T_B(V_\chi),\ T_C(V_\chi),\ T_\Sigma(V_\chi),\\
\text{六个实际 Gram 差：}&
G_{\rm phys}-\mathcal R(V_\chi),\\
\text{四个真实 mean 极式：}&
\mathsf B_{V_\chi}(n,g_A),\\
&\mathsf B_{V_\chi}(e_A,g_A)+\mathsf B_{V_\chi}(n,g_1),\\
&\mathsf B_{V_\chi}(e_B,g_B),\
\mathsf B_{V_\chi}(e_C,g_C).
\end{array}}
\tag{40}
$$
式 (22) 的变换矩阵只用 $a,d,b,c$，对角只含旧 $d,b,c$，故四个 mean 极式与四个实际 mean 的零理想在 (19) 下精确相同。

还必须保留
$$
[J_N],\qquad E_Z,
\tag{41}
$$
以及前篇全部最高几何余式 J、六个 $S_i$、四个迹恢复差和全部原物理几何开放条件。此处 $E_Z$ 是 (25)，不是在 R 任意取一个均值。

综合 (19)、(22)、(27)、(38)，得到：在加入 $\chi=\chi_0$ 的图呈示后，完整原十一二阶梯度与六均值梯度，准确等价于 (40) 的十三条线性式及 (41)。两方向都有普通来源：

- 原方向先用 $\mathbf L_2$ 与 (38) 回 $\mathcal E_N$；再对二次型使用 (14)、(16)，得到三个兼容和六个 Gram 差；四个极式由 (22) 和 $N-V_\chi$ 的系数差返回。
- 反向由 (18) 恢复 $N-V_\chi$ 全部九坐标，由 (38) 恢复所有十一原 N 系数；由 (22)、真实五列左逆及 $E_Z$ 恢复全部六原 mean。

没有因为这些条件线性就假定其相容，更没有用其必要部分代替全部原梯度。

## 7. 九个标量头的普通单位组合

式 (40) 前九条的 $\chi$ 头是
$$
T_B(Q),\ T_C(Q),\ T_\Sigma(Q),\ -\mathcal R(Q).
\tag{42}
$$
它们不必逐个非零。它们的共同理想却已由真实基变换和旧 $d,b,c$ 付款，而不需计算任何新 norm。

给出完全明确的组合。对六个 Gram 坐标逐个置1、其余置0，记对应的原线性二次型为 $N^{(i)}$。记 $z_n,z_B,z_C$ 为 Hermite 坐标函数；令
$$
u_i=\lambda_Q(N^{(i)}),\quad
u_B=\lambda_Q(z_B^2),\quad
u_C=\lambda_Q(z_C^2),\quad
u_\Sigma=\lambda_Q(z_nz_C)/d.
$$
把 (18) 施于 Q，再取 $\lambda_Q$，得
$$
\boxed{
1=\sum_{i=1}^6u_i\,\mathcal R_i(Q)
+u_BT_B(Q)+u_CT_C(Q)+u_\Sigma T_\Sigma(Q).
}
\tag{43}
$$
左边是字面 $\lambda_Q(Q)=1$。所有 $u_i$ 只由真实可逆四基、迹及旧 $d,b,c$ 给出，不反 (42) 中任一头。

用同一组合施于 (40) 前九条，准确返回
$\chi-\chi_0$，符号按六个 Gram 差的显示方向调整。这同时证明该标量的唯一性和 (39) 没有丢掉任何厚图。若将十三式统一写成
$$
a_j\chi+c_j=0
$$
并用 (43) 取得 $\sum u_ja_j=1$，则
$$
\chi_*=-\sum u_jc_j,\qquad
c_j+a_j\chi_*=0
\tag{44}
$$
是完全普通的无单头消元。每个差
$a_j(\chi-\chi_*)$ 和单位组合均明确，因此 (44) 保留所有零头分量。实际 $\chi_*=\chi_0$，不是新选取的二次根。

这给完整固定几何后的原 N/mean 相容性检验。它不声称几何参数本身有限，也不把十三个式子中的某一行另抽出重算。

## 8. 真实 nil 点的 Hessian 单位及普通付款

再给一个可以直接用于同点位置的新必要单位。沿最高恢复稿的几何三次
$$
\mathcal C(zn+xe_B+ye_C)
=Az^3+Bz^2x+Cz^2y+\frac D2zx^2+Ezxy+\frac F2zy^2+\cdots,
$$
$$
\Gamma=2B^2-3AD,\qquad
S_1=2BC-3AE,\quad S_2=2BC^2-C\Gamma-3ABF.
\tag{45}
$$
此处 A、B、C、$\Gamma$ 都有该稿的普通原单位证明，不是活动位置名称。

在真正平方零元 n 的 Hessian 是
$$
\operatorname{Hess}\mathcal C(n)=
\begin{pmatrix}
6A&2B&2C\\
2B&D&E\\
2C&E&F
\end{pmatrix}.
$$
只用 (45)，不先取商，有准确恒等式
$$
\boxed{
3AB\det\operatorname{Hess}\mathcal C(n)-2C\Gamma^2
=2\Gamma S_2-2B S_1^2.
}
\tag{46}
$$
可把第一行列的 Schur 余式写为
$$
-\Gamma/(3A),\quad -S_1/(3A),\quad -(C\Gamma+S_2)/(3AB)
$$
逐项得到 (46)，或直接重展三阶行列式；分母仅为前篇已付 A、B。

因此完整最高原图中
$$
\boxed{\det\operatorname{Hess}\mathcal C(n)=\frac{2C\Gamma^2}{3AB}\ \text{为单位}.}
\tag{47}
$$
同一原迹还直接给
$$
\det\operatorname{Hess}P_\tau(n)=54d^5bc.
\tag{48}
$$
由 $P_\tau=-\rho\mathcal C$，(47)–(48) 的尺度准确一致。这个单位是在固定原 nil 方向的真实几何条件；不是声称整平面三次无奇点，也不是支付其全判别式。

## 9. 换图、无穷远与尚开范围

整个构造使用同一实际基。常数 Möbius 变换同步运输原 K、所有列、L 与 germ；原活动支撑在适配 R 图中有限的理由来自它们与 R 的已付位置差。$\mathsf A$ 导数的尺度变化由 d 和 n 的反向变化完整吸收，不能将普通 $k_A'$ 替代真实 $q_A'$。

若先固定同一个九维代表空间，设 $\mathbf L_2,\mathbf L'_2$ 都是乘法 $\mathsf m(V)=V(q)$ 的左逆，记 $\Delta L=\mathbf L_2-\mathbf L'_2$。于是 $\Delta L\,\mathsf m=0$，且完整普通身份为
$$
B_{\rm geom}-B'_{\rm geom}=\Delta L\,J_N,\qquad
J'_N=(1+\mathsf m\Delta L)J_N.
$$
由于 $(\mathsf m\Delta L)^2=0$，第二个换图的普通逆是 $1-\mathsf m\Delta L$。所以两边完整余式理想精确相同，各个恢复差均在该理想内。若改选二次代表，再加一个 Q 倍数，只以相应平移改变 $\chi$。从(38)的完整误差可见两图仍给同一个原理想；任何局部头变化都不删去位置厚度。

H 的双根一直保留在 (29)–(33) 的整个首一二次商；没有 $H'$ 或其判别式的逆。所有元的 Y 因子都来自真实齐次截面和已付整除；没有把 Y 在余根的值当单位。

本篇完成的是同一一般 R 图中，**全部最高系数恢复之后的完整 N/mean 线性几何相容模型**，并给每一步的 ordinary 反向。真正剩余任务是把这些式子与固定 K 的全部位置、真实 $g=A^2BC$、两个中心、无基点和原尺度共同使用。一般 R 的空性没有在本文证明；所有旧首次失败尾仍保持冻结，本文没有触发新的数学执行。
