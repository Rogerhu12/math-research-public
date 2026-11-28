# R1247：原标记三角和的逐个 $p$ 块和真实前缀进位

日期：2026-11-28。**已证明。** 固定素数 $p=6N+5\ge41$、$k=N+1$、$\ell=2N+1$、$m=3N+2$。取 [R1243](R1243-original-complete-last-band-and-terminal-return.md) 的同一字面有理数 $A_s,B_s,S_s=\sum_{r=0}^s B_r,T_t=\sum_{s=0}^t A_sS_s$。定义 $S_{-1}=T_{-1}=0$。本篇完整处理每个 $K=qp+s$，$0\le q<N$、$0\le s<p$。$F,F_B,c,\mathcal A$ 始终取 R1238、R1243 在 $\mathbf F_p$ 的原函数。令 $D=(\operatorname{Res}_{m}\mathcal A)(F(m)-c)$，$y_0=5N+4$、$y_j=y_0+j$。

## 1. 每个块起点的字面单位

设
$$
a_q=\frac{(1/6)_q q!}{(2/3)_q(1/2)_q},\qquad
b_q=\frac{(2/3)_q^2(1/3)_q}{(5/6)_q^2q!},\qquad h_q=a_qb_q.
$$
对 $0\le q\le N$ 有 $A_{qp}\equiv a_q$、$B_{qp}\equiv b_q$，两端均为 $p$ 单位。证明按完整的长度 $p$ 乘积：对每个原参数 $t$，$\prod_{s=0}^{p-1}(qp+s+t)$ 有唯一非单位 $p(q+\delta_t)$，其余 $p-1$ 项的乘积模 $p$ 为 $-1$。在涉及的 $q<N$ 中，$q+\delta_t$ 也是单位。所需 $\delta_t$ 如下：

| $t$ | $5/6$ | $1/2$ | $1$ | $4/3$ | $3/2$ | $1/3$ | $2/3$ | $7/6$ |
|---|---|---|---|---|---|---|---|---|
| $\delta_t$ | $1/6$ | $1/2$ | $1$ | $2/3$ | $1/2$ | $2/3$ | $1/3$ | $5/6$ |

因此 $A$ 的块比是 $(q+1/6)(q+1)/((q+2/3)(q+1/2))$，$B$ 的块比是 $(q+2/3)^2(q+1/3)/((q+5/6)^2(q+1))$。从 $A_0=B_0=1$ 直接相乘即得。该论证只在实际长度 $p$ 的相邻块间使用。

## 2. 模 $p^2$ 的前缀才确定下一块进位

写 $F_-=F(-1)$。对 $q=0,\ldots,N$，有
$$
\boxed{\displaystyle S_{qp-1}\in p\mathbf Z_{(p)},\qquad S_{qp-1}/p\equiv q b_q(F_--c)\pmod p.}
\tag{1247.1}
$$
证明从 $q=0$ 的空和开始归纳。给定 (1247.1)，先在 $0\le r\le\ell$ 展开下一个块的真实系数。此段原各 Pochhammer 和阶乘全是单位，因此
$$
\frac{B_{qp+r}}{B_{qp}}\equiv B_r(1+qp L_r)\pmod{p^2},
\qquad L_r=2H_r(1/3)+H_r(2/3)-2H_r(7/6)-H_r(1),
$$
其中 $H_r(a)=\sum_{i=0}^{r-1}(a+i)^{-1}$。由 R1241.2 的同一完整分部求和，$\sum_{r=0}^\ell\bar B_r H_r(a)=F(-a)$ 对上述四个 $a$ 都成立；四个 $-a$ 均不在 $F$ 的极集 $0,\ldots,\ell-1$ 内。因 $F(-1/3)=F(-7/6)=c$，故 $\sum\bar B_r L_r=F(\ell)-F_-$。连同 $S_\ell/p=(F(\ell)-c)/3$ 和真实块起点，给
$$
S_{qp+\ell}/p\equiv q b_q(F_--c)+b_q\bigl[(F(\ell)-c)/3+q(F(\ell)-F_-)\bigr]
=b_q(q+1/3)(F(\ell)-c).
$$
$B_{qp}$ 乘到的完整长度 $\ell$ 的和已经在 $p\mathbf Z_{(p)}$，所以这里只需 $B_{qp}\bmod p$；没有把模 $p$ 的单项近似冒认为模 $p^2$ 的完整前缀。

其后 R1243 §1 的 Laurent 首系数比较仍适用，每个 $p$ 斜率 $\delta_t$ 换成 $q+\delta_t$。首个 $2/3$ 零的真实因子是 $p(q+1/3)$。在网格的双零、双极分别为两份 $p(q+2/3)$ 和两份 $p(q+5/6)$。从而逐项相加 $F_B(s)=F(s)-F(s-1)$，得到
$$
\frac{S_{qp+s}}p\equiv
\begin{cases}
 b_q(q+1/3)[F(s)-c],&\ell\le s\le5N+3,\\
 b_q(q+1/3)\dfrac{(q+2/3)^2}{(q+5/6)^2}[F(s)-c],&y_0\le s\le p-1.
\end{cases}
\tag{1247.2}
$$
具体第一段的单项在 $\ell<s\le5N+3$ 满足 $B_{qp+s}/p=b_q(q+1/3)F_B(s)\pmod p$；$4N+4,\ldots,5N+3$ 的 $F_B$ 是零。第二段从 $F(5N+3)=c$、$S_{qp+5N+3}/p=0$ 重新累加。块末以 $s=p-1$ 代入，即由 §1 的 $b$ 比值给 $(q+1)b_{q+1}(F_--c)$，证得 (1247.1) 的归纳步。这在 $q=N-1$ 处仍合法，所得 $q=N$ 的块起点包含在 (1247.1) 内。

## 3. 两个标记与块末的完整运输

令
$$
L_q=\frac{(q+1/6)(q+1/3)}{(q+1/2)^2},\qquad
J_q=\frac{(q+1/6)(q+1/3)(q+2/3)}{(q+1/2)(q+5/6)^2}=\frac{h_{q+1}}{h_q}.
$$
$0\le s\le N$ 时，$A_{qp+s}\equiv a_q A_s$、$S_{qp+s}\equiv b_q S_s$，后者使用 (1247.1) 的块前缀为 $p$ 倍。在 $k\le s<m$，$A_{qp+s}$ 的赋值为一，$S_{qp+s}$ 整。在 $s=m$，外权有一阶极，其留数比例为 $pA_{qp+m}\equiv a_q(q+1/6)\operatorname{Res}_m\mathcal A/(q+1/2)^2$；这来自首次分子 $p(q+1/6)$ 与二次分母 $p(q+1/2)$，与 R1243 的原 Laurent 首系数同规范。在 $m<s\le4N+2$，$A_{qp+s}$ 整且 $S_{qp+s}$ 在 $p\mathbf Z_{(p)}$。在 $4N+3\le s\le p-1$，$A_{qp+s}$ 再有一阶极，比例是
$$
pA_{qp+s}\equiv a_q\frac{q+1/6}{(q+1/2)(q+2/3)}\operatorname{Res}_s\mathcal A;
$$
因为经过 $m$ 处的 $p(q+1/2)$ 分子与 $4N+2$ 处的 $p(q+2/3)$ 分母。其在 $4N+3,\ldots,5N+3$ 乘到 (1247.2) 的 $p^2$ 前缀，末区则仍乘到 $p$ 前缀。所以本篇范围内**每一个** $A_{qp+s}S_{qp+s}$ 和 $T_{qp+s}$ 均 $p$ 整。

直接累加得
$$
\boxed{\begin{aligned}
T_{qp+j}-T_{qp-1}&\equiv h_qT_N &&(N\le j<m),\\
T_{qp+j}-T_{qp-1}&\equiv h_q(T_N+L_qD) &&(m\le j\le5N+3).
\end{aligned}}
\tag{1247.3}
$$
每个 $s=y_i$ 的增量是 $h_q J_q(\operatorname{Res}_{y_i}\mathcal A)(F(y_i)-c)$。R1243 §3 的完整留数式把这些局部乘积之和读为 $-T_N-D$，于是
$$
\boxed{\displaystyle T_{(q+1)p-1}-T_{qp-1}\equiv h_q\bigl[(1-J_q)T_N+(L_q-J_q)D\bigr]\pmod p.}
\tag{1247.4}
$$
若原 $e=K_4=0$，由 R1241.6-7 正好 $T_N=D=0$，因此每个上述块末及 (1247.3) 上的整段值均消失。但 $q=N$ 的下一个末区因 $q+5/6=p/6$ 导致真实二级共振，不能向此处照搬 (1247.2) 的第二行或 (1247.4)。本篇仅把 $(1247.1)$ 的块前携带合法运输到 $q=N$。全文为纸面推导。
