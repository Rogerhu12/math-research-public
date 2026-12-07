# R2061：固定 CM 的混合周期、平方级高度下界与三次匹配域排除

日期：2026-12-07（台北 UTC+8）。状态：**已证明；类数一的原整点有平方级必要高度，原系数2混合支已绝对排除。总课题未完成。**

主结论是对所有实际类数一 Cartan 商域及全部原整数不变量，统一有 $p^2\ll1+h(j(E))$。它使用原曲线与固定 CM 曲线的真实模 $p$ 图，在同一个绝对有界次域上匹配两条最短周期，再选择乘积极化；不是把两条非同源曲线直接当作同源曲线。

同时，对原二挠 $S_3$ 域与原旋转 $S_3$ 域不同而共用一个虚二次子域的整点，三色 Siegel 单位在同一复三次匹配域内给一个反向高度上界。二者合用，封闭 R2058 的 $U=2x^3$ 全行（两种 $p\bmod12$ 均包括），并对变化匹配域给调节子的逐素数下界。

本结果先独立给出两个方向的完整证明。后续更一般的混合平面排除若使用本定理，不能反过来作为本定理的输入。

## A. 原曲线与固定 CM 曲线的单周期比较

**定理。** 设 $E/\mathbf Q$ 为非 CM 椭圆曲线，$J=j(E)$，$p>37$ 为其异常素数，$K$ 为原非裂正规化子的二次商域。若 $h_K=1$，存在可有效计算的绝对常数，使全部这样的原点满足
$$p\sqrt{1+\log^+|J|_\infty}\ll 1+h(J)+\log p.\tag{1}$$
特别在 $J\in\mathbf Z$ 时
$$p^2\ll 1+h(J).\tag{2}$$
这里 $h$ 是绝对对数 Weil 高度，(1) 的左端仅取原有理数的实绝对值。(2) 给出以下绝对排除：在 [R2058](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 的 $K=\mathbf Q(\sqrt{-3})$、$3\parallel p+1$、$U=2x^3$ 行，原异常素数 $p$ 绝对有界。分母由 R2058 的同一原点整性处理；该结论包含此前剩余的 $p\equiv11\bmod 12$。固定了一个复三次匹配域的其它类数一整点也满足相同的按这个固定域有效的排除，后文给出变化调节子的必要界。

### 一、有界域上的真正模 $p$ 同构

采用 [R21 定理 B (1.2) 和 §6](R21-twelfth-power-signature-and-cm-twists.md)。对每一个类数一的虚二次 $K$，固定一条定义在 $\mathbf Q$ 上、具有 $\mathcal O_K$ 复乘的椭圆曲线 $A$。仅有九个这样的 $K$；这些固定曲线的坏素数的有限并可以吸收进绝对常数。在 $p$ 对 $A$ 好约化时，$p$ 在 $K$ 惰。以 $\mathbf F_{p^2}$ 辨认两个 Cartan 后，原线性特征 $\lambda$ 与 $A[p]$ 的 $\psi$ 或 $\psi^p$ 之比为阶整除 $\gcd(12,p+1)$ 的真特征 $\nu$。故在 $H=\overline K^{\ker\nu}$ 上有
$$[H:\mathbf Q]\le24,\qquad T:E[p]\xrightarrow{\sim}A[p]\quad \text{为 }G_H\text{-模同构}.$$
必要时用 $\mathbf F_{p^2}$ 上的 $p$ 次共轭给 $\mathbf F_p$-线性辨认。$A[p]$ 上每个 $\mathbf F_{p^2}^\times$ 标量都与 $G_H$ 交换。即使 $\nu$ 在许多素数分歧，这一域次数依然成立。$K=\mathbf Q(\sqrt{-3})$ 可固定 $A:y^2=x^3+1$，$p>37$ 时自动对 $A$ 好约化。

### 二、把两个短周期送入同一个真实商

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

### 三、单嵌入周期定理

Gaudron–Rémond 的单周期定理给任意极化阿贝尔簇 $(B,D)$、指定嵌入及非零周期的界
$$
(\deg_D B_\omega)^{1/\dim B_\omega}
 \le195g^{2g+9}[k':\mathbf Q]\|\omega\|_D^2
 \max\{1,h_F(B),\log([k':\mathbf Q]\|\omega\|_D^2)\}.
$$
$k'$ 是 $B_\omega$ 的定义域（在 $B$ 的底域之上）。这里 $g=2$，可取 $k'=H$。这是只用所选一个嵌入的定理，稳定 Faltings 高度 $h_F(B)$ 不含极化的 $n$。[Gaudron–Rémond, *Théorème des périodes et degrés minimaux d'isogénies*, Comment. Math. Helv. 89 (2014), Théorème 1.3, p. 346，作者原文](https://lmbp.uca.fr/~gaudron/art11.pdf#page=4)。

稳定 Faltings 高度对乘积可加，且同源变动至多为其度的半对数，所以
$$h_F(B)\le h_F(E)+h_F(A)+\log p.$$
所有 $A$ 来自固定有限表。按任一固定的常用稳定高度归一，$h_F(E)\le h(J)/12+O(1)$，统一加性常数包括不同归一间的常数。可参 [R1838 §1 的原引文](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) 和 [Furio–Lombardo Theorem 2.9](https://arxiv.org/html/2305.17780v2)。代入 (3)–(4) 得
$$p\sqrt{n}\ll 1+h(J)+\log p.$$
标准基本域的 $j=q^{-1}+744+\cdots$ 给 $1+\log^+|J|_\infty\asymp1+y_E$，故得 (1)。当 $J$ 整，$1+\log^+|J|_\infty=1+h(J)$。若 $h(J)\le\log p$，(1) 已给 $p\ll 1+\log p$，只剩绝对有界的素数；否则两边除以 $\sqrt{1+h(J)}$ 得 (2)。

### 四、回到同一个混合原点

假设 $E[2]$ 和原旋转三商是共用原虚二次域 $K$ 的两个不同 $S_3$ 域，且 $J$ 整。[三色 Siegel 单位的调节子界](../notes/2026-12-07-original-three-colour-siegel-units-and-the-complex-cubic-regulator.md) 给
$$h(J)\ll p(1+R)\log(2p(1+R)),$$
其中 $R$ 是原二挠角与旋转角这两种对角匹配所生复三次域的较小调节子。与 (2) 合并后，$h_K=1$ 的任一充分大原例必有
$$1+R\gg p/\log(2p).\tag{5}$$
事实上 $R>p$ 时已然；$R\le p$ 时对数至多绝对常数乘 $\log(2p)$。在 R2058 的 $U=2x^3$ 行，两个原角的类可定为 $V/U,V$，所以一个符合子域是 $\mathbf Q(\sqrt[3]2)$。其调节子固定，(5) 给绝对上界。等价地，(2) 与该行的原高度上界 $h(J)\ll p\log(2p)$ 直接矛盾于无界 $p$。本结果并未给两个匹配域调节子同时随 $p$ 增长的原点一个绝对界。


## B. 同一原点的三色单位上界

**定理。** 设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>37$ 为其真实非裂正规化子异常素数，$3\mid p+1$。设原二挠分裂域和原旋转三商的 $S_3$ 域不同，并有同一个虚二次子域 $K$。在 $G_K$ 上取两个三次商，记为 $u,v$，允许各自反向。由 $u+v,u-v$ 切出的两个 $S_3$ 域各有一个给定复共轭所固定的三次子域 $F_+,F_-$。它们均有一个实嵌入和一对复嵌入。设 $R=\min(R_{F_+},R_{F_-})$，用实嵌入的基本单位对数作调节子。存在可有效计算的绝对常数使
$$h(J)\ll p(1+R)\log(2p(1+R)).\tag{1}$$
原 [R2058](R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 的 $3\parallel p+1$、$U=2x^3$ 行满足
$$h(J)\ll p\log(2p).\tag{2}$$
这是同一原曲线的上界。该行 $p$ 充分大时，其在 $p$ 的真实正规化子深度恰为一，任一其它异常素数的真实最高正规化子层 $q^b$ 至多为 $C\log(2p)$。结论不以某个 Mordell–Weil 角色缺失为条件。它仍容许单独的一级 $p$。

### 一、两个真正的三次匹配域

把三个非零二协向量记成三元集 $D$。在 $p$ 端，$C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 单传递地作用在射影线上；三个 $C^3$ 轨构成三元集 $B$。每个轨的大小为 $(p+1)/3$。$B,D$ 上的二次符号相同，都给 $K$。因此六个双射 $B\to D$ 按奇偶性分成两个 $G_{\mathbf Q}$ 稳定的三元集（任选基础标记只会交换两个集合的名称）。在 $G_K$ 上的平移角分别为 $u+v,u-v$。因原两个分裂域不同，$u,v$ 在线性空间 $\operatorname{Hom}(G_K,\mathbf F_3)$ 中独立。故每个三元集上 $G_K$ 传递，复共轭作换位。选其中之一，记唯一实匹配为 $\phi_0$，另两个为 $\phi_1,\phi_2$。前者定义在对应三次域 $F$，后两者在 $F$ 的另外两个嵌入下互为复共轭。

对每个匹配 $\phi$ 用同一个真 $2p$ 标记定义
$$W_{\phi}=\prod_{v\in\mathbf F_p^2-\{0\}}
  g_{\phi([v])/2+v/p}^{24p},\qquad [v]\in B.$$
坐标为协向量；换交替基时所差行列式标量在 $B$ 上平凡。Siegel 函数的 $12(2p)$ 次幂只依赖非零水平向量，且满模函数域的 Galois 作用真地置换这些函数。因而在同一原点的评价 $w_i=W_{\phi_i}(E)$ 是三个共轭。这也可在满水平的标架挠子上作评价再下降，不必选在 $F$ 定义的辛基。每个向量的精确阶为 $2p$，$2p$ 不是素数幂，所以每个因子和其逆均整于 $\mathbf Z[j]$。由 $J$ 整得 $w_0\in\mathcal O_F^\times$。这一步按 [Bilu–Parent, §4.1](https://arxiv.org/abs/0907.3306)，同一向量轨的详细整性亦见 [R2056 §3](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md)。

### 二、实尖的主项与两个复值的相位

正整的 $J$ 可直接略去：虚的二挠符号意味着 $J<1728$。对 $J<0$ 取实 Tate 参数 $q<0$，$\tau=1/2+iL/(2\pi)$，$q=\exp(2\pi i\tau)$，$L\ge\pi\sqrt3$。标准级数给 $h(J)=L+O(1)$（有界 $J$ 调整绝对常数）。两个真三元集在复共轭下各有唯一不动元。$p$ 端竖线对应的轨以及二端竖标 $(0,1)$ 都不动：在复格 $\mathbf Z\tau+\mathbf Z$ 中 $\bar\tau=1-\tau$，协向量或向量采用同一个 Tate 标架。唯一实匹配把这两个不动元相配，其余两者均不配。

对于每个 $\phi$，按斜率分离其 $p-1$ 个竖向量。R2056 的 Bernoulli 分布计算给
$$\sum B_2(\{a_1\})=
  \begin{cases}(p^2-1)/(6p)&\phi=\phi_0,\\
  -(p^2-1)/(12p)&\phi=\phi_1,\phi_2.\end{cases}\tag{3}$$
确实，包含竖线的那个色有 $(p+1)/3$ 条线。对任一非竖线，$x$ 遍历 $\mathbf F_p^\times$；对 $c=0,1/2$ 分别有 $\sum_{x\ne0}B_2(\{x/p+c\})=(p^{-1}-1)B_2(c)$。在全部色上 $B_2(0)+2B_2(1/2)=0$，竖列还原为 $(p-1/p)B_2(c_\infty)$。实尖 $a_1=0$ 的整列零次乘积为 $\prod_{y\ne0}(1+\zeta_p^y)=1$，复匹配没有 $a_1=0$ 项。

只需处理 $L\ge100p\log(2p)$。令 $\delta=\exp(-L/(2p))$。每个正指数至少为 $1/(2p)$。除去零次乘积后，对每个向量两串乘积的复对数误差绝对值为 $O(\delta/(1-|q|))$，其中取收敛的 $\log(1-z)$ 级数。向量数 $p^2-1$，外幂为 $24p$。故各 $w_i$ 在真实单一尖展开成
$$w_i=\xi_i\, q^{12p\sum B_2(\{a_1\})}\exp(E_i),\qquad |E_i|\ll p^3\delta.$$
这里取与 $\tau$ 固定的一支 $q$ 幂。Siegel 前因子为 $-\exp(\pi i a_2(a_1-1))$，所以 $\xi_i$ 的阶均整除 $2(2p)^2$；改变代表也已由 $24p$ 消除。令 $m=8p^2$。两复匹配尖阶相等，因而
$$\left|\left(w_1/w_2\right)^m-1\right|\ll p^5 e^{-L/(2p)},\qquad
\big|\log|w_0|\big|\ll p^2 L+1.\tag{4}$$
指数误差在此范围小于一（或提高固定阈值处理有限小素数）。

### 三、同一固定单位的两个对数

选实基本单位 $\epsilon>1$，写 $w_0=\pm\epsilon^e$，并置 $R_F=\log\epsilon$、$\beta=\epsilon'/\overline{\epsilon'}$，撇号表示复嵌入。三次域的根单位只有 $\pm1$。有 $w_1/w_2=\beta^{\pm e}$，$[\mathbf Q(\beta):\mathbf Q]\le6$ 及 $h(\beta)\le 2R_F/3$，因为 $|\epsilon'|=\epsilon^{-1/2}$。$\beta$ 不是根单位：否则某个正幂 $\epsilon^k$ 的两个复嵌入相同，三次素数度与可分性迫 $\epsilon^k\in\mathbf Q$；作为有理单位只能为 $\pm1$。所有此类 $R_F$ 有有效的正下界，例如在 $R_F\le1$ 时由 $\epsilon$ 的三个共轭绝对值直接界其首一整最小多项式的系数，逐一只剩有限个。

若 $e=0$，(3) 中实匹配的非零主项为 $-(2p^2-2)L$，与 $|w_0|=1$、(4) 前的误差界矛盾。因此只需 $e\ne0$。从 (4) 有 $|e|\ll p^2L+1$。对任意 $n\ne0$，取整数 $k$ 使 $\Lambda=n\log\beta-2k\log(-1)$ 的虚部落在 $[-\pi,\pi]$ 并取主对数；$|2k|\le |n|+1$，且 $\Lambda\ne0$。在次数至多六的域内，复线性对数下界给
$$\log|\beta^n-1|\ge -C(1+R_F)\log(2+|n|).\tag{5}$$
这里 $\beta$ 的修正高度至多 $C(1+R_F)$，$-1$ 的修正高度绝对有界，且 $|e^\Lambda-1|\ge 2|\Lambda|/\pi$。参见 [Baker–Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19)。

将 $n=me$ 代入 (4)–(5) 得 $L\ll p(1+R_F)(\log(2p)+\log(2+L))$。由 $x/\log x$ 的单调性（或两次代入）得 $L\ll p(1+R_F)\log(2p(1+R_F))$。对两个真实三元集各实施一次即得 (1)。

在 R2058 的相应行，定向后 $H_2,H_R$ 的 Kummer 类分别是 $V/U,V$（第二者整体可逆转），所以一个匹配三元集的平移给 $U$。$U=2x^3$ 时该三次域就是 $\mathbf Q(\sqrt[3]2)$，从而 (2) 有统一常数。由 [R1838 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)，只用 $\{p\}$ 或 $\{p,q\}$ 的真实商域合成度至多 $2$ 或 $4$，所以 $p^{b_p}\ll1+h(J)$，$p q^{b_q}\ll1+h(J)$。这给所述深度和其它异常素数结论。原 $U=2x^3$ 行是否有孤立的第一级无界异常素数，仍需比 (2) 与该周期下界更强的比较。


## C. 已付范围及主源核验

A 部分的九个 CM 域只用于得到固定有限组参照曲线。更一般的变化 $K$ 需要支付真实比较域次数、参照 CM 高度和它的短周期；本结果没有将该成本写成绝对常数。非整 $J$ 的结论只保留 A(1)，因为实绝对值可能远小于有理高度。

B 部分的两个 $S_3$ 域必须是真正原字段，而非仅有相同支撑的候选。复三次域的基本单位决定同一组共轭 $w_0,w_1,w_2$；没有为两个复值独立选择单位或把一个变化调节子默认为常数。R2058 的系数2行给真正固定的 $\mathbf Q(\sqrt[3]2)$，这正是绝对排除所消费的额外输入。其余匹配域均必须保留真实 $R$。

原稿：[混合最短周期](../notes/2026-12-07-mixed-minimal-periods-and-exclusion-of-the-fixed-cubic-matching-field.md)，db19b69ce24acd7c969fb00336e4979c33806b34；[真实三色单位与调节子](../notes/2026-12-07-original-three-colour-siegel-units-and-the-complex-cubic-regulator.md)，7f807dec1c65832cc9bac9f1f148f96a2085eed9。root 全文独核两个图的 Galois 作用、原单位的共轭、Bernoulli 两复尖阶相等、原始最短周期的匹配、非等源性、极化交数和稳定高度依赖。

root 直接核读 [Gaudron–Rémond 刊本定理1.3（p.346）](https://ems.press/content/serial-article-files/43351#page=4)、§6.10.2 与 §2.3，确认只需指定的一个嵌入，且主项没有额外的极化度幂；也核读 [Bilu–Parent §4.1](https://arxiv.org/pdf/0907.3306#page=8) 的真水平单位整性。Baker–Wüstholz 的两对数估计还可从作者本人 [Wüstholz, *One Century of Logarithmic Forms*, §5, pp.5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) 核对：点数为二、次数至多六，只有 $\beta$ 的修正高度随 $R$ 增长，另一输入为 $-1$，系数只损 $\log(2+|n|)$。这些外部定理的所有变化参数已在正文逐项保留。
