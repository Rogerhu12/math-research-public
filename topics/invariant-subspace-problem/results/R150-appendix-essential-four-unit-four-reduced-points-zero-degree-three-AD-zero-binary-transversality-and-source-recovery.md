# R150：三邻非零矩中 AD 零边的原二元三次横截与 D 来源恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明的原来源约束；未排除整个图。** 在三邻 $m\ne0$ 分支的闭面 $G_{AD}=0$ 上，取 $G_{BD},G_{CD}$ 为单位的真实图。原二元三次在实际比值 $t=G_{CD}/G_{BD}$ 处的导数是单位；一个伴随四阶矩也为单位。因此原 $D$ 节点的全部三条普通偏导可以恢复 $G_{AB},G_{AC}$，并迫活动四点 Gram 非退化。再保留原 Euler 常数项，得到一个显示的二次标量方程。

本篇**不要求 $G_{AB}$ 或 $G_{AC}$ 为单位**，故同时保留其中一条为零的混合两缺边图。它不把 $D$ 的两邻活动点结构当成已排除的零点两邻结构，不声称这些必要来源已经支付所有原 mean、$H$、最高多项式或物理支撑条件。证明为纯纸面有限组合，没有执行数学计算。

## 1. 原图、单位及归一化

使用[三邻非零矩完整碰撞面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的同一原商。$w$ 恰邻 $A,B,C$，$U_D=0$，而

$$
a,b,c,d,m,U_A,U_B,U_C
\quad\text{均为单位},\qquad a+b+c+d=1.
\tag{1}
$$

该文还支付全部邻值 $v_A,v_B,v_C$、它们与 $1$ 的差及彼此差为单位，其中 $v_i=U_i/(2m)$。因此

$$
d-\frac12
=-\frac{(1-v_A)(1-v_B)(1-v_C)}{2v_Av_Bv_C}
\tag{2}
$$

是整个当前分支的真单位。本篇不预设 $d-1$ 为单位。

令 $G_{AD}=0$，并在 $G_{BD}G_{CD}$ 为单位的图上工作。由[相对零边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)的 $(G_{BC},G_{AD})=(1)$，$G_{BC}$ 在此闭面也是真单位。

将全部 $G,U$ 除以 $G_{BD}$，记

$$
G=
\begin{pmatrix}
0&x&y&0\\
x&0&e&1\\
y&e&0&t\\
0&1&t&0
\end{pmatrix},
\qquad e,t\ \text{为单位}.
\tag{3}
$$

$x,y$ 不取逆。原 mean 与普通节点偏导分别齐次为二次、三次，所以 (3) 是真实同源缩放。

仍用

$$
\beta(z)=z(z-\tfrac12),\qquad
\gamma(z)=z(z-\tfrac12)(z-1).
$$

## 2. 四条原来源及实际二元三次

令 $\Lambda_{b,c}$ 是两个节点的原矩泛函：

$$
\Lambda_{b,c}(X_B^jX_C^\ell)=m_j(b)m_\ell(c),
\quad
(m_0,m_1,m_2,m_3)=(1,z,\beta(z),\gamma(z)).
$$

以下形式变量不是物理位置。置

$$
L=X_B+tX_C,\quad V=xX_B+yX_C,\quad T=X_BX_C,
\quad E=X_AV+eT.
\tag{4}
$$

原 $D$ 的三个普通偏导分别支付

$$
\Lambda_{a,b,c}(L^3)=0,\qquad
\Lambda_{a,b,c}(EL^2)=0,\qquad
\Lambda_{a,b,c}(E^2L)=0.
\tag{5}
$$

由[邻居三角内相邻两缺边排除第 2 节](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-adjacent-two-missing-edge-faces-are-empty.md)同一六次 Euler 身份及原 $w$ 三次偏导，另有

$$
\Lambda_{a,b,c}(E^3)=0.
\tag{6}
$$

这里 (5)–(6) 不需要 $G_{AB}=0$ 或 $G_{AC}=0$。等价地，

$$
\boxed{\Lambda_{a,b,c}\bigl((E+zL)^3\bigr)\equiv0.}
\tag{7}
$$

定义同一个原二元矩的四个多项式

$$
\begin{aligned}
P(t)&=\Lambda_{b,c}(L^3)
=\gamma(b)+3\beta(b)ct+3b\beta(c)t^2+\gamma(c)t^3,\\
B(t)&=\Lambda_{b,c}(TL^2)
=\gamma(b)c+2\beta(b)\beta(c)t+b\gamma(c)t^2,\\
K(t)&=\Lambda_{b,c}(T^2L)
=\gamma(b)\beta(c)+\beta(b)\gamma(c)t,\\
D_0&=\Lambda_{b,c}(T^3)=\gamma(b)\gamma(c).
\end{aligned}
\tag{8}
$$

$P',P''$ 等只表示 (8) 中对比值变量 $t$ 的多项式导数；它们不是对原理想成员求导后擅加的方程。原来源是 (5)–(7)。

令 $v=y-xt$。因为 $V=xL+vX_C$，前两条原来源给

$$
P(t)=0,\qquad
\frac{avP'(t)}3+eB(t)=0.
\tag{9}
$$

## 3. 整个 P' 零闭面为空

本节在原系统上额外取商 $P'(t)=0$，证明单位返回；不假设其约化。

由 (9) 和 $e$ 的单位性，$B(t)=0$。记

$$
p=b-\frac12,\qquad q=c-\frac12.
$$

有准确身份

$$
B=\frac b3P'-bc(p+qt).
\tag{10}
$$

因此 $p+qt=0$。再分别展开 $P'$ 和 $P-tP'/3$，在该关系下得到

$$
q\bigl[b+(c-1)t\bigr]=0,\qquad
q\bigl[(b-1)+ct\bigr]=0.
\tag{11}
$$

这里仅除以 $b,c,t$。相减给 $q(1-t)=0$，于是

$$
\boxed{b+c=1,\qquad p(t-1)=0.}
\tag{12}
$$

若再取 $p=0$，则 $b=c=1/2$。因为 $G_{AD}=0$，原最高节点式在 $A$ 是

$$
\mathcal C_A=\mathcal C_{b,c}(x,y)+U_A^3.
$$

当 $b=c=1/2$ 时，二元三次 $\mathcal C_{b,c}$ 的全部系数为零，遂有 $U_A^3=0$，与旧单位矛盾。因此 $p$ 在当前 $P'$ 零商中为真单位。(12) 进而给 $t=1$，并由总权关系得到

$$
d=-a,\qquad 2a+1\ \text{为单位}.
\tag{13}
$$

最后一个单位来自 (2)，不是额外的半权排除。

### 3.1 同一 D 来源与三条原 mean

设

$$
M=bx+cy,\qquad v=x-y.
$$

由于 $b+c=1$，对本节出现的齐次多项式 $H$ 有原矩身份

$$
\Lambda_{b,c}\bigl((X_B+X_C)H\bigr)
=\left(1-\frac{\deg H}{2}\right)\Lambda_{b,c}(H).
\tag{14}
$$

(14) 仅用于 $H=V^2,VT,T^2$；各变量次数至多二，乘后至多三，因此只使用原四个矩，不延长原矩序列。其证明是逐单项式使用
$m_{j+1}(b)=(b-j/2)m_j(b)$ 及 $c$ 的同式。

由第三条 (5) 得

$$
\Lambda(E^2L)=-ebcp\,[av-ep]=0,
$$

所以

$$
\boxed{av=ep.}
\tag{15}
$$

按原定义

$$
E_i=\mathbf e_i-2(\mathsf D\mathbf d)_i
-2\mathbf d_i^2+4F\mathbf d_i,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d),
$$

在 (12)–(13) 及 $t=1$ 下，原 $E_D$ 准确为

$$
E_D=2a(M-1)-1.
$$

于是

$$
M=1+\frac1{2a}.
\tag{16}
$$

接着将 (15)–(16) 代入原 $E_A$，得到

$$
E_A=\frac{2a+1}{4a^2}\bigl(4bce^2p^2-1\bigr).
\tag{17}
$$

由 (13)，

$$
4bce^2p^2=1.
\tag{18}
$$

同样，把这些同源关系代入原 $E_B$，得到

$$
E_B=\frac{p}{2ab}\bigl(4abce-1-2a\bigr).
\tag{19}
$$

故

$$
4abce=1+2a.
\tag{20}
$$

为核对 (17)–(19)，可直接用

$$
x=M+cv,\quad y=M-bv,\quad
F=a(M-1)+bce=\frac12+bce,
$$

$$
\mathbf d_B=\frac12+ce(p+1),\qquad
\mathbf d_C=\frac12+be(1-p).
$$

所有分母 $a,b,p,2a+1$ 都已由原来源支付。

### 3.2 原 Euler 常数项的单位返回

令 $Z=y+cv=M-2pv$。在 $b+c=1$ 下直接展开原矩，有

$$
\Lambda(V^3)=-bcp\,v^3,\qquad
\Lambda(V^2T)=-bcp\,vZ,
$$

$$
\Lambda(VT^2)=bcp^2Z,\qquad
\Lambda(T^3)=-b^2c^2p^2.
\tag{21}
$$

因此将 (15) 代入原 (6)，准确得到

$$
\frac{\Lambda(E^3)}{e^2bcp^2}
=\frac32Z-e\left[bc+\frac{\gamma(a)}{a^3}p^2\right]=0.
\tag{22}
$$

再用 $bc=1/4-p^2$、(15)–(16)，(22) 等价于

$$
\boxed{6a^2+3a=e\bigl[a^2+(6a+2)p^2\bigr].}
\tag{23}
$$

置 $k=ep^2$。由 (18)–(20)，

$$
k=\frac{a}{1+2a},\qquad ek-4k^2=1.
\tag{24}
$$

$k$ 为真单位。故 (23) 的右端为

$$
\begin{aligned}
ea^2+(6a+2)k
&=\frac{a^2}{k}+(4a^2+6a+2)k\\
&=a(1+2a)+2a(a+1)\\
&=a(3+4a).
\end{aligned}
$$

(23) 遂给 $2a^2=0$，而 $a$ 为旧单位。这是普通单位返回。

由此，整个附加闭面 $P'(t)=0$ 为空，所以在未取该闭面的原商中

$$
\boxed{P'(t)\ \text{为真单位}.}
\tag{25}
$$

## 4. 伴随矩 B(t) 也是单位

现在使用 (25)，在原商上附加 $B(t)=0$。由 (9)，$v=0$。第三条 (5) 随即给 $K(t)=0$，再由 (6) 给 $D_0=0$。具体地，在 $V=xL$ 下，这两条来源分别是

$$
2ae xB+e^2K=0,\qquad
\gamma(a)x^3P+3\beta(a)ex^2B+3ae^2xK+e^3D_0=0.
$$

因此当前商满足

$$
P=B=K=D_0=0.
\tag{26}
$$

因为 $D_0=\gamma(b)\gamma(c)$，只需在四个权闭面返还单位。

若 $b=1/2$，(8) 给 $B=\gamma(c)t^2/2$，所以 $\gamma(c)=0$。然后 $P=3\beta(c)t^2/2$，故 $\beta(c)=0$，即 $c=1/2$。此时 $P'=0$，与 (25) 矛盾。

若 $b=1$，由 $K=\gamma(c)t/2=0$ 得 $\gamma(c)=0$，由 $B=\beta(c)t=0$ 得 $c=1/2$。但这时 $P=3t/4$ 是单位。交换 $B,C$ 给另外两面；交换只把 $L$ 乘以旧单位 $t$，且在 $P=0$ 上对应导数为 $-P'/t$，所以 (25) 的单位性保持。

故四个因子 $b-1/2,b-1,c-1/2,c-1$ 在 (26) 的商中都为单位，与 $D_0=0$ 矛盾。没有把乘积零当作约化选择。于是

$$
\boxed{B(t)\ \text{为真单位}.}
\tag{27}
$$

## 5. 原两条边的恢复与活动 Gram 非退化

定义

$$
r=-\frac{3B(t)}{P'(t)},\qquad
\kappa=1-\frac1{2a}.
\tag{28}
$$

$r$ 为真单位，$\kappa$ 不预设为单位。由 (9)，

$$
y-xt=\frac{er}{a}.
\tag{29}
$$

将 $V=xL+(er/a)X_C$ 代入第三条 (5)，使用第二条 (5) 消去同一个交叉项，得到

$$
\frac{x}{e}B+\frac{\kappa r^2P''}{6}+rB'+K=0.
$$

因此置

$$
A=-\frac{\kappa r^2P''/6+rB'+K}{B},
\tag{30}
$$

便有真实原边恢复

$$
\boxed{x=eA,\qquad y=e\left(tA+\frac ra\right).}
\tag{31}
$$

特别，

$$
\boxed{\det G=(xt-y)^2=\left(\frac{er}{a}\right)^2
\quad\text{为单位}.}
\tag{32}
$$

(32) 是活动四点原 Gram 的结论；没有对 $x$ 或 $y$ 取逆，没有把全五列 Gram 的秩自动替换为四列的秩。

## 6. 保全部交叉项的最后二次标量

最后仍须保留原 Euler 常数项 (6)。由 (30)–(31)，它准确等价于

$$
\begin{aligned}
0={}&\frac32BA^2+\frac32rB'A+3KA\\
&+\kappa(2\kappa-1)r^3\gamma(c)
+\frac32\kappa r^2B''
+3rK'+D_0.
\end{aligned}
\tag{33}
$$

这里所有 $P,B,K$ 及其导数都在同一个原比值 $t$ 处取值。因为 $A$ 在 (30) 中对 $\kappa$ 为一次式，(33) 是一个显示的二次标量方程。

核对 (33) 可直接展开

$$
\begin{aligned}
\frac{\Lambda(E^3)}{e^3}={}&
\gamma(a)\left[
A^2\frac ra P'
+A\frac{r^2}{2a^2}P''
+\frac{r^3}{a^3}\gamma(c)
\right]\\
&+3\beta(a)\left[
A^2B+A\frac ra B'
+\frac{r^2}{2a^2}B''
\right]\\
&+3a\left[AK+\frac ra K'\right]+D_0.
\end{aligned}
$$

这里已用 $P=0$。再使用 $rP'=-3B$，并减去
$3(a-1)A$ 倍的 (30) 所对应零式，即得 (33)。两个交叉项及其真实系数都保留了。

## 7. 准确的反向范围与未付项

在 (1)–(3) 的原单位图内，原完整系统必然给 (25)、(27) 以及 (28)–(33)。

反向只能说：在这些单位已成立的代数图中，若 $P=0$ 且按 (30)–(31) 定义原两条边，那么原 $D$ 的三条普通偏导 (5) 全部为零；再加 (33)，恰支付同一个原 Euler 常数项 (6)。这一反向只涉及这四条已逐式核对的来源。

其余原 mean、其他节点偏导、完整 $H$／最高多项式、真实支撑位置和原秩条件仍须同时满足。本篇没有证明 $G_{AD}=0$ 全面为空，也没有排除 $x=0$ 或 $y=0$ 的混合两缺边图。尤其，它不把先前仅闭合邻居三角内两缺边的结论扩成所有相邻两缺边。
