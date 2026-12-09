# Serre 一致性的全局缺口与两个跨素数判据

2026-12-04（UTC+8）。全局审查。主问题未解。下文把已发表的统一下界、仓库各路线的适用域、仍须证明的相反方向分别标明。没有将全部仓库结果当作一个已证的蕴涵链。

## 1. 完成标准只有一个剩余像

记 $N_p$ 为作用于 $\mathbf F_{p^2}$ 的非分裂 Cartan 正规化子，$C_p=\mathbf F_{p^2}^{\times}$ 为其 Cartan。令
$$
\mathcal J_p=\{j(P): P\in X_{\rm ns}^{+}(p)(\mathbf Q),\ 
            P\text{ 非尖点且非 CM}\}.
$$
对于 $p>37$，主目标等价于集合 $\{p:\mathcal J_p\ne\varnothing\}$ 有限。反面要给出无界的一列这样的素数及实际有理点。理由是 $N_p$ 包含标量、行列式满；非 CM 的有理 $j$ 有有理模型，所有这样的模型为二次扭，落在 $N_p$ 的条件在扭下不变。Furio–Lombardo 定理 1.5 给出此时不满射的像恰为 $N_p$ 的共轭。Borel、分裂 Cartan 正规化子、例外像及非分裂正规化子中的真子群均已排。Le Fourn–Lemos 的 $j$ 整结论有额外的指数三像 $G(p)$ 假设；它不提供 $\mathcal J_p\subseteq\mathbf Z$。见 [Furio–Lombardo，修订稿定理 1.3、1.5](https://arxiv.org/pdf/2305.17780)。

可以把剩余命题写成两个确切命题，即 $\{p:\mathcal J_p\cap\mathbf Z\ne\varnothing\}$ 有限，及 $\{p:\mathcal J_p\setminus\mathbf Z\ne\varnothing\}$ 有限。每个固定 $p$ 的点集有限并不推出任何一个投影有限。跨层的必要条件如果仅排固定数据，应明确数据依赖的常数。

## 2. 指定四条 Mordell 曲线究竟覆盖什么

这里只梳理 [R1331](../results/R1331-original-fixed-cube-class-CM-comparison-and-four-entangled-fields.md)、[R1335](../results/R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md)、[R1336](../results/R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的量词与所声称的两方向，未重新证明其整条模性及降层链。

* R1331 先固定二挠置换符号的域 $k$ 与立方类 $[c]=[j(E)]\in\mathbf Q^{\times}/\mathbf Q^{\times3}$。其阈值是 $C(k,[c])$。对超过该阈值的异常，结论要求 $[c]=1$、$k=K=\mathbf Q(\sqrt{-d})$、$d\in\{19,43,67,163\}$，且有同一个有理二次扭 $F$ 及标记 $F[6p]\simeq A_d[6p]$。$K$ 为正规化子商域。开头没有给这些阈值的共同上界。
* 在这个有标记的分支，取 $M_d:y^2=x^3+27d^3$ 的指定生成元 $G_d$，令 $B_u$ 为 $x(uG_d)$ 的既约分母的平方根。R1335 将无界异常序列送到素数 $r,p\to\infty$ 及 $B_r=Z^p>1$。这里 $r$ 是原指标的最大素因子，与异常素数 $p$ 可以不同。R1336 则对各自充分大的素数 $r,p$ 从此等式在同一有理非 CM 曲线 $F_r$ 上重建两份标记。故一列真实完幂若具有 $p\to\infty$，足以给主问题反例。反过来，仅排同指标 $r=p$ 不能排去全部四列；即使四列所有完幂均已控制，仍需控制变化的 $(k,[c])$。
* [R1793](../results/R1793-original-composite-Frey-marking-and-maximal-Mordell-denominator-power.md) 给最大指数关于 $r=P^+(u)$ 的上界，量级为 $r^2\log\log r/(\log r)^2$。此上界在 $r=p\to\infty$ 时大于 $p$。[R1810](../results/R1810-original-global-tame-parameter-exact-Cartier-kernel-and-fixed-trace.md) 在 $p\equiv11\pmod {12}$ 与四个原输入的假设内计算十一项局部必要条件。其末节仍保留同一算术提升的共同零问题。消去若干系数或有限多个素数，改变的是该分支内的候选；没有因此证明充分大的层 $\mathcal J_p$ 为空。

若四列完幂有限性已有证明，R1331 对每个固定 $(k,[c])$ 将给出异常素数有界。比逐纤维有界更强、又足以接通该路线的缺失命题为：假如异常素数的投影无限，则有一个固定 $(k,[c])$ 的纤维含无界异常素数。固定域结果、有限多次抽样及逐纤维的 Northcott 定理都不给此命题。

## 3. 其余近期推导的末端

| 路线 | 仍须证明的命题及其适用范围 |
|---|---|
| O0 | 在 R1742/R1745 指定的 CM 标记与 $s^p=1-s$ 上，同时排除三条指定等式 $M_i(s)=q_i(s)M_{55}(s)$，或在它们同零时用实际 CM 提升与真实全局条件排除该点。一般超奇点上的函数非零不能给这个点值。 |
| O1/O4 | 对 R1809 所规定的 $p\equiv11\pmod {12}$ 及实际整格共同根，证明下一位方程在同一 $\delta\in\mathbf F_p$ 上无解，即不存在 $\delta$ 使全部实际输入都满足 $N_i+\delta D_i=0$。对 O4 的末端，需证原极像 $E_M$ 上 $\omega_{n-1}|_{E_M}$ 不属低行的张成空间。R1809 计算完整函数式，尚未给限定总行的非零性。 |
| O2/O3 的其他分支 | 在指定 Gaussian 点与真实可出现权的集合上，证明带共同扭标记的读数排除待检纤维；固定低权导数、环境上的秩、有限多素数的交叉值均未给全部指定点的判定。 |
| O5 | 固定曲线 $Y$ 的原证书输入仍欠缺，固定层的 Abel 像／高度判据亦须在实际算术子空间验证。该固定层计算即便闭合，也只给该层。 |
| 全部 $E$ 的类群路线 | R1724 的首个退出类在 $p$ 处至多二次扭即好超奇异的假设下产生全局限制。整 $j$ 时须排其实际射影域 $M$ 的指定商 $\mathrm{Cl}(M)/p\twoheadrightarrow W$，$W$ 为其二维表示；非整时须在真实 Tate 分歧处排相应射线类与局部行。$p\equiv1\pmod{12}$ 满足该处扭条件。R1724 §8 对缺陷 $3,4,6$ 另保 $p$ 的局部行。固定 CM 域上的消失不能外推到这些 $M$。 |

因此这里的 O0–O6 并非一个已经证明穷尽所有 $\mathcal J_p$ 的有限划分。最近两条 R1809/R1810 都有明确的局部计算成果；它们没有从全局清单删掉整 $j$ 或非整 $j$ 的任一命题。参见 [R1809 的 (13) 及其末段](../results/R1809-original-integral-divided-inert-Hecke-operator-and-the-common-second-layer-trace-kernel.md)、[R1724 §8](../results/R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)。

## 4. 两种不同尺度的无条件下界与非显式判据

以下直接使用 Zywina 定理 1.5、Furio–Lombardo 的 2025 年 11 月修订稿定理 2.6、2.9、4.1。后者常数以修订 PDF 为准。设 $j=a/b$ 为既约分数，$b>0$。

**非整分支。** 若 $j\in\mathcal J_p$、$b>1$，Zywina 定理 1.5 对每个 $\ell\mid b$ 给出 $p\mid v_\ell(b)$ 且 $\ell\equiv\pm1\pmod p$。其明列例外对只涉及 $p\le37$。对 $p>37$，$p-1$ 和 $p+1$ 均为大于二的偶数，故每个这样的素数 $\ell\ge2p-1$。于是
$$
             \log b\ \ge\ p\log(2p-1).
$$
比较所需的量只是既约分母。分子的任意大值不进入该不等式。参见 [Zywina，On the surjectivity of mod ℓ representations associated to elliptic curves，定理 1.5、命题 1.8](https://pi.math.cornell.edu/~zywina/papers/EffectiveModl.pdf)。

**整分支。** 设 $p_i\to\infty$、$j_i\in\mathcal J_{p_i}\cap\mathbf Z$，$H_i=\log\max(1,|j_i|)$。则
$$
            \liminf_{i\to\infty}\frac{H_i}{p_i}\ \ge\ \frac{12}{2530}.
$$
证明如下。任意有界的 $H_i$ 只涉及有限个整 $j_i$。每个非 CM $j$ 选择一个有理模型；Serre 的开像定理和标量扭不改变射影像，排除同一个 $j$ 发生在无界素数上。因此 $H_i\to\infty$。在复基本域取 $\tau_i$ 并令 $t_i=2\pi\operatorname{Im}\tau_i$。Furio–Lombardo 的推论 2.7 给 $t_i=H_i+O(1)$，故终于 $t_i\ge30$。其定理 2.9(1) 给稳定 Faltings 高度 $h_F=H_i/12-\tfrac12\log H_i+O(1)$。代入定理 4.1(2) 的 $t_i\ge30$ 版本，得
$$
 p_i<2530\big(H_i/12+2\log p_i+\log H_i+O(1)\big).
$$
若该比率的下极限有限，取趋向该下极限、$H_i/p_i$ 有界的子列；上式除以 $p_i$ 取极限即得。若下极限无穷大结论显然。证明没有把非整有理 $j$ 的实绝对值当作其 Weil 高度。[Furio–Lombardo，定理 2.9、4.1](https://arxiv.org/pdf/2305.17780)。

**待证的充分命题。** 对每个非空层，仅需能选出一个实际非 CM 有理点，不要求控制该层的最大高度。可精确写成：存在 $\eta>0$，若非空层有无限多个，则其中无界多个层各有一个点满足下列至少一项：
$$
\begin{aligned}
b=1,\quad &\log\max(1,|a|)\le(1-\eta)(12/2530)p,\\
b>1,\quad &\log b\le(1-\eta)p\log(2p-1).
\end{aligned}
$$
第二项在任何异常层都违反已证分母下界。第一项沿无界子列违反已证整分支下极限。因此该选点存在性命题蕴涵主目标；若主目标成立其前件为空。此为改写和两条下界，尚无取得所需反方向上界的算术方法。已有指数三覆盖上的 Runge 上界不能用于全正规化子。全正规化子曲线的几何尖点成一个有理 Galois 轨，任何定义于 $\mathbf Q$、仅在尖点有零极点的函数，其除子是该轨各点之和的整倍数；次数为零迫此倍数为零，函数为常数。见 [R4](../results/R4-runge-cover-obstruction.md) 所述单轨障碍。

还可排去一个看似自然的选点方式。若 $p>37$、$j\in\mathcal J_p$，则该椭圆曲线在 $\overline{\mathbf Q}$ 上的同源类中，属于 $\mathbf Q$ 的 $j$ 值只有 $j$。证明：若 $E'$ 有另一个有理 $j'$ 且与 $E$ 几何同源，取其有理模型。由于 $E$ 非 CM，$\operatorname{Hom}_{\overline{\mathbf Q}}(E,E')$ 自由秩一，生成元 $f$ 的 Galois 共轭皆为 $\pm f$。故 $\ker f$ 定义于 $\mathbf Q$。若此核不循环，有限子群结构定理给某素数 $s$ 使 $E[s]\subseteq\ker f$，故 $f$ 经 $[s]$ 分解，与生成元本原性矛盾。若 $j'\ne j$，该有理循环核非平凡，Lemos 的定理排除 $E$ 在 $p>37$ 异常。由此，同一层所需的较小 $j$ 如与原点不同，就必须来自另一几何同源类。Hecke 对应仍能作用于除子和 Jacobian。此论证只排除沿同源轨取得另一个有理 $j$ 的方法。[Lemos，Serre's uniformity conjecture for elliptic curves with rational cyclic isogenies，定理 1.1](https://arxiv.org/abs/1702.01985)

## 5. O6 的 Frobenius 检测怎样对二次扭保持不变

以下是已有局部好扭方法的量词说明。[R1293 §2](../results/R1293-original-fixed-signed-two-division-field-and-effective-disjoint-discriminant.md) 已在原二挠域的三轮换分支取真正的局部好扭。Zywina §1.1 在奇素数及 Kodaira 类型 $I_0,I_0^*$ 的算法中使用同一绝对迹。[R7 §4](../results/R7-simultaneous-local-frobenius-approximation.md) 已在其指定奇素集实现同时平方类。早期 [Frobenius 笔记 §3](2026-11-12-frobenius-route.md) 和 [Chebotarev 笔记 §5](2026-11-12-small-surjective-prime-resume2.md) 也考察预先选定有理模型的好素数。当前摘要中的 $a_q$ 没有指定所用的局部模型；这两种写法的量词不同。

固定 $E/\mathbf Q$、有限素集 $S$。同时规定所有 $q\in S$ 处的二次扭类是可行的：$\mathbf Q_q^{\times2}$ 在 $\mathbf Q_q^\times$ 中开，奇 $q$ 时包含 $1+q\mathbf Z_q$，在 $2$ 处包含 $1+8\mathbf Z_2$。给定每处代表 $d_q\ne0$，有限个开集 $d_q\mathbf Q_q^{\times2}$ 的乘积由弱逼近包含一个对角有理数 $d\ne0$。因此 $E^{(d)}$ 同时实现这些局部扭。

特别对原来已坏的素数取平凡类，对原来好的 $q$ 取 $\mathbf Q_q(\sqrt q)$ 的分歧二次字符。选 $\ell\notin S\cup\{2\}$；若 $E$ 在 $q$ 好，$V_\ell(E)$ 的惯性平凡，扭后惯性含 $-I$，按 Néron–Ogg–Shafarevich 判据约化必坏。于是同一有理 $j$ 总有一个模型在 $S$ 的每处坏。扭对 $E[p]$ 只乘标量，故射影像与正规化子商字符 $\varepsilon$ 不变。若固定某个假想异常层，取 $S=\{q:q<p^2/4\}$ 就可消去原模型的所有好素数。这条形式事实没有构造任何异常曲线。

对 $q\ne p$，定义 $T_q(j)$ 为所有局部二次扭均无好约化时的未定义值；否则取任一好扭 $E'_q$，令 $T_q(j)=|a_q(E'_q)|$。若两个扭均好，它们相差的二次字符在惯性上必平凡：由两份未分歧的 $V_\ell$ 直接读出，取 $\ell\ne q,2$。两者的 Frobenius 迹因而只差符号。由于非 CM 的同 $j$ 模型均为二次扭，这一定义只依赖 $j$ 和 $q$。

可检验的 O6 充分命题为：对每个充分大的假想异常 $(j,p)$，存在 $q\ne p$，$q<p^2/4$，使 $T_q(j)$ 有定义且正，$q$ 在该例实际正规化子商域 $K$ 中未分歧且惰性。证明其充分性只需读同一局部处。外陪集每个元素为 $x\mapsto u x^p$，其平方为标量而其本身非标量，故在奇特征下迹为零。乘上二次扭标量后依然为零，所以 $p\mid a_q(E'_q)$。Hasse 界给 $0<T_q(j)\le2\sqrt q<p$，矛盾。尚缺的是在随 $j,p$ 变化的真实 $K$ 上统一找到这样一个 $q$。R6/R7 已给任意长窗口的 CM 迹模仿；只据抽象二次字符与有限个局部条件，不能得到该存在性。此处没有把一处局部好扭的新表述登记为新的非消失结果。

## 6. 已登记的整 j 导子结果

完整证明移至 [R1815](../results/R1815-original-variable-Cartan-field-and-exact-integral-twist-conductor.md)。它在全部整j、所有p同余类给由j立方支撑和j−1728平方支撑决定的上界；在p≡1 mod12以实际Cartan域给一次有理扭N=D²或4D²及p≤2D。D和支撑无界时尚不能推出绝对界。R15已排的二进判别式指数2不重复登记。

## 7. 外部文献核查

* Furio–Lombardo 的 *On 7-adic Galois representations for elliptic curves over $\mathbf Q$*（2026）确定层 $49$ 的非 CM 点为空，导言仍陈述一般素数问题开放。该固定素数的结论不提供无界素数的空层。[期刊正文](https://doi.org/10.1112/plms.70193)
* Love–Studnia–Vonk 的 *Arithmetic intersections on non-split Cartan modular curves*（2026 预印本）处理不同且互素的两个负基本判别式、水平素数在两域均惰性的 CM 除子，在所有有限素上的算术交数。它提供可与仓库局部高度比较的输入；一般未知非 CM 有理点不满足这两个 CM 输入条件。[作者预印本](https://arxiv.org/abs/2604.06963)
* *Equationless quadratic Chabauty for non-split Cartan modular curves*（2026 预印本）给素水平的计算方法；其参数随模曲线变化。Jaswal 关于层 $121$ 的 2026 年预印本报告固定层的 CM 判定及特定 Hecke 分量的对数／高度赋值比较。要沿这些方法获得一致性，需要对无界水平证明相应全局约束及非 CM 剩余盘的排除。这里未将这两篇预印本用作主问题的已证步骤。[素水平方法](https://arxiv.org/abs/2608.10919)；[层 121 作者稿](https://manvirjaswal.github.io/papers/xns-121/)


## 8. Kisin–Mocz 的同源类 Northcott 定理不提供变化原曲线的阈值

本节只核定外部定理的量词，不新增对原异常素数的排除。主源为 M. Kisin 与 L. Mocz，*The Northcott property in the* $\overline{\mathbf Q}$*-isogeny class of an abelian variety*，Compositio Mathematica **162** (2026)，703–742，[期刊 DOI](https://doi.org/10.1017/S0010437X26103091)，以及[作者完整稿](https://people.math.harvard.edu/~kisin/dvifiles/northcott.pdf)。以下页数按该 38 页作者稿；期刊页码不直接替代稿内页码。

### 8.1 固定对象及固定高度

作者稿 Theorem 2（第 2 页）及 Theorem 3.6.7（第 36 页）的对象是**预先固定的**数域 $K$ 上的阿贝尔簇 $A$。假设 $A$ 满足 Mumford–Tate 猜想，则对每个预先固定的实数 $c$，

$$
 \{A'\in\mathcal I_{\overline K}(A):h_F(A')<c\}

$$
只含有限个几何同构类。这里允许定义 $A'$ 的数域变化，是该定理的重要增量；没有把原来的 $A$ 也列入一个统一量词。Corollary 3（第 2 页）的 Hecke 轨版本同样固定起点 $x_0$ 和高度阈值。

对单个非 CM 椭圆曲线及其平方，Mumford–Tate 猜想已知，因而这个固定对象结论是无条件的。但是，若假想存在 $p_i\to\infty$ 及不同原曲线 $E_i/\mathbf Q$，把 $A_i=E_i^2$ 分别代入所得的是一族不同的有限集合。并没有得到一个共同有限集合，也没有证明某个固定几何同源类承载无界多个 $p_i$。此外，现有原高度、判别式、普通类群商及点本原性结论均没有提供固定的 Faltings 高度上界。

### 8.2 “大素数处有效估计”的确切前件

作者稿 Proposition 6（第 4 页）即 Proposition 3.6.3（第 34 页）断言：对依赖 $A$ 的充分大素数 $p$，任有限子群 $H\subset A[p]$ 或者已在 $K$ 上定义，或者满足

$$
       \frac12-\nu(H)\ \ge\
       \frac{1}{4g[K:\mathbf Q]}-\frac{c_A}{p},
       \qquad g=\dim A.
\tag{19}

$$
其中 $\nu(H)$ 是有限平闭包的局部微分长度经所有 $p$-位及真实 Galois 轨平均所得的斜率；该斜率通过 Faltings 同源高度公式控制 $h_F(A/H)-h_F(A)$。

这里不能只保留右端的维数与数域次数而删去“大素数”的适用前件。证明首先调用 Lemma 3.6.2（第 33–34 页）：存在 Mumford–Tate 群 $G$ 的一个中心覆盖 $\widetilde G\to G$，使得对依赖 $A$ 的充分大 $p$，

$$
 \operatorname{im}(\bar\rho_{A,p})
       \ \supset\
       \operatorname{im}\bigl(\widetilde G(\mathbf F_p)
                         \longrightarrow G(\mathbf F_p)\bigr).
\tag{20}

$$
其证明用 Cadoret–Moonen 的积分与 adelic Mumford–Tate 定理，取得固定点的 adelic Galois 像为开子群；再从这个依赖固定点的开子群去掉有限个素数。Proposition 3.6.3 的证明随后明确使用 (20)，把真实 Galois 平均拆成完整 $\widetilde G(\mathbf F_p)$ 的陪集平均。因而该平均不是在任意小 Galois 像上可直接复用的公式。

特别取非 CM $E$，并在使两个因子同构的固定二次扩张上考虑 $A=E\times E^{(\chi)}\simeq E^2$。其 Mumford–Tate 群的作用是同一 $\mathrm{GL}_2$ 在两个标准表示上的对角作用。中心覆盖在导出群上覆盖 $\mathrm{SL}_2$；由于 $\mathrm{SL}_2$ 单连通，在上述好整模型素数处，(20) 要求原模 $p$ 像包含这个 $\mathrm{SL}_2(\mathbf F_p)$。

而本题的原异常表示在该二次扩张上的像仍包含于一个非分裂 Cartan 正规化子，甚至在其实际正规化子商域上包含于 Cartan。对 $p>3$，这种群的阶整除 $2(p^2-1)$，不能包含阶被 $p$ 整除的 $\mathrm{SL}_2(\mathbf F_p)$。所以在这里想排除的异常素数上，(20) 正是尚未取得、且若成立已经排除该异常的条件。即使能把 (19) 中表示论误差常数另行取成绝对常数，也不能据此使 (20) 的阈值对变化的原 $E$ 一致。

### 8.3 原有理图核还处于定理允许的另一支

由原二次自扭同模构造的图子群，定义在构造中已经指定的基域上。对这种 $H$，Proposition 3.6.3 允许的“$H$ 已在 $K$ 上定义”这一支本身成立；该命题并未在这支给出 (19) 的严格正高度增量。

作者稿 Theorem 3.6.7 的证明先借助固定 $A$ 的 Faltings 有限性，处理或去除非平凡 $K$-稳定子群，再对余下子群使用 (19)。把这一步用于一族随原 $E$ 变化的有理图商，仍需要控制变化的有理同源类，不能从原图核恰在基域上定义得到一致矛盾。

因此，该文既不能把本题已经取得的原 CM 点本原性转成一个全局异常素数上界，也不能把不同原曲线上的有理图商并入一个 Northcott 有限集合。若后续能额外证明所有假想反例来自有限多个几何同源类，或给出一个已满足所需 Galois 像前件的固定对象及统一高度上界，该定理才有新的可消费接口；这些额外命题目前均未证明。本节与第 2、4 节逐纤维有限性的边界一致，不计作 G1 或 G2 的缩小。

