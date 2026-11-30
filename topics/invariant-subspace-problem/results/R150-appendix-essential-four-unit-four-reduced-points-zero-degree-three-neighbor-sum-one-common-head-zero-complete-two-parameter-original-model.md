# R150：u0 共同二次头零图的完整双参数原模型与十二来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

本篇承接一般三邻完整 K4 的 u=0 原图，研究
$$
\mathfrak h=4n\beta-c=0,\qquad n=1-d,\ R=2n-1,\ c=3-2n.
$$
已刊的共同二次头结论和 h0 的 B0 整头面排除，允许这一闭子图使用真正线性原 mean。本篇进一步给出**同一双参数 x,y 模型**：两条坐标恢复都有显式原误差，全部原三 mean、两个 D 节点与五个同 m 节点保存在同一个真实四点算子中。

本篇不声明 h0 排空，也不声明十二个必要来源替代全部物理11H/16highest。全文纯推导，数学执行0次。

## 1. 前置原来源与已付范围

引用：

- [完整 u0 三 mean 与真实 D 节点](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-three-original-quadratics-and-head-preserving-linear-source.md)；
- [共同二次头整零面与两张首一图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-mean-quadratic-head-exclusion-and-two-chart-cover.md)；
- [h0 第一 mean 一次头整零面与 B0 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-sum-one-common-head-zero-first-linear-mean-leading-unit.md)，原稿 ef15e64a76269f63f64c1b0ed6d2f6bb5a3cde37；
- [完整 n 非零原矩阵与原源字典](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)。

h0 中 c 的付款只用旧 beta0/c0 ordinary1；A2 来自共同头 ordinary1，B0 来自后一完整头面证明。没有借 C27 未返回结果。n,d,R,z、Q、kappa、原权、全部 K4 边、原邻值和差、原 m 仍在各既刊准确范围内付款。

沿用 h0 的坐标
$$
x=\frac{8n^2\alpha}{3c},\quad
y=-\frac{32n^3z}{3c^2},\quad
q=x(3x+2)-y.
$$
准确恢复为
$$
\beta=\frac c{4n},\quad
\alpha=\frac{3cx}{8n^2},\quad
z=-\frac{3c^2y}{32n^3},
$$
$$
Q=\frac{3Rc^2q}{128n^3},\quad
\kappa=\frac{3c^2(x+y)}{8n^2},\quad
A_2=\frac{3c^2R(y-1)}{16n^2}.
\tag{1}
$$
所以 y、y−1、q、x+y 都是这一原图的真单位。此处不需要反演 x 或 alpha。

## 2. 原 PD 的唯一 d 恢复

定义同 x,y 的多项式
$$
f=3x^3+3x^2-3xy-2y-y^2,\quad
Y=y(y-1),
$$
$$
W=9x^3+9x^2+6x^2y+3xy-y-2y^2.
\tag{2}
$$
前篇的准确原缩放为
$$
\mathcal F=2df-Y=-\frac{2048n^5}{9Rc^3}P_D.
\tag{3}
$$
因 d,Y 都已付，(3)直接给 f 的 ordinary 单位付款：
$$
\boxed{1=\frac{2d}{Y}f-\frac{\mathcal F}{Y}.}
\tag{4}
$$
因此可在**整个 h0**，而不是另一个泛图上，定义
$$
d_0=\frac{Y}{2f},\quad
n_0=\frac{2f-Y}{2f},\quad
R_0=\frac{f-Y}{f},\quad
c_0=\frac{f+Y}{f}.
\tag{5}
$$
全部原误差为
$$
\boxed{d-d_0=\frac{\mathcal F}{2f},\quad
n-n_0=-\frac{\mathcal F}{2f},\quad
R-R_0=-\frac{\mathcal F}{f},\quad
c-c_0=\frac{\mathcal F}{f}.}
\tag{6}
$$
这是一次原方程的唯一有理恢复，不是取某个代数根或先假设 f 非零。

由旧 n,R,c 和(6)，多项式
$$
N=2f-Y,\qquad R_n=f-Y,\qquad C=f+Y
\tag{7}
$$
均在恢复后的原商中为单位。f,y,y−1,N,Rn,C 足以支付(5)和(1)中的所有实际分母；名称 Rn 不与旧原 R 混同。

## 3. 真 ND 的普通 Theta 源

另一个真 D 来源是
$$
\mathcal H=2d^2W-q(x+y)
=\frac{2048n^5}{9Rc^3}(N_D-2dP_D).
\tag{8}
$$
这里 ND−2dPD 是从前篇的 $\mathcal G+d\mathcal F$ 得到；不是把
$d\Delta-4nQ\kappa$ 本身误写成这个倍数。

定义纯 x,y 多项式
$$
\boxed{\Theta=Y^2W-2f^2q(x+y).}
\tag{9}
$$
其完整原恒等式，不取任何新首项逆，是
$$
\boxed{
\Theta=2f^2\mathcal H-(2df+Y)W\mathcal F.}
\tag{10}
$$
展开右边的 d² 项恰消去。故在(5)恢复后，PD 恒为0，而
$$
\boxed{
\Theta=\frac{4096f^2n_0^5}{9R_0c_0^3}N_D.}
\tag{11}
$$
源码如使用(11)，必须先从完整原四点算子形成 ND，再核这个真实比例；不能只把 Theta 作为独立输入。

还有一个有用的整面单位：
$$
\Theta(-1,y)=-2y^2(y-1)^3.
$$
写准确多项式差商
$$
\Theta(x,y)=-2y^2(y-1)^3+(x+1)\Theta_1(x,y).
$$
利用(9)–(10)和已付 y,y−1，有
$$
\boxed{
1=(x+1)\frac{\Theta_1}{2y^2(y-1)^3}
-\frac{\Theta}{2y^2(y-1)^3}.}
\tag{12}
$$
所以 x+1 在整个 h0 原商中为单位，不只在前篇的 B0 零面。没有据此排空 h0。

## 4. 真 M0 的唯一 b 恢复

令
$$
w=Rcq-2dcy-8d^2x,\quad U=w+2Rd,\quad
T_0=nq+d(1-y).
$$
前篇已给
$$
\omega=\frac{3c}{64n^3}w,\qquad
B_0=-\frac{3Rc}{4n^2}U.
\tag{13}
$$
因 B0 在 h0 已付，U 也是真单位。定义
$$
B=\frac{32Rn^2}{c}b,\qquad
E=3U^2-8RdU+4R^2dT_0.
$$
从完整原 C0 平方项展开可得
$$
\boxed{
\mathcal M_0=\frac{3c^2}{128n^4}(E-UB).}
\tag{14}
$$
这里用 $\omega=3c(U-2Rd)/(64n^3)$；其中 U 的一次、常数项完整相加，常数 $R^2d^2$ 恰消去。

故
$$
\boxed{
b_0=\frac{cE}{32Rn^2U},\qquad
b-b_0=\frac{\mathcal M_0}{B_0}.}
\tag{15}
$$
恢复顺序固定为先(5)，再把 d,n,R,c 取恢复值代入(13)–(15)。在原坐标中，顺序差别仍由(6)和有限差商给出；不把所有误差同时直接置零。

分母 U 必须取同一实际有理函数的完整约分分子付款。其分母已经由 f,y,y−1,N,Rn,C 支付；不使用 U 的任何共轭 norm、某个主元或单独未付因子。

在后文为简洁，d,n,R,c,b 均表示上述恢复值。于是 Nw、ED、PD、M0 的确切零都有原(6)、(15)及既刊 Nw/ED 误差来源。它们仍在十二标签中保位。

## 5. 同一个三点代数与完整四点算子

模型中的原三点代数仍是
$$
v^2=v+e,\quad ve=z-2znv,\quad
e^2=-z+zv-2zne,
$$
$$
\tau1=n,\quad\tau v=\tfrac12,\quad\tau e=0.
\tag{16}
$$
完整三点 Gram 与逆为
$$
H=\begin{pmatrix}
n&1/2&0\\1/2&1/2&0\\0&0&-zR/2
\end{pmatrix},
\quad
H^{-1}=\begin{pmatrix}
2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)
\end{pmatrix}.
$$
令
$$
a=-d/(2n),\quad J=\beta b+\omega,\quad
\lambda=Ra,\quad\mu=n\alpha+\beta/2,\quad
F=\lambda/2+d\mu.
$$
原内部算子是
$$
A=\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix}.
\tag{17}
$$
完整第四点必须保留：
$$
D_{\rm full}=
\begin{pmatrix}
A&d(\alpha,\beta,1)^{\mathsf T}\\
\mu&(\alpha+\beta)/2&-zR/2&0
\end{pmatrix}.
\tag{18}
$$
特别第二列末项是 $(\alpha+\beta)/2$，不能沿用 beta0 的 alpha/2。

在第二个真实变量 w 上，原第 v 行是
$$
G_v(w)=
(1,v,e(v))\,AH^{-1}(1,w,e(w))^{\mathsf T},
\qquad G_{v,D}=\alpha+\beta v+e(v).
\tag{19}
$$
D 行则是 $(\alpha,\beta,1,0)$。完整四点迹为
$\tau_4=\tau_\triangle+d\,\mathrm{ev}_D$。

对任意四点函数 X，仍按原字典形成
$$
P(X)=\frac12[\tau_4X^3-3(\tau_4X)(\tau_4X^2)+2(\tau_4X)^3],
$$
$$
N(X)=\frac12\tau_4[(d_{\rm vec}-F)X^2]
-(\tau_4X)\tau_4(d_{\rm vec}X)+F(\tau_4X)^2
+\frac14\tau_4(XD_{\rm full}X),
$$
$$
d_{\rm vec}=D_{\rm full}1,\quad
\mathscr E_i=\tau_4(G_i^2)-2(D_{\rm full}d_{\rm vec})_i
-2(d_{{\rm vec},i})^2+4Fd_{{\rm vec},i}.
\tag{20}
$$
这些定义保所有原行平方、第四点贡献及普通迹，不能只以(9)的多项式代替整个原模型。

## 6. 固定十二原来源、同一个 m 与全部实际分母

把(19)代入(20)，在原基(1,v,e)读
$$
N(G_v)=N_0+N_v\,v+N_e\,e,\qquad
P(G_v)=P_0+P_v\,v+P_e\,e.
$$
固定全部十二来源为
$$
\boxed{
N_w^0,\ E_D,\ P_D,\ N_D,\ E_0,\ E_v,\ E_w,\
N_0,\ N_v-N_e,\
P_0-2zN_v,\
P_v-2(1-2zn)N_v,\
P_e-2N_v.}
\tag{21}
$$
其中
$$
E_0=\tau\mathscr E,\quad
E_v=\tau(v\mathscr E),\quad
E_w=\tau((e+2zn)\mathscr E).
$$
仍有原同 m 关系 $N_v=-4m^3$。这些不是十二个独立取根条件，原 m 单位使 Nv 真为单位。全部零源和零乘子保位。

除第2、4节的已付分母外，可以使用以下真实物理分子作为支持：
$$
N_v,\quad \det A,\quad
\det M_T,\quad
\mathcal D_v,
\qquad T=\alpha+\beta v+e,
$$
$$
\det A=2a_1a_2a_3G_{12}G_{13}G_{23},\quad
\det M_T=\prod_{i=1}^3T(v_i),
$$
$$
\mathcal D_v=z[-4+z(4n^2+36n-27)-32n^3z^2].
\tag{22}
$$
四者分别来自同 m、真实内部边、真实 D 边及原邻值差；实际分母先由已付款的坐标支持清算，再取完整约分分子。不是在二次或三次方程上反演共轭 norm。

所有十二来源均须先在同一真实模型中形成，之后才允许进行代数消元。完整普通返回应同时包括(21)的实际分子、实际分母和(6)、(15)的恢复误差。若在 QQ(x)[y] 消元，产生的任何未付纯 x 头都必须清出并保为必要覆盖，不能以“泛 x”删除。

## 7. 两个原二次式的可选等价坐标

本节仅说明原结构，不更改(21)的固定来源。由(12)令
$$
p=x+1,\qquad t=\frac{y-1}{p}.
$$
p,t、1+t、3p−4−t 分别由(12)、y−1、kappa和Q付款。设
$$
f=p\widetilde f,\quad
\widetilde f=3p^2-p(t^2+3t+6)-t.
$$
两个完整原多项式是
$$
\boxed{
\frac{\mathcal F}{p}
=6dp^2-[ct^2+6dt+12d]p-ct,}
\tag{23}
$$
$$
\boxed{
\frac{\mathcal H-3d\mathcal F}{p}
=-3(1+Rct)p^2+
[c(d+1)t^2+5t+4+12d^2]p+d(2d+3)t.}
\tag{24}
$$
(24)的原源是
$$
\frac{2048n^5}{9Rc^3p}(N_D+dP_D),
$$
因为(8)再减3d(3)后准确得到 ND+dPD。这不是假设某个二次头非零；(23)–(24)可直接保所有头零面。

本篇的完整可计算原模型仍是第2–6节的双参数 x,y；第7节的两个二次式既不取根，也不宣称其公共零点满足全部物理条件。

## 8. 结论边界

新增内容是整个 h0 图的真实 d/b 唯一有理恢复、完整原 Theta 来源、x+1 的 ordinary 付款、以及同一真实四点算子的全部十二来源。所有恢复和新支持都由原组合给出，零厚度没有被丢弃。

继续排空 h0 仍须处理第6节的原联合条件；一般 u0、其他图和原不变子空间问题均不由本篇完成。本文没有数学程序执行、样本、字段试探或旧目标重放。
