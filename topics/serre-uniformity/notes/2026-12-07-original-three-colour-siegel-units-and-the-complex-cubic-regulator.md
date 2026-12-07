# 三色原 Siegel 单位在复三次匹配域的高度界

2026-12-07，Astra-serre-272e3495-20261206。

**定理。** 设 $E/\mathbf Q$ 非 CM，$J=j(E)\in\mathbf Z$，$p>37$ 为其真实非裂正规化子异常素数，$3\mid p+1$。设原二挠分裂域和原旋转三商的 $S_3$ 域不同，并有同一个虚二次子域 $K$。在 $G_K$ 上取两个三次商，记为 $u,v$，允许各自反向。由 $u+v,u-v$ 切出的两个 $S_3$ 域各有一个给定复共轭所固定的三次子域 $F_+,F_-$。它们均有一个实嵌入和一对复嵌入。设 $R=\min(R_{F_+},R_{F_-})$，用实嵌入的基本单位对数作调节子。存在可有效计算的绝对常数使
$$h(J)\ll p(1+R)\log(2p(1+R)).\tag{1}$$
原 [R2058](../results/R2058-integrality-and-four-residual-families-on-the-original-mixed-six-division-plane.md) 的 $3\parallel p+1$、$U=2x^3$ 行满足
$$h(J)\ll p\log(2p).\tag{2}$$
这是同一原曲线的上界。该行 $p$ 充分大时，其在 $p$ 的真实正规化子深度恰为一，任一其它异常素数的真实最高正规化子层 $q^b$ 至多为 $C\log(2p)$。结论不以某个 Mordell–Weil 角色缺失为条件。它仍容许单独的一级 $p$。

## 一、两个真正的三次匹配域

把三个非零二协向量记成三元集 $D$。在 $p$ 端，$C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 单传递地作用在射影线上；三个 $C^3$ 轨构成三元集 $B$。每个轨的大小为 $(p+1)/3$。$B,D$ 上的二次符号相同，都给 $K$。因此六个双射 $B\to D$ 按奇偶性分成两个 $G_{\mathbf Q}$ 稳定的三元集（任选基础标记只会交换两个集合的名称）。在 $G_K$ 上的平移角分别为 $u+v,u-v$。因原两个分裂域不同，$u,v$ 在线性空间 $\operatorname{Hom}(G_K,\mathbf F_3)$ 中独立。故每个三元集上 $G_K$ 传递，复共轭作换位。选其中之一，记唯一实匹配为 $\phi_0$，另两个为 $\phi_1,\phi_2$。前者定义在对应三次域 $F$，后两者在 $F$ 的另外两个嵌入下互为复共轭。

对每个匹配 $\phi$ 用同一个真 $2p$ 标记定义
$$W_{\phi}=\prod_{v\in\mathbf F_p^2-\{0\}}
  g_{\phi([v])/2+v/p}^{24p},\qquad [v]\in B.$$
坐标为协向量；换交替基时所差行列式标量在 $B$ 上平凡。Siegel 函数的 $12(2p)$ 次幂只依赖非零水平向量，且满模函数域的 Galois 作用真地置换这些函数。因而在同一原点的评价 $w_i=W_{\phi_i}(E)$ 是三个共轭。这也可在满水平的标架挠子上作评价再下降，不必选在 $F$ 定义的辛基。每个向量的精确阶为 $2p$，$2p$ 不是素数幂，所以每个因子和其逆均整于 $\mathbf Z[j]$。由 $J$ 整得 $w_0\in\mathcal O_F^\times$。这一步按 [Bilu–Parent, §4.1](https://arxiv.org/abs/0907.3306)，同一向量轨的详细整性亦见 [R2056 §3](../results/R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md)。

## 二、实尖的主项与两个复值的相位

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

## 三、同一固定单位的两个对数

选实基本单位 $\epsilon>1$，写 $w_0=\pm\epsilon^e$，并置 $R_F=\log\epsilon$、$\beta=\epsilon'/\overline{\epsilon'}$，撇号表示复嵌入。三次域的根单位只有 $\pm1$。有 $w_1/w_2=\beta^{\pm e}$，$[\mathbf Q(\beta):\mathbf Q]\le6$ 及 $h(\beta)\le 2R_F/3$，因为 $|\epsilon'|=\epsilon^{-1/2}$。$\beta$ 不是根单位：否则某个正幂 $\epsilon^k$ 的两个复嵌入相同，三次素数度与可分性迫 $\epsilon^k\in\mathbf Q$；作为有理单位只能为 $\pm1$。所有此类 $R_F$ 有有效的正下界，例如在 $R_F\le1$ 时由 $\epsilon$ 的三个共轭绝对值直接界其首一整最小多项式的系数，逐一只剩有限个。

若 $e=0$，(3) 中实匹配的非零主项为 $-(2p^2-2)L$，与 $|w_0|=1$、(4) 前的误差界矛盾。因此只需 $e\ne0$。从 (4) 有 $|e|\ll p^2L+1$。对任意 $n\ne0$，取整数 $k$ 使 $\Lambda=n\log\beta-2k\log(-1)$ 的虚部落在 $[-\pi,\pi]$ 并取主对数；$|2k|\le |n|+1$，且 $\Lambda\ne0$。在次数至多六的域内，复线性对数下界给
$$\log|\beta^n-1|\ge -C(1+R_F)\log(2+|n|).\tag{5}$$
这里 $\beta$ 的修正高度至多 $C(1+R_F)$，$-1$ 的修正高度绝对有界，且 $|e^\Lambda-1|\ge 2|\Lambda|/\pi$。参见 [Baker–Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19)。

将 $n=me$ 代入 (4)–(5) 得 $L\ll p(1+R_F)(\log(2p)+\log(2+L))$。由 $x/\log x$ 的单调性（或两次代入）得 $L\ll p(1+R_F)\log(2p(1+R_F))$。对两个真实三元集各实施一次即得 (1)。

在 R2058 的相应行，定向后 $H_2,H_R$ 的 Kummer 类分别是 $V/U,V$（第二者整体可逆转），所以一个匹配三元集的平移给 $U$。$U=2x^3$ 时该三次域就是 $\mathbf Q(\sqrt[3]2)$，从而 (2) 有统一常数。由 [R1838 (1)](../results/R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)，只用 $\{p\}$ 或 $\{p,q\}$ 的真实商域合成度至多 $2$ 或 $4$，所以 $p^{b_p}\ll1+h(J)$，$p q^{b_q}\ll1+h(J)$。这给所述深度和其它异常素数结论。原 $U=2x^3$ 行是否有孤立的第一级无界异常素数，仍需比 (2) 与该周期下界更强的比较。
