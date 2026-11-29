# R150：三邻完整 K4 的零权和、零 D 均值整面普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在同一个 R150 三邻、原 $m\ne0$、完整活动 $K_4$ 原商中，
$$
n=1-d,\qquad \mu=\tau_\triangle T,\qquad T_i=G_{iD},
$$
不能同时为零。本篇给整个闭面 $n=\mu=0$ 的普通单位返回。因此在原 $n=0$ 商上，$\mu$ 是普通单位；这并不排除整个 $n=0$ 面。证明只用原来源、真实换基和有理恒等式，无数学程序执行。

## 1. 已付原来源与真实 D 值基

依赖[整个仿射列排除和 gamma 原单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-entire-affine-nonneighbor-column-is-empty-and-quadratic-coefficient-unit.md)、[一般 D 列 Delta 恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)及[零权和、零 D 均值、零内部和闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-zero-internal-sum-face-is-empty.md)。所有原权、六条活动边、邻值、邻值减一、邻值差、$m,z$ 以及原 $R=1-2d$ 的单位范围沿用这些稿件。

现在只除
$$
n=\mu=0.
\tag{1}
$$
故 $d=1,R=-1$。一般 D 列唯一写成
$T=\alpha+\beta v+\gamma e$，$e=v^2-v$。
因为 $\mu=\beta/2$，有 $\beta=0$；已付 $\gamma$ 允许原齐次规范
$$
T=\alpha+e.
\tag{2}
$$
原点多项式仍为
$$
F_3(X)=X^3-(u+1)X^2+uX-z.
\tag{3}
$$
矩关系是
$$
\tau_\triangle1=\tau_\triangle e=\tau_\triangle ve=0,\qquad
\tau_\triangle v=\tau_\triangle v^2=\tau_\triangle v^3=\frac12,\qquad
\tau_\triangle e^2=\frac z2.
$$
因而
$$
c_2:=\tau_\triangle T^2=\frac z2,\qquad Q=-\frac{c_2}{2}
\tag{4}
$$
是原单位。前篇已经普通支付本闭面上的 $f$；记
$$
\lambda=2f
$$
也是单位。这里 $f$ 是内部边和，不能与全四点 $F$ 混用；在 (1) 上才有 $F=f=\lambda/2$。

令 $t_1,t_2,W$ 为三个实际 $T_i$ 的初等对称式，
$W=T_AT_BT_C$ 是完整 K4 的旧边积单位。
一般 Delta 稿的原恒等式在 (1) 上先给
$$
2P_D=c_2t_1.
$$
故 $t_1=0$。继而同一原 $N_D$ 身份给 $f(t_2+c_2)=0$，所以
$$
t_2=-c_2,\qquad
\boxed{T^3=c_2T+W.}
\tag{5}
$$
这一步只除已经支付的 $c_2,f$，原 $E_D,P_D,N_D$ 的标签全部保留。

三个实际 D 值也确实两两差为单位：
$$
T_i-T_j=(v_i-v_j)(v_i+v_j-1)
=(v_i-v_j)(u-v_k),
$$
其中 $\{i,j,k\}=\{A,B,C\}$。而
$\prod_i(u-v_i)=F_3(u)=-z$ 是旧单位。因此 $(1,T,T^2)$ 是同一原三点评价代数的真实基，不能把下面的伴随矩阵视为一个自由另造模型。

## 2. 保完整原边的三维矩阵恢复

由 (4)–(5) 得
$$
\tau_\triangle T^0=\tau_\triangle T=\tau_\triangle T^3=0,\qquad
\tau_\triangle T^2=c_2,\quad
\tau_\triangle T^4=c_2^2,\quad
\tau_\triangle T^5=c_2W,\quad
\tau_\triangle T^6=c_2^3.
\tag{6}
$$
这里 $\tau_\triangle T^0=0$ 是原三权之和为零，不是正测度的矩；但真实形式
$$
H_T=
\begin{pmatrix}
0&0&c_2\\
0&c_2&0\\
c_2&0&c_2^2
\end{pmatrix},
\qquad
H_T^{-1}=
\begin{pmatrix}
-1&0&1/c_2\\
0&1/c_2&0\\
1/c_2&0&0
\end{pmatrix}
\tag{7}
$$
非退化。

令 $s=\mathsf A1$ 为真实内部算子的第一列。原 $\tau_\triangle s=\lambda$，而
$$
E_D=-2\tau_\triangle(Ts)-c_2
$$
给 $\tau_\triangle(Ts)=-c_2/2$。所以唯一写为
$$
s=k-\frac12T+\frac{\lambda}{c_2}T^2.
\tag{8}
$$
此处不预设 $k$ 非零。

完整内部原矩阵准确恢复为
$$
\boxed{
\mathsf A=
\begin{pmatrix}
k&c_2/2-W\lambda/(2c_2)&W+c_2k\\
-1/2&-2k-\lambda&-W\lambda/(2c_2)\\
\lambda/c_2&-1/2&k+\lambda
\end{pmatrix}.}
\tag{9}
$$
给出恢复来源。$X=H_T\mathsf A$ 对称，其第一列为
$(\lambda,-c_2/2,c_2(k+\lambda))^{\mathsf T}$。
原零对角在此真基下等价于
$$
\operatorname{tr}\mathsf A
=\operatorname{tr}(V\mathsf A)
=\operatorname{tr}(V^2\mathsf A)=0,\qquad
V=\begin{pmatrix}0&0&W\\1&0&c_2\\0&1&0\end{pmatrix}.
$$
三式分别给
$$
X_{11}=-c_2(2k+\lambda),\quad
X_{12}=-W\lambda/2,\quad
X_{22}=c_2W+c_2^2(2k+\lambda).
$$
乘 (7) 得 (9)。所有恢复分母只含原 $c_2$ 和非零有理数。

全四点原矩阵必须保留为
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(0,1,0)^{\mathsf T}\\
(0,c_2,0)&0
\end{pmatrix},\qquad H_{\rm full}=H_T\oplus1.
\tag{10}
$$
左下行是实际 $\tau_\triangle(T\,\cdot)$。其真实 $d$ 向量为
$$
d_\triangle=k+\frac12T+\frac{\lambda}{c_2}T^2,\qquad
d_D=0,\qquad F=\lambda/2.
\tag{11}
$$

## 3. 全部三个原 mean 的短恒等式

原 mean 仍是
$$
E_i=\varepsilon_i-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i,
\qquad \varepsilon_i=\tau(G_i^2).
$$
取真实加权来源
$$
Q_2=\frac18\tau E,\qquad
M_1=\tau_\triangle(TE),\qquad
M_2=\tau_\triangle(T^2E).
$$
它们都是原四个 mean 的普通组合，没有增加独立必要方程。完整展开得到
$$
\boxed{8Q_2=6k^2+\frac{c_2}{2}+\frac{3W\lambda}{c_2},}
\tag{12}
$$
$$
\boxed{M_1=\frac{3W}{4c_2}(4k\lambda-c_2),}
\tag{13}
$$
$$
\boxed{
M_2=3c_2k^2+3kW+\frac{c_2^2}{4}
-\frac{3W^2\lambda^2}{4c_2^2}.}
\tag{14}
$$

以下列出全来源展开，特别保 D 交叉。由 (6)、(9)–(11)，
$$
\tau d_{\rm vec}^2=2k\lambda+\lambda^2+c_2/4,
$$
$$
\operatorname{tr}\mathsf A^2
=6k^2+8k\lambda+2\lambda^2-c_2/2+3W\lambda/c_2,
\qquad
\operatorname{tr}\mathsf D^2=\operatorname{tr}\mathsf A^2+2c_2.
$$
结合 $Q_2=F^2-\tau d_{\rm vec}^2/2+\operatorname{tr}\mathsf D^2/8$ 给 (12)。

对 (13)，完整三项矩为
$$
\operatorname{tr}(V\mathsf A^2)
=-c_2k-\frac{3W}{4}+\frac{W\lambda(3k+\lambda)}{c_2},
$$
$$
\tau_\triangle(T\mathsf Dd_{\rm vec})
=-\frac32c_2k-\frac12c_2\lambda-\frac{W\lambda^2}{2c_2},
$$
$$
\tau_\triangle(Td_{\rm vec}^2)
=c_2(k+\lambda)+\frac{W\lambda^2}{c_2},
\qquad \tau_\triangle(Td_{\rm vec})=c_2/2.
$$
此外 $\tau_\triangle(T\varepsilon)=
\operatorname{tr}(V\mathsf A^2)+\tau_\triangle T^3$，
最后一项由 (6) 为零。这些原项正给 (13)。

对 (14)，
$$
\begin{aligned}
\operatorname{tr}(V^2\mathsf A^2)={}&
7c_2k^2+8c_2k\lambda+2c_2\lambda^2
+3kW+\frac72W\lambda-\frac{c_2^2}{4}
-\frac{3W^2\lambda^2}{4c_2^2},\\
\tau_\triangle(T^2\mathsf Dd_{\rm vec})={}&
c_2(k^2+3k\lambda+\lambda^2)+\frac34W\lambda,\\
\tau_\triangle(T^2d_{\rm vec}^2)={}&
c_2(k+\lambda)^2+\frac{c_2^2}{4}+W\lambda,\\
\tau_\triangle(T^2d_{\rm vec})={}&c_2(k+\lambda).
\end{aligned}
\tag{15}
$$
此时完整 $\varepsilon$ 还含
$\tau_\triangle T^4=c_2^2$；将它与 (15) 及 $4F=2\lambda$ 一并代入，恰得 (14)。省去该 D 项会改变终端因式。

## 4. 三 mean 的普通比例恢复，无选择根

由 (13) 和 $W,c_2$ 单位，
$$
c_2=4k\lambda.
\tag{16}
$$
因此 $k$ 也成为单位。用 (12) 消去 $c_2$ 得
$$
W=-\frac83k^2(3k+\lambda).
\tag{17}
$$
所以 $3k+\lambda$ 是原单位；这个因子不作为被丢掉的零分支。

把 (16)–(17) 代回完整 (14)，准确得到
$$
M_2=\frac{k^2}{3}(\lambda+3k)(11\lambda-27k).
\tag{18}
$$
故三个实际 mean 普通强迫
$$
\boxed{
\lambda=\frac{27}{11}k,\qquad
c_2=\frac{108}{11}k^2,\qquad
W=-\frac{160}{11}k^3.}
\tag{19}
$$
这里只用 (12)–(14) 的同一原标签及先付单位；没有根据某个复点分解后任意选一个二次根。

## 5. 接回原 v 坐标和原 N(w)，不是引入第二组点

现在仍用同一个 (2)–(3)。由 $t_1=0$，
$$
\alpha=-\frac{u(u-1)}3.
\tag{20}
$$
由 $t_2=-c_2$，以及
$\sum_{i<j}e_ie_j=z(1-2u)$，得到
$$
z(3-4u)=6\alpha^2.
\tag{21}
$$

记 $\eta=2\ell$，其中
$\ell=\tau_\triangle(vs)-f$。原 $s$ 在 $(1,v,e)$ 中为
$$
s=\eta-\lambda+2\lambda v+he.
$$
原零对角的两个 trace 身份给
$\tau_\triangle(v\mathsf Av)=-zh+u\eta$；
代入完整原 $N(w)$，$F$ 的两项精确抵消，仍得到
$$
\boxed{4N_B(v)=u\eta+z.}
\tag{22}
$$
特别 (22) 不要求 $f=0$。也可在
$H_0=\left(\begin{smallmatrix}0&1/2&0\\1/2&1/2&0\\0&0&z/2\end{smallmatrix}\right)$
下写 $X=H_0\mathsf A$：
$X_{00}=\lambda,X_{01}=(\eta+\lambda)/2,X_{02}=zh/2$。
$\operatorname{tr}\mathsf A=\operatorname{tr}(V_v\mathsf A)=0$
分别给 $X_{22}=-z\eta$、$X_{11}=-zh+u\eta$，直接核回上述来源。

所以 $u,\eta$ 成为单位。设
$$
t=u-1,\qquad D_u=3-4u.
$$
由 (20)–(21)，
$$
zD_u=\frac23u^2t^2.
$$
又 $D_u=-1-4t$，因此准确付款
$$
1=t\left(-4-\frac{2u^2t}{3z}\right).
\tag{23}
$$
这先支付 $t$，继而 (20)–(21) 支付 $\alpha,D_u$；没有把这些头的零面删去。

于是
$$
z=\frac{2u^2t^2}{3D_u},\qquad
c_2=\frac{u^2t^2}{3D_u},\qquad
\eta=-\frac{2ut^2}{3D_u}.
\tag{24}
$$
真实边积同样可在原点多项式内直接求出：
$$
W=-2\alpha^3+\alpha z(1-2u)+z^2
=-\frac{4u^5t^3}{27D_u^2}.
\tag{25}
$$
为核第二式，其共同因子后的括号为
$$
D_u^2-3D_u(1-2u)+6ut=-2u^2.
$$
第一式来自 $\prod(\alpha+e_i)$、
$\sum e_i=-3\alpha$、
$\sum_{i<j}e_ie_j=z(1-2u)$、
$\prod e_i=z^2$，所以 (25) 是三条实际原边的同一乘积。

同一个 $s$ 的两种基表示还给新的真实兼容式。由
$$
T^2=\alpha^2+zt+zv-\alpha e
$$
及 (8)，对比 $(1,v,e)$ 的常数项，得到
$$
k=\eta+\frac{\alpha}{2}-\frac{2u}{3}\lambda
=\frac{ut}{6D_u}-\frac{2u}{3}\lambda.
\tag{26}
$$
这一步保持同一 $s$，没有从两个分别可行的矩阵模型中任意拼参数。

## 6. 最终两三次到非零常数的普通返回

令
$$
B_u=18u+11.
$$
(19)、(26) 给
$$
6D_uB_uk=11ut.
\tag{27}
$$
右端和 $D_u,k$ 都是已付单位，故 $B_u$ 此时才成为单位。
由 (24)、(27) 和 $c_2=108k^2/11$，准确得到
$$
E_1:=D_uB_u^2-99=0.
$$
由 (25)、(27) 和 $W=-160k^3/11$ 得
$u^2D_uB_u^3=605$。
再用 $E_1$，只除非零有理数，得到
$$
E_2:=9u^2B_u-55=0.
\tag{28}
$$
全部误差都是前面实际来源的倍数；没有使用 $E_1$ 的某一个根。

现在有两个普通多项式组合：
$$
\boxed{
G:=\frac{E_1+8E_2}{4}=45u^2+176u-44,}
$$
$$
\boxed{
H:=25E_2+(297-90u)G=56232u-14443.}
\tag{29}
$$
令非零有理数
$$
r=\frac{14443}{56232}.
$$
因为 $r>1/4$，对这个固定有理数有
$$
G(r)>\frac{45}{16}>0.
$$
这只是证明终端有理常数非零，不是对原复参数作实数假设。准确恒等式
$$
\boxed{
G-\frac{45(u+r)+176}{56232}H=G(r)}
\tag{30}
$$
于是返回 $1$。最终分母只有非零有理数。

## 7. 全厚度、原标签与结论范围

(5) 来源是原 $P_D,N_D$ 和已付 $f$；(8) 使用原 $E_D$；
(12)–(14) 使用全部实际四点 mean 的三个线性组合；
(22) 是同一原 $N(w)$；其余全部为真实点代数、同一内部第一列、原边积以及已经付清的单位上的恢复。

因此 (30) 可以逐段回代成原标签的有限普通组合。每一步新单位都在使用之前由原单位乘积或明确的普通恒等式支付，特别包括 $k,\lambda+3k,u-1,D_u,B_u$。没有以点集非零、泛型约化或未付分母替代普通来源，所有 nil 厚度都保留。

由此在原单位局部化环中，
$$
\boxed{1\in\mathcal I+(n,\mu).}
\tag{31}
$$
于是模 $n$ 可写 $1=F+\mu B$，$F$ 为原理想中的普通组合，支付 $n=0$ 面上的 $\mu$。本篇不把它传成整个一般 K4 的 $\mu$ 单位，也不证明 $n$ 自身可逆。剩余的真实 $n=0,\mu\ne0$ 来源及一般非仿射 K4 仍须继续；普通不变子空间问题仍开放。
