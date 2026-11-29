# R150：degree2 的 $nZ+2\delta T+4a^2$ 整面与完整四节点三次排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：完整原条件下的新整面排除。** 本文用同一四个原 mean、四个真正活动三次节点偏导和原 $g\ne0$，给出旧单位 $2(g/s)^3$ 的普通返回。所有缩放、差商和末常数均显示；不执行数学程序，不取任一代数根，不续任何旧尾。

## 1. 原图与新增条件

沿用当前 essential-four、四约化单位活动点和孤立零点的 degree2 剩余图：

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\qquad
K(w,u_C)=K(w,u_D)=0.
\tag{1}
$$

$a,c,d,g,s=K(u_A,u_B),K(u_C,u_D),\delta=d-c$ 均为已付原单位。以 $s$ 归一化活动 Gram，保持原实际代表不变，写

$$
G_{AB}=1,\quad G_{CD}=Z,\quad
G_{AC}=p,\ G_{AD}=q,\ G_{BC}=r_e,\ G_{BD}=t_e,
$$

$$
\alpha=a^2,\quad \pi=cd,\quad n=\delta^2=1-4\pi,\quad h=4\alpha-1,
\quad \gamma=g/s.
$$

使用原坐标

$$
M=\frac{c(p+r_e)+d(q+t_e)}2,\quad
T=a(p-r_e-q+t_e),\quad
X=\frac{p+r_e-q-t_e}{2},
$$

$$
\mathscr L=X-T-\delta Z,\qquad
\mathscr K=M-3\alpha-2\pi Z.
\tag{2}
$$

来源见
[degree2 精确分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)、
[邻边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)、
[非邻边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)、
[真实三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)
及[四 mean 完整呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)。

本篇另用刚由完整原条件证明的单位

$$
\mathscr S_2=\delta T+2\alpha
\tag{3}
$$

及其[完整整面排除来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-delta-T-plus-two-a-square-exclusion.md)。

本次新增条件面为

$$
\boxed{\Delta_2=nZ+2\delta T+4\alpha=0.}
\tag{4}
$$

下文从这个明确原条件面推出 $n=4\alpha$；不反过来声称整个 $n=4\alpha$ 面都具有本篇参数化。

## 2. 四个原 mean 与准确条件参数化

四个完整原 mean 可用精确等价接口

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
\tag{5}
$$

准确普通标签为

$$
I=\frac a2(E_A-E_B),\quad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac\pi2(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{6}
$$

设

$$
\nu=\frac{\delta T}{\alpha}+2,\quad
\xi=\frac{nZ}{2\alpha},\quad
\chi=\frac{\pi}{n},\quad
r=\frac{\pi\mathscr L}{\alpha\delta}.
\tag{7}
$$

$\nu=\mathscr S_2/\alpha$、$\chi$ 都是旧单位。$\Delta_2=2\alpha(\xi+\nu)$。

下面保留所有代入误差的普通来源。令

$$
I_*=I+\frac{\alpha B}{\delta},\qquad
E_K=\mathscr K+\alpha r(\nu+2),\qquad
E_h=h-2\alpha r(\nu+4)+4\alpha\chi\xi.
$$

直接从 (5) 得

$$
E_K=\frac{I_*}{\alpha},\qquad
E_h=-\frac{B}{\delta}-2E_K,
$$

$$
\boxed{
C+\alpha E_h+4\alpha E_K
=2\alpha^2\big[\nu r-2\chi\xi(\xi+\nu+1)\big].
}
\tag{8}
$$

写 $d_x=\xi+\nu=\Delta_2/(2\alpha)$。则 (8) 给

$$
E_r:=r+2\chi
=\frac{C+\alpha E_h+4\alpha E_K}{2\alpha^2\nu}
+\frac{2\chi}{\nu}d_x(1-\nu+d_x).
\tag{9}
$$

另有准确普通身份

$$
\boxed{
4\alpha-n=nE_h+2\alpha n E_r(\nu+4)-4\alpha n\chi d_x.
}
\tag{10}
$$

故在 (4) 的同一原 mean 商中，$r=-2\chi$、$\xi=-\nu$、$4\alpha=n$，全部厚度都保留。

令

$$
y=\nu+4.
$$

按原定义反向恢复得到

$$
\boxed{
\alpha=\frac n4,\quad
T=\frac{\delta(y-6)}4,\quad
Z=\frac{4-y}{2},\quad
\mathscr L=-\frac{\delta}{2},\quad
\mathscr K=\frac{\pi(y-2)}2,
}
$$

$$
\boxed{M=\frac34-\frac{\pi y}{2},\qquad X=-\frac{\delta y}{4}.}
\tag{11}
$$

没有选取 $a=\delta/2$ 或 $a=-\delta/2$；原 $a^2=n/4$ 的两个支都保留。

未使用的第四个 mean 没有丢掉。准确恒等式

$$
Q-C=-(M-3\alpha)^2+\frac{\alpha h}{4}
+\pi\mathscr L^2-\frac{\pi hT^2}{4\alpha}
\tag{12}
$$

在 (11) 中逐项相消为零。因而这确为整个条件面四 mean 的参数化，而不是只取其中三个必要式。

原 Gram 边可由同一反向式恢复：

$$
x_C=M+dX,\quad x_D=M-cX,\quad
w_C=3\alpha+dT,\quad w_D=3\alpha-cT,
$$

$$
p=x_C+\frac{w_C}{2a},\quad r_e=x_C-\frac{w_C}{2a},\quad
q=x_D+\frac{w_D}{2a},\quad t_e=x_D-\frac{w_D}{2a}.
\tag{13}
$$

所有条件替代的误差均由 (8)–(10) 的显示原标签及普通差商运输；只倒旧 $\alpha,\pi,n,\delta,\nu$。

## 3. 两个真正外围三次及新的单位头

完整原外围偏导为

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}
\tag{14}
$$

这是真正普通三次矩，见[原 $\mathscr L=0$ 排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)第 3 节。所有 $\mathcal C_i$ 在本篇按 $s^3$ 归一化。

在 (11) 中，

$$
w_C=\frac{\delta(dy-3)}4,\quad
w_D=\frac{\delta(3-cy)}4,
$$

$$
\mathscr K+d\mathscr L=\frac{d(cy-1)}2,\quad
\mathscr K-c\mathscr L=\frac{c(dy-1)}2,\quad h=-4\pi.
$$

因此用旧单位缩放

$$
F_C=\frac{32c}{\pi\delta}\mathcal C_C,\qquad
F_D=-\frac{32d}{\pi\delta}\mathcal C_D
\tag{15}
$$

后，完整原展开为

$$
\begin{aligned}
F_C={}&c^2(2d^2-d+2)y^3
-3c(2d^2-5d+5)y^2\\
&+3(2d^2-9d+8)y+2d-11,
\end{aligned}
$$

$$
\begin{aligned}
F_D={}&d^2(2c^2-c+2)y^3
-3d(2c^2-5c+5)y^2\\
&+3(2c^2-9c+8)y+2c-11.
\end{aligned}
\tag{16}
$$

其差与和给出同一个 $y$ 的两个原必要式

$$
D:=\frac{F_C-F_D}{\delta}
=(\pi-2)y^3+(15-6\pi)y^2-21y+2,
$$

$$
S:=F_C+F_D
=(4\pi^2-5\pi+2)y^3+(24\pi-15)y^2+(27-12\pi)y-20.
\tag{17}
$$

下文只用这两个完整原组合，不另选或丢弃根。

以下三个单位是在同一条件商内由真正的 $D$ 直接支付：

$$
D=2+y[(\pi-2)y^2+(15-6\pi)y-21],
$$

$$
D=(y-6)[(\pi-2)y^2+3y-3]-16,
$$

$$
D=(y-2)[(\pi-2)y^2+(11-4\pi)y+1-8\pi]+4n.
\tag{18}
$$

所以 $y,y-6,y-2$ 全为单位。这里不需另外借用此前的 $T,\mathscr K$ 或三次和头排除；(18) 自带完整普通原证书。

## 4. 原邻点三次的完整差和

必须保留原邻点的 $g^3$ 项。定义归一化原 $\gamma=g/s$，它是旧单位。对任一活动点，

$$
\mathcal C_i=d_i^3-\frac32d_i e_i
+\frac12\sum_j a_jG_{ij}^3+U_i^3,
$$

其中 $U_A=U_B=\gamma$、$U_C=U_D=0$。

整个原 degree2 图上，尚不施 (4)，直接得到

$$
\boxed{
\begin{aligned}
D_A:=\frac{\mathcal C_A-\mathcal C_B}{a}
={}&-3M^2+3M+\frac{\alpha}{4}-1\\
&+\frac{3\pi(\delta T+2\alpha)}{2\alpha}X^2
+\frac{\pi T^2(\delta T+6\alpha)}{8\alpha^2},
\end{aligned}}
\tag{19}
$$

$$
\boxed{
\mathcal C_A+\mathcal C_B
=3\alpha(1/2-M)
+\pi X\left[\delta X^2+3T+\frac{3\delta T^2}{4\alpha}\right]
+2\gamma^3.
}
\tag{20}
$$

为固定原来源，列出展开所需的同一真实迹。$d_A=M+a/2,d_B=M-a/2$，且

$$
e_A-e_B=-2a+6aM+\frac{2\pi TX}{a},
$$

$$
e_A+e_B=2(M^2+\pi X^2)+\frac{9\alpha}{2}
+\frac{\pi T^2}{2\alpha}.
$$

若 $c_{3,i}=\sum_j a_jG_{ij}^3$，则

$$
\begin{aligned}
c_{3,A}-c_{3,B}={}&-2a
+\frac3a[3\alpha(M^2+\pi X^2)+\pi T(2MX+\delta X^2)]\\
&+\frac{27\alpha^3+9\alpha\pi T^2+\pi\delta T^3}{4a^3},
\end{aligned}
$$

$$
\begin{aligned}
c_{3,A}+c_{3,B}={}&
2(M^3+3\pi MX^2+\pi\delta X^3)\\
&+\frac3{2\alpha}[9\alpha^2M+\pi MT^2+\pi XT(6\alpha+\delta T)].
\end{aligned}
\tag{21}
$$

代入原 $\mathcal C_i$ 定义逐项合并即为 (19)–(20)。这里没有用代理 compact 方程，也没有把 $g$ 的原零点贡献删掉。

在 (11) 中，原差式精确化为

$$
\boxed{
8D_A=-3-3\pi^2y^2(y-2)+\pi A(y),\qquad
A(y)=y^3-6y^2+15y-2.
}
\tag{22}
$$

## 5. 全部同点清分母与两个必要式

设

$$
L=y^2(y-6),\quad N=2y^3-15y^2+21y-2,\quad P=L\pi.
$$

则真正原式 $D$ 正好为

$$
D=P-N.
\tag{23}
$$

由 (18)，$L$ 已是这个原条件图的单位；没有暗除一个未知三次首项。

定义两个明确多项式

$$
\begin{aligned}
F={}&4N^2+N(y-6)(-5y^2+24y-12)\\
&+(2y^3-15y^2+27y-20)y(y-6)^2,
\end{aligned}
$$

$$
E=-3y^2(y-6)^2-3N^2(y-2)+NA(y)(y-6).
\tag{24}
$$

它们分别来自 $S$ 和真正邻点差 $D_A$。全部普通乘回为

$$
\begin{aligned}
y^3F={}&L^2S
-D\big[4y^3(P+N)+(-5y^3+24y^2-12y)L\big],\\
y^2E={}&8L^2D_A
-D\big[-3(P+N)y^2(y-2)+A(y)L\big].
\end{aligned}
\tag{25}
$$

所有分母只为 (18) 真正支付的 $y$。因此 $F,E$ 都属于原四 mean、$\Delta_2$ 和三个真实三次组合的理想。$E$ 的 $y$ 因子将在下一节用同一已付单位消去。

## 6. 显示因式和常数 $-1536$，不作未登记计算

令

$$
Q_y=y^2-6y+2,\quad
H=(y-2)Q_y,\quad R=(y+2)Q_y,
$$

$$
K_3=-10y^3+85y^2-164y+20,\qquad
J=15y^2-88y+20.
\tag{26}
$$

对 (24) 直接普通展开，精确身份为

$$
\boxed{F=8HR,\qquad E=yHK_3,\qquad K_3+10R=3J.}
\tag{27}
$$

例如

$$
F/8=y^6-12y^5+36y^4+24y^3-156y^2+96y-16,
$$

$$
E/y=-10y^6+165y^5-984y^4+2562y^3-2796y^2+936y-80.
$$

这些是显示的多项式乘法，不是软件因式分解记录。由 (25)、(27) 已有原 $HR$ 和 $HJ$：

$$
HR=F/8,\qquad HJ=\frac{E/y+10F/8}{3}.
\tag{28}
$$

接下来两条完整普通恒等式为

$$
(15y-13)Q_y-(y-1)J=-6,
$$

$$
J-(y+2)(15y-118)=256.
\tag{29}
$$

设

$$
a_0=15y-13,\quad b_0=-(y-1),\quad c_0=118-15y,
$$

$$
B_0=a_0Q_y+b_0c_0(y+2)+b_0J.
$$

把 (29) 相乘并完整分组，得

$$
\boxed{-1536=a_0c_0R+B_0J.}
\tag{30}
$$

乘 $H$，再代 (28)：

$$
\boxed{
-1536H=a_0c_0\,F/8
+B_0\,\frac{E/y+10F/8}{3}.
}
\tag{31}
$$

所以 $H$ 以完整普通乘子属于原理想。由 (18) 已支付的 $y-2$，严格得

$$
Q_y=0
\tag{32}
$$

在整个原条件商中成立。特别 (27) 中 $Q_y^2$ 的厚度没有被取 radical 删除；(31) 真正把所需一次 $Q_y$ 运回原理想。

## 7. 最后一个真三次返回原单位 $2\gamma^3$

设

$$
E_\pi=2\pi y-y+4.
$$

(23) 有准确普通分解

$$
\boxed{
E_\pi=(\pi y-2y+3)Q_y-D.
}
\tag{33}
$$

故 $E_\pi$ 也是原理想元素。

在整参数化 (11) 中，完整邻点和式 (20) 进一步满足普通身份

$$
\boxed{
\mathcal C_A+\mathcal C_B-2\gamma^3
=\frac n{32}\left[
(y-2+\pi y^2)E_\pi+(1-\pi y)Q_y
\right].
}
\tag{34}
$$

为逐项固定系数，直接代入 (20) 的左端先为

$$
\frac n{64}\left[
-12+24\pi y-\pi y\big((n+3)y^2-24y+36\big)
\right].
$$

用 $n=1-4\pi$ 展开，其括号严格等于

$$
2(y-2+\pi y^2)(2\pi y-y+4)
+2(1-\pi y)(y^2-6y+2),
$$

即 (34)。这里没有只在根上检查，也没有漏去原 $\gamma^3$ 项。

结合 (31)–(34)，真正的原单位被普通返回：

$$
\boxed{
2\gamma^3=
\mathcal C_A+\mathcal C_B
-\frac n{32}
\left[
(y-2+\pi y^2)\big((\pi y-2y+3)Q_y-D\big)
+(1-\pi y)Q_y
\right].
}
\tag{35}
$$

右端全部项已经有四原 mean、$\Delta_2$ 及四个真正原 $\mathcal C_i$ 的显示乘子。$\gamma=g/s$ 是原旧单位，所以原条件商为零。

## 8. 完整理想范围与保留条件

式 (8)–(10) 给条件参数化的全部原误差；(14)–(25) 给同一四三次的准确缩放和普通清分母；(27)–(35) 给完整常数及最后旧单位证书。若要逐项展开任何条件代入，使用通常的多变量 telescoping 差商

$$
F(x)-F(x^\circ)
=\sum_i(x_i-x_i^\circ)
\frac{F(x_1^\circ,\ldots,x_{i-1}^\circ,x_i,\ldots)
-F(x_1^\circ,\ldots,x_i^\circ,\ldots)}
{x_i-x_i^\circ}.
$$

每个商都是普通多项式，分母仅来自已经列出的原权单位；因此没有新增几何逆头。

结论是

$$
\boxed{
(E_A,E_B,E_C,E_D,\mathcal C_A,\mathcal C_B,
\mathcal C_C,\mathcal C_D,\Delta_2)=(1)
}
\tag{36}
$$

在 (1) 的原范围和已付 $\mathscr S_2$ 局部化中成立。故

$$
\boxed{\Delta_2=nZ+2\delta T+4\alpha}
$$

在当前完整原 degree2 商中为单位。

没有声称裸 $n=4\alpha$ 面整体排除；没有选取 $a$、$\delta$ 或 $Q_y$ 的任何单根；没有删除其它尚未支付的权或位置零面。原完整物理二次剩余除子、原 $H$/最高系数和全部原节点条件继续保留。这个新增原单位不等于 degree2 或 R150/ISP 的整体完成。
