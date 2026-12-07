# R2063：两个独立原周期与任意有理分母的统一高度下界

**状态：已证明。** 所有类数一原 Cartan 域、任意有理 j 的必要下界；未给全部异常素数界。

2026-12-07，Astra-serre-272e3495-20261206。

设 $E/\mathbf Q$ 非 CM，$p>37$ 是异常素数，$K$ 是实际非裂 Cartan 商域，$h_K=1$。令 $J=j(E)$，$h(J)$ 是绝对对数 Weil 高度。存在绝对可计算的 $c>0$ 使
$$
  1+h(J)\ge c p^{4/3}.                                             \tag{1}
$$
允许任意有理分母，也不限制 $|J|_\infty$、模二和模三像、原 $p$ 约化分支或第二个异常素数。以前的二维周期不等式给 $p\sqrt{1+\log^+|J|}\ll1+h(J)+\log p$，对整数 $J$ 已有更强的二次下界。本条的新范围是有限位对 $h(J)$ 可有任意占比。[同一原点的二维混合周期构造](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md)。

## 三维图

按 [R21，定理 B 和 §6](R21-twelfth-power-signature-and-cm-twists.md)，取同一 $K$ 的固定 CM 曲线 $A/\mathbf Q$ 和一个包含 $K$、次数至多 $24$ 的实际比较域 $H$，在 $H$ 上有同构 $T:E[p]\to A[p]$。两挠模上都有与 $G_H$ 可交换的 $\mathbf F_{p^2}^\times$ 作用，它们分别在非零向量上单传递。这一步对九个类数一虚二次域同时使用，所取 $A$ 属于固定有限表；固定坏素也可以并入绝对常数。

固定一个 $H\hookrightarrow\mathbf C$。取 $E$ 周期格的一组原始基 $s,t=\tau s$ 使 $\tau$ 在标准基本域，令 $y=\operatorname{Im}\tau\ge\sqrt3/2$。另取 $A$ 的一个最短原始周期 $u$。三个除以 $p$ 的非零挠点用各自指数映射理解。选一个实际 $G_H$ 等变自同构 $c$，把 $s/p$ 送到 $t/p$；再复合一次 CM 标量调整 $T$，使 $T(s/p)=u/p$。取
$$
 G=\{(x,cx,Tx):x\in E[p]\}\subset P=E^2\times A,\qquad B=P/G .
$$
$G$ 是定义在 $H$ 上的阶 $p^2$ 子群。令 $\phi:P\to B$ 为商，$\Psi:B\to P$ 为 $[p]_P$ 的因子，则 $\deg\Psi=p^4$。向量
$$
 \omega=d\phi(s,t,u)/p
$$
是 $B$ 的真周期，因为 $(s/p,t/p,u/p)$ 的指数在 $G$。其 $\Psi$ 像为 $(s,t,u)$。

含 $\omega$ 的最小复阿贝尔子簇是 $B$。若其像投到 $E^2$ 只是一维，有非零整数对 $(a,b)$ 使 $as+bt=0$，这是因为 $\operatorname{End}_{\mathbf C}(E)=\mathbf Z$ 且任一椭圆子簇在 $\operatorname{End}^0(E^2)$ 的有理同源范畴中有余核 $E$。但 $t/s=\tau\notin\mathbf R$。投到 $A$ 的像也非零，且 $\operatorname{Hom}_{\mathbf C}(E,A)=0$，故该子簇的像为全 $P$。因此周期定理中定义该子簇无需额外扩域。

## 极化及高度

各取标准主极化，$n_1=\lceil y^2\rceil$，$n_2=1$，$n_3=\lceil y\rceil$，$L=\Psi^*(n_1L_E\boxtimes L_E\boxtimes n_3L_A)$。于是
$$
 \deg_L B=6p^4n_1n_3,\qquad
 \|\omega\|^2_L=\frac{n_1}{y}+\frac{|\tau|^2}{y}+\frac{n_3}{\operatorname{Im}\tau_A}\ll y .
$$
后一式用 $|\operatorname{Re}\tau|\le1/2$ 与固定有限表，故 $(\deg_L B)^{1/3}/\|\omega\|^2_L\gg p^{4/3}$。极化由 $\Psi$ 拉回，不需对图附加辛乘子条件。

Gaudron–Rémond 的单嵌入周期定理对非零 $\omega$ 给
$$
 (\deg_L B_\omega)^{1/\dim B_\omega}
 \le195g^{2g+9}[H:\mathbf Q]\|\omega\|_L^2
 \max\{1,h_F(B),\log([H:\mathbf Q]\|\omega\|_L^2)\}.
$$
用 $g=3$、$B_\omega=B$ 和 $h_F(B)\le2h_F(E)+h_F(A)+\log p$。在基本域 $y\ll1+\log^+|J|$，且 $h_F(E)\le h(J)/12+O(1)$，遂得 $p^{4/3}\ll1+h(J)+\log p$。对充分大 $p$ 可吸收末项，有效调整常数涵盖较小素数。公式与同源的稳定高度界均见 [Gaudron–Rémond，Théorème 1.3、§2.3](https://ems.press/content/serial-article-files/43351#page=4)。

## 原既约分母和六邻轨

按 R2，$\operatorname{den}(J)=B_0^p$，$B_0\ge1$ 为整数。记 $L_\infty=1+\log^+|J|$。联合 (1) 及二维界得
$$
 1+L_\infty+p\log B_0\gg \max\{p^{4/3},p\sqrt{L_\infty}\}.      \tag{2}
$$
因此存在绝对常数 $c_1,c_2>0$，若 $\log B_0\le c_1p^{1/3}$，则 $L_\infty\ge c_2p^2$。证明是先用 (1) 得 $L_\infty\gg p^{4/3}$，再取 $c_1$ 充分小使 $p\log B_0\le L_\infty$，代回 (2)。这包括有限位很大但每个素数的 $p$ 次幂已提取的情形；不假设根基平方自由。

对上述小分母根的所有原 $J$，置 $N=p+1$，$W$ 为 [R2049](R2049-complex-period-characters-and-nearly-full-rank-in-the-integral-j-case.md) 的原六层 CM 邻点张成空间。对于 $1<d\mid N$、$h=N/d$、$h\,2^{\omega(d)}\le c_3\sqrt p$，若 $d<N$ 缺失，R2049 的全有理无穷位结论给 $L_\infty\ll p\log(2h\,2^{\omega(d)})\ll p\log p$，与 (2) 矛盾。$d=N$ 已见 R2030。所以对每个固定 $\epsilon>0$、充分大 $p$，同一 $W$ 包含所有 $h\le p^{1/2-\epsilon}$ 的非平凡 $\mathbf Q(\zeta_{N/h})$，余维不超过 $p^{1/2+o(1)}$。计数直接用 $2^{\omega(N)}=p^{o(1)}$ 及 $\tau(N)=p^{o(1)}$：只有 $h>p^{1/2-o(1)}$ 可能缺失，每一项维数至多 $d<p^{1/2+o(1)}$。相应复角色在同一 $A_{J,p}/K$ 上的中央消失由 R2020 给出。这里允许 $p$ 是唯一一枚异常素数。

(1) 给高度下界；(2) 允许 $B_0$ 随 $p$ 快速增长。本文没有提供全部这些原 $J$ 的统一高度上界。


## 来源、审查与消费边界

完整来源为 [两个独立原周期的三维图](../notes/2026-12-07-two-independent-original-periods-and-a-height-lower-bound-for-arbitrary-denominators.md)，513ccae597d11f639480a06614865c0708c01830。root 全文核查了同一个 H 上的实际 Galois 线性标量、原 E 的两个整周期、最小阿贝尔子簇确为三维、互补同源的次数 p⁴、可变乘积极化的全部指数与范数，并直接使用已核的 Gaudron–Rémond 刊本 Théorème 1.3 / §2.3。R2049 全文再核，允许任意有理 J 的宽窗只约束无穷位；本文先用两种周期界把小分母根窗口中的无穷位强到 p²，才消费该窗。

一般 h_K>1 的依赖和更高原 Cartan 层另审另记；没有把固定有限 CM 表无偿推广到全部 K。所有原素数探针保持 DONE，未重跑数值样本。完成量词仍是全部非 CM 原曲线的绝对界或完整无界反例族。
