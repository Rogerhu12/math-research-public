# R150：唯一 2+2 半权反向块内权边分量的真 weighted trace、全部新单位与一参数二次曲线

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。

## 1. 原范围：alpha+beta=0，但不施 S=0

本篇沿用原四约化活动点、孤立零点四邻且 $m\ne0$ 的唯一 2+2 半权图：

$$
a+b=c+d=\frac12,\quad
A=ab,\ B=cd,\quad h=b-a,\ k=d-c,\quad \Delta=A-B.
\tag{1}
$$

所有活动权、$A,B,\Delta$ 与两块内真边 $x=G_{AB},y=G_{CD}$ 已由原条件付为单位。现在只施

$$
\alpha=Ax=g,\qquad \beta=By=-g.
\tag{2}
$$

这与另一个 $\alpha-\beta=0$ 图不同；也不能因为已经关闭 $\alpha+\beta=S=0$，就把本篇未施 $S=0$ 的范围算作已完成。

采用 [完整 mean 行列式单位及四次余式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md) 的全图结果。在 (2) 上，

$$
K=-AB S^2
$$

为原单位，所以 $S$ 为单位。该稿的完整 mean 余式继而给出

$$
S^2=\frac{32g^2(Bh^2+Ak^2)}{A^2B^2}.
\tag{3}
$$

(3) 来自原四 mean，不是新任选的权约束。

置

$$
X=\frac1A,\quad Y=\frac1B,\quad
r=X+Y-32,\quad d=Y-X,\quad z=\frac{S}{16g},\quad H=hkz.
\tag{4}
$$

原 $A-B$ 单位使 $d$ 为单位；(3) 给

$$
z^2=\frac{XY\,r}{32}.
\tag{5}
$$

由于 $z,X,Y$ 是单位，$r$ 也为单位。此时暂不假设 $h,k,H$、$r+16$、$r-32$ 或 $F$ 非零。

**本篇结论。** 完整原 weighted 节点 trace 在此分量迫

$$
rH-d=0.
\tag{6}
$$

它付清 $H,h,k$，并把剩余参数限制到完整二次曲线

$$
(r^3+2048)d^2=r^5.
\tag{7}
$$

继而完整真 $\tau N_i$ 付清 $r^3+2048,r-32,r+16,F$。全部付款有普通原来源；没有挑选 $d$ 的一个平方根，也没有宣称整条 (7) 已空。

## 2. 完整真 G、d 与 F

活动块内坐标取 $e=(b,-a)$、$f_B=(d_{\rm wt},-c)$；为避免与 (4) 的 $d$ 混淆，此处 $d_{\rm wt}$ 仅指第四个原权。下文的字母 $d$ 始终是 $Y-X$。

两块归一权为 $\sigma_A=2(a,b)$、$\sigma_B=2(c,d_{\rm wt})$，原 $\tau=(\sigma_A+\sigma_B)/2$。有

$$
\sigma_A e=0,\quad \sigma_A e^2=A,\quad \sigma_A e^3=Ah,
$$

$$
\sigma_B f_B=0,\quad \sigma_B f_B^2=B,\quad \sigma_B f_B^3=Bk.
\tag{8}
$$

令 $\widehat G=G/g$。完整 mean 恢复在 (2) 上给两内边

$$
\widehat G_{AB}=X,\qquad \widehat G_{CD}=-Y,
\tag{9}
$$

以及四个真实 cross 边

$$
\widehat G_{\varepsilon,\epsilon}
=4H+\varepsilon hX-\epsilon kY+\varepsilon\epsilon z,
\qquad \varepsilon,\epsilon\in\{+1,-1\}.
\tag{10}
$$

符号 $+1$ 对应每块的第一个节点。这里保留所有 cross 边零面；没有反演 (10) 的任何一项。

记

$$
\widehat D=\widehat G\,\operatorname{diag}(a,b,c,d_{\rm wt}),
\quad \widehat{\boldsymbol d}=\widehat D\mathbf1,\quad
f=\frac Fg=\frac12\tau\widehat{\boldsymbol d}.
$$

从完整 (9)–(10) 逐行取真 weighted 和，得到

$$
\widehat d_{A,\varepsilon}
=\frac{X+Y}{4}-4+2H+\varepsilon(hX-kz),
$$

$$
\widehat d_{B,\epsilon}
=-\frac{X+Y}{4}+4+2H+\epsilon(-kY-hz),
$$

$$
f=2H+\frac d8.
\tag{11}
$$

这些等式在 $h=0$ 或 $k=0$ 时仍成立。

## 3. 必须保留的 universal mean 误差

对任何原对称 $G$，设

$$
d_i=(D\mathbf1)_i,\quad F=\frac12\tau d,\quad
e_i=\sum_j a_jG_{ij}^2,
$$

$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i.
\tag{12}
$$

原三次与二次型为

$$
\mathcal P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$

$$
\mathcal N(Z)=\frac12\tau((d-F)Z^2)
-\tau Z\,\tau(dZ)+F(\tau Z)^2+\frac14\tau(ZDZ).
\tag{13}
$$

令 $P_i=\mathcal P(G_{i\bullet}),N_i=\mathcal N(G_{i\bullet})$。直接把 (12) 代回 (13)，有未取 mean 商的普通恒等式

$$
\tau P_i=C_{\rm edge}-3\tau(dDd)-2\tau d^3+6F\tau d^2
-\frac32\tau(dE),
$$

$$
\tau N_i=\tau d^3-3F\tau d^2+4F^3
+\frac14\operatorname{tr}D^3+\frac12\tau((d-F)E),
\tag{14}
$$

其中

$$
C_{\rm edge}=\sum_{i<j}a_i a_jG_{ij}^3.
$$

因此下面在完整 mean 恢复后作的 trace 计算，回原时有明确误差
$\tau[(F-\tfrac52d)E]$；不能直接把依赖 $E_i=0$ 的公式称为自由原恒等式。

全部原节点与零点的准确关系为

$$
C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\quad m=\tau U,
$$

$$
E_w=\tau U^2-2m^2,\qquad
P_w=\frac12\tau U^3-\frac32m\tau U^2+m^3,
$$

$$
\boxed{\quad
\tau(P_i-2N_i)=\tau C_i-2\tau H_i-2P_w-mE_w.
\quad}
\tag{15}
$$

(15) 是本篇新增条件的真正原来源。

## 4. 中心三矩及完整 D 极化

令

$$
\epsilon=\widehat{\boldsymbol d}-2f\mathbf1,\qquad
u=hX-kz,\quad v_1=-kY-hz.
$$

按块坐标，(11) 等价于

$$
\epsilon_A=4+4u e,\qquad
\epsilon_B=-4+4v_1f_B,\qquad \tau\epsilon=0.
\tag{16}
$$

记 $R=Au^2,T=Bv_1^2$。由 (5) 和 $h^2=1/4-4A,k^2=1/4-4B$，普通展开得

$$
R+T=\frac{r(r+32)}{128},\qquad
R-T=\frac{d(r-32)}{128}-4H,
$$

$$
hu=\frac{r-d}{8}-H,\qquad
kv_1=-\frac{r+d}{8}-H.
\tag{17}
$$

由 (8)、(16) 得到完整中心二、三矩

$$
V:=\tau\epsilon^2=\frac{(r+16)^2}{16},
$$

$$
W:=\tau\epsilon^3
=-\frac{d(5r+96)+H(r^2+96r+1536)}4.
\tag{18}
$$

特别，$V$ 是一个平方，但此处没有把 $r+16$ 当单位；其零面将在第 7 节由真节点付款。

为了明确 $\widehat D$ 的实际来源，块内作用是

$$
\widehat D_{AA}(x_0+x_1e)
=(4x_0+2hx_1)+(2hXx_0-4x_1)e,
$$

$$
\widehat D_{BB}(y_0+y_1f_B)
=(-4y_0-2ky_1)+(-2kYy_0+4y_1)f_B.
\tag{19}
$$

cross 块的四个系数则为

$$
P=4f,\quad Q=4hX-8kz,\quad R_c=-4kY-8hz,\quad S_c=16z.
$$

例如

$$
\widehat D_{AB}(y_0+y_1f_B)
=\tfrac12Py_0+\tfrac12BR_cy_1
+\big(\tfrac12Qy_0+\tfrac12BS_cy_1\big)e.
\tag{20}
$$

由这些真块矩阵对 (16) 作用，完整二次极化

$$
J:=\tau(\epsilon\widehat D\epsilon)
=-32f-32(R-T)+64z(Aku-Bhv_1)+128ABzuv_1.
$$

其中两项准确化为

$$
z(Aku-Bhv_1)=2H-\frac{dr}{128},
$$

$$
ABzuv_1=\frac{H(r-32)}{32}+\frac{dr}{128}.
$$

所以

$$
\boxed{\quad J=2f(r+16).\quad}
\tag{21}
$$

## 5. 全部三角 trace 与 edge cube

对完整四点对称零对角矩阵，$\operatorname{tr}\widehat D^3$ 是全部四个活动三角的 weighted 乘积之六倍。利用 (9) 的两内边，准确写为

$$
\frac{\operatorname{tr}\widehat D^3}{6}
=\sum_{j\in B}a_j\widehat G_{Aj}\widehat G_{Bj}
-\sum_{i\in A}a_i\widehat G_{iC}\widehat G_{iD}.
\tag{22}
$$

把 (10) 的两个真 cross 乘积代入，右端是

$$
k^2Y^2-h^2X^2
+8H(k^2Y+h^2X)+2H(X+Y)
=2f(r+16)=J.
$$

因而

$$
\operatorname{tr}\widehat D^3=6J.
\tag{23}
$$

没有假设任何一条活动三角边非零。

令 $\widehat C_{\rm edge}=C_{\rm edge}/g^3$。两块内边贡献 $X^2-Y^2=-d(X+Y)$。对四个 cross 边，用 (10) 和真实权逐项立方，得到

$$
\boxed{\quad
\widehat C_{\rm edge}
=16f^3+f(r^2+16r-192)
+\frac{d(r^2+8r-128)}{16}.
\quad}
\tag{24}
$$

这里可以不含任何平方根逆地核对全部项。令
$q_1=hX-2kz,\ r_1=-kY-2hz,\ s_1=4z$；cross 块恰为
$4(f+q_1e+r_1f_B+s_1ef_B)$，其立方的 weighted 和是

$$
\begin{aligned}
16[\,f^3&+3f(Aq_1^2+Br_1^2+ABs_1^2)
+6ABq_1r_1s_1\\
&+Ahq_1^3+Bkr_1^3+ABhk\,s_1^3
+3AB(hq_1+kr_1)s_1^2\,].
\end{aligned}
$$

(5) 逐项给

$$
Aq_1^2+Br_1^2=\frac{r(r+8)}{32},\quad
ABs_1^2=\frac r2,\quad hq_1+kr_1=-2f,
$$

$$
6ABq_1r_1s_1=3Hr-24H+\frac{3dr}{8},
$$

$$
Ahq_1^3+Bkr_1^3=-\frac{r[d+H(r+24)]}{16},
\qquad ABhk\,s_1^3=2Hr.
$$

加内边贡献并用 (11) 即得 (24)。

## 6. 新 weighted 原 trace 与二次曲线

在完整 mean 商内，由 (14)、$\tau\epsilon=0$，

$$
\frac{\tau(P_i-2N_i)}{g^3}
=\widehat C_{\rm edge}-16f^3-24fV-4W-3J
-\frac12\operatorname{tr}\widehat D^3.
\tag{25}
$$

代入 (18)、(21)、(23)、(24)，全部高次项精确消去，得

$$
\boxed{\quad
\frac{\tau(P_i-2N_i)}{g^3}=8(rH-d).
\quad}
\tag{26}
$$

回原时保 (14) 的完整 mean 误差；全 mean 参数恢复之前再按 (19)–(20) 的原恢复差作有限差商。联 (15)，$rH-d$ 是真正原理想的普通组合，而非仅必要的自由权观察。

$r,d$ 已付为单位，所以 (26) 先付 $H$；由 $H=hkz$，再付 $h,k$。此前整个 $h=0$、$k=0$ 条件面都保留至这里，不用它们作任何前置逆。

另一方面，纯参数身份为

$$
H^2=h^2k^2z^2=\frac{r(r^2-d^2)}{2048}.
\tag{27}
$$

由此有准确的普通运输

$$
\boxed{\quad
(r^3+2048)d^2-r^5
=-2048(rH-d)(rH+d).
\quad}
\tag{28}
$$

所以得到 (7)。由于 $r,d$ 都是旧单位，(28) 同时付清 $r^3+2048$。没有把某个头零纤维删除，也没有从一个平方根推出其余共轭。

## 7. 完整原 N 再付两个线性头与 F

将 (18)、(21)、(23) 代入 (14) 的第二式，保其 mean 误差，在当前精确参数模型中得到

$$
\begin{aligned}
128\,\frac{\tau N_i}{g^3}
={}&3H(r-32)(r+16)^2\\
&-(3r^2-16r-1536)(rH-d)
+64\tau[(\widehat{\boldsymbol d}-f)\widehat E],
\end{aligned}
\tag{29}
$$

其中 $\widehat E_i=E_i/g^2$。故在原条件上

$$
\boxed{\quad
\frac{\tau N_i}{g^3}
=\frac{3H(r-32)(r+16)^2}{128}.
\quad}
\tag{30}
$$

这里左端是完整真四节点的 weighted 和，且准确原身份

$$
\tau N_i+2m^3=\tau H_i-mE_w
\tag{31}
$$

使它成为旧单位 $-2m^3$ 的像。于是 (29)–(31) 普通付清 $r-32$ 与 $r+16$，包括 $(r+16)^2$ 的全部厚度；不只是点集上将它们删去。

最后，(11) 给完整差式

$$
8rf-d(r+16)=16(rH-d).
\tag{32}
$$

$r,d,r+16$ 已付，因此 $f=F/g$ 与 $F$ 也为原单位。付款顺序没有循环：先 (26) 得 $H$，再 (29)–(31) 付两个线性头，最后 (32) 付 $F$。

## 8. 剩余参数与没有宣称的结论

新的必要参数可取 $r$ 与完整二次量 $d$：

$$
d^2=\frac{r^5}{r^3+2048},\qquad
X=\frac{r+32-d}{2},\quad
Y=\frac{r+32+d}{2},\quad
H=\frac dr,
$$

$$
A=1/X,\quad B=1/Y,\quad
z^2=\frac{XYr}{32},\quad
h^2=\frac14-\frac4X,\quad k^2=\frac14-\frac4Y,\quad hkz=H.
\tag{33}
$$

全部原 $X,Y,h,k,z$ 单位条件仍保；二次根与相关符号不能独立任择。$g$ 是原尺度，四个 $P_i,N_i$、原三矩、原 $N_w$ 及完整 physical 五次系数仍须同点满足。

本篇只用完整原四 mean、四节点 weighted trace 和零点原矩，已经将该新分量降到带原支撑的一参数完整二次曲线，并付清上述新头。它尚未排除整曲线，也没有运行任何一元 gcd、域、投影或首试。另一个 $\alpha-\beta=0$ 分量的八原来源首试现已由[独立实际返回](../notes/2026-11-29-unique-two-pair-equal-internal-edges-eight-original-entire-fields-first-success-8542.md)完整闭合；本篇 $\alpha+\beta=0,S\ne0$ 二次曲线仍是尚待完整节点处理的新分量，两个范围不混同。
