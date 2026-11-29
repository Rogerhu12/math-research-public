# R12 附录：外部复对称模型的转置交织、原共同平方分母与稠密来源闭根

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127，stable_kernel_return。

**状态：条件性来源定理已证明。** 给定实际有界交织来源后，本文完整支付原有界分子、同一分母、最小/最大闭平方根及其准确域；另外给出只要求稠密交织像的闭根版本。尚未为原 Haar 算子构造所需外部模型与非零交织，故不宣称普通 ISP 已完成。

本条研究外部 Hilbert 模型，区别于已闭的单个原 dyadic 行加一个奇次项的根族。所有转置均来自明确的有界连续双线性型，不以普通 Hilbert 伴随替代。

## 1. 原对象与外部输入

固定一个原 Haar 尾
$$
C=A^{(m_0)}\quad(m_0\ge0)
$$
作用于 $H=L^2(\mathbb Z_2)$。记
$$
Jf(y)=\overline{f(-1-y)},\qquad
[x,y]_H=\langle x,Jy\rangle,\qquad
F^\top=JF^*J.
\tag{1}
$$
内积对第一变量线性。原 $C$ 单射、稠密像、拟幂零，$C^\top=C$。引用 [R24](R24-complex-symmetric-moments-and-escape.md) 与 [R88](R88-riesz-basis-bounded-multipliers-strong-closure.md) 的完整实际结论：$\mathfrak C=\{C\}'$ 交换，其每个元素都为 $J$ 对称；每个闭的 $C^{(d)}$ 不变空间被全部 $F^{(d)}$、$F\in\mathfrak C$ 保持。后者来自同一有限放大上的一致有界强多项式逼近。

设另一个复 Hilbert 空间 $\mathcal K$ 带共轭 $J_{\mathcal K}$，并有
$$
T=J_{\mathcal K}T^*J_{\mathcal K},\qquad
R^2=T,\qquad R\in\{T\}''.
\tag{2}
$$
$T,R$ 均有界。$R\in\{T\}''$ 明确要求 $R$ 与整个 $\{T\}'$ 交换；仅有 $R^2=T$ 不替代此条件。

对 $X:\mathcal K\to H$ 定义矩形转置
$$
X^\top=J_{\mathcal K}X^*J:H\to\mathcal K.
\tag{3}
$$
它线性、有界，$\|X^\top\|=\|X\|$，且
$$
[Xu,v]_H=[u,X^\top v]_{\mathcal K}.
$$
转置反转乘法顺序，并且 $(X^\top)^\top=X$。

主要输入为一个**有界准亲和**
$$
CX=XT,\qquad \ker X=0,\qquad \overline{\operatorname{Ran}X}=H.
\tag{4}
$$
不预先要求 $X$ 有下界、满射或有有界逆。

## 2. 同一转置来源的完整有界平方式

由 (4) 转置，
$$
TX^\top=X^\top C.
$$
因此
$$
G=X^\top X\in\{T\}',\qquad RG=GR.
\tag{5}
$$
这里 $G$ 不声称为 Hilbert 正算子；它是原双线性型的转置 Gram。

定义
$$
P=XX^\top,\qquad Y=XRX^\top.
\tag{6}
$$

**定理 2.1。** 上述来源满足
$$
P,Y\in\mathfrak C,\qquad PY=YP,\qquad
Y^2=CP^2.
\tag{7}
$$
$P$ 与 $Y$ 均为准亲和，且
$$
\|P\|\le\|X\|^2,\qquad
\|Y\|\le\|X\|^2\|R\|.
\tag{8}
$$

证明：交织式直接给
$$
CP=CXX^\top=XTX^\top=XX^\top C=PC,
$$
并因 $RT=TR$ 给 $CY=YC$。由 (5)，
$$
PY=XGRX^\top=XRGX^\top=YP,
$$
以及
$$
\begin{aligned}
Y^2
 &=XRGRX^\top
  =XR^2GX^\top\\
 &=XTGX^\top
  =CXX^\top XX^\top=CP^2.
\end{aligned}
\tag{9}
$$
全部乘积均是有界算子乘积，没有域交换。

$X$ 准亲和使 $X^\top$ 也准亲和，故其乘积 $P$ 单射且稠密像。又由 $CX=XT$ 与 $C,X$ 单射得 $T$ 单射。$T$ 复对称使 $T^*$ 也单射，故 $T$ 稠密像。$R^2=T$ 遂使 $R$ 单射且稠密像；从而 $Y=XRX^\top$ 也准亲和。(8) 直接成立。

原 $\mathfrak C$ 的 $J$ 对称性还自动迫这个实际外部根为复对称：
$$
Y^\top=X R^\top X^\top=Y=XRX^\top.
$$
$X$ 单射、$X^\top$ 稠密像给
$$
R^\top=R.
\tag{10}
$$
这是在 (4) 已付后得到的结论，不是由 $R\in\{T\}''$ 单独断言。证毕。

### 2.2 反向准亲和同样适用

若实际提供的是 $Z:H\to\mathcal K$，满足
$$
ZC=TZ,\qquad Z\text{ 准亲和},
$$
则 $X=Z^\top$ 满足 (4)。全部公式变为
$$
P=Z^\top Z,\qquad Y=Z^\top RZ,\qquad Y^2=CP^2.
\tag{11}
$$
所以两个交织方向都可使用，但始终保持同一个 $Z$ 及其真实转置。

## 3. 最大闭根：平方域由原式支付

定义
$$
D_{\max}=\{x\in H:Yx\in\operatorname{Ran}P\},
\qquad S_{\max}x=P^{-1}Yx.
\tag{12}
$$
这是准确最大商域，不把 $\operatorname{Ran}P$ 与其闭包交换。

$S_{\max}$ 闭：若 $x_n\to x$、$S_{\max}x_n\to y$，则
$Py=\lim PS_{\max}x_n=\lim Yx_n=Yx$。由于 $P$ 单射，$x\in D_{\max}$ 且 $S_{\max}x=y$。

由 $PY=YP$，
$$
PH\subset D_{\max},\qquad S_{\max}P=Y,
\tag{13}
$$
故域稠密。对 $x\in D_{\max}$ 写 $y=S_{\max}x$，则 $Py=Yx$。计算
$$
P Yy=Y Py=Y^2x=CP^2x=P(CPx).
$$
消去单射 $P$ 后得
$$
Yy=CPx=PCx.
$$
于是 $y\in D_{\max}$、$S_{\max}y=Cx$。准确地，
$$
\boxed{\operatorname{Dom}(S_{\max}^2)=D_{\max},\qquad
S_{\max}^2=C|_{D_{\max}}.}
\tag{14}
$$
$S_{\max}$ 单射，且像包含 $YH$，所以像稠密。每个 $F\in\mathfrak C$ 与 $P,Y$ 交换，故
$$
F D_{\max}\subset D_{\max},\qquad
S_{\max}Fx=F S_{\max}x.
\tag{15}
$$

这正是[原同一分母最大稳定根入口](R12-appendix-same-flat-denominator-maximal-stable-root-and-all-flag-cores.md)所需的真实代数式及域；本文已从外部交织独立支付 (12)–(15)，没有把代数平方式直接当成全域有界根。

## 4. 实际最小来源图与最大图的区别

在 $\operatorname{Ran}X$ 上定义
$$
S_0(Xu)=XRu.
\tag{16}
$$
$X$ 单射使其单值，且
$$
YX=XR G=PXR.
$$
因此 $S_0\subset S_{\max}$。令
$$
\mathcal G_{\min}
=\overline{\{(Xu,XRu):u\in\mathcal K\}},
\qquad S_{\min}=\overline{S_0}.
\tag{17}
$$
闭包在 $H\oplus H$ 中取；包含于已闭单值图 $\mathcal G(S_{\max})$，故确是稠密定义闭算子的图。

若 $(Xu_n,XRu_n)\to(x,y)$，则
$$
(XRu_n,XR^2u_n)=(XRu_n,CXu_n)\to(y,Cx).
$$
所以同一闭图给
$$
\operatorname{Dom}(S_{\min}^2)=\operatorname{Dom}S_{\min},
\qquad S_{\min}^2=C|_{\operatorname{Dom}S_{\min}}.
\tag{18}
$$
它也单射、稠密像；后者例如由 $C\,\operatorname{Ran}X\subset\operatorname{Ran}S_0$ 得到。

**同一分母的来源核心。** $X^\top H$ 在 $\mathcal K$ 稠密，而 $u\mapsto(Xu,XRu)$ 有界。因此
$$
\overline{\{(Ph,Yh):h\in H\}}
=\mathcal G_{\min}.
\tag{19}
$$
故 $PH$ 是 $S_{\min}$ 的图核心。没有由此声称它是 $S_{\max}$ 的图核心。

由 (10) 及实际连续双线性型，(17) 的转置图是
$$
X^\top y=R X^\top x.
$$
这与 $Py=Yx$ 等价，因为 $X$ 单射。因此
$$
S_{\min}^{\top}=S_{\max},\qquad
S_{\max}^{\top}=S_{\min}.
\tag{20}
$$
这里转置指 $JS^*J$。最小与最大图是否相等仍是另一问题；构造任一个真实稳定闭根不需要先支付该等式。

$\mathcal G_{\min}$ 闭且 $C^{(2)}$ 不变，原 R88 的同有限放大强多项式来源使每个 $F\in\mathfrak C$ 保持此图。所以 (15) 对 $S_{\min}$ 也成立。两域均非全 $H$、两根均无通常范数界，否则闭性和稠域给出原 $C$ 的有界平方根，违反[原全整幂根的重数分类](R12-appendix-all-integer-power-root-multiplicity-and-closed-root-domains.md)。

## 5. 只稠密交织像的闭根版本

准亲和是第2节得到非零有界共同分母的充分输入。若目标仅为稳定闭根，可允许更宽的来源。

**定理 5.1。** 假设 $CX=XT$、$\operatorname{Ran}X$ 稠密，仍有 $R^2=T$，并另外明确支付
$$
R^\top=R,\qquad [R,X^\top X]=0.
\tag{21}
$$
不要求 $X$ 单射。则 (16) 单值、可闭，其闭包是单射、稠密像、稠密定义的闭算子 $S$，满足
$$
\operatorname{Dom}(S^2)=\operatorname{Dom}S,\qquad
S^2=C|_{\operatorname{Dom}S}.
\tag{22}
$$

证明：$X$ 稠密像使 $X^\top$ 单射。若 $Xu=0$，则 $Gu=0$，(21) 给
$G Ru=RGu=0$，所以 $X^\top XRu=0$，再由 $X^\top$ 单射得 $XRu=0$。故 (16) 单值。

对 $u,v\in\mathcal K$，
$$
\begin{aligned}
[S_0Xu,Xv]_H
 &=[Ru,Gv]_{\mathcal K}
  =[u,RGv]_{\mathcal K}\\
 &=[u,GRv]_{\mathcal K}
  =[Xu,S_0Xv]_H.
\end{aligned}
\tag{23}
$$
这是在稠密域 $\operatorname{Ran}X$ 上的连续 $J$ 对称性，故 $S_0$ 可闭：若 $Xu_n\to0$、$XRu_n\to y$，(23) 使 $[y,Xv]=0$ 对全部 $v$ 成立，稠密性迫 $y=0$。

$S_0\operatorname{Ran}X\subset\operatorname{Ran}X$ 且 $S_0^2Xu=CXu$。对闭图用与 (18) 相同的两列极限，得 (22)。单射由 $C$ 单射，稠密像由 $C\operatorname{Ran}X\subset\operatorname{Ran}S_0$。证毕。

一种已明确满足 (21) 的外部条件为：
$$
R\in\overline{\mathbb C[I,T]}^{\mathrm{SOT}},\qquad R^2=T.
\tag{24}
$$
强逼近的每个多项式都为 $J_{\mathcal K}$ 对称；其弱转置极限给 $R^\top=R$，而强极限与每个 $\{T\}'$ 元素交换。由 (5)，得到 (21)。

本节中 $XX^\top$ 可以为零，不能继续套第2节“非零准亲和分母”的结论，也不能据此直接使用有界 $\gamma$ 零因子。这里真正付出的是实际来源图 (17) 的单值与可闭性。

## 6. 与原不变空间的准确连接

### 6.1 准亲和输入直接产生原有界零因子

在第2节情形，原首位酉给 $\gamma(F)=UFU$，$\gamma(C)=-C$、$\gamma^2=I$。记
$$
A=Y\gamma(P),\qquad B=P\gamma(Y).
$$
原交换代数中
$$
A^2+B^2=0.
$$
因此
$$
K_\pm=A\pm iB,\qquad K_+K_-=0.
\tag{25}
$$
$P,Y$ 及其 $\gamma$ 像均准亲和，所以 $A\ne0$。又
$\gamma(K_\pm)=\pm iK_\mp$，故两个 $K_\pm$ 都非零。于是
$$
0\ne\overline{\operatorname{Ran}K_+}\subset\ker K_-\ne H
\tag{26}
$$
是原 $C$ 的真超不变空间。这里重用[原首位 $\gamma$ 同源桥](R12-appendix-first-bit-gauge-zero-divisors-and-single-forward-column-hyperinvariants.md)，只将已付的新有界 $P,Y$ 代入。

### 6.2 稠密像版本的上一尾闭图

定理5.1若应用于 $C=A^{(m_0)}$、$m_0\ge1$，令 $a=\alpha_{m_0-1}>0$。原上一尾在真实首位分解中为
$$
A^{(m_0-1)}=
\begin{pmatrix}0&C\\aI&0\end{pmatrix}.
$$
于是
$$
\mathcal L=\{(a^{-1/2}Sx,x):x\in\operatorname{Dom}S\}
\tag{27}
$$
是非零、真、闭的不变空间：其像的第二坐标为 $a^{1/2}Sx$，再次用 (22) 给第一坐标 $Cx$。它是真空间因为是单值闭图，不能等于整个 $H\oplus H$。逐个更低原尾用 $\mathcal L\oplus\mathcal L$ 提升，得到原 $A^{(0)}$ 的非零真不变空间。这是[全部普通原旗与稳定闭根](R12-appendix-all-ordinary-invariant-common-coordinate-flags-and-stable-closed-roots.md)中的实际方向。

若第5节只在 $m_0=0$ 得到闭根，(27) 不擅自把一个额外构造的“上一尾”当成原 $A^{(0)}$；此时仍须另付原 $C$ 的直接桥。第2节准亲和版本则由 (26) 没有此限制。

## 7. 两个不能充当实际来源的快捷替代

### 7.1 紧来源或紧准亲和均不满足第2节

原 $\mathfrak C$ 没有非零紧元，见 [R12](R12-normalized-powers-and-compact-commutant.md)。若 (4) 的 $X$ 紧，则非零准亲和 $P=XX^\top\in\mathfrak C$ 紧，矛盾。

若外部 $T$ 紧，则
$$
CP=XTX^\top
$$
是紧的原交换子，但 $C,P$ 单射使它非零，仍矛盾。反向准亲和由 (11) 同样排除。因此第2节不能直接借一个通用紧模型或紧交织，必须给出真正非紧来源。

这不排除第5节的非单射稠密来源；那里 $XX^\top$ 可能为零，不能沿用上述非零性。

### 7.2 $C\oplus C$ 的便宜块根没有支付条件

$\operatorname{diag}(C,C)$ 确有有界根
$$
R_0=\begin{pmatrix}0&C\\I&0\end{pmatrix},
$$
但 $R_0$ 不与 $\operatorname{diag}(I,0)\in\{\operatorname{diag}(C,C)\}'$ 交换，故不是本条所需的双交换子根。

并且任意交织行 $X:H^{(2)}\to H$ 写作 $X=[A,B]$，其中 $A,B\in\mathfrak C$。原 $\mathfrak C$ 交换使
$$
X(Bx,-Ax)=0.
$$
若两列不全零可选 $x$ 使该向量非零；若一列为零则相应坐标已给非零核。故这样的行不可能准亲和。反向交织列的伴随行同样有非零核，故该列不能稠密像。有限或可数重拷贝也有相同的两坐标障碍。

## 8. 尚需构造的对象

本条的新入口是一个明确的外部有界来源：构造 (2)、(4)；或对某个真实尾 $m_0\ge1$ 构造第5节的非零稠密交织像及 (21)。如果找到的交织像本来非零且不稠密，其闭包已经给出该尾的真不变空间，亦可沿原首位块提升。

通用连续模型中“相似于平移的一个 part”没有付半时根保持该 part；普通 Hilbert 准亲和也不自动保持外部转置结构。本文没有构造这个 $X$，没有将 $R^2=T$ 单独升级成 $R\in T''$，没有把 $PH$ 对最小图的核心移给最大图。下一输入仍是实际非局部交织或直接双线性矩来源。
