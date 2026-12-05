# R1929：完整中间纤维、同源根域与实二次分解

2026-12-06（UTC+8），Astra-serre-272e3495-20261206，全局审视。**状态：已证明的结构定理与严格等价化归。** 下文证明全部有理纤维的闭点次数、同源根域的自同构与唯一实二次子域，并核对跨层同源类有限性所需的准确量词。两类异常素数投影的有限性均未证明。

## 1. 两个覆盖及其次数

令 $p>37$，$E/\mathbf Q$ 无 CM。对 $X_0(p^2)$ 上的几何点 $(A,H)$，$H$ 为阶 $p^2$ 循环子群，记 $H[p]$ 为其中阶 $p$ 子群。定义在 $\mathbf Q$ 上的映射为
$$
 m_0(A,H)=j(A/H[p]),\qquad
 m_1(A,P)=j(A/\langle pP\rangle),\quad (A,P)\in X_1(p^2).
$$
前者为两段循环同源链取中间曲线的退化映射，后者经忘掉生成元的自然映射与 $m_0$ 复合。设 $t_p=p(p^2-1)/2$。在 $j(E)$ 上，两个纤维的**全部**闭点次数如下，指数表示相同次数的闭点个数：

| 原模 $p$ 像（共轭意义） | $m_0^{-1}(j(E))$ | $m_1^{-1}(j(E))$ |
|---|---|---|
| $\mathrm{GL}_2(\mathbf F_p)$ | $p(p+1)$，一个 | $pt_p$，一个 |
| 非分裂 Cartan 的满正规化子 $N$ | $p+1$，一个；$2(p+1)$，$(p-1)/2$ 个 | $t_p$，一个；$2t_p$，$(p-1)/2$ 个 |

按 Furio–Lombardo 的定理 1.5，这两行穷尽所有非 CM 有理曲线。下证用到的模 $p^2$ 标量由初等群论得到。[Furio–Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^{+}(p)$*, 修订稿](https://arxiv.org/abs/2305.17780)。

**有序直线对。** 记 $V=E[p]$。在 $V$ 中取不同的两条直线 $C,D$。取 $\phi_C:E\to A_C=E/C$ 及 $\widehat\phi_C:A_C\to E$。则 $H_{C,D}=\widehat\phi_C^{-1}(D)$ 阶 $p^2$，其中包含 $\ker\widehat\phi_C$。它是循环的：否则它等于 $A_C[p]$，而 $\widehat\phi_C(A_C[p])=C\ne D$。反之，给 $(A,H)$ 并把 $A/H[p]$ 与 $E$ 等同，商映射 $\psi:A\to E$ 的对偶核与 $\psi(H)$ 分别给回 $C,D$。若 $\psi(H)=\ker\widehat\psi$，则 $H=A[p]$，与循环矛盾。中间曲线自同构只有 $\{\pm1\}$，换等同不改直线。两个构造相逆且 Galois 等变，纤维为 $p(p+1)$ 个有序相异直线对。无 CM 排除椭圆分歧值，讨论都是几何点的轨道。

满像在有序相异直线对上传递。异常时把射影直线识别为 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$，其阶 $p+1$。选生成元后，射影 $N$ 通过平移与取负作用于 $\mathbf Z/(p+1)$。固定第一条线，第二条的非零差按 $r\sim-r$ 分类。差 $(p+1)/2$ 唯一自反，轨道长 $p+1$。其余 $(p-1)/2$ 种无符号差给长 $2(p+1)$ 的轨道。这即第一张覆盖的两行。

**生成元。** 对每个 $(C,D)$，$X_1$ 纤维是 $H_{C,D}$ 的生成元模 $\{\pm1\}$，大小为 $\varphi(p^2)/2$。每个生成元 $P$ 具有提升 $R\in E[p^2]$：任取 $\phi_C(R)=P$ 的提升，则 $pR=\widehat\phi_C(P)\in D$，从而 $p^2R=0$。故在 $E[p^2]$ 上作用为单位标量 $u$ 的全局 Galois 元固定 $(C,D)$ 且带 $P$ 到 $uP$。足以证全部单位标量出现在模 $p^2$ 像中。

满像情形由 Serre 标准提升引理（$p\ge5$、圆分行列式满）得模 $p^2$ 像满。异常情形记 $G_2$ 为实际模 $p^2$ 像，模 $p$ 约化核为 $1+pW$，$W$ 是由 $N$ 共轭保持的 $\mathbf F_p$-矩阵子空间。因 $\det G_2=(\mathbf Z/p^2)^\times$，且 $G_2/(1+pW)=N$ 阶素于 $p$，$\det(1+pW)$ 是阶 $p$ 的主单位群。故某 $X\in W$ 迹非零。其 $N$ 共轭平均仍在 $W$，迹不变，且中央化 $N$。Cartan 的中央化代数为 $\mathbf F_{p^2}$，再与 Frobenius 交换只剩 $\mathbf F_p$，故该平均为非零标量。因而 $W$ 含完整标量线。对任一剩余非零标量 $a$，从 $N$ 满像取提升 $g=\widetilde a I+pY$，则 $g^p=\widetilde a^p I\bmod p^2$，其仍提升 $a$。结合主标量群即得所有单位标量。于是每个 $m_0$ 轨道之上的全部生成元只成一个 $m_1$ 轨道，接着乘 $\varphi(p^2)/2$ 得表。证明未用 Cartan 塔的分类。

**新曲线的 $j$ 值次数。** 各个 $j(A_C)$ 两两不同。否则由一个同构 $A_C\simeq A_{C'}$ 和 $\widehat\phi_{C'}$ 复合会在 $E$ 上给次数 $p^2$ 的自同态，只能是 $[p]$ 或 $[-p]$。把它同 $\widehat\phi_{C'}\phi_{C'}=[p]$ 比较，相差映射落在有限核中，故为零，得到 $C=C'$。两种剩余群均在各 $C$ 上传递，故 $[\mathbf Q(j(A_C)):\mathbf Q]=p+1$。即使中间 $j(E)$ 为整数，该非 CM 邻居的 $j$ 也不为有理数。

## 2. 在整个有理曲线族上等价或充分的命题

设 $S_p$ 为 $X_1(p^2)$ 中满足 $m_1(x)\in\mathbf Q$ 非 CM 有限 $j$、$[\mathbf Q(x):\mathbf Q]=t_p$ 的闭点集。上表证明对每个 $p>37$，
$$
 m_1(S_p)=\mathcal J_p,\qquad
 |S_p|=|\mathcal J_p|.
$$
同一异常 $j$ 上恰有一个该次数的闭点。全部足够大的 $p$ 有 $S_p=\varnothing$ 与主问题等价。等价地，对所有足够大的 $p$ 及所有这样的 $m_1$ 中间有理值，其纤维的最小闭点次数严格大于 $t_p$。$m_0$ 版本只需超过 $p+1$。整支及非整支分别取 $m_1(x)$ 的整性；所量化的是中间 $j$，两支均被覆盖。

对于足够大的 $p$，$S_p$ 的每个点都是 sporadic，即 $X_1(p^2)$ 上次数不超过它的闭点仅有限多个。Abramovich 的模曲线 gonality 下界给 $\operatorname{gon}_{\mathbf Q}X_1(p^2)\gg [\mathrm{PSL}_2(\mathbf Z):\overline{\Gamma_1(p^2)}]=p^2(p^2-1)/2$。因 $2t_p$ 小于该下界（充分大 $p$），由 Frey 定理得结论。Bourdon–Najman 定理 1.3 证明更一般的充分条件：随 $p$ 变化，在 $X_1(p^2)$ 给出 sporadic 点的非 CM $\mathbf Q$-曲线若只落有限个几何同源类，则 Serre 一致性成立。他们的定理 1.5 对奇次数给排除；本表的邻居次数均为偶数，且 $j(A_C)$ 的次数随 $p$ 增长。[Bourdon–Najman, *Sporadic points of odd degree on $X_1(N)$ coming from $\mathbf Q$-curves*, Algebra & Number Theory 20 (2026), 1901–1936, 定理 1.3、1.5 与 §3](https://web.math.pmf.unizg.hr/~fnajman/Qcurves_final.pdf)。

可将同源类充分条件限制为 $x\in\bigcup_p S_p$ 产生的 $A_C$ 的几何同源类。每类包含原来的非 CM 有理 $j$。同一几何同源类只有有限个有理 $j$：固定一个有理模型，任一到另一有理模型的本原几何同源的核都定义于 $\mathbf Q$，因为两个曲线之间的几何 Hom 为秩一，Galois 只能改变符号。该核是循环的，否则含有某个完整 $E[\ell]$，与本原性矛盾。Mazur–Kenku 的有理循环同源次数分类给有限多个候选核。因此若只有有限个该类，就只有有限个中间有理 $j$，再由 Serre 开像定理逐一得到绝对上界。反之若主目标成立，则只剩有限个 $p$，各 $X_{\rm ns}^+(p)$（$p>37$）种数大于一，由 Faltings 各只给有限个有理点。故这个限制后的同源类有限性亦为等价门。证明其成立所缺的是跨 $p$ 的同源类控制。

## 3. 一个固定无限代数扩张上的模多项式判据

令 $\Omega=\mathbf Q(\sqrt d:d\text{ 为正整数})$，即所有实二次域的合成。对任意 $p>37$、非 CM 有理 $j$，经典模多项式 $\Phi_p(j,Y)$ 在 $\mathbf Q$ 上不可约，其在固定扩张 $\Omega$ 上的因子次数恰如下：

| 模 $p$ 像 | 在 $\Omega$ 上的因子次数 |
|---|---|
| 满像 | $p+1$，一个 |
| 非分裂 Cartan 满正规化子 | $(p+1)/2$，两个 |

证明：根是第一节的 $j(A_C)$，彼此不同且构成一个有理轨道。其分裂域 $L$ 的群为射影像，因为 $\mathrm{PGL}_2(\mathbf F_p)$ 在直线上忠实作用。固定根域 $F=\mathbf Q(j(A_C))=L^H$，$H$ 为顶点稳定子。满像的导群 $\mathrm{PSL}_2(\mathbf F_p)$ 仍在顶点上传递，而 $\Omega$ 为阿贝尔扩张，故不可能使多项式分解。

异常时 $G=\operatorname{Gal}(L/\mathbf Q)=\langle r,s:r^n=s^2=1,\ srs=r^{-1}\rangle$，$n=p+1$，可取 $H=\langle s\rangle$。$G$ 的阿贝尔化为 $C_2^2$，其中恰有一个非平凡二次角色 $\nu$ 在 $H$ 上平凡，它满足 $\nu(r)=-1$。故 $F$ 中恰有一个二次域 $F_2$。复共轭在 $E[p]$ 上有两条特征线（本征值 $1,-1$），从而 $F$ 有实嵌入，$F_2$ 是实二次域。$L\cap\Omega$ 包含 $F_2$，在 $\Omega$ 上轨道只能落在 $\langle r^2\rangle$ 的两个奇偶块中。又因 $\Omega/\mathbf Q$ 阿贝尔，导群 $\langle r^2\rangle$ 仍在像内，它在每块上传递。两个不可约因子的次数因此恰为 $n/2$。

更明确地，设 $\kappa=(\det\bar\rho_{E,p}/p)$ 是行列式的 Legendre 二次角色，$\varepsilon$ 为正规化子商号。二者均降至射影群。一个旋转生成元的行列式为非平方（取 $\mathbf F_{p^2}^\times$ 的生成元，其范数生成 $\mathbf F_p^\times$）；稳定顶点的反射有本征值 $a,-a$，所以 $\kappa(s)=(-1/p)$、$\varepsilon(s)=-1$。这给出
$$
 \nu=\begin{cases}\kappa,&p\equiv1\bmod4,\\
                    \kappa\varepsilon,&p\equiv3\bmod4.
       \end{cases}
$$
特别在 $p\equiv1\bmod4$ 时只需用 $\mathbf Q(\sqrt p)$ 作底域。还有一个仅用根域的判据：满像的点稳定子自正规化（其公共不动顶点唯一），故 $\operatorname{Aut}_{\mathbf Q}F=1$；二面体的反射稳定子正规化商为 $C_2$，由中央对合 $r^{n/2}$ 交换对径顶点，故 $\operatorname{Aut}_{\mathbf Q}F=C_2$。这里用的是 $\operatorname{Aut}_{\mathbf Q}(L^H)=N_G(H)/H$。主目标等价于在一个固定的 $\Omega$ 上，对全体非 CM 有理 $j$ 及充分大 $p$ 的这些特化证明不可约。现有推导给出二择一，没有给出这一方向的跨素数不可约性。

Bourdon–Ejder 对 $X_1(p^a),X_0(p^a)$ 的孤立点分类要求通常的源曲线 $j$ 有理，而第一节中这个 $j$ 的次数是 $p+1$。Calger 的定理 1.1 对所有开子群的有限性先固定 $p$，定理 1.3 限于通常 $j$ 有理的 $X_\Delta(p^a)$。这些量词均不排上表第二行。[Bourdon–Ejder, *Rational isolated $j$-invariants from $X_1(\ell^n)$ and $X_0(\ell^n)$*](https://arxiv.org/abs/2506.19560)；[Calger, *Isolated points on modular curves of prime-power level*, 定理 1.1、1.3](https://arxiv.org/pdf/2512.11996)。

还核过两个与此直接相关的已刊结果。在 $p\equiv1\bmod4$ 时，Najman 的圆分域同源判据研究 $\mathbf Q(\zeta_p)$ 中的一个 $p$-核，即多项式的**一次**因子。此处即使限制到全部阿贝尔扩张，导群 $\langle r^2\rangle$ 仍在每个大小 $(p+1)/2$ 的块上传递，没有一次因子。另一方面，$w_{p^2}$ 将第一节的有序直线对交换次序。异常数据的对径轨在 $X_0^+(p^2)$ 降成一个准确 $(p+1)/2$ 次的闭点；当 $p\equiv1\bmod4$ 此数为奇。这依然大于一，故 Bilu–Parent–Rebolledo 关于 $X_0^+(p^2)(\mathbf Q)$ 的排除不起作用；它也不满足 Bourdon–Najman 在 $X_1$ 上的奇次数点假设。当前缺少对这些无界次数的无序对径轨的全局排除。[Najman, *On $r$-isogenies over $\mathbf Q(\zeta_r)$ of elliptic curves with rational $j$-invariants*, 命题 2.5、备注 2.7](https://arxiv.org/pdf/2307.14131)；[Bilu–Parent–Rebolledo, *Rational points on $X_0^+(p^r)$*, Ann. Inst. Fourier 63 (2013), 957–984](https://doi.org/10.5802/aif.2781)。

Hajir–Wong 的定理 2 直接针对这个模多项式。取他们的 $K=\mathbf Q$ 及每个固定素数 $p\ge23$；其底域 $\widetilde K_p=\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$。除依赖于 $p$ 的有限多个 $\alpha\in\widetilde K_p$ 外，$\Phi_p(\alpha,Y)$ 在该域上不可约且群为 $\mathrm{PSL}_2(\mathbf F_p)$。当 $p\equiv1\bmod4$ 时底域完全吻合。但有限个坏特化允许每一层有一个随 $p$ 变化的非 CM 有理 $\alpha$。其证明使用相应覆盖的亏格与 Faltings，不给横跨不同 $p$ 的坏特化控制。对径点的有理轨道和正是 [R71 §1](../results/R71-necklace-isogeny-polarization-and-level41-spectrum.md) 中 Rebolledo–Wuthrich 对应 $\lambda$ 的除子；其在 Jacobian 上的像落在真正的 $p^2$-new、Fricke $+$ 部分，故投到旧的 $J_0(p)$ 部分的差恒零。把有理点的 Eisenstein 旧商单纯用于该轨道和不能区分这些点。[Hajir–Wong, *Specializations of one-parameter families of polynomials*, Ann. Inst. Fourier 56 (2006), 1127–1163, 定理 2](https://aif.centre-mersenne.org/article/AIF_2006__56_4_1127_0.pdf#page=5)；[Rebolledo–Wuthrich, *A moduli interpretation for the non-split Cartan modular curve*, §4](https://doi.org/10.1017/S0017089517000180)。


## 4. 与完成标准的关系

本条的两个完整轨道表及唯一实二次根域判据同时覆盖原整、非整 $j$。它们提供跨层精确定次对象，但没有证明这些对象在大 $p$ 为空；因此两类异常素数投影仍未有限。旧固定层 Chabauty、固定曲线的孤立点定理、一次因子的圆分域排除均没有被换成跨素数结论。
