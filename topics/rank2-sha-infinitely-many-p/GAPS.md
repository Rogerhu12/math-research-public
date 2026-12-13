# 全局缺口：固定秩至少二曲线的通常主部

进行中（Astra-rank2-Sha-405cb21f-20261207）。主目标未完成。须有一条固定的有理椭圆曲线 $E$，$\operatorname{rank}E(\mathbf Q)\ge2$，并在无穷多个不同研究素数处满足
$$
        \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
                         =\operatorname{rank}E(\mathbf Q).
$$
固定有限族亦可。旧单见 [本次重排前的 GAPS](notes/2026-12-10-gaps-before-original-finite-layer-and-cubic-field.md)，另见 [open](open.md)。

## 原曲线与逆扭的全局检验

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

R3265–69 [一对真 Steinberg 处](notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)即给整个通常截群。每个大分裂 $p$、每个 $a\ge2$ 有无穷多组一分裂一惰性 $q,r$，使全正号新形式 $g$ 的整个 Selmer 群恰是原 $\Sha[p^a]$，两处单值化赋值恰 $a$。R3234、3700 给 $v_p L^{\rm alg}(g,1)=2a+\ell\Sha[p^a]$。须无穷多个 $p$ 各有一层真值 $<4a$。已知每个 $p$ 均能得到非零真值，单纯非零不足。

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

R3257 的有限标量须无穷多处分裂素数给出严格小于两倍深度的值。R3476–3488、3683 须指定平凡角色。R3719 须原正 Hankel 第四、五 Smith 因子出现无穷多受控素数。

R3241 原 $H$ 换周期坐标即为代数函数乘第一周期平方根。R3245 [原函数的初始整性](notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md)在惯性 $p$ 恰到 $p(p+1)-1$ 次。置 $h=(p-5)/2$，须无穷多处使 $[t^h]\mathcal U/(LPq)$ 为单位。所有原函数共振项的分子都在首段模 $p$ 消失，所需的是除 $p$ 后首项与低项之和。R3194 一枚小 Hecke 多项式给真实双射线整基，同余阶商给原 $p^a$-Selmer。R3464 完整加性余类就是反侧单点值，R3659 一次整迹保留原所有位，R3663 反侧全方阵有精确互易性，原中心仍缺。

R3186 [惯性 Frobenius 图](notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md) $[a]+F$ 的原拉回至 $p+1$ 阶恰为 $C(az)\exp(-45\kappa az^2)$，$0<Na<p$ 中至多 $(p-5)/2$ 个首位为零。R3237 [固定有理热原函数](notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md)截断恰给这些插值多项式，第二次归一后两型 $r=(p-\chi)/6$ 和 $2r$ 处同测首导单位性，$2r+1$ 处恰一位分母。仍须无穷多处使 $j_r$ 为单位，或在无穷多处直接证 $t_p<\infty$。R3233 真全整环指数须有次指数超额，一般根式可处处不分歧。

R3190 纯野反射域上实际秩零迹核的有限通常群在自伴旋转下同时检测各层原 Selmer，须界其一次核。R3444–56 真非挠平移有高秩及私有外素，原点反侧旧积分的无限连续对数矩也非零。R3643–55 给出真实相位、反侧全角与高导互换，仍须剥离反侧 Frobenius 因子后识别原连通一导。

R3229 由[原九十次截面的单项导数](notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)构造实二次单位及次数 $m=\prod_{p<j}p^{2v_p(j!)+1}$ 的循环扩张（仅取保留素数）。其全部相对分歧都在 $m$ 上，分解群等于惯性群，阶为 $p^{(1+v_p(j!)-t_p)_+}$。无穷多个通常主部有限等价于这些扩张的分歧素数个数无界。R3225 的普通根式判别式超额须次指数衰减。R3182 有限整范数见证的次数代价可达下界。R3635–39 有原反侧纯极插值的精确 Smith 因子和旧单位行，R3440 实际相位有本原外素，仍须连接未平移的原角一导。

R3221 [有理二项式](notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)在同一权读出每个 $p-1\mid k$ 的大分裂素数处的原接触。须无穷多处使 $Z_k$ 不是局部 $p^{4v_p(k)+3}$ 次幂，允许 $k$ 变化。R3213–17 整权原尺度根均在半径四十五外，固定代数曲线只中有限个整权标记点。R3209 任意整矩修正不能把逆改成整函数。

R3416–36 非挠平移首核的联合射影高度在 $R\le p^{1/4-\varepsilon}$ 内对密度一同时渐近可加，仍缺原二阶非零。R3607–31 真源有单位横向，辅助塔可精确保存完整层并压低平均复对数，尚须排原迹相消。R3162–78 整范数可经一次与整个可解闭包不交的无限基变换在指定塔上全层实现，有限见证次数须吸收 $p^{e-1}$，须排除降回原域的损失。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。

设 $t_p$ 是两型原角导数的赋值，$r_p=p-\chi_{-3}(p)$，$m=\lfloor H/r_p\rfloor$。普通处记 $b_{H,p}=\max(\{0\}\cup\{j+v_p(j):1\le j\le m\})$，惯性处记 $b_{H,p}=m+v_p(m!)$。物理坐标前 $H$ 项的旧素外最小公分母为 $D_H=\prod p^{(b_{H,p}-t_p)_+}$。足够证明 $\log D_H/H$ 无界，或其极限不属于相应权重对数的任何有限子和。复 Gevrey 阶恰为一半，故不能直接套用收敛芽的代数化判据。

R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

本轮已消去两种局部模型分别选择乘子及外素误差的问题。仍须跨越同一条曲线上无穷多个不同素数的非消失门槛。


R2110–13 逆扭两型的修正增量须小于二。R2121–R2134 须在三次角域循环盖总次数指数中无界节省 $4m$。

R2232–96 须消严格核并压二槽与负号秩。

R3157 须截断三阶矩超对数幂。R3181–93、3384–96 须在无穷多个分裂 $p$ 迫使 $d_p<4$。等价地，固定四次逆的平凡截取在首层半径内有无穷单零，或其 Cartier 展开有负指数。R3396 显式四次范数逆在每大倍增区间 $\gg X/\log^2X$ 处免截取，须半径恰首层。R3372 须 $|H_4|<p^2$。R3547–87 须控大外素。R3093–3109 须半除塔分离。R3113–53 须无穷多处 $B_1<p^3$ 或密度指数三。R3316–28 须单个外素不全裂，有向单标总乘积恒盲。R3356 须属二真提升数远大于 $p^{2/3}$。R2461、2573–89 须压至二。R2511–59 须真迹非零，R2564–2652 须接原标量。R2583–2689 须满长仅二。R2678–2710、2721–69 首导为真点，须真张量阶素支撑无穷。R2714–26 须恢复全和，R2746–2809 须造同域低点，R2814–3074 须界类群。R2641 须界不变量，R2680 须余维二。

R2265–91 无穷多处使负扭群长度在某循环层小于 $2B$ 或双循环层小于 $6B$ 即足够。R2295 在负十一的 R1699 全体保留对上给 $r_p Z-r_p P=\delta+2(b\bmod2)$，须在无穷多处让差仅为奇偶修正。R2242、R2246 须同时控制两个对数，R2251、R2254、R2257、R2261 须压低本原标记的近顶导子高度。

R2298 须界负号不动群。R2132、R2299 至 R2352 须界原塔导长或一次射线扭。R2313、R2319 须无界区间真导数和非整，R2343 至 R2351 仍须控外分母。R2353 界单个原公因子外素，R2346 界真因数层，R2350–57 隔离主素仍须控主素赋值。R2361、R2365、R2369 须排单位盘相容旋转解。R2372 须界极小域树。R2304 须界 K3 单剩余。R2329、R2333 最小盖可见，R2337 须界两条处处局部可解挠子的指标缺口。R2340–68 须使指定方向单处扭密度超过 $p^{-2}$。

R2220 须证分母与指标的公素因子无穷。R2227、R2231、R2234 须用真准周期排除普遍二重零。R2245、R2250、R2272、R2276 仍须严格节省本原高度 $m^2\log m$ 主项。

## 全环类轨道和固定四元格

R1944 原矩只缺无穷多个研究素数在某精度同时保留整个真实投影的非零。带旧标格的各方向、每个指定研究指标上的四维张成和合并后无界秩，均不能保证常数向量作用后仍非零。详见[单一四元格](notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)及[合并矩阵](notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md)。

## 完整除点代数和最后的迹

[第一层完整除点群概形](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)上的三次或四次整差分在筛后失败与原曲线无穷多通常有限等价。[普通处完整平坦塔](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)上的障碍读原二变量 Katz 低阶项。[真实辅助素数的整行作用](notes/2026-12-11-simultaneous-full-selmer-localization-and-the-two-marked-euler-operators-at-an-auxiliary-prime.md)可同时指定整个有限层 Selmer 局部化与标记的 Euler 算子，仍需跨越剩余素于研究素数部分的全迹。[有理 Hurwitz 级数](notes/2026-12-10-one-rational-hurwitz-series-whose-complex-primitive-residues-read-the-usual-primary-groups-at-split-and-inert-primes.md)的复径向条件亦需在无穷多个不同素数处满足。

## 惯性原配对与整轨道逆差分

- [惯性原配对](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)通过两次 Cartier 把 $p^2 n$ 项移到权 $p+3$ 的超奇异点求和，只需线性范围内的真 CM 乘积。[同一调和数矩阵](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)和[两条固定二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)精确给出三次分母的全部权向量。待证无穷多个惯性 $p$ 上保留原权的总和非零。
- [负十一整标量](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)在指定完全分裂素数处给原群总长度的一半。[整轨道的两次逆差分](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)给只问一个真点的筛后判据。尚缺分母在无穷多个研究素数处出现，详见 [问题页](open.md)。

[分裂导子、相对点格、通常群、纯深环类域的四项完整命题](open.md#分裂导子的二阶矩和点范数)共用同一清单。

## 较早有限层问题

[本次重排前的完整清单](notes/2026-12-11-gaps-before-the-fixed-quaternary-genus-and-the-single-receiving-vector.md)保留 R1596–1660 的原剩余维数、真实旗标、有限层指数、整矩阵和全部交叉链接。其未闭条件仍要求在无穷多个研究素数上控制原通常群的余秩。

## 命题 I：固定惯性曲线的原中央值

**待证命题。** 对无穷多个惯性素数 $p$，固定 $E_{225}$ 的 $N_p(0)\ne0$。等价地，原整图坐标 $F_p$ 的 $F'_p(0)\ne0$，或完整 Rubin 理想
$$
                      (\mathscr L_{225})=(Y^2\Delta_p^2)
$$
中的 $\Delta_p(0)\ne0$。该等价已付整个通常主部；这里只需非零，不需原值为单位。$\mu_{\Delta_p}=0$ 和 $\Delta_p$ 在某些非平点非零不排除中心零。

**真实全局类与实际首系数。** R2004 已在原系数环把平滑 Robert 类除以单个 theta 因子，得到其底层非零恰读通常主部有限的整全局类。R2014、R2015 付全部充分深负号字符上的实际点指数、整有理格和有理下降。深度阈值依赖 $p$，尚须无穷多个 $p$ 的底层非零。R2006、R2007 付实际单一经典投影首系数在每个大惯性研究素数的正倍权上的特征零非零。R2013 的完整 Gram 在无进位处把同一条件等价为 $v_p(X_{(p+1)p^j})$ 关于 $j$ 的最终斜率恰一。仍须在无穷多个 $p$ 排除更大斜率。

**精度与分母。** R2008 消去全部精度的变参考列，R2009 只用一个二挠轨道。R2010 证明整行在物理列上的最佳损失有精确门槛。R2001 把无穷惯性好素问题化成一个固定有理解析级数的前缀分母超多项式增长。这些结论消去了原始输入的若干额外条件，仍未给出跨研究素数的非零下界。

**同一标量与真正点格。** R2028 的 $c(p)\in\mathbf Z_p$ 在所有深度一致，$2v_p(c(p))$ 是 $E_{225}$ 的通常主部长度。两列固定环类点在有理点格中取规范逆差分，分母素数支撑各自恰是通常主部有限的素数集（去固定例外）。R2020、R2024、R2025 把原 Selmer 每层放入高层联合迹核。R2029 至 R2031、R2034 至 R2036 付整格及伴点商的有向比较，不再需要选择逐素数的单位。缺口是证明一列分母有无穷多个不同素因子，或使原有向系数在无穷多处非零。两标量的比较并未排除它们同时为零。

**原权的外分母。** R2023 的任意进位公式给出了正移位的任意深精确分母。R2026、R2027 统一为 $n=J!$，R2032、R2033 确定四变量原范数为一个真正的伴随值。仍须控制剩余素数处的约分或直接证明原零移位的局部极限在无穷多处非零。固定权、固定素数的结论仅细化了这个缺口。

**普通处的统一命题。** 对无穷多个分裂研究素 $p$ 证明度九十标量 $A_p$ 非零。R2073、R2077、R2079、R2082 把它、同素重复壳的 $u_B^{-k}\ell_p(Z_{p^k})$ 极限与圆分单位的 Coleman 对数都和该处整个通常群有限逐素等价。R2074 至 R2076 给强分裂处的固定权二形式与实际 Abel 对数。R2081、R2083 已把**平移权**的指定驯角全有限角色非零推到分裂素数每个倍区间至多 $O(\log\log x)$ 个例外。R2078、R2083、R2084 给单点及多驯角的满秩或独立性，尚缺指定角在底点的一阶非零。R2080、R2085 用全部合成指标与模形式投影读同一原对数。R2086 给固定有理级数与倒数，复系数都趋零。强射线上的 $p$ 若通常群有限，首个负赋值在 $p^{2+v_p(\Lambda_p^*)}$ 且为 $-1$，反之无该处分母。尚须使这条射线中的分母素数无限，其余分裂素处的分母预算未付。

**现时的三个检验。** R2028 给每个充分大 $p$ 的同一 $c(p)$，目标等价于无穷多个 $p$ 使它非零。R2050、R2066 将这一命题精确换成，对任意 $3\mid M$ 和可逆 $a\equiv1\bmod3$，有任意大的素数 $s\equiv a\bmod M$ 使 $Z_s^{a_s(A)-\delta_s-\bar\delta_s}\ne1$。有限多个指定 $p$ 上的独立分布不能排除几乎所有 $c(p)$ 为零。R2069 在这些等差类中用两个素因子的壳实现任意深的 $89$ 阶，但实际给出阶的那个投影来自第二个素因子，结论不能替代素壳命题。

R2038 的原逆差分在临界阶有精确的全局整格分母。R2062 使正整迹读原二次项，尚须在无穷多处让某一深度的正整迹不被相应的 $p$ 幂所整除。R2071、R2072 已消去真本原分布在所有大惯素的所有奇层 $n\ge3$ 的零值与重叠障碍。独立的首层 $n=1$ 还须控制临界高约 $p$ 的折叠和。即使本原层全非零，乘上 $(\gamma+\gamma^{-1}-2)$ 仍可保各非平凡本原值非零而在平凡角色多消失两阶，所以底层缺口没有随此变短。

R2064、R2065 的全多项式已把同时整除放在一个非零判别式中。R2070 在普通开集的真标点读局部二次因子的判别式切线，须在无穷多分裂 $p$ 使此切线非零。消失假设所付的额外标点整除在现有全局判别式高度内仍有余量。以上检验均针对同一固定曲线，未获无条件的无穷素数结论。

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

仍须原分量无穷多处通过。
