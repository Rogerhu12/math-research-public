# R150：新 κ 全均值必要式的精确 β54 首项、整个48次异常头及原核心270长度界

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 承接4096的非零必要多项式 $\mathscr R_\kappa(n,\beta)$，本篇完整计算其通用最高β系数：
$$
\boxed{
[\beta^{54}]\mathscr R_\kappa
=2^{127}3^4d^{12}n^{138}R^{28}c^6
H_\infty^8A_\infty^4T_\infty^2.}
$$
所以通用β次数准确为54。右端的 $n,d,R,c$ 均已在同一整个 u0 原图中付款；其余因子保持未知，不因该公式改称单位。

未知头的准确闭面是
$H_\infty^8A_\infty^4T_\infty^2=0$，作为 n 多项式次数48，原重数完整保留。在其可逆开图上，必要式可规范为真正β首一54次；结合旧两 D 源的自由七元及 z 双重商，固定 n 的原 $(\alpha,\beta,z)$ 核心长度至多270。这里不是自由270元结论，也不是整个原图的排除。

本篇只使用新的4090全均值叶和4096的固定普通伴随定义，没有执行数学程序、求根、因式分解或重新启动任何冻结目标。

## 1. 同一原范围和明确单位

仍为原四个约化单位活动点、孤立零点恰三邻、完整活动 K4、原 m 非零、u=0及真实 w 分歧图，并保已经强制的整 κjet 条件。所有真实位置、K边、共同尺度和原 H/P/mean 数据保持。

直接引用：

- [4096 新 κ 全均值的非零参数必要曲线与完整普通伴随](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-kappa-new-mean-nonzero-parameter-cover-and-ordinary-adjugate.md)，blob 15fc31e3a71b8ae443d8a6644c519fe3cfa0e75d；
- [4090 κ 邻值加权 η 恢复和全四 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-neighbor-weighted-eta-recovery-and-full-mean-scalar.md)；
- [旧两个真 D 源的全基自由七元、双重商和局部化长度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-full-base-free-seven-fourteen-and-original-localized-length.md)；
- [整个一般 u0 的 c=0 原面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-entire-c-zero-ordinary-exclusion.md)，blob 1cef19ff7d8891fd8bb9c78266afd9bebe8907d2。

最后一篇第1节式(1)明确给
$$
1\in(I_{\rm original},u,c),\qquad c=3-2n.
$$
其第6节式(12)是全十二原标签的
$K_{\rm old}US^{16}$ 普通单位返回，第8节式(14)才在整个 u0 图支付 c。旧 beta=c=0 小面只用于该完整证明中的一个支持付款，不限制最终 c 单位的范围。

记
$$
d=1-n,\quad R=2n-1,\quad c=1+2d=3-2n.
\tag{1}
$$
本篇可使用原 $n,d,R,c,z$ 单位。除明确指出的条件开图外，不反任何新的 n 多项式。

## 2. 保持不变的必要多项式及普通来源

为固定同一身份，复述4096的定义。旧两个 D 源是
$$
q_z=z^2-\ell z-\alpha^2r,\qquad \nu_1=Lz+\alpha^2K,
$$
$$
\ell=\frac{3d\alpha+3\beta^2-3\beta/2}{2n},\qquad
r=\frac{d(2n\alpha+3\beta)}{2n},
$$
$$
\begin{aligned}
L={}&8n^2R\alpha(n\alpha+\beta)
+n(-10d^2+6d-1)\alpha\\
&+2n(2n+1)\beta^2-(5n^2-5n+3)\beta+dc/2,\\
K={}&cd^2+2n(d^2+3d-1)\beta
+2n^2(2d^2+2d-1)\alpha.
\end{aligned}
\tag{2}
$$
K只是这个一次多项式，未付款；不表示固定物理矩阵。

仍取
$$
C_5=\alpha^2K^2+\ell LK-rL^2,\quad
P_5=2nC_5,\quad a_5=-128dn^7R^2.
\tag{3}
$$
$P_5/a_5$ 是纯α首一五次。

新 Eκ的记号为
$$
C=c\alpha-4nz,\quad
J=R(n\alpha^2+\alpha\beta+z/2),\quad A_\eta=4ndC,
$$
$$
W_\eta=R\{2d^2z(c-4n\beta)+ncR[z(1-4\beta)-2d\alpha^2]\},
$$
$$
K_N=R(nJ-d^2\alpha+ndz),\quad
X_\eta=(1-2n\beta)W_\eta-2A_\eta K_N,
$$
$$
\begin{aligned}
E_\kappa={}&8n^2X_\eta^2
+2dcR^2A_\eta[A_\eta K_N+n(\beta-1)W_\eta]\\
&-2n^2R^2W_\eta^2+d^2nR^4zA_\eta^2
+2dn^2R^3J A_\eta^2.
\end{aligned}
\tag{4}
$$
写 $E_\kappa=\sum_{j=0}^4e_jz^j$，定义
$$
Z_0=2n(\ell K-rL),\qquad
S_\kappa=\sum_{j=0}^4e_j(2nK)^{4-j}Z_0^j.
\tag{5}
$$
以
$$
S_\kappa,\alpha S_\kappa,\ldots,\alpha^4S_\kappa,\
P_5,\alpha P_5,\ldots,\alpha^{11}P_5
$$
为17列，行按 $1,\alpha,\ldots,\alpha^{16}$ 升幂，得到同一系数阵和行列式 $\mathscr R_\kappa$。在完整五维商中，乘 $S_\kappa$ 的行列式记为 $D_\kappa$，则
$$
\mathscr R_\kappa=a_5^{12}D_\kappa.
\tag{6}
$$

4096已有固定伴随 $U,V$ 及差幂和 $\mathcal T_E$，满足
$$
\begin{aligned}
z\mathscr R_\kappa={}&
Uz(2nK)^4E_\kappa
-2nK(U\mathcal T_E+VL)q_z\\
&+2n[VKz-r(U\mathcal T_E+VL)]\nu_1.
\end{aligned}
\tag{7}
$$
其全部实际原矩、非邻、λ/h及γ误差和正乘分母沿4096第9–10节保留。本篇不改变(7)或其原标签；只进一步证明(6)的通用最高系数。

## 3. 一般最高层的两个完整因子

置
$$
U_d=d^2+3d-1,\qquad V_d=2d^2+2d-1,
$$
$$
A_\infty=1-3d^2,\qquad B_\infty=1-2d^2.
\tag{8}
$$
这些符号不是原 u、v坐标；它们都是 n 的明确多项式。

在形式证明中取 $\beta=\mathsf t$，
$\alpha=(x/n)\mathsf t+O(1)$。定义
$$
\mathcal L_\infty(x)=4Rx(x+1)+(2n+1),
$$
$$
G_\infty(x)=d(2x+3)\mathcal L_\infty(x)-3(U_d+V_dx).
\tag{9}
$$
直接展开第二式为
$$
\boxed{
G_\infty(x)=8dRx^3+20dRx^2
+(3+12d-34d^2)x+3A_\infty.}
\tag{10}
$$
旧 C5的五次最高层准确是
$$
\boxed{
\mathsf t^{-5}C_5((x/n)\mathsf t,\mathsf t)
=-2n\mathcal L_\infty(x)G_\infty(x)
+O(\mathsf t^{-1}).}
\tag{11}
$$
K的首项则为
$$
K=K_1(x)\mathsf t+O(1),\qquad
K_1(x)=2n(U_d+V_dx).
\tag{12}
$$

在有理函数域 $\mathbf Q(n)$ 上，(11)有完整的二次／三次首根分组。4096已经纯手证明 n=2时五根全部简单、两因子互素、K1全不为零；因此这些性质在 $\mathbf Q(n)$ 中成立。形式提升可在其代数闭包的 Laurent 域中同时采用全部五根。

这里只用泛有理函数域证明一个通用多项式系数。下面给出的余式、norm和最高系数最后都变成整个 $\mathbf Q[n]$ 上的普通身份；没有把某个判别式或K1付款为原图单位。

## 4. 所有 norm 的普通余式，不除未知头

定义
$$
\boxed{
H_\infty
=4R U_d(U_d-V_d)+(2n+1)V_d^2
=8n^4-16n^3+32n^2-30n+9,}
\tag{13}
$$
$$
\boxed{T_\infty=18d^4-12d^2+d+2.}
\tag{14}
$$
为避免用“取根后代入”遗漏头零，先列普遍短除。

若
$F=f_3x^3+f_2x^2+f_1x+f_0$，定义
$$
Q_F(p,q;x)=
f_3p^2x^2+(f_2p^2-f_3pq)x
+(f_1p^2-f_2pq+f_3q^2).
$$
则字面
$$
\boxed{
p^3F-(px+q)Q_F
=f_0p^3-f_1p^2q+f_2pq^2-f_3q^3.}
\tag{15}
$$
这在 p=0及任意厚度仍成立。若f3是旧单位，其完整首一三次商中
$$
\operatorname{Norm}(px+q)
=-\frac{f_0p^3-f_1p^2q+f_2pq^2-f_3q^3}{f_3}.
\tag{16}
$$
同理，二次 $F=f_2x^2+f_1x+f_0$ 有
$$
p^2F-(px+q)[f_2px+f_1p-f_2q]
=f_0p^2-f_1pq+f_2q^2,
\tag{17}
$$
其首一二次商的 norm为右端除f2。

### 4.1 K1 在二次和三次商的完整乘积

把(17)用于 $\mathcal L_\infty$、$(p,q)=(V_d,U_d)$，右端恰为 $H_\infty$。因此
$$
\operatorname{Norm}_{\mathcal L_\infty/(4R)}(U_d+V_dx)
=\frac{H_\infty}{4R}.
\tag{18}
$$

(15)用于 $G_\infty$ 和同一 $(V_d,U_d)$，右端为
$$
-dcR H_\infty.
\tag{19}
$$
可直接由
$3V_d-2U_d=-cR$
和(9)、(17)相乘得到；不需要 $V_d^{-1}$。因此
$$
\operatorname{Norm}_{G_\infty/(8dR)}(U_d+V_dx)
=\frac{cH_\infty}{8}.
\tag{20}
$$
两个常数首项 $4R,8dR$ 均是旧单位。

把(12)的真实尺度一并乘回，
$$
\boxed{
\prod_{\mathcal L_\infty}K_1=\frac{n^2H_\infty}{R},
\qquad
\prod_{G_\infty}K_1=n^3cH_\infty.}
\tag{21}
$$
乘积表示各完整商的 norm，包含其全部根和重数。

### 4.2 三次商中的 x 与另一完整线性式

由(10)常数项，
$$
\boxed{
\operatorname{Norm}_{G_\infty/(8dR)}x
=-\frac{3A_\infty}{8dR}.}
\tag{22}
$$
再令
$$
\Theta_\infty(x)=4A_\infty x+3B_\infty.
$$
(15)在 $(p,q)=(4A_\infty,3B_\infty)$ 的余式准确为
$$
\boxed{
(4A_\infty)^3G_\infty
-\Theta_\infty Q_{G_\infty}(4A_\infty,3B_\infty;x)
=24cR^2T_\infty.}
\tag{23}
$$
其收项可按以下两个普通恒等式核对：
$$
cR=1-4d^2,
$$
$$
2cA_\infty^2-3dB_\infty(1-6d^2)
=18d^4-12d^2+d+2=T_\infty.
$$
(23)没有除 $A_\infty$。所以在完整三次商中，
$$
\boxed{
\operatorname{Norm}\Theta_\infty
=-\frac{3cR T_\infty}{d}.}
\tag{24}
$$
即使 $A_\infty=0$、$V_d=0$ 或三次发生重复根，(18)–(24)仍由相同有限系数身份成立。它们不把 norm 认作新的原单位。

## 5. 两个二次首根上的真实 Eκ 最高项

在 $\mathcal L_\infty(x)=0$ 的两根上，
$$
z=\frac{3}{2n}\mathsf t^2+O(\mathsf t).
\tag{25}
$$
从(4)逐项取最高次，得到
$$
J=-\frac dn\mathsf t^2+O(\mathsf t),\qquad
K_N=\frac{dR}{2}\mathsf t^2+O(\mathsf t),
$$
$$
A_\eta=-24nd\,\mathsf t^2+O(\mathsf t),\qquad
W_\eta=-6RB_\infty\,\mathsf t^3+O(\mathsf t^2).
\tag{26}
$$
例如第一式由
$4Rx(x+1)=-(2n+1)$
直接得到，真实尺度1/n没有省略。

因此
$$
[\mathsf t^4]X_\eta
=12nR B_\infty+24nd^2R=12nR.
\tag{27}
$$
Eκ的其余四项次数至多6，故两个根上均有
$$
\boxed{
E_\kappa=1152n^4R^2\mathsf t^8+O(\mathsf t^7).}
\tag{28}
$$
显示头是旧单位乘有理常数，泛域中准确非零。

## 6. 三个三次首根上的真实 Eκ 最高项

在 $G_\infty(x)=0$ 的三根上，(11)的三次兼容使 z 的二次最高项消掉。完整 $q_z=0$ 随后给
$$
z=Z\mathsf t+O(1),\qquad
Z=-\frac{d x^2(2x+3)}{3n^2}.
\tag{29}
$$
从(4)取实际最高项，有
$$
[\mathsf t^2]W_\eta=
\frac{2dR x^2}{3n}(4B_\infty x+3),
\qquad
[\mathsf t^2]K_N=R^2x(x+1).
$$
将(29)代入 $A_\eta$ 后，完整未取三次商的普通身份是
$$
[\mathsf t^3]X_\eta
=-\frac{4dR x^2}{3}
\left[2G_\infty(x)+4A_\infty x+3B_\infty\right].
$$
因此在同一个三次商内，
$$
\boxed{
[\mathsf t^3]X_\eta
=-\frac{4dR x^2}{3}
\left[3B_\infty+4A_\infty x\right].}
\tag{30}
$$
被减去的实际 $G_\infty$ 乘子准确为 $-8dR x^2/3$。这里没有只凭三个值相等而省略普通余商，也没有反演任何未知头。

Eκ除首个平方项外，各项次数至多4。故在全部三次首根上
$$
\boxed{
[\mathsf t^6]E_\kappa
=\frac{128}{9}n^2d^2R^2x^4\Theta_\infty(x)^2.}
\tag{31}
$$
在 $\mathbf Q(n)$ 中，(22)、(24)及
$A_\infty(2)=-2,\ T_\infty(2)=7$
证明这些头都非零。这里的作用只是证明通用最高次，未排除任何原参数闭面。

将三个真实头全部相乘，使用(22)、(24)，常数和幂次完整约合为
$$
\boxed{
\prod_{G_\infty}[\mathsf t^6]E_\kappa
=2^9n^6R^4c^2A_\infty^4T_\infty^2.}
\tag{32}
$$
两个二次根的头乘积由(28)为
$2^{14}3^4n^8R^4$。因此全部五根的 Eκ 头乘积是
$$
\boxed{
\prod_{\rm all\ five}\operatorname{lead}_\beta E_\kappa
=2^{23}3^4n^{14}R^8c^2A_\infty^4T_\infty^2.}
\tag{33}
$$

## 7. 普遍54次和准确头，不只某个特化

所有五根上
$S_\kappa=(2nK)^4E_\kappa$。
两个二次根的次数为12，三个三次根的次数为10，所以在 $\mathbf Q(n)$ 中
$$
\deg_\beta D_\kappa=54.
$$
在(21)、(33)中加入全部五份 $(2nK)^4$，
$$
\begin{aligned}
[\beta^{54}]D_\kappa
&=(2n)^{20}
\left(\frac{n^2H_\infty}{R}\,n^3cH_\infty\right)^4
\left(2^{23}3^4n^{14}R^8c^2A_\infty^4T_\infty^2\right)\\
&=\boxed{2^{43}3^4n^{54}R^4c^6H_\infty^8A_\infty^4T_\infty^2}.
\end{aligned}
\tag{34}
$$
这一步用全部五根的乘积；没有丢掉未知头零根。

最后 $a_5^{12}=2^{84}d^{12}n^{84}R^{24}$，故
$$
\boxed{
[\beta^{54}]\mathscr R_\kappa
=2^{127}3^4d^{12}n^{138}R^{28}c^6
H_\infty^8A_\infty^4T_\infty^2.}
\tag{35}
$$

4096已经证明 $\mathscr R_\kappa\in\mathbf Q[n,\beta]$。
在 $\mathbf Q(n)$ 中β次数54，意味着它所有β次数高于54的系数在
$\mathbf Q(n)$ 中为零，因而作为 $\mathbf Q[n]$ 的多项式字面为零。
同样，(35)是整个 $\mathbf Q[n]$ 上的系数恒等式。

因此结论不要求反演 $H_\infty,A_\infty,T_\infty$、K1或三次判别式后才成立。重复根、降头及所有特殊 n 的系数值均由同一多项式保留。

## 8. 整个未知头的准确48次厚度

定义
$$
Z_\infty(n)=H_\infty(n)^8A_\infty(n)^4T_\infty(n)^2.
\tag{36}
$$
各因子的真实 n 多项式为
$$
H_\infty=8n^4-16n^3+32n^2-30n+9,
$$
$$
A_\infty=-3n^2+6n-2,
$$
$$
T_\infty=18n^4-72n^3+96n^2-49n+9.
\tag{37}
$$
故
$$
\deg Z_\infty=8\cdot4+4\cdot2+2\cdot4=48.
\tag{38}
$$
最高系数是非零有理常数
$8^8(-3)^4 18^2$。可以只除这个常数，把 $Z_\infty$ 规范为 n 首一48次。

(35)剩余的 n、d、R、c都是第1节同一整个 u0 图的旧单位。因此未知的整头零面准确由(36)给出。保留8、4、2的全部原幂次，不取平方自由替代，不先拆成若干复根。

若不调用第1节的整个 c0 付款，头应仍带 $c^6$，闭常数模型次数为54。本篇48次结论明确使用了所引整 c0 普通证明，未借一个 beta0 子面外推。

这给出两个尚待完整原研究的接口：

- $Z_\infty$ 可逆的局部化；
- 整个 $Z_\infty=0$ 闭商，包含全部48次 n 厚度。

它们不是已经证明的全环直积或CRT分解。要从后续结论拼回原环，仍须保真实有限幂和普通乘子；本篇没有执行这样的排除。

在第二个接口中，局部化旧 $ndRc$ 后的常数代数长度至多48，但β及原 $E_\kappa$ 等来源仍保持。n常数代数有限不等于整个原模型有限或为空。

## 9. 头开图的真β首一54及270纤维长度

在明确的条件系数环
$$
A_0=\mathbf Q[n,(ndRcZ_\infty)^{-1}]
$$
中，令
$$
q_\beta=
\frac{\mathscr R_\kappa}
{2^{127}3^4d^{12}n^{138}R^{28}c^6 Z_\infty}.
\tag{39}
$$
由(35)，它是真正β首一54次。分母是本节条件开图的已指定单位，不回传成全原图单位。

因此
$$
B_{54}=A_0[\beta]/(q_\beta)
$$
自由秩54。再加入原两个 D 值
$$
\mathcal D=B_{54}[\alpha,z]/(q_z,\nu_1).
\tag{40}
$$
旧完整首一证明给其七个基
$$
1,\alpha,\alpha^2,\alpha^3,\alpha^4,z,\alpha z.
$$
所以(40)在 $A_0$ 上自由秩378；这个自由性经过任意参数基变换仍成立。

旧两原式均属于 $(z,\alpha^2)$，有同一个真实双重商
$$
\mathcal D\twoheadrightarrow B_{54}[\epsilon]/(\epsilon^2),
\qquad \alpha\mapsto\epsilon,\quad z\mapsto0.
\tag{41}
$$
其核作为 $B_{54}$ 模自由秩5，基为
$\alpha^2,\alpha^3,\alpha^4,z,\alpha z$。
(41)是模的分裂精确列；不称其为环的直积。

令 C是任意有限长度的 $A_0$ 代数，长度为 $L_C$。
基变换后(40)长度为 $378L_C$，(41)的核长度为 $270L_C$。
乘z的 Fitting 核／像稳定分解给
$$
(\mathcal D\otimes C)[z^{-1}]
\simeq\operatorname{im}(z^N)
$$
且稳定像包含在(41)的核中。因此
$$
\boxed{
\operatorname{length}_C
((\mathcal D\otimes C)[z^{-1}])
\le270L_C.}
\tag{42}
$$
这保全β54和α/z的全部重数。固定允许的 n 几何纤维时，$L_C=1$，原 $(\alpha,\beta,z)$ 核心长度至多270。

其余原条件、旧真实单位的局部化及进一步取商不会增大这一个有限纤维的长度。没有把局部化后的代数称为自由270元，也没有由纤维界推出整个无条件参数环上有限。

本界只计 $(\alpha,\beta,z)$。真实邻值三根标号、物理位置与幅度、共同m、全原H/P系数等仍按原模型另保，不把270当成全部物理几何的长度。

## 10. K=L=0 的完整保留和普通来源边界

在原 z单位图中，旧
$\nu_1=Lz+\alpha^2K$
给 K=0时L=0。若再用原α单位，反向也成立。因此这个整面确须保留。

在 K=L=0上，(5)的 $Z_0=0$，于是 $S_\kappa$ 字面为零；只取它的 norm无法单独检验该面的原 $E_\kappa$。本篇没有据此宣称该面关闭。

后继原输入必须继续保4093中的完整八值，特别原 $E_\kappa$ 和其余两 mean，而不能把它们都换成只看正乘 $S_\kappa$ 的必要式。所有真实 K匹配、同m节点和全物理误差也保持。

本篇的源仍是(7)，加上4096的全部原回填。新内容是同一个必要多项式的精确首项、正确头闭面和头开图的有限纤维界。原头零常数模型没有进行因式分解、字段计算或排除；3971、3988、4049等冻结目标完全不动。

整个原不变子空间问题及本分支尚未闭合；本篇没有把新增必要曲线或有限纤维界当作完成。
