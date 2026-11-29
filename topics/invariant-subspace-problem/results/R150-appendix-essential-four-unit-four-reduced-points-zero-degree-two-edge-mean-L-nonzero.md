# R150：零点 degree2 剩余图的边均值变量 $\mathscr L$ 必为单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。


## 1. 本篇的准确分支

本篇继续 essential-four、四个约化单位活动点加一个孤立零单点的原物理分支。沿用
[degree2 精确权分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)、
[半权和分量排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md)、
[邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)、
[物理三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)、
[非邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)
的完整原范围。

零点 $w$ 恰邻活动点 $A,B$。已付剩余图为

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\quad c+d=1,\quad
K(w,u_A)=K(w,u_B)=g\ne0,
$$

$$
K(w,u_C)=K(w,u_D)=0,\qquad m=0.
\tag{1}
$$

$a,c,d,g,K(u_A,u_B),K(u_C,u_D),d-c$ 均为单位。其来源分别是原活动单位图、degree2 分量、两条整零边排除和完整物理最高式在 $w$ 的三阶接触。尤其 $d-c$ 的支付使用了真实物理五次极式；不在任意自由 Gram 环中无条件增加它。

以原邻边 $K(u_A,u_B)$ 归一化全部活动 Gram 项。写

$$
G_{AB}=1,\quad G_{CD}=Z,\quad
G_{AC}=p,\ G_{AD}=q,\ G_{BC}=r,\ G_{BD}=t,
$$

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
n=\delta^2=1-4\pi,\quad h=4\alpha-1.
\tag{2}
$$

原均值按邻边平方缩放，原节点三次偏导按其立方缩放。归一化只用已付原单位。

本篇的新结论是

$$
\boxed{\mathscr L\ne0,\qquad
\mathscr L=X-T-\delta Z.}
\tag{3}
$$

这里 $X,T$ 在下一节定义。$\mathscr L$ 是本 degree2 图的**边均值变量**；不是旧零叶压缩变量，也不是以前已经排除的平移奇异二次式条件。证明给出局部化原理想中非零常数 $1312$ 的完整普通组合链，因而覆盖 $\mathscr L=0$ 的全部厚度。

本篇不宣称整个 degree2 分支已空。其余 $\mathscr L\ne0$ 图、全部活动节点偏导、原物理位置、全部 $H$/最高系数及 rank 条件继续保留。

## 2. 同一原四均值的准确接口

令

$$
x=\frac{p+r}{2},\quad y=\frac{q+t}{2},\quad
X=x-y,\quad M=cx+dy,\quad
T=a[(p-r)-(q-t)].
\tag{4}
$$

原 $N(w)=0$ 的行差关系为

$$
c(p-r)+d(q-t)=3a.
$$

因此

$$
p-r=3a+\frac d aT,\qquad
q-t=3a-\frac c aT,
$$

$$
x=M+dX,\qquad y=M-cX.
\tag{5}
$$

[完整四均值呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)
给出与四个原活动 mean 精确等价的四式

$$
I=\pi T\mathscr L-\alpha J,\qquad
J=5\alpha+1+4\pi Z-3M,
$$

$$
B=4\pi\mathscr L+
\delta(2\alpha+1-2M+2\pi Z),
$$

$$
C=\alpha(8\alpha+1-4M)-\pi\delta Z(\delta Z+2T),
$$

$$
Q=-M^2+2\alpha M+\frac{3\alpha}{4}
+\pi\left[\mathscr L^2-(T+\delta Z)^2+\frac{T^2}{4\alpha}\right].
\tag{6}
$$

其显示普通来源为

$$
I=\frac a2(E_A-E_B),\qquad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac{\pi}{2}(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{7}
$$

所有分母均为原活动单位。反向亦已给出，所以本篇不把某一替代均值模型当作原条件。

以下在原局部化环对 $\mathscr L,I,B,C,Q$ 取商；每一步仍会注明所除单位。由 $\alpha,\delta$ 可逆，$I=B=0$ 给

$$
J=0,\quad
M=\alpha+\frac12+\pi Z,\quad
\pi Z=-\frac h2,\quad M=1-\alpha.
\tag{8}
$$

其中 $Z,\pi$ 已付非零，所以在这个条件图上 $h=-2\pi Z$ 为单位；本证明不必额外借用全图半权排除。

设

$$
U=\delta T.
$$

由 $C=0$ 及 (8) 得

$$
nZ+2U=-6\alpha.
\tag{9}
$$

由 $Q=0$ 得

$$
\pi T^2=\alpha(4-15\alpha).
\tag{10}
$$

准确地说，在前述线性关系商中，

$$
Q=-\frac h{4\alpha}
[\pi T^2-\alpha(4-15\alpha)].
\tag{11}
$$

乘子 $-4\alpha/h=2\alpha/(\pi Z)$ 只有已付原分母。

## 3. 两个真正外围 $\mathcal C$ 偏导

本节直接展开原节点普通三次矩，固定新增输入来源。记

$$
w_C=3\alpha+dT=a(p-r),\qquad
w_D=3\alpha-cT=a(q-t),\qquad
\mathscr K=M-3\alpha-2\pi Z.
\tag{12}
$$

由于 $w$ 不邻 $C,D$，这两个节点的普通三次偏导没有 $g^3$ 项。它们是

$$
\mathcal C_C=\Lambda[(pX_A+rX_B+ZX_D)^3],
\quad
\mathcal C_D=\Lambda[(qX_A+tX_B+ZX_C)^3],
\tag{13}
$$

其中 $X_A,X_B$ 的原权为 $a,-a$，其余原权为 $c,d$。普通矩为
$\Lambda X_i=a_i$、
$\Lambda X_i^2=a_i(a_i-\tfrac12)$、
$\Lambda X_i^3=a_i(a_i-\tfrac12)(a_i-1)$；
不同指标相乘。

对零和两原子，令 $w=a(p-r)$、$x=(p+r)/2$，直接得

$$
\Lambda[(pX_A+rX_B)^2]=w^2-xw,
$$

$$
\Lambda[(pX_A+rX_B)^3]
=\left(1+\frac1{8\alpha}\right)w^3-3xw^2+\frac32x^2w.
$$

再加入第三原子并配方，得到整个 (1) 图上的普通原身份

$$
\boxed{
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}}
\tag{14}
$$

例如 $x-d_C=\mathscr K+d\mathscr L$，
$y-d_D=\mathscr K-c\mathscr L$；
这里 $d_C=w_C+dZ$、$d_D=w_D+cZ$ 为原活动行均值。式 (14) 没有对 $w_C,w_D,T,\mathscr L$ 作反演。

在 $\mathscr L=0$ 和 (8) 中，$\mathscr K=0$。定义

$$
R_C=w_C^3-6\alpha Z w_C-2\alpha\delta Z^2,\qquad
R_D=w_D^3-6\alpha Z w_D+2\alpha\delta Z^2.
\tag{15}
$$

两者与真正原偏导的尺度为

$$
R_C=\frac{4\alpha}{\pi Z}\mathcal C_C,\qquad
R_D=\frac{4\alpha}{\pi Z}\mathcal C_D.
\tag{16}
$$

这是条件商中的完整普通身份，乘子只倒已付 $\pi Z$。因此后续每一个消元式均来自原四 mean 和这两个真实外围偏导；没有新增代理多项式。

## 4. 不除新头的二次消元

令 $z_0=-Z/2$。由 (8)–(9) 得

$$
4\pi z_0=h,\quad nz_0=U+3\alpha,\quad
z_0=U+7\alpha-1.
\tag{17}
$$

将 (10) 乘 $4nz_0$，得到原均值组合

$$
W=hU^2-4\alpha(4-15\alpha)(U+3\alpha)=0.
\tag{18}
$$

另一方面，两个实际 $w_C,w_D$ 满足

$$
w_C+w_D=U+6\alpha,\quad
w_Cw_D=\alpha(3U+24\alpha-4),
$$

$$
cw_C+dw_D=3\alpha,\quad
cw_C^2+dw_D^2=\alpha(4-6\alpha).
\tag{19}
$$

由此普通展开 (15)，其和与原权加权和恰为

$$
R_C+R_D=(U+6\alpha)Q_U,\qquad
Q_U=U^2+15\alpha U+48\alpha^2,
\tag{20}
$$

$$
cR_C+dR_D=\alpha J_U,\qquad
J_U=8U^2+(101\alpha-4)U+312\alpha^2-24\alpha.
\tag{21}
$$

关键是不能从 (20) 直接除 $U+6\alpha$。此处使用完整普通身份

$$
J_U-(U+6\alpha)(8U+53\alpha-4)=-6\alpha^2.
\tag{22}
$$

将其乘 $Q_U$ 并用 (20)，得到

$$
6\alpha^2Q_U
=(8U+53\alpha-4)(R_C+R_D)-J_UQ_U.
\tag{23}
$$

$\alpha$ 是旧单位，所以 $Q_U$ 已属于原理想；没有删除 $U+6\alpha=0$。

接着两次普通相减给

$$
L_U=8Q_U-J_U
=(19\alpha+4)U+24\alpha(3\alpha+1),
\tag{24}
$$

$$
W-hQ_U=-\alpha(U+12\alpha^2).
\tag{25}
$$

这里也不反演 $19\alpha+4$、$3\alpha+1$ 或 $T$。

## 5. 原常数 $1312$ 的完整证书

只以原单位 $\alpha$ 设 $x_0=U/\alpha$。由 (23)–(25) 得三个有原来源的式子

$$
F_2=x_0^2+15x_0+48=\frac{Q_U}{\alpha^2},
$$

$$
G_1=(19\alpha+4)x_0+24(3\alpha+1)=\frac{L_U}{\alpha},
$$

$$
H_1=x_0+12\alpha=\frac{hQ_U-W}{\alpha^2}.
\tag{26}
$$

全部后续除法仅为非零有理常数。定义

$$
J_2=(19x_0+72)H_1-12G_1
=19x_0^2+24x_0-288,
$$

$$
L_1=\frac{19F_2-J_2}{3}=87x_0+400.
\tag{27}
$$

最后的普通乘回是

$$
\boxed{
1312=7569F_2-(87x_0+905)L_1.
}
\tag{28}
$$

式 (7)、(11)、(14)、(16)、(18)、(20)–(28) 构成从四个原 mean 和两个真正外围 $\mathcal C$ 偏导出发的完整有限组合。每次条件代入的误差均是已显示的 $\mathscr L,I,B,C,Q$ 倍；所有局部化分母只来自 $a,c,d,Z,\delta$ 和有理常数。

因为在当前特征零原环中 $1312\ne0$，故

$$
(1)=(E_A,E_B,E_C,E_D,\mathcal C_C,\mathcal C_D,\mathscr L)
\tag{29}
$$

成立于 (1) 的已付单位局部化环。这里省略的记号仅是同一环原定义与原 $N(w)$ 行差关系；没有增加非原方程。特别不需要选择任何因式根、取 radical、或只在约化点上做除法。

## 6. 已得推进与保留的边界

$\mathscr L$ 因而在剩余 degree2 原商中为单位。这是一个新的完整条件面排除，保留全部原幂零厚度，不是一次数值或模素数检验。

证明中 $T=0$、$J=0$、$w_C=0$、$w_D=0$ 以及 $19\alpha+4=0$ 均未预删。原邻点的 $\mathcal C_A,\mathcal C_B$、其余活动普通偏导和完整物理三阶接触仍可进一步使用。本篇没有声称这些剩余条件已经相容或已被排除，也没有把局部原单位推进当作 R150/ISP 的整体完成。

本篇纯纸证明，无数学程序执行、无已完成目标复跑、无冻结尾续算。
