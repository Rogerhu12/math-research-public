# R1254：实际 SS 主部在整条指定新块上的可逆运输与准确行列式

日期：2026-11-28。**已证明。** 取 [R1253](R1253-original-CM-Serre-pairing-and-low-SS-principal-parts.md) 的 $p=6N+5\equiv11\bmod12$、$m=3N+2$、$\ell=2N+1$，以及实际 $\alpha_S,\beta_T,E_{S,s},\omega_S,v_T$。本篇在指定的 $P(B)$ 槽工作，它是 $N+1$ 维，不是整个 $2N+1$ 维 new 部分。以下 $Q$ 为 [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md) 同一首一的 $N$ 次多项式，$Q_0=Q(0)$、$Q(1)=-Q_0$、$B=b^3$、$r=1-B$、$A=bQ(B)$。

## 1. 由真实 SS 主部得到一阶多项式运输

对 $S\in k[B]_{\le N}$ 令 $R=R_S\in k[B]_{<N}$ 是唯一满足 $3BrQ'R\equiv S\bmod Q$ 的多项式，此处 $Q'$ 是 $B$ 导数。因 $Q$ 单根并避开 $0,1$，模 $Q$ 所除的元素是单位。置
$$
U=\frac{S-3BrQ'R}{Q},\qquad
J_S=U+(6B-2)R-3BrR',\qquad
\mathcal L h=(6B-2)h-3Brh'.
$$
于是 $\deg J_S\le N$，且有完整多项式身份
$$
\boxed{\quad QJ_S-S=\mathcal L(QR_S).\quad}
\tag{1254.1}
$$
它在每个真实节点处给
$$
J_S(s^3)=2A'_s E_{S,s}.
\tag{1254.2}
$$
这里 $A'_s$ 为 $b$ 导数。为核对 (1254.2) 的尺度，取 R1253 的 $P_S=bR(B)$，设 $K=(bS-r A'P_S)/A$；这是多项式，因为分子在 $A$ 的全部单根均为零。在 $b=s$ 微分分子，利用 $rA''_s=4s^2A'_s$、$bS=r A'_sP_S(s)$。R1253.4 的 $2A'_s E_{S,s}$ 因而准确等于 $K(s)+4s^2P_S(s)-r_sP'_S(s)$。代入 $P_S=bR$、$A'=Q+3BQ'$，后者的多项式正是上面的 $J_S$。证明未除 $s$ 或 $Q(s^3)$，所以包含 $s=0$。

$\mathcal L(B^d)=-(3d+2)B^d+3(d+2)B^{d+1}$。若 $J_S=0$ 且 $R_S\ne0$，(1254.1) 使 $S=-\mathcal L(QR_S)$ 的次数为 $N+\deg R_S+1>N$，因为其名义最高系数含 $3(N+\deg R_S+2)$，这是小于等于 $6N+3<p$ 的正整数。若 $R_S=0$，亦由 (1254.1) 得 $S=0$。于是 $S\mapsto J_S$ 是 $k[B]_{\le N}$ 的线性同构。给定 $J$，从 $QJ$ 的 $2N,\ldots,N+1$ 次依次读出唯一 $R$，使 $S=QJ-\mathcal L(QR)$ 的次数至多 $N$；上述最高次因子就是每步单位主元。在模 $Q$ 读取后自动恢复 $3BrQ'R\equiv S$，故这确为逆映射。

## 2. 原余核与实际 Gram 的字典

记 $c(H)=[B^\ell]r^{\ell+1}H$、$\mathfrak c(J)=c(QJ)$。对 $0\le i\le2N-1$，
$$
c(B^i)=(-1)^{\ell-i}\binom{\ell+1}{i+1},\qquad
\frac{c(B^{i+1})}{c(B^i)}=\frac{i+2/3}{i+2}.
$$
由 $\ell=-2/3$ 与 $\mathcal L(B^i)$ 的两项可知 $c(\mathcal L B^i)=0$。$\deg QR_S\le2N-1$，故
$$
\boxed{\mathfrak c(J_S)=c(S).}
\tag{1254.3}
$$
这正是对原 R1205 含 $Q$ 余核和 R1253 不含 $Q$ 的二类输入系数的确切运输。

在 $T\in k[B]_{\le N}$ 的同一槽上，R1253.4、(1254.2) 给
$$
P(S,T)=\frac m2\sum_{A(s)=0}\frac{J_S(s^3)T(s^3)}{r_s(A'_s)^2}.
\tag{1254.4}
$$
$\mu_3$ 轨道在 $B=0$ 大小一，其余原 $\lambda$ 根 $Q(\lambda)=0$ 的每个轨道大小三。所有 $r_s,A'_s,3$ 都非零。两个多项式在 $0$ 与这 $N$ 个 $\lambda$ 上的评价均为同构；下节还给其准确行列式。因此 (1254.4) 是该整个指定块上的完美双线性配对。

更具体地，R1253 的 actual special Lie 向量是
$$
\omega_S=-\sum_{A(s)=0}\frac{J_S(s^3)}{3\gamma^2\mathfrak B_s^2 A'_s}\,e_s.
$$
给定原 $T\in\mathbf F_p[B]_{\le N}$，唯一 $J^{\rm can}_T\in k[B]_{\le N}$ 在相同的 $N+1$ 个节点满足
$$
J^{\rm can}_T(s^3)=3m\gamma^2\mathfrak B_s^2 A'_s
\frac{T((s^p)^3)}{r_{s^p}A'_{s^p}}.
\tag{1254.5}
$$
这里把 $T$ 明写作 $B$ 的多项式。节点分支常数 $\gamma^2$ 若只在所取常数域 $k$，则系数相应在 $k$；去掉该全局常数后的插值在 $\mathbf F_p$。确实 R1229.23–24 给 $\mathfrak B_s^2=4r_s^{2N+4}(A'_s)^2$，故右端在同一 $\mu_3$ 轨道不变，且去掉 $\gamma^2$ 后与 Frobenius 相容；所有分母均为单位。令 $S_T$ 为 (1254.1) 明确逆算法在 $J^{\rm can}_T$ 的值，则原 R1223.18、R1253.6 直接给
$$
\boxed{\omega_{S_T}=v_T,\qquad
\mathscr B_{\mathcal H}(v_T,v_{T_A})
=-m [B^\ell]H_A\,\mathfrak c(J^{\rm can}_T).}
\tag{1254.6}
$$
因此每个指定原向量有唯一的上述二类来源。对 $T=T_A,T_\star$，(1254.6) 保留了 $s^p$、$A'_{s^p}$ 和 canonical $\mathfrak B_s^2$。R1253 的 $c(T_A),c(T_\star)$ 单位不能直接代成 $c(S_{T_A}),c(S_{T_\star})$。

(1254.5) 还能在保留原 Frobenius 的前提下去掉全部节点分母。R1229.21 的 $F_T=r^{2N+3}(AT'-TA')$ 是 $B$ 的多项式，且在节点 $F_T(s^p)=-r_{s^p}^{2N+3}A'_{s^p}T((s^p)^3)$。原相位 $\mathfrak B_s^2=\mathfrak B_{s^p}^2=4r_{s^p}^{2N+4}(A'_{s^p})^2$（R1223.15、R1229.23），故 (1254.5) 准确化成 $J^{\rm can}_T(s^3)=-12m\gamma^2 A'_s F_T(s^p)$。设 $\Phi_T(B)$ 表示同一个 $F_T(b)$ 按 $B=b^3$ 书写，$X(B)=BQ(B)$。原 $T$ 为 $\mathbf F_p$ 系数时，
$$
\boxed{\displaystyle J^{\rm can}_T=-12m\gamma^2\operatorname{rem}_{X}
\big[(Q+3BQ')\Phi_T(B)^p\big].}
\tag{1254.9}
$$
其中 $\operatorname{rem}_X$ 是次数至多 $N$ 的欧几里得余数。在 $Q(\lambda)=0$ 的非零节点有 $(Q+3BQ')(\lambda)=3X'(\lambda)$；在 $\lambda=0$ 则为 $X'(0)=Q_0$。因此该余数也准确为
$$
X(B)\sum_{X(\lambda)=0}\frac{d_\lambda\,\Phi_T(\lambda)^p}{B-\lambda},
\qquad d_0=1,\qquad d_\lambda=3\quad(Q(\lambda)=0).
$$
此式由全部单根的 Lagrange 插值给出，不把零节点的权重改为三，也不抹掉 $\Phi_T(\lambda)^p$。

## 3. 整块准确行列式

都用 $1,B,\ldots$ 的升次基。比较映射
$$
(J,R)\longmapsto QJ-\mathcal L(QR),\qquad
k[B]_{\le N}\oplus k[B]_{<N}\longrightarrow k[B]_{\le2N}.
$$
将输出以除 $Q$ 的余数和商排列。$Q$ 首一，此换基行列式为一；两个对角块经交换后是模 $Q$ 乘 $3BrQ'$ 与恒等，交换号 $(-1)^{N(N+1)}=1$。故整映射行列式为 $\operatorname{Res}(Q,3BrQ')$。另一方面，按输出的低、高次数作块消元，$R$ 的高次块行列式是 $(-3)^N(N+2)_N$；将高次归零后的低次块正是 $J\mapsto S$。因此
$$
\det(S\mapsto J_S)=\frac{(-3)^N(N+2)_N}{\operatorname{Res}(Q,3BrQ')}.
\tag{1254.7}
$$
在 (1254.4)，除去 $m/2$ 后的对角权在零节点为 $1/Q_0^2$，在 $Q(\lambda)=0$ 为 $1/[3\lambda^2(1-\lambda)Q'(\lambda)^2]$。评价行列式的平方是 $\prod_\lambda\lambda^2\,\operatorname{disc}(Q)$。又
$$
\operatorname{Res}(Q,3BrQ')=3^N(-1)^N Q_0 Q(1)\prod_\lambda Q'(\lambda),\qquad
\prod_\lambda Q'(\lambda)=(-1)^{N(N-1)/2}\operatorname{disc}(Q).
$$
完整相乘，得到升次单项式基下原配对矩阵的行列式
$$
\boxed{\displaystyle
\det P=
\frac{(-1)^{N(N-1)/2}(m/2)^{N+1}(N+2)_N}
{3^N Q_0^3 Q(1)^2\operatorname{disc}(Q)^2}\ne0.}
\tag{1254.8}
$$
这给出一般素数上的块秩及尺度。它没有单独确定 (1254.6) 在原 $T_\star$ 或 $T_A$ 的指定交叉值、原两 jet 共同零或 whole-MW 法向的指定几何读数。全文为纸面证明。

