# R12 后续：原 dyadic 行内乘分母半值域费用的真实尖锐例

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。

**状态：本文全部断言为完整纯证明。** 在同一个原 Haar 算子的交换代数里，构造实际有界单位 $P_j,Q_j$ 与同一原分子 $Y_j$。乘 $Q_j$ 前的规范半值域费用一致有界，乘后费用趋于无穷；其阶与单位运输中的条件数平方根相同。每项还保有真实准亲和拟幂零的平方目标，但该目标是随 $j$ 变化的原偶次幂，不是固定原算子 $C$。本文不排除原共同平坦分母的存在。

使用[实际规范半值域模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)的真实范数与矩形转置。原 dyadic 身份来自 [R9](R9-radial-odometer-and-nilpotent-approximants.md)、[R13](R13-all-normalized-powers-and-binary-cluster-set.md)。

## 1. 同分子的实际费用

固定原 Haar 尾 $C=A^{(m_0)}$，$\mathscr A=\{C\}'$。原共轭为 $J$，记 $[h,k]=\langle h,Jk\rangle$。对准亲和 $P\in\mathscr A$ 及 $Y\in\mathscr A$，定义
$$
\mathfrak c(P,Y)=
\sup_{h,k\ne0}
\frac{|[Yh,k]|}
{\||P|^{1/2}h\|\,\||P|^{1/2}k\|}
\in[0,\infty].
\tag{1}
$$
分母严格正，故此定义没有核的歧义。若 $P$ 是有界单位，令
$$
X_P=|P^*|^{1/2},\qquad F=P^{-1}Y.
$$
前稿的真实表示与因子分解给
$$
\rho_P(F)=X_P^{-1}FX_P,\qquad
Y=X_P\rho_P(F)X_P^\top,
\qquad
\boxed{\mathfrak c(P,Y)=\|\rho_P(F)\|.}
\tag{2}
$$
等号使用 $\|X_P^\top h\|=\||P|^{1/2}h\|$ 和 $X_P^\top$ 的满射性；这里的 $X_P^\top$ 是不同已付共轭之间的转置，不是普通伴随。

## 2. 全部 carry 都保留的输入

令
$$
d_j=\|C^{2^j}\|,\qquad N_j=C^{2^j}/d_j,
\qquad
\eta_j=\frac{\alpha_{m_0+j+1}}{\alpha_{m_0+j}}
=\frac{d_{j+1}}{d_j^2}.
$$
在第 $j$ 位的原标准酉分解中，
$$
E_j=I_{<j}\otimes
\begin{pmatrix}0&0\\1&0\end{pmatrix}\otimes I,
$$
并有真实身份
$$
N_j=E_j+\eta_j E_j^*N_{j+1},\qquad
N_j^2=\eta_jN_{j+1},\qquad
\|N_j\|=1,\quad\|N_j-E_j\|=\eta_j.
\tag{3}
$$
$N_{j+1}$ 在第 $j$ 位为恒等，因此与该位矩阵交换；将第一式平方即可再次直接核得第二式。每个 $N_j$ 都是原 $C$ 的非零标量幂，所以单射、稠密像、拟幂零。

原权还给
$$
0<\eta_j\le \exp(-770\,16^{m_0+j}).
\tag{4}
$$
置
$$
\delta_j=\eta_j^{1/16}.
\tag{5}
$$
于是对所有 $j\ge0$ 都有 $0<\delta_j<1/16$，且 $\delta_j\to0$。以下固定 $j$，简记 $N=N_j$、$\delta=\delta_j$，所以 $\eta_j=\delta^{16}$。

取实际原算子
$$
P_j=\delta I+N,\qquad Q_j=\delta I-N,\qquad
F_j=N/\delta,\qquad
Y_j=P_jF_j=N+\delta^{15}N_{j+1}.
\tag{6}
$$
它们均属于同一 $\mathscr A$。$P_j,Q_j$ 因 $N$ 拟幂零而是有界单位。由 (3)，
$$
\|P_j\|,\|Q_j\|,\|Y_j\|\le2,\qquad
P_jQ_j=\delta^2(I-\delta^{14}N_{j+1}).
\tag{7}
$$
没有删去 (6)、(7) 中的真实高位 carry。

## 3. 乘前费用的完整有界估计

**命题 3.1。** 对每个 $j\ge0$，
$$
\mathfrak c(P_j,Y_j)\le3.
\tag{8}
$$

证明：仅为估计引入第 $j$ 位的辅助有限块
$$
P_0=\delta I+E_j,\quad F_0=E_j/\delta,\quad
B_0=|P_0^*|,\quad X_0=B_0^{1/2}.
$$
$P_0$ 不被称作原交换子；它只是同一 Hilbert 空间上的显式比较矩阵。按 (3) 的标准基顺序，
$$
B_0=\frac1{\sqrt{1+4\delta^2}}
\begin{pmatrix}
2\delta^2&\delta\\
\delta&1+2\delta^2
\end{pmatrix},
\qquad \det B_0=\delta^2.
\tag{9}
$$
在其余张量因子上均为恒等。因 $F_0$ 为秩一矩阵，
$$
\begin{aligned}
\|X_0^{-1}F_0X_0\|^2
&=\delta^{-2}
\langle B_0^{-1}e_1,e_1\rangle
\langle B_0e_0,e_0\rangle\\
&=\frac4{1+4\delta^2}.
\end{aligned}
\tag{10}
$$
所以辅助费用不超过 $2$。

现在回到完整原算子，写
$$
P=P_j,\quad F=F_j,\quad B=|P^*|,\quad X=B^{1/2}.
$$
有 $\|P-P_0\|=\delta^{16}$，且 $\|P\|,\|P_0\|\le2$，从而
$$
\|PP^*-P_0P_0^*\|\le4\delta^{16}.
$$
对正算子使用平方根的范数 Hölder 界，依次得到
$$
\|B-B_0\|\le2\delta^8,\qquad
\|X-X_0\|\le\sqrt2\,\delta^4.
\tag{11}
$$
所用界 $\|A^{1/2}-D^{1/2}\|\le\|A-D\|^{1/2}$ 可由
$A\le D+\varepsilon I$、反向同式及正平方根单调性直接推出，因此没有交换性假设。

$P_0$ 的最小奇异值为 $\delta^2/\|P_0\|$，故
$$
B_0\ge\frac{\delta^2}{2}I,\qquad
B\ge\left(\frac{\delta^2}{2}-2\delta^8\right)I
\ge\frac{\delta^2}{4}I.
$$
因此
$$
\|X\|,\|X_0\|\le\sqrt2,\qquad
\|X^{-1}\|\le2/\delta,\qquad
\|X_0^{-1}\|\le\sqrt2/\delta,
$$
以及
$$
\|X^{-1}-X_0^{-1}\|
\le\|X^{-1}\|\|X-X_0\|\|X_0^{-1}\|
\le4\delta^2.
\tag{12}
$$
最后 $\|F\|=\delta^{-1}$、$\|F-F_0\|=\delta^{15}$。保留全部三项的乘积差，
$$
\begin{aligned}
\|X^{-1}FX-X_0^{-1}F_0X_0\|
&\le
\|X^{-1}-X_0^{-1}\|\|F\|\|X\|\\
&\quad+\|X_0^{-1}\|\|F-F_0\|\|X\|\\
&\quad+\|X_0^{-1}\|\|F_0\|\|X-X_0\|\\
&\le4\sqrt2\,\delta+2\delta^{14}+2\delta^2<1.
\end{aligned}
\tag{13}
$$
(2)、(10)、(13) 合起来正是 (8)。证毕。

## 4. 乘后的同一个分子费用发散

令
$$
P'_j=P_jQ_j,\qquad Y'_j=Y_jQ_j.
$$
所有因子都在同一个原交换代数内，且
$$
(P'_j)^{-1}Y'_j=F_j.
\tag{14}
$$
由 (7)，$P'_j$ 的最大和最小奇异值分别受
$\delta^2(1+\delta^{14})$、$\delta^2(1-\delta^{14})$ 控制。因此其实际 $X'=|P_j'^*|^{1/2}$ 满足
$$
\|X'\|\|(X')^{-1}\|
\le
\sqrt{\frac{1+\delta^{14}}{1-\delta^{14}}}<2.
$$
(2)、(14) 给
$$
\boxed{
\mathfrak c(P_jQ_j,Y_jQ_j)
=\|(X')^{-1}F_jX'\|
\ge\frac{\|F_j\|}{\|X'\|\|(X')^{-1}\|}
\ge\frac1{2\delta_j}\longrightarrow\infty.
}
\tag{15}
$$
这比较的是 (6) 中同一 $Y_j$ 乘前、乘后的真费用。没有更换为另一个满足相同平方式的分子。

## 5. 条件数阶以及真实平方目标

由 (3)、(7)，
$$
Q_j^{-1}=(\delta I+N)(\delta^2I-N^2)^{-1},
$$
于是
$$
\operatorname{cond}(Q_j)=\|Q_j\|\|Q_j^{-1}\|
\le\frac{(1+\delta)^2}{\delta^2(1-\delta^{14})}
\le\frac4{\delta^2}.
\tag{16}
$$
而单位分母运输本身给
$$
\mathfrak c(PQ,YQ)
\le\sqrt{\operatorname{cond}(Q)}\,\mathfrak c(P,Y).
\tag{17}
$$
在本例中，也可直接由
$$
\|Q^{-1}\|^{-1}|P^*|\le|(PQ)^*|\le\|Q\||P^*|
$$
得到两个 $X$ 的有界可逆因子及 (17)，无需一般准亲和乘数的逆像结论。结合 (8)、(15)、(16)，有
$$
\frac{\mathfrak c(P_jQ_j,Y_jQ_j)}
{\mathfrak c(P_j,Y_j)}
\ge\frac1{6\delta_j}
\ge\frac1{12}\sqrt{\operatorname{cond}(Q_j)}.
\tag{18}
$$
故 (17) 的条件数平方根阶在实际原代数中不能由仅依赖
$\|P_j\|,\|Q_j\|,\|Y_j\|$ 及乘前费用的统一常数替代。

本例还保留完全合法的平方来源。定义
$$
C_j=F_j^2=\delta_j^{14}N_{j+1}.
\tag{19}
$$
$C_j$ 为真实原 $C^{2^{j+1}}$ 的正标量倍数，因而单射、稠密像、拟幂零，并有 $\|C_j\|=\delta_j^{14}\le1$。由原交换性，
$$
Y_j^2=C_jP_j^2,\qquad
(Y_jQ_j)^2=C_j(P_jQ_j)^2.
\tag{20}
$$
相应规范外部根 $\rho_{P_j}(F_j)$ 在 (8) 中一致有界，乘后同一根源的规范实现却有 (15) 的发散费用。

(19) 的目标随 $j$ 变化且范数趋零；它不是固定的原 $C$。所以 (20) 不反驳偶分母原目标模型的无根定理，也不构造固定 $C$ 的平方分子。它精确说明，实际原交换、真正准亲和平方目标和逐项单位乘法仍不支付一个可以无代价传到非可逆极限分母的统一半值域估计。
