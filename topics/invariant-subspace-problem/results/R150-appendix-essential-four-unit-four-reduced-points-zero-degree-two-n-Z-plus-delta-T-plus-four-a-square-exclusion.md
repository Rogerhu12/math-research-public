# R150：degree2 的 $nZ+\delta T+4a^2$ 整面与真正邻点三次排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：纯原整面排除。** 在当前四约化单位活动点、零点恰邻两点的原图中，$nZ+\delta T+4a^2$ 也为单位。证明从完整原 mean 和三次节点偏导出发；末一元关系保所有代数根和全部厚度。没有数学程序执行。

## 1. 原图及此前支付

沿用

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\quad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\quad
K(w,u_C)=K(w,u_D)=0.
$$

以原单位 $s=K(u_A,u_B)$ 归一化 Gram，并写

$$
\alpha=a^2,\quad \pi=cd,\quad
\delta=d-c,\quad n=\delta^2=1-4\pi,\quad h=4\alpha-1,
$$

$$
Z=G_{CD},\quad
M=\frac{c(G_{AC}+G_{BC})+d(G_{AD}+G_{BD})}{2},
$$

$$
T=a(G_{AC}-G_{BC}-G_{AD}+G_{BD}),\quad
X=\frac{G_{AC}+G_{BC}-G_{AD}-G_{BD}}2,
$$

$$
\mathscr L=X-T-\delta Z,\qquad
\mathscr K=M-3\alpha-2\pi Z.
\tag{1}
$$

$a,c,d,g,s,Z,\delta$ 是原旧单位。另引用两个完整原排除：

- [活动权非半权](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-no-half-weights.md)，给 $h$ 单位；
- [$\delta T+2a^2$ 整面](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-delta-T-plus-two-a-square-exclusion.md)，给 $\mathscr S_2=\delta T+2\alpha$ 单位。

这些支付均来自完整原图，不是任意自由 Gram 矩阵上的假设。本篇处理新的整个条件面

$$
\boxed{\Delta_1=nZ+\delta T+4\alpha=0.}
\tag{2}
$$

保原五点不同、五列独立、所有物理二元恒等和原节点条件；不作根的任意选择。

## 2. 同一原四 mean 的精确条件运输

使用[完整四 mean 呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)：

$$
I=\pi T\mathscr L-\alpha(5\alpha+1+4\pi Z-3M),
$$

$$
B=4\pi\mathscr L+\delta(2\alpha+1-2M+2\pi Z),
$$

$$
C=\alpha(8\alpha+1-4M)-\pi\delta Z(\delta Z+2T),
$$

$$
Q=-M^2+2\alpha M+\frac{3\alpha}{4}
+\pi\left[\mathscr L^2-(T+\delta Z)^2+\frac{T^2}{4\alpha}\right].
\tag{3}
$$

其普通原标签为

$$
I=\frac a2(E_A-E_B),\quad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac\pi2(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{4}
$$

定义

$$
\nu=\frac{\delta T}{\alpha}+2,\quad
\xi=\frac{nZ}{2\alpha},\quad
\chi=\frac{\pi}{n},\quad
r=\frac{\pi\mathscr L}{\alpha\delta}.
$$

$\nu$ 和 $\chi$ 均为已付单位。设

$$
E_K=\mathscr K+\alpha r(\nu+2),\qquad
E_h=h-2\alpha r(\nu+4)+4\alpha\chi\xi.
$$

未取商时准确有

$$
E_K=\frac{I+\alpha B/\delta}{\alpha},\qquad
E_h=-\frac B\delta-2E_K,
$$

$$
C+\alpha E_h+4\alpha E_K
=2\alpha^2[\nu r-2\chi\xi(\xi+\nu+1)].
\tag{5}
$$

令

$$
e_x=\xi+\frac{\nu+2}{2}=\frac{\Delta_1}{2\alpha}.
$$

则

$$
E_r:=r+\frac{\chi(\nu+2)}2
=\frac{C+\alpha E_h+4\alpha E_K}{2\alpha^2\nu}
-\frac{2\chi}{\nu}e_x(1-e_x),
$$

$$
h+\alpha\chi(\nu+2)^2
=E_h+2\alpha E_r(\nu+4)-4\alpha\chi e_x.
\tag{6}
$$

所以每个后续替代都有显示的完整原误差，不删 $\nu=0$ 的未知支：它已由此前的原 $\mathscr S_2$ 定理支付。

在条件商中令

$$
u=\nu+4,\qquad H=4+\pi(u-6)(u+2).
$$

由 (6) 的 $h=4\alpha-1$ 得

$$
\alpha H=n.
\tag{7}
$$

因此 $H$ 是同一原商中的单位，来源是旧 $\alpha,n$；并非先倒一个新的未知权头。完整反向参数为

$$
\boxed{
\alpha=\frac nH,\quad
T=\frac{\delta(u-6)}H,\quad
Z=-\frac{u-2}{H},\quad
\mathscr L=-\frac{\delta(u-2)}{2H},
}
$$

$$
\boxed{
\mathscr K=\frac{\pi(u-2)^2}{2H},\quad
M=\frac{3+\frac\pi2(u^2-8u-12)}H,\quad
X=-\frac{\delta(u+6)}{2H}.
}
\tag{8}
$$

又

$$
hH=-\pi(u-2)^2.
\tag{9}
$$

旧 $h,\pi,H$ 单位因而给 $u-2$ 单位，显式逆为
$-\pi(u-2)/(hH)$。没有任择 $a$ 或 $\delta$ 的平方根。

第四个 mean 仍完整保留：

$$
Q-C=-(M-3\alpha)^2+\frac{\alpha h}{4}
+\pi\mathscr L^2-\frac{\pi hT^2}{4\alpha}
\tag{10}
$$

在 (8) 中准确为零。故 (8) 是整个 (2) 条件面四 mean 的同点模型，不是只取三个 mean 的必要简化。

## 3. 真正外围三次给出两条同 $u$ 原式

令

$$
w_C=3\alpha+dT,\qquad w_D=3\alpha-cT.
$$

原外围普通三次矩恰为

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}
\tag{11}
$$

它们的完整原来源见
[原 $\mathscr L=0$ 排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)
第 3 节；(11) 在整个原图成立。$\mathcal C_i$ 已按原单位 $s^3$ 归一化。

在 (8) 中，

$$
w_C=\frac{\delta(du-3)}H,\qquad
w_D=\frac{\delta(3-cu)}H,
$$

$$
\mathscr K+d\mathscr L=\frac{d(u-2)(cu-1)}{2H},\qquad
\mathscr K-c\mathscr L=\frac{c(u-2)(du-1)}{2H}.
$$

用真正已付单位缩放

$$
F_C=\frac{8cH^3}{\pi\delta(u-2)^2}\mathcal C_C,\qquad
F_D=-\frac{8dH^3}{\pi\delta(u-2)^2}\mathcal C_D,
$$

得到完整三次

$$
F_C=\pi d(3-2d)u^3-3\pi(2d+3)u^2
+(-30d^2+29d+4)u+1-10d,
$$

$$
F_D=\pi c(3-2c)u^3-3\pi(2c+3)u^2
+(-30c^2+29c+4)u+1-10c.
\tag{12}
$$

因此它们的真实差与和为

$$
\boxed{
D:=\frac{F_C-F_D}{\delta}
=\pi u^2(u-6)-u-10,
}
$$

$$
\boxed{
S:=F_C+F_D
=\pi(1+4\pi)u^3-24\pi u^2+(60\pi+7)u-8.
}
\tag{13}
$$

这里的 $D$ 是本节多项式，不是活动节点标签或旧谱判别式。

两个将使用的单位都有普通原证书：

$$
D=-10+u[\pi u(u-6)-1],
$$

$$
D=(u-6)(\pi u^2-1)-16.
\tag{14}
$$

故 $u,u-6$ 在条件商中为单位。并没有忽略首项或只选 $D$ 的一个根。

## 4. 两外围式完整返回一个首一三次

令

$$
L=u^2(u-6),\qquad N=u+10,\qquad P=L\pi.
$$

则 $D=P-N$。定义明确的四次多项式

$$
F=4N^2+N(u-6)(u^2-24u+60)+(7u-8)u(u-6)^2.
$$

其普通来源为

$$
\boxed{
u^3F=L^2S-D\big[4u^3(P+N)+(u^3-24u^2+60u)L\big].
}
\tag{15}
$$

只除已付 $u$。全部乘回的准确因式是

$$
\boxed{
F=8(u-2)H_3,\qquad
H_3=u^3-12u^2+8u+200.
}
\tag{16}
$$

例如 $F/8=u^4-14u^3+32u^2+184u-400$，与右端逐项相同。由 (9) 的 $u-2$ 单位，$H_3$ 真正属于原理想。其全部三个根和所有系数边界一起保留。

## 5. 完整邻点差给出第二个整数必要式

整个 degree2 图上的真正原邻点差是

$$
\begin{aligned}
D_A:=\frac{\mathcal C_A-\mathcal C_B}{a}
={}&-3M^2+3M+\frac\alpha4-1\\
&+\frac{3\pi(\delta T+2\alpha)}{2\alpha}X^2
+\frac{\pi T^2(\delta T+6\alpha)}{8\alpha^2}.
\end{aligned}
\tag{17}
$$

该式直接来自
$\mathcal C_i=d_i^3-\frac32d_i e_i+\frac12\sum_j a_jG_{ij}^3+U_i^3$；
$U_A=U_B=g/s$ 的两个真实三次项在差中准确相消。全 $d_i,e_i,c_{3,i}$ 展开及未相消的和式见
[$nZ+2\delta T+4a^2$ 整面证明](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-n-Z-plus-two-delta-T-plus-four-a-square-exclusion.md)
第 4 节。不借用缺少该原零点项的代理公式。

在 (8) 中，设

$$
C_0=(u-4)(u+6)^2,\qquad D_0=u(u-6)^2.
$$

由完整 (17) 直接得

$$
\boxed{
8H^2D_A=
-2H^2-24(1-2\pi u)^2+2nH
+3\pi n C_0+\pi H D_0.
}
\tag{18}
$$

右端是关于 $\pi$ 至多二次的普通多项式 $\mathcal T(\pi)$，因为
$H=4+\pi(u-6)(u+2)$、$n=1-4\pi$。写

$$
\mathcal T(\pi)=t_0+t_1\pi+t_2\pi^2.
$$

全部系数为

$$
t_0=-48,
$$

$$
t_1=7u^3-38u^2+260u-296,
$$

$$
t_2=u^5-18u^4+76u^3-184u^2-448u+1536.
\tag{19}
$$

定义整数多项式

$$
\widehat H=4L+N(u-6)(u+2),\qquad
\widehat n=L-4N,
$$

$$
\boxed{
\mathcal P=
-2\widehat H^2-24(L-2Nu)^2+2\widehat n\,\widehat H
+3N\widehat n C_0+N\widehat H D_0.
}
\tag{20}
$$

这是 $L^2\mathcal T(N/L)$ 的完整普通清分母式，不预设一个有理值根。其原乘回为

$$
\boxed{
\mathcal P=8L^2H^2D_A
-D\big[t_2(L\pi+N)+t_1L\big].
}
\tag{21}
$$

所以 $H_3$ 与 $\mathcal P$ 都有同一原四 mean、$\Delta_1$ 和真正 $\mathcal C_C,\mathcal C_D,\mathcal C_A-\mathcal C_B$ 的普通来源。

## 6. 全部三根的手工 Euclid 排除

$H_3$ 为首一三次；(20) 的 $\mathcal P$ 次数恰为七，最高系数 $8$。例如七次头只来自
$3N\widehat n C_0$ 和 $N\widehat H D_0$，分别是 $3u^7$、$5u^7$。这两个最高次数在模 $3$ 下都保持。

以下完全是显示的普通算术，没有数学程序执行。模 $3$ 的首一三次为

$$
\bar H_3=u^3+2u+2.
$$

在 $\mathbb F_3[u]/(\bar H_3)$ 中，$u^3=u+1$。因而

$$
\bar L=\bar N=u+1,\quad
\widehat{\bar n}=0,\quad
\widehat{\bar H}=(u+1)^3=u+2,\quad
\bar D_0=u+1.
$$

将这些全部代入定义 (20)，准确得

$$
\overline{\mathcal P}
\equiv (u+1)^5(u+2)
\equiv 2u^2+u+1\pmod{\bar H_3}.
\tag{22}
$$

令 $r_2=u^2+2u+2$，即上述二次余式的两倍。完整两步带余除法是

$$
\boxed{\bar H_3=(u+1)r_2+u,\qquad
r_2=(u+2)u+2.}
\tag{23}
$$

末余 $2$ 非零，所以 $\bar H_3,\overline{\mathcal P}$ 互素。

这排除的是全部代数根，不只是有理根。严格提升如下：若 $H_3,\mathcal P$ 在 $\mathbb Q[u]$ 有共同非常数因子，Gauss 引理允许取本原整系数因子；两最高系数 $1,8$ 都是 $3$-进单位，因此该因子的约化仍非常数，并整除两个模 $3$ 多项式，与 (23) 矛盾。等价地，因为 $H_3$ 本身首一，任何它的有理公因子可取首一整系数，多项式普通除法在模 $3$ 下保持。

因此

$$
\boxed{(H_3,\mathcal P)=\mathbb Q[u].}
\tag{24}
$$

(24) 给有理系数普通 Bézout 组合的存在；没有声称曾执行或输出其全部大有理系数。将它合成 (15)–(21) 和 (5)–(6)，就给原条件商的单位。没有取 radical，所以原厚度完整保留。

## 7. 新结论和仍保留的范围

所有参数化误差都由 (5)–(6) 的原乘子给出。所有条件分母 $H,u,u-6,u-2$ 都分别由 (7)、(14)、(9) 真正支付。两个外围式从完整普通矩来，邻点差保同一真实 $g/s$；未知头或权零没有被任意删去。

因此在当前原范围内，

$$
\boxed{
(E_A,E_B,E_C,E_D,\mathcal C_A,\mathcal C_B,
\mathcal C_C,\mathcal C_D,\Delta_1)=(1),
}
$$

$$
\boxed{\Delta_1=nZ+\delta T+4\alpha
\ \text{在完整原 degree2 商中为单位。}}
\tag{25}
$$

这只排除明确的 (2) 整面，不称整个 degree2 图为空。未施 (2) 的全部原外围方程、物理三阶接触、二次剩余零除子及其 $V=0$ 例外仍需继续共同处理。

本文纯证明；没有任何数学执行、旧目标复跑或冻结尾续算。
