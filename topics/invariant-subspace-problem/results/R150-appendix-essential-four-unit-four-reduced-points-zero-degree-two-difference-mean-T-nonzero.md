# R150：零点 degree2 原图的差均值 $T=0$ 整面排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。


## 1. 范围与原条件

本篇继续四个约化单位活动点与一个孤立零单点的 essential-four 原物理分支。零点 $w$ 恰邻 $A,B$。已付剩余图为

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g\ne0,\quad
K(w,u_C)=K(w,u_D)=0.
\tag{1}
$$

沿用
[degree2 精确权分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)、
[邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)、
[物理三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)、
[非邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)。

以已付 $G_{AB}$ 归一化活动边，写

$$
G_{AB}=1,\quad G_{CD}=Z,\quad
G_{AC}=p,\ G_{AD}=q,\ G_{BC}=r_{\rm edge},\ G_{BD}=t_{\rm edge},
$$

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
n=\delta^2=1-4\pi,\quad h=4\alpha-1.
\tag{2}
$$

$a,c,d,Z,\delta$ 是原单位。定义同一边均值坐标

$$
X=\frac{p+r_{\rm edge}-q-t_{\rm edge}}2,\quad
M=\frac{c(p+r_{\rm edge})+d(q+t_{\rm edge})}{2},
$$

$$
T=a(p-r_{\rm edge}-q+t_{\rm edge}),\qquad
\mathscr L=X-T-\delta Z.
\tag{3}
$$

结论是当前特征零原图中 $T$ 为单位。本证明不借用后来 $\mathscr L$、$\mathscr K$ 或 $h$ 的单位结论；也不反演任何新的多项式头。原物理条件只按此前已经证明的单位来源使用，全部未取值的 $H$/最高恒等和其他节点偏导仍保留。

## 2. 四 mean 与完整普通代入误差

[完整四均值呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)
给出四原 mean 的准确等价生成元

$$
I=\pi T\mathscr L-\alpha J,\quad J=5\alpha+1+4\pi Z-3M,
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
\tag{4}
$$

其普通原标签为

$$
I=\frac a2(E_A-E_B),\quad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac{\pi}{2}(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{5}
$$

现在只在待排条件 $T=0$ 上工作。令 $z=\pi Z$，并定义

$$
M_0=\frac{5\alpha+1+4z}{3},\qquad
\mathscr L_0=\frac{\delta(h+2z)}{12\pi}.
\tag{6}
$$

未取商时也有准确误差

$$
J=-I/\alpha,\qquad
M-M_0=I/(3\alpha),\qquad
\mathscr L-\mathscr L_0=\frac{B-2\delta J/3}{4\pi}.
\tag{7}
$$

以下上横线表示只把 $M,\mathscr L$ 换为 (6)，其余原权保持不变。这是普通仿射代入；(7) 保留全部原 $I,B$ 误差。

为后续新归一化，设

$$
x=\frac{\pi Z}{\alpha},\qquad \rho=\frac h\alpha=4-\alpha^{-1}.
\tag{8}
$$

$x$ 是旧单位，$\rho$ 不预先假定非零。准确 $C$ 缩放是

$$
\boxed{
\Gamma=\frac{3\overline C}{\alpha^2}
=\frac{3C+4I}{\alpha^2}
=\rho-16x-\frac{3nx^2}{\pi}.}
\tag{9}
$$

这里因子 $3$ 是原 $C$ 的真实尺度，不能省略。特别在原 mean 商中

$$
\frac n\pi=\frac{\rho-16x}{3x^2},
\qquad
D_0=\rho-16x+12x^2=\frac{3x^2}{\pi}+\Gamma.
\tag{10}
$$

本篇后续从 (9) 的原误差式推导，不从一个失配比例的代理多项式开始。

## 3. 全部四个真 $\mathcal C_i$ 的两差式

$\mathcal C_i$ 仍表示原节点三次势对独立普通三次矩的偏导。用原矩泛函写

$$
\mathcal C_i=
\frac12\sum_j a_jG_{ij}^3
-\frac32d_i\sum_j a_jG_{ij}^2+d_i^3+U_i^3,
\quad d_i=\sum_j a_jG_{ij}.
\tag{11}
$$

在 (1) 中 $U_A^3=U_B^3=g^3$，因此邻点两差中它们精确相消；非邻点 $C,D$ 的 $U_i$ 本来为零。

原 $N(w)$ 的行差给
$c(p-r_{\rm edge})+d(q-t_{\rm edge})=3a$。
在 $T=0$ 时

$$
p-r_{\rm edge}=q-t_{\rm edge}=3a,\qquad
X=\mathscr L+\delta Z,\quad d_A=M+a/2,\quad d_B=M-a/2.
$$

直接把这些式子代 (11)，得到完整普通恒等式

$$
D_A:=\frac{\mathcal C_A-\mathcal C_B}{a}
=-3M^2+3M+\frac{\alpha}{4}-1+3\pi X^2.
\tag{12}
$$

另记 $\mathscr K=M-3\alpha-2\pi Z$。从同一普通矩展开的两个外围三次式

$$
\mathcal C_C=
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,
$$

$$
\mathcal C_D=
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3,
$$

其中 $w_C=3\alpha+dT,w_D=3\alpha-cT$，在 $T=0$ 得

$$
D_C:=\mathcal C_C-\mathcal C_D
=\frac{9\alpha}{2}(2\mathscr K\mathscr L+\delta\mathscr L^2)
-\pi\delta Z^3.
\tag{13}
$$

所以本篇确实使用了四个真实活动三次偏导，而非另造的权多项式。

为把 (6) 的代入完整回返，令
$\Delta_M=M_0-M,\Delta_L=\mathscr L_0-\mathscr L$，则

$$
\overline Q-Q=
\Delta_M(-M_0-M+2\alpha)
+\pi\Delta_L(\mathscr L_0+\mathscr L),
$$

$$
\overline D_A-D_A=
\Delta_M[-3(M_0+M)+3]
+3\pi\Delta_L(\mathscr L_0+\mathscr L+2\delta Z),
$$

$$
\overline D_C-D_C=
9\alpha\Delta_M\mathscr L_0
+9\alpha\mathscr K\Delta_L
+\frac{9\alpha\delta}{2}\Delta_L(\mathscr L_0+\mathscr L).
\tag{14}
$$

式 (7) 使每个右端都是原 $I,B$ 倍，分母只有旧单位。

## 4. 三个新低次式及其完整原标签

普通展开 (9)、(12)–(14)，得到

$$
\mathcal Q=(\rho-4x)^2(\rho-4x-48x^2)
=\frac{432x^2}{\alpha^2}\overline Q
+\Gamma[(\rho+2x)^2-144x^2],
\tag{15}
$$

$$
\begin{aligned}
\mathcal R={}&
\rho^3+12\rho^2x-48\rho^2x^2-144\rho x^2-192\rho x^3\\
&-4288x^3-768x^4-864x^2\\
={}&\frac{144x^2}{\alpha^2}\overline D_A
+\Gamma(\rho+14x)^2,
\end{aligned}
\tag{16}
$$

$$
\begin{aligned}
\mathcal F={}&
(\rho-16x-24x^2)(\rho+2x)^2
-32x^3(\rho-16x+12x^2)\\
={}&
\frac{32\pi^2D_0}{\delta\alpha^3}\overline D_C
+12\pi\Gamma(\rho+2x)^2.
\end{aligned}
\tag{17}
$$

特别 (17) 只乘 $D_0$，没有倒它。式 (15)–(17) 中每个 $\Gamma$ 系数都保留了 $C$ 的准确普通误差。

设

$$
v=\rho-4x,\quad
A(x)=8x^2+16x+3,\quad B(x)=8x^2+10x+9.
$$

由两式普通相减

$$
E=\frac{\mathcal R-\mathcal Q}{24x}
=v^2-24x^2v-12xA(x).
\tag{18}
$$

同时 (17) 变为

$$
F=v^3-24x^2v^2-4x^2(27+80x)v-48x^3B(x).
\tag{19}
$$

因此本篇的全部新必要式恰为

$$
v^2(v-48x^2)=0,\qquad E=0,\qquad F=0,
\tag{20}
$$

而 (5)、(7)、(9)、(14)–(19) 给出了它们到四 mean、四原 $\mathcal C_i$ 的完整普通标签。这里只倒了 $a,\alpha,\pi,\delta,x$ 和有理常数；没有倒 $v$、$v-48x^2$ 或任何新头。

## 5. 两个 CRT 分量：保留平方零差

$x$ 已是原单位，故 $v^2$ 与 $v-48x^2$ 互素。显示恒等式为

$$
v^2-(v+48x^2)(v-48x^2)=(48x^2)^2.
\tag{21}
$$

所以可以在原环精确作这两个 CRT 分量；第一分量是 $v^2=0$，不能将它直接改成 $v=0$。

先模 $v$。由 (18)–(19) 得 $A(x)=B(x)=0$，因为 $x$ 是单位。两式有完全普通常数证书

$$
A(x)-B(x)=6(x-1),
$$

$$
27=A(x)-(8x+24)\frac{A(x)-B(x)}6.
\tag{22}
$$

原乘子也可在未模 $v$ 时显示保留：

$$
A(x)=-\frac E{12x}
+\frac{v(v-24x^2)}{12x},
$$

$$
B(x)=-\frac F{48x^3}
+\frac{v[v^2-24x^2v-4x^2(27+80x)]}{48x^3}.
\tag{23}
$$

代 (22) 得 $1=A_0+vL_0$，其中 $A_0$ 属于原 $E,F$ 理想，$L_0$ 为上述显示多项式组合。于是

$$
1=A_0(1+vL_0)+v^2L_0^2.
\tag{24}
$$

这在完整 $v^2$ 分量中返回 $1$，保留并排除了其全部二重厚度。

## 6. 第二分量的两个真实一元式

在 $v=48x^2$ 分量，先作普通一次式除法。直接代 (18)–(19) 得

$$
E(48x^2)=12x\,f(x),
\quad f(x)=96x^3-8x^2-16x-3,
$$

$$
F(48x^2)=48x^3\,h_3(x),
\quad h_3(x)=1152x^3-328x^2-118x-9.
$$

它们满足

$$
h_3(x)-12f(x)=-g(x),\qquad
g(x)=232x^2-74x-27.
\tag{25}
$$

代入与未代入式的差分别整除 $v-48x^2$；普通差商
$[E(v)-E(48x^2)]/(v-48x^2)$、
$[F(v)-F(48x^2)]/(v-48x^2)$
都是真多项式。因此 $f,g$ 来自同一原分量，不选任何根。

现用一次完全手写的整数多项式互素证明。模 $5$，令横线表示逐系数约化，则

$$
\bar f=x^3+2x^2+4x+2,\quad
3\bar g=q=x^2+3x+4.
$$

两步完整带余除法为

$$
\bar f=(x+4)q+(3x+1),\qquad
q=(2x+2)(3x+1)+2.
\tag{26}
$$

末常数 $2$ 非零。又 $f,g$ 的真实最高系数为 $96,232$，均为 $5$-adic 单位。如果它们在 $\mathbb Q[x]$ 有非恒定共同因子，取其本原整数形式；由 Gauss 引理，其最高系数模 $5$ 不消失，约化后仍是非恒定共同因子，和 (26) 矛盾。因此

$$
(f,g)=\mathbb Q[x].
\tag{27}
$$

这不是从一个任意模点排空直接外推特征零，而是由次数保持和完整模多项式 Bézout 证明两个明确整数多项式在 $\mathbb Q[x]$ 互素。没有运行程序，也不声称已实际输出未写出的巨大 $\mathbb Q$ 系数证书。

由 (25)–(27)，整个第二 CRT 分量同样为单位理想。结合 (21)–(24)，完整 (20) 原商为零。

## 7. 结论、附带单位与原范围

将第 4 节所有标签和第 2–3 节普通代入误差接回，得到原特征零单位图中

$$
(1)=(E_A,E_B,E_C,E_D,
\mathcal C_A,\mathcal C_B,\mathcal C_C,\mathcal C_D,T).
\tag{28}
$$

这里仍沿用原 $N(w)$ 行差、同一物理参数图及其已付单位。故 $T$ 在剩余 degree2 原商中为单位。

若再合并已经单独证明的 $\mathscr L$ 单位，则原 $I=0$ 给

$$
J=\frac{\pi}{\alpha}T\mathscr L
$$

也为单位。这只是原式的直接推论，不需要新计算。

本篇没有排除整个 degree2 图；新的 $T,J$ 单位之外，全部原物理三阶接触、活动节点余下偏导、十一 $H$ 梯度、最高恒等式、无穷远和 rank 条件继续保留。证明严格使用本篇从准确因子 $3$ 得到的新式 (15)–(20)；此前漏掉该因子的未发表中间多项式链已撤回，不属于本证明，也从未执行。

本篇纯纸证明；无数学程序执行，无旧目标复跑，无冻结尾续算。
