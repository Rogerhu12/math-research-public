# R1261：实际两 Gram、Cartier 首子式与指定 CM 配对的行列式尺度

日期：2026-11-28。**已证明。** 保持 R1233 §§3–4 的 $p=6N+5\equiv11\bmod12$、$p>37$、$N$ 奇、$m=3N+2$、$\ell=2N+1$、$a=\ell+1=(p+1)/3$。原 $B=b^3,r=1-B,A(b)=bQ(B)$，$Q$ 首一、次数 $N$、$Q(0)=Q_0$、$Q(1)=-Q_0$。以下 $G$ 是 R1233.12 的 $\mathscr B/\gamma^2$。$G_+,G_-$ 分别用原基 $(1,B,\ldots,B^N)$、$(b^2,b^2B,\ldots,b^2B^{N-1})$。$A_C,B_C$ 的方向和次数保持 R1233.10–13。置 $\Delta=\operatorname{disc}(Q)=\prod_{i<j}(\lambda_i-\lambda_j)^2\in\mathbf F_p^\times$，$\chi$ 为 $\mathbf F_p^\times$ 的二次特征。

## 1. 两个实际 Gram 的完整行列式

对 $Q(\lambda)=0$ 用 R1259.5 的 $k_\lambda=\lambda(1-\lambda)Q'(\lambda)$、$\epsilon_\lambda=k_\lambda^{p-1}=\pm1$。原零点贡献在正块为 $6m^2 T(0)U(0)$。对于非零 $\lambda$，三个 $s^3=\lambda$ 的 $A'_s=3\lambda Q'(\lambda)$ 相同，$r^a\in\mathbf F_p^\times$；正块聚合后其权为 $18m^2\epsilon_\lambda r^a$。在负块两个输入均多因子 $b^2$，原 $s$ 与 $s^p$ 给准确额外因子
$$
s^2(s^p)^2=s^{2(p+1)}=\lambda^{2a}.
$$
这在三个 $s$ 上相同，在 $s=0$ 则使整槽为零。这给负块的全部非零节点，未把三个 $s$ 认作独立相位。

在域闭包上令 $V=(\lambda_i^j)_{i,j}$，必要时把 $0$ 也放入节点集，列总是从 $j=0$ 开始。每个块精确为 $V^{\mathsf t}D P_\sigma V$ 或其转置，其中 $D$ 是上述对角权，$P_\sigma$ 是 $\lambda\mapsto\lambda^p$ 的置换矩阵。一切 $\lambda$ 在 $\mathbf F_{p^2}$。$\epsilon_{\lambda^p}=\epsilon_\lambda$；在两个共轭点上乘积为一，在有理点 $k_\lambda\in\mathbf F_p^\times$ 且 $\epsilon_\lambda=1$。故全部符号权的乘积是一。

按任意固定次序取 Vandermonde $\det V_Q=v$。因系数 Frobenius 置换行，$v^p/v=\operatorname{sgn}\sigma$；$v^2=\Delta$，故 $\operatorname{sgn}\sigma=\Delta^{(p-1)/2}=\chi(\Delta)$。额外节点 $0$ 固定，且 $\operatorname{disc}(BQ)=Q_0^2\Delta$，故两块的置换符号相同。因 $N$ 奇，$\prod\lambda=-Q_0$ 且 $\prod(1-\lambda)=Q(1)=-Q_0$。指数 $a$ 偶。将这些量代入各自行列式，得
$$
\begin{aligned}
\det G_+&=(6m^2)^{N+1}3^N Q_0^{a+2}\Delta^{m+1},\\
\det G_-&=(18m^2)^N Q_0^{3a}\Delta^{m+1},\\
\boxed{\displaystyle\frac{\det G_+}{\det G_-}}&=\boxed{\displaystyle 6m^2 Q_0^{2-2a}.}
\end{aligned}
\tag{1261.1}
$$

## 2. 原 Cartier 正至负块的一个指定最大子式

令 $A_0$ 为 $A_C$ 去掉末列后所得的 $N$ 阶方阵，$L(T)=\mathscr DT/b$。在 $s^3=\lambda\ne0$，R1229.11 的原 $C_T$ 是 $b^2$ 乘一个 $B$ 多项式。对 $\mathbf F_p$ 正输入，真实 $\mathscr DT(s^p)=s^p L(T)(\lambda^p)$ 且 $\mathfrak B_s^2=4r^{a+2}(A'_s)^2$。于是
$$
\frac{C_T(s)}{s^2}=
d_\lambda L(T)(\lambda^p),\qquad
d_\lambda=\frac{\lambda^\ell}{2r^{a+1}A'_s A'_{s^p}},
\tag{1261.2}
$$
这里 $s^{p-2}=\lambda^\ell$；在同一个 $\lambda$ 的三个 $s$ 上一致。仅取 $\deg T<N$，则 $\deg L(T)<N$。由 R1229.5 该算子的对角为 $-9(i+1/2)^2$，$0\le i<N$，全为单位。在上节的 $N$ 个根作评价给准确矩阵
$$
A_0=V_Q^{-1}\operatorname{diag}(d_\lambda)P_\sigma V_Q L .
$$
因为 $A'_s=3\lambda Q'(\lambda)$，$\prod_\lambda Q'(\lambda)=(-1)^{N(N-1)/2}\Delta$；两次 $A'$ 全乘积相同，符号被平方。由 $\ell=a-1$，
$$
\prod_\lambda d_\lambda
=\frac{(-Q_0)^{\ell}}{18^N(-Q_0)^{a+1+2}\Delta^2}
=\frac1{18^N Q_0^4\Delta^2}.
$$
最终
$$
\boxed{\displaystyle \det A_0
=\chi(\Delta)\left(-\tfrac12\right)^N
\frac{(1/2)_N^2}{Q_0^4\Delta^2}\ \in\mathbf F_p^\times.}
\tag{1261.3}
$$

## 3. 指定输入的增广行列式

记 $[B_C\mid T]$ 为将 $T$ 在正块原基中的系数列附在 $B_C$ 的 $N$ 个列之后。对任意 $\mathbf F_p$ 正输入及实际 $T_A$，
$$
\boxed{\begin{aligned}
G(T_A,T)&=-\frac{6m^2Q_0^{2-2a}}{\det A_0}\det[B_C\mid T],\\
G(T_A,T_A)&=\frac{6m^2Q_0^{2-2a}}{(\det A_0)^2}\det(A_CB_C).
\end{aligned}}
\tag{1261.4}
$$

确实，给 $A_C$ 的列编号 $0,\ldots,N$，令 $c_i=(-1)^i\det(A_C\text{ 去列 }i)$。重复一行展开给 $A_C c=0$。R1233 的核是 $kT_A$，而 $T_A$ 的最高系数为 $-1$，由 $\mathscr D T_A=bQ$ 的首项得 $-9(N+1/2)^2[T_A]_N=1$ 且 $9(N+1/2)^2=1$。$c_N=(-1)^N\det A_0=-\det A_0$，故 $c=(\det A_0)T_A$。用 $G_+B_C=A_C^{\mathsf t}G_-$，并在最后一列展开，得
$$
\det(G_+)\det[B_C\mid T]=
\det(G_-)\det[A_C^{\mathsf t}\mid G_+T]
=(-1)^N\det(G_-)(\det A_0)G(T_A,T).
$$
这给第一式及其负号。再令 $T=T_A$。由 $c=(\det A_0)T_A$ 连用末列展开与 Cauchy–Binet，
$$
(\det A_0)\det[B_C\mid T_A]
=(-1)^N\sum_i \det((B_C)_{\widehat i})\det((A_C)_{\widehat i})
=-\det(A_C B_C),
$$
其中前者删行、后者删列；没有交换最终的 $N\times N$ 与 $(N+1)\times(N+1)$ 乘积。代入上一式即得第二式。于是 $T_\star$ 指定交叉、$T_A$ 指定自配对都可用同一实际矩阵读取，显示的两个比例常数均为全素数单位。$A_0$ 的单位性并没有给增广 $[B_C\mid T_\star]$ 或 $A_CB_C$ 的可逆性。

全文为纸面证明，没有数学程序执行。
