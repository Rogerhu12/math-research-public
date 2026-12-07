# 原非 CM 曲线与固定 CM 曲线的混合周期及定三次匹配的排除

2026-12-07，Astra-serre-272e3495-20261206。

**定理。** 设 $E/\mathbf Q$ 为非 CM 椭圆曲线，$J=j(E)$，$p>37$ 为其异常素数，$K$ 为原非裂正规化子的二次商域。若 $h_K=1$，存在可有效计算的绝对常数，使全部这样的原点满足
$$p\sqrt{1+\log^+|J|_\infty}\ll 1+h(J)+\log p.\tag{1}$$
特别在 $J\in\mathbf Z$ 时
$$p^2\ll 1+h(J).\tag{2}$$
这里 $h$ 是绝对对数 Weil 高度，(1) 的左端仅取原有理数的实绝对值。(2) 给出以下绝对排除：在 [R2058](../results/R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 的 $K=\mathbf Q(\sqrt{-3})$、$3\parallel p+1$、$U=2x^3$ 行，原异常素数 $p$ 绝对有界。分母由 R2058 的同一原点整性处理；该结论包含此前剩余的 $p\equiv11\bmod 12$。固定了一个复三次匹配域的其它类数一整点也满足相同的按这个固定域有效的排除，后文给出变化调节子的必要界。

## 一、有界域上的真正模 $p$ 同构

采用 [R21 定理 B (1.2) 和 §6](../results/R21-twelfth-power-signature-and-cm-twists.md)。对每一个类数一的虚二次 $K$，固定一条定义在 $\mathbf Q$ 上、具有 $\mathcal O_K$ 复乘的椭圆曲线 $A$。仅有九个这样的 $K$；这些固定曲线的坏素数的有限并可以吸收进绝对常数。在 $p$ 对 $A$ 好约化时，$p$ 在 $K$ 惰。以 $\mathbf F_{p^2}$ 辨认两个 Cartan 后，原线性特征 $\lambda$ 与 $A[p]$ 的 $\psi$ 或 $\psi^p$ 之比为阶整除 $\gcd(12,p+1)$ 的真特征 $\nu$。故在 $H=\overline K^{\ker\nu}$ 上有
$$[H:\mathbf Q]\le24,\qquad T:E[p]\xrightarrow{\sim}A[p]\quad \text{为 }G_H\text{-模同构}.$$
必要时用 $\mathbf F_{p^2}$ 上的 $p$ 次共轭给 $\mathbf F_p$-线性辨认。$A[p]$ 上每个 $\mathbf F_{p^2}^\times$ 标量都与 $G_H$ 交换。即使 $\nu$ 在许多素数分歧，这一域次数依然成立。$K=\mathbf Q(\sqrt{-3})$ 可固定 $A:y^2=x^3+1$，$p>37$ 时自动对 $A$ 好约化。

## 二、把两个短周期送入同一个真实商

固定 $H$ 的一个复嵌入。对 $C=E,A$ 用主极化 $\mathcal L_C$，在其复周期格各选一个原始最短周期 $s_C$。若 $\tau_C$ 为标准基本域中的周期比，$y_C=\Im\tau_C$，则
$$\|s_C\|_{\mathcal L_C}^2=1/y_C,\qquad y_C\ge\sqrt3/2.$$
这由标准格 $\mathbf Z+\tau_C\mathbf Z$ 的 Hermitian 度量直接得到。$s_C/p$ 在 $C[p]$ 中的像非零。由于 $\mathbf F_{p^2}^\times$ 在 $A[p]-\{0\}$ 单传递，可以选择一个标量 $t$，使 $tT(s_E/p)=s_A/p$。这一步在同一复嵌入选择标架；所选 $tT$ 仍在同一 $H$ 上定义，没有新增分裂域或同向 Weil 配对要求。

令 $G$ 为 $tT$ 在 $E[p]\times A[p]$ 上的图，$\phi:E\times A\longrightarrow B=(E\times A)/G$ 为商。因 $[p]G=0$，有 $H$ 上的真同源 $\Psi:B\to E\times A$ 使 $\Psi\phi=[p]$，且 $\deg\phi=\deg\Psi=p^2$。取整数 $n=\lceil y_E\rceil$ 和极化
$$D=\Psi^*(\mathcal L_E^{\otimes n}\boxtimes \mathcal L_A),\qquad
\deg_D B=2n p^2.\tag{3}$$
此式是曲面上的交数；没有把一个乘积极化沿 $G$ 向下延拓，所以无需对 $\det(tT)$ 再施条件。切向量
$$\omega=d\phi(s_E/p,s_A/p)$$
属于 $B$ 的真实周期格，因为指数像就在 $G$。其像 $d\Psi(\omega)=(s_E,s_A)$，故
$$1\le\|\omega\|_D^2=n/y_E+1/y_A\le 1+4/\sqrt3.\tag{4}$$
由于 $E$ 非 CM 而 $A$ 为 CM，二者在 $\overline{\mathbf Q}$ 上不同源。$E\times A$ 的任一真正维连通阿贝尔子簇只能是某个坐标轴，否则它是一个向两坐标都有非零同源的椭圆曲线。因此 $\omega$ 不在 $B$ 的任一真阿贝尔子簇的切空间内。特别 $B_\omega=B$ 已定义在 $H$ 上。

## 三、单嵌入周期定理

Gaudron–Rémond 的单周期定理给任意极化阿贝尔簇 $(B,D)$、指定嵌入及非零周期的界
$$
(\deg_D B_\omega)^{1/\dim B_\omega}
 \le195g^{2g+9}[k':\mathbf Q]\|\omega\|_D^2
 \max\{1,h_F(B),\log([k':\mathbf Q]\|\omega\|_D^2)\}.
$$
$k'$ 是 $B_\omega$ 的定义域（在 $B$ 的底域之上）。这里 $g=2$，可取 $k'=H$。这是只用所选一个嵌入的定理，稳定 Faltings 高度 $h_F(B)$ 不含极化的 $n$。[Gaudron–Rémond, *Théorème des périodes et degrés minimaux d'isogénies*, Comment. Math. Helv. 89 (2014), Théorème 1.3, p. 346，作者原文](https://lmbp.uca.fr/~gaudron/art11.pdf#page=4)。

稳定 Faltings 高度对乘积可加，且同源变动至多为其度的半对数，所以
$$h_F(B)\le h_F(E)+h_F(A)+\log p.$$
所有 $A$ 来自固定有限表。按任一固定的常用稳定高度归一，$h_F(E)\le h(J)/12+O(1)$，统一加性常数包括不同归一间的常数。可参 [R1838 §1 的原引文](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 和 [Furio–Lombardo Theorem 2.9](https://arxiv.org/html/2305.17780v2)。代入 (3)–(4) 得
$$p\sqrt{n}\ll 1+h(J)+\log p.$$
标准基本域的 $j=q^{-1}+744+\cdots$ 给 $1+\log^+|J|_\infty\asymp1+y_E$，故得 (1)。当 $J$ 整，$1+\log^+|J|_\infty=1+h(J)$。若 $h(J)\le\log p$，(1) 已给 $p\ll 1+\log p$，只剩绝对有界的素数；否则两边除以 $\sqrt{1+h(J)}$ 得 (2)。

## 四、回到同一个混合原点

假设 $E[2]$ 和原旋转三商是共用原虚二次域 $K$ 的两个不同 $S_3$ 域，且 $J$ 整。[三色 Siegel 单位的调节子界](2026-12-07-original-three-colour-siegel-units-and-the-complex-cubic-regulator.md) 给
$$h(J)\ll p(1+R)\log(2p(1+R)),$$
其中 $R$ 是原二挠角与旋转角这两种对角匹配所生复三次域的较小调节子。与 (2) 合并后，$h_K=1$ 的任一充分大原例必有
$$1+R\gg p/\log(2p).\tag{5}$$
事实上 $R>p$ 时已然；$R\le p$ 时对数至多绝对常数乘 $\log(2p)$。在 R2058 的 $U=2x^3$ 行，两个原角的类可定为 $V/U,V$，所以一个符合子域是 $\mathbf Q(\sqrt[3]2)$。其调节子固定，(5) 给绝对上界。等价地，(2) 与该行的原高度上界 $h(J)\ll p\log(2p)$ 直接矛盾于无界 $p$。本结果并未给两个匹配域调节子同时随 $p$ 增长的原点一个绝对界。
