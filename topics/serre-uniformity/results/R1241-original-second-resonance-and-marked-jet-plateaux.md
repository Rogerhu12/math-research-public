# R1241：原第一 jet 在第二共振处的模 $p^2$ 读数与原双零的整段传播

日期：2026-11-28。**已证明。** 固定 $p=6N+5\ge41$，$k=N+1$、$\ell=2N+1$、$m=3N+2$。以下 $B_r,A_s$ 及 $T_K=\sum_{s=0}^KA_s S_s$ 是 [R1236](R1236-original-marked-jet-separated-triangular-source.md) 的**字面有理数**，$S_s=\sum_{r=0}^sB_r$。写 $\bar S_s$ 表示其在可约化处的剩余类。[R1238](R1238-original-prefix-Hermite-interpolation-and-first-jet.md) 的 $F$、$F_B$、$c$ 始终是有限域中的原前缀 Cauchy 函数、内层 Cauchy 函数及共同网格值。

## 1. 长度 $\ell$ 的真实整提升和常数

令 $\varepsilon=p/3$，在特征零中有 $2/3-\varepsilon=-\ell$。以一个同时扰动的下参数作完整 Saalschütz 终止和
$$
\widetilde B_r=\frac{(1/3)_r^2(-\ell)_r}{(7/6)_r(7/6-\varepsilon)_r r!},\qquad
\sum_{r=0}^{\ell}\widetilde B_r=
\frac{(5/6)_\ell^2}{(7/6)_\ell(1/2)_\ell}.
\tag{1241.1}
$$
这里 $1+1/3+1/3-7/6-\ell=1/2-\ell=7/6-\varepsilon$，故 (1241.1) 是有理数上的准确等式。$(5/6)_\ell$ 中仅第 $N$ 项（从零起数）为 $p/6$，其余因子皆单位；$(7/6)_\ell$、$(1/2)_\ell$ 和 $\ell!$ 都不含 $p$。由于 $7/6-\varepsilon\equiv7/6$，每个扰动后分母也都是单位。因此右端赋值恰为二。

记 $H_r(a)=\sum_{i=0}^{r-1}(a+i)^{-1}$。对全部 $r\le\ell$，$(2/3)_r$ 的因子仍是单位（首次遇 $p$ 在 $r=\ell+1$）。故逐因子展开给
$$
\widetilde B_r\equiv B_r\{1+\varepsilon[H_r(7/6)-H_r(2/3)]\}\pmod{p^2}.
$$
(R1238.1) 已给 $\bar S_\ell=0$。用 (1241.1) 并完整有限分部求和，得
$$
\begin{aligned}
S_\ell/p&\equiv\frac13\sum_{r=0}^\ell\bar B_r[H_r(2/3)-H_r(7/6)]\\
&=\frac13\sum_{s=0}^{\ell-1}\bar S_s[(s+7/6)^{-1}-(s+2/3)^{-1}]\\
&=\frac{F(\ell)-F(-7/6)}{3}=\frac{F(\ell)-c}{3}\pmod p.
\end{aligned}
\tag{1241.2}
$$
在第二行实际末端 $\bar S_\ell$ 为零；$-2/3=\ell$ 在 $F$ 的极集 $0,\ldots,\ell-1$ 以外，$-7/6=x_N$ 是 R1238.3 的网格端点。

## 2. 穿过首个零因子，而非在旧极点直接代值

原相邻项比是
$$
\beta(z)=\frac{(z+1/3)^2(z+2/3)}{(z+7/6)^2(z+1)}.
$$
由 R1238.1 的平方乘积取平移比，在 $\mathbf F_p(z)$ 中 $F_B(z+1)=\beta(z)F_B(z)$。$F_B$ 在 $z=\ell$ 有简单极、留数 $\bar B_\ell$。因 $z+2/3=z-\ell$，在该处正则化后准确有
$$
F_B(\ell+1)=\bar B_\ell\frac{(\ell+1/3)^2}{(\ell+7/6)^2(\ell+1)}.
$$
而在有理数上的相邻项比，**实际** $\ell+2/3=p/3$，所以
$$
B_{\ell+1}/p\equiv F_B(\ell+1)/3\pmod p.
$$
此后对 $\ell+1\le z\le5N+2$，$\beta(z)$ 的分母皆单位：$z+7/6$ 的首零是 $5N+3$，$z+1$ 的首零是 $p-1$。故可用乘法归纳，不须除以 $\beta$ 的分子，得到
$$
B_r\in p\mathbf Z_{(p)},\qquad B_r/p\equiv F_B(r)/3\pmod p
\qquad(\ell<r\le5N+3).
\tag{1241.3}
$$
这也包含 $r\ge4N+4$ 时 $F_B(r)=0$ 的区间。把 (1241.2)、(1241.3) 与真正的 $F(z)-F(z-1)=F_B(z)$ 相加，得
$$
\boxed{\displaystyle S_K\in p\mathbf Z_{(p)},\qquad S_K/p\equiv[F(K)-c]/3\pmod p\quad(\ell\le K\le5N+3).}
\tag{1241.4}
$$
$F$ 在该整个区间都正则。特别，R1238.6 在 $m$ 给
$$
\boxed{\displaystyle S_m/p\equiv 2\kappa\frac{S(m)^2}{V(m)}M(1)\pmod p,\qquad
e=0\iff S_m\in p^2\mathbf Z_{(p)}.}
\tag{1241.5}
$$
这里斜体 $S(z)=(z+7/6)_k$ 是 R1238 的**多项式**，与用下标表示的有理数前缀 $S_m$ 不同；$\kappa S(m)^2/V(m)$ 是该篇已付单位。另由 R1238.3 的全部网格点得到 $S_K\in p^2\mathbf Z_{(p)}$ 对 $4N+3\le K\le5N+3$ 无条件成立。

## 3. 原两 jet 在同一 $T$ 序列的两个窗口上读取

回到 $A_s=(5/6)_s(1/2)_s s!/((4/3)_s(3/2)_s^2)$。由逐个因子可见，随 $s$ 增长到 $5N+3$，$(5/6)_s$ 从 $s=k$ 起含 $p/6$；$(3/2)_s$ 从 $s=m$ 起含 $p/2$；$(1/2)_s$ 从 $s=m+1$ 起含 $p/2$；$(4/3)_s$ 从 $s=4N+3$ 起含 $2p/3$。这些区间内每个所列 Pochhammer 至多含一个 $p$ 因子，$s!$ 始终为单位。因此
$$
v_p(A_s)=
\begin{cases}
0 &0\le s\le N,\\
1 &k\le s<m,\\
-1&s=m,\\
0&m<s\le4N+2,\\
-1&4N+3\le s\le5N+3.
\end{cases}
$$
具体在 $m$ 写 $U_5=(5/6)_m/(p/6)$、$U_3=(3/2)_m/(p/2)$，两者是单位。于是
$$
pA_m=\frac{2U_5(1/2)_m m!}{3(4/3)_mU_3^2}\in\mathbf Z_{(p)}^\times.
$$
全部 $S_s$ 在 $s<m$ 整，$s=m$ 的 $A_mS_m$ 由 (1241.4) 整；$m<s\le4N+2$ 时两项的乘积在 $p\mathbf Z_{(p)}$。最后 $4N+3\le s\le5N+3$ 的每个一阶极均乘到已证的 $p^2$ 前缀，故乘积也在 $p\mathbf Z_{(p)}$。由原定义直接累加，遂有
$$
\boxed{\begin{aligned}
T_j&\equiv T_N &&(N\le j<m),\\
T_m-T_N&\equiv(pA_m)[F(m)-c]/3 &&\pmod p,\\
T_j&\equiv T_m &&(m\le j\le5N+3).
\end{aligned}}
\tag{1241.6}
$$
$pA_m$ 与 (1241.5) 的全部外因子为单位。故 $e=0$ 等价于 $T_m=T_N\pmod p$，再由 R1236.7 在该条件下读取原 $K_4$，准确得到
$$
\boxed{\displaystyle e=K_4=0\quad\Longleftrightarrow\quad
T_N=T_m=0\pmod p\quad\Longleftrightarrow\quad
T_j=0\pmod p\text{ 对全部 }N\le j\le5N+3.}
\tag{1241.7}
$$
这里的整个区间来自逐个真实的 $p$-整增量。自由下标三阶递推在该区间具有多个奇异移位，因而 (1241.7) 尚不产生原双零不可能的结论。本文没有越过 $z=5N+3$ 的二重分母零，也没有用阶段窗口替代任意大素数的证明。全文为纸面推导。

root全文独立核Saalschütz的balanced下参数和唯一p因子，逐因子modp²、分部求和号、首zero正则化1/3、beta所有分母窗口、pA_m单位及五段估值；无局部程序执行，未将连续零穿过奇异移位当普通初值。
