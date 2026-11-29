# R1262：原无穷二阶极 Cartier 列与实际 CM 核的准确单位配对

日期：2026-11-29。**已证明。** 保持 R1261 的 $p=6N+5\equiv11\bmod12$、$p>37$、$a=2N+2$、$\ell=a-1$、$m=3N+2$。在原中心 $u^m=r^{N+1}A$，置 $B=b^3,r=1-B,A=bQ(B),X=BQ(B)$。以下 $G=\mathscr B/\gamma^2$ 是 R1233 的实际归一配对，$T_A$ 是原 $\mathscr D T_A=A$ 的正块 CM 核输入。

## 1. 只增加原负块的一个最高单项

对 $\mathbf F_p[B]_{\le N}$ 中的 $P$，取同一中心上的实际微分及其 Cartier：
$$
\beta_{b^2P}=\frac{u b^2 P(B)}{rA}\,db,\qquad
\mathcal C\beta_{b^2P}=\frac{u\,\widetilde B(P)(B)}{rA}\,db .
$$
在原负块 $\deg P<N$ 时，$\widetilde B=B_C$。新单项为 $P=B^N$，即 $b^2P=b^m$。它在有限点均正则，SS、CM 的分歧阶如 R1229。无穷远各不分歧支取 $z=1/b$，有 $u=\epsilon b^2(1+O(z^3))$，其中整个修正是 $z^3$ 的幂级数。确实，$u^m/b^{2m}$ 是 $z^3$ 的幂级数、常项一，$m$ 可逆。$rA/b^{m+2}$ 也有同样的三级幂支撑且常项 $-1$。故 $\beta_{b^m}$ 在每一个无穷点有二阶极，系数级数为 $z^{-2}$ 乘 $z^3$ 的单位级数，留数为零。

Cartier 的明确多项式式仍由同一函数域等式 $u^p=u r^a A^2$ 得到。依 R1229.8–9 对有理微分取 Cartier，$b$ 为 separating 参数，$b^2 A^{p-3}$ 的外部幂正是 $b^{p-1}$。所以
$$
\widetilde B(P)=\sum_{j=0}^N \left([B^{pj}]
 \big(P(B)(1-B)^{4N+2}Q(B)^{p-3}\big)\right) B^j .
\tag{1262.1}
$$
这里 $B^j$ 乘在已取出的标量系数之外。分子最高度至多 $pN+2N+2<p(N+1)$。所以输出确为原正块的全纯微分，给一个实际 Lie 输入。次数 $N$ 的源本身允许上述无穷极。

## 2. SS 首读数在新叶仍由同一微分算子给出

记 $L_-(P)=\mathscr D(b^2P(B))\in\mathbf F_p[B]$。任一 SS 点 $s$ 都在 $\mathbf F_{p^2}$。取 $g_s(Z)$ 为 $s$ 在 $\mathbf F_p$ 上的首一最小多项式，将 $b^2P(B)$ 除以 $g_s(b)^3$ 取余 $T_s(b)$。则 $\deg T_s\le5<m-2$，在原 R1229.11 已证的整个全纯范围。差在 $s$ 和 $s^p$ 的 $b$ 方向皆至少三阶零，因此在 $s^p$ 的 $\mathscr D$ 读数相同。在中心 SS 局部 $\operatorname{ord}(b-s)=m$，$\beta_1$ 阶为零，故微分差在 $s$ 阶至少 $3m>p-1$。局部 Cartier 只读指数 $pj+p-1$，两微分 Cartier 像在 $s$ 有相同常项。由于 $\beta_1$ 的局部首系数是单位，可直接比较输出分子在 $s$ 的值。这证明对新增输入也严格有
$$
\widetilde B(P)(s^3)=
\frac{2r_sA'_s}{\mathfrak B_s^2}
\frac{L_-(P)((s^p)^3)}{A'_{s^p}}.
\tag{1262.2}
$$
取 $s=0$ 时同一论证取 $g_s(b)=b$，所以没有舍去额外零节点。

## 3. 原余核及唯一新增列的配对

写 $\mathfrak c(J)=[B^\ell]r^a QJ$、$h_\ell=[B^\ell]H_A$。R1255 给
$$
h_\ell^{-1}=[B^{\ell-1}]r^aQ^2=\mathfrak c(X)\ne0.
\tag{1262.3}
$$
原 Wronskian (1229.21–22) 是多项式微分恒等，也适用 $T=b^2P$。这时 $r^{a+1}(AT'-TA')=b^2 H(B)$，其中
$$
H=r^{a+1}\{QP+3B(QP'-PQ')\}.
$$
求 $b$ 导数并与 $r^a A\mathscr D T$ 比，消共同因子 $b$ 后得
$$
r^a Q L_-(P)=(2+3B\partial_B)H.
$$
由于 $2+3\ell=p$，故 $\mathfrak c(L_-(P))=0$，对该多项式式没有次数边界。

原逐项 $L_-(B^i)=(3i+2)(3i+1)B^i-(3i+7/2)^2B^{i+1}$。$3N+7/2=1$ 于 $\mathbf F_p$。故 $P$ 的最高允许系数 $P_N=[B^N]P$ 在 $L_-(P)$ 的 $B^{N+1}$ 项贡献 $-P_N$。$X$ 首一、次数 $N+1$，所以
$$
J=\operatorname{rem}_{X} L_-(P)=L_-(P)+P_N X,\qquad
\mathfrak c(J)=P_N/h_\ell .
\tag{1262.4}
$$
对所有 $A(s)=0$，$J(s^3)=L_-(P)(s^3)$。直接把 (1262.2) 在 $s^p$ 的值代进 R1233.12，在同一 SS 轨道约去 $\mathfrak B_{s^p}^2=\mathfrak B_s^2$，得
$$
G(T_A,\widetilde B(P))=3m^2\sum_{A(s)=0}
\frac{T_A(s^3)J(s^3)}{r_s(A'_s)^2}.
$$
对 $\deg J\le N$，R1253.5、R1254.3–4 给的真实 Serre 配对是
$\sum_s T_A(s^3)J(s^3)/(r_s(A'_s)^2)=-2h_\ell\mathfrak c(J)$。从而
$$
\boxed{\displaystyle G(T_A,\widetilde B(P))=-6m^2[B^N]P.}
\tag{1262.5}
$$
特别 $T_\infty=\widetilde B(B^N)$ 是原正块的显式全纯列，满足
$$
\boxed{\displaystyle G(T_A,T_\infty)=-6m^2\in\mathbf F_p^\times.}
\tag{1262.6}
$$

## 4. 实际补空间及指定原输入的唯一逆像

R1233 已付 $\operatorname{rank}B_C=N$，而 (1262.5) 使其像恰为 $G(T_A,\cdot)$ 的核。因此实际增广矩阵 $\widetilde B=[B_C\mid T_\infty]$ 是同构。结合 R1261.4，在既定单项基中为
$$
\det\widetilde B=(\det A_0)Q_0^{\,2a-2}.
$$
任何原正输入 $T$ 都有唯一 $P=\widetilde B^{-1}T$，且
$$
[B^N]P=-G(T_A,T)/(6m^2).
$$
取原 $T_\star$ 时，这给同一指定交叉的真正逆像最高系数。式 (1262.6) 已支付的是 $T_\infty$，两输入的相等、$T_\star$ 逆像最高项非零及原 whole-MW 最后旗标的可达性仍待证。全文为纸面证明，没有数学程序执行。
