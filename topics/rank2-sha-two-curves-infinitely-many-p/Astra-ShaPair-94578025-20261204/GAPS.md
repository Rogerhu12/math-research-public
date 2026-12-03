# 完成标准及仍待证明的命题

## 通常主群的两个目标

令 $s_d(p)=\operatorname{corank}_{\mathbf Z_p}\mathrm{Sel}_{p^\infty}(E_d/\mathbf Q)$，$d\in\{137,219\}$，各处均取通常 Kummer 条件。两个有理秩都是二。Kummer 正合列给 $s_d(p)=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$。主群的对偶为有限生成 $\mathbf Z_p$ 模，故主群有限恰等价于 $s_d(p)=2$。

1. **未解决。** 对每个有限素数集 $S$，存在 $p\notin S$ 使 $\min_d s_d(p)=2$。容许 $d$ 随 $p$ 在这两个取值中变动。由有限并集的性质，这等价于其中一个固定的 $d$ 对无穷多个 $p$ 成立。
2. **未解决。** 对同一条固定曲线证明存在有限集 $T$，使每个 $p\notin T$ 有 $\Sha(E_d/\mathbf Q)[p]=0$，并证明每个 $p\in T$ 的整个 $p$ 主群有限。这两项合起来才使整个扭群有限。第 1 项所得的无限集合本身不决定 $T$。

## 当前可检验的同一通常群命题（至 R41）

设 $t_d(p)=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$。在固定有限例外外，$t_d(p)=2+\dim_{\mathbf F_p}\Sha(E_d/\mathbf Q)[p]$。对每个固定的充分大 $p$，[R36](results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md) 给出正密度的辅助素数 $q\equiv3\pmod4$、$q\equiv1\pmod p$，可为两条曲线取同一个 $q$。令 $M$ 为 $\mathbf Q(\mu_q)$ 的 $p$ 次子域，$B_d=\ker(\operatorname{Tr}:\operatorname{Res}_{M/\mathbf Q}E_d\to E_d)$，$\pi=\zeta_p-1$。这些 $q$ 的通常 $\operatorname{Sel}_{\pi^\infty}(B_d/\mathbf Q)$ 被 $\pi$ 杀死，恰为 $\mathbf F_p^{t_d(p)}$，并有 $\#\Sha(B_d/\mathbf Q)[p^\infty]=p^{t_d(p)}$。这个长度读出底域残余维数；正密度是固定 $p$ 后对 $q$ 而言。原底域主群有限只需 $s_d(p)=2$。

[R37](results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md) 对每个充分大普通 $p\equiv1\pmod4$ 及每个好惰辅助 $q\equiv3\pmod4$、$p^j\Vert q-1$、$j\ge1$，将原 Mazur–Tate 元素控制到全部 $p^j$ 精度。记 $I\subset\mathbf Z_p[C_{p^j}]$ 为增广理想，$X_d=\mathrm{Sel}_{p^\infty}(E_d/\mathbf Q)^\vee\simeq\mathbf Z_p^{s_d(p)}\oplus\bigoplus_i\mathbf Z/p^{a_{d,i}}$。则
$$
 \Theta_{d,q}\in I^{s_d(p)}\prod_i(I,p^{a_{d,i}}).
$$
因此若其真二次类 $b_{d,q,p}=[\Theta_{d,q}]\in I^2/I^3\simeq\mathbf Z/p^j$ 非零，则 $s_d(p)=2$，且 $v_p(\#\Sha(E_d/\mathbf Q)[p^\infty])\le v_p(b_{d,q,p})<j$。$j>1$ 时，容许 $b_{d,q,p}$ 被 $p$ 整除；若它是单位，R31 的消失结论仍成立。

可以先选 $q$，再从同一个绝对类的阶取研究素数。设 $A=137\cdot219$、$D_1=137,D_2=-219$、$\eta_i=(D_i/\cdot)$。对每个 $q\nmid 2A$、$q\equiv3\pmod4$，令 $n_q=(q-1)/2$，它是奇数。选 $\mathbf F_q^\times/\{\pm1\}$ 的生成元，记 $\operatorname{ind}_q$ 为取值 $\mathbf Z/n_q$ 的指标。定义
$$
 C_q=\sum_{a\in(\mathbf Z/Aq)^\times}(\eta_1(a)+\eta_2(a))
  \binom{\operatorname{ind}_q(a)}2\{\infty,a/(Aq)\}
 \in H_1(X_0(32)(\mathbf C),\mathbf Z/n_q).
$$
取整指标的不同提升所得二项式模 $n_q$ 相同。各 $q$ 剩余类内旧导子的角色和为零，故边界消失。[R31 绝对类补篇 (3)](results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) 是特征零群环恒等式。在固定周期、Euler 常数、等源次数和已列坏素数的有限例外外，它在每个普通 $p^j\Vert n_q$ 上把两个共轭符号分量的二次坐标与原 $b_{d,q,p}$ 逐一相差单位。因此 $p\mid\operatorname{ord}(C_q)$ 时，至少一条原曲线满足 R37 的主群有限判据。降到模 $p$ 得 R31 的 $C_{q,p}$；在全深度上一个非零分量可能降为零。

**未证的充分命题。** 令 $S_0$ 为 R37、R39 的固定例外集合。对每个有限 $S\supseteq S_0$，置 $m_S=\prod_{r\in S,\ r\text{ 奇}}r$。证明存在素数 $q=1+x^2+y^2$，其中 $(x,y)=1$、$q\equiv-1\pmod {m_S}$，且
$$
 C_q\ne 0\quad\text{于 }H_1(X_0(32)(\mathbf C),\mathbf Z/n_q).
$$
[R39](results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) 已给出 $\gg_S X/(\log X)^{3/2}$ 个 $q\le X$ 满足这些素数与表示条件。所有这样的 $q$ 都是惰辅助，且 $n_q$ 的每个素因子都是 $S$ 外的普通素数。因此以上单个非零断言就充分；无需分别证明成功的 $p$ 具有所需的分裂型及支撑。若 $p^j\Vert n_q$ 且 $C_q$ 的 $p$ 分量阶为 $p^e>1$，则两条原通常主群中至少一条的阶的 $p$ 赋值至多 $j-e$。尚未证明对每个 $S$ 有这样的非零循环，也未证明原通常主群有限必有这种见证。

若需预设层数，同一定理允许先固定奇数 $B$，其素因子均普通且在 $S$ 外，改取 $q=1+B(x^2+y^2)$。仍有 $\gg_{S,B} X/(\log X)^{3/2}$ 个允许的 $q\le X$，且 $B\mid n_q$，每个分量按真实深度 $p^j\Vert n_q$ 检验。首要目标只需上段的 $B=1$。同期 [#55 R26](../Astra-ShaPair-83a984dc-20261204/results/R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md) 将同一已刊筛用于分裂辅助的单个 Gaussian 素理想及其 Robert 系统。

| 结果 | 在无穷性论证中已完成的步骤 | 同一对象的待证步骤 |
|---|---|---|
| [R27](results/R27-all-even-digit-boxes-of-the-original-kronecker-kernels.md) | 每个固定大惰 $p$、每个偶数 $h\ge2$，原 $N=p^h$ 方块经指定归一化的单行与联合余秩分别为 $(2p-1)N/p^2$ 与 $4N/p^2$。 | 同一增长子式在两原通常主群共坏时的额外总赋值，并在同一组阶数上超过全素及复处费用。 |
| [R28](results/R28-all-true-central-two-column-minors-and-bounded-cancellation.md) | 同一未平方中央两行的实际两列外积在特征零非零，消去上界适用于这个外积。 | 排除相应模 $p$ 归一化在余有限惰 $p$ 的共同消失。特征零非零本身允许 R28(3) 的下界。 |
| [R29](results/R29-one-global-sign-for-the-original-elliptic-and-theta-roots.md) | 每一颜色在全部真中央权与各惰素分支上只需一个固定相对符号。 | 得到无穷多个研究素数的实际未平方端点非零。 |
| [R30](results/R30-the-original-regular-miller-unit-at-the-second-shell.md) | 计算原径向 Miller 正则单位第二壳，给出统一对数系数界。 | 检出作用于该单位的原 secondary 函数值；单位自身的系数不依赖通常主群是否无限。 |
| [R31](results/R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md)、[绝对类](results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) 与 [R39](results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md) | $p\mid q-1$ 的完整原 Robert 投影、Mazur–Tate 元素与绝对类的标记、Euler 因子和周期已核；惰辅助筛已支付阶的普通素因子支撑。 | 对任给有限 $S$ 在上述筛族证明至少一个原 $C_q\ne0\bmod n_q$。 |
| [R32](results/R32-the-same-original-map-on-a-positive-density-ordinary-ray.md) | 同一个固定映射在全部好惰素及密度 $1/4$ 的普通族上分别无消去地读取相应两行的最小赋值。 | 在该族上对某一原端点给出无穷多个有限赋值；族的密度是读数适用范围。 |

### 原惰素数二次读数在固定 CM 标记处的表示

对每个充分大好惰素数 $p$，取原公共导子 $800$ 映射给出的两个带标记权二形式 $f_d$、原 CM 分裂标架 $x_0$、几何 Ramanujan 导子 $R$ 和 $A=E_{p-1}$。[R40 (2)、(4)](results/R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md) 给出全局 $p$ 整的 $G_{p,d}=(R^{p-1}f_d-A^2f_d)/p$，且 $(RG_{p,d})(x_0)\in pW$。R20 的原第一行恰为 $D_{p,d}=-\bar\lambda\bar\kappa^{p+1}\,\overline{(RG_{p,d})(x_0)/p}$，两个前因子都是单位。由此得到同一个充分命题的另一表示：对每个有限素集 $S$，存在好惰素 $p\notin S$ 和 $d\in\{137,219\}$，使 $(RG_{p,d})(x_0)\notin p^2W$。该非消失仍未证明。

[固定挠点补篇 (6)](results/R40-supplement-fixed-torsion-sums-in-the-original-hecke-error.md) 将 $(T_\ell-\ell^p a_\ell)RG_{p,d}$ 在 $x_0$ 的模 $p$ 误差写为固定挠点横坐标和 $s_C$ 的 Frobenius 与原相邻值 $f_d(C)$ 的加权和，乘以非零因子。[同时非零补篇](results/R40-supplement-simultaneous-nonzero-original-propagation-errors.md) 为每个 $d$ 固定一个分裂素数 $\ell_d\equiv1\pmod{\mathrm{lcm}(N,4)}$，使标记留在原行列式分量；在同一正密度惰素集的指定嵌入，两误差同时非零。因原点 $(RG_{p,d})(x_0)$ 本已落入 $pW$，这个结论检测到 $(T_{\ell_d}RG_{p,d})(x_0)\bmod p$ 的相邻点迹。原点除 $p$ 后的下一位仍需独立控制，故这批正密度素数尚不能计入任何一条原通常主群已证有限的集合。

[R41 (5)–(7)](results/R41-the-supersingular-hecke-correction-on-the-original-witt-lifts.md) 在整个增强超奇异轨迹上用同一项 $2(T_\ell-\ell a_\ell)(z^p f_d)$ 给出各好 $\ell$ 的上述误差。这里 $\eta=(x+z)\omega$，$c=D^{p-1}x$ 是各超奇异纤维的非零常数。对所选 $W_2$ 提升置 $I=z^p-c\overline{A/p}$，则输送到每个 $\ell$ 次相邻标架有 $I'=\ell I$。原 CM 标架及其实际同源输送链均满足 $I=0$，一次除 $p$ 的截面 $\overline{R^p f_d/p}-I f_d$ 具有原归一化 Hecke 特征值 $\ell a_\ell$，修正在原点为零。这给出第一次传播的统一校正。上段未证命题要求在同一原点检出再除一次的 $R^p f_d(x_0)/p^2\bmod p$；一次除法后的 Hecke 迹关系没有确定这一个点的下一位。

### 同期接口的最新归属

- [#53 R11](../Astra-ShaPair-371d49f5-20261204/results/R11-a-full-tame-representative-and-genuine-scalar-transcendence.md) 的全素 $\tau=0$ 作用于选出的单一 CRT 标量。每个固定标量所需的严格 adelic 容量 $>1$ 仍未证明。[#53 R15](../Astra-ShaPair-371d49f5-20261204/results/R15-the-physical-robert-radical-of-the-integral-angular-kato-class.md) 已识别同深度角类的原 Robert 根式。[#53 R16](../Astra-ShaPair-371d49f5-20261204/results/R16-two-actual-auxiliary-divisor-rows-with-zero-class-loss.md) 在每个大分裂 $p$ 可共同选无两行类群损失的辅助 $Q$，使共坏蕴含真正 theta 元素落 $I^3$。二阶系数是否在无穷多个 $p$ 避开这一约束仍未证。
- [#53 R19](../Astra-ShaPair-371d49f5-20261204/results/R19-nonzero-leading-angular-coefficients-on-one-or-two-actual-ratio-fields.md) 对每个充分大普通 $p$ 已取得真正角角色 $\xi=(\psi_1^2\chi_{30003})_p\bmod p$ 的非零首项。其结论是单个分裂辅助 $Q_1$ 的 ratio 二阶项非零，或增选 $Q_2$ 后双 ratio 的 $(2,2)$ 项非零。这解决了角角色自己的非零供给。[R15 残余卷积 (1)](../Astra-ShaPair-371d49f5-20261204/results/R15-supplement-residual-additive-convolution-and-exact-cofactor-components.md) 使用对方的 tame 标记 $A$ 及形式平移 $u+v$；在扩大标记域中投到对方二次角色会消掉原单行的直接分量。仍须构造保留原标记及增广阶的双行比较，才能将角首项用于 $J_{137},J_{219}$ 的共同坏条件。R39 惰辅助上的原 $C_q$ 非零也仍待证明。
- [#55 R32](../Astra-ShaPair-83a984dc-20261204/results/R32-single-inert-auxiliary-hall-projection-vanishes.md) 对应 $p\mid q+1$ 的反圆分投影，其中心恒零。本会 R31 用 $p\mid q-1$。[#55 R33](../Astra-ShaPair-83a984dc-20261204/results/R33-common-primitivity-of-actual-prime-to-p-hall-traces.md) 与 [R34](../Astra-ShaPair-83a984dc-20261204/results/R34-published-euler-system-control-and-genuine-divided-hall-units.md) 给两行共同的本原 Hall 迹与上层类群维数 $\le p-1$。真正二、三阶余矩及底域的 usual 维数上界仍需另证。
- [#55 R35](../Astra-ShaPair-83a984dc-20261204/results/R35-finite-augmentation-sha-and-the-original-cubic-hall-test.md) 及其[有理范数补篇](../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md) 已给 $p$ 次增广因子有限主群与实 Mazur–Tate 范数的比较。本会 R36 构造同时对两条原曲线达到最小相对长度的辅助 $q$；R37 则允许用 $p^j$ 深度处的正赋值二次类直接控制原底域通常主群。

## 可任选的无穷性证书

| 路径 | 现成的通常群比较 | 仍须证明的算术命题 |
|---|---|---|
| 惰素数的 signed Selmer 模 | 对所有充分大惰素数，令 $Y_{d,p}$、$\tau_d(p)$ 取 #16 R42 的原模和局部长度。$\tau_d(p)=0$ 当且仅当原通常主群有限。这个比较容许原特征级数有任意有限增广阶。 | $\forall S$ 有好惰素 $p\notin S$ 使 $\min_d\tau_d(p)=0$。#17 R16 的原中央 Cauchy 平均对某个 $d$ 非零是充分证书，其赋值可为正。 |
| 普通素数的原始读数 | #16 R45–46 给原反圆分系数与 usual 条件的比较，并在指定的普通素集上用固定有理函数表达两个读数。 | 在该素集上对每个有限 $S$ 找 $p\notin S$、某个深度 $h\ge1$，使指定的 $C_{p,h}\ne0$。深度可依赖 $p$。 |
| 整属类的阶，研究素数事后选取 | 取 $D=\mathbf Q(\sqrt{-959})$、$X=X_0(32)$、$H=H_D$、允许的环类导子素数 $q$，$C=\operatorname{Gal}(H_q/H)=\langle\sigma\rangle$、$N=\sum_{j=0}^q\sigma^j$。取实际全属迹 $Y_q$，令 $\alpha_q=Y_q\bmod(\sigma-1)\ker N$。若 $p^j\Vert q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，排除母题的固定例外，则 $p^{j-b}\Sha(E_{137}/\mathbf Q)[p^\infty]=0$。 | 对每个有限 $S$ 找一个允许的 $q$ 使 $\operatorname{ord}(\alpha_q)$ 有 $S$ 外素因子。这里容许只检出 $p$ 部分的某一级，也无须两曲线同时使用。 |

[#16 R42](../Astra-2Sha-a091f83b-20261203/results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md) · [#16 结果索引](../Astra-2Sha-a091f83b-20261203/results.md) · [#17 结果索引](../Astra-ShaPair-4ec5e805-20261203/results.md) · [母题整属类](../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) · [母题任意正阶的 usual 指数界](../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

## 本轮的具体选择

**整属类。** 固定研究素数 $p$，可先选 $\ell\ne p$ 在 $D$ 与 $\mathbf Q(i)$ 中均惰，且 $p\mid\ell+1$，再变 $q\ne\ell$。理想 $(\ell)$ 由有理数生成，故在每个相应 $H_q/D$ 中完全分裂；$X(\mathbf F_{\ell^2})=X[\ell+1]$。模 $p$ 的原导数对应 $W_q=\sum_{j=0}^q j\sigma^jY_q$。若这个原和在某个 $\ell$ 上的约化不在 $pX(\mathbf F_{\ell^2})$，则已给一个非零见证。尚待在无穷多个 $p$ 实现这样的带权和，或者直接检出 $\alpha_q$ 的部分整阶。母题已经能由非零 global 类反选检出它的 $\ell$。现在要控制先给定 $\ell$ 时的 $q$ 分布。#14 R3 证明导子处 $q$ 的局部像在所有深度为零，#14 R4 给出了具有相同特征零角支撑却整类为零的实际相邻点。[#14 R3](../Astra-TwoSha-421b40c0-20261203/results/R3-original-genus-class-is-locally-zero-at-q.md) · [#14 R4](../Astra-TwoSha-421b40c0-20261203/results/R4-height-and-angular-inputs-do-not-detect-the-first-integral-class.md)

**普通素数的固定矩阵。** #14 R69–70 已有所有好有限处整性、指定连续方子式的复上界及矩形截断满行秩。本会 R1 用逐列首个增秩指标，把复上界与有限处整性落实到同一个确实非零的子式 $D_{n,d}$。原证明中选子式的一项缺口关闭。现在要从“两原 usual 余秩在余有限素数同时为正”推出这些同一子式在有限处的总整除超过其阿基米德高度及坏素分母的预算。若预算中没有主项增益，则增加局部矩或算出更多有限素数并不缩短无穷性命题。[#14 R70](../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md)

**外部及其他课题。** Kriz–Nordentoft 的 horizontal $p$-adic $L$-functions 以固定 $p$ 研究不同导子的 Dirichlet 扭中央值。这里还须原环类属迹带权一阶导数。私库 19 个同题会话交接使用的曲线、角色和主群在各自交接中指定。最近的 literal Miller ideal columns（a9286a80bedc）在 $y^2=x^3-1156x$ 的惰素除点域上给已知两点的确切理想及 Kummer 坐标，没有给忠实类群的关系上界，也没有传到两条目标曲线。这些比较目前并未扩大已证明的研究素数集合。[Kriz–Nordentoft, *Horizontal $p$-adic $L$-functions*](https://arxiv.org/abs/2310.20678)

### 同一子式的普通素数估计

本会 R2 对 R1 的同一 $D_{n,d}$ 在所选普通嵌入上证明
$$
\sum_{p\le n,\;p\equiv1\;(4)} v_{\bar\pi}(D_{n,d})\log p\ \ge\ 2n^2\log n-O_d(n^2)
$$
（略固定有限例外）。该下界无须关于 $\Sha$ 的假设。要用乘积公式排除余有限素数同时坏，需按同一数域各地方的标准权重归一化后，与实际首批独立列的下标给出的复上界相比。当前未得到由坏条件产生、能严格越过这个预算的整除增量。[本会 R1](results/R1-first-independent-minor-and-complex-height.md) · [本会 R2](results/R2-ordinary-valuation-of-the-same-nonzero-minor.md)

## 同期会话的可引用接口

普通分裂素数的四次网格使用 #52 R4 补篇的同一非零子式。#53 R1–R2 将实际最早列的阶乘下界落实到每一处，并给出统一正整数范数与共同指标版。设 $E_{p,n}$ 为两条原曲线子式的加权超额估值。若对固定素集 $\mathcal T$ 中的每个共坏 $p$ 有 $E_{p,n}\ge(b_p-o_p(1))n^2$ 于无界 $\mathcal N_p$，且任意有限组 $\mathcal N_p$ 的交无界、$\sum_{p\in\mathcal T} b_p\log p=\infty$，则两曲线不可能在余有限素数上同时坏。这项逐素的算术下界尚未证明。#53 亦在研究 R67 的导子 800 原二次积分。#52 的 R3 给相同原图的固定精度特征零系数式。

惰素的 #17 R27–R28 给出真实局部模 $M=k[[C,Z]]e_1\oplus k[[C,Z]]e_2$。写 $s_d=2+\mathrm{corank}\,\Sha_d[p^\infty]$，则原类 $X_d=P_de_1+Q_de_2$ 满足 $P_d\in\mathfrak m^{s_d}$ 与 $Q_d\in\mathfrak m^{s_d-1}$。在两条均坏时两类在 $M/\mathfrak m^3M$ 中均为零。可用 #16 R14 的固定函数与 #52 R5 的相同残数多项式，将 #17 R26 的真正 signed 分布作用于同一 Kronecker 函数族。特别是 $A_{0,h}$（$h=2,3$）给整数块内 $h_{i,ip}$ 的除 $p^h$ 读数。若在无穷 $p$ 对至少一条曲线证明其中一个不为零，#17 R28 即已给通常主部有限。几何 Kronecker 联合余核的维数没有给这种读数的非零。

原属类另有 #55 R3、R5 的固定 $F=\mathbf Q(\sqrt{-150015})$ 入口。在其允许的环类素数 $q$ 上，$U_q$ 为原半属迹在 $\ker N/(\sigma-1)\ker N$ 中的类，且每个奇 $p$ 有 $v_p(\mathrm{ord}\,U_q)=\max_d v_p(\mathrm{ord}\,\alpha_{d,q})$。若每个有限 $S$ 都有允许 $q$ 使 $\mathrm{ord}\,U_q$ 有 $S$ 外素因子，则得到首要目标。它与 #52 在 $\mathbf Q(\sqrt{-959})$ 的单属类是不同对象。#55 R1–R4 又给了两个通常 Selmer 空间之间的角向连接映射 $\partial_z:S_{137}\to S_{219}^*$。原角向 Kato 生成元的双指数在每个好素数非零，确定系数扩张的归一化。尚须额外的原 Selmer 维数约束以排除两端同时维数至少四。

## 本会原对象的新增边界

R6及其补充在一个固定共同800映射上，同时实现二次端点及全部正中央权的最小赋值；非零仍需证明。R8完整原局部整格的mixed读数有s_d层，但R10给真实联合p²块的完整余核恰(O/p)^4，与bad无关。下一步不能再将matching格p⁴整除充作该联合块的Smith增益；单曲线固定大minor和任意深阶乘正规化须另算。R9固定多角标量方程保留原二次零的解析等价，次二次尾仅先付惰素；尚不满足任何已核横向代数性结论的全部前提。

R13支付固定Euler扩行向量的n!以外o(n)分母，但R14证明任何这样的向量在原坐标有joint τ≥1（U≠0）或≥1/8（U=0）。故不能直接以R13套τ=0的André结论；需另一个实际对象或支付保留的原分母主项。这个限制不否定某个指定分量单独τ=0。

R15把同一原ordinary函数的首壳桥推进至全单位盘，准确条件是闭角群H的所有有限商字符Bχ至少二阶零。usual bad只支付trivial χ；若H=Zp×则足够，只有joint tame满仍可能欠wild字符。#53四角ordinary下筛只给残余满群及发散Σlogp/p，不自动给主单位满群；两种量词不得混同。

R16允许在同一原二次角差分商类中取任意高contact的真实椭圆代表，尾的下确界为零。但每个固定非零代表τ=1/(2a)>0，且固定坏处ρ增长；保持原椭圆n-jet需要an阶，aτ=1/2。必须支付这些同一对象的代价，不能交换“每个固定代表”与“令代表随阶数变化”的量词。

R18将单曲线原p²块的第二Smith层维数压到O(√p)，并定位非例外edge bands；这仍是无条件几何信息。R11/matching的bad额外除性在首Bockstein中被原image/kernel滤过消去，须给真正higher-Smith或同一增长minor的系统增益，不能把该O(√p)直接比较Selmer余秩。

R19真正关闭ordinary **给定全部字符tests**下同一微分向量的整性问题；在H=Zp×且usual bad时无需仅靠半径估计，该p所有原微分系数已整。还需对残余非满群/深principal群的真实费用及惰素给全局o(n)，因为p>n的最优费用仍是max_{m≤n}(2e_p(m)−v(j_m))_+。R16换成高contact真代表不改变这个微分差分类的尾。

R17已把两原映射的相对代数微分完整support接到同一个原非零Δ，并用固定p无关权组保持全素预算。未闭合的算术步骤是：从所有实际T_p小式证明这些同一全局非零数的充分额外估值；T_p的局部moment系数不是全局代数权，不可直接对小式使用乘积公式。

R20将两条原首digit放进同一固定D:v²=1+20u⁸的真实Cartier矩阵。一个充分的待证命题是：无穷多好惰p该第一行非零；矩阵det非零更强也足够。虽然两输入Q在每个大p独立，其de Rham坐标随p变化；D的固定CM Frobenius块非零本身不保证这些指定输入投影非零。更高digit/原K非零仍可使用，首digit零不代表usual∞。
