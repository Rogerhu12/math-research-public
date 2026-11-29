# R1258：实际指定新块的有限 Beta 矩及 Frobenius、反射权

日期：2026-11-28。**已证明。** 取 [R1254](R1254-original-invertible-SS-principal-transport-and-block-determinant.md) 的 $p=6N+5\equiv11\bmod12$、$p>37$、$m=3N+2$、$\ell=2N+1$、$r=1-B$。原 $Q$ 首一且 $\deg Q=N$、$Q_0=Q(0)\ne0$、$Q(1)=-Q_0$，$Q$ 的根单重且都避开 $0,1$。本篇把 (1254.4) 在 $P(B)$ 槽的整个节点求和换为逐系数的准确矩；原 canonical Frobenius 在指定读数仍保留。

## 1. 原 Jacobi 方程与端点型求积权

由 R1229.2 的 $Q_i/Q_0=(-N)_i^2/((4/3)_i i!)$，相邻系数给
$$
B(1-B)Q''+\tfrac43(1-2B)Q'-N^2Q=0,
\tag{1258.1}
$$
因为 $1-2N=8/3$ 于 $\mathbf F_p$。$Q(1-B)$ 满足同一方程，原点为 $-Q_0$；由于从常项至 $N$ 次的递推分母 $(i+1)(i+4/3)$ 全非零，得 $Q(1-B)=-Q(B)$。特别 $Q'(1-B)=Q'(B)$、$Q(1/2)=0$。

在节点集 $\{0\}\cup\{\lambda:Q(\lambda)=0\}$ 写原配对 (1254.4) 的权
$$
w_0=Q_0^{-2},\qquad
w_\lambda=\frac{1}{3\lambda^2(1-\lambda)Q'(\lambda)^2}.
$$
对 $h\ge0$ 令 $s_h=w_0\,0^h+\sum_{\lambda}w_\lambda\lambda^h$，约定 $0^0=1$。在非零根求 $\omega_h=B^{h-1}dB/Q(B)^2$ 的留数，(1258.1) 给
$$
\begin{aligned}
\operatorname{Res}_\lambda\omega_h
&=\frac{(h-1)\lambda^{h-2}
-\lambda^{h-1}Q''(\lambda)/Q'(\lambda)}{Q'(\lambda)^2}\\
&=3 w_\lambda\lambda^h
\big[(h+1/3)-(h+5/3)\lambda\big].
\end{aligned}
\tag{1258.2}
$$
当 $h=0$，另有 $B=0$ 的简单极，留数 $w_0$；正是 (1258.2) 的求和在该节点应补的常项。在 $1\le h\le2N-1$，$0$ 正则，无穷远也无留数。于是
$$
(h+5/3)s_{h+1}=(h+1/3)s_h\quad(0\le h<2N).
$$
在 $h=2N$，$\omega_h$ 在无穷远恰有留数 $-1$，因为 $Q$ 首一、分子为 $B^{2N-1}$。由 $2N+5/3=0$、$2N+1/3=-4/3$，余数和为零给 $s_{2N}=-1/4$。向前或向后读取上式，全部所除因子在规定区间皆为单位，故
$$
\boxed{\displaystyle
s_j=s_0\frac{(1/3)_j}{(5/3)_j}\quad(0\le j\le2N),\qquad
s_0=-\frac{(5/3)_{2N}}{4(1/3)_{2N}}\ne0.}
\tag{1258.3}
$$
这里 $(5/3)_j$ 的第一个非单位要到 $j=2N+1$。本式没有在这个共振处反除。

## 2. 整个原槽的有限 Beta 读数

定义 $\mathcal L_{\rm B}(\sum f_jB^j)=\sum_j f_j(1/3)_j/(5/3)_j$，其定义域在此仅为次数至多 $2N$ 的多项式。由于 $\deg J_S,\deg T\le N$，式 (1254.4) 和 (1258.3) 给
$$
\boxed{\displaystyle
P(S,T)=\frac{m s_0}{2}\mathcal L_{\rm B}(J_S T).}
\tag{1258.4}
$$
这条求积式的节点含固定端点 $0$，其余为全部 Jacobi 根，逐系数等式已由留数证明，未使用有限域正定性或外加连续积分。由 R1253.5、R1254.3，特别对任意 $J\in k[B]_{\le N}$ 有
$$
\mathcal L_{\rm B}(J T_A)=
-\frac{2[B^\ell]H_A}{s_0}\,[B^\ell](1-B)^{\ell+1}QJ.
\tag{1258.5}
$$
实际 $[B^\ell]H_A$ 的非零精确尺度见 [R1255](R1255-original-CM-primitive-leading-unit-and-Frobenius-trace.md)。在 R1254.5 的原 $J=J_T^{\rm can}$ 使用本式时，必须先保留全部节点的 Frobenius 插值或等价的 (1254.9) 余数。

## 3. 非零节点的固定权与实际反射分解

对 $Q(\lambda)=0$，设 $v_\lambda=[\lambda(1-\lambda)Q'(\lambda)]^{-1}$。由 (1258.1) 的反射，$v_{1-\lambda}=v_\lambda$，并且 $v_\lambda^2=3w_\lambda/(1-\lambda)$。后者还属于 $\mathbf F_p^\times$。确实，$1-\lambda$ 同样是 $Q$ 的非零根，[R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md) 的全部 SS $A$ 根在 $\mathbf F_{p^2}$，故可取 $a\in\mathbf F_{p^2}^\times$、$a^3=1-\lambda$。由 $\ell+1=(p+1)/3$ 得 $(1-\lambda)^{\ell+1}=a^{p+1}\in\mathbf F_p^\times$。取 $s^3=\lambda$，原 canonical $\mathfrak B_s^2=4r_s^{2N+4}(A'_s)^2\in\mathbf F_p^\times$，其中 $2N+4=(\ell+1)+2$、$A'_s=3\lambda Q'(\lambda)$，遂得 $r_s^2(A'_s)^2\in\mathbf F_p^\times$，足证所述权固定。这只给 $v_\lambda^p/v_\lambda\in\{1,-1\}$，未令每个 $v_\lambda$ 本身都在 $\mathbf F_p$。零点不受反射闭合，须另保其真实权。

R1254.4 与 (1254.9) 还把 canonical 读数写成
$$
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=-6m^2\left[\frac{T_A(0)\Phi_T(0)^p}{Q_0}
+\sum_\lambda v_\lambda T_A(\lambda)\Phi_T(\lambda)^p\right].
\tag{1258.6}
$$
此处 $\Phi_T(B)=F_T(b)$ 为原 Wronskian。若对多项式 $D$ 写 $D^\pm(B)=(D(B)\pm D(1-B))/2$，反射与 Frobenius 交换，所以非零节点的求和严格为
$$
\sum_\lambda v_\lambda
\{T_A^+(\lambda)\Phi_T^+(\lambda)^p+
T_A^-(\lambda)\Phi_T^-(\lambda)^p\}.
\tag{1258.7}
$$
两条不同奇偶的乘积在 $\lambda,1-\lambda$ 上相消；固定点 $1/2$ 的奇部分为零，仍按一个节点读取。$\lambda\mapsto1-\lambda$ 与 $\lambda\mapsto\lambda^p$ 两作用均保留；它们的交换性不令它们相等。本文没有从完美矩、固定平方权或奇偶分块得出指定 $T_\star$ 的交叉值非零。全文为纸面证明。

