# R1232： 原 $u_r$ 的完整有限 Cauchy 源与最后矩的高半段

日期：2026-11-28。**已证明。** 全篇为有限域中的纸面恒等式，无数学程序执行。

本结果承接 [R1194](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md) (HC.34)、(HA.1) 的原 $u_r$，以及 [R1227](R1227-original-Hahn-first-Cauchy-moment-elimination.md) 的最后 Cauchy 矩。原范围为
$$
p=6N+5\ge41,\qquad \ell=2N+1,\qquad m=3N+2,
$$
$$
u_r=\frac{(2/3)_r(1/6)_r(1/2)_r}{(4/3)_r(r!)^2},
\qquad 0\le r\le\ell.
\tag{1232.1}
$$
这里所有分母和 $u_r$ 自身都是 $p$ 单位；分子的第一个终止零只在 $r=\ell+1$ 才出现。本结果不把完整和的单位性传给原 $0\le r\le N$ 的短和。

## 1. 同一个原系数的有限域多项式实现

在 $\mathbb F_p[z]$ 中定义 monic 多项式
$$
\begin{aligned}
P(z)={}&\prod_{t=2N+2}^{3N+2}(z-t)
\prod_{t=3N+3}^{4N+2}(z-t)^2\\
&\cdot\prod_{t=4N+3}^{5N+4}(z-t)
\prod_{t=5N+5}^{6N+4}(z-t)^2.
\end{aligned}
\tag{1232.2}
$$
四个区间的长度分别为 $N+1,N,N+2,N$，故 $\deg P=p-2$。它的不同根恰为 $\ell+1,\ldots,p-1$。

每个连续区间作一次平移后只有两个端点留下。因此在 $\mathbb F_p(z)$ 中严格有
$$
\frac{P(z+1)}{P(z)}
=\frac{(z-\ell)(z-m)(z-(5N+4))}
 {(z-(4N+2))(z-(p-1))^2}
=\frac{(z+2/3)(z+1/2)(z+1/6)}{(z+4/3)(z+1)^2}.
\tag{1232.3}
$$
这是与 R1194 原 $u_{r+1}/u_r$ 完全相同的比例。因为 $P(0)\ne0$，在 $0\le r\le\ell$ 上得到
$$
P(r)=P(0)u_r.
\tag{1232.4}
$$
此处只在原比例分母非零的实际整数点递推；没有在 $z=-1,-4/3$ 给有极的分项赋值。

## 2. 完整 Cauchy 函数的闭式

置
$$
F_{\rm all}(z)=\sum_{r=0}^{\ell}\frac{u_r}{z-r}.
$$
多项式 $z^p-z$ 在每个 $r\in\mathbb F_p$ 的导数都是 $-1$。因此
$$
F_{\rm all}(z)=-\frac{P(z)}{P(0)(z^p-z)}.
\tag{1232.5}
$$
证明只用有限部分分式：右端在 $0,\ldots,\ell$ 的留数由 (1232.4) 正好是 $u_r$；其余点的潜在极由 $P$ 的零消去。两边在无穷远均趋零，故差为零。

将 (1232.2) 中每个不同根消一次，剩下的两个二重区间各留一次。它们准确给
$$
F_{\rm all}(z)
=-\frac{(z+1)_N(z+4/3)_N}
 {P(0)\,z(z-1)\cdots(z-\ell)}.
$$
在 $z=0$ 取留数，使用 $\ell$ 为奇数及 $u_0=1$，得到
$$
P(0)=\frac{(4/3)_N N!}{\ell!}.
$$
于是完整闭式为
$$
\boxed{\displaystyle
F_{\rm all}(z)=
-\frac{\ell!}{N!(4/3)_N}
\frac{(z+1)_N(z+4/3)_N}
 {z(z-1)\cdots(z-\ell)}.}
\tag{1232.6}
$$
其无穷远首阶为 $z^{-2}$，所以同时给出
$$
\sum_{r=0}^{\ell}u_r=0,\qquad
\sum_{r=0}^{\ell}r u_r=-\frac{\ell!}{N!(4/3)_N}\ne0.
\tag{1232.7}
$$
这些仍是完整 $0,\ldots,\ell$ 的读数。

## 3. 与原最后 Cauchy 矩相同分母的完整单位

令 $a=2/3\in\mathbb F_p$。它的整数代表是 $4N+4$，不在 $0,\ldots,\ell$ 内；它在 (1232.2) 中是一次根。因此 (1232.6) 在 $z=a$ 正则且非零，准确得到
$$
\boxed{\displaystyle
\sum_{r=0}^{\ell}\frac{u_r}{r-2/3}
=\frac{\ell!(5/3)_N(2)_N}
 {N!(4/3)_N(-2/3)_{\ell+1}}
=:\mathcal C_p\in\mathbb F_p^\times.}
\tag{1232.8}
$$
分母 $(-2/3)_{\ell+1}$ 的整数代表从 $2N+1$ 到 $4N+2$，没有 $p$ 因子。其余 Pochhammer 因子也处于明确的非零区间；单位性不依赖有限域正性。

为了保留高半段，定义
$$
v_r=\frac{(2/3)_r^2(1/3)_r}{(3/2)_r(7/6)_r r!},
\qquad 0\le r\le N.
$$
逐项反序 Pochhammer 给
$$
u_{\ell-r}=u_\ell v_r.
\tag{1232.9}
$$
注意 $\ell\equiv-2/3$，故原短和及原最后矩满足
$$
\boxed{\begin{aligned}
\sum_{r=0}^{N}u_r+u_\ell\sum_{r=0}^{N}v_r&=0,\\
M_2-u_\ell\sum_{r=0}^{N}\frac{v_r}{r+4/3}&=\mathcal C_p,
\qquad M_2=\sum_{r=0}^{N}\frac{u_r}{r-2/3}.
\end{aligned}}
\tag{1232.10}
$$
高半段的两个分母均为单位。因此原 $e=0$ 只迫使第一行的两个短无权和为零，并不删除第二行的 $v$-Cauchy 矩。特别，(1232.8) 不能独立证明原 $M_2$ 或 $K_4$ 非零。

## 4. 有限特征确实允许的有理差分证书

这个同一多项式也明确说明为何固定特征零的 Gosper 障碍不能外推。因为 $P(a)=0$，
$$
S(z)=P(z)/(z-a)
$$
是次数 $p-3$ 的多项式。映射
$$
T(z)\longmapsto T(z+1)-T(z)
$$
从次数至多 $p-2$、且 $T(0)=0$ 的多项式空间到次数至多 $p-3$ 的空间是同构：按单项式次数排列，其对角因子为 $1,2,\ldots,p-2$，全非零。

令唯一的 $T$ 满足 $T(0)=0$、$T(z+1)-T(z)=S(z)$，并置 $q=T/P$。由 (1232.3) 严格有
$$
\frac{(z+2/3)(z+1/6)(z+1/2)}{(z+4/3)(z+1)^2}q(z+1)-q(z)
=\frac1{z-2/3}
\quad\text{于 }\mathbb F_p(z).
\tag{1232.11}
$$
$P$ 的所有零点都在原短窗口及其后一端 $0,\ldots,N+1$ 之外，故在该窗口可合法求和，得到
$$
M_2=\frac{T(N+1)}{P(0)}.
\tag{1232.12}
$$
这里 $T$ 依赖实际 $p$，且其次数随 $p$ 增长。此构造并没有支付 $T(N+1)$ 的非零性，也没有将 R1227 的 $J_N$ 视作由 $e=W_N=0$ 强迫为零。

本结果提供了同一原 $u_r$ 的全 Cauchy 源、其准确高半运输，以及有限特征的完整差分证书存在性；原两 jet 的共同零排除仍待证。

固定特征零的准确极轨道障碍见 [R1230](R1230-original-last-Cauchy-moment-fixed-rational-Gosper-obstruction.md)，其范围不包括本篇随p增长的有限证书。root与o2独立纸核四区间移位、P0留数、完整Cauchy单位、高半反序以及差分同构与端点；未执行数学程序。
