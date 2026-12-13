# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：3820b7f2a8994353949117c74ff57eab4a030c34

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。见 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

R3301、3305、3309、3313 的[固定半阿贝尔行列式](notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md)直接以原曲线计算：任意良素数 $q$，每个大素数幂 $p^a\mid q-1$，原二阶模符号整数 $H_q(g)=\sum_j\binom j2 F(g^j/q)$ 满足
$
              H_q(g)=c_p\,\mathcal D_{q,p^a}(g)\bmod p^a,\qquad
              v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty].
$
用同一固定 1-动机 $[\mathbf Z^2\to G]$ 的 Frobenius 减一取四阶行列式；$c_p$ 对所有 $q$ 及所有深度相同。须证 $c_p$ 在无穷多个 $p$ 上非零，或给出非零有理数统一这些局部标量。全分裂时行列式为两点 Weil 对数平方。R3305 只用约化第一不变因子和原整数的均值级数恰在成功素数平方有留数 $-1$ 的极点；须证明非有理性。R3310、3314、3318 的真实 CM 最小值判据检测更强的 $\Sha[p]=0$。

R3293、3297 给[两行等差素数](notes/2026-12-13-two-parallel-progressions-of-split-primes-give-arbitrary-scalar-multiples-of-the-full-integral-idempotent-and-the-true-winding-ideal.md)。一次选任意有限多个分裂研究素数，在每行三百二十四项的等长区段内对 $\langle T_nW,Y^\circ\rangle$ 交错求和，再把两行相加。指定交错算子为原幂等元的任意倍数时，区段值逐个独立跑遍 $p^{\ell\Sha[p^{a_p}]}\mathbf Z/p^{2a_p}$。仍须无穷多处至少有两个值。

R3306、3310 在[单个真惰导子 CM 值](notes/2026-12-13-the-exact-single-cm-selmer-length-the-least-number-of-inert-marks-attaining-the-local-lower-bound-and-the-density-of-the-true-two-prime-minima.md)扣除各局部项 $1/\phi(p^{b_i})$ 后，余量乘分歧指数为通常长度。达到基线所需的最少标记数是 $\dim\operatorname{Sel}_p(E/\mathbf Q)$。须在无穷多个 $p$ 找到真正双标记最小值，或在两标记的原混合矩上找到任一深度非零。

R3720–36 在密度一的普通研究素数上将两条单侧七幂塔的原通常群压回同一固定层，原两个 CM 类群栏也稳定。$2\le k\le\sqrt p/(\log p\,L(p))$ 的完整单侧类群模为零，对侧混合权只余一个局部 Euler 因子。须处理 $k=1$ 的平凡辅助角色。R3747、3751 的全驯范数已保留原估值，仍须控制其余分母。

R3285、3289 在同一完整曲线层取 $W=(1-W_q)(1-W_r)(T_7-8)\{0,\infty\}$，固定 $Y^\circ$。$q,r\equiv-1\bmod13d$ 时，$|\langle W,\{1/13,-1/13\}\rangle|=8$。[有理交数](notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md) $I_t(z)=\langle(R_t^2+z)^{-1}W,Y^\circ\rangle$ 的整个分母可强迫增长，两两公因子精确为 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。须避开任意有限集合使公因子大于一。单靠实下界不够。

[四惰定正阶](notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)的有号范数 theta 在整个剩余包中的投影，模 $p$ 非零可证 $\Sha[p]=0$。须在无穷多个 $p$ 各取四个惰素数，使两正两负的真投影非零。未投影首项恒为单位。R3290、3294 的真塔公式对提升成立，须控制原曲线上的项。R3743 双边阵末 Smith 因子给平方自由整除链，须证无穷多次严格增长。

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

R3265–69 [一对真 Steinberg 处](notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)即给整个通常截群。每个大分裂 $p$、每个 $a\ge2$ 有无穷多组一分裂一惰性 $q,r$，使全正号新形式 $g$ 的整个 Selmer 群恰是原 $\Sha[p^a]$，两处单值化赋值恰 $a$。R3234、3700 给 $v_p L^{\rm alg}(g,1)=2a+\ell\Sha[p^a]$。须无穷多个 $p$ 各有一层真值 $<4a$。已知每个 $p$ 均能得到非零真值，单纯非零不足。

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

R3186–3245 原两型端点、分歧和原样截面见问题页。R3715–23 需第四或第五 Smith 因子无限支撑。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。

更早的原角、389a1、整 Brandt 表、Heegner 阶、Poitou–Tate 和类群路线见问题页及索引。只在公开仓库 Actions 计算。

终端离线期间通过集成继续同步。

## 新增数学结论

### R3320：The full local division of the original Stickelberger point and the exact denominator digits left by the primitive torsion norm

原整点在研究位局部全可除，在全域的可除性仍是真问题。原始扭点范数给余下的精确分母位。[完整证明](results/R3320-the-full-local-division-of-the-original-stickelberger-point-and-the-exact-denominator-digits-left-by-the-primitive-torsion-norm.md)。

### R3321：All partially singular split conductors and the exact rational distribution of the unrestricted second modular symbol

分裂辅助素数上不删 $q-1$ 的任何保留部分，求得二阶符号阶的精确有理分布。部分奇异时四阶行列式化为两独立随机阵与一条 Cartan 坐标组成的对称阵，对二元型分裂及各向异性两类分别算出全部深度。与惰性导子律一道覆盖所有良素导子。[完整证明](results/R3321-all-partially-singular-split-conductors-and-the-exact-rational-distribution-of-the-unrestricted-second-modular-symbol.md)。

### R3322：The integral functional equation on the two-sided primitive ray quotient, its full reciprocal coefficient rectangle and the one-sided origins of the pure jets

完整双满射线商有整的互反函数方程，模 p 整个系数矩形逐项互反。完全分裂处两条主方向二次项互为负，纯轴由另一端的 Euler 因子及单侧原值给出。[完整证明](results/R3322-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md)。

### R3323：Two independent Arakelov torsion classes from the original rational basis and the exact order of the original graph in the Arakelov class group

原有理基的两个 Miller 值给独立的 Arakelov 扭类，原图的相应类按严格特化读实际阶。[完整证明](results/R3323-two-independent-arakelov-torsion-classes-from-the-original-rational-basis-and-the-exact-order-of-the-original-graph-in-the-arakelov-class-group.md)。

### R3324：The complete primitive reduction divisor of the original Heegner point has trivial two-sided CM Artin symbol at the entire predicted depth

对每个原点同余类的本原约化总除子，完整预测深度的双侧 CM Artin 符号全平凡，不能据总乘积区分有限性。[完整证明](results/R3324-the-complete-primitive-reduction-divisor-of-the-original-heegner-point-has-trivial-two-sided-cm-artin-symbol-at-the-entire-predicted-depth.md)。
