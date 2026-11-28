# R1243：原标记序列的完整末区、首个单位增量与 $p-1$ 端点

日期：2026-11-28。**已证明。** 沿 [R1241](R1241-original-second-resonance-and-marked-jet-plateaux.md)，$p=6N+5\ge41$、$k=N+1$、$\ell=2N+1$、$m=3N+2$。$A_r,B_r,S_r=\sum_{i=0}^rB_i,T_j=\sum_{r=0}^jA_rS_r$ 是 [R1236](R1236-original-marked-jet-separated-triangular-source.md) 的字面有理数。$F_B,F,c$ 是 [R1238](R1238-original-prefix-Hermite-interpolation-and-first-jet.md) 的有限域有理函数及共同网格值。令 $y_j=-k+j$（$0\le j\le N$），其整数代表依次为 $5N+4,\ldots,p-1$。

## 1. 归一因子怎样穿过每个整数零极

下面的比较均在 $0,\ldots,p-1$ 上，只在 $r<p-1$ 时向后一步。设有理函数 $H(z)$ 的移位比为若干 $(z+a)^{e_a}$ 的乘积，字面数列的比值用同一个有理式。设 $h_r$ 是 $H(z)$ 在 $z=r$ 的首个非零 Laurent 系数，次数为 $d_r$，即 $H(r+t)=h_rt^{d_r}+\cdots$。当 $r+a$ 是 $p$ 单位，这个移位因子的约化在两种比值中一致；当 $r+a=c_ap$、$c_a$ 是 $p$ 单位，有理函数首项按 $t^{e_a}$ 平移，而字面比值含 $(c_ap)^{e_a}$。因此在消去实际的 $p$ 幂后，字面首单位与 $h_r$ 的比，从 $r$ 到 $r+1$ 额外乘 $\prod_{r+a=c_ap}c_a^{e_a}$。这一比较只用逐因子移位及有理函数的 Laurent 首项；在整点不分别评价有极的分子或消去未计算的 $0\cdot\infty$。

先取 $H=F_B$，其比值是 R1241 的 $\beta=(z+1/3)^2(z+2/3)/((z+7/6)^2(z+1))$。在 $0,\ldots,\ell$，$d_r=-1$、$h_r=\bar B_r$；此时字面赋值为 $d_r+1$。从 $\ell$ 到 $\ell+1$，因 $\ell+2/3=p/3$，消去 $p$ 后的比例是 $1/3$（R1241.3）。其后从 $4N+3$ 到 $4N+4$，两次出现的分子因子实际为 $4N+3+1/3=2p/3$，故该比例再乘 $(2/3)^2$，而 $d_r$ 从 $0$ 变为 $2$。从 $5N+3$ 到 $5N+4$，两次出现的分母为 $5N+3+7/6=5p/6$，故比例再除以 $(5/6)^2$，$d_r$ 回到零。直到 $p-1$ 无别的零极。于是
$$
\boxed{\displaystyle B_{y_j}/p\equiv\frac{16}{75} F_B(y_j),\qquad
S_{y_j}/p\equiv\frac{16}{75}[F(y_j)-c]\pmod p.}
\tag{1243.1}
$$
此处下标 $y_j$ 取其整数代表。第二式从 $S_{5N+3}\in p^2\mathbf Z_{(p)}$、$F(5N+3)=c$ 出发，使用 $F(y)-F(y-1)=F_B(y)$ 逐项累加。每个末区 $F_B(y_j)$ 都是单位，而 $F(y_j)-c$ 是其前缀，不能据此一律断言为单位。

## 2. 原外权的全部有理留数尺度

记 $a_0=(\ell+1)!/[2(3/2)_\ell]$，在 $\mathbf F_p(z)$ 中定义
$$
\mathcal A(z)=a_0\frac{(z+3/2)_\ell}{(z+1/2)(z+1)_{\ell+1}}.
$$
$\mathcal A(0)=1$，其移位比为 R1240 的
$$
\alpha(z)=\frac{(z+5/6)(z+1/2)(z+1)}{(z+4/3)(z+3/2)^2}.
$$
$\mathcal A$ 的简单零点是 $k,\ldots,m-1$；其简单极点是 $m$ 以及 $4N+3,\ldots,p-1$。在 $0\le s\le N$，原有 $\bar A_s=\mathcal A(s)$。其余区间的实际赋值也逐个等于 $\mathcal A$ 在对应点的阶（即 $1,-1,0,-1$，次序见 R1241 §3）。应用 §1 的逐因子比较：

- 从 $N$ 到 $k$，$N+5/6=p/6$，比例从 $1$ 变为 $1/6$。
- 从 $m-1$ 到 $m$，$(m-1)+3/2=p/2$ 是二次分母，比例变为 $(1/6)/(1/2)^2=2/3$。
- 从 $m$ 到 $m+1$，$m+1/2=p/2$ 是一次分子，比例变为 $1/3$。
- 从 $4N+2$ 到 $4N+3$，$(4N+2)+4/3=2p/3$ 是一次分母，比例变为 $(1/3)/(2/3)=1/2$，并保持到 $p-1$。

在简单极点，Laurent 首系数恰为普通留数。于是
$$
\boxed{\displaystyle pA_m\equiv\frac23\operatorname{Res}_{m}\mathcal A,
\qquad pA_s\equiv\frac12\operatorname{Res}_{s}\mathcal A
\quad (4N+3\le s\le p-1).}
\tag{1243.2}
$$
这里以及以下 $\operatorname{Res}_{s}H$ 指 $H(z)dz$ 的留数。两种单位比例有别。

## 3. 末区首跳、完整端点与尚存的抵消

设 $D=(\operatorname{Res}_{m}\mathcal A)[F(m)-c]$。R1241.6 与 (1243.2) 给
$$
T_m-T_N\equiv(2/9)D.
\tag{1243.3}
$$
对每个末区点 $y$，$A_yS_y$ 在 $\mathbf Z_{(p)}$ 中，其模 $p$ 值为 $(8/75)(\operatorname{Res}_{y}\mathcal A)[F(y)-c]$。特别 $F(y_0)-c=F_B(y_0)$，R1238.1 给
$$
F_B(y_0)=-\frac{\ell!(N!)^2}{(7/6)_N^2(1/2)_{\ell+1}}\ne0.
$$
这里 $y_0=-k=-1/6$，下降积先为 $(1/6)_{\ell+1}$，反序且 $\ell+1$ 偶给 $(1/2)_{\ell+1}$；所有因子单位。由 R1241 的 $T_{5N+3}=T_m\pmod p$，立得
$$
\boxed{\displaystyle T_{5N+4}-T_m\equiv\frac{8}{75}
(\operatorname{Res}_{y_0}\mathcal A) F_B(y_0)\ne0\pmod p.}
\tag{1243.4}
$$

为读整个末区，取 $\mathcal A(z)(F(z)-c)dz$。在 $0,\ldots,N$ 的留数之和为 $\sum_{s=0}^N\bar A_s\bar S_s=T_N\bmod p$；在 $k,\ldots,\ell-1$ 的 $F$ 潜在极由 $\mathcal A$ 的零消去。在 $4N+3,\ldots,5N+3$，$F(z)-c$ 的零消去 $\mathcal A$ 的极。$m$ 的留数为 $D$；最后还有且只有每个 $y_j$ 的留数 $(\operatorname{Res}_{y_j}\mathcal A)(F(y_j)-c)$。在无穷远 $\mathcal A=O(z^{-2})$，$F-c=O(1)$，留数为零。故有限部分分式的 $z^{-1}$ 系数给
$$
\sum_{j=0}^N (\operatorname{Res}_{y_j}\mathcal A)(F(y_j)-c)=-T_N-D.
$$
于是用 (1243.3) 完整消去 $D$，得到
$$
\begin{aligned}
T_{p-1}&\equiv T_N+(2/9)D+(8/75)(-T_N-D)\\
&=\boxed{\displaystyle \frac{28}{75}T_N+\frac{13}{25}T_m}\pmod p.
\end{aligned}
\tag{1243.5}
$$
若原两 jet 同时为零，R1241.7 遂使 $T_{p-1}=0\pmod p$，而 (1243.4) 同时强迫 $T_{5N+4}\ne0\pmod p$。两者的下标相差 $N$，末区其余增量仍可能抵消首跳；本文没有假定全部末区点消失，亦没有据此断言共同零排除。全文为纸面证明。

root逐因子核F_B/Acal的字面p斜率与Laurent阶，16/75、两种pA留数比例、首跳反序及无穷远全部极点；终点28/75、13/25完整保。无数学程序，不把首跳单位代末区不抵消。
