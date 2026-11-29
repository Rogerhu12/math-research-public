# R12 后续：偶分母的实际半值域模型无有界平方根

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：以下排除与费用断言均已证明。** 本文处理已经实际构造的规范极分解模型，给出一个不需要估计根级数的首位阻碍。结论不排除同一偶分母的一般有界平方分子；后者若存在，必不满足规范半值域的双线性费用界。原闭稳定平方根及普通 ISP 均未完成。

依赖[实际极分解半值域模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)、[模型的完整交换子](R12-appendix-polar-half-range-full-commutant-and-bounded-strong-transport.md)，以及 [R9](R9-radial-odometer-and-nilpotent-approximants.md) 的真实首位分解。本文不使用压缩后代替真算子的矩阵，也不把有界平方根排除提升为无界闭根排除。

## 1. 同一原分母与真实首位

固定原 Haar 尾
$$
C=A^{(m_0)},\qquad c=\alpha_{m_0}>0,\qquad B=A^{(m_0+1)}.
$$
使用 R9 的标准酉首位识别，有精确式
$$
C=\begin{pmatrix}0&B\\cI&0\end{pmatrix},
\qquad
U_0=\begin{pmatrix}I&0\\0&-I\end{pmatrix},
\qquad
\gamma(F)=U_0FU_0.
\tag{1}
$$
因此 $\gamma(C)=-C$。这里 $B$ 是原下一尾，不是边界加权移位；全部无限 carry 已在 $B$ 内。

设 $P\in\{C\}'$ 为准亲和，即单射、值域稠密，并假设
$$
\gamma(P)=P.
\tag{2}
$$
(2) 使 $P$ 首位块对角。再将 $CP=PC$ 的左下块相等，利用 $c\ne0$，得到两个对角块相等。因此存在真实有界 $D\in\{B\}'$，使
$$
P=\begin{pmatrix}D&0\\0&D\end{pmatrix}.
\tag{3}
$$
$P$ 准亲和恰使 $D$ 准亲和。没有假设 $D$ 可逆，也不要求 $P$ 有非零有限喷射。

沿已经构造的规范模型，令
$$
X_P=|P^*|^{1/2},\qquad CX_P=X_PT_P.
\tag{4}
$$
$X_P$ 为有界正准亲和，$T_P$ 是前稿实际构造的有界拟幂零算子。对原下一尾 $B$ 与分母 $D$，同样令
$$
X_D=|D^*|^{1/2},\qquad BX_D=X_DT_D.
\tag{5}
$$
由 (3)，
$$
X_P=\begin{pmatrix}X_D&0\\0&X_D\end{pmatrix}.
$$
将其代入 (1)、(4)，并用 $X_D$ 单射消去，严格得到
$$
\boxed{T_P=\begin{pmatrix}0&T_D\\cI&0\end{pmatrix}.}
\tag{6}
$$
这是一条真实有界算子等式；特别是左下块仍是 $cI$，不产生未知值域或图范数的除法。

前稿对任意原准亲和分母都已证明
$$
\{T_D\}'\ \text{交换},\qquad \sigma(T_D)=\{0\}.
\tag{7}
$$
(7) 不需要额外的分母强单位假设；强单位仅用于该前稿后面的强闭包结论。

## 2. 原首位迫使平方根矛盾

**定理 2.1。** 对每个满足 (2) 的实际准亲和 $P$，规范模型 $T_P$ 没有有界平方根。

证明：设有界 $R$ 满足 $R^2=T_P$。它自动与 $T_P$ 交换。写其真实四块为
$$
R=\begin{pmatrix}a&q\\r&s\end{pmatrix}.
$$
由 $RT_P=T_PR$ 与 (6)，逐块得到
$$
s=a,\qquad q=c^{-1}T_Dr,\qquad
aT_D=T_Da,\qquad rT_D=T_Dr.
$$
令 $d=c^{-1}r$，于是
$$
R=\begin{pmatrix}a&T_Dd\\cd&a\end{pmatrix},
\qquad a,d\in\{T_D\}'.
\tag{8}
$$
(7) 给 $ad=da$，并且二者都与 $T_D$ 交换。将 (8) 真正平方，再与 (6) 比较左下块和对角块，得到
$$
2ad=I,\qquad a^2+cT_Dd^2=0.
\tag{9}
$$
第一式及 $ad=da$ 使 $a,d$ 都有界可逆，且 $d=\tfrac12a^{-1}$。第二式乘以 $a^2$ 后为
$$
a^4=-\frac c4T_D.
\tag{10}
$$
左边可逆，右边因 (7) 不可逆，矛盾。证毕。

因此 $T_P$ 及其任意有界相似像也没有有界偶次整数根：若 $R^{2k}=T_P$，则 $R^k$ 就是被定理排除的有界平方根。本结论没有扩展到奇次根、有限矩阵放大或无界闭根。

## 3. 同一偶分母的半值域费用必失败

原共轭仍为
$$
Jf(y)=\overline{f(-1-y)},\qquad [h,k]=\langle h,Jk\rangle.
$$
令 $P=U|P|$ 为真实极分解，外部共轭 $K=UJ$。前稿实际构造的矩形转置满足
$$
X_P^\top=KX_P^*J=U|P|^{1/2},\qquad
X_PX_P^\top=P,\qquad
\|X_P^\top h\|=\||P|^{1/2}h\|.
\tag{11}
$$

**推论 3.1。** 若偶准亲和 $P$ 及某个 $Y\in\{C\}'$ 满足
$$
Y^2=CP^2,
\tag{12}
$$
则不存在有限常数 $M$ 使
$$
|[Yh,k]|
\le M\,\||P|^{1/2}h\|\,\||P|^{1/2}k\|
\qquad(h,k\in H).
\tag{13}
$$

证明：假设 (13)。在稠密的 $X_P^\top H$ 上，以 (11) 将左边运输为有界双线性形式，得到唯一有界 $R$，使
$$
Y=X_PRX_P^\top,\qquad \|R\|\le M.
\tag{14}
$$
这是前稿的实际双形式因子分解；(13) 正是其所需的原范数，而不只是 $Y$ 有界。

用 $CY=YC$、$CX_P=X_PT_P$、$T_PX_P^\top=X_P^\top C$，再消去单射 $X_P$ 和稠密像 $X_P^\top H$，得到 $RT_P=T_PR$。令
$$
G=X_P^\top X_P.
$$
已付 $G\in\{T_P\}'$；完整交换子交换性给 $RG=GR$。(12)、(14) 因此化成
$$
X_P(R^2-T_P)G X_P^\top=0.
$$
$X_P$ 单射，$X_P^\top H$ 及 $G H$ 稠密，所以 $R^2=T_P$，违反定理 2.1。证毕。

换言之，若 (12) 的真实有界分子存在，其相对于 (11) 的规范费用上确界必为无穷。这不声称 (12) 本身不存在。

## 4. 乘有界单位的同分子运输

这里可以支付一个完整的分母乘法范围，而无需猜测非正常算子的 Heinz 估计。

**命题 4.1。** 设 $P$ 为任意原准亲和，$Q\in\{C\}'$ 为有界可逆算子。则存在唯一有界可逆 $A:\mathcal K_{PQ}\to\mathcal K_P$，满足
$$
X_{PQ}=X_P A,\qquad
T_{PQ}=A^{-1}T_PA,
\qquad
\|A\|\|A^{-1}\|\le
\sqrt{\|Q\|\|Q^{-1}\|}.
\tag{15}
$$
若 $R\in\{T_P\}'$，则同一个原分子满足
$$
\boxed{\Xi_{PQ}(A^{-1}RA)=\Xi_P(R)Q.}
\tag{16}
$$
因而有界根的存在性在乘 $Q$ 前后等价；(16) 给的费用也确为同一乘后分子。

证明：由
$$
\|Q^{-1}\|^{-2}PP^*
\le PQQ^*P^*
\le \|Q\|^2PP^*,
$$
正平方根单调性给
$$
\|Q^{-1}\|^{-1}|P^*|
\le |(PQ)^*|
\le \|Q\||P^*|.
\tag{17}
$$
对两个实际正平方根 $X_P=|P^*|^{1/2}$、$X_{PQ}=|(PQ)^*|^{1/2}$，(17) 的 Douglas 因子关系给
$$
X_{PQ}=X_PA,\quad \|A\|\le\sqrt{\|Q\|},
\qquad
X_P=X_{PQ}D,\quad \|D\|\le\sqrt{\|Q^{-1}\|}.
$$
单射性依次给 $AD=DA=I$，所以 $D=A^{-1}$。由 $CX_P=X_PT_P$ 及同式用于 $PQ$，再消去 $X_P$，得到 (15)。

矩形转置分别使用已经付费的两个外部共轭。因 $X_{PQ}=X_PA$，
$$
PQ=X_PA A^\top X_P^\top.
$$
另一方面，前稿同分母恒等式给
$$
PQ=X_P\rho_P(Q)X_P^\top.
$$
由单射与稠密像消去，得到 $AA^\top=\rho_P(Q)$。$R$ 与 $\rho_P(Q)$ 同属交换的完整 $\{T_P\}'$，因此
$$
\begin{aligned}
\Xi_{PQ}(A^{-1}RA)
&=X_P R A A^\top X_P^\top\\
&=X_P R\rho_P(Q)X_P^\top
=\Xi_P(R)Q.
\end{aligned}
$$
其有界外部费用不超过 $\|A^{-1}\|\|A\|\|R\|$，即 (15) 所列值。证毕。

**推论 4.2。** 若原准亲和 $P$ 能实际写成
$$
P=E Q,\qquad
\gamma(E)=E,\quad E\text{ 准亲和},\quad
Q,Q^{-1}\in\{C\}',
\tag{18}
$$
则 $T_P$ 没有有界平方根，亦没有有界偶次根。若同一 $Y$ 满足 $Y^2=CP^2$，其相对于 $|P|^{1/2}$ 的费用 (13) 也必为无穷。

这是 (15) 与定理 2.1 的直接应用。(18) 要求已经存在的有界单位分解；本稿不声称任意平坦分母都有这种分解。

## 5. 一般准亲和乘数仍未获得的费用


对任意原准亲和 $P$，$\gamma(P)$ 也是原准亲和，并属于交换的 $\{C\}'$。故
$$
P_{\mathrm e}=P\gamma(P)
$$
确为偶准亲和。若已有 $Y^2=CP^2$，则
$$
Y_{\mathrm e}=Y\gamma(P),\qquad
Y_{\mathrm e}^2=C P_{\mathrm e}^2.
\tag{19}
$$
这些只是合法有界乘法与交换性，全部已付。

但是把某个规范模型的有界根经 (19) 运输到 $T_{P_{\mathrm e}}$，还必须对同一 $Y_{\mathrm e}$ 支付 (13) 中的 **新度量** $|P_{\mathrm e}|^{1/2}$。原 $|P|^{1/2}$ 的费用不会仅由 $P\gamma(P)=\gamma(P)P$ 自动变成这个新费用。推论 3.1 明确指出：若实际平方分子存在，这项新费用必失败。

因此本稿完整关闭偶分母及其有界单位乘数的规范有界根入口，并明确留下非偶分母的真实半值域费用以及一般同分母平方分子。它不把分母乘法的代数等式当作未证明的 Heinz、Douglas 或图核心估计。
