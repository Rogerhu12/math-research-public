# R150：degree2 原图的 $\delta T+2a^2$ 整零面排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：完整纯原证明。** 本文在零点恰有两个邻点的剩余原图上，证明 $\delta T+2a^2$ 为单位。使用同一四个原 mean 和两个真正外围三次节点偏导；保留两个互素分量的全部厚度。没有执行数学程序，也没有续任何已冻结目标。

## 1. 准确原图、旧单位和新条件面

零点 $w$ 恰邻 $A,B$。沿用已经证明的完整分量及旧单位：

$$
(a_A,a_B,a_C,a_D)=(a,-a,c,d),\qquad c+d=1,
$$

$$
K(w,u_A)=K(w,u_B)=g,\qquad
K(w,u_C)=K(w,u_D)=0,
$$

$$
a,c,d,g,\ K(u_A,u_B),\ K(u_C,u_D),\ \delta=d-c
\quad\text{均为单位。}
\tag{1}
$$

来源为
[精确 degree2 权分量](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md)、
[半权和分量排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-half-weight-exclusion.md)、
[邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)、
[非邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)
和[完整物理三阶接触](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)。
其中 $\delta$ 的单位来源使用真实物理最高式，不向自由 Gram 环无条件移植。

用旧单位 $s=K(u_A,u_B)$ 归一化活动 Gram，写

$$
G_{AB}=1,\quad G_{CD}=Z,\quad
G_{AC}=p,\ G_{AD}=q,\ G_{BC}=r_e,\ G_{BD}=t_e.
$$

令

$$
\alpha=a^2,\quad \pi=cd,\quad n=\delta^2=1-4\pi,\quad h=4\alpha-1,
$$

$$
M=\frac{c(p+r_e)+d(q+t_e)}2,\quad
T=a(p-r_e-q+t_e),
$$

$$
X=\frac{p+r_e-q-t_e}{2},\quad
\mathscr L=X-T-\delta Z,\quad
\mathscr K=M-3\alpha-2\pi Z.
\tag{2}
$$

本篇处理此前未支付的整个条件面

$$
\mathscr S_2=\delta T+2\alpha=0.
\tag{3}
$$

证明只需 (1) 的旧单位，不预设 $h,T,\mathscr L,\mathscr K$ 或任何新因式非零。全原四均值、全部原节点偏导、十一 $H$ 系数、十六最高系数及物理 rank 条件继续保留。

## 2. 完整四 mean 的普通来源

[准确四均值呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)
给出

$$
I=\pi T\mathscr L-\alpha J,\qquad J=5\alpha+1+4\pi Z-3M,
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
\tag{4}
$$

这些分别有普通原标签

$$
I=\frac a2(E_A-E_B),\qquad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac\pi2(E_C/d+E_D/c)-I,\qquad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{5}
$$

原 $E_i$ 此处已除以旧单位 $s^2$。文中 $B,C$ 在 (4)–(5) 是多项式，不是节点标签。既刊反向身份使 (4) 与四个原 mean 精确等价。

以下三个恒等式在取商前就成立：

$$
I_*:=I+\frac{\alpha}{\delta}B
=\alpha\mathscr K+\pi\mathscr L\left(T+\frac{4\alpha}{\delta}\right),
\tag{6}
$$

$$
\boxed{
C+2I+\frac{\alpha}{\delta}B
=-\pi Z(nZ+2\alpha)
+\frac{2\pi}{\delta}(\mathscr L-\delta Z)\mathscr S_2,
}
\tag{7}
$$

$$
\boxed{
Q-C=-(M-3\alpha)^2+\frac{\alpha h}{4}
+\pi\mathscr L^2-\frac{\pi h}{4\alpha}T^2.
}
\tag{8}
$$

所有分母已在 (1) 支付。尤其 (7) 利用 $Z$ 的原单位性，给整个条件商中的 $nZ+2\alpha=0$，而不是先删掉其中一个因子。

## 3. 两个互素因子的完整分解

设

$$
\chi=\frac{\pi}{n},\qquad
r=\frac{\pi\mathscr L}{\alpha\delta}.
\tag{9}
$$

这里 $\chi$ 为旧单位，$r$ 在本证明中不预设单位。由 (3)、(6)–(7) 和原 $B$ 得

$$
T=-\frac{2\alpha}{\delta},\quad
Z=-\frac{2\alpha}{n},\quad
\mathscr K=-2\alpha r,\quad
\frac{h}{8\alpha}=r+\frac\chi2,
$$

$$
\frac{M}{\alpha}=3-2r-4\chi.
\tag{10}
$$

为明确全部条件代入的普通标签，令

$$
E_K=\mathscr K+2\alpha r,\qquad E_Z=nZ+2\alpha.
$$

则未取商时

$$
E_K=\frac{I_*}{\alpha}-r\mathscr S_2,
$$

$$
E_Z=
\frac{-C-2I-\alpha B/\delta+
(2\pi/\delta)(\mathscr L-\delta Z)\mathscr S_2}{\pi Z},
$$

$$
\pi Z-4\alpha r+\frac h2=-\frac{B}{2\delta}-E_K,
$$

$$
\frac{h}{8\alpha}-r-\frac\chi2
=\frac{(\pi Z-4\alpha r+h/2)-\chi E_Z}{4\alpha}.
\tag{11}
$$

所以 (10) 的每个线性替代都在同一原理想中，不引入额外方程。

将 (10) 代入准确身份 (8)，完整得到

$$
\boxed{
\frac{\chi}{\alpha^2}(Q-C)
=(r+\chi)\big[(1-4\chi)r+\chi(1-20\chi)\big].
}
\tag{12}
$$

等号在由 (3)、$I,B,C$ 给出的商中成立；(11) 给出所有误差的普通原标签。亦可逐项看到左端为

$$
\chi\left[-4(r+2\chi)^2+(2r+\chi)(1-4\chi)+\frac{r^2}{\chi}\right].
$$

记两个因子为

$$
A_1=r+\chi,\qquad A_2=(1-4\chi)r+\chi(1-20\chi).
\tag{13}
$$

它们具有显示的普通组合

$$
\boxed{A_2-(1-4\chi)A_1=-16\chi^2.}
\tag{14}
$$

右端是旧单位。因此 $(A_1)+(A_2)=(1)$，并且 (12) 的整个零方案严格分解为两个互素分量，不是仅在约化点上作二选一。原参数环中的全部幂零仍保留。

## 4. 两个真正外围三次的统一缩放

原 $N(w)$ 行差给

$$
w_C=3\alpha+dT=a(p-r_e),\qquad
w_D=3\alpha-cT=a(q-t_e).
$$

完整普通三次矩展开为

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac{h}{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}
\tag{15}
$$

其原推导见
[原 $\mathscr L=0$ 排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)
第 3 节。式 (15) 本身在整个原图成立，不限于 $\mathscr L=0$。这两个偏导仅除过旧单位 $s^3$。

现在只以旧单位 $\chi$ 定义

$$
R=\frac r\chi.
\tag{16}
$$

在 (10) 中，

$$
w_C=\frac{\alpha(2\delta-1)}{\delta},\quad
w_D=\frac{\alpha(2\delta+1)}{\delta},
$$

$$
\mathscr K+d\mathscr L=\frac{dR}{\delta}w_C,\quad
\mathscr K-c\mathscr L=-\frac{cR}{\delta}w_D,\quad
\frac h{8\alpha}=\frac{\pi(2R+1)}{2n}.
\tag{17}
$$

不反演 $2\delta\pm1$ 或 $R$。将 (17) 代入 (15) 并仅乘旧单位，得

$$
F_C:=\frac{2\delta^5}{\alpha^3d}\mathcal C_C
=(2\delta-1)^3[3dR^2-c(2R+1)]+4c(5-6\delta),
$$

$$
F_D:=\frac{2\delta^5}{\alpha^3c}\mathcal C_D
=(2\delta+1)^3[3cR^2-d(2R+1)]-4d(5+6\delta).
\tag{18}
$$

这保留全部外围节点来源和所有可能零头。用
$c=(1-\delta)/2$、$d=(1+\delta)/2$，
其和、差准确为

$$
O:=\frac{F_C+F_D}{\delta}
=(15-12n)R^2-(14+40n)R-51-20n,
$$

$$
E:=F_C-F_D
=(24n^2-18n-3)R^2
+(16n^2+36n+2)R+8n^2+42n+21.
\tag{19}
$$

$\delta$ 是旧单位。这两式均来自两个真正的原三次偏导，而非只来自某个无原标签的代理方程。

## 5. 第一分量的普通常数 $104$

在 $A_1=0$ 分量，$R=-1$，所以

$$
O_-=8n-22,\qquad E_-=16n^2-12n+16.
$$

直接普通乘回给

$$
\boxed{E_--(2n+4)O_-=104.}
\tag{20}
$$

为了同时说明未取商误差，若 $P(R)=a_2R^2+a_1R+a_0$，则

$$
P(R)-P(-1)=(R+1)[a_2(R-1)+a_1],
$$

而 $R+1=A_1/\chi$。故 (20) 是完整原 $O,E,A_1$ 的普通单位证书；不选 $n$ 的根，也不需要取 radical。

## 6. 第二分量的完整三、四次必要式

在 $A_2=0$ 分量，

$$
A_2=(1-4\chi)(r+5\chi)-4\chi.
\tag{21}
$$

因此 $1-4\chi$ 确实为单位，其逆为
$(r+5\chi)/(4\chi)$。这是该条件分量上的普通证书，不是假定二次首项非零。

令

$$
D_0=2n-1=n(1-4\chi),\qquad N_0=5-6n.
$$

由 (13) 有未取商普通关系

$$
\boxed{D_0R-N_0=\frac{nA_2}{\chi}.}
\tag{22}
$$

所以 $D_0$ 在本分量为单位，$R=N_0/D_0$，且没有删掉 $D_0=0$ 的点集例外；该零面已由 (21) 给原单位排除。

定义两个整系数多项式

$$
O_3(n)=16n^3-332n^2+520n-197,
$$

$$
E_4(n)=176n^4-532n^3+492n^2-115n-16.
\tag{23}
$$

将 (19) 完整乘回，得到

$$
\begin{aligned}
-2O_3={}&D_0^2O-(D_0R-N_0)
\big[(15-12n)(D_0R+N_0)-(14+40n)D_0\big],\\
4E_4={}&D_0^2E-(D_0R-N_0)
\big[(24n^2-18n-3)(D_0R+N_0)
+(16n^2+36n+2)D_0\big].
\end{aligned}
\tag{24}
$$

这些是普通多项式身份，甚至无需在 (24) 内反演 $D_0$。结合 (18)、(19)、(22)，两个必要式都有原 mean、原 $\mathscr S_2$ 和真正 $\mathcal C_C,\mathcal C_D$ 的完整来源。

## 7. 纯手工模 $5$ Euclid 与特征零结论

式 (23) 的最高系数分别为 $16$ 和 $176$，模 $5$ 都非零，最高次数严格保持。其完整约化为

$$
o=n^3+3n^2+3,\qquad
e=n^4+3n^3+2n^2+4.
$$

令 $q_2=n^2+n+2$。以下是三步完整带余除法，全部在 $\mathbb F_5[n]$ 中：

$$
e=n\,o+2q_2,
$$

$$
o=(n+2)q_2+(n+4),
$$

$$
q_2=(n+2)(n+4)+4.
\tag{25}
$$

末余 $4$ 非零，因此两个约化多项式互素。这里没有执行程序或搜索素数；(25) 是逐项显示的普通恒等式。

要从这里得特征零互素，必须保最高次数。若 (23) 在 $\mathbb Q[n]$ 有共同的非常数因子，取其本原整系数因子。Gauss 引理及两个最高系数均为 $5$-进单位，保证该因子的最高系数也是 $5$-进单位，因此其模 $5$ 约化仍非常数，并整除 $o,e$，与 (25) 矛盾。

故

$$
(O_3,E_4)=\mathbb Q[n].
\tag{26}
$$

这给有理系数 Bézout 恒等式的存在；没有宣称另外计算或输出过其大有理系数。将 (26) 合成 (24) 及全部前置普通标签，就得到第二原分量的单位理想，保留所有幂零厚度。

这里的结论是特征零原图排除。没有把一般模素数点集空性直接提升到有理原图；提升所用的是这两个明确、最高度保持的一元整系数多项式和完整 Euclid 恒等式。

## 8. 合成原单位及下一接口

在由 $\mathscr S_2$、四原 mean 和两个原外围三次偏导定义的商中，(12) 使 $A_1A_2=0$，而 (14) 使两分量互素。第 5、7 节分别给这两个完整分量单位理想。CRT 因而给原整个条件商为零。

所以在 (1) 的原局部化范围内，

$$
\boxed{
(E_A,E_B,E_C,E_D,\mathcal C_C,\mathcal C_D,\delta T+2\alpha)=(1),
\qquad
\delta T+2\alpha\ \text{在原完整商中为单位。}
}
\tag{27}
$$

原 $N(w)$ 行差与原权、Gram 定义在这里包含于基环。所有归一化分母是已付原权、原非零边、$\delta$ 和有理常数。

本篇并未用原邻点的 $\mathcal C_A,\mathcal C_B$ 代替外围条件，也未删去它们。它们、其余活动普通偏导及完整物理二次残余除子仍提供下一步原约束。

本篇没有证明整个 degree2 分支为空，没有把两个条件分量的坐标环当作自由环；没有数学执行、没有冻结尾续算。
