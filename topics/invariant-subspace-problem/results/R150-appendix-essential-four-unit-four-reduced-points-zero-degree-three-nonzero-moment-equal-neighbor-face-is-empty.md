# R150：三邻非零矩的相等邻值闭面由原 mean 与节点三次式排空

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在 essential-four、四个约化单位活动点及一个孤立零点的原模型中，零点恰邻三个活动点且 $m\ne0$ 时，任一归一邻值 $v_i=U_i/(2m)$ 等于 $1$ 的整个闭面均为空，包含原闭面的幂零厚度。因而在这一完整原分支的商中，三个 $1-v_i$ 及三个邻值差都成为单位，先前条件性的三点插值开图覆盖整个剩余分支。

证明只用原方程的普通组合、旧单位和有限幂零反演；没有数学程序执行，不删半权或零活动边，也不以四支点／零叶图的排除替代本分支。三个邻值互异的插值图仍未排空。

## 1. 原来源与首先要排除的相等值模型

沿用[三邻非零矩与六次差碰撞](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)和[原五点 Gram 与完整梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)的同一物理来源。四个活动权 $a,b,c,d$ 均为单位、权和为 $1$；活动 Gram 矩阵 $G$ 对称且对角为零。记

$$
\tau X=aX_A+bX_B+cX_C+dX_D,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d),
$$

$$
d_i=(\mathsf D1)_i,\qquad F=\frac12\tau d,\qquad
e_i=\sum_j a_jG_{ij}^2.
\tag{1}
$$

这里下标 $d_i$ 是原行和，单独的 $d$ 是第四个权。原全部 mean 支付

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i=0.
\tag{2}
$$

原最高式在活动点的值支付

$$
\mathcal C_i=d_i^3-\frac32d_i e_i
+\frac12\sum_j a_jG_{ij}^3+U_i^3=0.
\tag{3}
$$

原 $H$ 方程在零点的值为 $N_B(U)=0$，其中

$$
N_B(X)=\frac12\tau((d-F)X^2)
-\tau X\,\tau(dX)+F(\tau X)^2
+\frac14\tau(X\mathsf DX).
\tag{4}
$$

这些都是先取原梯度再代物理模型的必要方程；(3) 也直接等于原完整最高多项式的节点评价。普遍来源另见[三邻零矩稿第 2 节](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-moment-double-difference-classification.md)，此处不使用该稿的 $m=0$ 分类。

先证明如下更小的代数系统已经不相容：

$$
U_A=U_B=U_C=g,\quad U_D=0,\quad
a+b+c=d=\frac12,\quad abc\,g\ \text{可逆},
\tag{5}
$$

同时保留 (2)、(3)、(4)。证明允许底环有幂零；不是只在约化复点上作反证。第 7 节再把这个结论返还到原来尚有六次差厚度的闭面。

## 2. 原 $H(w)$、mean 与三点内部块的准确归约

令 $p=(a,b,c)^{\mathsf T}$，$\mathsf A$ 为 $A,B,C$ 的内部 Gram 块，$t_i=G_{iD}$，并置

$$
s=\mathsf A p,\qquad v=p^{\mathsf T}t=d_D.
\tag{6}
$$

由 (1) 有

$$
d_i=s_i+\frac12t_i\ (i=A,B,C),\qquad
2F=p^{\mathsf T}s+v.
\tag{7}
$$

将 (5) 代入同一个 (4)，逐项得到

$$
N_B(U)=\frac{g^2}{4}(2F-v).
\tag{8}
$$

只除旧单位 $g$ 后，原 $H(w)$ 因而支付

$$
v=2F,\qquad p^{\mathsf T}s=0.
\tag{9}
$$

定义内部行式

$$
E_i^N=\sum_{j=A,B,C}p_j\mathsf A_{ij}^2
-2(\mathsf A\operatorname{diag}(p)s)_i-2s_i^2.
\tag{10}
$$

原第四个 mean 和其余三个 mean 准确化为

$$
E_D=-2p^{\mathsf T}(t\,s)=0,
\tag{11}
$$

$$
E_i=E_i^N+2(v-t_i)s_i
-(\mathsf A\operatorname{diag}(p)t)_i=0
\quad(i=A,B,C).
\tag{12}
$$

例如 (11) 中，$e_D=p^{\mathsf T}(t^2)$ 与
$2(\mathsf Dd)_D=2p^{\mathsf T}(ts)+p^{\mathsf T}(t^2)$
的平方项完全抵消；$-2v^2+4Fv$ 由 (9) 消失。(12) 同样保留了完整 $t$ 项，并未先删第四列。

## 3. 由原三次式给出的普通非零内部边覆盖

本节不借“存在一个非零边”的点集结论。直接在原商中支付一个单位理想。

设

$$
x=G_{AB},\qquad y=G_{AC},\qquad t=t_A,\qquad
\beta(z)=z(z-\tfrac12),\quad
\gamma(z)=z(z-\tfrac12)(z-1).
$$

因为 $d=1/2$，将原 (3) 的 $A$ 行完整展开，得到

$$
\begin{aligned}
\mathcal C_A-g^3={}&
\gamma(b)x^3+3\beta(b)c\,x^2y
+3b\beta(c)\,xy^2+\gamma(c)y^3\\
&+\frac34t\,[\,b(2b-1)x^2+4bcxy+c(2c-1)y^2\,].
\end{aligned}
\tag{13}
$$

没有 $t^2$ 或 $t^3$ 遗项：它们恰因第四权为 $1/2$ 抵消。明确令

$$
\begin{aligned}
R_x={}&\gamma(b)x^2+3\beta(b)c\,xy+3b\beta(c)y^2\\
&+\frac34t[\,b(2b-1)x+4bcy\,],\\
R_y={}&\gamma(c)y^2+\frac34t\,c(2c-1)y.
\end{aligned}
$$

则 $\mathcal C_A=g^3+xR_x+yR_y$。置

$$
X=abG_{AB},\qquad Y=acG_{AC},\qquad Z=bcG_{BC}.
\tag{14}
$$

由于 $g$ 是旧单位，在原商中有显示普通身份

$$
1=-\frac{R_x}{abg^3}X-\frac{R_y}{acg^3}Y.
\tag{15}
$$

所以 $(X,Y)=(1)$，更不用额外反演任一未知活动边。证明 $X$ 局部化为空，再交换 $B,C$ 证明 $Y$ 局部化为空，即足以普通返还整个 (5)。旧三角覆盖的所有半权／零边范围仍被保留；本节只是使用其完整原梯度字典给出更直接的特殊分支覆盖。

## 4. 同一个非零边图上的三条二次式

现局部化于 $X$。将所有 Gram 边及 $g$ 同除以 $X$；这是对 (2) 的二次、(3) 与 (8) 的三次齐次式的可逆重标度。只在本节以后使用重标度符号，仍记 $X=1$。没有改变权，也没有另换物理矩。

由 (9)，$X+Y+Z=0$。令

$$
Y=\lambda,\qquad Z=-1-\lambda.
$$

不反演 $\lambda$ 或 $1+\lambda$。准确有

$$
s=\left(\frac{1+\lambda}{a},-\frac{\lambda}{b},-\frac1c\right).
\tag{16}
$$

(11) 给 $(1+\lambda)t_A-\lambda t_B-t_C=0$，故可无除法地写为

$$
t=(t_0,t_0+u,t_0-\lambda u),\qquad
v=\frac12t_0+(b-c\lambda)u.
\tag{17}
$$

直接代入 (12)，三式具有同一个修正标量：

$$
E_i=E_i^N+\kappa s_i,\qquad
\kappa=2[-t_0+((a+b)\lambda-(a+c))u].
\tag{18}
$$

例如 $(\mathsf A\operatorname{diag}(p)t)_A
=s_A[t_0+(1-\lambda)u]$；其余两行分别为
$s_B[t_0-(1+\lambda)u]$、
$s_C[t_0+(1+\lambda)u]$。这些是原列的精确身份，包括 $s_A=0$ 或 $s_B=0$ 的情形。

定义 $Q_i=abc\,p_iE_i^N$ 和 $q=abc\,\kappa$。完整展开 (10) 得

$$
\begin{aligned}
Q_A={}&c+b\lambda^2+2a(b+c)\lambda-2bc(1+\lambda)^2,\\
Q_B={}&c+a(1+\lambda)^2-2b(a+c)(1+\lambda)-2ac\lambda^2,\\
Q_C={}&b\lambda^2+a(1+\lambda)^2
-2c(a+b)\lambda(1+\lambda)-2ab.
\end{aligned}
\tag{19}
$$

因此三个原 mean 的旧单位倍数就是

$$
R_A=Q_A+q(1+\lambda),\qquad
R_B=Q_B-q\lambda,\qquad
R_C=Q_C-q.
\tag{20}
$$

## 5. 全部零边同时保留的 $\lambda(\lambda+1)$ 原来源

置

$$
\Delta=\frac{(1-2c)^2}{2}\lambda^2
+2(a-2bc)\lambda+\frac{(1-2b)^2}{2}.
\tag{21}
$$

使用 $a+b+c=1/2$，(19) 给两条普通恒等式

$$
R_A+R_B+R_C=Q_A+Q_B+Q_C=2\Delta,
\tag{22}
$$

$$
\lambda R_A+(1+\lambda)R_B
=(2\lambda+1)\Delta-\frac{\lambda(1+\lambda)}2\Delta'.
\tag{23}
$$

这里 $\Delta'$ 只是显示二次多项式对其独立符号 $\lambda$ 的形式导数，用于缩写系数；没有对已经受约束的原方程求导。(22)–(23) 支付

$$
\Delta=0,\qquad \lambda(1+\lambda)\Delta'=0
\tag{24}
$$

的普通来源。关键的判别式恒等为

$$
(\Delta')^2-2(1-2c)^2\Delta=-32abc.
\tag{25}
$$

它也在 $1-2c=0$ 时成立。核对常数可用
$(1-2b)(1-2c)=2(a+2bc)$，于是判别式等于
$4[(a-2bc)^2-(a+2bc)^2]=-32abc$。

将 (25) 乘 $\lambda(1+\lambda)$，再用 (24)，只除旧单位 $32abc$，得到

$$
\boxed{\lambda(\lambda+1)=0.}
\tag{26}
$$

没有反演 $\lambda$、$\lambda+1$、$\Delta'$、半权差或二次式首系数。特别，两个可能的零边面都仍在原商中。

## 6. 两个分量上的幂零半权差与原 $g^6$

先在完整分量 $\lambda=0$ 上工作。令

$$
r=1-2b=2(a+c).
$$

由 (21)、(24) 先且只先得到

$$
r^2=0.
\tag{27}
$$

不把它替换为 $r=0$。此时 (19) 的第三式为 $Q_C=ar$，所以 (20) 给

$$
q=ar,\qquad \kappa=\frac{r}{bc}.
$$

而 (18) 在本分量为 $\kappa=-2t_0-ru$，故

$$
t_0=-\frac r2\left(u+\frac1{bc}\right),\qquad rt_0=0.
\tag{28}
$$

现在用真正原三次式。$A$ 行的活动非零候选仅为

$$
G_{AB}=\frac1{ab},\qquad G_{AD}=t_0,
$$

$G_{AC}=0$，且第四权仍精确为 $1/2$。因此由原 (3)

$$
\mathcal C_A
=g^3+\gamma(b)G_{AB}^3
+\frac32\beta(b)G_{AB}^2t_0.
\tag{29}
$$

$\beta(b)=-br/2$，所以 (28) 使最后一项为零；$\gamma(b)=-br(b-1)/2$ 给

$$
\boxed{\mathcal C_A
=g^3-\frac{r(b-1)}{2a^3b^2}.}
\tag{30}
$$

这是保留完整半权厚度的原身份。由 $\mathcal C_A=0$ 和 $r^2=0$，普通平方即得

$$
g^6=0.
\tag{31}
$$

$g$ 可逆，故该分量的原理想为单位理想。所有分母只为原 $a,b,c,g$ 与非零数值常数。

另一分量 $\lambda=-1$ 不需要新的除法：交换 $A,B$，非零边 $X=abG_{AB}$ 不变，而新参数为 $\lambda'=-1-\lambda=0$。上述证明逐式适用，给同一 $g^6=0$。

由于 (26) 是已付普通关系，两个因子相差 $1$。在其商中

$$
e_0=1+\lambda,\qquad e_{-1}=-\lambda
$$

是互补幂等元。因此 (31) 在两个分量上的来源合起来给整个 $X$ 局部化上的 $g^6=0$，从而给 $1=0$。等价地，若
$g^6=J_0+\lambda A_0=J_1+(1+\lambda)A_1$，其中 $J_0,J_1$ 属原理想，则

$$
g^6=(1+\lambda)J_0-\lambda J_1
+\lambda(1+\lambda)(A_0-A_1)
$$

就是返回原理想的普通公式。这里没有把非互素厚度拆成点集。

交换 $B,C$ 同样排空 $Y$ 局部化。最后由 (15) 返回未局部化的环：两个有限局部化证明清分母后分别给 $X^s=0$、$Y^t=0$，其中 $s,t$ 为有限正整数。把 (15) 的右侧提升到 $s+t-1$ 次方，每项都被其中一个幂消去，得到 $1=0$。

因此 (5) 的整个原代数系统为空，包括任意幂零底环。这里未声称一个最优统一的清分母次数；普通理想成员关系已经由有限显示恒等式与有限清分母证明，不借仅约化点上的 Nullstellensatz。

## 7. 返还原六次差闭面，并支付整个三邻非零矩图的插值单位

回到第一篇来源的原闭面 $v_C=1$。该文第 4–6 节已经用原矩及全部最高系数支付

$$
d=\frac12,\qquad a+b+c=\frac12,\qquad
v_A=1+x,\quad v_B=1-\frac abx,\quad v_C=1,\qquad x^6=0.
\tag{32}
$$

本篇不重证该六次来源，也不先删 $x$。在原商再模去 $(x)$ 后，令 $g=2m$，恰得到 (5)。第 1–6 节给这个进一步商为零。因此在原商中 $1=xh$，某个 $h$ 只含本篇和旧稿已经支付的单位分母。由 (32)，

$$
1=(xh)^6=0.
\tag{33}
$$

这就是把相等值排除返还整个六次差闭面的有限幂零反演。若在未取商环内写 $1=J+xh$、$J$ 属原理想，则实际普通返回式为

$
1=J\sum_{j=0}^{5}(xh)^j+(xh)^6,
$

最后一项由旧 $x^6$ 来源支付。三个邻点可任意交换，所以 $v_A=1$、$v_B=1$、$v_C=1$ 三个完整原闭面全部排空。

因而在整个三邻、$m\ne0$ 原分支的商中，每个 $1-v_i$ 已成为单位：闭面单位证书具有
$1=J+(1-v_i)h_i$ 的普通形式，$J$ 属原理想，故 $h_i$ 就是商中的逆。旧稿第 3 节式 (10) 随即支付三个邻值差。其原插值式现在适用于整个剩余商：

$$
a_i=
\frac{(1-v_j)(1-v_k)}
{2v_i(v_i-v_j)(v_i-v_k)}
\quad(\{i,j,k\}=\{A,B,C\}),
\tag{34}
$$

$$
d=\frac12-\frac{\prod_{i=A,B,C}(1-v_i)}
{2v_Av_Bv_C}.
\tag{35}
$$

旧稿关于该矩理想的双向普通来源仍按其原文使用。本篇的新内容是排空全部碰撞闭面并实际支付此前条件性的开图单位。

## 8. 范围

本证明仅排除 essential-four、四约化单位活动点、一个孤立零点、零点恰三邻且 $m\ne0$ 图中的“一个归一邻值为一”闭面。它同时排除了该闭面的原六次差厚度，保留全部半权和零活动边。

剩余三个邻值互异且均不为一的原插值图仍须满足全部四活动节点偏导、完整 $H$／最高多项式与原五点物理位置条件。这里没有把节点评价替代完整物理多项式，也没有排除这一剩余开图、其它支撑类型或一般 Hilbert 不变子空间问题。
