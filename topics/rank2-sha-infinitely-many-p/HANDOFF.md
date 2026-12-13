# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：c9d31c46684e6e88163310ff21ac53911c59c6f1

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

R3265–69 [一对真 Steinberg 处](notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)即给整个通常截群。每个大分裂 $p$、每个 $a\ge2$ 有无穷多组一分裂一惰性 $q,r$，使全正号新形式 $g$ 的整个 Selmer 群恰是原 $\Sha[p^a]$，两处单值化赋值恰 $a$。R3234、3700 给 $v_p L^{\rm alg}(g,1)=2a+\ell\Sha[p^a]$。须无穷多个 $p$ 各有一层真值 $<4a$。已知每个 $p$ 均能得到非零真值，单纯非零不足。

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

R3241 原 $H$ 换周期坐标即为代数函数乘第一周期平方根。R3245 [原函数的初始整性](notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md)在惯性 $p$ 恰到 $p(p+1)-1$ 次。置 $h=(p-5)/2$，须无穷多处使 $[t^h]\mathcal U/(LPq)$ 为单位。所有原函数共振项的分子都在首段模 $p$ 消失，所需的是除 $p$ 后首项与低项之和。R3194 一枚小 Hecke 多项式给真实双射线整基，同余阶商给原 $p^a$-Selmer。R3464 完整加性余类就是反侧单点值，R3659 一次整迹保留原所有位，R3663 反侧全方阵有精确互易性，原中心仍缺。

R3186–3237 惯性图首位与热原函数对应；R3190 控制纯野真实秩零迹核，R3444–56 与 R3643–55 仍须返回原标记。R3715–23 须在原正 Hankel 阵的第四或第五 Smith 因子上证无限支撑。

R3229 由[原九十次截面的单项导数](notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)构造实二次单位及次数 $m=\prod_{p<j}p^{2v_p(j!)+1}$ 的循环扩张（仅取保留素数）。其全部相对分歧都在 $m$ 上，分解群等于惯性群，阶为 $p^{(1+v_p(j!)-t_p)_+}$。无穷多个通常主部有限等价于这些扩张的分歧素数个数无界。R3225 的普通根式判别式超额须次指数衰减。R3182 有限整范数见证的次数代价可达下界。R3635–39 有原反侧纯极插值的精确 Smith 因子和旧单位行，R3440 实际相位有本原外素，仍须连接未平移的原角一导。

R3221 [有理二项式](notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)在同一权读出每个 $p-1\mid k$ 的大分裂素数处的原接触。须无穷多处使 $Z_k$ 不是局部 $p^{4v_p(k)+3}$ 次幂，允许 $k$ 变化。R3213–17 整权原尺度根均在半径四十五外，固定代数曲线只中有限个整权标记点。R3209 任意整矩修正不能把逆改成整函数。

R3416–36 非挠平移首核的联合射影高度在 $R\le p^{1/4-\varepsilon}$ 内对密度一同时渐近可加，仍缺原二阶非零。R3607–31 真源有单位横向，辅助塔可精确保存完整层并压低平均复对数，尚须排原迹相消。R3162–78 整范数可经一次与整个可解闭包不交的无限基变换在指定塔上全层实现，有限见证次数须吸收 $p^{e-1}$，须排除降回原域的损失。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

R3169–77 混合逆微分代数独立。R3181–93、3384–96 须在无穷多个分裂 $p$ 迫使 $d_p<4$。等价地，固定四次逆的平凡截取在首层半径内有无穷单零，或其 Cartier 展开有负指数。R3396 显式四次范数逆在每大倍增区间 $\gg X/\log^2X$ 处免截取，须半径恰首层。R3372 的最短非零 $H_4$ 须在 $|H_4|\le p^2/\sqrt3$ 一侧无穷次。R3364–68、3547–87 须控全分母，小 Euler 因子的外分母由原真行抵消不掉。R3150 真范数核在全塔实现局部严格条件。R3138、3146 有预印本条件，R3142 独立。

R3157 须截断三阶矩超过任一对数幂。R3161–65 的一导整数非零，须无穷多处 $\pi^4\nmid H_4$。R3519–27 对侧 Hermitian 表在指定实处赋值小于九亦够。

R3053–3129 原域与主化计数、R3085–3109 多数标架均见问题页。限流、断线后已补传。R3261 范数相容单位的除法解一次项测原角导。R3218–30、3238、3242 在真点域与经典模 Jacobian 实现可见性。

- 置 $A=C$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+=R$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。须无穷多处原矩非零。
- R1996–2351 的原曲线惯性端点、路径点下降、射线扭、反圆分饱和、点与群作用、主化指数和准周期相消见问题页及索引。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。只在公开仓库 Actions 计算。R2120 的固定 $D_4$ 两种诱导在四个模 24 类的普通处检测相同曲线，仍需匹配类非零。

R2391–3074 的各原真迹、389a1、整 Brandt 表、Heegner 阶、Poitou–Tate 和类群路线见问题页及索引。

## 新增数学结论

### R3271：Stable joint global divisibility of the two true Heegner rows and nearly full division fields of two actual points

两真 Heegner 行的联合全局整除稳定，两个实际点的除点域具有统一的近满性。[完整证明](results/R3271-stable-joint-global-divisibility-of-the-two-true-heegner-rows-and-nearly-full-division-fields-of-two-actual-points.md)。

### R3272：Twice the study precision is exactly enough for a single split Kolyvagin derivative to return the full original point in both inertia groups

单枚分裂 Kolyvagin 导数用两倍研究精度在两个惯性群中恢复全部原点，阈值精确。[完整证明](results/R3272-twice-the-study-precision-is-exactly-enough-for-a-single-split-kolyvagin-derivative-to-return-the-full-original-point-in-both-inertia-groups.md)。

### R3273：A fixed inert prime and the relative density of minimal rank-zero central values in the entire split raising progression

先固定任一合格惰素 $r$，在整个原分裂升层条件内，真双正秩零中心达到完整最小值的 $q$ 有相对密度至少 $(1-1/p)^2(1-2/p)(1-2/(p-1))$（$a>\mu_E$）。两个有向迹独立，其余提升障碍为固定矩阵加均匀交替矩阵。[完整证明](results/R3273-a-fixed-inert-prime-and-the-relative-density-of-minimal-rank-zero-central-values-in-the-entire-split-raising-progression.md)。

### R3274：Positive traces with moving Fricke marks, a unit in the actual original residual projection, and two separate weights after all fixed moments have stabilized

移动 Fricke 标记的正整迹有显式分母控制。忘掉两个标记时原剩余投影可为单位，固定全部有限 Hecke 矩后仍可有真权值的深浅分离。[完整证明](results/R3274-positive-traces-with-moving-fricke-marks-a-unit-in-the-actual-original-residual-projection-and-two-separate-weights-after-all-fixed-moments-have-stabilized.md)。
