# 全局缺口：固定秩至少二曲线的通常主部

进行中（Astra-rank2-Sha-405cb21f-20261207）。主目标未完成。须有一条固定的有理椭圆曲线 $E$，$\operatorname{rank}E(\mathbf Q)\ge2$，并在无穷多个不同研究素数处满足
$$
        \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
                         =\operatorname{rank}E(\mathbf Q).
$$
允许有限主部非平凡。固定有限族中每次至少一条通过也足够。以前完整清单保存在 [本次重排前的 GAPS](notes/2026-12-10-gaps-before-original-finite-layer-and-cubic-field.md)；详细定义及下一计算见 [open](open.md)。

## 惯性原配对与整轨道逆差分

- [惯性原配对](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)通过两次 Cartier 把 $p^2 n$ 项移到权 $p+3$ 的超奇异点求和，只需线性范围内的真 CM 乘积。[同一调和数矩阵](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)和[两条固定二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)精确给出三次分母的全部权向量。待证无穷多个惯性 $p$ 上保留原权的总和非零。
- [负十一整标量](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)在指定完全分裂素数处给原群总长度的一半。[整轨道的两次逆差分](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)给只问一个真点的筛后判据。尚缺分母在无穷多个研究素数处出现，详见 [问题页](open.md)。

## 分裂导子的二阶矩和点范数

固定 $E=E_{225}$。令 $q$ 在 $K=\mathbf Q(\sqrt{-3})$ 分裂，$m=(q-1)/6$。取模单侧素理想的整条带标记射线轨道 $b_l$，先固定循环生成元，记 $V_i(q)=\sum_l\binom li b_l$。[同时整除](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给出所有充分大的 $p^j\parallel m$、$p\nmid\#E(\mathbf F_q)$ 中原通常主部无限者的乘积整除 $V_2,V_3$ 及其共轭，适用于普通和超奇异两型。[适配的正密度导子](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)上二阶矩在模 $p^j$ 的赋值恰为原群总长度截至 $j$。

**待证命题。** 无穷多个不同 $p$ 各有一个上述 $q$ 和一个 $p$ 上方位置使 $V_2(q)$ 或 $V_3(q)$ 不被 $p^j$ 整除。适配导子对每个 $p$ 存在，尚缺足以排除无穷长度的上界。仅在非平凡角色上非零不够。

另取 $F=\mathbf Q(\sqrt{-71})$ 或 $\mathbf Q(\sqrt{-239})$，$p$ 充分大并在 $K,F$ 分裂。令 $T=\Sha(E/\mathbf Q)[p^\infty]$，$\delta$ 为其余秩，$s_i$ 为其模可除商的成对长度从小到大的部分和。在 $F$ 的平方自由环类导子上只用好素数 $q$，要求在 $F$ 分裂，$p^B\mid q-1$ 且 $p\nmid a_q-2$。[真实 Heegner 迹等式](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)适用于全群环。取次数 $p^B$ 的循环子域 $D/F$，$N$ 是全迹，$M_D=E(D)^\wedge_p$。以下各项在一个这样的 $p$ 上均与 $T$ 有限等价。

1. 某深度某条满轨有 $[\ker(N|M_D):\mathbf Z_p[G]P_D]<p^{2B}$。满轨指导子迹 $P_D$ 的有理轨道维数为 $p^B-1$。[最小指数](notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md)的赋值在[每个深度](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)为 $B\delta+2\sum_i\min(B,s_i)$。
2. 某深度的所有满轨域都有 $NE(D)\not\subset p^B E(F)$。[最大通常限制核](notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md)长度为 $B$ 和原总长度一半的较小值。
3. 对某个 $B$，在导子只用 $q\le X$ 的全部相异次数 $p^B$ 循环域中，不要求满轨，满足上述点范数条件的[比例上极限](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)大于 $1/2$。原群无限时每层至多 $(1+p^{-1}+p^{-2})/p^2$。[两导子四斜率](notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md)也有单独的密度间隔。

**待证命题。** 对无穷多个研究素数实现其中任一项。[固定驯域的紧普遍范数](notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md)及[野一阶矩](notes/2026-12-10-the-full-wild-first-moment-of-relative-points-at-linear-depth.md)能在反分圆塔中描述原可除限制核，还需在原点群控制迹。

## 整个相对点格的双导数

在 $F=\mathbf Q(\sqrt{-11})$，原曲线 $E=E_{225}$，取普通且各 $v\mid p$ 约化无 $p$ 挠的充分大素数，含在 $F$ 与 $\mathbf Q(\sqrt{-3})$ 全分裂的充分大素数。写 $T=\Sha(E/\mathbf Q)[p^\infty]$，$d=2+\dim T[p]$，原余秩 $\delta$，$w=\ell(T/T_{\rm div})/2$。若 $d=2$ 则该处已过。取精度 $b$，用[余维三构造](notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md)的分裂域 $D$ 及反分圆层 $F_m$，令 $L_m=DF_m$。任意足够大 $a$ 和 $m\ge a+b$，[一个实际点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 同时表示整个原 Selmer 群，包含有限项和可除项。域随精度变。

**等价待证命题。** 无穷多个上述 $p$，各有一组精度、域、层及 $V\in E(L_m)$，$\operatorname{Tr}_{L_m/L_a}V=0$，使某个分裂坐标 $i$ 满足
$
  \sum_{\mathbf u,h}u_i\lfloor h/p^a\rfloor\,
            \boldsymbol\sigma^{\mathbf u}\gamma^h V\ne0
                 \quad\bmod p^b E(L_m).
$
这里 $\gamma$ 是野层生成元，$\boldsymbol\sigma$ 是驯层各生成元，各指数取最小非负代表。[全点格矩公式](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)给双导数的总像为 $p^w$ 倍有理点平面（$\delta=0$）或零（$\delta>0$）。$b>w$ 时首个有像的驯次数恰为 $\delta+1$。可以取任意实际相对点，不需要给定 Heegner 系统原始。缺的是无穷多个素数的驯一次实际非零。

## 分裂导子与原通常群

仍取 $E=E_{225}, F=\mathbf Q(\sqrt{-11})$，令 $S_a=\operatorname{Sel}_{p^a}(E/\mathbf Q)$，$M$ 为有理点平面，$T=\Sha(E/\mathbf Q)[p^\infty]$。在 $q$ 分裂于 $F$，$p^a\mid q-1$，$a_q-2$ 为单位时，可用次数 $p^a$ 的分裂导子域。其二次提升障碍与负号生成元配对给 $l_q$。用[任意泛函](notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md)取两处在 $M$ 上互为坐标行。双循环域的通常有限层 Selmer 群 $Y$ 有[交集等式](notes/2026-12-10-the-original-usual-primary-at-every-precision-as-an-intersection-of-two-rotated-field-selmer-groups.md)
$
 z_1(Y[z_2])\cap z_2(Y[z_1])\simeq T[p^a].
$
**等价待证命题。** 无穷多处 $p$ 各有某一层 $a$ 使上述交集被 $p^{a-1}$ 杀掉。换不同的一对导子不改变该判据。

[混合有限与奇异比较](notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md)及[两导子极化](notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)给出
$
 \partial_z R_{J,v}=\eta_p\prod_{q\in J}(a_q-2)\cdot
                 \mathcal J\big(\sum v_q l_q|_M\big),\qquad
            v_p\eta_p=v_p\gamma_p.
$
这里 $R_{J,v}$ 是实际迹，$P_{J,v}$ 是其次数 $p^a$ 域内的整迹零点格。**充分待证命题。** 无穷多个 $p$ 各有一组导子与一个深度使 $R_{J,v}\notin z^2P_{J,v}$。[非挠的分裂迹](notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)给无穷多个 $p$、每个 $p$ 幂次多条 $q$ 使深度一的整除阶小于 $(p-1)/2$。这离阶至多一仍有距离。

## 纯深环类域的点与可除群

[R1683](results/R1683-a-perfect-finite-plane-in-the-pure-deep-tower.md)–[R1688](results/R1688-six-pairs-sharing-a-conductor-in-residual-dimension-four.md) 使 $n=\dim T[p]>0$，$n+2<p$ 时可取 $n$ 条惯性导子和深度 $a$，保留预定自由平面，并以斜率指定平面里的每条满阶线。迹零簇的可除 Selmer 对偶自由秩一，有限商为一对满深度因子。$R/z^n$ 的 Kummer 阶精确为 $p^{a-\min(a,c)}$。$c=0$ 时点群实际充满各层。待证的是原群 $T$ 没有无穷项；即使给定任意一条原类的限制消失域，也要区分其在 $T$ 中是否可除。

## 任意剩余维数的真实旗标与原指数：R1645–60

对 $E_{225}$ 令 $n=\dim\Sha[p]=2k$。在无穷多不同研究素数上，[R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 给 $n\le b_1<(p-1)/2$，$b_1$ 是负十一真实单导子迹的整除阶。[R1659](results/R1659-all-heegner-flag-primaries-and-the-sum-of-higher-lengths.md) 每一步迹零簇通常主部都有限，可选各步最大偶长度超过二的总量至多 $b_1-n$。这还不排除 $b_1=n>0$。

**待证命题。** 无穷多处 $n=0$，或有无穷多处 $n>0$ 且 [R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 的某个末端域可实现至少 $n-1$ 维正号局部缺陷。负号 $n$ 维及其 [R1654](results/R1654-the-terminal-negative-cassels-tate-form.md) 配对已知，不可换符号。[R1660](results/R1660-all-original-lengths-from-the-actual-heegner-derivatives.md) 在末端 $n+1$ 素类非零（例如 $b_1=n$）时，真实导数的深度逐对等于原主部长度尾和。仍须排除开头的无穷项；一次标量非零足够。

**新检验。** 无穷多处 [R1677](results/R1677-the-two-reduced-groups-over-a-prescribed-rational-line.md) 的有理点严格线域里，两符号通常群除去可除部分后生成元个数相等。无需导数非零，负号恰有 $n$ 个，正号少原余秩个。R1675 的辅助缺层全是可除群，故生成元应在有限商上计数。

[R1674](results/R1674-prescribed-selmer-lines-and-exact-cyclic-character-support.md) 在 $c$ 有限时还能把任意原类放入次数 $p^{b+c}$ 的循环限制核，且核与这条线的指数至多 $p^c$。可除类也满足这样的结论。要从此回到原问题，须用实际点群或对偶性控制原有限商上的生成元。

## 实际有限群的全深度检验：R1635–44

**待证命题。** 对无穷多个不同素数 $p$，存在 $j\ge1$，在 [R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md) 所造混合塔的次数 $p^j$ 反射子域 $k$ 上，令 $H=\ker(\operatorname{Tr}:\operatorname{Res}_{k/\mathbf Q}E\to E)$，$C=\Sha(H/\mathbf Q)[p^\infty]$，$\alpha:H\hookrightarrow\operatorname{Res}_{k/\mathbf Q}E$。证明
$
 \operatorname{Pf}\big(\langle\alpha u_i,\alpha u_h\rangle_k\big)_{i,h}
             \ne0\quad\bmod p^j
$
其中 $u_i$ 是 $C$ 任意 $\mathbf Z/p^j$ 基，配对值以 $1/p^j$ 为单位。空矩阵取一。这与完成目标在 $E_{225}$ 上等价。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md) 通过有限交换子指定原 Selmer 群的约化行和核上任意交替提升障碍。R1636 可指定去可除商上的限制核，两个次数 $p$ 域的有限层群阶之比恰为一或 $p^2$。R1639 以两行填满有理点，所有混合方向的新商主部都是原 $\Sha[p]$ 的一个副本；相对像满才给原通常有限。
- R1640 对任意给定的有限组 $p$ 及任意有限深度可共用一对导子。原有限部分长度逐层加一。R1643 在 $p^{j+1}$ 层的真实旋转读出原 Smith 指数及两个点方向。R1644 给 $C$ 自由、秩为 $\dim\Sha(E)[p]$。上述 Pfaffian 非零当且仅当原主部有限且阶小于 $p^{2j}$。增大辅助深度时各层新商均为有限，并不能推出该不等式。
- R1637–38 在负十一环类塔通过双素整商和第三导得到原两类及其混合提升配对；[长 Kummer 轨道](notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md) 给真混合迹非挠与阶数界。原剩余 Selmer 维四时，这些真类在共同扩张中消失不等于它们非可除；仍须证原类在有限商上的可见性，或直接付上面的配对非零。
- R1641–42 给第七 Toda 商的全深避极和同一原矩形的外部 Smith 主项；原两行逐项比较商尚未得到同一估计。R1634 的单方向临界原像需与真实算术系数给出的上界相接。

[早期原比较及未闭命题](notes/2026-12-10-earlier-original-comparisons-before-the-elementary-pencil.md) 保留 R1579–95 的详细入口。

## 原有理类与有限群指数：R1620–34

对满足 R1627 局部行非零、辅助解析秩一的 $(\ell,p)$，记 $k$ 为二面体次数 $p$ 子域、$C=\Sha(H'/\mathbf Q)[p^\infty]$，$V=\Sha(E/k)[p^\infty]/\operatorname{res}\Sha(E/\mathbf Q)[p^\infty]$。**待证无穷多个不同 $p$ 有 $[C:V]\le p$**。二者有限，$V\supset\lambda C$。R1625 已用已发表的一般模数界和筛法给出同一 $p$ 的幂次多个联合无交辅助域；残维等式还不足。R1621 的另一充分命题是无穷多个原交替标量 $c_p\ne0$。R1622、26 的实际迹和判别式 $O(\ell^2)$ 窗测剩余单位，尚缺原始性。R1630 在 $|\Delta|\le\ell^{1/3}$ 的实际 Cartan 迹皆非挠。R1633 排除负311、1511两行（负秩至少三，剩余恒零），保留负71、239两行（解析秩一，同一二面体域主部为零）；待证后一对在无穷多 $p$ 有单位。负11单点 R1631 之阶 $b$ 偶且 $0\le b<(p-1)/2$，待证无穷多个 $b=0$。R1634 的等价命题是 $\operatorname{lcm}_{6\mid n\le X}b_n$ 增长快过每个固定幂。R1632 的105条独立方向尚未给原系数。

[R1627](results/R1627-the-exact-usual-corank-from-two-finite-groups-in-a-dihedral-extension.md) 的等式是 $\log_p[C:V]=d+u_0$，$d$ 是原通常主部余秩且为偶数，$u_0\in\{0,1\}$ 是限制核在除去可除部分后的维数。故这里问的是精确的有限像缺维上界。参考曲线在同一辅助域上的整个主部为零，两个迹零格的局部像却不同。只增加辅助域数目不会自动降低缺维。R1618、28 的分母结论还需要同一有理读数在坏素假设下的非零及足够小的上界；实尾小尚不控制低项。

## 当前缺口：R1596–1617

**同一原曲线与同一素数的判定。** 记 $r=p-\chi_K(p)$，令 $\lambda_i(b)$ 为原 Tate 标量类群第 $b$ 层的降序指数。充分大 $p$ 处以下任一条件成立，当且仅当原主部有限：

- [R1597](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md)：有 $n>0$ 同时被 $L,r$ 整除，深度 $a=1+v_p n$，满足 $v_p(u_{225,n}/u_{5625,n})<2a$；或同样量词下固定导子高权群阶小于 $p^{4a}$。两种约化在充分深时群长恰为比值赋值的两倍。
- [R1598](results/R1598-the-odd-smith-positions-of-the-original-division-class-groups.md)：有 $b$ 满足 $\lambda_3(b)<b$。对调 $u=-1$ 处同一类群的奇数位与偶数位分别给两条局部线的全部有限商；该处奇数位有界不控制 $u=0$ 处第三位。
- [R1603](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md)（只在普通处）：原平凡驯角的对数项与整微分无穷尾之和非零。有限截断的超越性不给极限非零。R1596 非平角的一导和 R1599 去原因子后的首系数也不单独控制这个极限。

**原点与两型。** R1605–08 把原指数一的充分判据扩到两型全部充分大素数，即固定原系数 $H_{1+p-\chi_K(p)}$ 为单位。普通处 R1609 给增长斜率一的对数，未排除额外增长。R1610–12 给整块分母、无标号首圈多项式和 Hasse 线；R1613 的七个二次微分真实共读 $H_{p+2}^2$，密度一的私有双极只证全局独立。R1614 的固定两 Taylor 系数商有同时两型的必非零行列式，缺该式全外素清分母界。R1616 的固定几何周期商有共同分母界，尚不能转给前一逐项商。

**惯性原角的新等价。** [R1615](results/R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md) 给每层有号 CM 和的精确全局极格；[R1617](results/R1617-the-wild-trace-zero-lattice-at-conductor-squared.md) 把原处单位等价于导子 $p^2$ 的真实目标对数在指定驯角生成完整野迹零整格。须在无穷多惯性素数证明这一生成性；仅有非零或其他角生成仍不够。R1600 的伴随位总长度上界仍允许指定位置超出二。

## 命题 I：固定惯性曲线的原中央值

**待证命题。** 对无穷多个惯性素数 $p$，固定 $E_{225}$ 的 $N_p(0)\ne0$。等价地，原整图坐标 $F_p$ 的 $F'_p(0)\ne0$，或完整 Rubin 理想
$$
                      (\mathscr L_{225})=(Y^2\Delta_p^2)
$$
中的 $\Delta_p(0)\ne0$。该等价已付整个通常主部；这里只需非零，不需原值为单位。$\mu_{\Delta_p}=0$ 和 $\Delta_p$ 在某些非平点非零不排除中心零。

**最近真正减少的缺口。** R1563 把原功能放进同一固定有理比值矩阵。原 $89$ 简单极点给线性大小的有效非零行窗和逐列精确 Smith 因子，不再需要只存在而无窗的子式。其首个正 Smith 剩余矩阵又已回到原 degree-$90$ 两条 Taylor 串的 stride 商；完整有限平坦范相位、Néron 坐标和准有理 lift 的额外相位均已保留。这些都是原曲线数据。

**仍欠的具体接口。** 当 $p>2m+1$ 且原主部无限，原两边差分矩阵在除去确定因子后约化为
$$
 \overline S_{ij}
  =\frac{\bar\eta_{i+j+2}}{(i+j+1)(i+j+2)}
  =(i+j)!\,c_p^{-i-j-2}\overline{[V^{i+j+2}]H_p(V)},
$$
其中 $H_p$ 是原 $C,B$ 的 stride-$p+1$ 商。必须证明其真实额外正 Smith 因子、全素分母和同一个非零子式的高度能给严格不等式，或另由原 $H_p$ 排除无穷多个精确中心零。一般二零矩允许首剩余矩阵满秩，故没有一个已证的自动降秩步骤。

有限差分 carry 已减少整数化成本，且一条有理序列的分母素支撑恰读原好素集合。但已完整证明：任意预设导数取零模式，包括只有 $89$ 非零，也能满足这类重构高度界和非零反角证书。因此只调整一般 CRT 常数不能解决命题 I；须继续使用真实有限层数据。

R1566 已付原两截面共同 fiber 的全地方 projective height，参考分母也已估计。若首层非零，$\lambda_p\le(5/8+\eta)(p-1)$；改善来自完整 Cayley 相位与两积短 Teichmüller 斜率计数。仍缺首层整层非零以及从真实 Smith 亏损到中央一导非零的严格比较；特别是坏的 $\lambda_p=2$ 不被这个上界排除。

原首反分圆扩张的参考正规整基给精确余商 $\pi\mathcal O_\zeta/F(\pi)\mathcal O_\zeta$，长度 $v_\pi F(\pi)-1$；全首层野测试也已写成保各自原相位的 $p+1$ 条 isogeny graph。原 degree-$90$ 除子确保正密度 Gaussian ray 的一条补偿 graph 对一固定旧参考平移非零，但尚不能隔离这项与其余 $p$ 项。另原行对称性及总质量零强迫反射中心为偶数，中心奇测试已严格关闭；十三 Hecke 的非中心行剩两个真实配对计数的奇偶，不能由 compact 表单点代替。

### 原整数表增加的全层约束

R1568 对每个惯性 $p>5$ 给真偶球整数矩
$
 a_{p,m}=(-1)^{m-1}p^{1-m}\sum_{k>0}k^2h_{p,m}(k)
       \equiv [S]\Theta_p\pmod{p^m}.
$
原 usual 无限等价每层原和被 $p^{2m-1}$ 整除。完整首球已证明 $17,29,41$ 的 usual 主部有限；这三项有限检验不代替无穷命题。另 mixed $C,B$ 行给单个原 $F'_p(0)$ 的全精度首矩，所有层来自同一旧整有限表示；其精确图标量为 $(-1)^h\rho((Q/p^h)^{-1}\bmod180)$。

$|h_{p,m}|\le(p+1)/3<p/2$ 使 $\Theta_p\bmod p$ 经平衡提升唯一确定整串。下一位是实际首尾 wild digit 的相关加前层 carry；一般 CRT 模型不自动满足此限制。真 norm 纤维上的非恒定性还排除了任何固定平移的渐近周期，故模 $p$ 整串在任意生成元下非有理。这些约束仍允许增广处 $S^2$ 因子。现在缺的是在无穷多个 $p$ 上至少一个真实层的增强整除失败，须使用原 $E_{225}$ 的具体旧向量。

### 固定 CM 标量与全局乘积的新等价入口

R1570 的完整 principal 家族和有向 split-shell 变换把原所有旧坐标置于固定 CM 整格。真实参考 $R_0$ 的绝对 old 角色经完整 $7/13/19$ 核迹校准，唯一载体是 $E_9$；每个 finite row 和完整 signed family 都保同一个受限 $f_9$ Fourier 形状。唯一未证标量仍是原 $F'_p(0)$。三次域的 degree-$27$ isogeny 保 entire usual Sha，且非平 $S_3$ 投影严格杀掉 $E_9(\mathbf Q)$ 的点；原两点的三嵌入线性 logarithm 矩阵秩不超过一。不能把固定载体的已知秩一结论转成原秩二上界。R1568 的完整谱已回写保留真实参考与单位 frame 的 $UU^\iota$ 因子；一导不变。

R1571 将命题 I 精确变为固定范数一乘积 $u_{n,c}\in K^\times$ 的条件：坏 $p$ 当且仅当全部
$
 I_{p,c}(q)-p^{-2}I_{p,c/p}(q^{p^2})\in\mathcal O_{K,p}[[q]],\quad
 I_{p,c}=\sum_n\log_p(u_{n,c})q^n/n .
$
原全部 Eichler primitive 的统一有界性已是等价，非零时实际 $q^{p^{2h}}$ 队列给 sharp 无界分母。固定 $K(E_1[180])$ 的全 places 正常基使 Frobenius 编码也固定，给真 Dwork 指数整性。实际 split-prime valuations 又证明前 $X$ 原系数群秩 $\gg X/\log X$、并在各原 $p^k$ 进度给饱和 Kummer 块。坏素数时这些真块在 $p$ 全裂，全局独立未给局部矛盾。

**具体剩余。** 须在原乘积/原 Hecke 分量上证明无穷多个 $p$ 的整性失败，或构造与原标量同一的派生互反及上界。固定数域、CM 空间和正常基均已付，$\log_p$ 实现仍随 $p$；尚没有可直接使用固定代数连接定理的同一代数形式芽。

## 命题 II：固定普通曲线的原投影非零

**待证命题。** 在完整旧射线上，无穷多个普通 $p$ 的原平 tame 测度满足 $\operatorname{ord}_{X=1}\Theta_f<4$。原通常主部无限迫此阶至少四，所以二阶非零是一个充分的具体目标。

**已付的全测度输入。** 对 $\alpha+\beta=a_p,\ \alpha\beta=p,\ \alpha$ 为单位，
$$
 (1+U)e_{\rm ord}\mathcal F
       =\frac{12\alpha^2}{\alpha-\beta}\Theta_f g_\alpha,\qquad
 \operatorname{Tr}_{K_0(p^a)}^K F_\chi
       =12\alpha^a\Theta_f(\chi)g .
$$
两 quaternion 坐标、非单位 parent、概率球平均的导子损失和原 $g$-投影都已支付。固定范数 $13,19$ 的 raw 对数平方非零还没有传到上述投影后的系数。

**新等价数据的充分入口。** R1565 用 $\ell=x^3+30y^3$ 的实际正秩参考曲线，只在一个新分裂素数分歧。真 disk/annulus 积分把测试降为单一 CM 方向的完整三次加权除点迹。even spheres 的二阶误差统一为 $p^{n+1}$。保 Gauss 后的迹 $X_r$ 经显式缩放
$$
            Y_r=b^r(\sqrt[3]b)^eX_r\in\mathcal O_{F_*}[S^{-1}]
$$
落在一个固定数域的固定 $S$ 整环；这里 $F_*,S$ 均不随研究 $p$、辅助 $\ell$、壳 $n$ 或深度 $r$ 改变。原通常主部无限迫 $v_p(Y_r)\ge n+1$。

因此足够证明：对无穷多个研究 $p$，有一个合格 $\ell$、偶 $n\ge4$ 和 $r\ge0$ 使真实 $v_p(Y_r)<n+1$。辅助 $\ell$ 可以随 $p$ 变，第一椭圆因子始终固定。connected 侧的整迹和相反侧的局部成本已付；非零仍未付。加深同一 $\ell$ 只给按显式单位成比例的同一二阶读取，并不产生独立约束。

R1565 已付辅助素数等于研究 $p=x^3+30y^3$ 的完整 ordinary newvector 比较：$B_{a,i}=\iota B_{a,2a-i}$，$2\operatorname{ord}B_{a,i}=d_i+d_{2a-i}$。原坏条件 $d_0\ge4$ 和实际正秩同伴 $d_2\ge2$ 迫配对 $B_{1,0},B_{1,2}$ 二阶消。正确 dual、两 Gauss 和完整旧 theta 曲面的单位扭点和给任意偶导子的显式公式，分母成本只有两个研究素数位。另一充分入口因此是证明无穷多个这类素值的同一配对二阶非零。该非零尚未付；首层整格与低秩推前继续推导。

R1567 已付充分大 $p\equiv7\pmod {12}$ 的全部有限 tame/wild 角色，保实际单位根 $\alpha\theta(u^2)$。原坏条件迫真二维整测度首变量二重增广。完整旧匹配进一步确定原截面为同一 $U_{225}$ 的纯张量，所以该测度的独立两坐标是 $C_0\mathscr U_p\otimes\mathscr U_p$，真正未证的是无穷 $p$ 的 $\mathscr U'_p(0)\ne0$。原混合高度比较已给此非零与 usual 有限的等价；第二槽全部角色仍重复读同一第一槽。

norm-$13,19$ 的完整紧平均与真实球伸缩已付，结果只为同一两一元因子的有限群环倍；raw 非零不能保留下来降低原零阶。ratio 回绕矩的对侧亏至多两位与固定域亦已付；实际字母压组后的 $O_p(p^{n/2})$ 高度恰在临界，归一有界格等价于系数零，未给非零矛盾。不能再把增加角色、单个六维迹空间或临界有界性当作已取得的严格增益。

### 原普通留数与同一 Frobenius 的两条输入

R1567 的原两个正权给整有限域读数
$
 y_p=[t^{2k}]CV_0-d_k[t^k]C\log V_0,\qquad p=6k+1,
$
其中 $C=P_{225}^{*}(t)L^{90}(1+t)^{-1/2}$、$V_0=V-d_kt^k/p$。原 usual 无限迫 $y_p=0$。第三个真实权在固定分裂射线上还给 $y_p=d_k(C_k/p-[t^k]C\log V_0)$，消去了此前两个可能斜率；未把首精度为零改写成 usual 无限。

固定坐标曲线 $E_1$ 的同一 CM Frobenius 的完整分母给 $Q_p$，monic 分子给 $N_\pi=(1-x^{-p}A_\pi)/(2p)$。所需全部 sigma jet 与缺位常数均已付，后者由原三挠点精确为 $d_kq_p(2)/3$。保原 $225$ 多项式后构成两固定极点的 $\Psi_p$，对 $p>110$ 完整 $\mathcal C_p^2\Psi_p=y_p\,dt/t$。仍缺无穷 $p$ 的该原留数非零或原一导的高精度非零；随 $p$ 的完整 Cartier 像零尚不能调用固定连接的 $p$-curvature 定理。

### 全部移动除子的固定 sigma 表达与两型同矩阵

R1569 已对整批移动根带真实重数作转移：非原点贡献是固定 $H[z^{p-1}]U\log(\sigma/z)$，原点给互补高半，二者合成原留数。深 étale 网格上的单位和无权非零 trace 不替代这些带权项。固定 $Z_k$ 同时给 $p=6k\pm1$ 的必要坏可除，且完整有理矩阵 $Z_{k,m}$ 的每坏素整行有增强整除；在 $m=p^a$ 的真斜率精确读通常有限性。原 theta 的磁平移与严格不同的复增长率已证明所有有限行在任意截尾后独立。仍缺统一有效见证列及同一个子式的全部外素分母成本和严格比较；不能只数 native 素数上的额外因子。

## 命题 III：固定两曲线的十三端点不全为零

**待证命题。** 对无穷多个充分大惯性 $p$，degree-$962$ 的真实十三个平移 $u_t$ 至少有一个原端点非零。全部十三个原端点同时为零，当且仅当 $E_{37}$ 与 $E_{81289}$ 的两个原端点同时为零。

**已付。** 两曲线各有两个独立有理点。完整十三维 Heisenberg 模在原旋转权零处只有这两个 first-character 目标；没有未登记的 rank-zero 余槽。真实 $13,37$ ramified tests、共轭和有理下降、旧 Euler 因子与曲率标尺已给
$$
       \operatorname{ord}_{\gamma-1}\mathscr L_{E_B}
                      =2\operatorname{ord}_{X=0}M_{d_B,V_B},
                       \qquad B=37,81289 .
$$
任何一个平移端点非零即给其中一条通常 Selmer 余秩二。有限抽屉原理会给一条固定曲线和无穷素数，不需要先固定平移编号。

**仍欠。** 群作用不可约不能保证这个特殊端点评价在整个模上非零：十三个质量本来全零，两个原未知数可能同时为零。交换 split axes、固定一阶 Lie 导数非零也不能移除原角色条件。

新的两个非零权四中心值和固定 balanced CM 三重积已完整识别。三重积确含两个原椭圆因子，余因子 sign minus，所以总中心解析阶至少五。四次环类 Artin 收缩把七项修正对角送到两个原曲线上的固定代数系数有理点。解析子群定理证明任一这样的固定点投影若 strict 就为零，联合两曲线的代数线性补偿也不例外。现有一阶对角高度和要求另外三个中央值非零的低秩定理不给原两槽上界。尚需真正随 $p$ 的派生互反律和非零，或直接完成十三端点命题。

## 其他接口与全局判断

原 Euler 核方向还有同一原子式的全素负格和比较商正 Smith 成本。56 个有限精确证书只证其明确尺寸，不替代该渐近命题；首圈 log 不能删掉。固定 Heegner 塔已给变域非平底角色上的无界 $p$ usual 活性，返回 $\mathbf Q$ 的平凡槽仍缺上界。

这一轮减少了原有限层矩阵、完整 ordinary 投影、移动三次迹的域度/分母以及双曲线 usual 比较的辅助缺口。三个核心命题中的“无穷研究素数上原值非零或通常 Selmer 余秩二”仍未证明。新增参数和角色已明确哪些只读同一未知值；继续工作集中于真实原矩阵、单向三次迹和固定两曲线，不以案例数量或有限验证代替目标。
