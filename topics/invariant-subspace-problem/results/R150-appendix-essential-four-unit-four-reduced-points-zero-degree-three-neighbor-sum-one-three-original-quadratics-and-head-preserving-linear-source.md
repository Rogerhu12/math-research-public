# R150：三邻值和为一整面的三条原 mean 二次式与保留头零的线性来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**范围。** 在一般三邻完整活动 $K_4$ 原图中，本篇只加 $u=v_1+v_2+v_3-1=0$，不删除 $\alpha,\beta,\mu$ 或任何新消元头的零面。此前整个 $n=1-d=0$ 与整个仿射 D 列已普通排除，所以 $n$ 及 D 列二次系数已付款。本篇把此面的完整三条内部 mean 恢复为同一个内部参数的三个二次式，给出原 $N(w),E_D$ 的全部误差，并从前两条提取一条不取头逆的真实一次式。

此外，第7节只用两个原 mean 和真 D 节点，普通排除整个 $u=\alpha=2n+1=0$ 面，因而只在 $u=\alpha=0$ 中支付 $2n+1$，恢复完整首一 $\beta$ 二次及真实 $z$ 一次式。上述结论**不是 $u=0$ 面排空**。全文纯证明，无数学程序、试算或字段执行。全部原节点、物理十一条 $H$ 与十六条最高方程仍须同时满足。

## 1. 原图、单位及同一三点代数

引用：

- [一般 n 非零完整原矩阵与首一 D 二次源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，式(1)–(35)；
- [整个零权和面的普通穷尽与一般 Delta 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-zero-weight-sum-exclusion-and-global-delta-units.md)；
- [全 D-star 原恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)；
- [完整原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，第2节。

仍记
$$
n=1-d,\quad R=2n-1,\quad c=3-2n=2-R,\quad
e=v^2-v,\quad z=v_1v_2v_3.
$$
本篇的 $u=0$ 使同一原三点代数为
$$
v^3-v^2+2znv-z=0,\qquad
v^2=v+e,\quad ve=z-2znv,\quad
e^2=-z+zv-2zne.
\tag{1}
$$
原加权迹为
$$
\tau1=n,\quad \tau v=\tau v^2=\tau v^3=\frac12,
\quad \tau e=\tau(ve)=0,\quad \tau e^2=-\frac{zR}{2}.
\tag{2}
$$
本篇的 $\tau$ 若未另写，作用于内部三个点；完整四点迹另按原字典保留。

旧 $n,d,R,z,\Delta$ 都是原单位。实际 D 列是
$$
T=\alpha+\beta v+e,\quad
\mu=n\alpha+\frac\beta2,\quad
Q=\frac R4[z+2\alpha(n\alpha+\beta)].
\tag{3}
$$
不在此处反演 $\alpha,\beta,\mu,Q$。

令 $\lambda=\tau s=2f$、$\eta=2\tau(vs)-\lambda$，其中 $s=\mathsf A1$ 是原内部度数。一般模型的原误差在 $u=0$ 上给
$$
4N_w^0=-2zn\lambda-zdR,\qquad
\lambda+\frac{dR}{2n}=-\frac{2N_w^0}{zn}.
\tag{4}
$$
这里 $N_B(U)=4m^2N_w^0$，所以 $N_w^0$ 正是原零点二次来源的旧单位缩放。

在 $N_w^0=E_D=0$ 商中，原 $N_D,P_D$ 还给
$$
d\Delta-4nQ\kappa=\frac{8n}{R}(N_D-dP_D).
\tag{5}
$$
于是实际原图中
$$
\lambda=-\frac{dR}{2n},\qquad
Q\kappa=\frac{d\Delta}{4n}
\tag{6}
$$
均为单位。本篇只在这一面使用这些新增付款；$\mu$ 仍未付款，且以下三个 mean 的恢复本身不需 $Q$ 或 $\kappa$ 逆。

## 2. 完整内部矩阵与原 E_D 一次恢复

为了不与原活动权混同，以下 $a,b$ 仅为两个内部坐标：
$$
a=-\frac d{2n},\qquad b=\frac{\eta}{R},\qquad
J=z(h+d).
\tag{7}
$$
特别 $a$ 不是某个原点权。先在原 $N_w^0=0$ 商中，上一论文的完整 $H^{-1}X$ 准确化为
$$
\boxed{
\mathsf A=
\begin{pmatrix}
a-b&a+b-2J&-zRa\\
2nb-2da&-a-b+4nJ&-RJ\\
J/z-d&a+J/z&2b-4nJ
\end{pmatrix}.}
\tag{8}
$$
此矩阵仍是原零对角 Gram 算子在基 $(1,v,e)$ 中的表示。它的第一列是
$$
s=(a-b)+(2nb-2da)v+(J/z-d)e,\qquad
\tau s=Ra=\lambda.
$$
完整第四点、真实形式及原行仍按一般模型的式(15)、(29)–(31)，没有删去任何内部边或 D 边。

定义
$$
\omega=\frac z2+\alpha\left(Rn\alpha+R\beta-\frac{d^2}{n}\right).
\tag{9}
$$
原 D mean 给出特别短的完整误差
$$
\boxed{\frac{E_D}{R}=J-\beta b-\omega.}
\tag{10}
$$
证明是直接把 $zRh=R(J-zd)$、$\lambda=Ra$、$\eta=Rb$ 代入
$E_D=zRh-2RQ-2d\alpha\lambda-\beta\eta$，再用
$2Q=Rz/2+R\alpha(n\alpha+\beta)$ 和 $2da=-d^2/n$。
因此只在本节最后令
$$
J=\beta b+\omega.
\tag{11}
$$
任何后继多项式对 $J$ 的差，由 (10) 的有限差商完整回到原 $E_D$。没有除 $\beta$ 或某个新头。

## 3. 三条真 mean 的可读表达式

令原内部 mean 向量为 $\mathscr E$。它仍是
$$
\mathscr E=\varepsilon+dT^2-2\mathsf A(s+dT)
-2d\mu T-2(s+dT)^2+4F(s+dT),\qquad
F=\lambda/2+d\mu,
\tag{12}
$$
其中原行平方由
$\tau(B\varepsilon)=\operatorname{tr}(M_B\mathsf A^2)$
对 $B=1,v,e$ 唯一给出。以下不是把普通 trace 充作加权点值，而是使用这条原行平方身份。

记
$$
A_*=R^2-R+1,\qquad C_*=\frac{2Rdc}{n}.
$$
在 (8) 尚未代入 (11) 时，三个完整原组合分别是
$$
\boxed{\mathcal M_0=\tau\mathscr E-3dE_D,}
$$
$$
\boxed{\mathcal M_1=\frac{\tau(v\mathscr E)}{R},\qquad
\mathcal M_2=\frac{\tau((e+2zn)\mathscr E)-2zndE_D}{R}.}
\tag{13}
$$
其精确表达式为
$$
\begin{aligned}
\mathcal M_0={}&2(4-R^2)b^2-32nbJ+32n^2J^2+C_*(J-b)\\
&+\frac{R^2dz}{n}+2dR^2\alpha(n\alpha+\beta),
\end{aligned}
\tag{14}
$$
$$
\begin{aligned}
\mathcal M_1={}&cb^2-6bJ+8nJ^2+
[ca-d(c\alpha+\beta)+2dz]b-3aJ\\
&+\frac{d^3\alpha}{n}
-\frac{dR}{2}\alpha(\alpha+\beta)
+z\left[\frac{d^2(d-\tfrac14)}{n^2}-d\beta\right],
\end{aligned}
\tag{15}
$$
$$
\begin{aligned}
\mathcal M_2={}&cJ(J+d\alpha-b)\\
&+z\left[
-2nRb^2+\frac{dA_*}{n}\left(b+\frac\beta2\right)
-2d(R+2)J-\frac{d^2c}{2n}
-2d^2R\alpha-\frac{dR\beta^2}{2}\right]
+Rdz^2.
\end{aligned}
\tag{16}
$$

下面给足以逐项复核这些式子的原计算。

### 3.1 第一条

原恒等式
$$
\tau\mathscr E-3dE_D
=\operatorname{tr}\mathsf A^2-4\tau s^2+2\lambda^2+4dRQ
\tag{17}
$$
保留完整第四点。由 (8) 直接有
$$
\begin{aligned}
\tau s^2={}&R[na^2-2dab+nb^2]
-\frac{RJ^2}{2z}+RdJ-\frac{zRd^2}{2},\\
\operatorname{tr}\mathsf A^2={}&
2Ra^2+4Rab+(6+4n)b^2-12RaJ-32nbJ\\
&+(32n^2-2R/z)J^2+2zRda.
\end{aligned}
$$
在 (17) 中，$a^2$ 与 $J^2/z$ 项准确消去。代 $a=-d/(2n)$ 后所得末两项原为
$R^2d^2z/n+4dRQ$；用 (3) 正变为 (14) 的末两项。

### 3.2 第二条

对任意 $Y=x+yv+he$，(1)–(2) 给
$$
\tau(vY^2)=\frac{(x+y)^2}{2}-zRyh,\qquad
\tau(vY)=\frac{x+y}{2}.
\tag{18}
$$
写 $s+dT=x+yv+(J/z)e$，则
$$
x=a-b+d\alpha,\qquad y=2nb-2da+d\beta.
$$
同一矩阵给
$$
\begin{aligned}
\operatorname{tr}(V\mathsf A^2)
=R\bigg[&(a+b)^2-(4a+6b)J+8nJ^2-\frac{J^2}{z}\\
&+2zdb+\frac{zd^2(d-\tfrac14)}{n^2}\bigg],
\end{aligned}
$$
$$
\tau(v\mathsf A(s+dT))
=\frac R2\left[(a+b)x+2Jy-aJ-\frac{J^2}{z}\right].
$$
将这些和 (18) 代回 (12)，两项 $J^2/z$ 及两项 $Jy$ 分别消去。
使用
$x+y=R(a+b)+d(\alpha+\beta)$、
$2F-(x+y)=R(d\alpha-b)$，
即得 (15)。这里未使用 $E_D=0$。

### 3.3 第三条

本面的有用测试是 $w=e+2zn$，不是另一个物理点。其乘法矩阵为
$$
M_w=
\begin{pmatrix}
2zn&z&-z\\
0&0&z\\
1&0&0
\end{pmatrix}.
$$
对任意 $Y=x+yv+he$，
$$
\boxed{\tau(wY^2)=2z(\tau Y)^2-zRxh,\qquad
\tau(wY)=2zn\,\tau Y-\frac{zRh}{2}.}
\tag{19}
$$
特别 (19) 的 $h^2$ 项完整抵消，不能只删去其中一个来源。直接乘 (8) 得
$$
\begin{aligned}
\operatorname{tr}(M_w\mathsf A^2)
={}&R[3J^2-2(a+b)J]\\
&+zR\left[2nb^2+\frac{d(2-R)b}{n}
-2dJ-\frac{d^3}{2n^2}\right]-z^2Rd^2.
\end{aligned}
\tag{20}
$$
把 (19)–(20) 代回 (12)，使用完整原式
$$
\tau(Ts)=\lambda\mu-RQ-E_D/2,
$$
所有 $J^2/z$ 项消去，额外原误差恰是 $2zndE_D$。
再代 (3) 的 $Q,\mu$，即得 (16) 及 (13) 所列的准确误差。

## 4. 同一参数的三个二次式

现在按原恢复 (11) 代入。写
$$
\mathcal M_i=A_i b^2+B_i b+C_i\qquad (i=0,1,2).
\tag{21}
$$
这里的 $A_i,B_i,C_i$ 是 mean 系数，**不等于原活动节点或原 C 节点标签**。

为完整保存可检验来源，全部九项是
$$
\begin{aligned}
A_0&=2[(4n\beta-2)^2-R^2],\\
B_0&=32n(2n\beta-1)\omega+C_*(\beta-1),\\
C_0&=32n^2\omega^2+C_*\omega+\frac{R^2dz}{n}
       +2dR^2\alpha(n\alpha+\beta),
\end{aligned}
\tag{22}
$$
$$
\begin{aligned}
A_1&=c-6\beta+8n\beta^2,\\
B_1&=(16n\beta-6)\omega+a(c-3\beta)
       -d(c\alpha+\beta)+2dz,\\
C_1&=8n\omega^2-3a\omega+\frac{d^3\alpha}{n}
       -\frac{dR}{2}\alpha(\alpha+\beta)
       +z\left[\frac{d^2(d-\tfrac14)}{n^2}-d\beta\right],
\end{aligned}
\tag{23}
$$
$$
\begin{aligned}
A_2&=c\beta(\beta-1)-2nRz,\\
B_2&=c(2\beta-1)\omega+cd\alpha\beta
       +z\left[\frac{dA_*}{n}-2d(R+2)\beta\right],\\
C_2&=c\omega^2+cd\alpha\omega\\
&\quad+z\left[\frac{dA_*\beta}{2n}-2d(R+2)\omega
       -\frac{d^2c}{2n}-2d^2R\alpha-\frac{dR\beta^2}{2}\right]
       +Rdz^2.
\end{aligned}
\tag{24}
$$

The tests $1,v,e+2zn$ form the same three-dimensional basis as $1,v,e$, and the original Gram form (4) in the general model is invertible. Thus, together with $E_D$, vanishing of these three polynomials is **ordinary equivalent to all three internal means**, not merely to a selected trace. The coordinate changes only divide by the already paid $n,z,R$ and the original evaluation determinant.

## 5. A linear original source without inverting its head

The first two quadratic heads factor exactly:
$$
\boxed{A_0=2(4n\beta-2n-1)(4n\beta-c),\qquad
A_1=(2\beta-1)(4n\beta-c).}
\tag{25}
$$
Therefore the fixed combination
$$
\boxed{
\mathcal L=(2\beta-1)\mathcal M_0
-2(4n\beta-2n-1)\mathcal M_1
=\ell b+\ell_0}
\tag{26}
$$
has degree at most one, on the entire face. Its coefficients are explicitly
$$
\ell=(2\beta-1)B_0-2(4n\beta-2n-1)B_1,
$$
$$
\ell_0=(2\beta-1)C_0-2(4n\beta-2n-1)C_1.
\tag{27}
$$
Equations (22)–(23) specify every coefficient without new inverses.

Before recovering $J$, the exact original source of (26) is
$$
(2\beta-1)(\tau\mathscr E-3dE_D)
-\frac{2(4n\beta-2n-1)}{R}\tau(v\mathscr E).
\tag{28}
$$
After recovery, its difference is the finite $J$ difference quotient times $E_D/R$ from (10), together with the $N_w^0$ difference from (4). Thus (26) is a true ordinary combination of the original means and $N(w)$.

No assertion that $\ell$, $4n\beta-c$ or $2\beta-1$ is a unit is made. In particular, $\ell=0$ requires the full remaining condition $\ell_0=0$ and all three quadratics; it has not been discarded.

For a head-free necessary elimination, each $i$ has the explicit identity
$$
\begin{aligned}
&A_i\ell_0^2-B_i\ell\ell_0+C_i\ell^2\\
&\quad=\ell^2\mathcal M_i-
(A_i\ell b+B_i\ell-A_i\ell_0)\mathcal L.
\end{aligned}
\tag{29}
$$
This pays the ordinary polynomial on the first line, while preserving the head-zero fibre. Formula (29) is not asserted to be a sufficient recovery of that fibre. Likewise
$\det[(A_i,B_i,C_i)_{i=0}^2]=0$
is an ordinary necessary consequence by the adjugate applied to $(b^2,b,1)^{\mathsf T}$, not a claim of existence.

## 6. 其余真 D 节点、同一个 m 与普通范围

The two original D sources remain
$$
\boxed{
-2nz^2+z(3d\alpha+3\beta^2-\tfrac32\beta)
+d\alpha^2(2n\alpha+3\beta)=-4P_D/R,}
\tag{30}
$$
$$
\boxed{
d\Delta-4nQ\kappa=\frac{8n}{R}(N_D-dP_D).}
\tag{31}
$$
Here no D-value discriminant or individual D-value difference is inverted. The complete values needed in (31) are
$$
\kappa=c\alpha-4nz,
$$
$$
\Delta=dc\alpha^2-8dnz\alpha
+z[2n\beta^2-c\beta+c/2]+4n^2z^2.
\tag{32}
$$
The $P_D$ source (30) is still monic in $z$ after division by the paid $-2n$, so its entire quadratic thickness can be retained.

The full physical matrix, its actual row and the common-$m$ nodes are exactly those of the general source paper, now specialized only by $u=0$, (7) and (11). In its notation the five necessary node combinations are
$$
N_0,\quad N_v-N_e,\quad
P_0-2zN_v,\quad P_v-2(1-2zn)N_v,\quad P_e-2N_v,
$$
and the actual original scale remains $4m^3+N_v=0$. These have not been replaced by independently chosen square or cube roots.

Every new expression in this paper is a finite original source. Restoring the previously eliminated $\lambda$ uses (4), and restoring $J$ uses (10); finite difference quotients account for all errors. No norm limit, pointwise radical passage, undeclared unit or mathematical execution is used.

## 7. 一个完整新闭面：u=alpha=2n+1=0

本节再加 $\alpha=0$，但先不令 $2n+1=0$。写
$$
K_n=5n^2-5n+3,\qquad
Z_0=2n(2n+1)\beta^2-K_n\beta+\frac{dc}{2}.
\tag{33}
$$
这里 $Z_0$ 不是新独立必要来源：它有特别短的原节点返回
$$
\boxed{Z_0=\frac{8n}{Rz}(N_D-P_D).}
\tag{34}
$$
具体地，令 $\mathcal F$ 为 (30) 左侧，$\nu$ 为 (31) 左侧。按 $\alpha=0$ 的 (3)、(32) 直接相加，
$$
\nu+2n^2\mathcal F=zZ_0.
$$
由 $\mathcal F=-4P_D/R$ 与
$\nu=8n(N_D-dP_D)/R$、$d+n=1$，得到 (34)。此前 $N_w^0,E_D$ 的误差仍按 (4)、(10) 回填。

此外原 $P_D$ 给
$$
\boxed{z-\frac{3\beta(2\beta-1)}{4n}
=-\frac{\mathcal F}{2nz}.}
\tag{35}
$$
所以在原 $u=\alpha=0$ 商中，$\beta(2\beta-1)$ 是单位；此付款没有移到一般 $u=0$ 面。

### 7.1 真正头零面上的全部普通误差

现在只在 $2n+1=0$ 面使用 $n=-1/2$。记 $p=2n+1$，则有全参数多项式身份
$$
Z_0=-\frac{27}{4}\left(\beta-\frac49\right)+pH_0,
$$
$$
H_0=2n\beta^2-\frac{5(2n-3)}4\beta+\frac{n-3}{2}.
\tag{36}
$$
故
$$
\beta-\frac49=-\frac4{27}Z_0+\frac{4p}{27}H_0.
\tag{37}
$$
同样，(35) 给出完整差
$$
\boxed{
z-\frac2{27}
=-\frac{\mathcal F}{2nz}
+\frac3{4n}\left(\beta-\frac49\right)\left(2\beta-\frac19\right)
-\frac{p}{27n}.}
\tag{38}
$$
因此只由原 $P_D,N_D$ 和 $p$ 已付
$$
n=-\frac12,\quad d=\frac32,\quad R=-2,\quad
c=4,\quad \beta=\frac49,\quad z=\frac2{27}.
\tag{39}
$$
它们不是选择某个代数根，也不把平方零参数直接置零。

全部内部恢复误差也明确：
$$
a-\frac32=-\frac p{2n},\qquad
d-\frac32=-\frac p2,\qquad R+2=p,
$$
$$
J-\frac49b-\frac1{27}
=\frac{E_D}{R}+\left(\beta-\frac49\right)b
+\frac12\left(z-\frac2{27}\right).
\tag{40}
$$
因此把 (39)–(40) 代入任何有限原表达式，差都由
$N_w^0,E_D,P_D,N_D,p$ 的普通有限差商给出，分母仅有已付 $n,z,R$ 和数值常数。

### 7.2 两条完整原 mean 的 ordinary 1

在上述整厚度商中，原前两条 mean 精确为
$$
\boxed{
\mathcal M_0=\frac{16}{729}(396b^2-1176b+41),\qquad
\mathcal M_1=\frac1{729}(396b^2+2334b+446).}
\tag{41}
$$
这些数值直接来自 (22)–(23) 的完整原式，未遗漏第三 mean、节点或额外支；排除只需要已列的这两条。

令
$$
E=396b^2-1176b+41,\quad
F=396b^2+2334b+446,\quad L=26b+3.
$$
完整普通整数身份是
$$
\boxed{F-E=135L,}
$$
$$
\boxed{676E-(10296b-31764)L=123008=128\cdot31^2.}
\tag{42}
$$
例如第二式右侧等于
$396\cdot3^2+1176\cdot26\cdot3+41\cdot26^2$，
并且其 $b^2,b$ 项各自消去。把第一式代入第二式，再代 (41)、(37)–(40)，得到
$$
1\in(I_{\mathrm{original}},u,\alpha,2n+1)
$$
在旧原单位局部化中的完整 ordinary 证书。这里没有使用根式、因子点集或某个未知新单位。

故 **$2n+1$ 只在 $u=\alpha=0$ 的原商中为单位**。该陈述包含这个头零面的全部厚度；不宣称它在一般 $u=0$ 或一般三邻图上已付。

### 7.3 alpha0 的整二次模型与真线性 z 源

现在才在整个 $u=\alpha=0$ 原图中使用新付的 $2n+1$。式 (34) 成为真正首一二次
$$
\boxed{
\beta^2-\frac{K_n}{2n(2n+1)}\beta+\frac{dc}{4n(2n+1)}
=\frac4{Rz(2n+1)}(N_D-P_D).}
\tag{43}
$$
这是完整二次商，不取其中一根，也不反演其判别式。

将 (35) 与 (33) 合并，有另一条完整普通返回
$$
\boxed{
z-\frac{3d(6d\beta-c)}{8n^2(2n+1)}
=\frac{2(3N_D-2dP_D)}{nRz(2n+1)}.}
\tag{44}
$$
检验 (44) 可先使用
$K_n-n(2n+1)=3d^2$，
得到
$$
z-\frac{3d(6d\beta-c)}{8n^2(2n+1)}
=-\frac{\mathcal F}{2nz}+\frac{3Z_0}{4n^2(2n+1)},
$$
然后代真原 (30)、(34)。

原 $z,d,n,2n+1$ 都已付，因此 (44) 也支付本图的 $6d\beta-c$。此付款仍只属于 $u=\alpha=0$。将 (43)–(44) 代入 (21) 和完整同-$m$ 原节点，可在同一首一二次环境继续；本篇没有执行这个后继目标，也没有宣称整个 $\alpha=0$ 面已闭。

## 8. 结论边界

本篇新增的是完整 $u=0$ 三 mean 的同参数二次恢复、真实不取头逆的一次来源，以及整个 $u=\alpha=2n+1=0$ 面的 ordinary 1。后一证书支付的 $2n+1$，严格限定在 $u=\alpha=0$，并给该图两个真实 D 节点的整二次恢复。

整个 $u=0$、整个 $u=\alpha=0$、一般三邻 $K_4$ 以及原不变子空间问题均未由本篇完成。全部未付头零、同一个 $m$、三个原 mean、全部节点和完整物理限制在后继中继续保留。全文没有数学程序执行。
