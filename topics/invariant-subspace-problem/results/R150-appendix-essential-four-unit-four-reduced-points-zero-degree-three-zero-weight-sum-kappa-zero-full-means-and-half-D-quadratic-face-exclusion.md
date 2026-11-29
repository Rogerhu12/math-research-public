# R150：零权和的 kappa 零支全 mean 恢复及二分之一 D 二次值面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 本篇始终在原三邻、$m\ne0$、完整活动 $K_4$ 的 $n=1-d=0$ 商中工作。先前已支付 $\mu Q$ 为单位。规范 $\mu=1$，取真实闭支 $\kappa=\sum_iG_{iD}-2=0$。我们先普通排除全部 D 值碰撞，恢复完整三个原 mean，支付 $\lambda+1$ 为单位，其中 $\lambda=2f$。然后普通排除整个 $2Q=1$ 子面。最后只得到本支的 $2Q-1$ 单位，不宣称整个 $\kappa=0$ 支为空，也不删除另一支 $\lambda=-1$。

以下全部是有限普通恒等式；数学程序执行数为零。

**2026-11-29 更正。** 本篇原第二 mean 中 $h^2$ 的系数现改为 $-(3\omega+ab-2b)$；遗漏项 $+2bh^2$ 来自原 $-2d^2$。原 $E_0,E_1$、$R_0$ 恢复及 $M$ 单位不变；后文 $c=1$ 闭面上 $b=0$，其完整排除证明也不变。原错误及实际首次失败保留历史，完整推导见[原 mean 二次项更正](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-kappa-zero-mean-quadratic-term-correction.md)。

## 1. 原支与 D 碰撞的普通付款

依赖[整个零权和、零 D 均值面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-face-is-empty.md)、[整个零权和、零 D 中心二次值面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-quadratic-moment-face-is-empty.md)及[原 Delta 恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)。

在 $n=0$ 上，旧原身份是
$$
2P_D=-\mu\Delta-2\kappa Q,\qquad
f\Delta-Q\kappa=-\frac12\kappa E_D-2N_D+2P_D.
\tag{1}
$$
由于 $\mu Q$ 已付，(1) 给 $\kappa(2f+\mu)=0$。本篇只取 $\kappa=0$，保另一支不变。按齐次尺度使 $\mu=1$，再记
$$
c=2Q,\quad a=2-3c,\quad b=3c(1-c),\quad
W=T_AT_BT_C,\quad T_i=G_{iD}.
\tag{2}
$$
$c,a,b$ 是本篇的形状参数，**不是原三角权**。原三个权仍用 $w_A,w_B,w_C$，其和为零，且各为单位。

先取任意真实碰撞面，例如 $T_A=T_B=X,T_C=Y$。由 $\mu=1$，
$w_C(Y-X)=1$，从而
$$
X+Y=\tau_\triangle T^2=2-c,\qquad 2X+Y=2.
$$
所以 $X=c,Y=2-2c$。原三次节点给
$$
2P_D=X^2+XY+Y^2-3(X+Y)+2=3c(c-1),
$$
而
$$
W=X^2Y=-2c^2(c-1)=-\frac{2c}{3}(2P_D).
\tag{3}
$$
$W$ 是三条原 D 边的旧乘积单位，故这个完整碰撞面普通返回 $1$。另外两面同理。这不使用取 radical 或点集覆盖。因此三条 $T_i-T_j$ 在当前 $\kappa=0$ 商中均为普通单位。

由 $P_D=0$，
$$
F_T(T)=T^3-2T^2+cT-W=0.
$$
置
$$
x=T-c,\qquad
\omega=W+c^2(1-c),\qquad e=x^2-ax-b.
$$
则真实三点代数为
$$
\boxed{x^3-ax^2-bx-\omega=0,\qquad xe=\omega,\qquad
e^2=\omega(x-a)-be.}
\tag{4}
$$
其矩为
$$
\tau_\triangle1=0,\quad \tau_\triangle x=1,\quad
\tau_\triangle x^2=a,\quad
\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle e^2=\omega.
$$
评价矩阵已由 (3) 支付，原三权为单位，故
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix},
\qquad \det H=-\omega
\tag{5}
$$
也支付 $\omega$。所有基变换覆盖整个当前支，而不删除 D 碰撞或 Gram 退化纤维。

## 2. 同一原第一列与完整四点算子

令
$$
\lambda=2f,\quad M=\lambda+1,\quad
p=(2c-1)\lambda+\frac c2.
$$
原 $E_D=0$ 等价于 $\tau_\triangle Ts=\lambda+Q$，故真实内部第一列为
$$
s=\mathsf A1=p+\lambda x+he.
\tag{6}
$$
此时 $M,h,b$ 尚未作分母。

由 $H\mathsf A$ 对称以及原三个零对角迹条件，唯一恢复
$$
\boxed{
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix}.}
\tag{7}
$$
完整算子与度数是
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(c,1,0)^{\mathsf T}\\(1,a+c,0)&0\end{pmatrix},
\qquad H_{\rm full}=H\oplus1,
$$
$$
d_\triangle=p+c+(\lambda+1)x+he,\qquad d_D=1,\qquad F=1+\lambda/2.
\tag{8}
$$
原 $P_D,N_D$ 都为零：$P_D$ 已用于 (4)，而 $\kappa=0$ 时 (1) 的原 $N_D-dP_D$ 身份给后者。

为保留后续展开的所有 D 项，写实际行核
$$
\mathsf A H^{-1}=
\begin{pmatrix}U&p&V\\p&\lambda&h\\V&h&J\end{pmatrix},
$$
$$
U=-2ap-(a^2+b)\lambda-2\omega h,\quad
V=-\frac{bp+(\omega+ab)\lambda/2}{\omega},\quad
J=-\frac{2p+a\lambda}{\omega}.
\tag{9}
$$
点 $x$ 的原行是
$$
(U+px+Ve,\ p+\lambda x+he,\ V+hx+Je,\ x+c).
\tag{10}
$$
最后坐标 $x+c$ 是真实 D 边，始终保留。

## 3. 全部三个原 mean 及 M 的 ordinary 单位

把原
$$
\mathscr E_i=\tau(G_i^2)-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i
$$
在真基中写成 $\mathscr E_0+\mathscr E_1x+\mathscr E_2e$。
由 (4)、(7)–(10) 完整展开，
$$
\boxed{
\mathscr E_1=
-2(\lambda+ch)\,[bM+3\omega h]+\frac{c(3c-4)}2,}
\tag{11}
$$
$$
\boxed{
\begin{aligned}
\mathscr E_2={}&
\frac{bcM}{\omega}(1-p+\lambda+bh)
+b(\lambda-1)h-(3\omega+ab-2b)h^2\\
&+\frac32(c-2)\lambda-1,
\end{aligned}}
\tag{12}
$$
$$
\boxed{
\begin{aligned}
\mathscr E_0={}&3\omega\left[-\frac{\lambda^2}{4}
+((3-5c)\lambda-c)h+c(3-4c)h^2\right]\\
&+b^2Mh+\frac{b^2c^2M^2}{4\omega}
+\frac32ab\lambda^2+\frac{b(6-11c)}2\lambda\\
&+\frac{c(21c^2-34c+12)}4 .
\end{aligned}}
\tag{13}
$$
这些是完整四点 mean，而非只取内部三点。可直接用
$\varepsilon_i=2r_0r_1+ar_1^2+\omega r_2^2+(x+c)^2$
及 (7) 乘 (8) 核回 (11)–(13)，其中 $r_j$ 为 (10) 前三坐标。

一个保留全误差的普通组合为
$$
\boxed{
4\omega\left(\mathscr E_0-\frac{4c-3}{2}\mathscr E_1\right)
=-3W\,[\,\omega\lambda^2+bcM^2+4c\omega Mh\,].}
\tag{14}
$$
这里使用的仅是 $\omega=W+bc/3$。因为 $W,\omega$ 已付，
$$
R_0:=\omega\lambda^2+bcM^2+4c\omega Mh
\tag{15}
$$
为真实 mean 来源。并且
$$
\frac{R_0}{\omega}
=1+M\left[-2+M\left(1+\frac{bc}{\omega}\right)+4ch\right].
\tag{16}
$$
所以 $M=0$ 的整个闭面普通为空，$M$ 在本支成为单位。没有将 $\kappa(\lambda+1)=0$ 当成两因子各自可逆。

## 4. c=1 子面的整厚度 mean 恢复

现在只取 $c=1$。于是
$$
a=-1,\quad b=0,\quad \omega=W,\quad
p=\lambda+\frac12,\quad M=\lambda+1.
$$
(11)–(15) 缩为
$$
\mathscr E_1=-\frac12-6\omega h(\lambda+h),\quad
\mathscr E_2=-1-\frac32\lambda-3\omega h^2,
$$
$$
A_0:=\lambda^2+4Mh=0.
\tag{17}
$$
$\mathscr E_1$ 先支付 $h$，$A_0$ 再支付 $\lambda$。另外
$$
B_0:=4\lambda\omega h-(2\lambda+1)
=-\frac23(\mathscr E_1-2\mathscr E_2),\quad
C_0:=6\omega h^2+3\lambda+2=-2\mathscr E_2.
$$
完整普通消元式是
$$
\lambda(18\lambda^2+37\lambda+16)
=8M\lambda C_0-12MhB_0-3(2\lambda+1)A_0.
\tag{18}
$$
因此在同一个原商中，
$$
\boxed{\mathcal F:=18M^2+M-3=0.}
\tag{19}
$$
它是整个首一二次环境，不是只取一根。还得到
$$
h=-\frac{(M-1)^2}{4M}=\frac{5-21M}{12},
$$
$$
\omega=-\frac{M(2M-1)}{(M-1)^3}
=-\frac{309+3294M}{4096}.
\tag{20}
$$
所有除法均由原单位支持；(17)–(18) 保全部原 mean 标签。

以下两量只是计算缩写：
$$
\theta=\omega h=\frac{13-18M}{64},\qquad
\sigma=\omega h^2=\frac{1-3M}{6}.
\tag{21}
$$

## 5. 同一个原 N/P 的完整加权迹

在本面，
$$
x^3+x^2-\omega=0,\quad e=x^2+x,\quad xe=\omega,\quad e^2=\omega(x+1),
$$
$$
\mathsf A=
\begin{pmatrix}
M-\frac12&\frac12-2\theta&-\omega(M-1)/2\\
M-1&\frac12&\theta\\
h&-h-(M-1)/2&-M
\end{pmatrix}.
\tag{22}
$$
完整 D 边为 $T=x+1$，因此
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(1,1,0)^{\mathsf T}\\(1,0,0)&0\end{pmatrix},
\quad
d_\triangle=M+\frac12+Mx+he,\quad d_D=1,\quad F=\frac{M+1}{2}.
\tag{23}
$$

所有下面的 $\tau$ 都作用于完整四点。由 (22)–(23)，
$$
\tau d^2=M^2+\frac M2+\frac76,
$$
$$
\tau d^3=M^3+\frac M2+\frac54+3M^2\theta,
$$
$$
\tau(d\mathsf Dd)
=M^3+\frac32M^2+\frac{13}{12}M+\frac{11}{12}
-M(3M-1)\theta,
$$
$$
\operatorname{tr}\mathsf D^3
=-\frac92M^2+\frac72M+\frac38+(3M-7)\theta.
\tag{24}
$$

仍需支付真正逐边的立方和，而非用矩阵立方代替它。记
$$
\Sigma=\sum_{i,j}w_iw_jG_{ij}^3.
$$
令 $\ell=M-1$。对两不同三角点 $x_i,x_j$，记第三点为 $z$。从真实核 (9) 得
$$
G_{ij}=G_0(z)+hH_0(z),
$$
$$
G_0(z)=\frac{1-(\ell+3)z+3\ell z^2}{2},\quad
H_0(z)=z-2z^2-3z^3=\frac{\omega(1-3z)}{z}.
\tag{25}
$$
实际权由同一矩给
$$
w_i=\frac{x_i}{F_x'(x_i)},\qquad
w_Aw_Bw_C=\frac1{27\omega-4},
\quad F_x(X)=X^3+X^2-\omega.
$$
这些分母已由真评价基和原权支付。因此内部立方和的精确有限式是
$$
\begin{aligned}
\Sigma_\triangle={}&4M^3-\frac14
-\omega\ell^2\left(6\ell+\frac{27}{4}\right)\\
&-\frac{3\omega}{2}(16\ell^2+30\ell+9)h
+(27\ell\omega^2-3\omega)h^2+12\omega^2h^3.
\end{aligned}
\tag{26}
$$
例如将 (25) 代入
$2w_Aw_Bw_C\sum_z(3z+2)(G_0(z)+hH_0(z))^3$，
使用
$\sum z^{-1}=0$、$\sum z^{-2}=2/\omega$、
$\sum z^{-3}=3/\omega$
和 $z^3=-z^2+\omega$ 即给 (26)；
四个 $h$ 系数均完整消去 $27\omega-4$。这没有选择三次根，也没有把逐边立方和错换为 $\operatorname{tr}\mathsf A^3$。

D 点还给 $2\tau_\triangle T^3=2$。所以 (19)–(21)、(26) 给
$$
\boxed{\Sigma=
4M^3+\frac32M+\frac54+\frac{54M+11}{4}\theta.}
\tag{27}
$$

现在直接使用完整原函数
$$
N_i=\frac12\tau((d-F)G_i^2)-d_i\tau(dG_i)
+Fd_i^2+\frac14\tau(G_i\mathsf DG_i),
$$
$$
P_i=\frac12\tau G_i^3-\frac32d_i\tau G_i^2+d_i^3.
$$
利用原 mean
$\tau G_i^2=2(\mathsf Dd)_i+2d_i^2-4Fd_i$
后求加权和，有
$$
\tau N=\tau d^3-3F\tau d^2+4F^3+\frac14\operatorname{tr}\mathsf D^3,
$$
$$
\tau P=\frac12\Sigma-3\tau(d\mathsf Dd)-2\tau d^3+6F\tau d^2.
\tag{28}
$$
D 节点 $P_D=N_D=0$ 已保留，所以 (28) 也正是三角节点的加权和。把 (24)、(27) 代入，并只用首一 (19)，得到
$$
\boxed{
\tau_\triangle N=\frac{23M-12}{24},\qquad
\tau_\triangle(P-2N)=\frac{45-82M}{512}.}
\tag{29}
$$
(24)–(29) 全部使用同一完整四点 Gram、同一原 mean 和同一原 $N/P$；没有从一个节点的数值推出其余节点。

## 6. 原同 m 三矩的普通终端

原节点与矩给
$$
C_i=P_i+8m^3v_i^3,\qquad H_i=N_i+4m^3v_i^2,\qquad
\tau_\triangle v^3=\tau_\triangle v^2=\frac12.
$$
因此 $\tau_\triangle(P-2N)$ 是全部原节点及三矩的普通来源。由 (29)，
$$
L=45-82M
$$
为原来源。准确整数身份
$$
\boxed{
1681(18M^2+M-3)+(369M+223)(45-82M)=4992}
\tag{30}
$$
返回非零有理单位。它对整个二次商成立，没有先把任何 nil 元设为零。

故当前 $\kappa=0$ 支中的整个 $c=1$ 面普通排空，$c-1=2Q-1$ 成为本支单位。前面的 $M$ 单位与全部 D 差单位也保留。剩余 $\kappa=0,\ c\ne1$ 的完整原节点以及另一支 $\lambda=-1$ 仍开放；本篇不把条件单位传到一般 K4，也不宣称普通不变子空间问题已完成。
