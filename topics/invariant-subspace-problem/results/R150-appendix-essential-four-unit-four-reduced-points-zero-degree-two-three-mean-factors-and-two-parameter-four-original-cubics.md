# R150：degree2 全剩余四 mean 的三因子及两参数原四三次模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

本文给出一个整图原结构结论：在目前已经排除的单位边界之外，归一化的四 mean 有准确的两参数有理重建；四个真正活动三次偏导精确变为三个纯参数原式和一个保留原 $g^3$ 的尺度式。所有平方根、旧单位像和完整物理条件保留。本文不执行任何消元或数学程序，也不声称剩余图为空。

## 1. 同一原范围

零点 $w$ 恰邻活动点 $A,B$，四活动权为

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\qquad
K(w,u_C)=K(w,u_D)=0.
$$

用原邻边单位 $s=K(u_A,u_B)$ 归一化 Gram，记

$$
\alpha=a^2,\quad \pi=cd,\quad
\delta=d-c,\quad n=\delta^2=1-4\pi,\quad h=4\alpha-1,
$$

$$
M=\frac{c(G_{AC}+G_{BC})+d(G_{AD}+G_{BD})}{2},
$$

$$
T=a(G_{AC}-G_{BC}-G_{AD}+G_{BD}),\quad
X=\frac{G_{AC}+G_{BC}-G_{AD}-G_{BD}}2,
$$

$$
Z=G_{CD},\quad \mathscr L=X-T-\delta Z,\quad
\mathscr K=M-3\alpha-2\pi Z,\quad \gamma=g/s.
\tag{1}
$$

原 $N(w)=0$ 行差 $c(G_{AC}-G_{BC})+d(G_{AD}-G_{BD})=3a$ 一直保留。

使用已证明的原单位 $a,c,d,g,s,Z,\delta,h,T,\mathscr L,\mathscr K$，以及

$$
\mathscr S_2=\delta T+2\alpha,\quad
\Delta_1=nZ+\delta T+4\alpha,\quad
\Delta_2=nZ+2\delta T+4\alpha.
\tag{2}
$$

后三者分别来自
[$\mathscr S_2$ 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-delta-T-plus-two-a-square-exclusion.md)、
[$\Delta_1$ 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-n-Z-plus-delta-T-plus-four-a-square-exclusion.md)、
[$\Delta_2$ 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-n-Z-plus-two-delta-T-plus-four-a-square-exclusion.md)。
不在没有这些原来源的自由 Gram 环中擅自增加单位。

## 2. 四个原 mean 的精确接口

沿用[完整四 mean 呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)的原多项式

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

它们的准确普通原乘子为

$$
I=\frac a2(E_A-E_B),\quad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac\pi2(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{4}
$$

反向亦已给出，因而是普通局部化理想等式。

定义新坐标

$$
\nu=\frac{\delta T}{\alpha}+2,\quad
x=\frac{nZ}{2\alpha},\quad
\chi=\frac{\pi}{n},\quad
r=\frac{\pi\mathscr L}{\alpha\delta},\quad
\Omega=x+\nu+1.
\tag{5}
$$

$\nu,x,\chi,r$ 皆为原已付单位。由 $I,B,C$ 的完整普通身份，

$$
\mathscr K=-\alpha r(\nu+2),\quad
\frac h\alpha=2r(\nu+4)-4\chi x,
$$

$$
\boxed{r=\frac{2\chi x\Omega}{\nu}.}
\tag{6}
$$

特别 $\nu+2$ 由原 $\mathscr K$ 单位支付，$\Omega$ 由 (6) 和旧 $r,\nu,\chi,x$ 支付。

误差标签可原样保留：设

$$
E_K=\mathscr K+\alpha r(\nu+2),\quad
E_h=h-2\alpha r(\nu+4)+4\alpha\chi x,
$$

则

$$
E_K=\frac{I+\alpha B/\delta}{\alpha},\quad
E_h=-\frac B\delta-2E_K,
$$

$$
C+\alpha E_h+4\alpha E_K
=2\alpha^2[\nu r-2\chi x(x+\nu+1)].
\tag{7}
$$

因此 (6) 并非一条只在点集上成立的消元。

## 3. 完整第四 mean 的三个因子

设

$$
U=(\nu+2)x+\nu^2+\nu+2,\qquad
V=(\nu+4)x+(\nu+2)^2.
$$

用准确原恒等式

$$
Q-C=-(M-3\alpha)^2+\frac{\alpha h}{4}
+\pi\mathscr L^2-\frac{\pi hT^2}{4\alpha},
$$

以及 (6)，可逐项得到

$$
\frac{\nu^2(Q-C)}{\alpha^2\chi x}
=-4\chi xU^2+\nu V[1-\chi(\nu-2)^2]+4x\Omega^2.
\tag{8}
$$

全部系数分母都已支付。两个普通多项式身份是

$$
\nu V+4x\Omega^2=(2\Omega-\nu)^2(\Omega-1),
$$

$$
4xU^2+\nu V(\nu-2)^2
=(\nu+2)(2\Omega-\nu)(\Omega-1)
[2(\nu+2)\Omega-\nu(\nu+10)].
$$

故完整 (8) 精确因式为

$$
\boxed{
\begin{aligned}
\frac{\nu^2(Q-C)}{\alpha^2\chi x}
={}&(2x+\nu+2)(x+\nu)\\
&\cdot\big[2x+\nu+2
-\chi(\nu+2)\{2(\nu+2)x+(\nu-2)^2\}\big].
\end{aligned}}
\tag{9}
$$

(8)–(9) 在 $I,B,C$ 商中成立；(7) 给全部普通误差。没有软件因式分解或原式重跑。

前两个因子恰为

$$
2x+\nu+2=\Delta_1/\alpha,\qquad
x+\nu=\Delta_2/(2\alpha).
\tag{10}
$$

它们已经由完整原条件支付，而非在 (9) 中凭一般位置删除。因此整原剩余图上第三个因子为零。定义

$$
A=2x+\nu+2,\qquad B_0=2(\nu+2)x+(\nu-2)^2.
$$

完整普通关系为

$$
\boxed{A=\chi(\nu+2)B_0.}
\tag{11}
$$

由于 $A,\chi,\nu+2$ 是已付原单位，$B_0$ 也被 (11) 真正支付。无需反演任一未付 norm 或猜测某个首项。

## 4. 原四 mean 的两参数有理恢复

设

$$
N=(\nu+2)B_0+4A,\qquad
D=\nu(\nu+2)B_0-AxV.
$$

准确恢复式为

$$
\boxed{
\chi=\frac{A}{(\nu+2)B_0},\quad
n=\frac{(\nu+2)B_0}{N},\quad
\pi=\frac A N,
}
$$

$$
\boxed{
r=\frac{2Ax\Omega}{\nu(\nu+2)B_0},\qquad
\alpha=\frac{\nu(\nu+2)B_0}{4D}.
}
\tag{12}
$$

所有新写出的分母都来自原已付单位：

$$
N=\frac{(\nu+2)B_0}{n},\qquad
D=\frac{\nu(\nu+2)B_0}{4\alpha}.
\tag{13}
$$

式 (13) 在整原剩余商里是普通乘法身份，给真逆。特别不先排 $D=0$ 后才声明参数化；其零面已被这些原等式和旧 $\alpha,n$ 单位排除。

还必须保留两个原平方关系

$$
\delta^2=n,\qquad a^2=\alpha,\qquad
c=\frac{1-\delta}{2},\quad d=\frac{1+\delta}{2}.
\tag{14}
$$

$a,\delta$ 及其导数 $2a,2\delta$ 都为单位，因此这是完整的两个无分歧二次环境，所有符号同时保留。$cd=\pi$ 自动成立，原 $c,d$ 单位仍以其实际像保留。

同一原 Gram 坐标按

$$
T=\frac{\alpha(\nu-2)}{\delta},\quad
Z=\frac{2\alpha x}{n},\quad
\mathscr L=\frac{\alpha\delta r}{\pi},
$$

$$
\mathscr K=-\alpha r(\nu+2),\quad
M=\alpha[3+4\chi x-r(\nu+2)],\quad
X=\mathscr L+T+\delta Z
\tag{15}
$$

恢复。最后令

$$
x_C=M+dX,\quad x_D=M-cX,\quad
w_C=3\alpha+dT,\quad w_D=3\alpha-cT.
$$

原四条 cross 边分别是

$$
G_{AC}=x_C+\frac{w_C}{2a},\quad
G_{BC}=x_C-\frac{w_C}{2a},
$$

$$
G_{AD}=x_D+\frac{w_D}{2a},\quad
G_{BD}=x_D-\frac{w_D}{2a}.
\tag{16}
$$

这些重建式没有额外除以 $w_C,w_D$；它们在当前完整原图中已由[两个真正外围三次头](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-individual-cubic-heads-and-residual-quadratic-divisor.md)支付，不能重新称为未决零面。其准确乘积像为

$
 w_Cw_D=\frac{\alpha^2}{4n}
 \big[n(\nu+4)^2-(\nu-2)^2\big].
$

故方括号也是必须保留的已付单位像。同样，[外围总头](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-peripheral-cubic-sum-head-unit.md)给
$\mathscr S_6=\delta T+6\alpha=\alpha(\nu+4)$，所以 $\nu+4$ 为旧单位像。它的同源单位

$
 h+2\pi Z=\frac{4\alpha\chi x(\nu+4)\Omega}{\nu}
$

也随同保留。$J=\pi T\mathscr L/\alpha$ 的已付单位性直接由 (3) 的 $I$ 返回。这里将来自原三次证书的单位条件带入 mean 底图，不误称仅靠四 mean 已经证明这些单位。

反向由原坐标 (5) 返回 $\nu,x$，逐式恢复 $\chi,r,n,\alpha$ 和 (15)–(16)。在 (12)–(16) 中再代入 (7) 和 (9)，四个原 mean 都普通返回零。因此得到的是同一个归一化原 mean 图的双向结构，不是单向的必要投影。

其底参数图须明确局部化所有原已付单位的实际像。例如 $T$ 的像使 $\nu-2$ 为单位；原 $h$ 给

$$
\frac h\alpha=\frac{4\chi xV}{\nu},
$$

从而 $V$ 也是已付像。不得把未列或未证的其它多项式默认为单位。

## 5. 完整四三次的三个纯参数式与原尺度

现在保留真正四个原活动三次偏导。它们的完整普通形式为

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3,
\end{aligned}
\tag{17}
$$

$$
\begin{aligned}
F_A:=\frac{\mathcal C_A-\mathcal C_B}{a}
={}&-3M^2+3M+\frac\alpha4-1\\
&+\frac{3\pi(\delta T+2\alpha)}{2\alpha}X^2
+\frac{\pi T^2(\delta T+6\alpha)}{8\alpha^2},
\end{aligned}
\tag{18}
$$

$$
\mathcal C_A+\mathcal C_B
=3\alpha(1/2-M)
+\pi X\left[\delta X^2+3T+\frac{3\delta T^2}{4\alpha}\right]
+2\gamma^3.
\tag{19}
$$

原完整 $d/e/c_3$ 推导及原 $\gamma=g/s$ 的尺度见
[$\Delta_2$ 排除证明](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-n-Z-plus-two-delta-T-plus-four-a-square-exclusion.md)
第 4 节。这里的 $\gamma^3$ 不删除，也不设 $\gamma=1$。

定义

$$
F_S=\frac{\mathcal C_C+\mathcal C_D}{\alpha^3},
\qquad
F_D=\frac{\delta(\mathcal C_C-\mathcal C_D)}{\alpha^3},
$$

$$
G=-\frac12\left[
3\alpha(1/2-M)+
\pi X\left(\delta X^2+3T+\frac{3\delta T^2}{4\alpha}\right)
\right].
\tag{20}
$$

在 (12)–(16) 中，$F_A,F_S,F_D,G$ 全部是 $\nu,x$ 的纯有理参数式，既不含 $a$ 的符号，也不含 $\delta$ 的符号。

为显示外围两个纯参数式，令

$$
v=\nu-2,\quad w=\nu+4,\quad
w_0=w/2,\quad w_1=v/2,
$$

$$
u_0=\frac1{2\chi}-\nu-2,\quad
u_1=\frac1{2\chi},\quad H_0=h/\alpha.
$$

则 (17) 的完整偶、奇组合分别为

$$
\begin{aligned}
F_S={}&
3r^2\left[w_0u_0^2+
\frac{w_0u_1^2+2w_1u_0u_1}{n}\right]
-\frac{12\chi x^2w_0}{n}\\
&-\frac{H_0}{4}
\left[w_0^3+\frac{3w_0w_1^2}{n}\right],
\end{aligned}
$$

$$
\begin{aligned}
F_D={}&
3r^2\left[w_1u_0^2+\frac{w_1u_1^2}{n}
+2w_0u_0u_1\right]
-\frac{12\chi x^2w_1}{n}\\
&-\frac{H_0}{4}
\left[3w_0^2w_1+\frac{w_1^3}{n}\right]
-\frac{8\chi x^3}{n}.
\end{aligned}
\tag{21}
$$

这直接来自
$w_C/\alpha=w_0+w_1/\delta$、
$w_D/\alpha=w_0-w_1/\delta$、
$(\mathscr K+d\mathscr L)/\alpha=r(u_0+u_1/\delta)$
及其共轭，不作结果式或根选择。

相同地，令

$$
X_0=r/\chi+\nu-2+2x,\qquad X=\alpha X_0/\delta,
$$

便可在 (18)–(20) 消去所有 $\delta$：
$\delta T=\alpha v$、$X^2=\alpha^2X_0^2/n$，
且

$$
\pi X\left(\delta X^2+3T+\frac{3\delta T^2}{4\alpha}\right)
=\chi\alpha^2X_0
\left(\alpha X_0^2+3v+\frac{3v^2}{4}\right).
\tag{22}
$$

## 6. 双向原理想，不假自由或有限点数

四个真实三次的反向恢复完整为

$$
\mathcal C_C=\frac{\alpha^3}{2}(F_S+F_D/\delta),\quad
\mathcal C_D=\frac{\alpha^3}{2}(F_S-F_D/\delta),
$$

$$
\mathcal C_A=(\gamma^3-G)+\frac a2F_A,\quad
\mathcal C_B=(\gamma^3-G)-\frac a2F_A.
\tag{23}
$$

因此在完全相同的原 mean 参数图中，

$$
\boxed{
(\mathcal C_A,\mathcal C_B,\mathcal C_C,\mathcal C_D)
=(F_A,F_S,F_D,\gamma^3-G).
}
\tag{24}
$$

所有系数逆仅为原 $a,\alpha,\delta$ 和有理常数。清任何 (12) 的分母时，均可用 (11)、(13) 和保留的旧单位像乘回；不存在以未知分母 norm 冒充新单位的步骤。

$\gamma$ 在原模型非零。只有在施加 $\gamma^3=G$ 的同一条件商后，才可以把 $G$ 付为单位。未施这条原式的裸两参数环中，不能提前删除 $G=0$。

(14) 的两平方关系和 $\gamma^3=G$ 给出了保所有原符号、尺度的有限环境；施加其余原式后不宣称自由秩不变。尤其不把这几个归一化 Gram 坐标的结构算作全部物理位置或矩阵轨道的点数。

## 7. 继续保留的真正物理输入

(24) 是完整四三次的精确替换，但不是原临界问题的全部条件。四个原节点的一、二阶普通偏导、原六 mean 的既刊双向来源、全部十一 $H$ 和十六最高系数、真实五列物理位置及 rank 条件仍保留。

特别，真实极式的

$$
q_A-q_B=\ell_w^3D_2,\qquad
R^3+\frac{\pi\delta}{2}V^3=0\quad\bmod D_2
$$

仍是同一点的物理约束；不能从一个自由 Gram 解任择四个物理位置补上，也不能删除已保留的 $D_2\cap V=0$ 例外。

本文提供的是一个保完整来源的新两参数原输入接口。没有执行 $F_A,F_S,F_D$ 的联合消元、因式分解或投影，不预报它们互素、有限或排空；没有重做旧 unit211 或任何冻结尾。
