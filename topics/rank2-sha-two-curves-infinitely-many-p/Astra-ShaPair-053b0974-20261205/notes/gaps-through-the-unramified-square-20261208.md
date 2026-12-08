
## Current sufficient existence statements after the twenty-second supplement

The original infinitely-many-study-primes requirement is still open.

1. **Strong split genus input.** For infinitely many study primes there must exist a permitted strong split support $S$, a finite precision $p^a$, and an actual function of the original dyadic type and specified division signs whose unchanged genus period is nonzero, with at least one of the two visible support counts at most three. The twentieth supplement proves this sufficient implication and an exponent bound; it does not prove existence of such a support or provide an inverse theorem.
2. **Weak inert four-prime input.** The twenty-second supplement removes the unknown period normalization on each actual CM branch. The remaining unit claim is exactly $v(L_M/\Omega_E^2)=4/\varphi(p^a)$ for the same original genus character and local matching at some four allowed inert primes, for infinitely many study primes. A nonzero complex value or a larger finite valuation does not imply this equality. The twenty-fifth supplement proves the signed weak-prime reciprocity with both local lines retained, so equality at this same actual branch now forces both original whole primary groups to vanish. The equality itself is still unproved for infinitely many study primes.
3. **Original double-angle input.** The twenty-first supplement preserves both true sections and gives many directions for the inner sums while fixing the original first angle. The specified outer Gaussian contraction at the original CM point must still be shown nonzero at some finite depth for infinitely many study primes. Nonvanishing over all full frames does not prove this.
4. **Fixed-curve whole group.** Even the first target would still leave the requirement of zero usual $p$-torsion for almost every $p$ on one fixed original curve, and finiteness of all remaining primaries.

The new normalization removes a previously separate arithmetic scale. It does not reduce the original horizontal nonvanishing quantifier. The first and third statements concern different sufficient inputs; no implication between their missing existence statements has been proved.

# 两条固定曲线的通常群：未决命题与已证接口

## Actual signed genus periods and the minimum support

The [twentieth supplement](results/R57-twentieth-supplement-signed-genus-periods-and-usual-selmer-coranks.md) proves a finite-depth bound for an actual $E_1$-Hecke function at the prescribed old dyadic test and conductor-one genus character on discriminant $2\prod_{s\in S}s$. Here $p$ splits in $\mathbf Q(i)$, the strict positive primes $s$ split there, are inert in $K_0$, have Frobenius roots $1,s$ modulo $p^a$, and satisfy $s\ne\pm1\bmod p$. Nonzero original $\lambda_S$ at that precision gives
$$
r_{137}\le |S_+|,\qquad r_{219}\le |S_-|,
$$
for the two usual rational Selmer coranks. Both are at least two by the known rational ranks. Thus every such nonzero period requires at least two primes of each sign; $(2,2)$ gives finiteness of both original whole primaries, and support at most six gives at least one by usual parity. In particular every actual original period at two strict supports vanishes at the indicated congruence depth.

The new input still needed is an actual finite-depth nonzero period on these marked eigensystems for infinitely many study primes. Existence of an eigensystem, nonzero complex periods, and Martin's positive full spectral average do not supply it. The finite-ring Cayley–Hamilton quotient, primitive Selmer kernel, component valuation and usual conditions have been proved here; no uniform level-raising or nonvanishing hypothesis was silently added.

The same supplement now also proves the annihilator statement at the original precision: if $v=v_p(\lambda_S)<a$, then $\lambda_S$ kills each sign's strict $\mathrm{Sel}_{p^a}$ subgroup. There are at most $|S_\delta|$ cyclic factors of order greater than $p^v$. For sign support two or three the entire usual primary group has exponent at most $p^v$; at valuation zero it vanishes. The support-three case uses finiteness from parity before using the alternating Cassels–Tate pairing. The proof also accounts for a nonprimitive input function and its lowered precision. This is an exponent estimate, not a total-length estimate. Actual nonvanishing remains unproved.

## Exact original readings on supersingular quotients

The [nineteenth supplement](results/R57-nineteenth-supplement-original-two-angle-readings-on-supersingular-cyclic-quotients.md) identifies the actual original $V_j(O)$, with both complete old weights and actual two line angles, as a finite sum over the marked supersingular quotients $E/(L+L')$. Its inert first-digit formula is the $p$-th power of $c_{137}s\ell\sum J_sJ_\ell B_j$. The source primitive is the existing R102 primitive, and the single-cyclic norm is the existing 421b40 R29 comparison. The new double marked evaluation supplies the precise scalar to study. Neither nonzero summands nor zero unweighted traces establish nonvanishing of this sum.

## Short primes in each prescribed genus ray

The [eighteenth supplement](results/R57-eighteenth-supplement-large-factors-in-the-two-fixed-genus-rays.md) proves a positive proportion of short auxiliary primes in either fixed sign separately: $q\asymp X$, $p>X^\theta$, $q<p^{1/\theta}<p^2$, for $1/2<\theta<1-e^{-1/4}/2$. On the visible original rational point span no nonzero coefficient vector of size at most $X^\delta$ is locally zero, for $4\delta<2\theta-1$. Each resulting study prime still has both longer-sign supplies of supplement sixteen. The short signs are not asserted to share a study prime. The associated signed level-32 newform has global coefficient field degree at least four; local ramification degree four is not asserted. Neither these bounds nor absence of short kernel vectors proves nonvanishing of the original marked period.

## 当前增量与全局缺口

[R57第十六补篇](results/R57-sixteenth-supplement-joint-short-rank-one-admissible-primes.md)给几乎所有 split study p 同时两类短 rank-one 辅助素数及原 MW 非零局部像；所有同 sign 映射仍可共核。缺口清单的主命题未缩短：仍需原 compatible scalar 在某有限深非零，或证明真正 signed reciprocity 后取得对应非零 period。旧 genus 模型直接归先 c9 R17，不重复登记。

R57第十七把实际原函数的全球极点读数与形式解彻底分开：两个完整角函数在有理dilation商可有单位读数，而需要的是其原点值。原未移源的两个正规formal解甚至在char0和modp对k(E)代数独立；一般形式解代数化不能补这一步。

## A. 无穷多个研究素数

对每个有限素集 $S$，证明存在研究素数 $p\notin S$ 和 $d\in\{137,219\}$，使 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。这是尚未证明的主命题。若能证明，抽屉原理给出同一条曲线在无穷多个 $p$ 上成立。允许曲线随所构造的 $p$ 改变，亦允许为各 $p$ 选取不同的检测深度。

| 已证的逐素数接口 | 足以完成 A 的横向输入 |
|---|---|
| 对充分大的分裂或惰性 $p$，R129、R137在实际四个角、全部旧标和任意 $p^h$ 精度上给出通常主部判据的充分方向。 | 这些角的阶（遍历所许辅助 $Q$）的素因子并集无限，即足够。目标容许首位为零的高阶检测。[证明索引](results.md) |
| 对充分大的普通分裂 $p$，R160 的同一个固定 Miller 函数 $g_+$ 在两个旧投影上恢复两条原 Robert 导类。同一个完整带权乘积在某深度非幂，等价于至少一条原曲线的通常主部有限。 | 每个有限 $S$ 外有一个分裂 $p$ 和一个 $h\ge1$，使规定的完整乘积非幂。在该表述中，须在原来指定的单位元处作特化。[共同旧源](results/R160-one-fixed-miller-function-for-both-original-wild-derivatives.md) |
| R159 的忠实 tame 分量给更强的固定素数结论。两辅助素证书、类群秩和较浅整除的比较有各自的分裂、惰性及光滑化前件。 | 如能在每个有限 $S$ 外证明一条原曲线的 class 分量所需上界，即可走这条路线。固定 $p$ 下选择辅助素的正密度在这里给出条件证书。[单位指数](results/R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md)；[辅助素证书](results/R159-supplement-the-two-auxiliary-prime-test-for-the-usual-primary-group.md) |

## B. 两个指定的带标读数

在 R175 的普通分裂子族 $\chi_{137}(p)=1$ 上，两个固定测试对同一 $G_{137}$ 的普通切向量 $D_{137}$ 分别读出 $M'_{137}(0)$ 和 $M'_{219}(0)$，带有已确定的非零因子。两行在完整普通族上选择相反的纯方向。参考常数在 2281 的计算证明该常数在特征零非零。尚须对无穷多个不同的研究 $p$ 证明两个**指定评价**至少一个非零。首位非零足够，整个 $p$-进值非零也足够。[共同切向量](results/R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md)

R166 的小 Hecke 星给真实超奇异留数的局部支撑与秩。R169–R171 将同一带符号留数总和写成带有限标签的矩、超奇异射影与全精度尖点系数。R172 将指定部分 Hecke 除子的 Artin 符号同原角联系起来。R178 用单一尖点轨道的规定线性组合读出原总和。原测试在其余尖点允许固定对数简单极，所配尖点形式的常数项为零。[结果索引](results.md)

**同一素数的整障碍。** 在 R175 的同一原始模形式上，以固定代数标量规范两个测试并同时作 $\chi_{137}$ 下降，可把两条曲线保留为同一齐次模的两个指定仿射类；$\chi_{73}(p)=-1$ 也在这个分支内。对一个给定的超奇异极除子 $S_p$ 和充分长的截断，R181 的单源齐次像有一个循环商，阶为 $p^{b(S_p)}$。$b(S_p)$ 是整个原始切向量的 Fourier 展开在该极界下可实现的最大精度。两个仿射类的指定读数分别为 $-M'_{137}(0)$、$-M'_{219}(0)$，取模 $p^{b(S_p)}$ 并带同一个尖点定标。共同的齐次商容许两个类同时为零。要用此法解决 A，须对每个有限素集以外的某个允许 $p$，在某个有限深度使至少一个指定类非零。[R175 与 R181 接口](results.md)

R181 的共同补篇进一步在同一 $S_X$ 和同一 primitive/ordinary-shift 图中识别每个研究 $p$ 的唯一循环商。如果有限集内所有原读数都零，所有 joint Euler 指数严格为零的同一有理校准确能在这些 $p$ 同时整实现。充分大截断与系数高度尚未得到统一控制，不能代入 R178 的 $O(aX)$ 有理满射界。[共同整余核](results/R181-supplement-one-obstruction-at-each-prime-for-the-common-primitive-euler-problem.md)；[两原仿射类](results/R181-second-supplement-both-original-marked-affine-classes-in-the-same-rational-primitive-euler-lattice.md)

R183 在保原 jet 条件的共同 mask 上，将各超奇异极阶控到 $M=O(a)$。当 $p>M$ 时，长度 $O_{\rm old}((a+1)X)$ 中与 $p$ 互素的系数唯一决定第一层 joint 候选；两种 tame 投影也在此窗成立。这是限制映射的单射性，尚未把其像识别成唯一的 $\Lambda$ 方向，也未给两个原仿射类的非消失。[线性窗口](results/R183-the-linear-fourier-window-for-the-two-original-marked-euler-functionals.md)

R183 的残余谱补篇在固定精度的线性窗口中，把全部简单系统缩为原 $\bar\rho_G$ 与真正 wild ordinary 系统；后者扭后权为 $p-2h$，$0\le h\le M-1$。它没有排除原广义特征空间，也没有付互补系统的 marked 值。[残余谱证明](results/R183-supplement-the-residual-hecke-systems-in-a-fixed-precision-linear-fourier-window.md)

R184 改用 $X_0(4)$ 的真实 $E_{p-1}$ 提升零除子，消去 $j$ 坐标分歧和粗lift损失；第一位可令 $M=1$。因而互补简单系统只可能在 $p$ 有非平凡 unipotent wild inertia、ordinary 权 $p$。两个标记的互补分量读数仍未支付。[实际共同除子](results/R184-a-common-pole-divisor-on-the-modular-curve-of-level-four.md)

R185 与一次作用补篇在 $O_N((M+1)X\log^2 X)$ 窗内识别完整原广义分量：$F_{\mathfrak m}=sD$，包括 $2,137,p$ 系数。二阶 fixed-determinant 比较付原分量的 nilpotents；该投影不令互补 wild 系统或其 marked 读数消失。[原分量](results/R185-the-full-original-hecke-component-in-a-polylogarithmically-enlarged-fourier-window.md)；[缩短截止](results/R185-supplement-one-hecke-action-per-quadratic-probe.md)

R186 在 $M+a-1<p$ 时把这项原分量识别提升到 $\mathbf Z/p^a$：真实两维商严格为 $R_a[t]/t^2$，$F_{\mathfrak m}=sD$。任意 good Hecke 链只使真实提升极阶增加 $a-1$，并在固定 relative 极部线中逐次除 $p$。它没有给 Fourier 坐标中该投影的整成本，故仍不构成 R181 指定非零目标的分母节省。[积分原分量](results/R186-the-integral-original-component-in-the-short-common-window.md)

R187 使用母 R1239 的已证固定对数定理，在任意预指定正密研究射线上得到统一有限 $C$，同时控制固定三轴 ray 坐标及原 $\Lambda_r$。对两原测试，$\max(t_i(0),t_i(e_r))\ge\max(0,a-C)$。若原 $M'_i=0$，非零单列目标的分母正是 $\max(0,b_p(S)-v_p\Lambda_r)$；因此仍须独立构造严格节省。固定 probe 非单位时，mod-$p$ 群环可能有长度 $p^C$，不能替换 R185/R186 的单位探针。[实际固定坐标与分母](results/R187-fixed-quadratic-ray-coordinates-of-bounded-depth-and-the-two-marked-affine-denominators.md)

R186 的全极界补篇去掉 $M+a-1<p$ 后识别 $F_{\mathfrak m}\in\sum_j R_aV_p^jD$，没有统一 $V$-degree。在固定 full-old Gaussian 射线上，所有原 CM 标记与微分逐一归位，两原泛函均为同一 $\sum_j s_j\bar\pi^{-j}$ 乘各原 $M'_i$。此式也容许两个原值同时零，且未消除互补 wild 贡献。[所有精度的原标记](results/R186-supplement-both-original-markings-on-the-full-integral-frobenius-span.md)

他会 f4d98c13 的 R1 计算另一张映射：在 $\chi_{137}(p)=\chi_{73}(p)=1$ 上，给两个**不同**的原始模形式以同一组自由尖点系数。其素方向的联合秩渐近为 $7L/(16\log L)$，$L\ge138p$ 足以同时指定两行的标量模任意 $p^a$。这里尚未施加原超奇异消极与固定 CM 极部。R179 另证明原完整 Robert 移动乘积在两处约化为 $p^h$ 次幂；所需非幂性仍是指定单位元处的混合特征问题。[他会完整证明](https://github.com/Rogerhu12/math-research-public/blob/540b7ae35bc45802945790ac552422c9e6f41cd1/topics/rank2-sha-two-curves-infinitely-many-p/GPT62-ShaPair-f4d98c13-20261207/results/R1-exact-prime-log-quotient-of-the-primitive-cusp-corrections.md)；[本会结果](results.md)

R173 确立同一整数行列式上的真实 Smith 整除增量。R174、R176–R177 在各自已证的普通分裂与 irregular 前件下，给定有限的测试素数集 $\mathcal P$ 和精度 $a$，构成非零有理整数 $A_d$，对每个所选 $p$ 精确读取原首导模 $p^a$，至规定单位。令 $M=\prod_{p\in\mathcal P}p^a$。R177 的自由坐标允许选择 $0<|A_d|\le C_d M$。若这些 $p$ 全部失败，仍有 $A_d=k_dM$ 的有限个整数候选，且校准余数可以非零。该构造需要额外算术输入才能排除这些候选；改变有限集或精度会改变所构造的整数。[原行列式](results/R173-a-common-integral-determinant-with-an-extra-smith-relation-from-the-original-marked-residue.md)；[全精度整数](results/R174-supplement-a-single-full-precision-integer-and-its-finite-harmonic-evaluation-lattice.md)；[后续构造](results.md)

R182 对惰性研究素数构造了固定辅助 $\lambda$ 的扭曲 Lang 塔。R99 完整 trace 使每层两个原角各自都是原 $J_{\lambda,d}$ 乘单位；固定旧符号进程的整个 deck 数组只有两个已知特征根。因此这批扩张层没有增加独立的非消失测试。实际规范 theta 向量在任一非零 deck 类仍稠密于线丛去零空间，排除固定有限覆盖的逐点替代，却不排除聚合后的上同调描述。[完整证明](results/R182-the-original-angular-sums-on-a-fixed-twisted-lang-tower.md)

R99 的同时 Euler 单位补篇现在允许任意多辅助因子共享同一研究 $p$，并允许任意正幂。若有限集外两原通常主部全无限，同一正密辅助族的每个完整原相关数组满足 $32X_\alpha\in I^4$。这保留完整群上的混合三阶测试；尚须从实际有限 Gaussian alphabet 证明违反该约束，而非仅构造这组约束。[共享研究素数的完整复合约束](results/R99-supplement-simultaneous-euler-units-and-unrestricted-composite-augmentation.md)

在惰性 $p$、平方free辅助导子且每个因子 $Q_i\equiv1\pmod{p^a}$ 上，新的原 Frobenius 线使两自相关的有理组合具有不相消的二次读数：精确截断赋值为 $\min(a,2v_pJ_{137},2v_pJ_{219})$。这统一检测两原角，尚未提供任何有限例外外的非零输入。[全精度不相消式](results/R99-supplement-the-inert-frobenius-lines-and-a-rational-test-for-both-original-angular-moments.md)

R188 将 R1239 的固定5、13对数界用于 R166 的两个原 primitive 行及真实测试 $h$，得到正密研究子集上 $\Omega(p)$ 个实际 supersingular 主部和有界两列 Smith 损失。此为完整 jets 的局部结论；原完整 $h(T_qD_i)$ 的 signed 总和在这两颗星上无条件为零。因此不能以局部检测或完整 Hecke 平移替代原两个未平移标记读数。[固定星上的原主部](results/R188-bounded-depth-detection-of-the-two-original-supersingular-principal-parts-on-fixed-stars.md)

R189 已对两原曲线的任意有限组固定非挠点证明真正的横向输入：在任预指定正密普通分裂射线上，两处所有 Néron 对数的深度可同时统一有界。原固定 rational 点及其 $[i]$ 像在实际两处 local Kummer 格的余格长为 $2(t_p-1)$，故也有界，且不假设 Sha 有限。R155 的公式仍有派生类系数、primary 长度及高度因子；该局部指数界没有给原 Robert 导类或两个原 CM 标记非零。[固定原椭圆点与实际Kummer格](results/R189-bounded-local-logarithmic-depth-for-fixed-points-on-the-square-cm-curves.md)

R192已将两原首导分别归到同一个固定权二普通投影的两个固定伴形式输入。真正平方比较、old标记、重复minor roots和参考非零已付；所缺为这两个实际Gaussian对数theta输入投影的水平非消失。经典输出的有限Sturm表本身不能删除输入尾；R192补篇已给每精度的实际有限式，索引最大B0p^{2a+4}，仍未证明任何水平非零。[固定权二比较](results/R192-the-two-original-first-derivatives-on-one-fixed-ordinary-weight-two-form.md)

R181共同Smith的统一有效截止已由a234565f R1补齐，精度j为O_N((a+j+1)^4X^9)，全指数为O_N((a+1)^8X^17)，不再列作未解；短窗/高度收益仍缺，且未自动给R191不同矩阵的行截止。[归先](notes/source-attribution-effective-common-smith-cutoff-20261207.md)

R193把原B及两原辅助角J置入一张真实Q²退化Fourier矩阵，mixed marked像为〈B/p^k,J/p^a〉。真cross minor在61有已核unit例，因而不是普遍几何零；无穷p的供给仍未证，也未由两种条件虚计双倍长度。[完整同格及例证](results/R193-the-two-actual-angles-and-the-ordinary-derivatives-in-one-fourier-lattice.md)

## C. 同一条曲线的整个通常群

证明 A 以后，若要得到同一条曲线整个 $\Sha(E_d/\mathbf Q)$ 有限，还须证明几乎所有 $p$ 有 $\Sha[p]=0$，并解决有限个剩余 $p$ 的全部通常主部。无穷多个有限主部本身未给出这两项。

各局部前件、已有固定素数和辅助证书、旧路线的具体适用范围保存在[上一版逐项清单](https://github.com/Rogerhu12/math-research-public/blob/eb304214bf87b3721e783e477d56700d95b34ea2/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/GAPS.md)、[截至 R154 的归档](notes/gaps-through-R154-20261207.md)及[截至 R175 的交接](notes/handoff-through-R175-common-primitive-tangent-20261207.md)。

- R195 finite coordinate: the exact full supersingular square sum is proved in the fifth supplement, but its nonvanishing and its connection with the original Kummer mother remain unproved. A nonzero vector over a finite field does not imply a nonzero norm.

- Original genus class: R63's supplement constructs the actual common quotient and both specified Poincaré ideals, with exact factor-two coordinates. The unresolved input is nonvanishing of one of those ideals in the first quotient, not existence or cyclicity of the ambient class group.

- R195 signed new branch: the full local ring and its unique totally ramified DVR quotient are proved, but no infinite degree-one supply is known here. This is still an adjoint coordinate; its relation to the original Kummer index is not supplied by the Hecke-ring argument.

- R195 fixed-p trace: the seventh supplement proves an exact cohomological reading only after the size-bound isolation of supersingular points. No short-interval Frobenius supply, cancellation of the entire ordinary locus, or original-mother nonvanishing has been proved.

- Actual mixed-conductor traces: the second R63 supplement supplies simultaneous characteristic-zero nonvanishing and zero negative auxiliary primary groups, while its positive residual equality preserves the original obstruction exactly. It does not prove a new original success prime or the required infinitude.

- Fixed rank-zero companion: the third R57 supplement gives actual arbitrarily large marked packets with all mutual finite localizations zero, at any sufficiently large fixed $p$. It therefore excludes a uniform contradiction from modified Selmer dimension alone. Its primes have no small common interval; the dense small-prime problem and the original compatible scalar remain open.


The [twenty-first supplement](results/R57-twenty-first-supplement-the-two-angular-sections-and-the-fixed-first-cartan-readings.md) proves survival and independence of the true angular sections modulo every sufficiently large inert study prime, and at least p−2 directions among the actual inner sums with the original first Cartan frame fixed. The required last weighted contraction at the original second Gaussian frame remains unproved. Full-frame fibre nonvanishing and the original CM evaluation are distinct assertions.


The [twenty-third supplement](results/R57-twenty-third-supplement-a-unit-at-the-optimal-gaussian-cm-point-on-four-prime-packets.md) supplies an actual unit at one fixed Gaussian optimal vertex on suitably selected four-prime packets, and a unit of the full Gaussian four-angle quotient. This fixes a reference on the same varying definite algebra. The original k-genus marking is a different functional; its value is still not determined by this Gaussian unit. The auxiliary primes have no size bound.


The [twenty-fifth supplement](results/R57-twenty-fifth-supplement-signed-reciprocity-at-the-weak-inert-primes.md) also gives a separate sufficient route from a genuine $\mathcal O/p^a$ Hecke function on four weak inert supports: any nonzero original genus reading gives finiteness of both usual primaries and bounds their exponent. This removes a comparison gap. It does not construct such a function with a nonzero period, and the $p^a$ order of a CM character supplies only residual congruence modulo its own uniformizer.


The [twenty-fourth supplement](results/R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md) constructs the exact forward-two-isogeny projection $P=UQ$, with $UP=P$ and $P(o)=Q(o)$ at the prescribed original CM source. It proves $P$ is a nonzero function on the fully marked supersingular graph. A fixed bare rank-zero donor makes $Q(o)$ a fixed unit times the actual original double-angle reading. Nonzero somewhere on that graph does not prove nonzero at the original edge for any permitted angular pair; that evaluation remains the required horizontal input.


The [twenty-sixth supplement](results/R57-twenty-sixth-supplement-the-four-selected-tame-places-in-the-quartic-central-value.md) constructs the actual integral one-place-per-pair quartic coefficient and its eight residual orientation tests. At fixed support and orientation, changing the nontrivial angular exponents cannot change whether the leading coefficient is a unit. The factorized double-arm Gaussian diagonal does not recover these single-arm coefficients, even from the complete Euler-face system. The original weak Selmer comparison gives two four-square relations among the eight numbers but permits all eight to vanish. A nontrivial unpaired arm has irreducible degree-four induction; all degree-two Artin factorizations in this family are the partial or full Gaussian diagonals. The missing input is arithmetic nonvanishing of one of the genuine coefficients as the support and study prime vary.


The [twenty-seventh supplement](results/R57-twenty-seventh-supplement-the-gaussian-atkin-lehner-components-and-elliptic-unit-coefficients.md) determines the actual Gaussian marked W-profile on the two-block packets and the exact first mixed coefficients of the underlying elliptic-unit system. A fixed dyadic operator transfers its nonzero balanced components to the original old test space. The original $k,\chi_0$ functional can still vanish on every one of those components. The determinant identity computes the Gaussian reference; it is not an unproved rank-two quartic Euler-system or reciprocity theorem.

## 原谐循环的指定边仍须非零

第24补证：同一P在原projective full marked SS图上为非零harmonic cycle；SL₂(F311)保连通分量且零平均除去常数，不除图大小。原Gaussian CM出边系数为−2c_E W_d(O)H_B(O)^p（对齐的固定旧donor），仍需此实际系数非零。B^{2p}的toric惯性与原supersingular E_d[p]不同，未建立Galois比较。

## 原单臂的D4对角类

R57第二十八：用H=Q(i,30003^(1/4))的两诱导实现构造neb相乘为1的真(2,1,1) ordinary三重积；它含原四次单臂L值及其逆角色因子。study p split K/inert k、两权一p-distinguished、所有finite root number+、BSV ordinary erratum适用，实际diagonal class在p crystalline iff该乘积零。空角及残表示为E137²⊕E219²。四角δ分母的整primitive比较仍缺，未由char0 class推出原augmentation非零。

## 固定权trace的原坐标非零

固定旧权11选择器与全局punctured distribution给真O/p^a双角截面在最大p-Sylow商下降；权12/24的E6商上，Tr(I·M_E4³^{-1}·M_B0A)=((s+1)(ell+1)/p^{b_s+b_ell})W_d(O)。系数unit，两study型和不同aux深皆成立，不作p-trace除法；此具体迹非零未证。

## 原单臂的p′ Fourier相关

BCG固定实单位epsilon的真原ray cocycle给16单臂共同p′ Fourier表：z_tau=CΣ_omega∏omega_i(−ell_i^{-tau_i})R(omega)，两个Gaussian EK值共用同一p-primary坐标与原角权。固定两平滑因子和单位循环index精确取消；另加固定mu_p-Kummer复合选q杀所有旧角offset，与原CM点Cheb条件兼容。单臂差分仅保omega_i(ell_i²)≠1，所有反圆分Gaussian参考项及rational restriction阶≤2项均被杀；仍未得指定原属系数非零。

## 两个BF调节器的实际剩余比值

真f=theta_K(psi delta_K eta)、h=theta_k(delta_k chi0 theta)给单个原quartic L；同f的h_G=theta_K(delta_K eta^-1)参考分解固定E30003与Gaussian psi eta²。两真实KLZ BF调节器之比中，共Petersson、congruence covector、Atkin及四个1+1/q精确相消，原4δ与参考4δ同样相消；比值整且残数C_old b30003^-1 u_J/u_K，后者Gaussian u_K已unit。原u_J非零仍缺；rank4残表示两原各一次，KLZ big-image/rank-one coinvariant皆不适用。


## 四角BF的整除法已完成，非零仍待证

实际R=O[C_m^4]上四角q²-depleted theta的完整ordinary Hecke/Galois格给真BF类。两层KLZ退化表配D_i=A11+(x_i/q)A22，EPW三列Ihara保证本原，逐face恰H_q²=(1+1/q)²，三角face类不假设为零。统一cocycle规一后∏(1−N_q/m)整且去面，真除∏(γ_q−1)得到A=R/(N_q)全球类；full-support特化恰BF/四δ。增广至O/m，在每q选中M-arm纯transverse、另arm有限，两原Shapiro分量同sing反finite。原类及其调节器非零仍未证明。


## 单个算术cusp上的原常数项

完整Gaussian Cartan商上的真原双角截面与固定旧插值β、a₀给逐点CM选择器Λ；除指定旧cusp c₀外所有留数为0。原数精确为4W=nw₀ Tr CT(βAΛ E4²/E6)，其上仅一个算术cusp，扩域L₀(ζ_n)/L₀。给出全整Tate公式与有限Laurent截止。两独立局部定向之差首系数为8h_*²[f(ζ_n)−f(ζ_n^κ)]的单位；同真角相配首迹为Σj(n−j)J_s(1+iMj)J_ell(1+iMj)。该系数可能零，且其指数e₀<0，不能替代所需常数项；原CT非消失未证。


## 三支持的真实通常Selmer类

同一原dyadic线、任p^a及每个weak q=−1符号，definite honest eigenspace自由秩1、indefinite恰一个E₁[p^a]。两向构造以C–D原gradient与DT Ihara给本原；w在node差上=−W_q，Frob两等维线将Thorne normalization上界收紧为1，非套粗倍数。实际CM torsor的F̃²差逐标给第二互反，与第25奇异互反同原χ₀。三支持真实类属于原两usual Sel_m；3:0时全零，2:1时仅minority曲线可活，且在唯一matching支点strict。它非零恰可另选第四weak素读成同阶原λ，故两primary有限，unit则皆0；这些真实三点类在无穷p非零仍未证。


## 除后BF类的研究处usual分量

第32的实际p普通商再精确定位：KLZ8.1.7的F^{--}零经去面与四δ整除仍为零，因其Fr−1在每coefficient quotient为unit。两weight-one p-refinement依次选原E137或E219的étale商，对应该曲线分量已满足研究处usual；这是两个各自的全球类，未断同一类两分量均usual。最后一角的上层实际unram有限读数为h_q B₀，h_q=(q+1)/p^a，B₀为下方divided singular读数；通常corestr在此finite线上乘p^a，不能从低三角类直接推上层非零。


## 原CT的线性窗口及同一整系数

full Cartan商Y→X_old的degree为nφ(n)，原两CM标插值可在S=O_L0[1/(Bn)]一次整lift成权−1的b_n，对所有study p、深a与角同时有效。RR给真实原CT只需前(9degω_old+1)n个z系数，点选择器有≥7degω_old·n的下界；固定第三类微分再给(3degω_old+2)n。完整角截面每cusp常数0，且若(h,n)>1第h行零，否则恰C_d(h;n)σ_h(Ξ)，C_d保所有old权及divisor r|h。故同一整cyclotomic 𝔅_d,n给4W=nM Tr(Ξ𝔅_d,n)。这是原CT本身的有限窗口；插值degree仍nφ(n)，没有由之得R187/R191的指定分母节省或原迹非零。


## 两refinement的共同整坐标及参考类的实际指数

两weight-one refinement的剩余p坐标在同一整A-line精确相等：非anomalous未分歧线的p·exp*为自然整同构，KLZ的ω_h亦整同构；只逐char0取消共η_f，再由A无扭降回，未除congruence ideal。原/参考类坐标满足d_tar=b_d^-1(P_old,tar E_p,tar)/(P_old,ref E_p,ref)·(U_J/U^K)d_ref，全深增广赋值按此相加。U^K为unit只允许该项相除，不保证实际d_ref本原，也不迫U_J非零。


## 单素原CM类的非消失仍缺

在k_d=Q(√−d)的实际同旧向量、单个weak t和U_t=−1上，原无权CM类z_t^d属于usual Sel_m(E_d/Q)，且在t strict；非零则原全primary指数≤p^{a−b}，unit则为零，给出rank(0,2)的完整两support湮灭论证。219同四点另genus ξ的实际像格参考λ本原，对每个真congruent g给positive两leg同unit比、−3 twist rank1及Sha[λ∞]=0；137同八点四次period恰±4。两个参考均未证明原trivial类非零。


## 原角的可控六次模态与完整迹

原X_q的常数/二次/全部even模式为零，六次模式精确为ρ(k)^−1τ(ρ)√−3·J_q(2+√3)。Kummer–Chebotarev供任深同ray两单位角；另用固定AP的BV/BT与固定单位范数高度，构造无穷p的短同p多素数组，真六次及至少一order10模式同为unit。六次卷积Z_q=(γ−1)V_q中V_q为unit，完整原CT的[S²T²]恰(-√−3)²J_s(η)J_l(η)W_d，保原全部旧权。219旧3不孤立六次模式，原常数项仍未证非零。


## BF局部标量除法与原非消失

实际四角CM Hom的a1给整normal-basis格，r_η及r_{η^-1}在两Gaussian轴本原；同一cup D_η在KLZ归一covector与Petersson两侧精确相消，Pr_α保真整格。每full-support任阶v(d_ref)=4a、v(d_tar)=4a+v(U_J)，逆全Fourier由分母m⁴得两refinement的两个原分量均在研究p usual。更强同A线公式A·d_tar=H_S U_J·D，H_S=∏(1+q^-1)；真局部除H_S后增广估值等原U_J，Gaussian局部除后unit。适用于任合法四q的target；未证global类可除H_S或原U_J非零。

## 完整旧Pell值与原微分的剩余一步

完整奇导旧权给F137(O)=ε137^32、F219(O)=ε219^192，类数、2因子、原g_d两dyadic标的比值均逐项确定。同原新旧扭点X=x²/d²，μ4轨道乘积给F_mix(P2)=1及真微分−χ_d(2)X′(P2)Σw(1−A)/(1+A)。全Legendre变换L(c)=J(c+(i−c)^((q+1)/2))可逆，按物理频率给高度≤√(sℓ)的unit参考迹。原指定B_d,n配对未证非零；one-prime弱ray上这两个固定单位局部Kummer皆零。

## 真全局Euler除法后的原非消失

真实BF在全圆分塔整除C_S=∏(1+q^-1σ_q^-2)：局部Schwartz中心商与Prasad二分给特征零test-data除法，同一p层消共同volume得各经典点统一塔深分母，再以weight-two wild点密性和规范cocycle的Weierstrass余式整降到weight1及完整R。真face仍余H_q，去面并除四δ给z_A=H_S z̃_A；原p商恰(U_J)，Gaussian参考为unit。除后仅每refinement一原分量无条件usual，两原同时usual须εU_J=0 modm。全塔tame式先消distinguished因子，给真有限→singular k_I(τ)=−b u(1)k_{I−q}(Φ)，保持全m阶；不假下层非零。

## 真实visibility fiber的点评价

原Robert函数g的全E[m]加法Weil-resolvent R_w=Σ e(w,P)^−1g(U+P)由分离旧p′极点证明非零、exact角色。实际B=(J_t×E)/graph(−Q_t)的(π,ρ)=([m]X,[m]U)有限fiber精确承载原z_t；Jacobian theta-resolvent S_w补偿另一角色。原D_1处真读数为G_w([D_1])^((s²−1)/m)=e(w,Q_t(F_s²−1)Ã)，并以自足Weil reciprocity等于原mV函数的f(F_sD_1)/f(D_1)之(s+1)/m幂。函数非零不保证该点评价；固定Pell常数在weak ray仍Kummer零，不能替代S_w。


## After R57.41: a genuine three-prime class, its strict line, and the remaining scale

[R57.41](results/R57-forty-first-supplement-the-three-prime-beilinson-flach-class-and-its-original-cm-span.md) now proves vanishing of the actual divided BF classes through two auxiliary primes, usualness and whole strictness at three, and the full-primary exponent bound from any finite-depth nonzero three-prime class. It also compares a nonzero first-digit BF class with the span of actual original signed Shimura classes on exactly the same support.

The missing input is still existence of such an original nonzero class at infinitely many study primes. The exact rank-three old row matrix and its cofactor kernel determine only the line of a class **if** the actual BF scale is nonzero. Independently selecting a nonzero Mordell–Weil kernel or a primitive local theta vector does not determine that scale. The pointwise four-prime quotient equivalence also assumes the three-prime class is nonzero.

The new Hexagon quadratic-pencil statement leaves an analogous scalar zero when Selmer rank exceeds two, and the AOR BF/diagonal comparison has its explicit rank-one and nonvanishing assumptions. Neither is a substitute for the unresolved original input.


## After R57.42: the signed and quartic unit existence problems are equivalent

[R57.42](results/R57-forty-second-supplement-exchanging-the-original-signed-primes-and-detecting-the-quartic-period.md) proves the reverse existence comparison by moving actual signed classes with their Kummer rows onto a sparse Gaussian packet. The unknown Gaussian relative sign no longer blocks this comparison: all six original balanced signed periods survive on the chosen packet.

What remains is the initial original nonzero input. The exchange theorem assumes one original signed unit at the fixed study prime. It neither creates that initial unit nor proves the weaker finite-depth nonzero input for infinitely many primes. A separate nonvanishing of the Gaussian reference or of the whole theta function still cannot be substituted. Both original targets remain unresolved.


## After R57.43: the Gaussian sign is fixed; the original point remains to be evaluated

[R57.43, Gaussian sign](results/R57-forty-third-supplement-the-positive-gaussian-atkin-lehner-sign.md) removes the relative sign left in R57.27: on its actual sparse packet $g_{12}=g_\varnothing\ne0$. Exactly the four signs with $\prod\nu_i=1$ and $\nu_1\nu_2=1$ have nonzero evaluation at the marked Gaussian class; the two balanced ones are $++--$ and $--++$. This is a marked evaluation, not a statement that every other signed vector vanishes globally.

[R57.43, original operator](results/R57-forty-third-supplement-the-three-fixed-operators-for-the-original-genus-period.md) writes the actual original forty-class genus sum as
$$
 (T_\theta f)(x_k),\qquad
 T_\theta=(1-R_3)\sum_{j=0}^3z_{11}^jR_{11}^j
                       \sum_{b=0}^4z_{19}^bR_{19}^b .
$$
All old genus weights and the fine ring-class phases are retained, and the four moving division lines are unchanged. Its Gaussian average is a unit multiple of the unshifted Gaussian projection, with residue multiplier $(10/11)(343/361)$. That average does not determine the value at $x_k$ of the translated, generally non-Gaussian-invariant tensor. The initial original nonzero input for infinitely many study primes is still missing; neither original target is complete.


## After R57.44: integral moving local vectors

[R57.44](results/R57-forty-fourth-supplement-the-integral-oscillator-and-its-gaussian-local-factor.md) identifies the actual exceptional finite-Weil lattice with $O[C_{p^a}]/N$ and realizes the matrix coefficient $T-1$ with two integral local vectors. In Yang's full central $L/L(1,\epsilon)$ convention, the two unaveraged angular sums and the inert ramified coefficient give $(q/h)(\eta(t)^{\pm1}-1)$, where $h=(q+1)/p^a$. The denominator's Euler factor is already present.

The original global comparison must still retain the old tensor, integral coefficient field, global volumes and all genus-weighted similitude cosets. The norm-one component alone loses the quadratic genus. Neither the local primitive coefficient nor its Gaussian pairing evaluates $(T_\theta f)(x_k)$ from R57.43. The original infinite-prime nonvanishing remains unresolved.


## After R57.45: an integral identity on the actual four period functionals

[R57.45](results/R57-forty-fifth-supplement-four-toric-periods-in-the-integral-signed-hecke-algebra.md) proves $(d_{AB}d_{CD})^2=4(d_{AC}d_{BD})^2$ in the full signed integral Hecke algebra, using the four actual conductor-one torus functionals with their specified old dyadic tests. It specializes to every honest finite-coefficient trace character; it does not assume that such a character lifts to one classical eigenform at that depth.

The integral Gaussian self-twist identifies the $AC$ genus factor with the original trivial $k_{137}$ period with all auxiliary signs reversed. On a common four-prime conjugation ray with two rank-zero Gaussian cross-readings units, the genuine reciprocity laws identify the other factors with the original two-prime $H_{137},H_{219}$ readings. At coefficient precision $p^{2b}$,
$$v_b(\Lambda_{AB})=\min\{b,v_b(H_{137})+v_b(H_{219})\}.$$
The comparison allows either original reading to be zero or a nonunit. It supplies no initial nonzero original reading. The required infinite study-prime statement and the fixed-curve whole-$\Sha$ target remain open.

## After R57.46: the original global one-prime classes remain the entry point

[R57.46](results/R57-forty-sixth-supplement-the-global-genus-class-and-the-original-single-prime-class.md) proves the two global cyclic-module factorizations of the actual three-prime genus classes into the original one-prime Heegner class and the other curve's original two-prime period. The two Gaussian cross-unit hypotheses of R57.45 are removed by genuine global separation on the same ray. The equality
$$v_b(\Lambda_{r,s,t,u})=\min\{b,v_b(H_{137}(r,s))+v_b(H_{219}(t,u))\}$$
therefore holds for all allowed four-prime packets at starting precision $p^{2b}$. This does not supply a nonzero $Y_i^{137}$ or $Y_i^{219}$, nor a scalar nonvanishing statement for the actual Beilinson--Flach class. The infinite study-prime assertion and the fixed-curve whole-$\Sha$ assertion remain unresolved.

## After R57.47: the complete original unitary integration domain is fixed

The [matched torus](results/R57-forty-seventh-supplement-the-original-genus-on-the-equal-similitude-torus.md) retains the original order-two genus sign, the dyadic determinant coset and the exact Haar fiber. The [actual embedding and split operators](results/R57-forty-seventh-supplement-the-split-representatives-and-the-actual-hermitian-embedding.md) retain the forty original representatives, both moving local orientations and the correct unitary splittings. The global seesaw theorem still requires the selected central L-value to be nonzero. It does not supply that hypothesis. A common integral scale for the whole theta family, its comparison with the primitive quaternionic line, and the initial original signed value must still be paid separately; the first two are being independently checked in full drafts.

## After R57.48: full-ring normalization is paid; initial nonvanishing is not

The [common period](results/R57-forty-eighth-supplement-a-common-integral-period-for-the-actual-theta-kernel.md) and [coherent product](results/R57-forty-eighth-supplement-the-coherent-gaussian-normalization-and-the-quartic-product.md) give actual integral marked theta values in one coefficient ring for both study splitting types. The original genus periods and selected quartic value satisfy $(V_I V_I')=(U_I)$ in $A$ and its joint augmentation. This pays the common global scale, primitive Gaussian comparison, old dyadic projection and all-order interpolation. It does not permit an arbitrary point or unweighted trace to replace the original signed forty-class sum.

A nonzero original single-arm augmentation of valuation $v<a$ now gives both usual complete primary groups exponent at most $p^{\lfloor v/2\rfloor}$. No such augmentation has been supplied for infinitely many study primes. The initial value and the fixed-curve whole-$\Sha$ target remain unresolved.

## After R57.49: the negative class is an actual horizontal neighbor

The [study-prime edge formula](results/R57-forty-ninth-supplement-the-original-negative-class-as-a-horizontal-edge-at-the-study-prime.md) applies to a density-$1/160$ set of inert Gaussian, split $k$ study primes whose $k$-ideal class is $[P_3]$. It retains every original angular phase and local test. R57.48 supplies the common integral scale, so its divided augmentation is the actual original signed period, expressed by the twenty base classes and their vertical neighbors. The local edge toric integral is a unit. Neither that unit nor the equality of the two horizontal reads proves that the original signed difference is nonzero. The infinite study-prime input and the whole-$\Sha$ target remain unresolved.

## After R57.50: all-depth square structure still allows the zero tuple

The [unramified square identity](results/R57-fiftieth-supplement-the-unramified-square-of-the-signed-theta-reading-at-full-tame-depth.md) proves that the actual family coefficients may be taken over unramified study integers and that $\epsilon U_{J(I)}=u c_I^2$ with a single unit for all orientations. Complex conjugation is applied to the global algebraic coefficient list before its chosen study embedding. The actual quaternion normalizer and the two Gaussian units fix the proportionality in the full angle ring. A nonzero finite-depth arm has even valuation; the four-arm polynomial holds even with nilpotents. These restrictions permit every original arm to be zero, so the initial original nonvanishing input remains unproved.
