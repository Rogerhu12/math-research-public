# R1255：实际 CM 原函数的准确首项与 canonical Frobenius 配对的短系数

日期：2026-11-28。**已证明。** 保持 [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md) 与 [R1254](R1254-original-invertible-SS-principal-transport-and-block-determinant.md) 的 $p=6N+5\equiv11\bmod12$、$p>37$，$m=3N+2$、$\ell=2N+1$、$B=b^3$、$r=1-B$、$A=bQ(B)$。令
$$
X(B)=BQ(B),\qquad P(B)=r^{\ell+1}Q(B)^2,\qquad
P_j=[B^j]P,\qquad P_{<\ell}(B)=\sum_{j=0}^{\ell-1}P_j B^j .
$$
这里 $\deg P=4N+2=2\ell$。$Q$ 首一、$Q(0)=Q_0\ne0$、$Q(1)\ne0$，其几何根单重。$h_\ell=[B^\ell]H_A$ 是实际 $d(uH_A)=\beta_{T_A}$ 的原函数首项，而非另选可缩放的微分。以下确定它的值。

## 1. 所有节点的实际 $T_A$ 数值

R1253.5、R1254.3–4 与 $S\mapsto J_S$ 的满射共同给出，对每个 $J\in k[B]_{\le N}$，
$$
\sum_{A(s)=0}\frac{J(s^3)T_A(s^3)}{r_s(A'_s)^2}
=-2h_\ell[B^\ell]r^{\ell+1}QJ .
\tag{1255.1}
$$
原 (1254.4) 外系数是 $m/2$，原 (1253.5) 是 $-mc(S)h_\ell$，所以 (1255.1) 中没有另除 $m$ 或三个非零点的轨道重数。

先取零节点的插值基 $J=Q/Q_0$。左端只有 $s=0$，$A'(0)=Q_0$，遂得 $T_A(0)=-2h_\ell Q_0P_\ell$。在非零节点 $\lambda$（$Q(\lambda)=0$）取
$$
J=\frac{X(B)}{(B-\lambda)X'(\lambda)},\qquad X'(\lambda)=\lambda Q'(\lambda).
$$
左端为 $T_A(\lambda)/(3(1-\lambda)\lambda^2 Q'(\lambda)^2)$，因为上方有三个 $s$ 且 $A'_s=3\lambda Q'(\lambda)$。在右端取系数用
$$
[B^\ell]\frac{BP(B)}{B-\lambda}=-\lambda^{-\ell} P_{<\ell}(\lambda);
$$
这只在 $\lambda\ne0$ 使用，且从 $B=0$ 展开后实际只含 $j<\ell$。故
$$
\boxed{\begin{aligned}
T_A(0)&=-2h_\ell Q_0P_\ell,\\
T_A(\lambda)&=6h_\ell(1-\lambda)\lambda^{1-\ell}Q'(\lambda)
P_{<\ell}(\lambda) \quad (Q(\lambda)=0).
\end{aligned}}
\tag{1255.2}
$$

## 2. 全部根倒幂和准确消去

原 R1229.5–6 的 $\mathscr D T_A=A$ 在最高次给 $-9(N+1/2)^2[B^N]T_A=Q_N=1$；$N+1/2=-1/3$，故 $[B^N]T_A=-1$。$X$ 首一且次数 $N+1$，每个节点 $\eta$ 的 Lagrange 基最高系数为 $1/X'(\eta)$。对 (1255.2) 取这个最高系数，得
$$
h_\ell^{-1}=2P_\ell-6\sum_{Q(\lambda)=0}(1-\lambda)\lambda^{-\ell}P_{<\ell}(\lambda).
\tag{1255.3}
$$
该求和没有零节点。记 $s_d=\sum_\lambda\lambda^{-d}$，则 $s_0=N$；由 $Q'/Q=\sum_\lambda(z-\lambda)^{-1}$ 的 $z=0$ 展开，
$$
\sum_{d\ge1}s_d z^d=-zQ'(z)/Q(z).
$$
因此 (1255.3) 的根和准确为
$$
\begin{aligned}
\sum_{j=0}^{\ell-1}P_j(s_{\ell-j}-s_{\ell-j-1})
&=-[z^{\ell-1}]P(z)\left[(1-z)Q'(z)/Q(z)+N\right]\\
&=-\frac12\{\ell P_\ell+(\ell+1)P_{\ell-1}\}.
\end{aligned}
$$
第二行用 $(1-z)P'=-(\ell+1)P+2(1-z)^{\ell+2}QQ'$ 及 $2N=\ell-1$；在第一行最后的 $s_0=N$ 不得删去。代入 (1255.3)，$2+3\ell=0$、$3(\ell+1)=1$ 于 $\mathbf F_p$，故得到
$$
\boxed{\displaystyle [B^{2N}](1-B)^{2N+2}Q(B)^2=P_{\ell-1}=h_\ell^{-1}\in\mathbf F_p^\times.}
\tag{1255.4}
$$
单位性由 R1229 的实际原函数次数恰为 $\ell$ 而来。反过来 (1255.2)、(1255.4) 从同一个 $Q$ 的有限系数直接恢复全部 $T_A$ 节点值，不需猜测 $T_A(0)$ 或 $P_\ell$ 本身非零。

中央系数还可用原 Jacobi 参数直接求值。R1229.27 的完整多项式在 $0\le j\le m$ 有
$$
Q_0^{-1}r^{\ell+1}Q(B)=\sum_{j=0}^m h_j^0 B^j,\qquad
h_j^0=\frac{(1/2)_j^2}{(4/3)_j j!}.
$$
令 $a=2N=\ell-1=-5/3$ 于 $\mathbf F_p$。反序给
$$
h_{a-i}^0/h_a^0=\frac{(4/3)_i(5/3)_i}{(13/6)_i^2}\qquad(0\le i\le N).
$$
在 $P=Q_0 Q\sum_j h_j^0 B^j$ 中提 $B^a$ 时，第一个分子 $(4/3)_i$ 与 $Q_i/Q_0$ 的下参数相消。所得终止 Saalschütz 和在特征零取上参数 $-N,5/6,5/3$ 与下参数 $13/6,4/3-N$，后者模 $p$ 为 $13/6$。因此
$$
\boxed{\displaystyle
P_{\ell-1}=Q_0^2 h_{2N}^0\,
\frac{(4/3)_N(1/2)_N}{(13/6)_N(-1/3)_N}.}
\tag{1255.6}
$$
所有 $(13/6)_i$ 在 $i\le N$ 都是单位：分子 $6j+13$ 在 $0\le j<N$ 至多为 $p+2$，且不可能等于 $p\equiv5\bmod6$。$(-1/3)_N,(4/3)_N,(1/2)_N$ 与原 $h_{2N}^0$ 的因子也都避开 $p$。此处 $h_j^0$ 是 R1229.27 的正规周期系数，和 $h_\ell=[B^\ell]H_A$ 是两个不同对象。式 (1255.6) 与 (1255.4) 给出实际 $h_\ell$ 的完全阶乘归一。

## 3. 指定原 canonical pairing 的全尺度读法

设 $\Phi_T(B)=F_T(b)$ 是 R1229.21 的原 Wronskian，$T\in\mathbf F_p[B]_{\le N}$；留在同一实际 $T_\star$ 或 $T_A$ 均可。R1254.9 的带权节点插值与上述同一低系数计算给
$$
\boxed{\displaystyle
\frac{\mathscr B_{\mathcal H}(v_T,v_{T_A})}{\gamma^2}
=\frac{12m^2}{P_{\ell-1}}
\left\{ P_\ell\Phi_T(0)^p-
3\sum_{Q(\lambda)=0}\Phi_T(\lambda)^p
\,\lambda^{-\ell}P_{<\ell}(\lambda)\right\}.}
\tag{1255.5}
$$
零节点的系数是 $P_\ell$，其它轨道各有三点，未合并为同一权。R1229.22 给
$$
3\partial_B\Phi_{T_A}=P,\qquad 3\partial_B\Phi_{T_\star}=-r^m Q.
$$
两者在 $B=1$ 都由原 Wronskian 的 $r^{2N+3}$ 因子为零。其实际次数至多 $4N+3<p$（从 R1229.21 在 $B$ 的次数也直接得到），所以这个边值和导数唯一确定它们。故 (1255.5) 对两指定输入均只需 $Q$、显示的有限原函数和 $p$ 次幂，不须另解未知 $H_A$ 或 $T_A$。此处保留了 $\Phi_T(\lambda)^p=\Phi_T(\lambda^p)$，不能由 (1255.4) 的单位性推断 (1255.5) 括号非零。全文为纸面证明。

