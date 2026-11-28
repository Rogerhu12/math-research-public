# R1238：原三角和内层的 Hermite 插值与同一第一 jet

日期：2026-11-28。**已证明。** [R1236](R1236-original-marked-jet-separated-triangular-source.md) (1236.7) 使用 $T_N=\sum_{s=0}^N A_s b_s$，此处始终保留同一个内层 $b_s=\sum_{r=0}^s B_r$。以下在 $\mathbf F_p$ 中取 $p=6N+5\ge41$，$k=N+1$、$\ell=2N+1$、$m=3N+2$。原第一 jet 的实际 Cauchy 源按 R1236.1 记为 $C(x)$。

## 1. 内层系数的完整 Cauchy 函数具有 $N$ 个二重零

令
$$
B_r=\frac{(1/3)_r^2(2/3)_r}{(7/6)_r^2 r!}\qquad (0\le r\le\ell),\qquad
F_B(z)=\sum_{r=0}^\ell\frac{B_r}{z-r}.
$$
各分母及全部 $B_r$ 都是单位。由于 $-\ell=2/3$、$N+7/6=1/3$，有
$$
B_r=(-1)^r\binom{\ell}{r}\frac{(r+7/6)_N^2}{(7/6)_N^2}.
$$
比较 $z=0,\ldots,\ell$ 的留数，且两端在无穷远趋零，得到
$$
\boxed{\displaystyle
F_B(z)=-\frac{\ell!}{(7/6)_N^2}\frac{(z+7/6)_N^2}{z^{\underline{\ell+1}}}.}
\tag{1238.1}
$$
下降阶乘 $z^{\underline t}=z(z-1)\cdots(z-t+1)$。负号来自 $\ell$ 奇。由于 $2N=\ell-1$，无穷远比较给 $\sum B_r=0$ 与 $\sum rB_r=-\ell!/(7/6)_N^2\ne0$。另外分子的根是 $4N+4,\ldots,5N+3$，也就是 $2/3,2/3+1,\ldots,2/3+N-1$；它们不在 $0,\ldots,\ell$，且均为二重根。

## 2. 同一前缀 Cauchy 函数的值和导数

对 $0\le s\le\ell$ 取 $b_s=\sum_{r=0}^s B_r$，所以 $b_0=1$、$b_\ell=0$。定义
$$
F(z)=\sum_{s=0}^{\ell-1}\frac{b_s}{z-s},\qquad
V(z)=z^{\underline\ell},\qquad
x_i=-1/3+i\ (0\le i\le N),\qquad
S(z)=\prod_{i=0}^N(z-x_i)=(z+7/6)_k.
$$
全部 $x_i$ 的整数代表位于 $4N+3,\ldots,5N+3$，与 $V$ 的根互不相交。逐项相减得
$$
F(z)-F(z-1)=F_B(z).
\tag{1238.2}
$$
确实左端末项在 $z=\ell$ 的留数是 $-b_{\ell-1}=B_\ell$。由于 $F_B(x_i)=F'_B(x_i)=0$ 对 $1\le i\le N$ 成立，存在 $c,d\in\mathbf F_p$ 使
$$
F(x_i)=c,\qquad F'(x_i)=d\qquad(0\le i\le N).
\tag{1238.3}
$$
这里 $d\ne0$。否则多项式 $V(F-c)$ 在每个 $x_i$ 都有二重零，至少 $2N+2$ 个零计重数；其次数不超过 $\ell=2N+1$。这迫使 $F=c$ 恒等，与 $F$ 在零点有留数 $b_0=1$ 矛盾。

## 3. 准确识别插值余项为原 $C$，包括完全确定的尺度

写 $H(z)=V(z)(F(z)-c)/S(z)$，则 $\deg H\le\ell-k=N$。由 (1238.3) 在每个 $x_i$ 微分，得 $H(x_i)=dV(x_i)/S'(x_i)$。因此 Lagrange 插值给
$$
F(z)-c=d\frac{S(z)^2}{V(z)}\sum_{i=0}^N\frac{w_i}{z-x_i},\qquad
w_i=\frac{V(x_i)}{S'(x_i)^2}.
\tag{1238.4}
$$
这些 $w_i$ 均非零，$S'(x_i)=(-1)^{N-i}i!(N-i)!$。在 $0\le i<N$，
$$
\frac{V(x_i+1)}{V(x_i)}=\frac{x_i+1}{x_i+1-\ell}=\frac{i+2/3}{i+4/3},\qquad
\frac{w_{i+1}}{w_i}=\frac{(i+5/6)^2(i+2/3)}{(i+1)^2(i+4/3)}.
$$
这逐项给 $w_i=w_0d_i$，其中 $d_i=(5/6)_i^2(2/3)_i/((4/3)_i(i!)^2)$ 正是 R1236.1 的实际分子，且 $C(x)=\sum_{i=0}^Nd_i/(i+x)$。因为 $z-x_i=z+1/3-i$，(1238.4) 的求和为 $-w_0 C(-z-1/3)$。在 $z=0$ 取留数，利用 $V'(0)=(\ell-1)!$、$C(-1/3)=3C_N/4$（R1236.3）与 $F$ 的留数 $1$，得到完整标量
$$
\boxed{\displaystyle
F(z)-c=\kappa\frac{S(z)^2}{V(z)}C(-z-1/3),\qquad
\kappa=-d w_0=\frac{4(\ell-1)!}{3C_N S(0)^2}\ne0.}
\tag{1238.5}
$$
此处 $C_N=(2/3)_N/N!$，$S(0)=(7/6)_k\ne0$。无穷远的常数也由同一恒等式确定：$S^2/V$ 首项为 $z$，$C(-z-1/3)$ 首项为 $-\sum_i d_i/z$，故 $c=\kappa\sum_i d_i$；不需要先假设 $c\ne0$。

现在取实际标记 $m=-1/2$。其整数代表 $3N+2$ 既不在 $V$ 的根 $0,\ldots,\ell-1$，也不在 $S$ 的根 $4N+3,\ldots,5N+3$。由 R1236.1 的 $C(1/6)=6M(1)$，得到
$$
\boxed{\displaystyle
F(m)-c=6\kappa\frac{S(m)^2}{V(m)}M(1),\qquad
e=0\quad\Longleftrightarrow\quad F(m)=c.}
\tag{1238.6}
$$
所以两个 jet 的条件已可在同一前缀 Cauchy 函数上读取：第一 jet 等价于 (1238.6)；在此条件下，第四 jet 等价于 R1236 的 $\sum_{s=0}^N A_s\operatorname{Res}_{z=s}F=0$。共同网格导数 $d$ 的单位性已由次数证明，不能把它转给 $F'(m)$ 或该有权短留数和。本篇没有解出两者是否可能同时消失。全程无数学程序执行。

root独立核完整F_B的留数比与根区、prefix差分末项、d单位的次数矛盾、Hermite/Lagrange权比、V′(0)和κ号及m点全部单位。未将共同导数d传给F′(m)或短留数和；无数学执行。
