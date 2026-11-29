# R1259：原 canonical 正块在实际 j 商上的长除两端公式

日期：2026-11-28。**已证明。** 取 $p=12g-1=6N+5>37$，$N=2g-1$、$m=3N+2$、$a=2N+2=(p+1)/3$、$d=g-1=(N-1)/2$。以下的 $x=4B(1-B)=j/1728$ 是 R1185 的实际模函数。保留 R1229 的 $B=b^3,r=1-B,A=bQ(B)$、首一 $Q$、$Q_0=Q(0)$ 和原 canonical 节点标度。记 $G(T,U)=\mathscr B(v_T,v_U)/\gamma^2$。两个输入均在原正块 $\mathbf F_p[B]_{\le N}$。实际 $T_A,T_\star$ 在此范围。

## 1. 原 Jacobi 多项式的 j 商

置 $t=1-2B$，故 $t^2=1-x$。由 R1258.1 的反射，存在次数 $d$ 的 $R(x)$ 使
$$
Q(B)=Q_0 t R(x),\qquad R(0)=1.
$$
这里 $t$ 是原 $B=0$ 上取正号的唯一选择。对右边求两次导数再代 (1258.1)，得到
$$
x(1-x)R''+[4/3-(1-2d)x]R'-d^2R=0.
$$
具体地，$(tR)'=-2R+4(1-x)R'$、$(tR)''=t[-24R'+16(1-x)R'']$，这里左导数是 $\partial_B$，右侧 $R$ 的导数为 $\partial_x$；$1-2d=17/6$、$d^2=N^2/4+2/3$。因此
$$
R(x)=\sum_{h=0}^d\frac{(-d)_h^2}{(4/3)_h h!}x^h.
\tag{1259.1}
$$
所用 $h!,(4/3)_h$ 均为单位。由原 $Q$ 简单且 $Q(1/2)=0$，得 $R(1)\ne0$。每个 $R$ 根 $\xi$ 单重，避开 $0,1$，其上恰有两个不同的 $Q$ 根 $\lambda,1-\lambda$；反过来，唯一未在这些二点纤维内的 $Q$ 根就是 $\lambda=1/2$。原额外的 $A=0$ 端点 $B=0$ 单独读取。$B=1$ 是原 CM，未另加成 SS 节点。

## 2. 正块的一般读数及准确两端差

设 $\Phi_T(B)=r^{a+1}(AT'_b-TA'_b)$ 为 R1229.21 的原 $B$ 多项式。它在 $B=1$ 取零，在 $B=0$ 取 $-Q_0 T(0)$。写
$$
U=U_e(x)+tU_o(x),\qquad \Phi_T=V_e(x)+tV_o(x).
$$
任何 $\mathbf F_p[B]$ 多项式都能唯一如此分解，由 $B=(1-t)/2$ 后分 $t$ 的奇偶幂即得。在 $\mathbf F_p[x]$ 中作实际长除
$$
Z=U_e V_e^p+(1-x)^{m+1}U_o V_o^p,\qquad
Z=RH+Z_0,\quad \deg Z_0<d.
\tag{1259.2}
$$
则有
$$
\boxed{\displaystyle G(T,U)=-\frac{12m^2}{Q_0}\,[H(0)-H(1)].}
\tag{1259.3}
$$

确实，(1233.12) 在节点重标 $s\mapsto s^p$ 后，用 $\mathfrak B_s^2=\mathfrak B_{s^p}^2$ 和 $\Phi_T(s^3)=-r_s^{a+1}T(s^3)A'_s$，得
$$
G(T,U)=-6m^2\!\left[\frac{U(0)\Phi_T(0)^p}{Q_0}
+\sum_{Q(\lambda)=0}\frac{U(\lambda)\Phi_T(\lambda)^p}{\lambda(1-\lambda)Q'(\lambda)}\right].
\tag{1259.4}
$$
零点只计一次。每个非零 $\lambda$ 上三个 $s$ 的 $A'_s=3\lambda Q'(\lambda)$ 抵去该分母的三。因 $U,T$ 系数在 $\mathbf F_p$，显示的 $p$ 次幂恰是原节点 Frobenius。

在 $R(\xi)=0$ 的二点纤维，上式中非零节点评价的共同权是 $1/[Q_0\xi(1-\xi)R'(\xi)]$，来自 $Q'=4Q_0(1-x)R'$。二点分子相加为 $2Z(\xi)$，其中 $tt^p=(1-\xi)^{m+1}$ 保留实际 Frobenius。中央点 $\lambda=1/2$ 的权是 $-2/[Q_0R(1)]$，其分子为 $Z(1)$。原 $B=0$ 的分子是 $2Z(0)$，因为 $t=1$ 处对应 $B=0$、$t=-1$ 处对应 $B=1$，且 $\Phi_T(1)=0$。故中央与额外端均已计入，互不重复。

对 $Z_0(x)dx/[x(1-x)R(x)]$，无穷远无留数，$0,1$ 处的留数是 $Z_0(0),-Z_0(1)/R(1)$。全部 $R$ 根留数之和遂是 $-Z_0(0)+Z_0(1)/R(1)$。代回 (1259.4)，用 $R(0)=1$，即得 (1259.3)。实际 $G(T_\star,T_A)$ 与 $G(T_A,T_A)$ 分别在 (1259.2) 使用原两个指定 $\Phi$。这没有计算出两者的端差是否为零。

## 3. 两条反射支之间何时混合

对 $Q(\lambda)=0$ 令 $k_\lambda=\lambda(1-\lambda)Q'(\lambda)$、$\epsilon_\lambda=k_\lambda^{p-1}$。由 R1258 §3，$k_\lambda^2\in\mathbf F_p^\times$、$\epsilon_\lambda\in\{1,-1\}$；反射与 Frobenius 都保持 $\epsilon_\lambda$。又 $\lambda^a,(1-\lambda)^a\in\mathbf F_p^\times$，因两者的立方根都在 $\mathbf F_{p^2}$。由节点的 $\Phi_T=-3r^a k_\lambda T$，(1259.4) 等价于
$$
G(T,U)=6m^2\left[U(0)T(0)+3\sum_{Q(\lambda)=0}
\epsilon_\lambda r^a U(\lambda)T(\lambda)^p\right].
\tag{1259.5}
$$
在 $\xi\ne0,1$ 的二点纤维，写 $y=1-\xi$、$r^a=E+tO$、$\lambda^a=E-tO$；这是按 $t$ 偶奇幂定义的同一对多项式值。另写 $T=T_e+tT_o$。则二点之和在抽出公共因子 $2\epsilon_\lambda$ 后，从行 $(U_e,U_o)$ 到列 $(T_e^p,T_o^p)^{\mathsf t}$ 的实际矩阵是
$$
\begin{pmatrix}E & y^{m+1}O\\ yO & y^{m+1}E\end{pmatrix}.
\tag{1259.6}
$$
在这些指定点其行列式为 $y^{m+1}(E^2-yO^2)=y^{m+1}(\xi/4)^a\ne0$。两个非对角槽同时为零恰当 $O=0$。因为 $t\ne0$，这等价于 $r^a=\lambda^a$；二者在 $\mathbf F_p$、该域的立方映射可逆，所以也等价于 $r^{p+1}=\lambda^{p+1}$，即 $\lambda+\lambda^p=1$。当且仅当 $\xi\in\mathbf F_p$ 且 $1-\xi$ 为该域非平方时，Frobenius 正好交换两个不同的 $t$ 根，给此条件。若 $\xi$ 不被 Frobenius 固定，则 (1259.6) 涉及 $\xi^p$ 上的 $T$ 读数，仍适用，不将其理解成单个 $\mathbf F_p$ 纤维上的双线性型。唯一中央点已在 §2 单计。

全篇为纸面证明。局部行列式单位未用于推断指定全局和非零。
