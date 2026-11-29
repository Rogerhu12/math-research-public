# R150：四邻非零矩图的活动星形与两不交边整面排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明；纯普通原身份，无数学程序执行。** 在 essential-four、四个约化单位活动点、一个孤立零点、零点邻接全部四个活动点且 $m\ne0$ 的真实原图中，活动四点的 Gram 支持不能包含于一颗星，也不能包含于两条不交边。

证明使用原四 mean、同一点的四个 $H_i$、四个原三次值及零节点的三个幂矩。每个新增逆都有原单位来源，全部半权与可能零边先被保留；没有只证明约化点排除，也没有将活动图合并为较少的物理点。其它活动边型仍开。

## 1. 原来源与单活动邻点的准确两式

沿用[原五点 Gram 与全部梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。记四个活动权为 $a_i$，全部为单位且和为一。原实际向量 $u_i,w$ 位于五个不同物理点；本篇保持五列独立与原尺度。定义

$$
G_{ij}=K(u_i,u_j),\quad U_i=K(u_i,w),\quad
\tau X=\sum_i a_iX_i,
$$

$$
\mathsf D=G\operatorname{diag}(a_i),\quad
d=\mathsf D1,\quad F=\tfrac12\tau d,\quad m=\tau U.
$$

当前 $m,U_1,U_2,U_3,U_4$ 均为单位。设

$$
e_i=\sum_j a_jG_{ij}^2,\qquad
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{1}
$$

这些 $E_i=0$ 来自完整六 mean。真正原活动 $H$ 和最高值分别为

$$
\mathcal H_i=N_B(G_{i,\bullet})+mU_i^2,\qquad
\mathcal C_i=P(G_{i,\bullet})+U_i^3,
\tag{2}
$$

$$
N_B(X)=\tfrac12\tau((d-F)X^2)
-\tau X\,\tau(dX)+F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$

$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)(\tau X^2)+(\tau X)^3.
$$

完整原十一 $H$、十六最高系数在实际节点的齐次评价给 (2)。这里特别保留 $mU_i^2$ 和第五点的 $U_i^3$，二者都不能从这个非零矩图删去。

记

$$
\beta(q)=q(q-\tfrac12),\qquad
\Gamma(q)=q(q-\tfrac12)(q-1).
$$

若一个活动点 $i$ 在活动四点中只有一个可能邻点 $j$，其权为 $b$、边为 $g$，则完整原 (2) 准确为

$$
\boxed{
\mathcal C_i=\Gamma(b)g^3+U_i^3,\qquad
\mathcal H_i=-\beta(b)(d_j-F)g^2+mU_i^2.}
\tag{3}
$$

这是同一原行 $g e_j$ 的直接代入；没有把 $w$ 当成无贡献点。因为 $U_i$ 为单位，第一式普通支付 $g,\Gamma(b)$，从而也支付 $\beta(b)$、$b-1$ 和 $1-2b$。例如

$$
g\left(-\frac{\Gamma(b)g^2}{U_i^3}\right)
=1-\frac{\mathcal C_i}{U_i^3}.
$$

第二式再给

$$
(d_j-F)\frac{\beta(b)g^2}{mU_i^2}
=1-\frac{\mathcal H_i}{mU_i^2}.
\tag{4}
$$

故 $d_j-F$ 同样是原商中的单位。这些付款包括原本可能为零的 $g$ 和半权头；不是在选图时先删除它们。

设 $v_i=U_i/(2m)$。两原式的完整普通组合是

$$
U_i\mathcal H_i-m\mathcal C_i
=-\beta(b)g^2[U_i(d_j-F)+m(b-1)g].
$$

于是有准确误差身份

$$
\boxed{
v_i-\frac{(1-b)g}{2(d_j-F)}
=-\frac{U_i\mathcal H_i-m\mathcal C_i}
{2m(d_j-F)\beta(b)g^2}.}
\tag{5}
$$

(5) 中所有逆均已由 (2)–(4) 支付。后续每次使用邻值恢复都指这个同一点的普通来源。

## 2. 整个活动星形闭面排空

假设除一个中心点 $B$ 外，其余三活动点两两配对为零。中心权为 $b$，三叶权为 $a_i$，相应边记 $g_i$；不先假设 $g_i$ 非零。

由每个叶点的 (3)，全部 $g_i$ 和 $\Gamma(b)$ 都是原单位。置

$$
R=\sum_{\text{叶 }i}a_i g_i=d_B,\qquad F=bR.
$$

原叶 mean (1) 逐项化为普通身份

$$
\boxed{
E_i=b g_i(1-2b)(g_i-2R).}
\tag{6}
$$

因此在原商中 $g_i=2R$。更明确地，定义

$$
L_i=\frac{E_i}{b g_i(1-2b)}=g_i-2R.
$$

只用权和 $\sum_{\text{叶 }i}a_i=1-b$ 得

$$
\sum_{\text{叶 }i}a_iL_i=R(2b-1).
$$

任取一个叶 $i_0$，完整普通返回为

$$
\boxed{
g_{i_0}=L_{i_0}
+\frac{2}{2b-1}\sum_{\text{叶 }i}a_iL_i.}
\tag{7}
$$

右侧在原 mean 理想里，左侧已为单位，故整个星形闭面为空。没有反演 $R$，也没有跳过 $b=1/2$；该半权面首先由 (3) 的 $U_i^3$ 排除并付清了 $1-2b$。

本节事实上不需 $m\ne0$，但这里只把它用于本篇指定的四邻非零矩分支。

## 3. 两不交活动边：先用原值支付所有实际头

现假设活动配对只可能为

$$
G_{AB}=x,\qquad G_{CD}=y,
$$

其它四条活动边全为零。四权为 $a,b,c,d$，权和一。由 (3) 的四条原三次式，$x,y$ 以及全部 $\Gamma(a),\Gamma(b),\Gamma(c),\Gamma(d)$ 都是单位；因此这里完整包含原先 $x=0$ 或 $y=0$ 的边界，而不是先忽略它们。

有

$$
d_A=bx,\quad d_B=ax,\quad d_C=dy,\quad d_D=cy,
\qquad F=abx+cdy.
\tag{8}
$$

原四个 mean 准确为

$$
\frac{E_A}{bx}=\frac{E_B}{ax}=hx+4F,\qquad
\frac{E_C}{dy}=\frac{E_D}{cy}=-hy+4F,
$$

$$
h=1-2(a+b).
\tag{9}
$$

(4) 分别支付

$$
ax-F,\quad bx-F,\quad cy-F,\quad dy-F.
\tag{10}
$$

四条 (5) 因而给

$$
\begin{aligned}
v_A&=\frac{(1-b)x}{2(ax-F)},&
v_B&=\frac{(1-a)x}{2(bx-F)},\\
v_C&=\frac{(1-d)y}{2(cy-F)},&
v_D&=\frac{(1-c)y}{2(dy-F)}
\end{aligned}
\tag{11}
$$

模其完整普通 $\mathcal H_i,\mathcal C_i$ 来源。令各行 (5) 右端的误差分别为 $\epsilon_i$；所以未取商时 (11) 的每条右侧都需加 $\epsilon_i$。

设

$$
L=
\frac{1-b}{ax-F}+\frac{1-a}{bx-F}
+\frac{1-d}{cy-F}+\frac{1-c}{dy-F}.
$$

逐项使用 $ax/(ax-F)=1+F/(ax-F)$ 等，得到准确式

$$
\boxed{
\rho_1:=\tau v-\frac12
=1+\frac F2L+\sum_i a_i\epsilon_i.}
\tag{12}
$$

$\rho_1=0$ 是 $m=\tau U$ 的定义；$\epsilon_i$ 的普通原乘子已由 (5) 列全。因此

$$
F(-L/2)=1-\rho_1+\sum_i a_i\epsilon_i
$$

支付 $F$ 为原单位。没有反演 $L$；整个 $F=0$ 闭面由这个普通单位证书排除。

由 (9)，$h=-4F/x$ 在原商中是单位。再将两种 (9) 相减，得 $h(x+y)=0$，故

$$
y=-x.
\tag{13}
$$

这是付清 $h$ 之后的普通消元，包含该头原来可能为零的全部厚度。

## 4. 一个保持全部权例外的二参数准确压缩

定义

$$
f=h/4,\qquad k=f^2,\qquad p=ab,\qquad q=cd.
$$

$f,k$ 已为单位。由 (8)、(9)、(13) 及权和，

$$
a+b=\frac12-2f,\qquad c+d=\frac12+2f,
\qquad F=-fx,\qquad q=p+f.
\tag{14}
$$

令

$$
D_0=(a+f)(b+f)=(c-f)(d-f)
=p+\frac f2-f^2.
\tag{15}
$$

等号是 (14) 的普通展开。(10) 分别是
$x(a+f),x(b+f),-x(c-f),-x(d-f)$，所以 (15) 的每个一次因子与 $D_0$ 都是原单位。这里没有付清 $1+2f$ 或 $1-2f$，它们的零面继续保留。

四邻值由 (11) 成为

$$
\begin{aligned}
v_A&=\frac12+\frac{1+2f}{4(a+f)},&
v_B&=\frac12+\frac{1+2f}{4(b+f)},\\
v_C&=\frac12+\frac{1-2f}{4(c-f)},&
v_D&=\frac12+\frac{1-2f}{4(d-f)}.
\end{aligned}
\tag{16}
$$

所有模原方程的替换都可用 (5)、(9)、(13)、(14) 的差商普通回升；没有引入不同的 $m$ 或选择邻值根。

为了给出随后三矩的完整手算，置 $\eta_i=v_i-1/2$。令
$a+f,b+f$ 为一对、$c-f,d-f$ 为另一对。这两对的和都等于 $1/2$、积都等于 $D_0$。因此

$$
\frac a{a+f}+\frac b{b+f}=2-\frac f{2D_0},
\qquad
\frac c{c-f}+\frac d{d-f}=2+\frac f{2D_0}.
$$

进一步把 $a=(a+f)-f$ 等逐项代入，得到

$$
\begin{aligned}
\tau\eta&=1-\frac{k}{2D_0},\\
\tau\eta^2&=\frac{1+20k}{16D_0}
-\frac{k}{8D_0^2},\\
\tau\eta^3&=\frac{1+48k+48k^2}{128D_0^2}
-\frac{1+12k}{16D_0}
-\frac{k(3+4k)}{128D_0^3}.
\end{aligned}
\tag{17}
$$

例如平方所需的成对和分别为
$(1/2+2f)/D_0-f/(4D_0^2)$ 与
$(1/2-2f)/D_0+f/(4D_0^2)$；
立方成对和为
$(1/4+3f/2)/D_0^2-2/D_0-f/(8D_0^3)$
及其 $f\mapsto-f$。乘上 (16) 的各自完整系数，即得 (17)。这些展开没有反演任何未知权差。

## 5. 三个原幂矩的显示单位证书

普遍原零节点身份支付

$$
\rho_2=\frac{E_w}{4m^2},\qquad
\rho_3=\frac{2\mathcal C_w+3mE_w}{8m^3}.
\tag{18}
$$

因此 $\rho_1,\rho_2,\rho_3$ 都在同一原理想中。由
$\tau v=1/2+\rho_1$、
$\tau v^2=1/2+\rho_2$、
$\tau v^3=1/2+\rho_3$，有

$$
\tau\eta=\rho_1,\quad
\tau\eta^2=\frac14+\rho_2-\rho_1,\quad
\tau\eta^3=\rho_3-\frac32\rho_2+\frac34\rho_1.
$$

结合 (17)，三个准确旧单位倍数为

$$
\begin{aligned}
R_1&=2D_0\rho_1=2D_0-k,\\
R_2&=16D_0^2(\rho_2-\rho_1)
=D_0(1+20k)-2k-4D_0^2,\\
R_3&=128D_0^3
\left(\rho_3-\frac32\rho_2+\frac34\rho_1\right)\\
&=D_0(1+48k+48k^2)
-8D_0^2(1+12k)-k(3+4k).
\end{aligned}
\tag{19}
$$

这里的等号是在已经列出的普通原恢复后成立；其余误差全部属于 (5)、(9)、(13)、(14) 的明确原来源。对这些有理式清分母只用 (10)、(15) 已付单位。

最后无需任何 gcd 或数值计算。直接普通展开：

$$
A_0:=R_2+R_1^2-(1/2+8k)R_1
=\frac{3k}{2}(6k-1),
$$

$$
B_0:=R_3+2(1+12k)R_1^2
-(1/2+20k-24k^2)R_1
=\frac k2(36k-5).
$$

两式给 $2B_0-4A_0=k$，亦即显示单位证书

$$
\boxed{
k=2R_3-4R_2+48kR_1^2
+(1-8k+48k^2)R_1.}
\tag{20}
$$

右侧属于原理想，左侧 $k=f^2$ 已由 (12)、(9) 支付为单位。所以整个两不交活动边闭面为空，包含任意原幂零厚度。

这条反证没有借根集分类、没丢 $1\pm2f=0$、没有将碰撞参数设为一般值；所有四邻值和原权仍在同一个式 (19) 中。

## 6. 完整原范围与余下图

星形闭面使用 (3)、(6)、(7) 排除；两不交边闭面使用真实 $H_i$、$\mathcal C_i$、四 mean 和三个原零矩，终端为 (20)。这两种活动支持都允许原来候选边为零，并先由同一原三次的 $U_i^3$ 支付它们的非零性。原半权没有预删，而是由相应原值在这些条件面上支付。

原五点仍是不同物理点；整个论证没有把相等邻值当成相同物理列，也没有替换原 $K$ 或丢失第五点的系数一。真实五列 rank、完整十一 $H$、十六最高式及所有未用节点条件保留，只是上述必要子系统已经在这两类活动图上返回单位。

其它活动图，尤其具有更多边的四点图，未由本篇排除。新的[四邻非零矩十二图与完整碰撞模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-nonzero-moment-twelve-charts-collision-cubic-and-original-H-head-cover.md)仍可用于这些剩余原图。没有数学执行、旧目标续算或普通 ISP 完成声明。

