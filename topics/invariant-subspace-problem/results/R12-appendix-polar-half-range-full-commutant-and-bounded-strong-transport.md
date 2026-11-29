# R12 后续：实际半值域模型的完整交换子与有界强拓扑运输

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：本文全部断言均已证明。** 接[实际极分解模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)。新增的是完整外部交换子，而不只已构造的原交换子表示像：外部全部交换子仍对同一共轭对称、彼此交换；已有真实分母强单位还支付其强闭包来源。本文没有构造原算子或该模型的平方根。

## 1. 固定的实际对象

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=\{C\}'$。原共轭记为 $J$；原 $J$ 对称性、完整交换子交换性及有界强多项式逼近引用 [R24](R24-complex-symmetric-moments-and-escape.md)、[R88](R88-riesz-basis-bounded-multipliers-strong-closure.md)。

选已经存在的准亲和 $P\in\mathscr A$。沿用上一稿的实际极分解
$$
P=U|P|,\qquad B=|P^*|,\qquad K=UJ,\qquad X=B^{1/2}.
$$
矩形转置使用原共轭 $J$ 与外部共轭 $K$：
$$
X^\top=KX^*J=B^{1/2}U,\qquad XX^\top=P.
\tag{1}
$$
$X$ 和 $X^\top$ 都单射且稠密像。已经构造完全收缩单射同态
$$
\rho:\mathscr A\longrightarrow\mathcal B(\mathcal K),\qquad
FX=X\rho(F),
$$
及
$$
T=\rho(C),\qquad
CX=XT,\qquad TX^\top=X^\top C.
\tag{2}
$$
$\mathcal K$ 与 $H$ 有相同的底层 Hilbert 范数，共轭为 $K$。所有 $\rho(F)$ 均为 $K$ 对称。以下 $\mathscr D=\{T\}'$，并令
$$
G=X^\top X=\rho(P).
\tag{3}
$$
(3) 由 $PX=XX^\top X$ 及 $X$ 单射得到。

## 2. 全部外部交换子都对称

**定理 2.1。** 任意 $R\in\mathscr D$ 都满足
$$
R^\top=KR^*K=R.
\tag{4}
$$
因此
$$
\boxed{\mathscr D\text{ 交换},\qquad \{T\}'=\{T\}''.}
\tag{5}
$$

证明：定义真正的有界原算子
$$
\Xi(R)=XRX^\top.
\tag{6}
$$
由 (2) 和 $RT=TR$，
$$
C\Xi(R)=XTRX^\top=XRTX^\top=\Xi(R)C.
$$
所以 $\Xi(R)\in\mathscr A$，从而原 R24/R88 给 $\Xi(R)^\top=\Xi(R)$。转置 (6) 得
$$
XR^\top X^\top=XRX^\top.
$$
先消去单射 $X$，再用 $X^\top H$ 稠密，得到 (4)。

若 $R,S\in\mathscr D$，则 $RS\in\mathscr D$。分别对 $R,S,RS$ 用 (4)，有
$$
RS=(RS)^\top=S^\top R^\top=SR.
$$
故 $\mathscr D$ 交换。交换性给 $\mathscr D\subset\mathscr D'$；而 $T\in\mathscr D$ 给 $\mathscr D'\subset\{T\}'=\mathscr D$，得到 (5)。证毕。

特别地，任何有界 $R$ 若 $R^2=T$，自动与 $T$ 交换，因而自动满足 (4)、(5) 并与实际 $G$ 交换。上一外部来源定理中的 $R\in\{T\}''$ 在这个已经构造的模型里不再是额外假设。实际有界平方根的存在仍未支付。

## 3. 同一分母的完整交换子来源

$\Xi$ 是线性单射，且
$$
\|\Xi(R)\|\le\|P\|\,\|R\|.
\tag{7}
$$
单射性仍只用 $X$ 单射和 $X^\top$ 稠密像。对所有 $R,S\in\mathscr D$、$F\in\mathscr A$，有
$$
\boxed{
\rho(\Xi(R))=RG,\qquad
\Xi(\rho(F))=PF,\qquad
\Xi(R)\Xi(S)=P\Xi(RS).
}
\tag{8}
$$
第一式由
$\Xi(R)X=XRG$ 及 (2) 中因子的唯一性给出；第二式用 $X\rho(F)=FX$；第三式为
$$
XRX^\top XSX^\top
=XRGSX^\top
=XGRSX^\top
=P XRSX^\top.
$$
这里 $G,R,S\in\mathscr D$ 的交换性已经由定理 2.1 支付。

因此 $\Xi(\mathscr D)$ 是原 $\mathscr A$ 的一个实际线性理想，包含 $P\mathscr A$。例如
$$
F\Xi(R)=\Xi(\rho(F)R)\qquad(F\in\mathscr A).
\tag{9}
$$
但不声称 $\Xi(\mathscr D)=P\mathscr A$；这个等号正会删掉可能的新来源。

还有准确的零因子等价：
$$
\boxed{\mathscr A\text{ 无非零零因子}
\iff\mathscr D\text{ 无非零零因子}.}
\tag{10}
$$
从左到右：若 $R,S$ 非零且 $RS=0$，则 (7) 的单射性及 (8) 给两个非零原零因子 $\Xi(R),\Xi(S)$。从右到左直接使用单射同态 $\rho$。

这不是把全交换子无零因子假定为已知；(10) 保留原问题的真实范围。

### 3.1 完整的双来源费用

令 $[h,k]_H=\langle h,Jk\rangle$。原 $Y\in\mathscr A$ 属于 $\Xi(\mathscr D)$，当且仅当存在有限常数 $M$ 使
$$
|[Yh,k]_H|
\le M\,\||P|^{1/2}h\|\,
          \||P|^{1/2}k\|
\qquad(h,k\in H).
\tag{11}
$$
最小的 $M$ 正是唯一 $R$ 的范数。

充分性：$\|X^\top h\|=\||P|^{1/2}h\|$；(11) 在稠密的 $X^\top H$ 上定义有界双线性型。由 $K$ 的 Hilbert 表示，它唯一产生有界 $R$ 使 $Y=XRX^\top$。由 $CY=YC$ 和 (2)，
$$
X(TR-RT)X^\top=0,
$$
故 $R\in\mathscr D$。必要性由
$$
[Yh,k]_H=[RX^\top h,X^\top k]_{\mathcal K}
$$
直接得出。这一步对全部 $Y\in\mathscr A$ 成立，不预设 $Y$ 满足二次式。

若有 $Y^2=CP^2$ 且 (11) 成立，则 (8) 及单射稠密消去给 $R^2=T$。反向任何有界 $R^2=T$ 产生同一个 $P$ 的这样的 $Y$。故同 $P$ 的加权二次分子条件与这个实际模型的有界根完全等价。

## 4. 一致有界强收敛确实能够运输

上一稿给出了正常性；这里支付更强、且明确有一致范数界的强拓扑结论。

**引理 4.1。** 若 $F_\lambda,F\in\mathscr A$，
$$
\sup_\lambda\|F_\lambda\|<\infty,\qquad
F_\lambda\longrightarrow F\quad\mathrm{SOT},
$$
则
$$
\boxed{\rho(F_\lambda)\longrightarrow\rho(F)
\quad\mathrm{strong*}.}
\tag{12}
$$
原 $F_\lambda$ 的收敛本身也为强*。

证明：原全部成员为 $J$ 对称，所以
$F_\lambda^*=JF_\lambda J\to JFJ=F^*$ 强。
转置 (2) 中的有界交织，准确得到
$$
\rho(F_\lambda)^*X=XF_\lambda^*,
\tag{13}
$$
这里使用 $X=X^*$。因此伴随列在稠密的 $\operatorname{Ran}X$ 上强收敛。完全收缩性给一致算子范数界，故延拓到全部 $\mathcal K$，得到 $\rho(F_\lambda)^*\to\rho(F)^*$ 强。再用所有像为 $K$ 对称，得到正向强收敛。证毕。

证明没有把弱收敛与强收敛混用，也没有把单射稠密像当成有界逆。

## 5. 真实强单位给完整外部强闭包

本节对所选 $P$ 增加一个已有具体实例满足的来源条件：
存在 $W_n\in\mathscr A$，使
$$
PW_n=W_nP\longrightarrow I\quad\mathrm{strong*},
\qquad \|PW_n\|\le1.
\tag{14}
$$
例如可固定选[共同全部幂准亲和逼近稿](R12-appendix-accretive-sources-norm-approximated-by-common-power-quasiaffinities.md)的任意 $R_n$ 作为 $P$；其第 4 节 (19)–(20) 逐项给出这样的真实 $W_n$。这里的 $W_n$ 各自有界，不假设其范数一致有界。

对有界乘积 $PW_n$ 应用引理 4.1：
$$
E_n:=G\rho(W_n)=\rho(PW_n)
\longrightarrow I\quad\mathrm{strong*},
\qquad \|E_n\|\le1.
\tag{15}
$$
这一步只运输 (14) 的有界乘积，未直接运输可能无界的 $W_n$ 列。

对任意 $R\in\mathscr D$，令 $Y=\Xi(R)\in\mathscr A$。由 (8)，
$$
RE_n=RG\rho(W_n)=\rho(YW_n)\in\rho(\mathscr A).
\tag{16}
$$
因为 $\mathscr D$ 交换，$RE_n\to R$ 为强*收敛，并且
$$
\|RE_n\|\le\|R\|.
\tag{17}
$$
因此每个外部交换子都有同一分母强单位产生的、源模型范数一致受控的原表示逼近。

又由 R88，每个 $F\in\mathscr A$ 都有原范数一致有界的多项式序列 $p_j(C)\to F$ 强。引理 4.1 给
$p_j(T)\to\rho(F)$ 强*。令 $\mathcal S$ 为 $T$ 的多项式强闭包，则 $\rho(\mathscr A)\subset\mathcal S$；再用 (16) 得 $\mathscr D\subset\mathcal S$。反向包含由交换子的强闭性直接得到。弱闭包同理。故
$$
\boxed{
\{T\}'=\{T\}''
=\overline{\mathbb C[I,T]}^{\,\mathrm{SOT}}
=\overline{\mathbb C[I,T]}^{\,\mathrm{WOT}}.
}
\tag{18}
$$

必须区分两种费用：(17) 给的是 $\rho(\mathscr A)$ 中的一致有界逼近；对每个固定 $n$，R88 给其多项式逼近，但这个后续多项式列的上界可以依赖 $n$。本文不把两层极限擅合成一个范数一致有界的多项式列，也不宣称 $\rho(\mathscr A)$ 本身强闭。

## 6. 对实际根来源的影响

现在可直接把任务放在已经构造的 $T$ 上：

* 只须构造一个有界 $R$、$R^2=T$；对称性、与 $G$ 的交换以及原二次分子的来源都由 §2–3 自动支付。
* 任何这样的 $R$ 必须在 $\rho(\mathscr A)$ 之外，否则单射同态会给原 $C$ 的有界平方根。
* 在满足 (14) 的实际分母上，若 $R$ 存在，(16) 规定了它的原表示来源 $YW_n$；其原 $H$ 范数没有由 (17) 得到统一控制。

本文没有证明这种 $R$ 存在，也没有从强闭包、零因子等价或有界双来源形式中推出原普通 ISP 已完成。
