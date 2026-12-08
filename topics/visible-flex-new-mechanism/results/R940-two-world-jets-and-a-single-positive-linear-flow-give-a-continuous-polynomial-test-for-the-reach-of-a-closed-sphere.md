# 用原始世界二阶导数检验闭球面整段法管

设 $F:S^2\to\mathbb R^3$ 是连通闭面的 $C^2$ 浸入，有一致单位法向 $N$。选定一个世界中心 $O$、对称正定矩阵 $A$ 和半径 $r>0$。$g$ 是第一基本形式，$b_{ij}=N\cdot F_{ij}$ 是第二基本形式。全域下列**非严格**条件已足以推出 $F$ 是嵌入且 $\operatorname{reach}F(S^2)\ge r$：

$$
g+rb\succeq0,\qquad g-rb\succeq0,\qquad N\cdot A(F-O-rN)\ge0 .
$$

这是[原正线性流定理](R940-one-positive-linear-ray-field-and-the-focal-bound-can-certify-all-nonlocal-offsets-of-a-closed-sphere.md)在偏层端点允许取等的版本，也是[固定腰带边缘定理](R940-the-fixed-material-waist-has-a-strict-free-annular-neighborhood-even-when-the-distant-tube-constraints-are-active.md)所用的全域证书。$A$ 可以为一般正定矩阵，三个坐标反射都保留时可选正对角矩阵。它只用于世界空间法管。

## 每条流线上的各偏层

对 $F_t=F+tN$，形算子 $S$ 满足 $|\kappa_i|\le1/r$，所以 $dF_t=dF(I-tS)$ 在 $-r<t<r$ 处为秩二，且法向仍取 $N$。同时

$$
N\cdot A(F_t-O)\ge(r+t)N\cdot AN\ge(r+t)\lambda_{\min}(A)>0 .
$$

特别 $F_t$ 不经过 $O$。映射 $(\omega,h)\mapsto O+e^{hA}\omega$ 是 $S^2\times\mathbb R$ 到 $\mathbb R^3\setminus\{O\}$ 的光滑全局坐标。每个非零向量在该流上的模长严格从零增至无穷，交单位球的唯一时间由隐函数定理光滑决定。记 $\pi$ 为此坐标的第一分量。横截性使 $\pi\circ F_t$ 成为局部微分同胚；紧性给覆盖，连通性及 $S^2$ 单连通给单叶。固定 $\omega$，可逐层唯一写出

$$
F_t(p_t)=O+e^{h(t,\omega)A}\omega .
$$

逆映射在开偏层中对 $t,\omega$ 为 $C^1$。微分并点乘该层的 $N(p_t)$，得到 $1=\partial_t h\,N(p_t)\cdot A(F_t(p_t)-O)$。因此在每一条流线上，正、负全部偏层严格按 $t$ 排列。这个结论同时排除了不同层之间和同层内部的交点。任意距离表面 $<r$ 的空间点存在最短足，最短位移垂直于该足的切面，故为某个 $tN$，$|t|<r$。全偏层参数化的单射性给足的唯一性。取 $t=0$ 也给原面的嵌入性。

## 可从二阶导数直接计算的符号

对每个无退化坐标片，输入 $F,U=F_u,V=F_v,F_{uu},F_{uv},F_{vv}$。令 $n=U\times V$，$G_{ij}=F_i\cdot F_j$，$h=\det G=n\cdot n$，$B_{ij}=n\cdot F_{ij}$。法号 $\eta=\pm1$ 满足 $N=\eta n/\sqrt h$，在每个有向坐标片上固定。只需逐片封住

$$
h>0,\qquad h^2G-r^2B\,\operatorname{adj}(G)\,B\succeq0,
$$

$$
L=\eta n\cdot A(F-O)\ge0,\quad q=n\cdot A n,\quad hL^2-r^2q^2\ge0 .
$$

第一矩阵等价于 $G-r^2 bG^{-1}b\succeq0$，由 $G$ 的正定平方根做合同变换后即为 $1-r^2\kappa_i^2\ge0$。后一组标量还原 $\sqrt h L\ge rq$；$q>0$ 由 $A\succ0$ 和 $h>0$ 推出。矩阵取两个对角元及行列式，或取迹及行列式，均可检验半正定。另一套较低次数的全标量焦条件令 $T=\mathrm{tr}(\operatorname{adj}(G)B)$、$U_0=h^2+r^2\det B$，可直接写成

$$
4h^3-r^2T^2\ge0,\qquad U_0\ge0,\qquad U_0^2-r^2hT^2\ge0.
$$

它们分别来自 $2\pm r\,\mathrm{tr}S$ 和 $1\pm r\,\mathrm{tr}S+r^2\det S$ 的两号非负性。所有量不含单位法向的开方或倒数。局部减去 $F_{ij}$ 的任何已知切向分量都不改变 $B$。若还需初径上界 $d$，另证 $4|F-C|^2\le d^2$ 即可，$C$ 可与流心 $O$ 不同。最终比较实取的 $r$ 与 $d/10$，活动面片依其原保护座和[面片法管引理](R940-the-moving-panel-retains-its-normal-tube-at-smaller-radii-and-its-removed-volume-detects-unmarked-change.md)单独接入。

真多项式坐标片上的显示量均为多项式，能够按所有真实结点分胞验证。Bernstein 系数全非负是充分判据，存在零点时可分因子或作严格代数符号判定。超越的硬腰、指数流或非多项式图必须对其自身和前两阶导使用有向余项；极点使用秩二的 Cartesian 片。证明只需全域 $h>0$、$A\succ0$ 和上述非负门，实际数值证书可取正余量便于有限验证。有限采样和网面朝向不等价于这些全域结论。时间族可用各时自己的 $A,O$，并须覆盖全部真实时间。

## 关联一阶 Bernstein 数据与二阶包络

也可在一个具有同一组非负求和为一的权重的叶片上同时包位移和切变。先将参考切框正交归一，记 $T=(T_1,T_2)$、$N_0$，$p=F-F_*$。设切向改变量的切面矩阵为 $C$，法分量为 $\beta$。写 $a=\sup\|C\|_{\rm op}<1$、$b=\sup|\beta|$、$u=b/(1-a)$。$v_a=-T\beta$ 是法向的线性预测，而真实法向以 $-(I+C)^{-1}\beta$ 的相应切分量正规化。行列约定取转置并不改变以下范数。由 Neumann 级数和单位化，

$$
|N-N_0|\le u,\qquad |N-N_0-v_a|\le au+u^2/2 .
$$

记 $s_*=N_0\cdot A(F_*-O-rN_0)$、$h_*=A(F_*-O)-2rAN_0$。若 $p_i,\beta_i$ 是实际同一组 Bernstein 权下的控制值，$v_i=-T\beta_i$，则

$$
s(F,N)\ge \min_i\bigl[s_*+N_0\cdot A p_i+h_*\cdot v_i\bigr]
-|h_*|(au+u^2/2)-\|A\|\,\bigl[u\max_i|p_i|+ru^2\bigr].
$$

这是把同一控制指标内的相关性保留到一阶，再包住 $h_*\cdot(N-N_0-v_a)$、$(N-N_0)\cdot A p$ 和 $-r(N-N_0)\cdot A(N-N_0)$ 的结果。不同次数可先精确升阶至同一基。若控制点来自独立区间，必须另付相关误差或使用直积包络。

一旦已在连续域证明 $2|F-C|\le d$ 与整管半径 $r$，有界分量含于 $B(C,d/2)$，又含每个开内切球 $B(F-rN,r)$。故 $2|F-rN-C|+2r\le d$ 是这些结论的推论。若只给实际点对直径，仍可推出任意两内球中心之距加 $2r$ 不超过该直径。活动面片的保护座、跨区隔离与最终可见性按原引理保留。

通用核 [连续证书多项式](../scripts/r940_expose_polynomial_quadratic_jet_fields_for_a_continuous_closed_sphere_reach_certificate.py) 提供 `positive_matrix_minors(A)` 及 `continuous_reach_polynomials(jets,normal_sign,radius,A,center,diameter=None,diameter_center=None)`。六喷排列为 $(F,F_u,F_v,F_{uu},F_{uv},F_{vv})$，每个向量为三个标量对象。输出按实际多项式/有向区间运算，使用者负责逐真实坐标胞封住所有符号与接缝一致性。
