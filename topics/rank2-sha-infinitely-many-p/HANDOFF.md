# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：8b3c8de9648f6ef113988faffb27e69257e1ecd3

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

R3241 原 $H$ 换周期坐标即为代数函数乘第一周期平方根。R3245 [原函数的初始整性](notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md)在惯性 $p$ 恰到 $p(p+1)-1$ 次。置 $h=(p-5)/2$，须无穷多处使 $[t^h]\mathcal U/(LPq)$ 为单位。所有原函数共振项的分子都在首段模 $p$ 消失，所需的是除 $p$ 后首项与低项之和。R3194 一枚小 Hecke 多项式给真实双射线整基，同余阶商给原 $p^a$-Selmer。R3464 完整加性余类就是反侧单点值，R3659 一次整迹保留原所有位，R3663 反侧全方阵有精确互易性，原中心仍缺。

R3186 [惯性 Frobenius 图](notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md) $[a]+F$ 的原拉回至 $p+1$ 阶恰为 $C(az)\exp(-45\kappa az^2)$，$0<Na<p$ 中至多 $(p-5)/2$ 个首位为零。R3237 [固定有理热原函数](notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md)截断恰给这些插值多项式，第二次归一后两型 $r=(p-\chi)/6$ 和 $2r$ 处同测首导单位性，$2r+1$ 处恰一位分母。仍须无穷多处使 $j_r$ 为单位，或在无穷多处直接证 $t_p<\infty$。R3233 真全整环指数须有次指数超额，一般根式可处处不分歧。

R3190 纯野反射域上实际秩零迹核的有限通常群在自伴旋转下同时检测各层原 Selmer，须界其一次核。R3444–56 真非挠平移有高秩及私有外素，原点反侧旧积分的无限连续对数矩也非零。R3643–55 给出真实相位、反侧全角与高导互换，仍须剥离反侧 Frobenius 因子后识别原连通一导。

R3229 由[原九十次截面的单项导数](notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)构造实二次单位及次数 $m=\prod_{p<j}p^{2v_p(j!)+1}$ 的循环扩张（仅取保留素数）。其全部相对分歧都在 $m$ 上，分解群等于惯性群，阶为 $p^{(1+v_p(j!)-t_p)_+}$。无穷多个通常主部有限等价于这些扩张的分歧素数个数无界。R3225 的普通根式判别式超额须次指数衰减。R3182 有限整范数见证的次数代价可达下界。R3635–39 有原反侧纯极插值的精确 Smith 因子和旧单位行，R3440 实际相位有本原外素，仍须连接未平移的原角一导。

R3221 [有理二项式](notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)在同一权读出每个 $p-1\mid k$ 的大分裂素数处的原接触。须无穷多处使 $Z_k$ 不是局部 $p^{4v_p(k)+3}$ 次幂，允许 $k$ 变化。R3213–17 整权原尺度根均在半径四十五外，固定代数曲线只中有限个整权标记点。R3209 任意整矩修正不能把逆改成整函数。

R3416–36 非挠平移首核的联合射影高度在 $R\le p^{1/4-\varepsilon}$ 内对密度一同时渐近可加，仍缺原二阶非零。R3607–31 真源有单位横向，辅助塔可精确保存完整层并压低平均复对数，尚须排原迹相消。R3162–78 整范数可经一次与整个可解闭包不交的无限基变换在指定塔上全层实现，有限见证次数须吸收 $p^{e-1}$，须排除降回原域的损失。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

R3169–77 混合逆微分代数独立。R3181–93、3384–96 须在无穷多个分裂 $p$ 迫使 $d_p<4$。等价地，固定四次逆的平凡截取在首层半径内有无穷单零，或其 Cartier 展开有负指数。R3396 显式四次范数逆在每大倍增区间 $\gg X/\log^2X$ 处免截取，须半径恰首层。R3372 的最短非零 $H_4$ 须在 $|H_4|\le p^2/\sqrt3$ 一侧无穷次。R3364–68、3547–87 须控全分母，小 Euler 因子的外分母由原真行抵消不掉。R3150 真范数核在全塔实现局部严格条件。R3138、3146 有预印本条件，R3142 独立。

R3157 须截断三阶矩超过任一对数幂。R3161–65 的一导整数非零，须无穷多处 $\pi^4\nmid H_4$。R3519–27 对侧 Hermitian 表在指定实处赋值小于九亦够。

R3053–81 原点余类阶为 $p^{(b-k_p)_+}$，$k_p$ 为有理点定位指标加原主部半长，R3113–25 各射线有无穷多处定位指标零。R3117–29 数可嵌入域。所有大分裂 $p$ 上，嵌入域数 $B_1$ 恰 $p+12$ 当且仅当整个通常主部有限，否则至少 $p^3+p^2+p+12$。须无穷多处 $B_1<p^3$。R3133 绝对判别式计数 $U(p)$ 只差上界，$p\le U(p)<p^3$ 够。R3137–53 真实余类在次数与高度均为对数幂、全本原约化的密度指数为三（有限）或四（无限），须无穷多处取三。R3316–28 须原平移单素不全裂 $K(A[p^{2b}])$，有向单标的完整乘积也恒盲。

R3085–3109 多数标架非零，须证原标记。断线、限流时暂存证明，恢复后补推。

- 置 $A=C$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+=R$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。须无穷多处原矩非零。
- R1996–2351 的原曲线惯性端点、路径点下降、射线扭、反圆分饱和、点与群作用、主化指数和准周期相消见问题页及索引。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。只在公开仓库 Actions 计算。R2120 的固定 $D_4$ 两种诱导在四个模 24 类的普通处检测相同曲线，仍需匹配类非零。

R2391–3074 的各原真迹、389a1、整 Brandt 表、Heegner 阶、Poitou–Tate 和类群路线见问题页及索引。

## 新增数学结论

### R3209：The full factorial obstruction to changing the torus inverse, and simultaneous linear differential independence at all positive rational dilations

R3205 的任意整矩修正都不能使加性逆成为整函数。以两个独立范数一元平滑，双型 Hankel 整除迫使乘子在真实六倍权上的阶乘下界。对次二次对数增长的修正，原截面、乘子及真逆的所有正有理伸缩与各阶导数在 $\mathbf C(z)$ 上同时线性独立。[完整证明](results/R3209-the-full-factorial-obstruction-to-changing-the-torus-inverse-and-simultaneous-linear-differential-independence-at-all-positive-rational-dilations.md)。

### R3210：Both signed double Steinberg deformation rings are exactly the rational p-adic integers and their Galois images contain the entire first principal congruence subgroup

双 Steinberg 处的交叉迹导数同时为单位，故两号的系数环都恰是 $\mathbf Z_p$。两处单值本原时完整像是分裂 Cartan 正规化子的全逆像。[完整证明](results/R3210-both-signed-double-steinberg-deformation-rings-are-exactly-the-rational-p-adic-integers-and-their-galois-images-contain-the-entire-first-principal-congruence-subgroup.md)。

### R3211：A power saving for the small-prime denominators of the actual classical orbit coordinates for almost every study prime

真实古典轨道商外分母按模 $p$ 乘法阶加权有一致上界。除密度零的研究素数，小外素的总分母对数在所有深度同时获得幂次节省。[完整证明](results/R3211-a-power-saving-for-the-small-prime-denominators-of-the-actual-classical-orbit-coordinates-for-almost-every-study-prime.md)。
