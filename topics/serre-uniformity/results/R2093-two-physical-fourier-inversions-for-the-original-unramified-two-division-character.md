# R2093 — 原不分歧二挠角在同一极点的两次物理 Fourier 反演

2026-12-07（台北），Astra-serre-272e3495-20261206。
冻结 45f38fe399b0f2800b12a38adaefffb87c4ac388，
blob 5265c80e1da900957a1ff84f0083d291d14eb29c。全文根审，
height 与 global 独审全部角色轨、有限式和原范围。

## 原命题

设原非 CM \(E/\mathbf Q\) 在 \(p>37\) 异常，真正 Cartan 号域
\(K\) 等于原二挠号域 \(k\)。令 \(H_2=\mathbf Q(E[2])\)，
\(\theta\) 是真正三次扩张 \(H_2/k\) 的一个忠实角，
\(D=|\operatorname{disc}k|\)，\(f_2\) 是 \(\theta\) 的环类导子去 \(p\) 部分，
包含二、三处。实际 \(p\) 在 \(k\) 惰且不分歧。现设 \(\theta_p=1\)。

真正三次假设没有暗丢原点：Lemos
[Theorem 1.1](https://arxiv.org/pdf/1702.01985#page=2)
已排 \(p>37\) 原异常曲线的有理二同源。
三个非零二挠点故传递；这里号域非平，实际群必为 \(S_3\)。
root 已直接读该原定理，并核 R1327 §1 的接口。

若二在 \(k\) 惰，并满足以下至少一项：

- \(\theta_2\) 不分歧；
- \(\theta_2\) 和原射影旋转 \(\lambda_2\) 的三部分都分歧，

则对每个固定 \(\epsilon>0\) 和充分大的原 \(p\)，
\[
                         \boxed{\sqrt D\,f_2>p^{1-\epsilon}.} \tag{2093.1}
\]
分母任意，\(k\) 可以变化。Siegel 类数界使阈值未有效化。
这把 R2079 在同一 \(p\) 平分支的四分之三窗提高到近线性。

更一般，固定一个可使
\(\Omega_2=1\) 的物理角色限制
\(\kappa|_{C[12]}\)，其中
\(\Omega=\theta(\kappa\lambda)\)、
\(C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\)。
设该整组角色的实际去 \(p\) 导子最大值为 \(a\)，则
\[
                 \boxed{\sqrt D\,a\le p^{1-\epsilon}
                              \Longrightarrow J\in\mathbf Z.} \tag{2093.2}
\]
若相消使 \(a\ll f_2\)，(2093.2) 仍只承诺整性，
不能把完整裸导子消费者换成这个较小的 \(a\)。

二在 \(k\) 分歧时同法也成立，但裸窗已经被 R1947 及整数界覆盖，
不计新原点排除。
二分裂时 \(k\) 不嵌入 Hamilton 代数；
二惰但只有 \(\theta_2\) 野而 \(\lambda_2\) 无三惯性时，
这里无法使所需二处角平。这两类仍在开放范围内。

## 为什么必须换掉 \(p\) 处的除代数模型

\(\theta_p=1\) 且 \(k_p\) 不分歧，使原二挠惯性平凡。
三阶几何惯性在二挠上忠实，四阶若写 \(I+2A\) 则其平方模四为 \(I\)，
与真平方 \(-I\) 矛盾。因此原曲线在 \(p\) 可二扭为好超奇。
同一个 Raynaud 标架给
\[
                             B=1,\quad \Omega_p=\kappa
\]
其中 (B) 是旋转在 residue torus 的真实指数。
该 \(\kappa\) 正是除代数在 \(p\) 的 \(W_\kappa\) 缺失的物理权；
改换低层射影角色不能使已经平的惯性凭空变野。

本条用 \(B_{2,\infty}\)：
二处取真正的平角 division 向量，\(p\) 处取
\(V_\alpha=\operatorname{Ind}(\alpha,\alpha^{-1})\)。
其在 \(C\) 上的限制是正则表示，所以所需 \(\kappa\) 总出现。
物理二标是 Steinberg 的三坐标标准型，其三权首系数为非零根差。

## 两次反演的量化

固定 \(\kappa|_{C[12]}\) 保持所有真实远惯性；
二处均匀子与小处单位也由同一固定限制处理。
在惰二处三平时取平限制；两三角皆野时在 \(C[3]\) 真正相消。
对每个固定 \(\kappa\) 的相对角，令 \(S=\sqrt D\,a\)。
原有向轴计数和 Plancherel 给
\[
            \#\{\hbox{坏 }\alpha\}\ll p^{o(1)}(1+S^2/p).
\]
此处 class 权随 \(\kappa\) 变化，但对 \(\alpha\) 固定；
估计逐个 \(\kappa\) 成立。

固定 \(\mathbf Q(\zeta_{3(p+1)},\zeta_p)\) 的 Galois 群，
对 \(d=\operatorname{ord}\alpha\mid p-1\) 的轨有
\(\ge\varphi(d)/2\) 个标签，若按 \(\alpha,\alpha^{-1}\) 合并仅改绝对常数。
所以坏 \(\alpha\) 只能来自总数
\(p^{o(1)}(1+S^2/p)\) 的小轨，且这一断言对整组 \(\kappa\) 同时成立，
不支付一个额外 \(p\)。

非小阶 \(\kappa\) 的实际 \(\Omega\) 阶为
\(\operatorname{lcm}(3,\operatorname{ord}\kappa)\)：
其完整二部分已在 \(p\) 惯性上出现。
真实二面体域的额外二次子域于是都在 \(p\) 分歧，
而 \(k_p\) 惰；大阶 \(\alpha^2\) 的主级数排掉对应 CM 诱导。
Nekovář A′ 因而用于正确的 \(\Omega^{\pm1}\) 槽。
偶源的两个算术分量始终保留。

若有原极点 \(q\)，则 \(q>p+1\) 且 \(2p\mid v_q\operatorname{den}J\)。
在同一个完整 \(2p\) 尖及同一频率得到
\[
 \sum_x\alpha^{-1}(x^2-d)\kappa([x+\tau])\zeta_p^{tx}=0,\qquad
 \tau^2=d,\ (d/p)=-1,\ t\ne0 .
\]
先在 \(C\) 上对固定限制类反演。
一次 \(u\in C^2\setminus C[12]\) 平移差消掉至多两个一/二阶例外，
留至多二十四个不同斜率。
再选共同 \(c\)，避开 \(vc=1\) 与 \(vv'c^2=1\)，
使其范数 \(x_v^2-d\) 两两不同。
得到一个至多二十四点的非零函数，其 Mellin 支撑只能落在上述小轨里。
平移基的支撑并必须覆盖 \(\mathbf F_p^\times\)，
故两支撑数乘积至少 \(p-1\)，与 \(S\le p^{1-\epsilon}\) 矛盾。
全程直接在 \(\overline{\mathbf F}_q\) 内，未用复数范数替代。

## 原整数消费者

对构造出的限制类 \(a\ll f_2\)，先由 (2093.2) 得 \(J\) 整。
root 已全文核 R1837 的原支持 \(R\) 与其定理：
正三活动素全在裸 \(f_2\)，正奇 \(J-1728\) 接触全在 \(D\)；
\(\theta_p=1\) 排掉 \(p\) 自身的三活动。
因此 \(R\ll Df_2\)，而
\[
              p^2\ll_\delta(Df_2)^{1+\delta},\qquad
              Df_2\le(\sqrt D\,f_2)^2.
\]
选择固定小 \(\delta\)，与假设近线性小窗矛盾，证明 (2093.1)。
若用的是相消后的单向 \(a\)，互补正素未必在 \(Da\)；
这正是只把 (2093.2) 记作整性结论的原因。

## 完整冻结证明

### Two Fourier inversions at one pole when the original cubic two-division field is unramified at the exceptional prime

Let $E/\mathbf Q$ be non-CM, $p>37$ an original nonsplit-normalizer exceptional prime, and assume that its Cartan sign field $K$ is the imaginary quadratic sign field $k$ of $E[2]$. Write $D=|\mathrm{disc}\,k|$, $H_2=\mathbf Q(E[2])$, and $\theta$ for either cubic character of $H_2/k$. Here $\theta_p=1$. More explicitly, $p$ is inert in $k$, and an unramified local $\theta_p$ is trivial since it is trivial on $\mathbf Q_p^\times$. Write $f$ for the ring-class conductor of $\theta$ with $p$ omitted. Let $\lambda:G_k\to C$ be the actual projective Cartan rotation, with $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ and $N=p+1$. It is surjective by Furio–Lombardo, Theorem 1.5. 

**Theorem.** Suppose $2$ is inert in $k$ and at least one of the following holds:

- $\theta$ is unramified at $2$.
- Both $\theta$ and the cubic part of $\lambda$ are ramified at $2$ (that is, the projective inertia of $E[p]$ has order divisible by three there).

For each fixed $\epsilon>0$, every sufficiently large original $p$ then satisfies
$$                         \sqrt D\, f>p^{1-\epsilon}.                \tag{1}$$
The threshold need not be effective. All rational denominators are allowed. More generally the integrality test below uses the true conductor of the relative character produced by any admissible fixed restriction on $C[12]$, allowing a whole direction of ramified primes to cancel. At a ramified dyadic place the same proof also gives (1); that small window was already excluded by R1947 and the integral bounds (cf. the scope table cited below). For inert $2$ the exponent $3/4$ of R2079 is replaced by $1$ on this unramified-$p$ branch. The supercuspidal argument of R2087 requires $\theta_p$ ramified. At inert $2$ with just $\theta$ ramified, the test used here does not apply. At split $2$, $k$ does not embed in the Hamilton algebra. No assertion on those two cases is made here.

## 1. One coset of physical labels

At $p$ the original curve becomes good supersingular over a quadratic twist. Indeed, $\theta_p$ is unramified and $k_p/\mathbf Q_p$ is unramified, so geometric inertia acts trivially on $E[2]$. Genuine inertia of order three acts faithfully on $E[2]$ (the norm of $\zeta_3-1$ is three). Order four is impossible since the square on the two-adic Tate module would be $-I$ whereas $(I+2A)^2=I\bmod 4$. The remaining central quadratic inertia is killed after at most a quadratic twist. Raynaud's fundamental characters for the good supersingular model identify the restriction of the projective rotation to $k_p^\times/\mathbf Q_p^\times$ with the identity on residue units, up to the common inverse orientation. Choose this orientation once, together with the local CM embedding. In particular for each physical character $\kappa$ of $C$ and $\Omega=\theta(\kappa\lambda)$ the local test weight is $\Omega_p=\kappa$. This is exactly the weight missing from the division-at-$p$ supercuspidal model. We use a principal series at $p$ and a division algebra at $2$.

Put $L=C[12]$ and $m=|L|\le12$. On a single coset $\mathcal K$ of $\widehat{C/L}$ in $\widehat C$ keep $\kappa|_L$ fixed. We use any such coset for which $\Omega_2=1$. The existence under the theorem's hypotheses is elementary. Projective rotations kill rational local idèles: transfer from the full dihedral group to its rotations sends a rotation to its product with its conjugate, and a reflection to its square. At inert $2$ the rational uniformizer therefore has trivial image. On inertia the image of $G_{k_2}$ in $C$ is cyclic in the group of geometric automorphisms modulo $\{\pm1\}$ (there is no pole at $2$ by R2); in characteristic two this group is trivial or $A_4$. Its cyclic subgroups have exponent dividing six. When $\theta_2=1$ take the trivial restriction to $L$. When both cubic inertias are nontrivial, the two cubic local characters come from $\mathbf F_4^\times$, and a choice on $C[3]$ cancels them; take the trivial restriction on the two-part of $L$. At ramified $2$ the units of $k_2$ are pro-two, so this projective inertia has order at most two and the local cubic character on units is trivial. The local valuation quotient by $\mathbf Q_2^\times$ has order two, so the complete projective image there has order at most four and the local cubic character is trivial. Taking $\kappa|_L=1$ suffices.

For the chosen coset let $a$ be the largest prime-to-$p$ conductor of the $\Omega$. At each $q\ge5$, $q\ne p$, it is constant on the coset: restricting to $G_k$ kills the possible projective involution of an order-four geometric inertia generator, and at a pole the projective $p$ inertia is trivial. Genuine cubic inertia is faithful on both $E[2]$ and the projective $E[p]$ and the restriction of $\kappa$ to $C[3]$ is fixed. Thus $a\ll f$, with the fixed extra constant coming only from $2,3$ as in R2079. It can be much smaller when the two characters cancel on some of those cubic inertias. We prove
$$                     \sqrt D\,a\le p^{1-\epsilon}
                                \quad\Longrightarrow\quad J\in\mathbf Z. \tag{2}$$
The proof takes place for one fixed coset, without choosing a new coset for each $\alpha$ or each cusp.

## 2. All sufficiently large-order principal labels are good for every $\kappa$

Exclude for now the at most two $\kappa$ of order at most two. Fix any other $\kappa\in\mathcal K$. Use the Hamilton algebra with maximal units at $2$. Over the inert or ramified $k_2$ the trivial local character is detected on this spherical division vector. In the ramified case translation by the prime above $2$ has trivial weight and selects the positive uniformizer eigenvector; on the split $\mathrm{GL}_2$ side this remains an unramified twist of Steinberg. At $p$ take
$$ V_\alpha=\operatorname{Ind}_B^{\mathrm{GL}_2(\mathbf F_p)}
                      (\alpha,\alpha^{-1}),\qquad \alpha^2\ne1. $$
The $C$-action is regular, so it contains the required ring-class test line of weight $\kappa$ for every such $\alpha$. The class sum includes the full local transports and is compatible with the CM units by the principal-idèle relation.

We recall the single-column form of the [Hurwitz Gram estimate](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md), valid for a fixed unitary weight. Put $S=\sqrt D a$, with $S\le p^{1-\epsilon}$. The ring class has $(\sqrt D f_\Omega^{(p)})p^{o(1)}$ terms by the class-number formula and Siegel. The normalized pure axes have norm $D(f_\Omega^{(p)})^2$. The inequality $4S^2<p^2$ makes parallelism modulo $p$ genuine up to sign, by the definite norm bound. Inert dyadic orientation separates a reversed axis; also, in either dyadic case reversed axes have orthogonal torus weight, because $\kappa^2\ne1$. Genuine same-orientation coincidences have the stabilizer phase one. This gives the positive diagonal mass. Over $\mathrm{PGL}_2(\mathbf F_p)$ the other terms are compressions $e_\kappa X e_\kappa$ of the group algebra element counting nonparallel pairs with their actual transports. The stabilizer factors are bounded and all the weights for this *fixed* $\kappa$ have absolute value one. The pair-count and Plancherel estimate of the cited paper, with its ramified-dyadic version, bounds the number of labels whose column is zero by
$$                         B=p^{o(1)}(1+S^2/p).                    \tag{3}$$
The estimate is uniform in the character order; in the proof the $X$ and the local torus projector can depend on $\kappa$, but neither depends on $\alpha$. We apply (3) separately to each $\kappa$. [Ramified dyadic torus and its class weights](../notes/2026-12-07-the-bare-two-division-period-without-equality-of-the-two-quadratic-fields.md).

The good set for a fixed $\kappa$ is invariant under the automorphisms fixing $\mathbf Q(\zeta_{3N})$: the class weights and local test character $\Omega$ have order dividing $\operatorname{lcm}(3,N)$, the finite induced model is given by $\alpha$ on rational matrix entries, and nonvanishing of the algebraic class sum is preserved. For $d=\operatorname{ord}(\alpha)\mid p-1$ one has $\gcd(d,3N)\mid6$. Hence every such orbit has size at least $\varphi(d)/2$. Equivalently one may enlarge the fixed field to $\mathbf Q(\zeta_{12N})$ and use an absolute factor in place of two. A single bad $\alpha$ would make its entire orbit bad. Thus for *every* $\kappa\in\mathcal K$ of order greater than two, *all* $\alpha$ with $\varphi(d)>C B$ are good, with the same absolute $C$ and the same upper bound (3). No union bound over the $N$ choices of $\kappa$ is involved. Exact orders with $\varphi(d)\le CB$ contribute in total at most $\tau(p-1)CB=p^{o(1)}B$ individual characters.

For each good pair, Jacquet–Langlands and Waldspurger give a genuine weight-two cuspidal $g$ of trivial central character with $L(g_k\otimes\Omega,1)\ne0$, unramified twist of Steinberg at $2$, and the displayed principal type at $p$. The coefficient systems may depend on both labels. The local inertia ratio at $p$ is $\alpha^2$ of order greater than two for the large labels. A CM quadratic induction from a field nonsplit at $p$, if locally principal, has the two one-dimensional characters differing exactly by that local quadratic character; otherwise the induction is irreducible. This excludes CM by $k$ and by any quadratic field in the dihedral field $H_\Omega$. Indeed if $n=\operatorname{ord}(\kappa)$, then $\Omega$ has order $\operatorname{lcm}(3,n)$: at $p$ it has order $n$, and if $3\nmid n$ the global cubic component is $\theta$. In particular the full two-part of $\Omega$ is already visible in its $p$ inertia. When its order is even, each additional quadratic field in the dihedral extension is therefore ramified at $p$. The order here is greater than two. Nekovář's Theorem A′ gives zero Mordell–Weil rank in the actual $\Omega,\Omega^{-1}$ summands over $H_\Omega$. [Nekovář, Theorem A′](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## 3. The equations are at one original pole

For each $\kappa$, over $k$ take the original two-marked arithmetic curve formed by the kernel of the product of the two-line rotation character and $\kappa$ on the oriented $p$-Cartan, retaining the central scalars. The original point descends to $H_\Omega$, and a generator of $\operatorname{Gal}(H_\Omega/k)$ acts by the corresponding deck action. The order computation above shows that the full product character is achieved in this unramified-$p$ case. If $n$ is even the determinant-square components are both retained; the corresponding quadratic constant field over $k$ is in $H_\Omega$. For a component with original point $P$ use $\deg(j_i)P-j_i^*\infty$ on that component, zero elsewhere. This class transforms by the deck generator even when it changes components. Intersecting the deck and Hecke projectors and using Manin–Drinfeld makes the image of $[P-c]$ torsion on each designated summand. This is the two-component descent of the earlier sources; one need only kill the actual character on a system, with its simultaneous conjugates. [Arithmetic two-component marking](../notes/2026-12-07-both-determinant-components-in-the-correlated-two-division-conductor-window.md).

Suppose $q\mid\operatorname{den}(J)$. The actual Tate criterion gives $q>p+1$ and $p\mid v_q\operatorname{den}(J)$. The Cartan sign is unramified there, hence $k$ is unramified; odd Tate valuation would give an odd transvection on $E[2]$, impossible for this sign field. Thus $2p\mid v_q\operatorname{den}(J)$. The complete projective $2p$ marking is unramified at $q$, up to a central model twist, and all the cusp-width parameters have valuation at least one. Work at one embedding in $\overline{\mathbf Q}_q$, one full $2p$ cusp, and its one nonzero primitive $p$-frequency $t\in\mathbf F_p^\times$. Pull each of the quotient maps back to this marking. The vanishing of the formal integral of a torsion cusp difference in the unramified formal kernel forces the reduction of its first coefficient to vanish: after division by the parameter all the higher terms have positive valuation. The quotients have full cusp width $2p$ here: the nonidentity unipotent at $2$ is a transposition outside the oriented subgroup and a nontrivial $p$-unipotent lies outside the $p$-Cartan.

The resulting equation for the fixed $\theta$-weight at $2$ and physical $\kappa$ at $p$ is
$$       \sum_{x\in\mathbf F_p}
        \alpha^{-1}(x^2-d)\,\kappa([x+\tau])\,\zeta_p^{tx}=0
                    \quad\text{in }\overline{\mathbf F}_q,           \tag{4}$$
where $\tau^2=d$ is a fixed nonsquare in $\mathbf F_p$. We identify characters with their reductions. In the principal-series line model the coefficients of the $C$-eigenvector at $x+\tau$ are the first two factors in (4). A fixed upper-triangular factor in transporting the full cusp changes $t$ and a common nonzero scalar only. At $2$ the two-line rotation weight in Steinberg's standard three-coordinate representation pairs with the primitive additive functional by a nonzero third-root difference, a $q$-unit. The inverse weight can be fixed throughout by simultaneous inversion of the two-mark convention. We use the oriented source, so no outside reflection sums the $\kappa$ and $\kappa^{-1}$ terms in (4). The normalized full-level newform with first coefficient one, the split Gauss normalization at $p$, and the two-standard lattice all have $q$-integral translates, with the indicated factor a $q$-unit since $q>p+1$. This is the explicit first-coefficient identification used in [the original two-marked curve](../notes/2026-12-07-cancelling-the-two-cubic-inertias-on-the-original-two-marked-rotation-curve.md). Although $H_\Omega$, the form and the harmless multiplicative normalization may vary, $d,t$ and the map $x\mapsto[x+\tau]$ in (4) all come from the same full cusp.

## 4. Inversion in the two character groups

Fix any large-order label $\alpha$ as in §2. Define $F_\alpha$ on $C$ by the $\alpha^{-1}(x^2-d)\zeta_p^{tx}$ of (4) at $[x+\tau]$, and put $F_\alpha(1)=0$ at the missing point at infinity. For $\lambda\in L$ let $\chi_L(\lambda)$ denote the fixed restriction of the physical labels. Fourier inversion in $C$ and (4) show that
$$ G_\alpha(c)=\sum_{\lambda\in L}\chi_L(\lambda)\,F_\alpha(\lambda c) $$
has Fourier support only at the at most two exceptional labels of order at most two (with inverses if one uses the opposite Fourier convention). Choose $u\in C^2\setminus L$; all the exceptional characters take value one at $u$. This choice works simultaneously for all $\alpha$. Thus $G_\alpha(c)-G_\alpha(uc)=0$ identically, for all the large-order labels. The set $V=L\cup uL$ consists of at most $24$ distinct elements and the coefficients of all its summands are nonzero.

Choose one $c\in C$ so that $vc\ne1$ for every $v\in V$ and $v v' c^2\ne1$ for all distinct $v,v'\in V$. This omits at most $|V|+2\binom{|V|}{2}$ values and is possible for large $p$. Let $[x_v+\tau]=vc$. These finite $x_v$ are distinct. Two of their norms $x_v^2-d$ could coincide only if their $x_v$'s were opposite, in which case the two projective classes are inverses. The choice of $c$ rules this out. On $\mathbf F_p^\times$ we obtain one function $U$ supported at those distinct norms, with nonzero values the fixed $\chi_L$ factors times $\pm\zeta_p^{t x_v}$. Equation (4) now shows that its multiplicative Fourier transform vanishes at every large-order $\alpha$. The same $U$ is used for all of them.

Over $\overline{\mathbf F}_q$, the multiplicative Fourier transform on $\mathbf F_p^\times$ is invertible and diagonalizes translation. If $h$ is a nonzero function on a group of size $p-1$, a basis selected among the translates of $h$ has union of supports equal to the entire group: otherwise all translates vanish at one site. Its dimension is exactly $|\operatorname{supp}\widehat h|$. Thus
$$            |\operatorname{supp}U|\,
              |\operatorname{supp}\widehat U|\ \ge p-1. $$
Here the first factor is at most $24$; by (3) and §2 the other is at most $p^{o(1)}(1+S^2/p)$. This contradicts $S\le p^{1-\epsilon}$, and proves (2).

For the cosets constructed in §1 one has $a\ll f$. If $\sqrt D f\le p^{1-\epsilon}$, (2) gives integrality after reducing the fixed exponent margin slightly. Every prime $q\ge5$ with $3\nmid v_qJ$ has genuine cubic geometric inertia acting faithfully on $E[2]$. Hence in the integral case it ramifies in $H_2/k$ and divides $f$, including the observation that $q=p$ cannot occur here. The odd-exponent primes of $J-1728$ divide the sign discriminant $D$. Thus the original R1837 support is $\ll Df$, and $p^2\ll_\delta (Df)^{1+\delta}$ for any fixed $\delta>0$. Since $Df\le(\sqrt D f)^2$, this contradicts the supposed bound and proves (1). This last passage uses the full bare conductor $f$. An individual smaller conductor $a$ surviving cancellations gives (2) without such an implication for the complementary inertia primes.

The unramified-$p$ statement at inert $2$ concerns the actual two-division cubic character for a varying common field, irrespective of the size of the denominator. At ramified $2$, R1947 already proves integrality in $D\le c\,p^2/\log^4p$ and the same integral argument applies. The auxiliary torus construction there extends the relative-conductor test (2), but its bare conclusion (1) is not an additional point exclusion. [Earlier scope comparison](../notes/2026-12-07-the-original-rational-points-excluded-by-the-bare-two-division-period.md), [original effective support](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md).