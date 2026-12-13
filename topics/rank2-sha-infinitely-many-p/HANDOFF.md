# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：92fc972a52424836bf8e4a0016d0cef8e7dfee36

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3285、3289 在同一完整曲线层取 $W=(1-W_q)(1-W_r)(T_7-8)\{0,\infty\}$，固定 $Y^\circ$。$q,r\equiv-1\bmod13d$ 时，$|\langle W,\{1/13,-1/13\}\rangle|=8$。[有理交数](notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md) $I_t(z)=\langle(R_t^2+z)^{-1}W,Y^\circ\rangle$ 的整个分母可强迫增长，两两公因子精确为 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。须避开任意有限集合使公因子大于一。单靠实下界不够。

[四惰定正阶](notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)的有号范数 theta 在整个剩余包中的投影，模 $p$ 非零可证 $\Sha[p]=0$。须在无穷多个 $p$ 各取四个惰素数，使两正两负的真投影非零。未投影首项恒为单位。R3290、3294 的真塔公式对提升成立，须控制原曲线上的项。R3743 双边阵末 Smith 因子给平方自由整除链，须证无穷多次严格增长。

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

R3265–69 [一对真 Steinberg 处](notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)即给整个通常截群。每个大分裂 $p$、每个 $a\ge2$ 有无穷多组一分裂一惰性 $q,r$，使全正号新形式 $g$ 的整个 Selmer 群恰是原 $\Sha[p^a]$，两处单值化赋值恰 $a$。R3234、3700 给 $v_p L^{\rm alg}(g,1)=2a+\ell\Sha[p^a]$。须无穷多个 $p$ 各有一层真值 $<4a$。已知每个 $p$ 均能得到非零真值，单纯非零不足。

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

R3186–3245 原两型端点、分歧和原样截面见问题页。R3715–23 需第四或第五 Smith 因子无限支撑。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

更早的原角、389a1、整 Brandt 表、Heegner 阶、Poitou–Tate 和类群路线见问题页及索引。只在公开仓库 Actions 计算。

## 新增数学结论

### R3292：A two-dimensional rational point sieve gives logarithmically many ordinary primes with primitive original localization in any fixed split ray

对原秩二有理格作联合理想筛，在指定 CM 分裂射线上把本原定位素数计数加强至对数量级。[完整证明](results/R3292-a-two-dimensional-rational-point-sieve-gives-logarithmically-many-ordinary-primes-with-primitive-original-localization-in-any-fixed-split-ray.md)。

### R3293：Fifty-four pairs of split primes present the entire old residual idempotent to every precision on all the moving levels

对任何有限组 $24300D$ 平方自由加层，用固定环类群的五十四对分裂素数，得到 $\sum(T_u-T_v)=162 e_E\bmod p^b$，在完整整 Hecke 代数任意精度成立，不受幂零或同余指数影响。每对可在任意给定模数同余。四惰原投影化成八个二元范数卷积的素数差和，须证无穷多处真有号和不被 $p$ 整除。[完整证明](results/R3293-fifty-four-pairs-of-split-primes-present-the-entire-old-residual-idempotent-to-every-precision-on-all-the-moving-levels.md)。

### R3294：An entire anticyclotomic tower of zero usual Selmer groups, its exact Greenberg module and the original full two-variable module in a divided native presentation

同时消去两侧通常 Selmer 后，整座反圆分塔乘最初 $a-1$ 个圆分层通常群仍为零。精算同塔 Greenberg 对偶，并以 $p^aI+W\mathcal B$ 表示完整二变量模，除去 $W$ 的矩阵模 $p^a$ 恢复原曲线的二变量模。[完整证明](results/R3294-an-entire-anticyclotomic-tower-of-zero-usual-selmer-groups-its-exact-greenberg-module-and-the-original-full-two-variable-module-in-a-divided-native-presentation.md)。

### R3295：Two extra wild layers detect the exact global Heegner vanishing order and its first nonzero original strict class at every study prime

两层附加野深度检测真实整体 Heegner 消失阶，在每个研究素数处得到首个非零的原严格类。[完整证明](results/R3295-two-extra-wild-layers-detect-the-exact-global-heegner-vanishing-order-and-its-first-nonzero-original-strict-class-at-every-study-prime.md)。

### R3296：Almost all height in each primitive Miller shift is squarefree and its rational primes read the original cyclotomic Frobenius digit

用所引随底域变化的 sharp higher abc 形式化结论，原始 Miller 平移的单重因子占几乎全部高度，底下每个有理素数都满足 $q^{p-1}\equiv1\bmod p^{1+t_b}$。整群无限将迫使极大的有理素因子。此条保留该外部输入，主目标不依赖它。[完整证明](results/R3296-almost-all-height-in-each-primitive-miller-shift-is-squarefree-and-its-rational-primes-read-the-original-cyclotomic-frobenius-digit.md)。

### R3297：Two parallel progressions of split primes give arbitrary scalar multiples of the full integral idempotent and the true winding ideal

在任意有限批普通素数、平方自由加层和精度下，两行同公差分裂素数每行每块三百二十四项的交错 Hecke 和，可在完整整代数同时指定任意标量乘原剩余幂等元。用普通惯性与复共轭构造在全部原剩余分支上同时互换惯性两线的元素。双提升上固定路径的真交数逐块恰跑遍各 $p^{\ell\Sha[p^{a_p}]}$ 在模 $p^{2a_p}$ 的理想。[完整证明](results/R3297-two-parallel-progressions-of-split-primes-give-arbitrary-scalar-multiples-of-the-full-integral-idempotent-and-the-true-winding-ideal.md)。

### R3298：The explicit definite quaternion order, all signed norm theta series and a 128-cusp test for the four inert native central values

四惰标记给显式定正阶 $\mathcal O_K\oplus90\mathcal O_Kj$ 及六十四项有号范数 theta。全新且原剩余投影系数的赋值是两侧通常长度和。某组两正两负投影模 $p$ 非零等价于原 $\Sha[p]=0$；在指定符号空间 Sturm 界缩小一百二十八倍。[完整证明](results/R3298-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)。

### R3299：One unstabilized point on the original curve reads every strict Heegner digit at a full-order split Frobenius

强分裂射线上选满阶 Frobenius 后，原曲线单个图顶点的固定旧投影读出严格 Heegner 特化的每一位，不需另对野层标记求和。[完整证明](results/R3299-one-unstabilized-point-on-the-original-curve-reads-every-strict-heegner-digit-at-a-full-order-split-frobenius.md)。

### R3300：One CM linear relation on the two actual halving translations at logarithmically many primitive ordinary study primes

沿本原定位的对数量级普通素数，在二分点全分裂下可迫使两个真正二除平移满足 $a+\omega b=0$，分裂于任选固定奇导子 CM 射线。[完整证明](results/R3300-one-cm-linear-relation-on-the-two-actual-halving-translations-at-logarithmically-many-primitive-ordinary-study-primes.md)。
