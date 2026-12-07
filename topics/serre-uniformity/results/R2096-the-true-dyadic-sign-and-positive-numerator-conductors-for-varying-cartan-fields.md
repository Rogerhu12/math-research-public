# R2096 — 真二进符号与变化 Cartan 域的正分子导子窗

> **原应用校准（R2097）**：[R2097](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) 已证明：实际二分歧且 $e_2=4$ 时，原 $\varepsilon_k\varepsilon_K$ 在二惯性上必非平。因此本文定理 B 及下附源 §4 的匹配入口对全部原曲线为空，其条件谱估量不计作任何新原整性或高度覆盖。**定理 A 的二惰三惯输入、近线性导子界及完整证明继续有效。** 下文保留原证明并明确此后续校准，不把空入口列为剩余支。

## 1. 结论与两个实际局部入口

设 $p>37$ 是同一非 CM $E/\mathbf Q$ 的原异常非分裂正规化子素数，$K$ 是其真实虚二次 Cartan 商，$D=|\operatorname{disc}K|$。原二挠作用的符号域记作 $k$，允许平凡，记其有理二次角色为 $\varepsilon_k$。写 $J=j(E)=a/n$ 既约，$n>0$，并置
$$
 A_+^{(p)}=\prod_{\substack{q\ge5,\ q\ne p\\v_qJ>0,\ 3\nmid v_qJ}}q,\qquad
 P_{\rm odd}=\prod_{\substack{q\mid n\\2\nmid v_qn}}q,\qquad
 F=A_+^{(p)}P_{\rm odd}.
$$
本条不要求 $K=k$，不要求二挠点三次角与另一三次域独立。所有阈值允许因类数而无效。

**定理 A（二惰、原三惯）。** 假设 $2$ 在 $K$ 惰，$k$ 在 $2$ 未歧，且原 $E[p]$ 的射影几何惯性在 $2$ 含三阶元素。对每个 $\epsilon>0$，全部充分大的原 $p$ 都有
$$                         \sqrt D\,F>p^{1-\epsilon}. \tag{A}$$
例如 $v_2J\ge8$ 且 $3\nmid v_2J$ 保证后两个原局部条件；仍须保留 $2$ 在实际 $K$ 惰的条件。若 $n$ 为平方，(A) 只含 $A_+^{(p)}$，不依赖任何偶数赋值极点的数量和大小。此入口本身强制 $p\equiv2\bmod3$ 及 $J$ 非有理立方。

**定理 B（二歧、真实四阶惯性）。** 假设 $2$ 在 $K$ 分歧，原素外 Tate 模上的有限几何惯性阶恰为 $e_2=4$，并且
$$
             (\varepsilon_k\varepsilon_K)|_{I_{\mathbf Q_2}}=1. \tag{B0}
$$
对每个 $\epsilon>0$，充分大 $p$ 满足
$$
 \sqrt D\,F\le p^{1-\epsilon}\ \Longrightarrow\ J\in\mathbf Z,\qquad
 D^{5/4}F>p^{1-\epsilon}. \tag{B1}
$$
若 $J\notin(\mathbf Q^\times)^3$，则还得到
$$                         \sqrt D\,F>p^{1-\epsilon}. \tag{B2}$$
在 $p\equiv1\bmod3$ 时 $A_+^{(p)}=1$。因此平方分母下 (B1) 给 $D>p^{4/5-o(1)}$，并非绝对 $p$ 界。

$P_{\rm odd}>1$ 时，任一该极点已由原 Tate 条件给 $q>p+1$，所以这些近线性必要界的实质新增非整输入在平方分母。原有偶数赋值极点即使不是三的倍数也不计入 $F$；在整性尚未证明以前，不能将全三次活动积代成这里的正分子积。

## 2. 固定证明来源与逐项核对

全文固定自提交 0caf03e20f42f034db61f37fd493fd3ec98aed7e，
blob f8cc3c187066817df2057198c49c76a8fea5390f，
[原 note](../notes/2026-12-07-the-dyadic-sign-and-an-integral-numerator-bound-for-a-varying-cartan-field.md)。
root 已全文核读；global 独审同一复尖的原始角色二阶矩、系数域与变化判别式 Gram 消费，kummer 独审两个局部入口、分歧均匀子线、$e_2=8$ 障碍及旧范围。

### 2.1 实际角色及全部非p导子

令 $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$，$\lambda:G_K\to C$ 是原满射旋转。对固定在 $C[\gcd(6,p+1)]$ 上忠实的限制，改变其延拓 $\kappa$，使用
$$\Theta_\kappa=(\varepsilon_k|_{G_K})(\kappa\lambda).$$
在每个 $q\ge5,q\ne p$ 的实际四阶几何惯性上，$E[2]$ 的真符号和所选 $\kappa$ 的对合值同杀或同为 $-1$，故精确相消。三/六阶惯性只保正三次活动；Tate 极点的旋转平，而二号仅在奇赋值时留下。于是其实际环类导子
$$                             f\asymp F$$
含有全部小处的绝对有界因子。不得把一个偶极点重新加入这个导子，也不得在消费全活动积时预先删掉它。

二惰入口在 Hamilton 四元数上用真实三次剩余角，转移为 $\mathrm{GL}_2(\mathbf F_2)$ 的 sign；二歧入口则在同一个二维除代数型上取真实 ramified torus 的均匀子 $+/-$ 本征线，单位全部平。其同向嵌入的幺元权与类和中的角色权准确相消；反向由非自对偶 $p$ 线正交处理，没有丢失对角质量。

root 直接核读 [Freitas–Kraus, Proposition 6、Table 5 的 C4 行](https://arxiv.org/pdf/1607.01218)：$e_2=4$ 的最小判别式赋值为 $9$ 或 $15$，故 $k$ 在二处分歧；(B0) 才是所需相等惯性核。$e_2=8$ 时原三挠四线上的奇 Frobenius 不能中央化射影 $V_4$，其真惯性交换子被有理二号杀去而被忠实 $\kappa$ 取为 $-1$，所以不能将八阶惯性替换到 (B0)。

### 2.2 同一个原尖的整性与复端

用同一固定 Hurwitz 格与 $S=\sqrt D f$，坏主系列标号的数目为
$p^{o(1)}(1+S^2/p)$。固定 $\kappa$ 时，大阶 $\alpha$ 的完整 Galois 轨都必须好；这对每个保留的 $\kappa$ 同时成立，没有作一个损失 $p$ 的并集估量。真实有限型为二 sign 与 $p$ 的 $\kappa$ 线，两次反演在同一个原极点和完整宽 $2p$ 尖上留下至多十二个不同范数索引，有限域平移跨度给支撑矛盾，故 $S\le p^{1-\epsilon}$ 迫整。

额外二号以有理扭 $g\otimes\varepsilon_k$ 移入中心值测试，所以 Nekovář 条件只需在原旋转域 $H$ 的真实二次子域上核对；不用把无关的 $k$ 当作额外 CM 排除假设。所有 Weil 分量及已占分量的尖除子保留。二处 sign 的原始非零加性系数是单位；它不是二旧标准型。

整后非立方且 $K\ne\mathbf Q(\sqrt{-3})$ 用 R2086：
$DA\ge p^{4-o(1)}$，而 $A\le pA_+^{(p)}$ 与小 $S$ 给 $DA\ll p^{3-2\epsilon}$，矛盾。$K=\mathbf Q(\sqrt{-3})$ 的固定域复端，以及 (B1) 变化域的复端，则另付如下真实同尖估量，不能直接借前一非立方消费：
$$
 \sum_{\operatorname{ord}\alpha=p-1}
 \left|\sum_x\alpha^{-1}(x^2-d_0)
       \kappa([x+\tau])e_p(tx)\right|^2
 =\varphi(p-1)p+O(\tau(p-1)p^{3/2}).
$$
$\kappa$ 固定且 $t\ne0$ 为实际尖的频率。非恒等二次曲线上 $x-y$ 的简单极保证 Artin–Schreier 角非平，任何阶的 tame Kummer 角都不能消它，故误差对原 $\kappa$ 一致。该 $\alpha$ 轨保持 $\zeta_p,\kappa$ 及有理二类型，保持已经取得的 Hecke 系统秩；未改变原尖以挑有利频率。

变化域取 $R=p^{\epsilon/4}\sqrt D$。纯下降 Hecke 列减去两个真实水平标量，有效秩 $\gg R/\log p$；关键付费项
$$
 \frac{S^2R^3}{p^2}
 = (D^{5/4}f)^2p^{3\epsilon/4-2}
 \le p^{-5\epsilon/4}.
$$
联合实 Hecke/deck 整格中变量和约束同步乘域度，同一源的短周期给
$1+\log^+|J|\ll p^2\log^2p/R$，
与已整原高度下界
$p^2/(\sqrt D\log^2(2D))$
冲突。消挠的两个反射 Frobenius 无需控制 $D_k$，也不要求点域在这些素数未歧；只用物理阿贝尔簇的好约化。

### 2.3 去重边界

root 已全文重读 [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md)。该稿使用的是 $k$ 或 $kK$ 的去 $p$ 二次导子 $D_0$，在适用符号行、$D_0\ll p^2/\log^4p$ 下迫整并给高度 $\ll p(1+D_0)$ 的对数修正。这里 $k$ 可带任意多已被 $\Theta_\kappa$ 精确消去的四阶素数，故 $D_0$ 不由 $\sqrt D F$ 控制。旧 $D_0$ 窗口已全排的固定共同域输入不再计算新增。

特别是 (B0)、$p\equiv1\bmod4$、平方分母的交集，R1927 的二号关系迫 $J<1728$，整段早被 R1940 Theorem A(3) 排空。该旧空支不算本条新排除。二分裂、未适配二型以及任意大的 $D,F$ 仍需继续处理。

## 3. 完整证明

### The dyadic sign and an integral numerator bound for a varying Cartan field

Let $p>37$ be an exceptional nonsplit-normalizer prime for a non-CM $E/\mathbf Q$. Write $K$ for its actual imaginary quadratic Cartan field, $D=|\operatorname{disc}K|$, $J=j(E)$, and $k$ for the sign field of the original $E[2]$. The trivial sign is allowed. Write $J=m/n$ in lowest terms with $n>0$. Set
$$
     A_+=\prod_{\substack{q\ge5,\ q\ne p\\ v_qJ>0,\ 3\nmid v_qJ}}q,
 \qquad B_{\rm odd}=\prod_{\substack{q\mid n\\ 2\nmid v_qn}}q .
$$
Suppose $2$ is inert in $K$, unramified in $k$, and the projective geometric inertia of $E[p]$ at $2$ contains an element of order three. There is no equality assumption on $K$ and $k$. For example the latter two local conditions hold if $v_2J\ge8$ and $3\nmid v_2J$.

**Theorem.** For every $\epsilon>0$ and all sufficiently large original $p$,
$$
                  \sqrt D\, A_+ B_{\rm odd}> p^{1-\epsilon}.       \tag{1}
$$
In particular $\sqrt D\, A_+>p^{1-\epsilon}$ when the reduced denominator is a square, with no dependence on its prime divisors or on $k$. Even denominator valuations not divisible by three do not contribute. Section 4 treats a ramified dyadic field and an additional quantitative archimedean estimate with varying $D$. The threshold may depend ineffectively on $\epsilon$ through class numbers. The proof uses a two-sign and $p$-rotation source. It does not use the cubic character of $E[2]$ or a marking of $E[3]$.

#### The sign of the true order-four automorphism

Let $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ and let $\lambda:G_K\to C$ be the surjective original projective rotation. Since $C$ contains a cubic inertia image, $p\equiv2\bmod3$. Fix a character of exact order six on $C[6]$ and let $\kappa$ range over all its extensions to $C$. Let $\varepsilon$ be the quadratic sign of $E[2]$. On the torus of the actual quadratic field $K$ take the character
$$
                \Theta_\kappa=\varepsilon|_{G_K}\,(\kappa\lambda).
$$
It is anticyclotomic and trivial on rational ideles, by transfer in the dihedral projective image and the analogous restriction of a rational quadratic character. The physical finite types are the sign at $2$ and the $\kappa$-line at $p$.

At any $q\ge5$, $q\ne p$, with potentially good reduction, elliptic geometric inertia is cyclic of order $1,2,3,4$ or $6$. An element of order four squares to $-1$. Its action on $E[2]$ is a transposition: a two-adic matrix congruent to the identity modulo $2$ would have square congruent to the identity modulo $4$. On the projective $p$-torsion the same automorphism is an involution. Restrict to inertia at any $w\mid q$ of $K$. If it kills the projective involution it kills the sign as well. Otherwise the involution belongs to $C[2]$, on which every chosen $\kappa$ has value $-1$. Thus the two quadratic characters cancel at every such place. Central quadratic inertia acts trivially on both. Cubic or sextic inertia has trivial $E[2]$ sign and has nontrivial projective order-three image. The latter is still nontrivial after the quadratic restriction and every chosen $\kappa$ detects it. At $q\ge5$ this occurs exactly at the positive valuations of $J$ not divisible by three: for a good integral model after the usual good-reduction extension use $3v_qc_4=v_qJ+v_q\Delta_{\min}$ and $e=12/\gcd(12,v_q\Delta_{\min})$ in the potentially good case. The unit $J$ case gives no cubic part. These are all tame, with conductor exponent one.

At $q\mid n$ the projective $p$ inertia is trivial: unipotent inertia of the Tate model does not occur in the nonsplit normalizer. In particular $K$ is unramified there. Inertia on $E[2]$ has odd sign exactly for an odd Tate valuation $v_qn$. Quadratic twisting does not change $E[2]$. Thus the prime-to-$p$ ring conductor $f$ of $\Theta_\kappa$ satisfies
$$
                         f\asymp A_+ B_{\rm odd} .                  \tag{2}
$$
When passing between a ring-class conductor and an Artin conductor, the exponents here are those of the **ring order** in $K$. At split primes both conjugate components are present; at inert primes the full nonsplit residue torus is used. If $q\ge5$ ramifies in $K$, a tame cubic unit character at such a place cannot occur: rational residue units then surject and the principal units are pro-$q$. The preceding cancellation applies over $K$ itself. The constants in (2) are absolute. At $3$ the cyclic projective inertia over $K$ has exponent dividing six and the additional quadratic sign has bounded order. Principal units of sufficiently high fixed depth in each of the finitely many quadratic or split triadic algebras are sixth powers. At $2$, inertness gives $K_2=\mathbf Q_{2^2}$ and $\varepsilon|_{G_{K_2}}=1$. The original finite geometric inertia in the cyclic Cartan, modulo the elliptic sign, has order three since the only cyclic subgroup containing order three in the supersingular group $A_4$ is itself of order three. There is no wild quadratic local character left. Thus $\Theta_{\kappa,2}$ is a faithful cubic character of $\mathbf F_4^\times$ with rational uniformizer value one. All tests on the units outside $p$ are independent of the selected extension $\kappa$ of the fixed restriction.

For the valuation example in the statement, $J$ is a noncube over $\mathbf Q_2$ whenever $3\nmid v_2J$. The true three-partition field $\mathbf Q_2(\zeta_3,\sqrt[3]J)$ has cubic inertia. The curve has potentially good reduction since $J$ is integral at $2$, so this cubic action on its prime-to-two three-torsion is seen by the same geometric inertia on $E[p]$. For $v_2J=8$, $(J-1728)/64\equiv1\bmod8$, and for $v_2J>8$ that unit is $5\bmod8$. These are the split and unramified quadratic signs at $2$. Conversely cubic geometric inertia at $2$ in the present proof acts faithfully on $E[3]$ modulo scalars; the kernel of the three-partition permutation in $\mathrm{PGL}_2(\mathbf F_3)$ is the Klein four. Hence the inertia acts nontrivially on the three-partition, and in particular $J$ is not a rational cube. A rational cube would split all three partitions over the unramified dyadic quadratic extension.

#### Varying torus, one cusp and two inversions

Use the definite Hamilton quaternion algebra of discriminant $2$, with its Hurwitz order. The varying field $K$ embeds since $2$ is inert. At $2$ take the depth-zero irreducible division-algebra representation induced from the actual faithful cubic character of $K_2^\times(1+\mathfrak P)/(1+\mathfrak P)$, with the chosen central character trivial; choose its $\Theta_{\kappa,2}$ line. The local Jacquet–Langlands transfer has the sign of $\mathrm{GL}_2(\mathbf F_2)$ as its full-level finite type (the unique cuspidal type there). The local calculation with either faithful cubic character is precisely [the dyadic sign calculation, §2](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md). At $3$ and all other split-algebra places except $p$ the automorphic representation is spherical; move the CM lattice to the actual local multiplier order. This operation pays the conductor and changes the testing vector, without imposing any physical three-division marking. At $p$ test $\beta_\kappa=\Theta_{\kappa,p}|_{\mathcal O_{K,p}^{\times}}$ on the principal series $V_\alpha$; the physical character on the original $p$-mark is $\kappa$. The nontrivial finite depth-zero $2$-type excludes a global character of the reduced norm.

Put $S=\sqrt D f$. Suppose $S\le p^{1-\epsilon}$. For fixed $\kappa$ with $\beta_\kappa^2\ne1$, the zero-column bound for this varying torus is
$$
    \#\{\alpha:\alpha^2\ne1,\ w_{\Theta_\kappa}^\alpha=0\}
                  \ll p^{o(1)}(1+S^2/p).                         \tag{3}
$$
Here is the comparison with the [varying common-field Hurwitz proof](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md). The multiplier at $2$ is represented by the fixed finite unit vector; the remaining order conductor is $f/2$. All the pure integral CM axes have norm $D(f/2)^2$ up to the fixed integral normalization. The class mass is $S p^{o(1)}$ using quadratic class numbers and the ring-class formula in the range under consideration. Identical marked axes have stabilizer weight one by the principal-idèle relation; reversed local axes have orthogonal $\beta_\kappa,\beta_\kappa^{-1}$ lines. The inert dyadic unit frames also preserve the residue embedding of $\mathcal O_{K,2}/2=\mathbf F_4$. Distinct-axis coefficients in the Hurwitz integral-axis and $\mathrm{PGL}_2(\mathbf F_p)$ Plancherel bound are multiplied only by the inner product of two dyadic unit vectors, bounded by one independently of $\alpha$. This is [the same signed coefficient proof](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md), now in the very same fixed Hurwitz ternary lattice with varying norm. The condition $S<p^{1-\epsilon}$ excludes accidental parallelism modulo $p$ by the positive norm. These facts give (3) with both parities. The class sum's coefficient weights have cyclotomic orders dividing $6(p+1)$, uniformly also when $D$ varies.

Fix $\zeta_p$, $\zeta_{12(p+1)}$ in characteristic zero. The orbit of an $\alpha$ of order $d\mid p-1$ has size $\gg\varphi(d)$ even after taking the unordered pair. An entire such orbit vanishes when any one of its ring columns vanishes. By (3), every $\alpha$ of order $d>p^{1-\epsilon}$ is therefore good for every retained $\kappa$. The projective $p$-inertia has index at most three in $C$. Thus $\beta_\kappa^2=1$ implies that $\kappa$ has bounded order, also in the presence of the quadratic $\varepsilon_p$. Discard all $\kappa$ of order at most $36$. For each remaining pair use the actual nonzero toric period and Nekovář's Theorem A′ for $g\otimes\varepsilon$ and $\kappa\lambda$ over $K$. Twisting transfers the central value $L(g_K,\Theta_\kappa,1)$ exactly. The dihedral field $H/K$ of $\kappa\lambda$ has, besides $K$, at most the two quadratic subfields from the determinant-square quotient $K(\sqrt{p^*})$. They ramify at $p$ and $K$ is inert there. The large principal-series inertia ratio $\alpha^2$ excludes induction from each of these quadratic fields. This argument does not impose a CM exclusion on an unrelated quadratic field in $Hk$. On $Hk$ twisting identifies the physical sign and $\kappa$ joint character with that of $A_g^\varepsilon(H)$, also when $k\subset H$.

The true source over $K$ retains the sign of the three nonzero $E[2]$ vectors and the directed projective $p$-Cartan, and its arithmetic quotient couples these as $(s,c)\mapsto\mathrm{sgn}(s)\kappa(c)$. Use all Weil components and the corresponding occupied-component cusp divisor, as in the [even rotation descent](../notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md). Equivalently take the independent two marked quotients first, then the joint projection in $Hk$ as above. At a pole $q$ under $S<p$, (2) and the original Tate criterion force $q>p+1$ and $2p\mid v_q n$. The physical width is $2p$: the $p$-unipotent is outside the Cartan and the $2$-unipotent has sign $-1$. The sign line at $2$ has nonzero unit primitive coefficient: translation by the nonidentity unipotent is a transposition acting by $-1$, so its nonzero line lies entirely in the primitive additive weight. The full-level normalized newform with argument $z/(2p)$ has first coefficient one and generates this sign line at two; the coefficient at $p$ has the same fixed split Gauss normalization as in the principal-series comparison.

Consequently every good pair gives at **one** original $q$ and one full marking the equation
$$
     \sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d_0)
            \kappa([x+\tau])\zeta_p^{t x}=0,\qquad \tau^2=d_0,\
                    (d_0/p)=-1,\quad t\ne0 .
$$
The Abel–Jacobi class projects to the designated finite relative Mordell–Weil slot. Manin–Drinfeld handles the cusp constant. The denominator of every finite projector is a $q$-unit, and the positive depth makes the normalized linear term dominate the later terms after the small Fourier projection; this is an equality in the residue field, with the Abel–Jacobi constant removed as in that calculation. The Galois quotient map on the actual point and the geometric deck power have the same action; only their joint character is projected. The proof is the [simultaneous Cartan-character calculation, §§2–4](../notes/2026-12-07-simultaneous-cartan-characters-at-an-original-eisenstein-pole.md), with $K$ for $M$, the actual sign as the sole low mark, and (3) for its column bound. For clarity, inversion in the single coset of $\widehat{C/C[6]}$ leaves a function on each six-point orbit; a translate by $u\in C^{\mathrm{lcm}(1,\ldots,36)}\setminus C[6]$ removes all omitted low orders. At one $y$, the twelve classes $ry$ in the resulting two orbits have distinct norm indices $x(ry)^2-d_0$: exclude infinity and the finitely many $y$ for which $rr'y^2=1$ for some distinct $r,r'$. Their weights are nonzero in $\overline{\mathbf F}_q$. The resulting twelve-supported function on $\mathbf F_p^\times$ has at least $(p-1)/12$ Mellin coefficients by the dimension of its translate span, contradicting their support on the $p^{1-\epsilon+o(1)}$ low-order labels. This proves integrality under $S\le p^{1-\epsilon}$.

#### The integral consumer and the role of even poles

For $K\ne\mathbf Q(\sqrt{-3})$ the original $J$ is noncubic as proved above. On an integer $J$ the full active product $A=\prod_{q\ge5,\ 3\nmid v_qJ}q$ satisfies $A\le pA_+$. The [fixed Eisenstein ideal-sum bound for the other Cartan fields](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) implies $p^{4-o(1)}\ll DA$. But $S\le p^{1-\epsilon}$ gives $D A\ll p(\sqrt D A_+)^2\ll p^{3-2\epsilon}$, a contradiction. This step uses that the denominator is already gone. Before proving integrality the full active product can include arbitrarily large primes in $n$ with **even** valuation not divisible by three, all absent from (2).

For $K=\mathbf Q(\sqrt{-3})$ one may instead use the signed principal-series complex bound on this same source. Fix $\kappa$ primitive in the chosen restriction. For $R=p^{\epsilon/4}$, inert primes $r\in(R/2,R)$ not dividing $6pf$ give descending ring-class columns. The R2070 §8 bound for each pair of these columns is
$$
  \mathbb E_{\operatorname{ord}\alpha=p-1}
        |G_{rs}^\alpha-c_r{\bf1}_{r=s}|^2
         \ll p^{o(1)}(p^{-1}+f^2R^2/p^2).
$$
Here $D=3$ is fixed and the additional Hurwitz dyadic inner product has modulus at most one. Thus one $\alpha$ has $\gg R/\log p$ genuine distinct systems with the chosen toric character. Its whole orbit of primitive $\alpha$ can be taken keeping $\kappa$ fixed: the two cyclotomic fields of orders $p-1$ and $p+1$ intersect in $\mathbf Q$, and the dyadic cubic type is defined over $\mathbf Q(\zeta_3)\subset\mathbf Q(\zeta_{p+1})$. Write $F(x)=\kappa([x+\tau])e_p(tx)$ for the genuine fixed complex marking and nonzero $t$; a common unit phase is immaterial. In the exact-order second moment over $\alpha$, the identity conic $x^2-d_0=y^2-d_0$ contributes $p+O(\sqrt p)$. The $x=y$ component gives $p$ and the other component carries a nonconstant additive character of a linear function. On the conic $x^2-d_0=z(y^2-d_0)$ for $z\ne1$, the additive factor $x-y$ has a simple pole at geometric infinity, so its Artin–Schreier character remains geometrically nontrivial after the tame Kummer factor from $\kappa$. Each conic has only boundedly many missing points, zeros or poles of the two torus parameters. The Weil bound gives $O(\sqrt p)$ independently of the order of $\kappa$. Orthogonality and Möbius inversion therefore give
$
 \sum_{\operatorname{ord}\alpha=p-1}
 \left|\sum_x\alpha^{-1}(x^2-d_0)F(x)\right|^2
 =\varphi(p-1)p+O(\tau(p-1)p^{3/2}).
$
Thus at the specified cusp one embedding has coefficient of absolute value $\gg\sqrt p$ before the usual polynomial finite-type normalization. The rank statement persists under conjugation of the actual pair. The split-torus spherical vector in the physical principal series has primitive Gauss normalization, which is nonzero and of polynomial size there. The sign at $2$ leaves its primitive coefficient, rather than requiring any oldform subtraction. The center and the joint symmetric deck elements act on the full marked source, with $O(p)$ systems in each specified finite type. Use the integral trace separation of R2076 §5 with the coefficient fields of $\alpha$ and $\kappa$. All $F$-embeddings multiply variables and constraints equally; one weights only the simultaneously compatible pair. If the sign field $k$ varies, define the arithmetic divisor using its occupied component and its joint sign; the conductor of $g\otimes\varepsilon$ is not used in the count of systems of the physical $g$. The point field for this sign and $\kappa$ product is cyclic over $K$ and dihedral over $\mathbf Q$; one may also keep $Hk$. The two Eichler–Shimura operators at distinct primes $\ell\equiv-1\bmod 6p$ of polynomial size kill all cusp-difference torsion, since $\ell$ is inert in this fixed $K$ and Frobenius squares to one in $H$, $k$, and $\mathbf Q(\zeta_{2p})$. Good reduction suffices even in case of ramification in a point field. No factor depending on $|\operatorname{disc}k|$ enters. The source degree is polynomial in $p$. The preceding column rank gives $\log^+|J|\ll_\epsilon p^{2-\epsilon/4}(\log p)^2$ by the primitive complex integral and the lower period bound on this same source. Since $J$ has been proved integral, the fixed-$K$ mixed-period lower bound $1+h(J)\gg p^2$ contradicts it.

Finally if $B_{\rm odd}>1$ then one of its prime factors is $>p+1$ by the Tate criterion. The substantive nonintegral assertion of (1) is precisely the case of square reduced denominator, including the case of non-cubic valuations at arbitrarily many of those even poles. The change from the bare two-division comparison is the one-dimensional sign at $2$ and the cancellation of the actual order-four sign in (2); the cubic $H_2/k$ is never used as a testing field.


#### 4. Ramified dyadic fields and a uniform complex bound

The same sign representation supplies a second local test. Suppose $2$ ramifies in $K$, and assume
$$
 e_2=4,\qquad (\varepsilon\,\varepsilon_K)|_{I_{\mathbf Q_2}}=1,       \tag{3a}
$$
where $e_2$ is the order of finite geometric inertia on a prime-to-two Tate module. Then for every $\epsilon>0$ and all sufficiently large $p$ the following implications hold, with $U=A_+ B_{\rm odd}$:
$$
 \begin{split}
  \sqrt D\,U\le p^{1-\epsilon}&\ \Longrightarrow\ J\in\mathbf Z,\\
  D^{5/4} U&>p^{1-\epsilon},\\
  J\notin(\mathbf Q^\times)^3&\ \Longrightarrow\
                         \sqrt D\, U>p^{1-\epsilon}.               \tag{4}
 \end{split}
$$
In particular at $p\equiv1\bmod3$ one has $A_+=1$: projective cubic inertia away from $p$ lies in the rotations even before restricting to $K$, and $3\nmid p+1$. For square denominator the second estimate thus gives $D>p^{4/5-o(1)}$, under (3a). The conclusions compare inputs with the same $K$ and allow $k$ and its conductor to vary.

Here are the changes in the proof. Write $N=p+1$ and fix a faithful character on $C[m_0]$, $m_0=\gcd(6,N)$. On $I_{K_2}$ both original terms are trivial by (3a), since the projective original inertia is an order-two group mapping onto the Cartan quotient. Thus $\Theta_{\kappa,2}$ is one of the two unramified characters of $K_2^\times/\mathbf Q_2^\times$. The definite algebra still contains $K$. Its local division representation is taken from the **unramified** quadratic field $U_2/\mathbf Q_2$ carrying the faithful cubic residue character. Units of the **ramified testing field** $K_2$ have trivial image in $\mathbf F_4^\times$; their smaller residue field is $\mathbf F_2$. A uniformizer of $K_2$ has odd division valuation and interchanges the two residue-character lines of the division representation. Its square is in $\mathbf Q_2^\times\mathcal O_{K,2}^\times$ and hence acts trivially. Both uniformizer signs occur on a one-dimensional line. Choose the one specified by the original $\Theta_\kappa$. The physical transfer is still the rational sign of $\mathrm{GL}_2(\mathbf F_2)$. The two-dimensional division type has a rational model (the standard representation of the order-six finite quotient); its ramified-torus uniformizer eigenlines are rational. The model and its normalized scalar products introduce no additional cyclotomic field in the exact-order argument.

In fact (3a) describes the ramified-dyadic cases in which this unramified local test is possible with faithful $\kappa$ on $C[2]$. Finite projective inertia is a subgroup of the projective supersingular automorphism group $A_4$, and has a nontrivial order-two quotient. It lies inside the dihedral original image. Hence it has order two or is a Klein four group. In the latter case a Frobenius at $2$ acts as an odd permutation on the four projective $3$-torsion lines by its determinant. In this action projective inertia is the same Klein four group: its binary preimage has order eight and reduction at $3$ is faithful projectively. The centralizer of the normal Klein four in $S_4$ is that Klein four. There is therefore an inertia element with a nontrivial Frobenius commutator. On both the $3$- and $p$-torsion the action is read on the same finite geometric inertia group of the good special fiber. Its projective kernel on that group is precisely the elliptic signs in both realizations; for the binary Klein four, elements of order four are nonscalar in either realization. Thus the commutator is projectively nontrivial at $p$, lies in $I_{K_2}$, and is the unique involution of $C$. The rational character $\varepsilon$ kills the commutator, while every chosen $\kappa$ takes value $-1$. The test is ramified in this case. In the order-two case the inertia has linear order four since the outside element has determinant one and trace zero. The cyclic-order-four lines of Freitas–Kraus Proposition 6, Table 5, give $v_2\Delta_{\min}=9$ or $15$, so $k$ is ramified. Triviality of $\varepsilon$ on $I_{K_2}$ is now equivalent to $\varepsilon$ and $\varepsilon_K$ defining the same index-two kernel on $I_{\mathbf Q_2}$. This is (3a). [Freitas–Kraus, Proposition 6 and Table 5](https://arxiv.org/pdf/1607.01218).

In (2) the contribution at two now has ring conductor one. All other conductor and pole computations continue to apply. The finite character on the $p$-test is non-self-dual for the retained $\kappa$. A reversal of an oriented CM axis therefore pairs orthogonal $p$-lines. Identical oriented markings contribute with the same phase: any torus-idele stabilizer at two acts on the chosen dyadic vector by the specified local $\Theta_{\kappa,2}$, exactly cancelled by its class weight. In particular an ideal of odd dyadic valuation cannot be counted twice with opposite signs by forgetting the choice of uniformizer eigenline. Equivalently one can keep the oriented optimal embedding and the vector until after the class sum. The restrictions to the other local unit groups are as before and global units satisfy the principal-idèle relation. The diagonal norm has its original positive constant, and bounded dyadic matrix coefficients multiply the off-diagonal weights independently of $\alpha$. The number of framings over one oriented embedding is bounded absolutely. The normalized column estimate (3) in the fixed Hurwitz lattice follows with the same $S=\sqrt D f$. One now inverts on a coset of $\widehat{C/C[m_0]}$; the final two-orbit function has exactly $2m_0\le12$ distinct indices and the same support contradiction. This gives the first line of (4). The last line follows from the noncube conductor bound and integrality as above; a field ramified at two is distinct from $\mathbf Q(\sqrt{-3})$.

For the middle line of (4) take $D^{5/4} f\le p^{1-\epsilon}$, $S=\sqrt D f$, and $R=p^{\epsilon/4}\sqrt D$. Constants at the bounded primes are absorbed by reducing $\epsilon$ slightly. Use primes $R/2<r<R$ away from $2pDf$, subtracting the two horizontal terms $(\Theta_\kappa(\mathfrak r)+\Theta_\kappa(\bar{\mathfrak r}))w$ from $T_rw$ at split primes. The remaining vector is proportional to the descending class sum. At inert primes all terms already descend. Thus $\gg R/\log p$ columns belong to the span of one toric vector. In the squared Gram estimate for each fixed pair $r,s$ the norms of the pure CM axes are $Df^2r^2$ and $Df^2s^2$ up to a fixed factor; the estimates for $\mathrm{PGL}_2(\mathbf F_p)$ in the integral Hurwitz lattice give
$$
 \mathbb E_{\operatorname{ord}\alpha=p-1}
 |G^\alpha_{rs}-c_r{\bf1}_{r=s}|^2
 \ll p^{o(1)}(p^{-1}+S^2R^2/p^2),\qquad c_r\asymp1.
$$
The persistence of the diagonal and the dyadic matrix coefficient in this estimate were verified above. In particular true reversals need no assumption about the residue embeddings at two. Since $R/p=o(1)$, $4S^2R^2<p^2$ and $S^2R^3/p^2\le p^{-5\epsilon/4}$, summing the squared errors produces a single primitive $\alpha$ with $\gg R/\log p$ independent Hecke translates. The conic second moment proved above gives the required first physical coefficient at the fixed complex cusp. Twisting by the varying $\varepsilon$ affects the central-value test only. It does not increase the physical source degree or the number of systems per fixed type. Use the same joint Hecke/deck lattice; two distinct auxiliary primes in the reduced classes $-1,\,2pD-1\bmod4pD$ are polynomially bounded by Linnik, inert in $K$, and act as $-1$ on the $2p$-level roots of unity. Their square-Frobenius operators kill torsion also over $Hk$, by the reflection argument. One obtains
$$
 1+\log^+|J|\ll_\epsilon p^2(\log p)^2/R .
$$
The first line of (4) has supplied integrality. The original period bound $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$ contradicts this upper bound. The varying-parameter comparison, including the integral Hecke/deck separation and the bound for the source periods, is given in [the directed numerator proof, complex-place section](../notes/2026-12-07-the-directed-numerator-product-in-the-varying-two-division-rotation-comparison.md). Both real character fields of orders $p-1$ and $p+1$ remain disjoint since their full cyclotomic fields have intersection $\mathbf Q$; this applies to both parities of $p\bmod3$.

For comparison, R1947 uses two rational quadratic characters. Under (3a), when $k$ is imaginary its applicable row uses the even conductor of $\varepsilon$, while for real $k$ it uses the odd conductor of $\varepsilon\varepsilon_K$. It proves integrality for that character's prime-to-$p$ conductor $D_0\ll p^2/\log^4p$ and a height bound $\ll p(1+D_0)\log^3p$ there. In (4) $k$ can supply arbitrarily many order-four primes absent from the ring conductor. The range where the old $D_0$ estimate already excludes the point, in particular the fixed common-field cases to which it applies, gives no separate exclusion here. Moreover, if $p\equiv1\bmod4$ and $n$ is square, R1927 gives $\varepsilon\varepsilon_K=\chi_{-\operatorname{sgn}(J-1728)}$. Condition (3a) then requires $J<1728$. This entire ramified-dyadic branch is already empty by R1940 Theorem A(3), since a square odd denominator is $1\bmod4$. No new instance of (4) is asserted on that empty range.
