# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：db2aaf3c93e48725894075e8d253afe55be84b0f

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3186 [惯性 Frobenius 图](notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md) $[a]+F$ 的原拉回至 $p+1$ 阶恰为 $C(az)\exp(-45\kappa az^2)$，$0<Na<p$ 中至多 $(p-5)/2$ 个首位为零。R3237 [固定有理热原函数](notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md)截断恰给这些插值多项式，第二次归一后两型 $r=(p-\chi)/6$ 和 $2r$ 处同测首导单位性，$2r+1$ 处恰一位分母。仍须无穷多处使 $j_r$ 为单位，或在无穷多处直接证 $t_p<\infty$。R3233 真全整环指数须有次指数超额，一般根式可处处不分歧。

R3190 纯野反射域上实际秩零迹核的有限通常群在自伴旋转下同时检测各层原 Selmer，须界其一次核。R3444–56 真非挠平移有高秩及私有外素，原点反侧旧积分的无限连续对数矩也非零。R3643–55 给出真实相位、反侧全角与高导互换，仍须剥离反侧 Frobenius 因子后识别原连通一导。

R3229 由[原九十次截面的单项导数](notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)构造实二次单位及次数 $m=\prod_{p<j}p^{2v_p(j!)+1}$ 的循环扩张（仅取保留素数）。其全部相对分歧都在 $m$ 上，分解群等于惯性群，阶为 $p^{(1+v_p(j!)-t_p)_+}$。无穷多个通常主部有限等价于这些扩张的分歧素数个数无界。R3225 的普通根式判别式超额须次指数衰减。R3182 有限整范数见证的次数代价可达下界。R3635–39 有原反侧纯极插值的精确 Smith 因子和旧单位行，R3440 实际相位有本原外素，仍须连接未平移的原角一导。

R3221 [有理二项式](notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)在同一权读出每个 $p-1\mid k$ 的大分裂素数处的原接触。须无穷多处使 $Z_k$ 不是局部 $p^{4v_p(k)+3}$ 次幂，允许 $k$ 变化。R3213–17 整权原尺度根均在半径四十五外，固定代数曲线只中有限个整权标记点。R3209 任意整矩修正不能把逆改成整函数。

R3416–36 非挠平移首核的联合射影高度在 $R\le p^{1/4-\varepsilon}$ 内对密度一同时渐近可加，仍缺原二阶非零。R3607–31 真源有单位横向，辅助塔可精确保存完整层并压低平均复对数，尚须排原迹相消。R3162–78 整范数可经一次与整个可解闭包不交的无限基变换在指定塔上全层实现，有限见证次数须吸收 $p^{e-1}$，须排除降回原域的损失。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

R3169–77 混合逆微分代数独立。R3181–93、3384–96 须在无穷多个分裂 $p$ 迫使 $d_p<4$。等价地，固定四次逆的平凡截取在首层半径内有无穷单零，或其 Cartier 展开有负指数。R3396 显式四次范数逆在每大倍增区间 $\gg X/\log^2X$ 处免截取，须半径恰首层。R3372 的最短非零 $H_4$ 须在 $|H_4|\le p^2/\sqrt3$ 一侧无穷次。R3364–68、3547–87 须控全分母，小 Euler 因子的外分母由原真行抵消不掉。R3150 真范数核在全塔实现局部严格条件。R3138、3146 有预印本条件，R3142 独立。

R3157 须截断三阶矩超过任一对数幂。R3161–65 的一导整数非零，须无穷多处 $\pi^4\nmid H_4$。R3519–27 对侧 Hermitian 表在指定实处赋值小于九亦够。

R3053–81 原点余类阶为 $p^{(b-k_p)_+}$，$k_p$ 为有理点定位指标加原主部半长，R3113–25 各射线有无穷多处定位指标零。R3117–29 数可嵌入域。所有大分裂 $p$ 上，嵌入域数 $B_1$ 恰 $p+12$ 当且仅当整个通常主部有限，否则至少 $p^3+p^2+p+12$。须无穷多处 $B_1<p^3$。R3133 绝对判别式计数 $U(p)$ 只差上界，$p\le U(p)<p^3$ 够。R3137–53 真实余类在次数与高度均为对数幂、全本原约化的密度指数为三（有限）或四（无限），须无穷多处取三。R3316–28 须原平移单素不全裂 $K(A[p^{2b}])$，有向单标的完整乘积也恒盲。

R3085、3089 多数标架非零，原极点零仍未证。R3038–46、3093 密度 $1/64$ 双中心单位族中各半除点塔交次数 $p^{\min(b,k_p)}$。R3097–3109 要同一完成重数 $j_b<p^{2b}$ 或单次命中数无界。限流及断线期间暂存证明，恢复后补推。R3300–56 须属二提升数远大于 $p^{2/3}$。R3082–3102 须平凡支。

- 置 $A=C$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+=R$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。须无穷多处原矩非零。
- R1996–2351 的原曲线惯性端点、路径点下降、射线扭、反圆分饱和、点与群作用、主化指数和准周期相消见问题页及索引。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。只在公开仓库 Actions 计算。R2120 的固定 $D_4$ 两种诱导在四个模 24 类的普通处检测相同曲线，仍需匹配类非零。

R2391–2449 正则周期最低赋值见问题页。R2461 原维数有正下对数密度四分之一界，R2573 密度一半界。R2577–89 控一般射线全部扭曲。R2503–51 须固定两处真导非零或得单位迹。R2556 须界类群，R2564–2636 须把真点交换子接原标量。R2640–52 须排额外方向。R2546–67、2574–82 须取种子、由属支回平凡支或证归一点集无限。R2566、2570 真 Heegner 标量须压半长。R2583–91 须界外积。

R2593–2621 单惯真迹最低含量 $s_p/2-1$。R2571–79 须两迹等长。R2625–41 两型三生成域一条点轨道实现全部通常核。$n=p^m,s_p=2k+2\le p+1$，单槽轨道余群自由秩 $\sum j^2$，其不变群长 $\min(m,t_p/2)$，须界增长。R2680 须余维二。R2684–2752 回避族须有 $M(q)^2\ne1$。R2691–2955 须自身一导非零。R2813–3499 须控一导。R2841–3284 须扭群指定分量非零。R3014 另给混合导子。R2714–26 须破相消，R2746–2809 须造同域低点，R2814–3074 须界类群。389a1 上 R2678–2710、2721–69 同标量，Kato 首导由除子给出。须每 $4\mid M$ 有 $q\equiv-1\bmod M$ 原张量非零。R2631–55、2661–89 原 Robert 格、$E_9$ 三次表、度九十交叉和同标度。模 $p^a$ 角阶 $p^{a+1}$ 的平方理想读一导全精度，须某层无二阶增广平方根。R2696、2645–57 同表恢复整轴全谱。R2665 首野层上实范数核秩 $2\lambda_p$ 于 $\mathbf Z/p^h$，其旋转不变群须某层满长项仅二。

## 新增数学结论

### R3190：The entire native Selmer group in a self-adjoint isogeny kernel of a rank-zero reflection variety

全部大分裂处，任意 $e>j\ge1$，原反射域 $F_k$ 的通常 $p^{e-j}$-Selmer 群同时等于同一有理秩零迹核簇的有限通常群在自伴旋转下的核。逐处范数给原局部条件，单步整环上为交替双份。[完整证明](results/R3190-the-entire-native-selmer-group-in-a-self-adjoint-isogeny-kernel-of-a-rank-zero-reflection-variety.md)。

### R3191：One projective number from two fixed algebraic weight-one forms has the exact original primary degree as its ramification order

两固定古典权一形式在同一代数同源上给一个射影数。导子 $p^3$ 时其赋值乘 $p^2$ 精确为 $m+\lceil m/(p-1)\rceil$，$m$ 为原一元次数。[完整证明](results/R3191-one-projective-number-from-two-fixed-algebraic-weight-one-forms-has-the-exact-original-primary-degree-as-its-ramification-order.md)。

### R3192：Both ordinary Heegner rows admit prime-to-$p$ isogenies over one fixed old field with polynomial normalized degree

两条实际普通 Heegner 模商在同一固定旧射线域上有素于 $p$ 的双向同源，归一化次数均为 $O(p^{14})$。[完整证明](results/R3192-both-ordinary-heegner-rows-admit-prime-to-p-isogenies-over-one-fixed-old-field-with-polynomial-normalized-degree.md)。
