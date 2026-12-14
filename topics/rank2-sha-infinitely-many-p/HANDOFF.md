# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：e568024f5ca8af45fc6b9bf3b3e29770676eec5b

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3301、3305、3309、3313 已把原二阶模符号写为同一固定半阿贝尔一动机的 Frobenius 行列式：
$$
 H_q(g)=c_p\mathcal D_{q,p^a}(g)\pmod{p^a},\qquad
 v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty].
$$
这里 $p^a\mid q-1$，$c_p$ 对所有 $q$、所有深度相同；全分裂单位楔分支上行列式为单位。整个通常群无限时约定长度为无穷。须证 $c_p\ne0$ 的素数无限，或以一个非零有理数统一它们。R3325、3329 给完整原符号分布的一致速度，但不限制这些局部长度，不能据此断言成功支撑无限。

R3438、3450 的两个固定秩零源在真旧极投影下给 $K(X-Y)G_{225}(z+Y)$。R3454 可在精确行列式商中消去两两极点；R3333 则证明原始核矩阵在一维与平衡 CM 指标上的分母高度分别至少为 $m^{3-\varepsilon}$ 与 $m^{5/2-\varepsilon}$，不能为这些未取商矩阵使用二次高度。R3458 在每个真范数壳上有高度 $O(m\log m)$ 的非零小子式，仍须控制回到整个原符号时的求和抵消。

R3466 以平方根大小真尖点写出完整原二阶量，整矩阵末二个 Smith 因子准确为 $\gcd(n,2H_q)$ 与 $n^2/\gcd(n,2H_q)$。R3470 说明全部平方自由 Euler 范数相容本身允许任意原始素层种子。R3474 的[真实双素数表](notes/2026-12-14-the-actual-two-prime-cusp-table-and-its-complete-euler-primitive-have-maximal-tensor-rank-at-all-sufficiently-large-secondary-prime-conductors.md)及其完整 primitive 在特征零满秩，并在无界研究素数处保留满秩。R3478 的[两个真混合角](notes/2026-12-14-two-genuine-mixed-tame-angular-readings-recover-one-derived-euler-face-of-the-whole-original-symbol-including-the-identity-frobenius-branch.md)在原恒等 Frobenius 支回收单位乘 $([h]^{-1}-[h])\Theta_q$；其旧三阶正是原 $H_q$ 的单位倍数。须独立证明这个指定分次非零，不能用其他旧角色或更高阶的秩代替。

R3856、3860 在同一普通 Poincaré 家族保留原两个 Kummer 方向。R3864、3868 的整个秩零 deck 矩阵可逆，但反对角上的交换子全落在核因子，原商的相位为一。R3872 的[真实相对边界](notes/2026-12-14-a-nontrivial-relative-poincare-boundary-arbitrarily-close-to-the-analytic-origin-with-the-entire-native-unit-wedge-on-a-positive-density-branch.md)能在原单位楔分支逼近原点；归一后的幅值仍是原中心。R3876 用固定原有理点的有限多个真倍点上的一个当地 Kummer 类逐位读出 $H_q$。须给出这一个原读数的独立非零，或将局部比例统一为固定非零有理数。

R3903、3907 的同一未平移源产生单一普通级数，其共同分母的多项式指数恰是全部成功普通中央阶的缺额和。R3911 给一对真正整数 Frobenius 和，兼顾固定复周期与原中心的普通精度；R3919 以两个真低权列去掉整个主阶额外成本。R3923 的[最小正坐标](notes/2026-12-14-the-exact-first-exponential-saving-in-the-minimum-positive-ordinary-test-from-the-true-local-residues-and-the-full-adjacent-column-lattice.md)进一步准确给出首个指数节省 $\sum_{d_p<4}(4-d_p)\log p/(4p)$。仍须独立证明成功素支撑无限；正性、尾列的当地饱和及有限次首项节省尚不够。

## 接续规则与其他原接口

R3788 的 $89$ 单位锚已经在原恒等 Frobenius 分支成立。R3776、3780 已证明固定定标一动机必须容纳原有理点的两个方向，其他 Heegner 点及 Steinberg 单位的除点不能替代。R3836、3840 的 Betti/Gersten 比较只有相对无穷小类；其绝对有限 Kummer 实现为零。不要重新把这些中间类认作原非零类。

R3867 至3899 的指定 Weber 零、完整零除子和非阿贝尔分歧计算已登记；它们在原二阶系数为零时仍成立。R3720 至3772 的七幂塔、双 Steinberg 升层及深反圆角色已给固定层与真秩一线，仍须回到原平凡角。原两曲线十三端点、正 Hankel/Smith 支撑、单一有理逆级数及模曲线绕行整数的完整接口保存在 [open.md](open.md) 与 [GAPS.md](GAPS.md)；按其中原问题继续，不重复既有结论。

只在公开仓库 Actions 进行数学计算。终端暂离线，继续以仍可用的集成同步；恢复后补实际拉取及 README 差异检查。

## 新增数学结论

### R3884 — The entire original CM point quotient is the explicit regulator of a fixed rank-zero Kato line in a crossed diagonal family

整个原 CM 点商等于一个固定秩零 Kato 线上的真实交叉对角家族的显式调节子，比例为无条件非零的形式单位。[完整证明](results/R3884-the-entire-original-cm-point-quotient-is-the-explicit-regulator-of-a-fixed-rank-zero-kato-line-in-a-crossed-diagonal-family.md)。

### R3888 — One nonzero four-centre diagonal reference removes the varying congruence period from the entire native Kato regulator

同一固定 Hida 因子的四个非零中心给对角参考，整个原调节子之比只余一个固定非零代数数、原点商及形式单位。[完整证明](results/R3888-one-nonzero-four-centre-diagonal-reference-removes-the-varying-congruence-period-from-the-entire-native-kato-regulator.md)。

### R3892 — Integral local reciprocity and a primitive rank-zero diagonal class in the fixed original crossed family

排除零密度异常素后，真实局部互反为整同构且固定秩零对角类本原，原全局家族的导数理想准确读原点商首导。[完整证明](results/R3892-integral-local-reciprocity-and-a-primitive-rank-zero-diagonal-class-in-the-fixed-original-crossed-family.md)。

### R3896 — One adelic commutator-subgroup element fixes the original division points and reads all crossed Kato derivatives in primitive coordinates

同一 adelic Galois 交换子固定原点的全部除点，并在每个保留研究素数上以本原坐标读取整个交叉 Kato 家族与首导。[完整证明](results/R3896-one-adelic-commutator-fixes-the-original-division-points-and-reads-all-crossed-kato-derivatives-in-primitive-coordinates.md)。

### R3935 — One positive integer from the original elliptic Hankel matrix and the exact moving-prime factor of its shifted last row

原椭圆 Hankel 阵末行的四阶 Euler 逆给同一正整数和精确移动素数余式，读取原中心二阶及低阶余因子。[完整证明](results/R3935-one-positive-integer-from-the-original-elliptic-hankel-matrix-and-the-exact-moving-prime-factor-of-its-shifted-last-row.md)。

### R3939 — A quadratic prime divisibility budget with leading constant three for one Hankel series retaining every pole of the original elliptic source

保留原椭圆源全部复极的一条有理级数给二次整除预算；证明中区分原行列式的非零子列与本身已有更大整除量的人工正项。[完整证明](results/R3939-a-quadratic-prime-divisibility-budget-with-leading-constant-three-for-one-hankel-series-retaining-every-pole-of-the-original-elliptic-source.md)。

### R3943 — The exact Cauchy block rank of one original elliptic moment matrix at all macroscopic ordinary primes and a divisibility constant of twenty-four log two

同一原矩阵在宏观普通素数处有精确 Cauchy 块秩及 24log2 的二次坏素预算；所需严格高度界必须用于未填充行列式的非零子列。[完整证明](results/R3943-the-exact-cauchy-block-rank-of-one-original-elliptic-moment-matrix-at-all-macroscopic-ordinary-primes-and-a-divisibility-constant-of-twenty-four-log-two.md)。

### R3947 — Exact finite-place cancellation against the genuine rank-zero reference in the truncated determinantal content of the original elliptic moment matrix

原矩阵与真正秩零参考的截断行列式系数 content 商在全部有限处精确消去共同因子，宏观普通素的余量准确为原非单位条件乘二倍真块秩。[完整证明](results/R3947-exact-finite-place-cancellation-against-the-genuine-rank-zero-reference-in-the-truncated-determinantal-content-of-the-original-elliptic-moment-matrix.md)。

### R3951 — The exact quadratic cost of one genuine old-pole configuration in the unpadded elliptic determinant comparison

原未补正行列式中一项真极点配置的全有限归一二次成本严格超过所需阈值，排除逐项绝对值法而不对签名和断言下界。[完整证明](results/R3951-the-exact-quadratic-cost-of-one-genuine-old-pole-configuration-in-the-unpadded-elliptic-determinant-comparison.md)。

### R4100 — The fourth Euler primitive of the original curve has additive monodromy with unbounded rational denominators on every finite-type flat realization

原 Euler 原函数的加性单值群含无界素分母，因而不可能来自所指定有限型有限秩平坦实现的代数 Picard–Vessiot 表达。[完整证明](results/R4100-the-fourth-euler-primitive-of-the-original-curve-has-additive-monodromy-with-unbounded-rational-denominators-on-every-finite-type-flat-realization.md)。
