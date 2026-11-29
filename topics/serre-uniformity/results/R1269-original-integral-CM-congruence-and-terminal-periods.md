# R1269：实际整 CM 同余理想、自配对及完整周期的两个末端值

日期：2026-11-29。**已证明。** 固定原 $p=6N+5\equiv11\bmod12$、$p>37$，$m=3N+2$。采用 R1268 的同一有限未分歧 $W=W(k)$、实际最高 new 晶体 Lie 格 $\Lambda=X\oplus Y$、完美对称型 $\mathscr B$ 和整 good-Hecke 像 $\mathbb A$。本文的 $X,Y$ 首先指 R1268.3 两个 deck 格，分别对应 R1233 的正多项式和 $b^2$ 负多项式。模参数在末节另记 $Z=1-B$。

由 R1268.4、1268.14–22，$q=Q_{\mathcal H}\in\mathbb A$ 为 odd；$q:X\to Y$ 满、$q:Y\to X$ 是本原单射，$\ker q=Wg$ 是实际 CM 饱和线，$g$ 的归一在下文确定。用同质 $a_1$ 提升 $\ell$ 得 $e\in X$ 使 $\ell(v)=\mathscr B(e,v)$。$c\mapsto ce$ 给 $\mathbb A\simeq\Lambda$。令 $\mathbb K=\operatorname{Ann}_{\mathbb A}(q)$、$\mathcal R=\mathbb A^{\rm ev}/\mathbb K$。既有同构是 $r\mapsto qre:\mathcal R\simeq Y$；$\mathbb K e$ 恰为实际 CM 线。

## 1. 同一几何 order 的整个同余理想

$\mathbb A$ 保持 $\ker q$，故在其 $W$ 本原生成元上的作用给满射角色 $\chi:\mathbb A\to W$；常数 $W$ 原样作用，$\chi(q)=0$。在 $\mathbb A$ 上令 $\theta(c)=\mathscr B(e,ce)$。由 $c\mapsto ce$、$\mathscr B$ 的完美性及所有 Hecke 的自伴性，$(b,c)\mapsto\theta(bc)$ 为整完美型。取唯一 $a\in\mathbb A$ 使
$$
\theta(ab)=\chi(b)\quad(b\in\mathbb A).
$$
则 $\theta(a)=1$，并有 $ba=\chi(b)a$：将两边乘任意 $c$ 再取 $\theta$ 即可。特别 $qa=0$，$a$ 本原，故 $g=ae$ 是该饱和线的生成元。$\operatorname{Ann}(\ker\chi)=Wa$，因为 $q\in\ker\chi$ 迫左侧包含于 $\mathbb K=Wa$，反向由刚证的特征关系。置 $\eta=\chi(a)$，则 $a^2=\eta a$，于是
$$
\boxed{\displaystyle
\chi(\operatorname{Ann}_{\mathbb A}\ker\chi)=\eta W,\qquad
\mathscr B(g,g)=\eta,\qquad
\mathscr B(g,be)=\chi(b).}
\tag{1269.1}
$$
换任意实际本原 CM 生成元，范数只乘单位平方。因此原本原 CM 范数给出**整个**同余理想和其准确赋值。

上面的 (1269.1) 及下面 (1269.2)、(1269.3)、(1269.4) 的构造本身都无须先假设 $\eta\ne0$。为了确认泛纤维 idempotent 及有限长度，使用原几何 Hecke 源。R1063 §9.1 是 weight-two Jacobian 的实际箭头：先在原 canonical 全组件合成 good 同源及所需六层回返 $r_0$，再沿固定的 $\mathbf Q_p$ 同构运输到 $X_1/\mathbf Q_p$。该节最后两段及 R1257 §3.3 说明这些实际对应彼此交换，且其原 Jacobian 极化的 Rosati adjoint 为自身。这个断言包含 inert 对应，无需将它们下降到 $\mathbf Q$。取这些真正的几何自同态在 $\operatorname{End}^0_{\overline{\mathbf Q}_p}(J_{X_1})$ 中生成的 **$\mathbf Q$-代数** $C$。极化的 Rosati 正性适用于这个实际阿贝尔簇的有理自同态代数。$C$ 中若 $z$ 幂零，$z^\dagger=z$ 且 $z^2$ 幂零，Rosati 正迹型给 $\operatorname{Tr}(zz^\dagger)=\operatorname{Tr}(z^2)=0$，故 $z=0$。因此 $C$ 是有限交换可分 $\mathbf Q$-代数。

对相同 $C$ 依 R1218.7–8 作 Serre tensor、取与这些对应交换的实际阿贝尔 image，再取 §2 的 $p$-系数槽。R1218 文末的 Hecke 自然性、R1220.15–17 的 tame 晶体到真实 Lie 的逐态射比较及 R1257 §3.3 保证这些步骤保留 $C$ 中的复合关系；在 $\Lambda_F$ 上所得生成元就是 R1268.6 的同名实际生成元。因此 $\mathbb A_F$ 是 $C\otimes_{\mathbf Q}F$ 的交换像，仍约化。R1257.10 的 $N^{m+1}$ 是剩余域高权字典中的因子，不在上述几何源内人为另乘。这里没有以 $\mathscr B$ 在 $p$ 进域上的对称性替代 Rosati 正性。于是 $a^2=\eta a$ 且 $a\ne0$ 迫 $\eta\ne0$；$a/\eta$ 是 $\chi$ 因子的泛纤维 idempotent。由 $a$ 本原，$\{t\in W:t\,a/\eta\in\mathbb A\}=\eta W$。结论指 R1257–68 的 actual good-Hecke 像，不调用 R970 带其它素数条件的经典 level-nine 比较。

## 2. 整的单一 Smith 因子及两个 order 的相接

$\mathscr B(g,qY)=0$，$qY$ 与 $g^\perp\cap X$ 同秩 $N$，且前者本原，故二者相等。于是 $\ker(\chi|_{\mathbb A^{\rm ev}})=q^2\mathcal R$，此处先在 R1268.20 的原整嵌入 $\mathcal R\to\mathbb A^{\rm ev}$ 中理解右侧。把 $q^2$ 在 $\mathcal R$ 中的像记作 $\lambda$。$\chi(\mathbb K)=\eta W$，故
$$
\boxed{\displaystyle
\mathcal R/\lambda\mathcal R\simeq W/\eta W,\qquad
\operatorname{coker}(q^2:Y\to Y)\simeq W/\eta W.}
\tag{1269.2}
$$
第一个同构是 $W$-代数同构，由 $r\mapsto\chi(\widetilde r)\bmod\eta$ 实现，$\widetilde r$ 为其任意 even 提升。第二个依 $r\mapsto qre$。因此 $Y$ 上 $q^2$ 除至多一个 Smith 因子外全部为单位，剩余因子生成 $\eta W$。更准确，$\mathbb A^{\rm ev}\to W\times\mathcal R$ 的像是
$$
\mathbb A^{\rm ev}\simeq W\times_{W/\eta W}\mathcal R .
$$
核包含于 $Wa\cap\ker\chi=0$；给定相容的 $(t,r)$，任取 $r$ 的 even 提升后，加一个 $W$ 倍 $a$ 即可将其 $\chi$ 值调为 $t$。

## 3. 已付无穷列与真正的整末端周期

由 R1268.15，$\ell(g)=1$。模 $p$ 原 $\bar g=v_{T_A}/\bar\ell(v_{T_A})$，其中 R1268 §4 给 $\bar\ell(v_{T_A})\ne0$。取 R1262 的实际无穷输出 $v_{T_\infty}$ 的任一提升 $h\in X$。R1262.6 在未除 $\gamma^2$ 的本篇型上给
$$
\rho=\mathscr B(g,h)\equiv
-6m^2\gamma^2/\bar\ell(v_{T_A})\ne0\pmod p .
$$
因此 $\rho$ 是单位。由 $qY=g^\perp\cap X$，存在唯一整 $w_h\in Y$ 满足
$$
\boxed{\displaystyle q w_h=g-(\eta/\rho)h.}
\tag{1269.3}
$$
取 R1268 的实际完整归一对数 $v=xe+qye$、$\bar x=x\bmod\mathbb K$，以及原 period 理想 $I=(\bar x,y)\subset\mathcal R$。不取单叶或任意有理点替代 $v$。令 $b_0=\mathscr B(g,v),\ b_1=\mathscr B(w_h,v)$。对任意 even 提升 $\widetilde y$，两 deck 正交和 $q$ 自伴给
$$
b_0=\chi(x),\qquad
b_1=\mathscr B(q w_h,\widetilde y e)
=\chi(\widetilde y)-(\eta/\rho)\mathscr B(h,\widetilde y e).
$$
从而原 period 理想在 (1269.2) 中的**整**像有准确公式
$$
\boxed{\displaystyle
\mathcal R/(I,\lambda)\simeq W/(\eta,b_0,b_1).}
\tag{1269.4}
$$
特别 $b_1\bmod\eta$ 与 $h$ 的允许选择无关。若 $\eta\in pW$，$\mathcal R_k$ 有唯一包含 $\lambda$ 的极大理想，由 (1269.2) 约化即知；$I$ 在该局部因子为单位当且仅当 $b_0,b_1$ 至少一项在 $W$ 中为单位。

在此非单位同余情形，(1269.3) 模 $p$ 简化为 $\bar q\,\bar w_h=\bar g$。$\bar q:Y_k\to X_k$ 仍单射，所以它确是**唯一负端前驱**。R1262 的 $\widetilde B$ 是原显式 Cartier 增广同构；$P_A=\widetilde B^{-1}(T_A)$ 的最高项由 R1262.5 及 (1269.1) 为零，故 $\deg P_A<N$，负输入 $b^2P_A$ 正属于原 Lie 空间。因原系数在 $\mathbf F_p$，R1229.29 给
$$
\bar w_h=v_{b^2P_A}/\bar\ell(v_{T_A}).
$$
R1233.6、1233.14 的同一槽序号 $\epsilon$ 和单位 $\kappa$ 遂使 $(b_0,b_1)$ 的两个约化等于同一单位 $\epsilon\kappa/\bar\ell(v_{T_A})$ 乘
$$
\big(L(T_A),L(b^2P_A)\big).
\tag{1269.5}
$$
这是该 CM 局部因子需检验的两个指定周期；R1264 的两行可在本对直接读取。本文没有从 $\rho$ 的单位性推出 (1269.5) 非同时消失。

## 4. 在剩余域中实际产生整条零主链

设 $Q_0^{\rm nil}$ 表示 $\bar q$ 在 $\Lambda_k$ 的零主 Fitting 分量上的限制，此符号不指 Jacobi 常数 $Q(0)$。其核维数为一，源于 (1268.4) 的两个整本原块。因此零主分量只有一条 nilpotent Jordan 链。它也是 $\bar\chi$ 的完整局部正则模：在正则代数的这个分量上单位元素成为一个 $\bar q$-cyclic 向量（$\bar q$ 的像为余维一的理想，不能含一）；故该因子等于 $k[\bar q]/(\bar q^s)$，其中 $s$ 是链长。其它 Fitting 分量的 $\bar q$ 可逆。这个论证只用同一 actual order，不将不同特征零同余定理移到整行。

$s$ 为奇数。Fitting 投影可写为 $\bar q^2$ 的多项式，保持 deck；其余可逆分量两 deck 等维。故 nil 分量的 $X$ 比 $Y$ 多一维，而链顶及核均属 $X$。由自伴性，完整像 $\operatorname{im}\bar q=(k\bar g)^\perp$。$\rho$ 单位表明 $\bar h$ 不在完整像内；投掉可逆分量后所得 $\bar h_{\rm nil}$ 仍不在 nil 像内，所以它是这**整条**链的显式 cyclic 顶端。实际多项式 Fitting 投影须保留，未声称 $\bar h$ 本身没有其它 Hecke 分量。若 $\eta\in pW$，则 $\bar g\in\operatorname{im}\bar q$、$s\ge3$；$\bar q^{s-2}\bar h_{\rm nil}$ 是 (1269.3) 指定负端前驱的非零标量倍。若 $\eta$ 为单位，$s=1$，(1269.2) 的商为零，此时没有该负端位。

R1063 §10 在旧最低模型已由两个本原矩形块得到唯一负前驱，并计算该模型的 adjugate 配对。这里沿用那个块论证。当前最高 actual order 的整同余理想、$\lambda$ 的单一非单位 Smith 因子与整纤维积，以及当前完整高周期的整商 (1269.4)、由原 $T_\infty$ 实现的链顶和 (1269.5) 的准确归一，是本篇所增。其它 local factor、原最后 CM jet 的 whole-MW 可达性及指定两个周期共同零仍待证。全篇为纸面证明。
