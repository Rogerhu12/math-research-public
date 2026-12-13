# 原整壳、完整除点、热核与惯性端点问题

## 两个指定对数在同一整壳上的完整收缩

取 $K=\mathbf Q(\sqrt{-3})$，$q,r$ 是不同惯性素数，$\gcd(q+1,r+1)=24n$，$n$ 平方自由且最小素因子趋于无穷。[两型比较](2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md)给充分命题。对无穷多个这样的 $n$，证明在 $C_q\otimes C_r$ 中
$$
    \sum_{N(a)+N(b)=qr}\Phi_{EE}(a,b)[ab]_q\otimes[ab]_r\ne0 .
$$
其中 $a,b\in\mathbf Z[\omega]$，$C_t=\mathbf F_{t^2}^{\times}/\mathbf F_t^\times$。[固定有界整权及十二个提升](2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)给该和恰为 $48W_{EE}$。允许取 $r>q^{27}$。[同一第二对数值下的整组消去](2026-12-11-all-prescribed-second-logarithms-and-disjoint-complete-residue-systems-inside-the-actual-columns.md)把模 $n$ 的混合矩缩到式 (2) 的余列，完整余列仍须一起相加。若改取同阶素数，另可证明[标记 Frobenius 对的原张量](2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)在无穷多个这样的 $n$ 上乘十二后非零。

## 完整素数指标的一条向量与全部方向

令 $N=24300,D=4N,a=7D$。取不同素数 $p,q\equiv-1\bmod120$，二者均 $1\bmod7$，$q\equiv-1\bmod p$。取
$$
 L(X,Y,Z)=X^2+Y^2+YZ+2Z^2,\quad M_*=\langle1\rangle\perp DL,\quad b=(1,0,0,0).
$$
对 $v\in\mathbf F_q^3$ 且 $D L(v)=-1$，取线 $(1,v)$ 的邻格 $M_v$ 和反向线 $P_v^*$。$\mathcal A$ 取[完整转移](2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md)式 (4) 的原线性式，旧标记按第一坐标运输，格的局部条件改用[一向量公式](2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md)式 (3)。

**充分待证命题。** 无穷多个不同的 $p$ 各存在一个这样的 $q$ 满足
$$
                    \sum_{D L(v)=-1}\mathcal A_{M_v}(P_v^*)(b)\ne0 .
$$
这是完整权三检验的第 $q$ 项乘已知单位。[单个整壳](2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md)式 (4) 给完全相同的加权和。大 $q$ 下每个方向的研究素数向量数都有同一线性主项。不能只挑方向。

另用[共同二次曲面上的矩阵](2026-12-11-a-growing-rank-after-the-full-genus-sum-on-a-common-finite-quadric.md) $H(P,t)$，$u$ 取指定进度中正比于 $p$ 的素数。行指标是方向，列标记为 $n$ 模 $q$ 取到正负号。[逐方向排碰撞](2026-12-11-isolating-one-logarithm-after-the-entire-norm-and-prime-shell-sums-at-a-fixed-direction.md)在整个同范数壳上保留了原对数，矩阵秩 $\gg_{p,u,\varepsilon} q^{1/2-\varepsilon}$。待证无穷多个 $p$ 各有一处 $\sum_P H(P,t)\ne0$。这允许挑列。方向上的常数向量若在左核，高秩本身不能排除原群无限。

## 全部第一层除点上的整系数差分

取 $E=E_{225}$，$K=\mathbf Q(\omega)$，$f=90$，在其周期格上令
$$
 G(Z)=\frac1f\sum_{b\in(\mathcal O_K/f)^\times}
           \bar\epsilon(b)E_1^*(Z+b\Omega/f),\qquad
                    \psi((c))=\epsilon(c)c .
$$
这是 $1/x^3$ 的固定 $648$ 次有理函数。取[第一层判据](2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)中的固定有限坏集 $S$。$A(q)$ 是 $\mathcal O_K[S^{-1}]$ 上完整有限平坦群概形 $E[q]$ 的函数环，含原点。$I(q)$ 是 $(\mathcal O_K/q)^\times$ 按复乘拉回作用的增广理想。

**等价待证命题。** 任意大的 $Y$ 下存在分裂素数 $q>Y$，使 $q-1$ 在 $S$ 外的每个素因子 $l$ 都大于 $Y$ 且 $l\nmid\#E(\mathbf F_q)$，而
$$
                        G|_{E[q]}\notin I(q)^3 A(q).
$$
换成四次或换成一个单侧核仍然等价。正向筛法能保留一个已知有限主部的任意高精度，待证出现新的素因子。另有[固定小映射的导子族](2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md)给充分判据。[原留数泛函](2026-12-11-a-joint-residue-obstruction-for-all-four-maps-and-linear-degree-on-every-division-orbit.md)排除了全曲线上的统一有理解，但在每个有限集次数可增长。

另取任意充分大分裂 $q$，在 $q$ 的位置改用[完整 $E[q^n]$](2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md)。原两变量 Katz 二次项的共同赋值为 $c$ 时，三次差分障碍阶精确为 $q^{\max(0,n-1-c)}$。在无穷多个不同 $q$ 各出现一次即可。[单侧归一逆差分](2026-12-11-exact-layer-growth-and-the-first-denominator-of-every-normalized-inverse-from-one-etale-series.md)则给同轴上的完整低阶检验，任意深度都保留原点及各低层。

## 一条固定有理热核和单侧射线的低阶检验

[单侧原轨的首阶界](2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md)在正下对数密度处已由 R2461 压到四分之一。[两个幂迹](2026-12-10-the-study-prime-frobenius-and-two-trace-tests-in-the-marked-ray-residue-field.md)检测 $s\le3$，仍欠这一低阶界。[固定有理热核](2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md)在全部惯性临界盘的统一整化分母给同一原曲线的另一检验。

在单侧导子 $q$ 的素数阶射线子域上，保留原两枚 Euler 因子，令 $z$ 为原值向该域的迹。在上述族中可取研究素数上方的满剩余次数位置，令 $\tau$ 为其 Frobenius，在剩余域中取 $\tau a=a+1$。原 $z$ 的共轭剩余秩大于 $5p/8$。待证无穷多个 $p$ 各能使 $\operatorname{Tr}(a^2 z)\ne0$，或在这个迹为零时使 $\operatorname{Tr}(a^3 z)\ne0$。在[许多合导子本原斜率](2026-12-10-primitive-slopes-at-many-one-sided-primes-for-one-study-prime.md)上原值也非零，尚缺低矩。

另一检验用 $H(T)=\sum h_{2k}T^k/k!$ 和 $\mathcal I=(T\,d/dT)^{-1}$。对每个惯性 $p$ 置 $V_p f=f(T^{p^2}/p^{p-1})$。以小素数居左的顺序，对 $\mathcal I^2H(dT)$ 施加全体好惯性素数的 $(1+p^{-3}V_p)(1+p^{-1}V_p)$，得到固定 $F$，$d$ 和有限排除集如上引热核证明。用其中固定整数 $D(k)$，待证 $D(k)[T^k]F$ 的各项分母合起来含无穷多个不同素因子。该条件与原曲线在无穷多个惯性素数上通常主部有限等价。

## 在研究素数分歧的野层同时读取两个局部障碍

[研究素数分歧的野层](2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)取 $p\equiv71\bmod120$、$F=\mathbf Q(\sqrt{-p})$。在[真实六维商](2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)中用三组整轨道和检验三次和 $p+2$ 次两枚局部障碍。对每个这样的充分大 $p$，[单个素导子的每个标记里都有真实返回线张成全商](2026-12-10-the-full-six-dimensional-wild-quotient-at-every-single-label-of-one-prime-conductor.md)。待证原定系数的全和在无穷多处不落入相应差分子空间。

取原模参数微分 $f$，在有理二挠齐全的各超奇异 $\mathbf F_p$ 曲线 $V$ 上，以 Frobenius 作为 $\sqrt{-p}$。用[完整类标记](2026-12-10-a-rational-supersingular-fiber-and-the-exact-class-logarithm-of-every-descending-line-in-the-wild-test.md)取辅助导子 $r$，可为空或含一个或两个素数 $q\equiv1\bmod p,\ a_q(E)-2\ne0\bmod p$。遍历各源和每个 $q$ 的非特征线 $C_q$，记为 $B$。对每条实际边，商映射拉回 $f$，用互补 de Rham 直线匹配旧盘，得 $D_B\in J=d(k[[t]]/t^{2p})$，取微分后截至 $t^{2p-2}dt$。野生成元为 $\sigma$，记 $z=\sigma-1$，$u_q(B)$ 为带理想类校正的离散对数。

**充分待证命题。** 对无穷多个不同的 $p$，各能使下列至少一项不成立。
$$
 \sum_B D_B\in z^3J,\qquad
 \sum_B u_q(B)D_B\in z^2J,\qquad
 \sum_B u_q(B)u_{q'}(B)D_B\in zJ.
$$
允许 $q=q'$。每项均在整个轨道求和。[全部驯斜率的共同多项式](2026-12-10-one-compatible-quadratic-on-all-tame-directions-in-the-ramified-test-and-two-coordinates-sufficient-after-any-prescribed-tail.md)。若存在一处野局部失败，则至多两个固定素数足以在任意指定其余斜率后使大部分取值失败。待证无穷多处归一二次式或仿射式非零。分别见[斜率极化](2026-12-10-the-three-horizontal-coefficients-of-the-ramified-heegner-trace-and-every-mixed-tame-slope.md)、[第二坐标](2026-12-10-the-second-wild-local-obstruction-in-degree-p-plus-two-and-its-trace-formula.md)和[六维商的三项等价式](2026-12-10-one-de-rham-line-controls-the-entire-ramified-jet-and-all-three-mixed-divisibilities.md)。[非零线计数](2026-12-10-nonzero-lines-over-every-source-and-exact-horizontal-sums-in-the-rational-wild-test.md)和[同时返回](2026-12-10-one-prime-supplies-returning-lines-at-every-label-and-every-nonrational-tangent-direction.md)控制单条边，尚需处理同一标记内相加以及跨标记相加。

## 惯性素数下标的换列行列式

取迹到一级后，[原配对只读一个常数项](2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以 $z=1/j$ 展开，按 $p=12m+5$ 或 $12m+11$ 取 $W=E_2^2/E_4^{3/4}$ 或 $E_2^2 E_4^{3/4}/E_6$。[固定 Hankel 阵](2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md)从 $[z^{m+1}]W$ 起取 $m+1$ 或 $m+2$ 阶，未替换时为单位。[原替换列](2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)取固定双变量表的第 $p$ 列，待证无穷多个惯性素数上换列后行列式恰被 $p$ 整除一次。自动的一次必须留在判据里。
[两个共同导子](2026-12-10-two-weights-on-one-pair-of-conductors-extract-the-same-multiple-of-every-supersingular-vertex.md)能在整图商提取任意顶点的同一原标量倍，仍须使标量在无穷多处非零。分裂射线的[同一整同调类](2026-12-10-the-two-marked-moments-as-periods-of-integral-classes-at-one-fixed-bianchi-level.md)可在固定 Bianchi 层读原矩，[两个尖点](2026-12-10-two-explicit-cusp-loops-splitting-the-integral-marked-period-at-all-large-study-primes.md)给真整截面，需证实际同调类在原商有像。

精确定义如下。置 $a=\dim S_{2p+4}(\mathrm{SL}_2(\mathbf Z))$，$b=\dim S_{p+1}(\mathrm{SL}_2(\mathbf Z))$。记 $L_{ij}=[z^{m+1+i+j}]W$，$0\le i,j\le b$。取原 CM 微分基元 $\phi$ 和原标记 $c$，在旧主水平 $e$ 上用上引双变量表 $\mathscr A_{c,\phi,\sigma}$，$\sigma$ 是选定位置的算术 Frobenius。置 $Y_i=[x^{e(a+1+i)}T^p]\mathscr A$。每个 $Y_i$ 自动被 $p$ 整除。用 $Y$ 替换 $L$ 最后一列得 $L[Y]$。未替换时级数的有限极点只给秩 $b$，还要计入来自 $j=0$ 的左上角贡献才有满秩。

**待证命题。** 无穷多个不同的惯性 $p$ 各存在这样的选择，使 $\det L[Y]\not\equiv0\bmod p^2$。这与下节至少一项完整配对非零相同，不能仅证特征零行列式非零。

## 惯性处的超奇异点求和

取 $p$ 充分大且在 $K=\mathbf Q(\sqrt{-3})$ 惯性。使用 [两次 Cartier 的公式](2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)，在固定模曲线上令 $A$ 是 Hasse 不变量，$M_c$ 是两枚二元 theta 级数的乘积之和，保留 R1571 中的全部原整数权 $w_c$。其中一项权一，另一项权 $p+2$，后者的谐多项式为 $(\alpha^{p+1}-\bar\alpha^{p+1})/p$。取被 Cartier 杀掉的全纯微分 $\phi$。

**充分待证命题。** 对无穷多个惯性素数，各有一行和一个这样的微分使
$$
         \sum_{A(x)=0} \frac{M_c(x)\phi(x)^p}{A'(x)^3}\ne0.
$$
这里 $A'$ 按 Kodaira–Spencer 识别取值。全行消失恰读这一行的 $\log_p(u_{p^2a,c}/u_{a,c/p})$ 对所有 $a\ge1$ 同时被 $p^2$ 整除。原主部无限时必须如此。令 $n=(p-1)/2$，$\bar U$ 是 [Legendre 线上的实际迹多项式](2026-12-10-one-fixed-harmonic-cauchy-matrix-for-the-cubic-supersingular-trace.md)除以原素数后约化，次数至多 $3n$。上式精确等于 $16\sum_{k=0}^{3n} b_k [x^k]\bar U$，$b_k$ 由[两条二项式部分和](2026-12-10-two-fixed-binomial-prefixes-and-the-complete-supersingular-trace-without-a-moving-harmonic-matrix.md)给出。倒数对称补上递推在 $k=n$ 漏掉的值。这个对称没有用到通常主部的大小，必须另证对原输入的非零。

## 负十一原轨道的整除

令 $F=\mathbf Q(\sqrt{-11})$，$q$ 在 $F$ 分裂、在 $K$ 惯性，在完整次数 $q-1$ 环类域中取一个实际下降邻点的像 $P_q$，令 $A_q$ 为模去扭点后的整迹零格，$z=\sigma-1$。[两次逆差分的分母](2026-12-10-independent-prime-divisors-of-the-same-integral-heegner-orbit-denominator.md)分别记为 $d_q,e_q$。

**充分待证命题。** 任意大的 $Y$ 下存在 $q\equiv3\bmod4$，$q-1$ 的每个奇素因子都大于 $Y$，且 $4P_q\notin z^2A_q$。这等价于无穷多个 $\gamma_p\ne0$。在 $FK(\sqrt{181})$ 完全分裂的充分大 $p$ 上，[整标量计算](2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md)给出 $v_p(\gamma_p)=v_p(\eta_p)=\ell(\Sha(E/\mathbf Q)[p^\infty])/2$，包括无限群。[六导子同时计数](2026-12-10-six-auxiliary-primes-and-the-exact-joint-denominator-table-for-one-actual-heegner-orbit.md)给任意预定有限组这些素数幂的分母联合分布。[分裂 Cartan 覆盖](2026-12-10-a-geometrically-connected-split-cartan-tower-and-the-exact-density-of-lifts-of-one-rational-cm-point.md)则把同一 $q$ 的检验换成单个有理 CM 点的提升。这些精确比较都允许所有大素数的原主部无限。
