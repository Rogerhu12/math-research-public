# Earlier comparisons before the elementary pencil

## 真实剩余命题与本轮变化：R1585–1589

**还没有减少到有限个待验素数。** 以下全用固定的 $E_{225}$，固定 $K=\mathbf Q(\sqrt{-3})$。每条都要求无穷个研究素数；固定辅助素数的角、扩域或同一未知数的不同读数不代替它。

1. [R1585](../results/R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md) 的同一有理多项式 $P_*$，在 $N=6d$ 时直接用零补齐系数。令 $r_p=p-\chi_K(p)$、$D_p=\lfloor N/r_p\rfloor$、$e_p=D_p+v_p(D_p!)$。第一格 $\mathcal M_N$ 在分裂处要求真实单位矩，惯性处用原整系数格；第二格 $\mathcal B_N$ 加上两型本原导数同余。两格的商循环、阶 $B(N)=\prod_{p\notin S}p^{e_p}$，$\log B(N)=\log(N!)+c_SN+O_S(\sqrt N\log N)$。原 $P_*$ 的阶精确为 $\prod_{p\notin S}p^{(e_p-v_p(a_p^*))_+}$，$a_p^*$ 为原 ordinary 对数矩或原惯性一导乘单位。**待证这些阶的素支撑并集无限。** 全部第一格的多项式输入仅有原线；代数芽全为有限个范数一旋转之和，两型一导都只乘系数和。普通有理短代表有兼容余数及指数复界，但未给分数部分的严格节省。
2. [R1588](../results/R1588-integral-traces-and-the-actual-scalar-division-class-groups.md) 取 $p>37$ 和指定 $\mathfrak p\mid p$，$O=\mathcal O_{K,\mathfrak p}^{\wedge}$。$K(E[\mathfrak p^n])$ 的普通类群在原Tate标量下的商为 $C_n$，按范数取极限 $C$。逐层 $C/p^n=C_n$，$\operatorname{rank}_O C=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$。**待证无穷 $p$ 满足 $\operatorname{length}_O C_n-n$ 随 $n$ 有界。** $89$ 的全部商和两独立惯性导子扩域已付，但研究素数未变。
3. [R1587](../results/R1587-the-full-strict-dual-over-one-cyclic-field-and-genuine-usual-comparisons.md) 在普通处取 $F_a=K((\psi\chi_{\rm cyc})\bmod p^a)$。其真 wild $K_2$ 特征商给原严格对偶，补 $\mathfrak p$ 处局部 $K_3$ 标架得到 $\widetilde Y_a$。以 $h=\gamma-(1+p)$ 及两真 tame-symbol 列 $c_1,c_2$ 取商，整等于整个通常 $\Sha[p^a]^\vee$。**待证无穷 $p$ 时这些商的阶随 $a$ 有界。** 同一 $\psi^2$ 权三表示在各线性除点域的有限 BK 群给另一上界，但增长率未付。R1583现已有原两Robert派生类检测 $p^d$ 倍全对偶，所用行数仍依原维数。
4. [R1586](../results/R1586-the-tame-ring-class-characters-of-89-power-order-and-other-small-index-angles.md) 的二次、三次及实际 $89$ 幂角排除非原生素数，负角允许所有 $(L,q+1)\mid i$，参考步长已不丢指数 $89$。[R1589](../results/R1589-rational-pole-corrections-and-the-unchanged-physical-hankel-support.md) 对未改原矩阵给出所有可达角的有理整点极判据；有极排除全尺寸，无极则二次下极限严格正。另两个有理一阶原函数校正保持原生一导，分子公因子的原生坏位精确系数 $1+v_pL$，其余全排。**待证严格小于原必要主项的独立全处上界。** 真实 Lucas 分母未消。R1584 的原比值模 $p$ 已排除有限平移分式，有任意多单位父筒，未给随层正比例。

原 R1575–1584 的全尺寸与有限层输入、各次失败尝试和旧问题页全文均见[本次重排前归档](../notes/2026-12-10-open-before-the-algebraic-classification-and-scalar-class-towers.md)。以下保留三个固定对象与具体待证式。

## 直接剩余命题：R1590–1595

1. **原曲线的同一有限残群。** 对 $p\equiv-1\bmod360$，令 $\alpha=\psi\bmod p$，$\varepsilon=[\alpha]$，$B_p$ 是 $f_p=\theta(\psi\varepsilon^{p-1})$ 在指定系数素位的整个 divisible-coefficient Bloch–Kato Selmer 群。[R1595](../results/R1595-the-conjugate-residual-companions-of-the-original-curve.md) 在这个同余类的所有充分大素数上证明 $L(f_p,1)\ne0$、$B_p$ 有限且 $B_p[p]=\mathrm{Sel}_p(E_{225}/\mathbf Q)$（选定残同构）。**若无穷多个这样的 $p$ 有 $\#B_p[p]<p^4$ 即完成**，因原群有两个独立点且残维数为偶数。有限伴随本身不能控制其阶。普通方向 [R1592](../results/R1592-sublinear-ranks-of-the-original-residual-selmer-groups.md) 给任意固定 $j=0$ 有限族同时的通常残维数上界 $(e^{-\gamma}/2+\epsilon)p/\log\log p$，计数 $X^{1-o(1)}$；还不是常数界。
2. **同一射线的分母。** 普通 $p=\pi a$，$E_1[a^h]$ 上取本原 $Q$，$\Delta=\mu_{p-1}$，$D=p^{h-1}$。令 $b_j=\sum_{\epsilon\in\Delta}C_a([\epsilon(1+p)^j]Q)$。由 [R1593](../results/R1593-the-exact-opposite-ray-transform-of-the-original-ordinary-cylinders.md)，$D^{-1}\sum_{j=0}^{D-1}j b_j$ 在 $(a)$ 总整，在 $(\pi)$ 的分母指数为 $(h-1-v_p(A))_+$，其余只有固定分母。**须证无穷 $p$ 各有某个 $h$ 出现此分母。** 高阶循环原函数从首非零阶起斜率恒一。原截面、参考在足够深层每允许 tame 筒皆为单位，仍不能排除总矩抵消。
3. **不同读数共用的缺口。** [R1590](../results/R1590-the-connected-trace-defect-and-the-raw-euler-primitive.md) 的单小整数表在 $h\ge4$ 的零均值本原部分秩已达 $(p-1)^2p^{h-2}/6$，待证增广再添一维；即上项的同一个 $A\ne0$。[R1594](../results/R1594-the-ordinary-hasse-coordinates-of-the-original-section.md) 从单个 Hasse 导数得到各阶可分除点域；非平射线读数与平凡角色的一导不能互换。[R1591](../results/R1591-the-cyclotomic-derivatives-of-the-fixed-rankin-product.md) 的各个非平辅助角有真研究素数二阶与局部正规基，平凡角还缺原曲线二阶。原两点的三个 ordinary 高度的**线性**独立本身不推出二次行列式非零。

这轮新增了与原残 Selmer 群整相等的有限比较对象，缩小了局部比较缺口，未消除无穷素数阶数界。其余已付的原式与不同的充分命题保留在下方。

## 其余原命题：R1585–1589

**还没有减少到有限个待验素数。** 以下全用固定的 $E_{225}$，固定 $K=\mathbf Q(\sqrt{-3})$。每条都要求无穷个研究素数；固定辅助素数的角、扩域或同一未知数的不同读数不代替它。

1. [R1585](../results/R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md) 的同一有理多项式 $P_*$，在 $N=6d$ 时直接用零补齐系数。令 $r_p=p-\chi_K(p)$、$D_p=\lfloor N/r_p\rfloor$、$e_p=D_p+v_p(D_p!)$。第一格 $\mathcal M_N$ 在分裂处要求真实单位矩，惯性处用原整系数格；第二格 $\mathcal B_N$ 加上两型本原导数同余。两格的商循环、阶 $B(N)=\prod_{p\notin S}p^{e_p}$，$\log B(N)=\log(N!)+c_SN+O_S(\sqrt N\log N)$。原 $P_*$ 的阶精确为 $\prod_{p\notin S}p^{(e_p-v_p(a_p^*))_+}$，$a_p^*$ 为原 ordinary 对数矩或原惯性一导乘单位。**待证这些阶的素支撑并集无限。** 全部第一格的多项式输入仅有原线；代数芽全为有限个范数一旋转之和，两型一导都只乘系数和。普通有理短代表有兼容余数及指数复界，但未给分数部分的严格节省。
2. [R1588](../results/R1588-integral-traces-and-the-actual-scalar-division-class-groups.md) 取 $p>37$ 和指定 $\mathfrak p\mid p$，$O=\mathcal O_{K,\mathfrak p}^{\wedge}$。$K(E[\mathfrak p^n])$ 的普通类群在原Tate标量下的商为 $C_n$，按范数取极限 $C$。逐层 $C/p^n=C_n$，$\operatorname{rank}_O C=1+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$。**待证无穷 $p$ 满足 $\operatorname{length}_O C_n-n$ 随 $n$ 有界。** $89$ 的全部商和两独立惯性导子扩域已付，但研究素数未变。
3. [R1587](../results/R1587-the-full-strict-dual-over-one-cyclic-field-and-genuine-usual-comparisons.md) 在普通处取 $F_a=K((\psi\chi_{\rm cyc})\bmod p^a)$。其真 wild $K_2$ 特征商给原严格对偶，补 $\mathfrak p$ 处局部 $K_3$ 标架得到 $\widetilde Y_a$。以 $h=\gamma-(1+p)$ 及两真 tame-symbol 列 $c_1,c_2$ 取商，整等于整个通常 $\Sha[p^a]^\vee$。**待证无穷 $p$ 时这些商的阶随 $a$ 有界。** 同一 $\psi^2$ 权三表示在各线性除点域的有限 BK 群给另一上界，但增长率未付。R1583现已有原两Robert派生类检测 $p^d$ 倍全对偶，所用行数仍依原维数。
4. [R1586](../results/R1586-the-tame-ring-class-characters-of-89-power-order-and-other-small-index-angles.md) 的二次、三次及实际 $89$ 幂角排除非原生素数，负角允许所有 $(L,q+1)\mid i$，参考步长已不丢指数 $89$。[R1589](../results/R1589-rational-pole-corrections-and-the-unchanged-physical-hankel-support.md) 对未改原矩阵给出所有可达角的有理整点极判据；有极排除全尺寸，无极则二次下极限严格正。另两个有理一阶原函数校正保持原生一导，分子公因子的原生坏位精确系数 $1+v_pL$，其余全排。**待证严格小于原必要主项的独立全处上界。** 真实 Lucas 分母未消。R1584 的原比值模 $p$ 已排除有限平移分式，有任意多单位父筒，未给随层正比例。

## 既有原曲线输入：R1582–R1584

- [R1582](../results/R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) 证明两固定曲线的第二野层在正号时一致非零。故原平 tame 的首活动深度在 split 时至多二，在惯性时至多三（该第二层负号）。设 $r_q=q-\chi_K(q)$。对 $6\mid g\mid r_q$，任意固定 $b<1/3$、$g\le q^b$，每个精确阶 $r_q/g$ 的 tame 轨中，split 有中心非零，惯性有一阶导非零。移动分裂素理想消掉了真实导数权的全部短除数对数。第一野层正号则容许任意固定 $b'<2/3$。非平角色不替代平凡槽。
- 原 $J_m(L)$ 保全部真分母。惯性时原单位类在两种符号交替的同一局部直线上，允许的非平 tame 一阶导非零给真正比值的中心阶 $\le0$。合普通比较与首圈度界，$g_q=(L,r_q)$，任意 $\epsilon>0$，**每个尺寸**的支撑满足 $q\ll_\epsilon g_q^{3+\epsilon}$，原全尺寸上容量 $C_{\rm sup}^S(L)\ll_\epsilon L^{4+\epsilon}$。尚需独立于 native 计数的严格上界：若仅有限多个普通素数的整个通常主部有限，则 Fan–Pollack 序列迫 $\limsup\log(1+C(L))\log\log L/\log L\ge0.6736\log2$。当 $r_q\mid L$ 时无非平 tame 角可选，不能沿用外素排除。
- [R1583](../results/R1583-the-two-towers-of-the-original-marked-prime-unit-and-its-cup.md) 给 $p$-only Robert 元的反圆周首除式及全两变量整生成，令 $d=v_p(\bar\pi^{p-1}-1)-1$，其首导在 $[p],[v_0]$ 两列的 Smith 因子皆为 $p^d$。与原逆椭圆单位 $\eta_K$ 的杯才到 $\mathrm{Bar}T$；两行能否控制整个严格群的对偶仍待证。不同权的 Bockstein 非零不解决这个问题。
- [R1584](../results/R1584-the-physical-child-masses-and-their-actual-rank-defects.md) 用原测度每筒全支撑，证明任一固定前缀内的非恒子质量父盘数在全层趋无穷，给共同代数子式的全层秩亏和、同时前缀 Heisenberg 块及保留平方分母的原正尾子式。尚缺随前缀变化的足够活跃比例或同一子式的严格高度界。

## 既有比较（R1579–R1581）

- [R1581](../results/R1581-the-first-wild-layer-at-prescribed-inert-angles-and-the-original-hankel-ideals.md) 把绝对首活动层压到 $h(p)\le3$：所有充分大的 $p$、全部野层 $n\ge3$、全部允许 tame 角同时，正号给出非平中心值非零。对原 native 理想，故有全尺寸系数上界 $p^2\tau+p+1$。在大惰性 $q$ 的小公因子允许轨还能选角使参考分母所有真极严格在首圈内；最近极圈的总重数仍进入上界。
- 对任意固定充分大惰性 $p$，R1581 的同轨代数截面与辅助普通素数切向量证明 $\{F_p(\xi X-1):\xi\in\mu_{p^\infty}\}$ 在 $\mathbf C_p(X,\log X)$ 上代数独立。每一盘上的限制非零，但积分零并不意味着限制零。**待证**：对首个活跃父盘即停止的有限截断，给出总活跃电流下界，或直接从原 Hankel 测试除掉比例损失。不能在一个父盘内只保留某个非零后代而丢掉其余有支撑的盘。
- [R1580](../results/R1580-short-projective-interpolants-of-the-physical-faces-and-their-actual-global-moments.md) 已给 $B(1)=1$ 的短面插值及所有阶矩同余。双素、密集素群的中心代表把首导高度压至主项 $\log N$，尚缺严格节省；不可忽略换代表引起的 $N$ 倍项。
- [R1579](../results/R1579-the-two-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-the-original-elliptic-obstruction.md) 已算出原模单位商与 $T_7$ 作用、匹配 Eisenstein 的两向整体扩张、648 点圆分范数的精确 Stickelberger 倍率及固定 $K_3$ 特殊化。该范数杀掉原逆椭圆角色。原严格群 $X$ 除一维严格 MW 线才是 $V_p\Sha$，原 cup 本原只给一行。须界整个 $X$ 的维数。

以上没有增加一条独立的原曲线秩界。对固定原比值，已排除整盘恒零、深层正号扭转为零或辅助分母出现临界圈极点这些情形；尚未排除增广零。严格群路线的精确充分命题是：对无穷多个研究素数，$\dim_{\mathbf Q_p}X\le1$；例如证明整个有理对偶由同一原 cup 生成（后者为较强条件）。这里 $X=\ker(H^1(G_{K,S},V)\to\bigoplus_{w\in S}H^1(K_w,V))$，$V$ 为 R1579 选定的 CM 直线。辅助一维生成结论尚不在此对偶中。

## 最近推进后仍须付的共同非零

原 $J_m(L)$ 的所有尺寸已经统一：R1575 给首层活跃时 native 精确系数 $\tau=1+v_pL$，一般活动父盘数 $s$ 给 $(p^{h-1}\tau+v_p((p^{h-1})!))/s$。R1578 进一步证明所有充分大研究素数有同一个绝对首活动层上界 $h(p)\le n$，惯型 $\kappa_n=O_n(1)$。该输入使用原 CM 特征、固定正号层的完整 AFE 和真实 theta/Dwork 转移，不能再重复把“存在绝对层界”列为缺口。现有全素成本仍大，尚缺活跃占比和更小的总成本；低阶 base-$p$ 数位能给真实活动父盘数，但仅知 $h,\kappa$ 不保证正比例活跃。


R1576 的原共同角分母满足 $\log D_N\ll N^2P_N\sqrt{\log\log N/\log N}$，并给真实 $CV/VV$ 比的同时近似；未删原 reference 分子。R1578 的单一有限环面有理商保全部 mixed signed 面，去真实 even principal 因子后 $B_0(1)=\pm\prod(p+1)$，bounded $h$ 下系数高度 $O_h(\log N)$；各原 odd face 精确，全部 logarithmic moments 同时模 $p^{h_p-c_p}$。它仍有接近零点的 simple pole、代表元和分母成本，不能直接替换原除以 $n^2$ 的矩阵。原 $\Omega_N$ 的全高度和这些近似的实际行列式仍是继续压界的对象；非平字符非零或复中央二阶不证明原 $F'_p(0)$。

R1577 已识别 opposite 整 Fitting 理想并实证 $31,67$ 的全层无上同调；R1579 对同一固定 $K_2$ 类在 $31$ 的两 ordinary regulator 都证单位，辅助群环反 Brauer 行整满。但这是不同系数。现在原 $[v_0]\cup\eta_n$ 在原 $\mathrm{Bar}T_n$ 上已由全 Tate 塔 Robert 单位的逆 Soulé specialization、实际 Steinberg 符号及同一 Kato zeta 的两组 CM 标记差精确实现。新增旧素的检测严格先 Cor 回 $K$；没有借扩域 Pic 注入。剩余是从这个原 cup 的整关系得到 usual Selmer 秩上界，而非再证明辅助对偶满或不同 twist 的非零。
R1571 的固定 Jacobian 对数、全 Euler 校正、proper CM 投影及饱和 Kummer 块继续保留。其 $\log_p$ 实现随 $p$ 变；原一导零尚未等同于固定代数连接的 $p$-曲率零。新输入须补实际接口。

