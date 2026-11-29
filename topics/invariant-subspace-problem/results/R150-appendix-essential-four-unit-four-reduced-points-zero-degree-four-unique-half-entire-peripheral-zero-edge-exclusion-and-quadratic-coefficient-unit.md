# R150：唯一单点半权四邻图的三个外围零边整排与二次恢复系数单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：纯原证明；数学程序执行次数为 0。** 在唯一单点半权、零点恰邻全部四活动点的原图中，三个外围 Gram 边全部为单位。证明逐个处理完整零边商，保留同一首一三次的全部有序根与所有方案厚度；最后只用一个原活动三次节点值反证。作为推论，既刊两参数恢复中的 $z-n+1$ 及 $\widehat\rho _2$ 为单位。本文不排除整个唯一半权图，也不支付其余三条 $G_{iD}$。

## 1. 原范围、已付支持及同点恢复

沿用以下两篇的完整原来源：

- [唯一半权原 mean 压缩与三参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-nilpotent-compression-and-three-parameter-mean-model.md)。
- [新加权节点六次条件、全局三根规范与两参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-weighted-node-sextic-and-two-parameter-original-model.md)。

活动权为 $(b_1,b_2,b_3,1/2)$，$\sum b_i=1/2$。记
$\sigma_i=2b_i$、$\sigma X=\sum_i\sigma_iX_i$、$\tau_B=\sigma/2$；
原完整四权 trace 仍记 $\tau$。原零点邻值为 $U_i,U_D$，它们及
$m=\tau U$ 均为单位。原活动节点为

$$
C_i=P_i+U_i^3,\qquad
P_i=P(G_i),\qquad
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{1}
$$

全文在原坐标环只局部化此前已付支持，并施加全部原方程；也可在其
含有这些原方程的任意系数扩张上阅读。三个 $w_i$ 是同一个首一三次

$$
p(T)=T^3-nT^2+q_0T-c_0
\tag{2}
$$

的全部有序根。此前普通 mean 和新加权节点身份给

$$
q_0=\frac{k_0+n^2-1}{4},\qquad
c_0=\frac{nk_0-z}{8},\qquad
j=z^2-(n+2)z+3k_0=0.
\tag{3}
$$

其中 $c_0,z,\varphi$、全部 $w_i,w_i-w_j,2w_i-n$、
$\sigma_i,1-\sigma_i$ 都有既刊原单位来源。本文不反演
$n,q_0,k_0$ 或任何尚未支付的 Gram 边。

完整恢复为

$$
\sigma_i=\frac{w_jw_k}{(w_i-w_j)(w_i-w_k)},\qquad
(G_B)_{ij}=\frac{2\varphi}{c_0}(w_i-w_j)^2(n-1-2w_k),
\tag{4}
$$

$$
r_i=G_{iD}=\widehat\rho _0+\widehat\rho _1w_i+
\widehat\rho _2w_i^2,
\tag{5}
$$

$$
\begin{aligned}
\widehat\rho _2&=\frac{2\varphi}{c_0}\left(\frac{k_0}{z}-1\right),\\
\widehat\rho _1&=\frac{\varphi(n-1)}{c_0}
-\frac{n\widehat\rho _2}{2},\\
\widehat\rho _0&=-\frac{\varphi(n-1)^2}{2c_0}
+\left[\frac{n(n-1)}4+q_0\right]\widehat\rho _2.
\end{aligned}
\tag{6}
$$

在 (3) 中还可将第一行写成
$\widehat\rho _2=2\varphi(n-1-z)/(3c_0)$。
上述恢复有完整原 mean 误差；$j$ 的原来源是前篇的 $J_6$ 普通
加权节点身份。下文在这个准确原商中作等式，不添加非原偏导，
也不把恢复模型当作原图的充分条件。

## 2. 任一外围零边给唯一特殊因子

固定不同的 $i,j,k\in\{1,2,3\}$，进入完整零边商
$(G_B)_{ij}=0$。式 (4) 的系数是旧单位，故

$$
w_k=r_*:=\frac{n-1}{2}.
\tag{7}
$$

从 (2)(3) 逐项展开得到普通身份

$$
8p(r_*)=z-k_0.
\tag{8}
$$

这不使用 $j=0$。为明确它在原零边商中的来源，令

$$
Q_p(X,Y)=X^2+XY+Y^2-n(X+Y)+q_0 .
$$

则

$$
z-k_0
=8(r_*-w_k)Q_p(r_*,w_k)+8p(w_k).
\tag{9}
$$

右边第一项是 (4) 中零边的旧单位倍，第二项为同三根原关系。
所以零边商中 $k_0=z$。再用完整关系

$$
3(k_0-z)=j-z(z-n+1)
\tag{10}
$$

及旧 $z$ 单位，得到

$$
z=k_0=n-1.
\tag{11}
$$

特别，这里出现的 $n-1$ 为单位，是旧 $z$ 的准确像，并非另删
一个未知零面。式 (3) 遂给

$$
c_0=\frac{(n-1)^2}{8},\qquad
q_0=\frac{(n+2)(n-1)}4,
\tag{12}
$$

$$
p(T)=
\left(T-\frac{n-1}{2}\right)
\left(T^2-\frac{n+1}{2}T+\frac{n-1}{4}\right).
\tag{13}
$$

其余两个根同时保留；没有选择二次因子的某个根或某个复嵌入。
从原有序根的对称关系，

$$
w_i+w_j=\frac{n+1}{2},\qquad
w_iw_j=\frac{n-1}{4},\qquad
(w_i-r_*)(w_j-r_*)=-\frac{n-1}{4}.
\tag{14}
$$

因而式 (4) 的真实权恢复给

$$
\sigma_k=
\frac{w_iw_j}{(w_k-w_i)(w_k-w_j)}
=-1,\qquad b_k=-\frac12 .
\tag{15}
$$

只用了已付根差与 $n-1=z$，没有反演二次判别式以外的新头。
原根差本身已是单位，因此全部有序根的精确关系在此仍成立。

## 3. 原行恢复为两个相等值，三次节点直接矛盾

将 (11)(12) 代入真 mean 恢复 (6)：

$$
\widehat\rho _2=0,\qquad
\widehat\rho _1=\frac{8\varphi}{n-1},\qquad
\widehat\rho _0=-4\varphi .
\tag{16}
$$

于是

$$
r_i=\frac{8\varphi w_i}{n-1}-4\varphi,\quad
r_j=\frac{8\varphi w_j}{n-1}-4\varphi,\quad r_k=0.
\tag{17}
$$

外围剩余两边也准确恢复为这两个相同值。以 $i$ 为例，由 (4)(14)，

$$
\begin{aligned}
(G_B)_{ik}
&=-\frac{4\varphi}{c_0}(w_i-r_*)^2(w_j-r_*)\\
&=\frac{\varphi(n-1)}{c_0}(w_i-r_*)
=\frac{8\varphi w_i}{n-1}-4\varphi=r_i .
\end{aligned}
\tag{18}
$$

同理 $(G_B)_{jk}=r_j$。故原第 $i$ 行按 $(i,j,k,D)$ 排列为

$$
G_i=(0,0,r_i,r_i).
\tag{19}
$$

这里没有假设 $r_i$ 非零，也没有除以它。原 $k,D$ 权恰为
$-1/2,+1/2$，所以

$$
\tau G_i=\tau G_i^2=\tau G_i^3=0.
\tag{20}
$$

由真实原式 (1)，$P_i=0$。但 $C_i=P_i+U_i^3=0$，而原四邻
$U_i$ 是单位，矛盾。

这个反证不依赖抽象 Gram rank 代替物理条件，不用其它三个
$P_j$ 或任何新的 $N_i$ 代理式；在保留的同点原系统中，仅一个
真实活动三次节点已足以排整零边面。

## 4. 普通来源与全部厚度

为避免把上一节的等式只理解为点集代入，给出最后一步的普通
多项式运输。仍固定第 $i$ 行，记

$$
a=(G_B)_{ij},\qquad b=(G_B)_{ik},\qquad r=r_i,\qquad
\varepsilon=b_k+\frac12 .
$$

对 $h=1,2,3$，原四权 trace 有字面身份

$$
\tau G_i^h
=b_j a^h+b_k(b-r)\sum_{\ell=0}^{h-1}b^{h-1-\ell}r^\ell
+\varepsilon r^h.
\tag{21}
$$

所以每个 $\tau G_i^h$ 均在普通理想
$\langle a,b-r,\varepsilon\rangle$ 中。代原定义 (1)，
$P_i$ 同样在该理想中，连同原 $C_i$ 给 $U_i^3$ 的普通返回。

式 (9)(10) 明确把 $k_0-z$、$z-n+1$ 送回 $a$ 和同三根、
$J_6$ 关系。式 (12)–(18) 的每一步也只使用有限多次加乘和
已付 $z,c_0,\varphi$、根差的逆；例如所有代入差都可按
$f(X)-f(Y)=(X-Y)Q_f(X,Y)$ 作普通差商。原 mean 恢复与
$J_6$ 的误差乘子由前两篇原身份给出。因此 (21) 合并后，
在先前规定的原局部化环内有

$$
1\in I_{\rm original}+\langle (G_B)_{ij}\rangle .
\tag{22}
$$

这里 $U_i^{-3}$ 只是原四邻单位，所有其它分母也均列明旧来源。
若回到未局部化的原多项式环，乘有限个实际旧分母便得到旧单位
正乘目标的普通证书；无需选根、根式或幂零约化。

因此整个原商中 $(G_B)_{ij}$ 为单位。相同推导适用于三个外围
无序对；它不是只证明三个几何零集合为空，而是给每个完整零边
商的单位理想，故保留全部厚度。

## 5. 新的全局支持及仍保留的未知面

由三个已付边及 (4)，三个 $n-1-2w_i$ 均为单位。它们的乘积
有普通恒等式

$$
\prod_{i=1}^3(n-1-2w_i)
=8p\left(\frac{n-1}{2}\right)
=z-k_0.
\tag{23}
$$

在 $j=0$ 中再由 (10)，

$$
z-k_0=\frac z3(z-n+1).
\tag{24}
$$

旧 $z$ 为单位，故新支付

$$
\boxed{\ (G_B)_{12},(G_B)_{13},(G_B)_{23},\quad
z-n+1,\quad \widehat\rho _2\ \in A^\times .\ }
\tag{25}
$$

最后一个结论用 (6) 的
$\widehat\rho _2=-2\varphi(z-n+1)/(3c_0)$。
这也说明原三点插值 $r_i$ 的二次系数在全部原图中确非退化。

本文没有支付三个 $r_i=G_{iD}$，也没有支付 $n,q_0,k_0$；
它们的未知零面仍在。整个唯一单点半权原图仍须满足同一
$U_i,U_D,m$ 的全部 $P_i,N_i$、零点三矩、$N(w)$、完整物理
多项式与 rank 条件。新结论只排三个已明确的外围零边整面并给
(25) 的原单位，未宣称剩余两参数图为空、有限或光滑。
