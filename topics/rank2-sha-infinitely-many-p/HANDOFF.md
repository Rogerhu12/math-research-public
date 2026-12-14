# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：7d3d526e604bdca251da88f35afb98f47afef068

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3325、3329 对[原二阶符号的完整分布](notes/2026-12-14-a-uniform-total-variation-rate-for-the-complete-original-symbol-law-with-no-bound-on-the-primary-lengths.md)给一致全变差速度 $(\log\log X)^{3/2}/\sqrt{\log X}$，不需约束任何 $t_p$。须独立证明有限主部素数支撑无限。

R3438、3450 的[两个固定秩零源](notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md)在真实旧极投影下给 $K(X-Y)G_{225}(z+Y)$，$K$ 是秩零 $E_{810000}$ 的固定加法核。R3844 在非实 CM 单位图 $(Z,\omega Z)$ 上用 $\det_{\mathbf Z}(x,\omega x)=Nx$ 精确重建完整原素导子模符号。R3442、3446 已给真正固定矩阵及原始二阶读数的整饱和格，尚须越过同一 $H_q$ 因子的重复。

R3788 给 $89$ 处原二阶符号的单位锚。R3800 的真模参数纤维提供原两方向的固定整数倍。R3836、3840 把同一有理 Betti 周期化为两椭圆 Dedekind 因子和相对 Gersten 符号，绝对 étale Chern 在该无穷小特化为零。R3848 的真余维一边界保原两个有理点类仍可有任意大的 Kummer 群，须证明这些非无穷小路径与原点切导之间的整比较。固定解析比例尚未统一 $c_p$。

R3867、3871 以指定 Weber 零读取原中心及原 $X^2$ 系数。R3883、3887、3891、3895、3899 算出原零与 Euler 删源零的非阿贝尔域、精确距离及互素局部分歧，这些结论在 $[X^2]C_p=0$ 时仍成立。已改查同一未平移源的跨素数四阶差分，须取得对原二阶系数的新约束。

R3317、3321 对每个良素导子都取 $M_q$ 为 $q-1$ 去固定坏集，$J_q=M_q/\gcd(M_q,H_q)$。[惰性导子律](notes/2026-12-13-an-exact-law-for-the-untrimmed-tame-symbol-at-inert-conductors-and-an-identity-between-its-densities-and-those-at-fully-split-conductors.md) $\Pr(p^k\mid J_q)=(1+p^{-2})(1-p^{-5})^{-1}p^{-t_p-k}$，$t_p$ 为整个通常长度。已知 $J_q/\mathrm{rad}(J_q)$ 极限分布的支撑由且仅由有限主部素数生成。须证明该支撑不能有限生成。R3776、3780 表明，拟统一 $c_p$ 的定标一动机须包含原有理点的两个方向；有限列 Steinberg 辅助商及环类域上的除点均不能代替。

R3301、3305、3309、3313 的[固定半阿贝尔行列式](notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md)直接以原曲线计算：任意良素数 $q$，每个大素数幂 $p^a\mid q-1$，原二阶模符号整数 $H_q(g)=\sum_j\binom j2 F(g^j/q)$ 满足
$$
              H_q(g)=c_p\,\mathcal D_{q,p^a}(g)\bmod p^a,\qquad
              v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty].
$$
用同一固定 1-动机 $[\mathbf Z^2\to G]$ 的 Frobenius 减一取四阶行列式；$c_p$ 对所有 $q$ 及所有深度相同。须证 $c_p$ 在无穷多个 $p$ 上非零，或给出非零有理数统一这些局部标量。全分裂时行列式为两点 Weil 对数平方。R3305 只用约化第一不变因子和原整数的均值级数恰在成功素数平方有留数 $-1$ 的极点；须证明非有理性。R3310、3314、3318 的真实 CM 最小值判据检测更强的 $\Sha[p]=0$。

R3293、3297 给[两行等差素数](notes/2026-12-13-two-parallel-progressions-of-split-primes-give-arbitrary-scalar-multiples-of-the-full-integral-idempotent-and-the-true-winding-ideal.md)。一次选任意有限多个分裂研究素数，在每行三百二十四项的等长区段内对 $\langle T_nW,Y^\circ\rangle$ 交错求和，再把两行相加。指定交错算子为原幂等元的任意倍数时，区段值逐个独立跑遍 $p^{\ell\Sha[p^{a_p}]}\mathbf Z/p^{2a_p}$。仍须无穷多处至少有两个值。

R3306、3310 在[单个真惰导子 CM 值](notes/2026-12-13-the-exact-single-cm-selmer-length-the-least-number-of-inert-marks-attaining-the-local-lower-bound-and-the-density-of-the-true-two-prime-minima.md)扣除各局部项 $1/\phi(p^{b_i})$ 后，余量乘分歧指数为通常长度。达到基线所需的最少标记数是 $\dim\operatorname{Sel}_p(E/\mathbf Q)$。须在无穷多个 $p$ 找到真正双标记最小值，或在两标记的原混合矩上找到任一深度非零。

R3720–36 在密度一的普通研究素数上将两条单侧七幂塔的原通常群压回同一固定层，原两个 CM 类群栏也稳定。$2\le k\le\sqrt p/(\log p\,L(p))$ 的完整单侧类群模为零，对侧混合权只余一个局部 Euler 因子。须处理 $k=1$ 的平凡辅助角色。R3747、3751 的全驯范数已保留原估值，仍须控制其余分母。

R3285、3289 在同一完整曲线层取 $W=(1-W_q)(1-W_r)(T_7-8)\{0,\infty\}$，固定 $Y^\circ$。$q,r\equiv-1\bmod13d$ 时，$|\langle W,\{1/13,-1/13\}\rangle|=8$。[有理交数](notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md) $I_t(z)=\langle(R_t^2+z)^{-1}W,Y^\circ\rangle$ 的整个分母可强迫增长，两两公因子精确为 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。须避开任意有限集合使公因子大于一。单靠实下界不够。

[四惰定正阶](notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)的有号范数 theta 在整个剩余包中的投影，模 $p$ 非零可证 $\Sha[p]=0$。须在无穷多个 $p$ 各取四个惰素数，使两正两负的真投影非零。未投影首项恒为单位。R3290、3294 的真塔公式对提升成立，须控制原曲线上的项。R3743 双边阵末 Smith 因子给平方自由整除链，须证无穷多次严格增长。

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

更早的原角、389a1、整 Brandt 表、Heegner 阶、Poitou–Tate 和类群路线见问题页及索引。只在公开仓库 Actions 计算。

终端已恢复，离线期间通过集成继续同步。

## 新增数学结论

### R3332

在固定旧二除与 Gaussian 标记分裂后，两点的任意固定二进约化数据仍以明确的几何密度出现。[完整证明](results/R3332-every-fixed-dyadic-reduction-profile-of-the-two-original-points-occurs-with-trivial-halving-and-gaussian-frobenius-at-an-exact-geometric-density.md)。

### R3333：Superquadratic denominator height of the actual rank-zero addition matrix on one-dimensional and balanced CM indices

原两秩零加法核的单一满阶行列式在本原 CM 分母处有精确极阶。平衡范数 O(m) 的指标给高度至少 m^{5/2−ε}，有理范数保留下界；一维指标至少 m^{3−ε}。[完整证明](results/R3333-superquadratic-denominator-height-of-the-actual-rank-zero-addition-matrix-on-one-dimensional-and-balanced-cm-indices.md)。

### R3334：One p-adic root governs every unequal primitive CM center on a fully calibrated ray at every large study prime

在校准射线上只需一个真 p 进根就能判定全部不等阶弱中心的非零性及真循环长度，整族最多一枚真实弱角色例外。[完整证明](results/R3334-one-p-adic-root-governs-every-unequal-primitive-cm-center-on-a-fully-calibrated-ray-at-every-large-study-prime.md)。

### R3335：The unique rational correction that lifts the genuine centered graph point through one descending cyclic isogeny and its exact height cost

中心化图点经一次下降同源提升的有理修正唯一，给出其实际高度代价。[完整证明](results/R3335-the-unique-rational-correction-that-lifts-the-genuine-centered-graph-point-through-one-descending-cyclic-isogeny-and-its-exact-height-cost.md)。
