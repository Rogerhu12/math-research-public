# R2099 — 两个不支付分母素数的有效全异常层界

## 1. 定理

设 $E/\mathbf Q$ 非 CM，$j(E)=m/n$ 既约，$n>0$，置 $T=m-1728n$。令
$$
 R(a)=\prod_{q\mid a}q,\qquad
 R_e(a)=\prod_{\substack{q\mid a\\e\nmid v_q(a)}}q
$$
（均对非零整数的绝对值取素因子）。对同一曲线任意有限组异常素数 $\ell>37$，取原像已达到的非分裂 Cartan 正规化子整层 $\ell^{b_\ell}$，置 $P=\prod\ell^{b_\ell}$。有绝对有效常数 $C_1,C_2$ 使
$$
 P\le C_1\min\{R(6m)R_2(T),\,R_3(m)R(6T)\}^{C_2}. \tag{1}
$$
商域可不同，各深度可同时取各自最高值。所有分母素数均不进入右侧；所列素数的赋值亦不受限制。

对原曲线的任一整 Weierstrass 模型，另有绝对有效 $C_3,C_4$，
$$
 P\le C_3\min\{\operatorname{rad}(6c_4),\operatorname{rad}(6c_6)\}^{C_4}. \tag{2}
$$
因此固定有限素集 $S$ 后，全部非 CM 曲线
$$y^2=x^3+A x+C,\qquad A,C\in\mathbf Z,\quad \Delta\ne0,$$
只要 $A$ 的素支撑在 $S$，就具有同一个有效异常层积上界；也可只固定 $C$ 的素支撑。另一项系数及分母任意变化。特殊值 $c_4c_6=0$ 已由非 CM 假设排除。

这是固定一项支撑的真实全族结论；$S$ 随曲线变化时，其界不再是绝对异常素数界。

## 2. 核心论证与原始接口

下附完整证明固定自提交 42beafb805e6d1c6e2c011fda719aa741b4b58f3，blob 5e55d3c118688528da14533d38ca16cb2c2b5579，[原 note](../notes/2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md)。root 已全文核读，height 独立核读原论文及全部应用。

### 2.1 非整 $j$：变化系数必须保留其 $S$-范数

真实整层 Tate 惯性先给 $n=B^P$、$B>1$。若某 $\ell^b$ 不整除极点赋值，则其最高非平同余层出现非零秩一幂零元；未歧二次 Cartan 的同余层是 $\mathbf F_{\ell^2}$ 的乘法代数，不容此元。故这个指数是全部原层的乘积，不只单个素数。

分别作两个分解：
$$
m=a x^2,\quad T=d y^2;\qquad
m=a'x'^3,\quad T=d'y'^3.
$$
在第一式只倒置 $x$ 的素因子，在第二式只倒置 $y'$ 的素因子。对应二次、三次多项式的高度由 (1) 各自的底控制；方程右侧系数 $-1728/x^2$、$1728/y'^3$ 的 $S$-范数都至多 $1728$。原既约性保证 $B$ 与被倒置的分母互素，所以 $B$ 不是 $S$ 单位。

[Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha，Theorem 2.2](https://arxiv.org/pdf/2310.09704) 在这些准确输入上约束复合指数 $P$；它依赖系数的 $S$-范数，允许其通常高度无界。root 直接核了 §2 的定义及 Theorem 2.2 的完整常数。因 $s\log(2s)$ 和 $s\log\log(3\mathcal R)$ 均为 $O(\log(2\mathcal R))$，显式式子中依赖 $s$ 和最大 $S$ 素数的各项可一起压成 $\mathcal R$ 的绝对次幂。没有省略一个随 $S$ 增长的调节子或指数。

### 2.2 整 $j$：高度界之后仍须支付真实商域次数

$n=1$ 时，写 $m=a x^3,T=d y^2$，$a$ 无立方因子、$d$ 平方自由。对
$$d y^2+1728=a x^3$$
使用同一论文 Theorem 2.1(ii)，其中基域次数为一、$S=\{\infty\}$、两根简单、指数三。原式精确给
$$h(y)\le12^{3024}\max(1728,|d|)^{576}|a|^{72}.$$
由此控制 $h(J)$。再用已完整核读的 [R1838 §1(1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md)，保留
$$
P\ll d_T(1+h(J)+\log d_T),\qquad
d_T\le2^{\omega(P)}\le P^{\log2/\log41}<P^{1/5}.
$$
吸收 $P^{1/5}\log P$ 后得 $P\ll(1+h(J))^{5/4}$，因此同一有效多项式界也含全部整 $j$。不能将 R1838 对一般多商输入误写成 $P\ll h(J)$。

最后令 $g=\gcd(|c_4|^3,|\Delta|)$，则
$$
m=\operatorname{sgn}(\Delta)c_4^3/g,\qquad
T=\operatorname{sgn}(\Delta)c_6^2/g.
$$
$g\mid c_4^3,c_6^2$。故 $R(m),R_2(T)$ 的素数全部来自 $c_4$，而 $R(T),R_3(m)$ 的素数全部来自 $c_6$，证明 (2)。

## 3. 去重及未完成范围

R2094、R2095 的原导子界保留两端低次活动与实际极点；本条保留一端全部素支撑，以去掉全部极点。它不声称仅凭 $R_3(m)R_2(T)$ 即可在所有非整 $j$ 上得同样无极点界。两项支撑都任意增大时，原绝对量词仍开。

## 4. 完整证明

### 原异常层乘积的两个无极点支撑界

设 $E/\mathbf Q$ 非 CM，$J=m/n$ 为既约 $j$ 不变量，$n>0$，$T=m-1728n$。$mT\ne0$。对任意有限组异常素数 $\ell>37$，令 $b_\ell\ge1$ 是同一原曲线真 $\ell$ 进像仍落在非裂 Cartan 正规化子的某个已达到的整数深度，置 $P=\prod_\ell\ell^{b_\ell}$。允许各素数有不同商域。对非零整数 $t$ 写
$$
 R(t)=\prod_{q\mid t}q,\qquad R_e(t)=\prod_{\substack{q\mid t\\e\nmid v_q(t)}}q .
$$
绝对有效地有
$$
 P\ll \min\{R(6m)R_2(T),\ R_3(m)R(6T)\}^{C}. \tag{1}
$$
特别地，固定任意有限素集 $S$，只要 $m$ 的全部素因子与 $T$ 的奇赋值素因子属于 $S$，则同一绝对有效常数 $C(S)$ 适用于此族全部曲线、全部分母和全部异常层乘积。交换条件为 $T$ 的全部素因子与 $m$ 的非三倍赋值素因子属于 $S$ 时仍成立。$n$ 的素因子在这两组条件中均可任意变化，两侧所列素因子的赋值无上界。

#### 一、同一分母的指数

若 $n>1$，则 $n=B^P$，$B>1$ 为整数。这是原 Tate 分母律的整层版本。任意 $q\mid n$ 为潜乘处，且与每个 $\ell$ 相异，因为异常 $\ell$ 处原曲线潜好超奇。经至多二次扭的 Tate 参数满足 $v_q(q_E)=-v_q(J)$。惯性在 $\ell^b$ 挠上含有由 $v_q(q_E)$ 生成的幺幂剪切，二次号在取平方后消去且 $2$ 为 $\ell$ 单位。若 $\ell^b\nmid v_q(n)$，适当取幂所得非平初项在特征 $\ell$ 为秩一幂零矩阵。模 $\ell$ 已为恒等时正规化子元素属于 Cartan，而其各个最高同余层在基更换后是 $\mathbf F_{\ell^2}$ 的乘法矩阵，不含非零幂零元。深度一同样由 Cartan 正规化子阶素于 $\ell$ 得出。对每个 $\ell$ 应用，再乘互素幂即可。这里 $q_E$ 是完成域上的 Tate 参数，$v_q(q_E)$ 表示以 $v_q(q)=1$ 归一的绝对赋值。

#### 二、保留 $S$-范数的两次应用

采用 Bérczes、Bugeaud、Győry、Mello、Ostafe、Sha 的 Theorem 2.2。若 $f\in O_S[X]$ 有至少两个互异根，且 $f(z)=b\,Y^M$，$Y\in O_S$ 非零且非 $S$ 单位，则 $M\le2C_0\log C_0$。在基域 $\mathbf Q$、次数 $d=2$ 或 $3$ 时原式为
$$
 C_0=4^{12d^2s}(10d^2s)^{38ds}H(f)^{12d}P_S^{d^2}
       (\log^* P_S)^{3ds}\log^*N_S(b).
$$
$s=|S|$ 含无穷位，$P_S$ 是最大的有限素数（为空时按1）。关键是最后的 $S$-范数容许 $b$ 是高度任意大的 $S$ 单位。出处为 [原论文，§2，Theorems 2.1、2.2](https://arxiv.org/pdf/2310.09704)。

先写 $m=a x^2,\ T=d y^2$，$a,d$ 分别带原号且绝对值平方自由，$x,y>0$。用 $S=\{\infty\}\cup\{q:q\mid x\}$，在 $\mathbf Z_S$ 中有
$$
 d (y/x)^2-a=(-1728/x^2)\,B^P .
$$
在 $(m,n)=1$ 下 $B$ 与 $x$ 互素，故不是 $S$ 单位。$N_S(-1728/x^2)\le1728$，$H(dX^2-a)\le \max\{|d|,|a|,1\}$，两根互异。以 $\mathcal R=R(6m)R_2(T)$ 计，$H(f),P_S\le\mathcal R$。

再写 $m=a x^3,\ T=d y^3$，可取 $|a|,|d|$ 为无立方因子的系数、$x,y>0$。此次 $S=\{\infty\}\cup\{q:q\mid y\}$，有
$$
 a(x/y)^3-d=(1728/y^3)\,B^P .
$$
由 $(T,n)=1$ 同样给出非单位 $B$ 与 $N_S(1728/y^3)\le1728$。$aX^3-d$ 有三个互异根，$|a|\le R_3(m)^2,\ |d|\le R(T)^2$。以 $\mathcal R=R_3(m)R(6T)$ 计，$H(f)\le\mathcal R^2,\ P_S\le\mathcal R$。

两次均有 $s\le1+\omega(\mathcal R)$。由最小素数互异的乘积至少为 $(s-1)!$，有效地 $s\log(2s)\ll\log(2\mathcal R)$ 且 $s\log\log(3\mathcal R)\ll\log(2\mathcal R)$。第二式也可分 $s\le\sqrt{\log\mathcal R}$ 和其补集直接证明。故 $C_0\log C_0\ll\mathcal R^{C}$，绝对有效。两个坐标的分裂域及 $S$ 上调节子均已包括在所引定理的显式系数中。

#### 三、整 $J$ 与实际曲线族

若 $n=1$，取 $m=a x^3,\ T=d y^2$ 如上，$a\ne0$ 无立方因子、$d\ne0$ 平方自由；此时
$$
 d y^2+1728=a x^3 .
$$
在 $\mathbf Q,\ S=\{\infty\}$，$f(X)=dX^2+1728$ 有两个单根，指数 $3$ 给 LeVeque 数对 $(3,3)$。同一论文 Theorem 2.1(ii) 给
$$
 h(y)\le 12^{3024}\max(1728,|d|)^{576}|a|^{72}.
$$
因此 $h(J)\ll (6R_3(m)R_2(T))^C$。R1838 §1(1) 对同一个 $E$ 给
$
 P\ll d_T(1+h(J)+\log d_T),
$
其中 $d_T$ 是所有相应真实 Cartan 商域的合成次数。$d_T\le 2^{\omega(P)}\le P^{\log2/\log41}<P^{1/5}$。代入且以绝对常数吸收 $P^{1/5}\log P$，有 $P\ll(1+h(J))^{5/4}$；故 (1) 仍由同一个绝对有效指数成立。此处两个支撑只需各自的非三倍与非二倍素数。

更内在地，对原曲线的任一整 Weierstrass 模型都有两个独立的有效界
$$
       P\ll\min\{R(6c_4(E)),\,R(6c_6(E))\}^{C'}. \tag{2}
$$
事实上令 $g=\gcd(|c_4|^3,|\Delta|)$，则 $m=\operatorname{sgn}(\Delta)c_4^3/g,\ T=\operatorname{sgn}(\Delta)c_6^2/g$，因为 $c_4^3-c_6^2=1728\Delta$。特别 $g$ 同时整除 $c_4^3,c_6^2$。一端 $R(m)$ 与 $R_2(T)$ 的每个素数都除 $c_4$，另一端 $R(T)$ 与 $R_3(m)$ 的每个素数都除 $c_6$。所以 (1) 的两个底分别至多为 $R(6c_4)^2$、$R(6c_6)^2$，将常数指数乘二即可。可以为同一 $j$ 分别选择整二次扭模型强化各端。这给任一项整短式系数的素支撑固定、另一项系数任意的两族一致性，包括全部整与非整 $j$。

例如固定有限素集 $S$，并令非零整数 $A$ 的素因子全部在 $S$。对所有 $C\in\mathbf Z$ 满足 $\Delta\ne0$，曲线 $Y^2=X^3+A X+C$ 的非 CM 成员均满足同一有效 $P\le C(S)$。的确，令 $g=(6912A^3,4A^3+27C^2)$ 取正值，分母取正后有 $|m|=6912|A|^3/g$、$|T|=46656C^2/g$。在 $6A$ 外，后一数的赋值为偶数，前一数无素因子。(1) 对 $A$ 的全部 $S$-单位幂及任意 $C$ 一致。允许 $A,C$ 的符号及原 $j$ 的分母变化。等价地，原有理曲线只须有一个这样的整短式，任何二次扭有同一 $j$ 和射影像。

R2094 的通用有效界以两个特殊值的低次剩余支撑和一组实际极点为参数，R2095 的某一相同商域界只取首脱层极点。本式去除了全部极点，同时在两个特殊值中保留一端的完整素支撑。它和只用两端低次剩余、又无极点的统一界是不同条件。


## 5. 应用补充：固定单项支撑时的全部有理原点有效枚举

2026-12-07。以上指数界继续有效。本附录额外恢复原点本身的高度：不只控制 $p$，而是对全部原分母给有效有限的 $j$ 不变量列表。完整源 [有效全有理高度稿](../notes/2026-12-07-effective-height-bounds-for-all-original-rational-points-with-one-fixed-coefficient-support.md)，commit fe2dd75c639b97190fe9eb5c13ee985233bc0590，blob 2c1b7a8040d07fb8b031e81a1790b6c473ca2f10，root 全文核读；global 独核。

采用本页的 $R,R_e,m,n,T$，记
$$
U=R(6m)R_2(T),\quad V=R_3(m)R(6T),\quad D=\min(U,V),\quad s_D=1+\omega(D).
$$
任何实际异常 $p>37$ 都给
$$
h(J)\le3(18s_D)^{378p^3s_D}D^{459p^2}1728^{18p^2}
+\log(3456D^2).
\tag{2099.3}
$$
非整时与本页有效 $p$ 界合并；整时直接在以下论证中取指数 $e=3$。故有绝对有效 $C$ 使
$$
\log(2+h(J))\le(2D)^C.
\tag{2099.4}
$$
于是给定 $D\le D_0$，枚举所有满足显式高度界的既约 $m/n$ 就覆盖全部可能异常原点，再用本页异常素数上界和有限除域算法可筛出所需原集合。没有声称此枚举在实践上很小。

root 直接读 [Bérczes 等，Theorem 2.1(i)、2.2 及 Proposition 4.3](https://arxiv.org/pdf/2310.09704)，核对 $S$-范数定义、$f^*$ 的首系数、三单根的 $(2,2,2)$ 例外门和全部数值指数。式 (2099.3) 的 $378,459,18$ 分别来自
$$14\cdot3^3,\qquad 2(8\cdot3^3)+3\cdot3^2,\qquad2\cdot3^2.$$
这三个指数没有隐去未知调节子。对可变 $x,y$，必须以原分解中的 $S$-范数控制右侧系数，而不是其无界通常高度。

下文是完整证明。最后的 Pell 例只说明**撤掉异常 Galois 前提后**不能将平方分母的 $V$ 界换成 $D$，不是原异常反例。

### Effective height bounds for all original rational points with one fixed coefficient support

Let $J=m/n$ in lowest terms, $n>0$, and let $T=m-1728n$. Exclude $mT=0$. For a nonzero integer $a$, let $R(a)$ be the product of its distinct prime divisors and $R_e(a)$ the product of those primes whose valuation in $a$ is not divisible by $e$. Set
$$
 U=R(6m)R_2(T),\qquad V=R_3(m)R(6T),\qquad
 D=\min(U,V),\qquad s_D=1+\omega(D).
$$
Here $h(m/n)=\log\max(|m|,n)$. For any prime $p>37$ exceptional for an original non-CM elliptic curve over $\mathbf Q$ of invariant $J$, one has
$$
 h(J)\le 3(18s_D)^{378p^3s_D}D^{459p^2}1728^{18p^2}
                  +\log(3456D^2).                                      \tag{1}
$$
Consequently $h(J)\le (2D)^{C p^3}$ and $\log(2+h(J))\le (2D)^{C'}$ with absolute effective constants. The least exceptional prime can be used in (1). In particular a fixed bound on $D$ leaves an effectively computable finite set of **rational $j$-invariants**, with arbitrary original denominators. R2099 gives an effective bound for the exceptional prime powers and their product; that conclusion alone does not furnish an effective rational-point list.

There are two useful statements independent of the Galois hypothesis. When $n$ is a cube, $h(J)\le (2D)^C$ with an absolute effective $C$. When $n$ is a square, $h(J)\le (2V)^C$. The first assertion includes $n=1$. The same proof gives $h(J)\le(2D)^{C e^3}$ if $n$ is an $e$-th power with $e\ge3$.

#### Recovering the point from each superelliptic equation

For the Galois assertion write $n=B^p$ using the original Tate denominator law at every pole. Below we may more generally put $n=B^e$ for any given $e\ge2$. The choice $B=1$ is allowed here. For an effective bound for $e$ when $B>1$ and $e=p$, we use the bound of R2099. [R2099 source and integral Tate denominator argument](../notes/2026-12-07-two-effective-denominator-free-support-bounds-for-all-original-exceptional-levels.md)

First write $m=ax^2$, $T=dy^2$, with signed squarefree $a,d$ and positive $x,y$. Set $z=y/x$, let $S$ consist of infinity and the prime divisors of $x$, and use $N_S$ for the absolute $S$-norm. Then $z,B\in\mathbf Z_S$ and
$$
 f(z)=dz^2-a=bB^e,\qquad b=-1728/x^2,\quad
 J=\frac{1728a}{a-dz^2}.                                                \tag{2}
$$
The rational function on the right eliminates both $x$ and $y$. Its denominator is nonzero because $n>0$. Both $|a|,|d|$ are at most $U$, $\prod_{q\in S,\,q<\infty}q\le U$, and $N_S(b)\le1728$. For the latter use the product formula: at all places outside $S$ the coefficient has the same valuations as $1728$.

Alternatively write $m=ax^3$, $T=dy^3$, where $a,d$ are signed cube-free integers and $x,y>0$. This time set $z=x/y$, and let $S$ contain infinity and the prime divisors of $y$. Then
$$
 f(z)=az^3-d=bB^e,\qquad b=1728/y^3,\quad
 J=\frac{1728az^3}{az^3-d}.                                             \tag{3}
$$
Here $\max(|a|,|d|)\le V^2$, the finite-prime product of $S$ is at most $V$, and $N_S(b)\le1728$. In both charts $f$ has simple roots since $ad\ne0$. For $n>1$ one also has $B\notin\mathbf Z_S^\times$: $\gcd(m,n)=\gcd(T,n)=1$ and $B>1$.

Use the chart with smaller support input $D$. Let $r=2$ or $3$ be its degree and $s=|S|\le s_D$. The multiplicative polynomial height satisfies $H(f)\le D^2$. Proposition 4.3 of Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, specialized to $\mathbf Q$, gives for $e\ge3$
$$
 h(z)\le(6rs)^{14e^3 r^3s}H(f)^{8e^2r^3}
               Q_S^{3e^2r^2}N_S(b)^{2e^2r^2},\quad
 Q_S=\prod_{q\in S,\,q<\infty}q .
$$
It is the $S$-norm here that permits unbounded valuations at the primes dividing $x$ or $y$. The rational height inequalities applied to $J=1728/(1-T/m)$ give $h(J)\le r h(z)+\log(3456D^2)$, since $T/m=(d/a)z^{\pm r}$ in the corresponding chart. This proves (1) and the analogous assertion with $e$ in place of $p$. Since $s_D\log(18s_D)\ll\log(2D)$ (bound the product of $\omega(D)$ distinct primes by the factorial from below), the power-law statements follow. [Bérczes et al., Proposition 4.3, p. 19](https://arxiv.org/pdf/2310.09704#page=19)

For $e=2$ use only (3), even if $U$ is smaller. The three simple roots of the cubic give the LeVeque tuple $(2,2,2)$, so Theorem 2.1(i) of the same paper gives $h(z)\le (2V)^C$. Its polynomial $f^*$ is precisely $f$ for a separable polynomial, including its leading coefficient. Formula (3) gives the asserted height for $J$. The quadratic chart at exponent two does not satisfy that hypothesis. [Bérczes et al., Theorem 2.1(i), p. 4](https://arxiv.org/pdf/2310.09704#page=4)

The support distinction in the unconditional square statement is necessary. Take $m=-1$ and $n=B^2$ with $u^2-1728B^2=1$. There are infinitely many such $B>0$: the coefficients of $(2+\sqrt3)^{12k}=u+24B\sqrt3$ are integers of this form since $(2+\sqrt3)^4=97+56\sqrt3\equiv1+8\sqrt3\bmod24$ and its cube is $1\bmod24$. Then $T=-u^2$, $U=6$, and $h(-1/B^2)$ is unbounded. Under the exceptional Galois hypothesis (1) and R2099 leave only an effective finite set in this Pell sequence.

#### The finite set and primitive short models

For $n>1$ and exceptional $p$, Theorem 2.2 of the same paper, as used in R2099, bounds $p\le2C_0\log C_0$ in either chart. One explicit common majorant in the smaller chart is
$$
 C_0
 =4^{108s_D}(90s_D)^{114s_D}D^{81}
       (\log^* D)^{9s_D}\log(1728),\qquad \log^*t=\max(1,\log t).
$$
This uses $r\le3$, $H(f)\le D^2$, largest finite prime at most $D$, and $N_S(b)\le1728$. Thus $C_0\le (2D)^{C''}$ effectively. For $n=1$ use (1) with $e=3$ directly. Given a bound $D\le D_0$, this yields an explicit uniform bound on $\max(|m|,n)$ by exponentiating the logarithmic height bound. Enumerate coprime $m,n$ up to it and retain the specified support. The computed list contains the full exceptional set. If that set itself is desired, R2099 bounds the relevant primes also for integral $J$; for each candidate $J$ the normalizer condition can be tested by finite division-field arithmetic. Quadratic twisting preserves this projective condition. These assertions give effectivity and impose no practical size claim on the list. [Bérczes et al., Theorem 2.2](https://arxiv.org/pdf/2310.09704#page=5)

For an integral Weierstrass equation, put $g=\gcd(|c_4|^3,|\Delta|)$. Then $m=\operatorname{sgn}(\Delta)c_4^3/g$ and $T=\operatorname{sgn}(\Delta)c_6^2/g$. Since $g$ divides both $c_4^3$ and $c_6^2$, one has $U\le R(6c_4)^2$ and $V\le R(6c_6)^2$. Hence a fixed finite prime support for **either** nonzero integral invariant permits an effective finite list of original rational $J$, with arbitrary valuations on the support and an unrestricted other invariant and denominator. The two model choices may be optimized independently on the rational twist class as in R2099.

There is also an effective finite set of actual primitive pairs $A,B$ for the short model $y^2=X^3+AX+B$, under either support restriction. Indeed an enumerated non-CM value $J$ fixes
$$
             \frac{B^2}{A^3}=\frac4{27}\left(\frac{1728}{J}-1\right).
$$
For $\gcd(A,B)=1$, the right side in lowest terms determines $|B|^2$, $|A|^3$ and the sign of $A$. There are at most two choices of the primitive pair. For arbitrary nonprimitive short models the finite statement is about $j$-invariants.
