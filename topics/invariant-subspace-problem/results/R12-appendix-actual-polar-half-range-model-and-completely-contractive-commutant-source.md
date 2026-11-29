# R12 后续：实际共同分母的规范转置平方因子与完全收缩外部模型

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：全部构造与范数断言已证明。** 本稿从一个已经存在的原准亲和分母直接构造外部模型及非局部交织，因而不再把这两个对象的存在作为假设。外部模型的平方根仍未构造；本文不宣称原普通 ISP 已完成。

接[外部转置来源](R12-appendix-external-complex-symmetric-transpose-sources-and-dense-range-stable-roots.md)。与该条件性入口的区别，是下面的 $X,T_P$ 由真实 $P$ 的有界极分解唯一规定，并给完整交换子和全部有限矩阵放大的范数控制。

## 1. 原分母与规范外部共轭

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=\{C\}'$，原共轭
$$
Jf(y)=\overline{f(-1-y)}.
$$
使用 [R24](R24-complex-symmetric-moments-and-escape.md)、
[R88](R88-riesz-basis-bounded-multipliers-strong-closure.md) 已付的实际性质：
$\mathscr A$ 交换且全部 $F\in\mathscr A$ 满足 $JF^*J=F$；
$C$ 单射、稠密像、拟幂零。

任取已经给定的准亲和 $P\in\mathscr A$，不假设 $P$ 可逆。
可具体取[共同全部幂范数逼近稿](R12-appendix-accretive-sources-norm-approximated-by-common-power-quasiaffinities.md)中的任意 $R_n$：
它确为原 $\bigcap_{k\ge1}C^k\mathscr A$ 内的非零收缩，并在全部原旗上准亲和。这里只选择其中一个固定成员，不取未知的极限根。

写真实极分解
$$
P=U A,\qquad A=|P|,\qquad B=|P^*|=UAU^*.
\tag{1}
$$
$P$ 单射且稠密像使极因子 $U$ 为酉，$A,B$ 为单射、稠密像的正算子。由 $JP^*J=P$ 及极分解唯一性，
$$
JUJ=U^*,\qquad JAJ=B,\qquad JBJ=A.
\tag{2}
$$

在同一底层 Hilbert 空间上改用外部共轭
$$
K=UJ.
\tag{3}
$$
它反线性、等距，并且
$$
K^2=UJUJ=I,\qquad KBK=B.
\tag{4}
$$
所以 $K$ 确为共轭，与 $B$ 及其连续函数演算交换。

令外部空间为 $\mathcal K=(H,K)$，并取
$$
X=B^{1/2}:\mathcal K\longrightarrow H.
\tag{5}
$$
这里 $X$ 是原 Hilbert 范数下的实际有界正算子，单射且稠密像。矩形转置准确为
$$
X^\top=KX^*J=B^{1/2}U=UA^{1/2}.
$$
因此
$$
\boxed{XX^\top=P,\qquad XX^*=B,\qquad
\|X\|^2=\|P\|.}
\tag{6}
$$
不同共轭之间的转置不能改写成普通伴随；通常 $X^\top\ne X^*$。

## 2. 半值域的实际不等式

需要的算子不等式可直接证明。若 $V$ 为收缩、$B\ge0$ 且
$$
VB^2V^*\le B^2,
$$
则
$$
(VBV^*)^2
=VBV^*VBV^*\le VB^2V^*\le B^2.
$$
由正算子平方根的单调性，
$$
VBV^*\le B.
\tag{7}
$$
平方根单调性例如直接由
$$
D^{1/2}=\frac1\pi\int_0^\infty t^{-1/2}D(tI+D)^{-1}\,dt
$$
及正算子逆序性得到；可先对严格正算子作积分，再令正则参数下降到零。这里没有假设 $V$ 与 $B$ 交换。

对每个 $F\in\mathscr A$，真实交换式 $FP=PF$ 给
$$
FB^2F^*=FPP^*F^*
=PFF^*P^*\le\|F\|^2B^2.
$$
$F=0$ 的情形直接；其余以 $V=F/\|F\|$ 应用 (7)，得到
$$
\boxed{FBF^*\le\|F\|^2B.}
\tag{8}
$$

这确实控制 (5) 的实际值域。为自含起见，在稠密的 $\operatorname{Ran}X$ 上定义
$$
D_F^*(Xh)=XF^*h.
$$
$X$ 单射使定义单值；(8) 给
$$
\|XF^*h\|^2\le\|F\|^2\|Xh\|^2.
$$
所以 $D_F^*$ 唯一延拓为有界算子。取伴随可得
$$
FX=XD_F,\qquad \|D_F\|\le\|F\|.
\tag{9}
$$
$X$ 单射同时付 (9) 的唯一性。没有先把 $X^{-1}$ 写成全域有界算子。

## 3. 原完整交换子的完全收缩实现

定义
$$
\rho_P(F)=D_F.
$$

**定理 3.1。** $\rho_P:\mathscr A\to\mathcal B(\mathcal K)$ 是含单位、单射、完全收缩的代数同态：
$$
F X=X\rho_P(F),\qquad
\|\rho_P^{(d)}(\mathbf F)\|\le\|\mathbf F\|
\quad(d\ge1).
\tag{10}
$$
其每个成员都为 $K$ 对称。

证明：含单位、线性和乘法性均由 (9) 的唯一性得到。若 $\rho_P(F)=0$，则 $FX=0$；$X$ 稠密像迫 $F=0$，故同态单射。

对 $\mathbf F=[F_{ij}]\in M_d(\mathscr A)$，它与
$I_d\otimes P$ 交换。对正算子 $I_d\otimes B$ 完整重复 (7)–(9)，范数常数不增加。所得因子由唯一性就是 $[\rho_P(F_{ij})]$，从而付全部 (10)。

对 $F\in\mathscr A$，转置 (9) 得
$$
X^\top F=\rho_P(F)^\top X^\top,
$$
因为原 $F^\top=F$。另一方面，$FP=PF$ 和 (6)、(9) 给
$$
X\rho_P(F)X^\top
=FXX^\top=XX^\top F
=X\rho_P(F)^\top X^\top.
$$
消去单射 $X$，再用 $X^\top$ 稠密像，得到
$$
\rho_P(F)^\top=\rho_P(F).
\tag{11}
$$
这里右侧转置使用 $K$。证毕。

该实现还在实际预对偶意义下正常。对固定 $h,k$，若 $k=Xk_0$，
$$
\langle\rho_P(F)h,k\rangle
=\langle F Xh,k_0\rangle.
$$
一般 $k$ 可由 $\operatorname{Ran}X$ 中向量逼近；(10) 使相应泛函在 $\mathscr A$ 的预对偶范数中收敛。故每个矩阵系数都是原正规泛函。特别在一致有界的集合上，原 WOT 收敛可运输为 $\rho_P$ 后的 WOT 收敛。本稿不把这改成任意强收敛的自动运输。

## 4. 已构造的实际外部 $T_P$

现在定义
$$
T_P=\rho_P(C).
\tag{12}
$$
所有对象都已经从原 $P$ 构造，而非待找的外部算子。准确地，
$$
\boxed{
CX=XT_P,\qquad
T_PX^\top=X^\top C,\qquad
T_P^\top=T_P.
}
\tag{13}
$$
两个交织方向的映射均准亲和。并且对全部多项式 $p$ 和整数 $n\ge1$，
$$
\boxed{
\|p(T_P)\|\le\|p(C)\|,\qquad
\|T_P^n\|\le\|C^n\|.
}
\tag{14}
$$
因此 $T_P$ 拟幂零；由 $C,X$ 单射得 $T_P$ 单射，由 $K$ 对称性再得其像稠密。

在 $\operatorname{Ran}X$ 上给自然范数
$$
\|x\|_P=\|X^{-1}x\|_H.
$$
(13) 等价于 $C$ 保持这个实际算子值域，并在此 Hilbert 范数中对应有界算子 $T_P$。这是原 $P$ 的正平方根值域，不将其与 $\operatorname{Ran}P$ 或任何原物理孔权域混同。

### 4.1 全旗来源的实际提升

如果所选 $P$ 已在全部原普通不变旗上准亲和，则每个原 $C$ 不变闭空间 $M$ 给闭空间
$$
\mathcal K_M=X^{-1}M.
$$
它对 $T_P$ 不变。又
$$
PM=X(X^\top M)\subset X\mathcal K_M,
$$
而 $\overline{PM}=M$，所以 $X:\mathcal K_M\to M$ 单射且稠密像。

对原旗 $N\subset M$，诱导映射
$$
\mathcal K_M/\mathcal K_N\longrightarrow M/N,\qquad
u+\mathcal K_N\longmapsto Xu+N
\tag{15}
$$
有界、单射且稠密像；有界性由商距离直接估计，单射性来自
$Xu\in N\iff u\in\mathcal K_N$。这是一条真实旗来源；没有声称所有外部不变空间都来自这个提升，也没有付任意未知旗投影的额外正则性。

## 5. 这个实际模型还缺什么平方来源

若在已经构造的 $\mathcal K$ 上找到有界
$$
R^2=T_P,\qquad R\in\{T_P\}'',
\tag{16}
$$
则上一条外部转置定理可直接使用。本稿的 $G=X^\top X$ 由 (13) 属于 $\{T_P\}'$，所以 (16) 支付 $RG=GR$。原分子为
$$
Y=XRX^\top,\qquad
Y^2=CP^2,\qquad
\boxed{\|Y\|\le\|P\|\,\|R\|.}
\tag{17}
$$
原同分母最大稳定闭根与原首位有界零因子因而都由真实来源产生。

还可准确指出同一 $P$ 下，哪个原分子能在本模型里给有界 $R$。设已经有 $Y\in\mathscr A$、$Y^2=CP^2$。下列有界形式条件
$$
|[Yh,k]_H|
\le M\,\||P|^{1/2}h\|\,\||P|^{1/2}k\|
\qquad(h,k\in H)
\tag{18}
$$
充要于存在有界 $R$、$\|R\|\le M$，使 $Y=XRX^\top$。事实上
$\|X^\top h\|=\||P|^{1/2}h\|$，而 $X^\top H$ 稠密；
(18) 唯一延拓一个有界双线性型，再由共轭 $K$ 的 Hilbert 表示得到 $R$。反向直接由
$$
[Yh,k]_H=[R X^\top h,X^\top k]_{\mathcal K}
$$
给出。

在此情形原 $Y^\top=Y$ 给 $R^\top=R$。$CY=YC$ 给 $T_PR=RT_P$，$PY=YP$ 给 $GR=RG$。比较
$$
Y^2=XR^2GX^\top,\qquad CP^2=XT_PGX^\top,
$$
用 $X$ 单射及 $GX^\top$ 稠密像，得到 $R^2=T_P$。因此这里无需再假设 $R\in\{T_P\}''$；与实际 $G$ 交换已经由同一原 $P,Y$ 支付。

(18) 不由 $Y$ 有界自动成立。它将新的费用精确放在原 $|P|^{1/2}$ 两个来源，而不是任意闭包范围或另一个分母上。

还有一个必须保留的边界。$\rho_P(\mathscr A)$ 本身不含 $T_P$ 的有界平方根：若
$R=\rho_P(F)$ 且 $R^2=T_P$，单射性给 $F^2=C$，违反原有界整幂根分类。因此若 (16) 可构造，这个 $R$ 必须超出已实现的 $\rho_P(\mathscr A)$。本稿没有把后者的像宣称为强闭、等距或全部 $\{T_P\}'$。

## 6. 当前所得与下一实际输入

对于现成的共同全部幂准亲和 $P$，(1)–(14) 已经给真正的非局部 $X$、外部复对称 $T_P$ 及全部原函数费用，不再需要寻找一个抽象的准亲和交织。原问题被保留为同一个具体 $T_P$ 的 (16)，或同一个 $P$ 的二次分子及双来源费用 (18)。

本文没有证明 $T_P$ 具有这样的平方根。选择此前已排除的增生分母 $P_\theta$，也不因换成这个外部模型而重新开放旧平方分子；可以使用的是未排除的实际共同幂分母。原普通不变空间的最后存在性仍未支付。
