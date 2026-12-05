# R939：同高度支撑误差、水平裁剪及最后小空间场的直径传递

**已证明（条件定理）。** 本文给出下述明确输入到输出的估计，不声称现有初态已满足尚待验证的支撑上界。特别不把旧逐片 BPoly 的正曲率当成跨缝的全局凸性。适用对象可以是新的共同有理二阶节点初态。

## 1. 同高度的真实凸截面

设 $K,L\subset\mathbb R^2$ 是具有内部的紧凸体，支撑函数分别为 $h_K,h_L$。若
$$
\sup_{|n|=1}|h_K(n)-h_L(n)|\le\delta ,
$$
则 $d_H(\partial K,\partial L)\le\delta$。

证明：支撑半空间表示先给 $d_H(K,L)\le\delta$。对 $x\in\partial K$，若 $x\notin\operatorname{int}L$，其到 $\partial L$ 的距离就是到 $L$ 的距离（边界情形为零），故不超过 $\delta$。若 $x\in\operatorname{int}L$，选 $K$ 在 $x$ 的一个支撑单位法向 $n$。沿 $x+tn$ 首次离开 $L$ 的时刻 $t_*>0$ 满足
$$
t_*\le h_L(n)-x\cdot n=h_L(n)-h_K(n)\le\delta .
$$
交换 $K,L$ 即得结论。逐高度应用时，配对点的竖直坐标相同。

这里要求的是两个真实凸体。旧角向多项式若 $h'$ 在节点有负跳，逐片 $h+h''>0$ 本身不能保证分布意义的曲率测度非负。另一种合法用法是只证明新支撑 $h_{\rm new}$ 凸，并用旧多项式的数值上界加上严格的 $C^0$ 差来界定新支撑；这不需要旧对象凸。

## 2. 实际水平裁剪在同一高度不扩大距离

固定 $B>0$、$|z|<B$，置 $A=\sqrt{B^2-z^2}$，$r=|x|/A$。令 $0<w<1$，
$$
k_w(s)=\frac{15}{16w}(1-(s/w)^2)^2\,1_{|s|\le w},\qquad
G_w(t)=\int (t-s)_+k_w(s)\,ds ,
$$
并定义
$$
t=\frac{r-1}{r+1},\quad
M(r)=1+(1+r)G_w(t),\quad
P_z(x)=\frac{x}{M(|x|/A)}.
$$
这正是脚本 \`r939_apply_the_positive_polar_gauge_diameter_bound_to_an_actual_cartesian_six_jet_before_releasing_the_upper_spindle_height.py\`（blob **50f6be1d29d2fe59a2ab6bca3001c8f6f3398f34**）的水平位置公式。

核非负、积分为一、均值零；凸性/Jensen 给 $G_w(t)\ge t_+$，从而 $M(r)\ge\max(1,r)$。直接微分得
$$
M'=G_w(t)+\frac{2G_w'(t)}{1+r},\qquad
M''=\frac{4G_w''(t)}{(1+r)^3}\ge0 .
$$
在下侧恒等区 $M'=0,M=1$，上侧饱和区 $M'=1,M=r$。因此 $0\le M'\le1$。又
$$
(M-rM')'=-rM''\le0
$$
且其两端值为一和零，故 $0\le M-rM'\le1$。映射 $P_z$ 的切向与径向特征值分别为
$$
\frac1M,\qquad \frac{M-rM'}{M^2},
$$
均在 $[0,1]$ 中。原点附近为恒等映射，沿任意线段积分导数即证
$$
|P_z(x)-P_z(y)|\le |x-y| .
$$
同时 $|P_z(x)|\le A$。故裁剪后每个三维点都在闭球 $\overline B_B(0)$ 内。

这是**同一高度**上的估计；没有声称整个三维裁剪对改变高度的点是非扩张的，也没有把外侧径向饱和误称为环境微分同胚。

## 3. 最后小空间场

设 $V:\mathbb R^3\to\mathbb R^3$ 为 $C^1$，在 $\mathbb R^3\setminus B_B(0)$ 为零，且 $\|DV\|_\infty\le L<1$。则 $T=\operatorname{Id}+V$ 是全局 $C^1$ 微分同胚，
$$
(1-L)|X-Y|\le|T(X)-T(Y)|\le(1+L)|X-Y| .
$$
证明：下界给单射。对任意 $Y$，$X\mapsto Y-V(X)$ 是完备空间上的压缩映射，故有唯一不动点，给满射；$I+DV$ 可逆，逆函数定理给正则性。外球点被逐点固定，单射和满射遂给
$$
T(\overline B_B(0))=\overline B_B(0).
$$
因此新初态只要真正经过上述裁剪、之后仅有此空间场，就仍有 $D\le2B$；不必把破缝的旧初态当作 $C^2$ 对象来传递这个粗直径界。

若两个真实凸截面族在相同高度的支撑差至多 $\delta$，裁剪后再作用同一 $T$，它们的三维像的 Hausdorff 距离至多 $(1+L)\delta$。其直径之差至多 $2(1+L)\delta$。此处的 Hausdorff 配对不宣称材料坐标配对；直径不依赖材料登记。

## 4. 可提高粗直径界的径向上包络

更具体设 $V(X)=\chi((B-|X|)/b)\,U(X)$，$b>0$，
$$
\chi(t)=\begin{cases}0&t\le0,\\t^3(10-15t+6t^2)&0<t<1,\\1&t\ge1,\end{cases}
\qquad \|U\|_\infty\le C .
$$
则
$$
|T(X)|\le f(|X|),\quad
f(\rho)=\rho+C\chi((B-\rho)/b).
$$
因 $0\le\chi'\le15/8$，若 $15C/(8b)<1$，则 $f$ 严格递增。所以**一旦另行证明完整裁剪前或裁剪后物像的半径不超过 $a\le B$**，就得到
$$
D\le2\left[a+C\chi\!\left(\frac{B-a}{b}\right)\right].
$$
若输入界在裁剪前，裁剪不增每个点的模，故同样有效。

2026-12-05 的精确有理控制审计 run **47561463915** 使用实际保留的最后场，得到 $C<0.000724084$、$L<0.042473<1$；实际二进制参数为保留数组中的 $B$（约 $1.785$）及 $b$（约 $0.095$）。完整有理数在下述工件报告中。以 $a=1.781$ 为**待证前提**，所得半径上界约为 $1.7810005069407964$。这个条件数值不是初态半径证书；不得将它写成已证 $D$。

## 5. 全高度支撑包围可降为有限角度的一维证明

设新初态每个高度 $z$ 的真实凸截面为 $K_z$。选 $N\ge3$ 个等距法向 $n_j$。若对完整高度域逐点证明
$$
h_{K_z}(n_j)\le H(z)\qquad(j=0,\ldots,N-1),
$$
则
$$
\sup_{x\in K_z}|x|\le H(z)/\cos(\pi/N).
$$
因为对任意非零 $x$，有一个 $n_j$ 与 $x$ 的夹角不超过 $\pi/N$，所以 $|x|\cos(\pi/N)\le x\cdot n_j\le H(z)$。特别若
$$
H(z)\le\sqrt{a_0^2-z^2}
$$
在全高度成立，则整个三维体的半径至多 $a_0/\cos(\pi/N)$。这是支撑半空间的包围，不需要评估支撑的角导数，也不把有限高度采样当成证明。每个角度仍须对所有高度用完整分段多项式、区间或其他严格方法界定。

## 6. 当前范围与可复现记录

控制审计源 blob **3940949aa8cb081a5bc374d63cc38992960f3f2e**，配置 blob **2e06950a6993e69cf58796d23ed640f43663ba10**；配置路径 \`computations/20261205-ten-retained-initial-definitions-and-exact-cartesian-control-bounds.json\`。run **47561463915**、job **145803463349**。报告 \`initial-control-audit.json\` 为 **28829 B**，SHA-256 **1cf187d3ea1c08af7547c605d9e7ba44d2eaac0e083d679fd8e765f8f12dc343**；工件 **15950078524**，**5214 B**，SHA-256 **0ced60eb20c5fd230eee2c23781f8906a50ccf73645baec5c0a4be722fec4842**。

该审计读十个保留定义，未作几何评值、材料逆、拟合、图或 PDE。它证明指定旧笛卡尔场为零及最后场的全域微分界；新共享节点初态的凸性、全高度支撑上界、完整 $C^2$ 嵌入与 reach 仍须分别建立，不能由控制审计代替。
