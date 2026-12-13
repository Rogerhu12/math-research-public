# 原曲线的无穷素数问题

## 完成目标与当前状态

进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）。须证明一条固定的有理秩至少二曲线，对无穷多个不同研究素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限族亦可。**主目标未完成。**

主线 $E_{225}$，另有 $E_{37},E_{81289}$ 秩至少二。[旧页](notes/2026-12-10-open-before-original-finite-layer-and-cubic-field.md)、[GAPS](GAPS.md)、[交接](HANDOFF.md)、[索引](results.md)。

## 固定曲线的剩余问题

R2691–2955、2813–37、2955–3443 须控一导。R2841–3284 须扭群指定分量非零。R3117–33 须无穷多处 $B_1=p+12$ 或 $p\le U(p)<p^3$。R3097 须某层 $j_b<p^{2b}$，R3109 须单次命中数无界。R2489 须控阶，R2513–89 须种子。R2678–2710、2721–69，须任意 $4\mid M$ 有 $q\equiv-1\bmod M$ 真张量非零。R2746–2809 须造同域低点，R2814–3074 须界类群，R2641 须界不变量，R2680 须余维二。

R1944、2110、2113 待证。R2132、2306 界塔导长，R2318–52 界一次局部虚单位维数至二。R2273、2301 证真矩非零。R2287–98 界负号不动群至一。

R2313、2319 须原导数和非整。R2335–51 须控外分母。R2346、49、53 界外素与真因数层，R2350–57 须省一次因子。R2549–53 须由半下标单位排旋转解。R2372 须界极小域树。R2304 须界 K3 单剩余，R2325、R2333 须排相容满范数塔。R2337 须界局部可解对的指标缺口。R2344–68 固定本原方向单处扭的相对密度须超过 $p^{-2}$。

## 两个指定对数在同一整壳上的完整收缩

取 $K=\mathbf Q(\sqrt{-3})$，$q,r$ 是不同惯性素数，$\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋于无穷。[两型比较](notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)给充分命题。对无穷多个这样的 $n$，证明在 $C_q\otimes C_r$ 中
$$
    \sum_{N(a)+N(b)=qr}\Phi_{EE}(a,b)[ab]_q\otimes[ab]_r\ne0 .
$$
其中 $a,b\in\mathbf Z[\omega]$，$C_t=\mathbf F_{t^2}^{\times}/\mathbf F_t^\times$。[固定有界整权及十二个提升](notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)给该和恰为 $48W_{EE}$。允许取 $r>q^{27}$。[同一第二对数值下的整组消去](notes/2026-12-11-all-prescribed-second-logarithms-and-disjoint-complete-residue-systems-inside-the-actual-columns.md)把模 $n$ 的混合矩缩到式 (2) 的余列，完整余列仍须一起相加。若改取同阶素数，另可证明[标记 Frobenius 对的原张量](notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)在无穷多个这样的 $n$ 上乘十二后非零。

## 完整素数指标的一条向量与全部方向

令 $N=24300,D=4N,a=7D$。取不同素数 $p,q\equiv-1\bmod120$，二者均 $1\bmod7$，$q\equiv-1\bmod p$。取
$$
 L(X,Y,Z)=X^2+Y^2+YZ+2Z^2,\quad M_*=\langle1\rangle\perp DL,\quad b=(1,0,0,0).
$$
对 $v\in\mathbf F_q^3$ 且 $D L(v)=-1$，取线 $(1,v)$ 的邻格 $M_v$ 和反向线 $P_v^*$。$\mathcal A$ 取[完整转移](notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md)式 (4) 的原线性式，旧标记按第一坐标运输，格的局部条件改用[一向量公式](notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)式 (3)。

**充分待证命题。** 无穷多个不同的 $p$ 各存在一个这样的 $q$ 满足
$$
                    \sum_{D L(v)=-1}\mathcal A_{M_v}(P_v^*)(b)\ne0 .
$$
这是完整权三检验的第 $q$ 项乘已知单位。[单个整壳](notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)式 (4) 给完全相同的加权和。大 $q$ 下每个方向的研究素数向量数都有同一线性主项。不能只挑方向。

另用[共同二次曲面上的矩阵](notes/2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md) $H(P,t)$，$u$ 取指定进度中正比于 $p$ 的素数。行指标是方向，列标记为 $n$ 模 $q$ 取到正负号。[逐方向排碰撞](notes/2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)在整个同范数壳上保留了原对数，矩阵秩 $\gg_{p,u,\varepsilon} q^{1/2-\varepsilon}$。待证无穷多个 $p$ 各有一处 $\sum_P H(P,t)\ne0$。这允许挑列。方向上的常数向量若在左核，高秩本身不能排除原群无限。

## 全部第一层除点上的整系数差分

取 $E=E_{225}$，$K=\mathbf Q(\omega)$，$f=90$，在其周期格上令
$$
 G(Z)=\frac1f\sum_{b\in(\mathcal O_K/f)^\times}
           \bar\epsilon(b)E_1^*(Z+b\Omega/f),\qquad
                    \psi((c))=\epsilon(c)c .
$$
这是 $1/x^3$ 的固定 $648$ 次有理函数。取[第一层判据](notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)中的固定有限坏集 $S$。$A(q)$ 是 $\mathcal O_K[S^{-1}]$ 上完整有限平坦群概形 $E[q]$ 的函数环，含原点。$I(q)$ 是 $(\mathcal O_K/q)^\times$ 按复乘拉回作用的增广理想。

**等价待证命题。** 任意大的 $Y$ 下存在分裂素数 $q>Y$，使 $q-1$ 在 $S$ 外的每个素因子 $l$ 都大于 $Y$ 且 $l\nmid\#E(\mathbf F_q)$，而
$$
                        G|_{E[q]}\notin I(q)^3 A(q).
$$
换成四次或换成一个单侧核仍然等价。正向筛法能保留一个已知有限主部的任意高精度，待证出现新的素因子。另有[固定小映射的导子族](notes/2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md)给充分判据。[原留数泛函](notes/2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)排除了全曲线上的统一有理解，但在每个有限集次数可增长。

另取任意充分大分裂 $q$，在 $q$ 的位置改用[完整 $E[q^n]$](notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)。原两变量 Katz 二次项的共同赋值为 $c$ 时，三次差分障碍阶精确为 $q^{\max(0,n-1-c)}$。在无穷多个不同 $q$ 各出现一次即可。[单侧归一逆差分](notes/2026-12-11-exact-layer-growth-and-the-first-denominator-of-every-normalized-inverse-from-one-etale-series.md)则给同轴上的完整低阶检验，任意深度都保留原点及各低层。

## 一条固定有理热核和单侧射线的低阶检验

[单侧原轨的首阶界](notes/2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md)在正下对数密度处已由 R2461 压到四分之一。[两个幂迹](notes/2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md)检测 $s\le3$，仍欠这一低阶界。[固定有理热核](notes/2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md)在全部惯性临界盘的统一整化分母给同一原曲线的另一检验。

在单侧导子 $q$ 的素数阶射线子域上，保留原两枚 Euler 因子，令 $z$ 为原值向该域的迹。在上述族中可取研究素数上方的满剩余次数位置，令 $\tau$ 为其 Frobenius，在剩余域中取 $\tau a=a+1$。原 $z$ 的共轭剩余秩大于 $5p/8$。待证无穷多个 $p$ 各能使 $\operatorname{Tr}(a^2 z)\ne0$，或在这个迹为零时使 $\operatorname{Tr}(a^3 z)\ne0$。在[许多合导子本原斜率](notes/2026-12-10-primitive-slopes-at-many-one-sided-primes-for-one-study-prime.md)上原值也非零，尚缺低矩。

另一检验用 $H(T)=\sum h_{2k}T^k/k!$ 和 $\mathcal I=(T\,d/dT)^{-1}$。对每个惯性 $p$ 置 $V_p f=f(T^{p^2}/p^{p-1})$。以小素数居左的顺序，对 $\mathcal I^2H(dT)$ 施加全体好惯性素数的 $(1+p^{-3}V_p)(1+p^{-1}V_p)$，得到固定 $F$，$d$ 和有限排除集如上引热核证明。用其中固定整数 $D(k)$，待证 $D(k)[T^k]F$ 的各项分母合起来含无穷多个不同素因子。该条件与原曲线在无穷多个惯性素数上通常主部有限等价。

## 在研究素数分歧的野层同时读取两个局部障碍

[研究素数分歧的野层](notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](notes/2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间。

取原模参数微分 $f$，在有理二挠齐全的各超奇异 $\mathbf F_p$ 曲线 $V$ 上，以 Frobenius 作为 $\sqrt{-p}$。用[完整类标记](notes/2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md)取辅助导子 $r$，可为空或含一个或两个素数 $q\equiv1\bmod p,\ a_q(E)-2\ne0\bmod p$。遍历各源和每个 $q$ 的非特征线 $C_q$，记为 $B$。对每条实际边，商映射拉回 $f$，用互补 de Rham 直线匹配旧盘，得 $D_B\in J=d(k[[t]]/t^{2p})$，取微分后截至 $t^{2p-2}dt$。野生成元为 $\sigma$，记 $z=\sigma-1$，$u_q(B)$ 为带理想类校正的离散对数。

**充分待证命题。** 对无穷多个不同的 $p$，各能使下列至少一项不成立。
$$
 \sum_B D_B\in z^3J,\qquad
 \sum_B u_q(B)D_B\in z^2J,\qquad
 \sum_B u_q(B)u_{q'}(B)D_B\in zJ.
$$
允许 $q=q'$。每项均在整个轨道求和。[全部驯斜率的共同多项式](notes/2026-12-10-one-compatible-quadratic-on-all-tame-directions-in-the-ramified-test-and-two-coordinates-sufficient-after-any-prescribed-tail.md)。若存在一处野局部失败，则至多两个固定素数足以在任意指定其余斜率后使大部分取值失败。待证无穷多处归一二次式或仿射式非零。分别见[斜率极化](notes/2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md)、[第二坐标](notes/2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md)和[六维商的三项等价式](notes/2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)。[非零线计数](notes/2026-12-10-nonzero-lines-over-every-source-and-exact-horizontal-sums-in-the-rational-wild-test.md)和[同时返回](notes/2026-12-10-one-prime-supplies-returning-lines-at-every-label-and-every-nonrational-tangent-direction.md)控制单条边，尚需处理同一标记内相加以及跨标记相加。

## 惯性素数下标的换列行列式

取迹到一级后，[原配对只读一个常数项](notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。
[两个共同导子](notes/2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)能在整图商提取任意顶点的同一原标量倍，仍须使标量在无穷多处非零。分裂射线的[同一整同调类](notes/2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)可在固定 Bianchi 层读原矩，[两个尖点](notes/2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)给真整截面，需证实际同调类在原商有像。

精确定义如下。置 $a=\dim S_{2p+4}(\mathrm{SL}_2(\mathbf Z))$，$b=\dim S_{p+1}(\mathrm{SL}_2(\mathbf Z))$。记 $L_{ij}=[z^{m+1+i+j}]W$，$0\le i,j\le b$。取原 CM 微分基元 $\phi$ 和原标记 $c$，在旧主水平 $e$ 上用上引双变量表 $\mathscr A_{c,\phi,\sigma}$，$\sigma$ 是选定位置的算术 Frobenius。置 $Y_i=[x^{e(a+1+i)}T^p]\mathscr A$。每个 $Y_i$ 自动被 $p$ 整除。用 $Y$ 替换 $L$ 最后一列得 $L[Y]$。未替换时级数的有限极点只给秩 $b$，还要计入来自 $j=0$ 的左上角贡献才有满秩。

**待证命题。** 无穷多个不同的惯性 $p$ 各存在这样的选择，使 $\det L[Y]\not\equiv0\bmod p^2$。这与下节至少一项完整配对非零相同，不能仅证特征零行列式非零。

## 惯性处的超奇异点求和

取 $p$ 充分大且在 $K=\mathbf Q(\sqrt{-3})$ 惯性。使用 [两次 Cartier 的公式](notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)，在固定模曲线上令 $A$ 是 Hasse 不变量，$M_c$ 是两枚二元 theta 级数的乘积之和，保留 R1571 中的全部原整数权 $w_c$。其中一项权一，另一项权 $p+2$，后者的谐多项式为 $(\alpha^{p+1}-\bar\alpha^{p+1})/p$。取被 Cartier 杀掉的全纯微分 $\phi$。

**充分待证命题。** 对无穷多个惯性素数，各有一行和一个这样的微分使
$$
         \sum_{A(x)=0} \frac{M_c(x)\phi(x)^p}{A'(x)^3}\ne0.
$$
这里 $A'$ 按 Kodaira–Spencer 识别取值。全行消失恰读这一行的 $\log_p(u_{p^2a,c}/u_{a,c/p})$ 对所有 $a\ge1$ 同时被 $p^2$ 整除。原主部无限时必须如此。令 $n=(p-1)/2$，$\bar U$ 是 [Legendre 线上的实际迹多项式](notes/2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)除以原素数后约化，次数至多 $3n$。上式精确等于 $16\sum_{k=0}^{3n} b_k [x^k]\bar U$，$b_k$ 由[两条二项式部分和](notes/2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)给出。倒数对称补上递推在 $k=n$ 漏掉的值。这个对称没有用到通常主部的大小，必须另证对原输入的非零。

## 负十一原轨道的整除

令 $F=\mathbf Q(\sqrt{-11})$，$q$ 在 $F$ 分裂、在 $K$ 惯性，在完整次数 $q-1$ 环类域中取一个实际下降邻点的像 $P_q$，令 $A_q$ 为模去扭点后的整迹零格，$z=\sigma-1$。[两次逆差分的分母](notes/2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)分别记为 $d_q,e_q$。

**充分待证命题。** 任意大的 $Y$ 下存在 $q\equiv3\bmod4$，$q-1$ 的每个奇素因子都大于 $Y$，且 $4P_q\notin z^2A_q$。这等价于无穷多个 $\gamma_p\ne0$。在 $FK(\sqrt{181})$ 完全分裂的充分大 $p$ 上，[整标量计算](notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)给出 $v_p(\gamma_p)=v_p(\eta_p)=\ell(\Sha(E/\mathbf Q)[p^\infty])/2$，包括无限群。[六导子同时计数](notes/2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)给任意预定有限组这些素数幂的分母联合分布。[分裂 Cartan 覆盖](notes/2026-12-10-a-geometrically-connected-split-cartan-tower-and-the-exact-density-of-lifts-of-one-rational-cm-point.md)则把同一 $q$ 的检验换成单个有理 CM 点的提升。这些精确比较都允许所有大素数的原主部无限。

## 分裂导子的二阶矩和点范数

固定 $E=E_{225}$。令 $q$ 在 $K=\mathbf Q(\sqrt{-3})$ 分裂，$m=(q-1)/6$。取模单侧素理想的整条带标记射线轨道 $b_l$，先固定循环生成元，记 $V_i(q)=\sum_l\binom li b_l$。[同时整除](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给出所有充分大的 $p^j\parallel m$、$p\nmid\#E(\mathbf F_q)$ 中原通常主部无限者的乘积整除 $V_2,V_3$ 及其共轭，适用于普通和超奇异两型。[适配的正密度导子](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)上二阶矩在模 $p^j$ 的赋值恰为原群总长度截至 $j$。

**待证命题。** 无穷多个不同 $p$ 各有一个上述 $q$ 和一个 $p$ 上方位置使 $V_2(q)$ 或 $V_3(q)$ 不被 $p^j$ 整除。适配导子对每个 $p$ 存在，尚缺足以排除无穷长度的上界。仅在非平凡角色上非零不够。

另取 $F=\mathbf Q(\sqrt{-71})$ 或 $\mathbf Q(\sqrt{-239})$，$p$ 充分大并在 $K,F$ 分裂。令 $T=\Sha(E/\mathbf Q)[p^\infty]$，$\delta$ 为其余秩，$s_i$ 为其模可除商的成对长度从小到大的部分和。在 $F$ 的平方自由环类导子上只用好素数 $q$，要求在 $F$ 分裂，$p^B\mid q-1$ 且 $p\nmid a_q-2$。[真实 Heegner 迹等式](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)适用于全群环。取次数 $p^B$ 的循环子域 $D/F$，$N$ 是全迹，$M_D=E(D)^\wedge_p$。以下各项在一个这样的 $p$ 上均与 $T$ 有限等价。

1. 某深度某条满轨有 $[\ker(N|M_D):\mathbf Z_p[G]P_D]<p^{2B}$。满轨指导子迹 $P_D$ 的有理轨道维数为 $p^B-1$。[最小指数](notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md)的赋值在[每个深度](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)为 $B\delta+2\sum_i\min(B,s_i)$。
2. 某深度的所有满轨域都有 $NE(D)\not\subset p^B E(F)$。[最大通常限制核](notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md)长度为 $B$ 和原总长度一半的较小值。
3. 对某个 $B$，在导子只用 $q\le X$ 的全部相异次数 $p^B$ 循环域中，不要求满轨，满足上述点范数条件的[比例上极限](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)大于 $1/2$。原群无限时每层至多 $(1+p^{-1}+p^{-2})/p^2$。[两导子四斜率](notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md)也有单独的密度间隔。

**待证命题。** 对无穷多个研究素数实现其中任一项。[固定驯域的紧普遍范数](notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md)及[野一阶矩](notes/2026-12-10-the-full-wild-first-moment-of-relative-points-at-linear-depth.md)能在反分圆塔中描述原可除限制核，还需在原点群控制迹。

## 整个相对点格的双导数

在 $F=\mathbf Q(\sqrt{-11})$，原曲线 $E=E_{225}$，取普通且各 $v\mid p$ 约化无 $p$ 挠的充分大素数，含在 $F$ 与 $\mathbf Q(\sqrt{-3})$ 全分裂的充分大素数。写 $T=\Sha(E/\mathbf Q)[p^\infty]$，$d=2+\dim T[p]$，原余秩 $\delta$，$w=\ell(T/T_{\rm div})/2$。若 $d=2$ 则该处已过。取精度 $b$，用[余维三构造](notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md)的分裂域 $D$ 及反分圆层 $F_m$，令 $L_m=DF_m$。任意足够大 $a$ 和 $m\ge a+b$，[一个实际点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 同时表示整个原 Selmer 群，包含有限项和可除项。域随精度变。

**等价待证命题。** 无穷多个上述 $p$，各有一组精度、域、层及 $V\in E(L_m)$，$\operatorname{Tr}_{L_m/L_a}V=0$，使某个分裂坐标 $i$ 满足
$
  \sum_{\mathbf u,h}u_i\lfloor h/p^a\rfloor\,
            \boldsymbol\sigma^{\mathbf u}\gamma^h V\ne0
                 \quad\bmod p^b E(L_m).
$
这里 $\gamma$ 是野层生成元，$\boldsymbol\sigma$ 是驯层各生成元，各指数取最小非负代表。[全点格矩公式](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)给双导数的总像为 $p^w$ 倍有理点平面（$\delta=0$）或零（$\delta>0$）。$b>w$ 时首个有像的驯次数恰为 $\delta+1$。可以取任意实际相对点，不需要给定 Heegner 系统原始。缺的是无穷多个素数的驯一次实际非零。

## 分裂导子与原通常群

仍取 $E=E_{225}, F=\mathbf Q(\sqrt{-11})$，令 $S_a=\operatorname{Sel}_{p^a}(E/\mathbf Q)$，$M$ 为有理点平面，$T=\Sha(E/\mathbf Q)[p^\infty]$。在 $q$ 分裂于 $F$，$p^a\mid q-1$，$a_q-2$ 为单位时，可用次数 $p^a$ 的分裂导子域。其二次提升障碍与负号生成元配对给 $l_q$。用[任意泛函](notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md)取两处在 $M$ 上互为坐标行。双循环域的通常有限层 Selmer 群 $Y$ 有[交集等式](notes/2026-12-10-the-original-usual-primary-at-every-precision-as-an-intersection-of-two-rotated-field-selmer-groups.md)
$
 z_1(Y[z_2])\cap z_2(Y[z_1])\simeq T[p^a].
$
**等价待证命题。** 无穷多处 $p$ 各有某一层 $a$ 使上述交集被 $p^{a-1}$ 杀掉。换不同的一对导子不改变该判据。

[混合有限与奇异比较](notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md)及[两导子极化](notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)给出
$
 \partial_z R_{J,v}=\eta_p\prod_{q\in J}(a_q-2)\cdot
                 \mathcal J\big(\sum v_q l_q|_M\big),\qquad
            v_p\eta_p=v_p\gamma_p.
$
这里 $R_{J,v}$ 是实际迹，$P_{J,v}$ 是其次数 $p^a$ 域内的整迹零点格。**充分待证命题。** 无穷多个 $p$ 各有一组导子与一个深度使 $R_{J,v}\notin z^2P_{J,v}$。[非挠的分裂迹](notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)给无穷多个 $p$、每个 $p$ 幂次多条 $q$ 使深度一的整除阶小于 $(p-1)/2$。这离阶至多一仍有距离。

## 纯深环类域的点与可除群

[R1683](results/R1683-a-perfect-finite-plane-in-the-pure-deep-tower.md)–[R1688](results/R1688-six-pairs-sharing-a-conductor-in-residual-dimension-four.md) 使 $n=\dim T[p]>0$，$n+2<p$ 时可取 $n$ 条惯性导子和深度 $a$，保留预定自由平面，并以斜率指定平面里的每条满阶线。迹零簇的可除 Selmer 对偶自由秩一，有限商为一对满深度因子。$R/z^n$ 的 Kummer 阶精确为 $p^{a-\min(a,c)}$。$c=0$ 时点群实际充满各层。待证的是原群 $T$ 没有无穷项；即使给定任意一条原类的限制消失域，也要区分其在 $T$ 中是否可除。

## 负十一环类域的原群检验

对 $E_{225}$ 写 $T=\Sha[p^\infty]$，$n=\dim T[p]$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$，$n=0$ 已过。[R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 的末端域还需正号可实现局部缺陷至少 $n-1$ 维。R1667–68 给原一次标量赋值 $c+\sum a_i$，任一深度有任一导数非零则 $c$ 有限，仍须排除原无穷长度。

**待证命题。** 无穷多处 [R1677](results/R1677-the-two-reduced-groups-over-a-prescribed-rational-line.md) 的有理点严格线域里，两符号通常群除去可除部分后生成元个数相等。无需导数非零，负号恰有 $n$ 个，正号少原余秩个。R1675 的辅助缺层全是可除群，故生成元应在有限商上计数。

## 实际有限群的全深度检验：R1635–44

**待证命题。** 对无穷多个不同素数 $p$，存在 $j\ge1$，在 [R1640](results/R1640-all-prescribed-depths-of-the-mixed-pencil.md) 所造混合塔的次数 $p^j$ 反射子域 $k$ 上，令 $H=\ker(\operatorname{Tr}:\operatorname{Res}_{k/\mathbf Q}E\to E)$，$C=\Sha(H/\mathbf Q)[p^\infty]$，$\alpha:H\hookrightarrow\operatorname{Res}_{k/\mathbf Q}E$。证明
$
 \operatorname{Pf}\big(\langle\alpha u_i,\alpha u_h\rangle_k\big)_{i,h}
             \ne0\quad\bmod p^j
$
其中 $u_i$ 是 $C$ 任意 $\mathbf Z/p^j$ 基，配对值以 $1/p^j$ 为单位。空矩阵取一。这与完成目标在 $E_{225}$ 上等价。

- [R1635](results/R1635-prescribing-the-first-lifting-form-of-the-actual-cm-quotient.md) 通过有限交换子指定原 Selmer 群的约化行和核上任意交替提升障碍。R1636 可指定去可除商上的限制核，两个次数 $p$ 域的有限层群阶之比恰为一或 $p^2$。R1639 以两行填满有理点，所有混合方向的新商主部都是原 $\Sha[p]$ 的一个副本；相对像满才给原通常有限。
- R1640 对任意给定的有限组 $p$ 及任意有限深度可共用一对导子。原有限部分长度逐层加一。R1643 在 $p^{j+1}$ 层的真实旋转读出原 Smith 指数及两个点方向。R1644 给 $C$ 自由、秩为 $\dim\Sha(E)[p]$。上述 Pfaffian 非零当且仅当原主部有限且阶小于 $p^{2j}$。增大辅助深度时各层新商均为有限，并不能推出该不等式。
- R1637–38 在负十一环类塔通过双素整商和第三导得到原两类及其混合提升配对；[长 Kummer 轨道](notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md) 给真混合迹非挠与阶数界。原剩余 Selmer 维四时，这些真类在共同扩张中消失不等于它们非可除；仍须证原类在有限商上的可见性，或直接付上面的配对非零。
- R1641–42 给第七 Toda 商的全深避极和同一原矩形的外部 Smith 主项；原两行逐项比较商尚未得到同一估计。R1634 的单方向临界原像需与真实算术系数给出的上界相接。

[早期原比较及未闭命题](notes/2026-12-10-earlier-original-comparisons-before-the-elementary-pencil.md) 保留 R1579–95 的详细入口。

## 原有理类与有限群指数：R1620–34

对满足 R1627 局部行非零、辅助解析秩一的 $(\ell,p)$，记 $k$ 为二面体次数 $p$ 子域、$C=\Sha(H'/\mathbf Q)[p^\infty]$，$V=\Sha(E/k)[p^\infty]/\operatorname{res}\Sha(E/\mathbf Q)[p^\infty]$。**待证无穷多个不同 $p$ 有 $[C:V]\le p$**。二者有限，$V\supset\lambda C$。R1625 已用已发表的一般模数界和筛法给出同一 $p$ 的幂次多个联合无交辅助域；残维等式还不足。R1621 的另一充分命题是无穷多个原交替标量 $c_p\ne0$。R1622、26 的实际迹和判别式 $O(\ell^2)$ 窗测剩余单位，尚缺原始性。R1630 在 $|\Delta|\le\ell^{1/3}$ 的实际 Cartan 迹皆非挠。R1633 排除负311、1511两行（负秩至少三，剩余恒零），保留负71、239两行（解析秩一，同一二面体域主部为零）；待证后一对在无穷多 $p$ 有单位。负11单点 R1631 之阶 $b$ 偶且 $0\le b<(p-1)/2$，待证无穷多个 $b=0$。R1634 的等价命题是 $\operatorname{lcm}_{6\mid n\le X}b_n$ 增长快过每个固定幂。R1632 的105条独立方向尚未给原系数。

## 可直接检验的原命题：R1595–1615

1. [R1597](results/R1597-one-fixed-level-form-for-simultaneous-usual-selmer-groups.md) 与 [R1598](results/R1598-the-odd-smith-positions-of-the-original-division-class-groups.md)。令 $r=p-\chi_K(p)$。待证无穷多个 $p$ 各存在一个 $L,r\mid n$ 的正权，原两行的导数比满足 $v_p(u_{225,n}/u_{5625,n})<2(1+v_p n)$。这与原主部有限等价；亦等价于原类群某个 $b$ 层的第三大指数小于 $b$。同时逼近无穷多素数需要随选取改变权，不能从单一固定权的例外集有限直接推出。
2. [R1605–08](notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md) 已去掉两型同余限制。写 $e=p-\chi_K(p)=6m$，固定原对数 $G=H_7Z^7+H_{13}Z^{13}+\cdots$。无穷多个 $p$ 上 $H_{1+e}$ 为单位足以给原通常主部零。它等价于真实点局部指数一、原首权 Hermite 比赋值一。[R1611](results/R1611-unweighted-algebraic-traces-of-the-actual-neighbors.md) 令 $T$ 是六旋转整参数，$\prod_y(t-T(y))=t^e+pD(t)$。分裂处要 $\operatorname{tr}(T^{-p}G_{\le p})$ 模 $p$ 非零，惯性处要 $[t^{p+1}]G'D^2$ 模 $p$ 非零。只需此无标号多项式模 $p^2$。R1610 的七次根参数给同一两检验的固定系数。R1612–13 给真 Hasse 与七支独立；尚缺指定点的 Cartier 非零。[R1615](results/R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md) 给各层有号 CM 和与水平常数项之差的精确格，须对指定原对数行而非任意主部取到所需精度。
3. [R1603](results/R1603-the-entire-original-tangent-from-one-opposite-isogeny.md) 将原普通平凡驯角的全部一导写成一条对侧同源上的对数项和无穷微分修正。无穷多个素数上每次有限截断都超越；须控制同一极限，排除全精度抵消。R1596 的真一导单位角数量未指定平凡角。

## 固定惯性曲线、固定普通曲线和两曲线族

[逐项的定义、分母与未闭命题](notes/2026-12-10-original-fixed-inert-and-ordinary-tests-and-the-two-curve-family.md)保留原整数偶球、同一 CM Frobenius、两曲线十三平移和原解析矩阵。须无穷多惯性 $p$ 的某一层真实二次矩不满足增强整除，无穷多处普通 $p$ 的完整一阶矩非零，或在两条固定曲线中至少一个原端点非零。保留原标记及完整投影。
