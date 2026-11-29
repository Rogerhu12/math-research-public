# R150：零权和 kappa 零支的全 mean 双参数曲线及完整原节点输入

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**范围。** 在原三邻、$m\ne0$、完整活动 $K_4$ 的 $n=0,\kappa=0$ 支上，先前已普通支付 $\mu Q$、全部 D 值差、$M=2f/\mu+1$，并排除 $2Q/\mu^2=1$。规范 $\mu=1$ 后，本篇把全部原 mean 精确恢复到一个双参数曲线；同时给出在同一真实三点代数上形成全部原节点、原矩与零点二次式的有限输入。它没有执行程序，也没有宣布该曲线或整个 $n=0$ 面为空。

**2026-11-29 更正。** 原 $E_2$ 漏项 $+2bh^2$ 已补回；故本篇 (9) 旧末项与 (10) 旧末项分别取消。现 (9)、(10)、(10a) 才是完整原 mean 身份。其余坐标、单位、$E_0,E_1$ 恢复和节点构造不变。首次源码已因原桥断言失败而返回，其历史保留；见[原 mean 二次项更正](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-kappa-zero-mean-quadratic-term-correction.md)。

## 1. 已付真基与 all-mean 恢复

依赖[零权和 kappa 零支全 mean 及二分之一 D 二次值面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-full-means-and-half-D-quadratic-face-exclusion.md)。沿用其中形状参数
$$
c=2Q,\quad a=2-3c,\quad b=3c(1-c),\quad
\omega=W+c^2(1-c),\quad \lambda=2f,\quad M=\lambda+1,
$$
其中 $W=T_AT_BT_C$。现在
$$
c,\ c-1,\ b,\ \omega,\ W,\ M
$$
都是同一原商的普通单位。三个原 D 值的碰撞已完整处理，不再新增泛型假设。

真点代数、矩和 Gram 是
$$
x^3-ax^2-bx-\omega=0,\quad e=x^2-ax-b,\quad
xe=\omega,\quad e^2=\omega(x-a)-be,
\tag{1}
$$
$$
\tau_\triangle1=0,\quad \tau_\triangle x=1,\quad
\tau_\triangle x^2=a,\quad
\tau_\triangle e=\tau_\triangle xe=0,\quad
\tau_\triangle e^2=\omega,
$$
$$
H=\begin{pmatrix}0&1&0\\1&a&0\\0&0&\omega\end{pmatrix}.
\tag{2}
$$

引入
$$
r=\frac{\lambda}{M},\qquad t=\frac{ch}{M},\qquad
s=1-r=\frac1M,\qquad R=\frac{bc}{\omega}.
\tag{3}
$$
$s,R$ 均为原单位；$r,t$ 不预先作分母。前稿原 mean 的组合
$$
R_0=\omega\lambda^2+bcM^2+4c\omega Mh
$$
给
$$
\boxed{R=-r^2-4t.}
\tag{4}
$$

设
$$
A=(r+t)(r^2+t),\qquad H_0=4A-Rs^2,\qquad G_0=3A-Rs^2.
\tag{5}
$$
为避免歧义，$H_0,G_0$ 是本节的多项式，不是原节点 $H_i$ 或原 Gram。

完整第一 mean 在 (3)–(4) 中是
$$
\mathscr E_1=
\frac{c}{2Rs^2}
\left[12(1-c)A+R(3c-4)s^2\right].
\tag{6}
$$
因而它准确给
$$
3(1-c)H_0=Rs^2,\qquad
3cH_0=4G_0.
\tag{7}
$$
右侧及 $c,1-c$ 已付，所以 $H_0,G_0$ 是真正原单位。于是全源恢复为
$$
\boxed{
1-c=\frac{Rs^2}{3H_0},\quad
c=\frac{4G_0}{3H_0},\quad
M=\frac1s,\quad \lambda=\frac r s,\quad
h=\frac{t}{cs},\quad
\omega=\frac{3c^2(1-c)}R.}
\tag{8}
$$
另外
$$
W=\omega\left(1-\frac R3\right),
$$
所以 $3-R$ 也为单位。这些分母全部来自原商；没有反演 $r,t,r+t,r^2+t$。

## 2. 唯一剩余 mean 的完整多项式

定义
$$
J_0=-3r^3+2r^2-3r-6r^2t-10t-6t^2.
$$
原第二 mean 在 (3)–(4) 中可写成
$$
2s^2\mathscr E_2
=s(R-r-2)+(1-c)\left(J_0-\frac{18t^2}{R}\right).
\tag{9}
$$
将 (8) 代入并只乘已经支付的 $3H_0G_0/s$，得到
$$
\boxed{
\begin{aligned}
\Phi(r,t)={}&
3H_0G_0(R-r-2)
+sG_0(RJ_0-18t^2)\\
={}&6H_0G_0s\,\mathscr E_2.
\end{aligned}}
\tag{10}
$$
这给出了 $\Phi$ 的完整原 mean 标签，不能把它当成脱离原来源的另一个多项式。由于 $G_0$ 已是原单位，也可使用同一原来源的准确缩放
$$
\boxed{\Psi=\Phi/G_0
=3H_0(R-r-2)+s(RJ_0-18t^2)=6H_0s\,\mathscr E_2.}
\tag{10a}
$$
这里没有搜索或更换原来源对，只除一个已经付款的恢复单位。

原第零 mean 仍由前稿准确组合
$$
4\omega\left(\mathscr E_0-\frac{4c-3}{2}\mathscr E_1\right)
=-3WR_0
\tag{11}
$$
恢复。因此在旧单位的商中，(4)、(6)、(10) 与三条原 mean 等价；没有仅保存必要的一个投影后丢掉其它来源。

基本曲线的必要单位可合并为
$$
U_{\rm base}=sR H_0G_0(3-R).
\tag{12}
$$
除非后续用原条件付款，任何其它因子都仍须保留其零面。

## 3. 同一真实矩阵与原 N/P 的有限构造

由 (8) 恢复 $c,a,b,\omega,\lambda,h$，再置
$$
p=(2c-1)\lambda+\frac c2.
$$
原内部算子为
$$
\mathsf A=
\begin{pmatrix}
p&-ap-(a^2+b)\lambda-2\omega h&-bp-(\omega+ab)\lambda/2\\
\lambda&p+a\lambda&\omega h\\
h&ah-bp/\omega-(\omega+ab)\lambda/(2\omega)&-2p-a\lambda
\end{pmatrix}.
\tag{13}
$$
完整四点算子、原向量和原 scalar 是
$$
\mathsf D=
\begin{pmatrix}\mathsf A&(c,1,0)^{\mathsf T}\\(1,a+c,0)&0\end{pmatrix},
\quad
d_\triangle=p+c+(\lambda+1)x+he,\quad d_D=1,\quad
F=1+\lambda/2.
\tag{14}
$$
原三角节点的行在 $(1,x,e,D)$ 中是
$$
G_x=(U+px+Ve,\ p+\lambda x+he,\ V+hx+Je,\ x+c),
$$
$$
U=-2ap-(a^2+b)\lambda-2\omega h,\quad
V=-\frac{bp+(\omega+ab)\lambda/2}{\omega},\quad
J=-\frac{2p+a\lambda}{\omega}.
\tag{15}
$$

用完整四点 $\tau$ 和 (14) 定义
$$
N(X)=\frac12\tau((d-F1)X^2)-(\tau X)\tau(dX)
+F(\tau X)^2+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{16}
$$
(1) 的首一除法把 $N(G_x),P(G_x)$ 唯一化成实际三点代数中的二次元，记作 $\mathcal N,\mathcal P$。全部 D 交叉项都在 (14)–(16) 中，不能只在三点部分计算它们。

## 4. 同一个原 m、原邻值与全部必要来源

在任何原解的商中，
$$
N_i=-4m^3v_i^2,\qquad P_i=-8m^3v_i^3.
$$
旧 $m,v_i$ 都是单位，所以 $\mathcal N,\mathcal P$ 的乘法行列式是原单位。三个原二/三矩给
$$
M_3:=-\frac12\tau_\triangle\mathcal N=m^3,\qquad
v=\frac{\mathcal P}{2\mathcal N}.
\tag{17}
$$
这里 $\mathcal N^{-1}$ 是同一个实际三点代数中的逆，分母为已付的乘法行列式；(17) 不给三个点分别选择立方根。

于是必须同时保留以下有限原来源：
$$
\mathcal N^3+M_3\mathcal P^2=0
\quad\text{在真三点代数中的全部三个系数},
\tag{18}
$$
$$
\tau_\triangle(\mathcal P-2\mathcal N)=0,
\tag{19}
$$
$$
\tau_\triangle v-\frac12=0,\qquad
\tau_\triangle v^2-\frac12=0,\qquad
\tau_\triangle v^3-\frac12=0,
\tag{20}
$$
以及
$$
N\bigl((v,0)\bigr)=0,
\tag{21}
$$
其中 (21) 的零 D 坐标正是原孤立零点的 $U_D=0$，并且 $N$ 仍为 (16) 的完整四点二次式。

说明普通运输：由原 $C_i-2v_iH_i=0$ 和 $N_i$ 单位得到 (17)；原 $\tau v^2=1/2$ 给同一个 $M_3$。反向，
$$
\mathcal N+4M_3v^2
=\frac{\mathcal N^3+M_3\mathcal P^2}{\mathcal N^2},
$$
$$
\mathcal P+8M_3v^3
=\frac{\mathcal P(\mathcal N^3+M_3\mathcal P^2)}{\mathcal N^3}.
\tag{22}
$$
所以 (18) 的每个系数都能用同一原节点和已付单位回填；(19) 也直接来自同一原 $m$ 的二/三矩。所有来源的 ordinary 乘子都在该固定三点代数和 (12) 的恢复环中形成。

可以保留由其它原单位导出的额外单位支持，例如 $\det\mathsf A$、$\tau_\triangle\mathcal N$、$\det M_{\mathcal N}$、$\det M_{\mathcal P}$ 和原邻值及其差的范数；但不能只因一个计算中的头系数非零就把它当成原单位。若要使用原非仿射二次系数 $\gamma$，必须先用已付邻值评价基求出它并回引整仿射面排除，不能由恢复参数的名称猜测。

## 5. 当前准确边界

本篇完整支付的是 (8) 的同源双参数恢复、(10) 的原 mean 标签，以及 (13)–(22) 的全原节点输入。任何后续有限计算都应先形成指定的全部原来源，再保留普通回代和全部未付因子零面；本篇没有执行这种计算。

这条曲线尚未排空；另一 $\lambda=-1$ 支也没有被本篇处理。普通不变子空间问题仍开放。
