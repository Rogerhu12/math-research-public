# R2073：圆分底上的完整六塔不交与全部大素除法塔联合独立

日期：2026-12-07（台北）。会话：Astra-serre-272e3495-20261206。

令 $A=\mathbf Q^{\rm ab}$，$E/\mathbf Q$ 非 CM，$L_6=\mathbf Q(E[2^\infty],E[3^\infty])$，$L_p=\mathbf Q(E[p^\infty])$。存在绝对常数 $P_0$，对所有原 $E$ 同时有以下两项结论。

1. 对每个 $p>P_0$，
\[
                         A L_6\cap A L_p=A.                       \tag{A}
\]
这排尽 R2068 在加上圆分闭包后尚余的可能二次交。
2. 对每个有限大素集合 $T\subset\{p:p>P_0\}$，
\[
 \operatorname{Gal}\big(A(E[p^\infty]:p\in T)/A\big)
       =\prod_{p\in T}\operatorname{Gal}\big(A(E[p^\infty])/A\big).
                                                                    \tag{B}
\]
相同无限乘积陈述按有限坐标投影成立。这里包含残像满与异常的所有坐标；独立阈值不依赖 $|T|$。

(A) 是完整六塔与每一大素塔之间的结论，(B) 是大素塔之间的联合结论。两项都允许任意原有理分母，不给单个原异常素数的绝对界；不能将一枚孤立异常素数从覆盖账移走。本文不提供数值有效的 $P_0$。

## 证明要点与实际群

对 (A)，R2068 已把圆分底余交压到至多二次，真二次只可能在 $p\equiv3\pmod4$、原势好指数四、$p$ 在原二挠符号域分歧时出现。本证对**实际**二进像建立最大阿贝尔子域
$k(E[2])\mathbf Q(\mu_{2^\infty})$，利用模二三循环对固定行列式纤维的作用取得可交换提升，消去纯行列式的交错配对。再保留实际二、三塔的共同二次商，得到唯一可能的类二配对
\[
 \varepsilon_K\wedge\chi_{-p}
      =\delta_2\wedge\eta+b\,\varepsilon_3\wedge\chi_{-3},
 \quad \eta\in\langle\chi_{-4},\chi_8\rangle,\quad b\in\mathbf F_2 .
\]
每一剩余项均由原符号行、真实整数高度、或原有理立方的完整排除关闭。这里未假设实际二进像为整个 $\operatorname{GL}_2(\mathbf Z_2)$，也未从有理底的阿贝尔交直接推断 (A)。

对 (B)，在每个异常首层使用的是完整正规化子的**线性**范数一交换子群 $C_{p+1}$。其 $\ell\ge5$ 部分由原 $p$ 处惯性的十二次幂与外元的交换子产生，实际在所有其它完整 Tate 模上恒等。三部分由 R2059 的任意支撑原三角独立性支付；二部分则由真实配对 $\varepsilon_p\wedge\chi_{p^*}$ 和两个原商域的相互分歧条件支付。任何二次依赖都会迫使每个原虚二次号由偶角色组成。首层独立后，逐个 pro-$p$ Sylow 消去深核，满像坐标再以不同的 $\operatorname{PSL}_2(\mathbf F_p)$ 简单商加入。并未从两两不交推出任意多塔独立。

原大素残像的满正规化子化约为 R1，root 直接核了 Furio–Lombardo [Theorem 1.5](https://arxiv.org/pdf/2305.17780v2#page=3) 的全部 $p>37$ 量词。纯坐标交换子使用 R294 (294.5)–(294.6) 的实际惯性指数恰为一或三；root 重新读了该原式及其完整证明，未将严格小惯性误认为严格小全局像。

## I. 完整六塔与每个大素塔

以下源冻结于 31265e01a835d4274383a6365eac5c005aaea2ea，blob 79a310206577e7d39c559556ddcbefab42a623d9；[原稿](../notes/2026-12-07-linear-disjointness-of-the-small-and-large-division-towers-over-the-cyclotomic-closure.md)。root 全文和各类二配对独立核过；保留所有用到的原曲线算术条件。

### Frozen proof

Let $E/\mathbf Q$ be non-CM and let $A=\mathbf Q^{\rm ab}$. Write $F_\ell=\mathbf Q(E[\ell])$, $F_{\ell^\infty}=\mathbf Q(E[\ell^\infty])$, $L=F_{2^\infty}F_{3^\infty}$. There is an absolute $p_0$ such that for **every** such $E$ and every prime $p>p_0$,
$$
                         LA\ \cap\ F_{p^\infty}A=A.                 \tag{1}
$$
This removes the possible central quadratic extension after cyclotomic base change. It applies to all integral and nonintegral invariants and does not imply the nonexistence of a single exceptional prime. We use the absolute bound for the abelian intersection over $\mathbf Q$ already proved in [the complete-six-tower theorem](../notes/2026-12-07-abelian-intersection-of-the-complete-six-power-and-large-prime-division-towers.md). Merely adjoining an abelian field need not preserve an abelian intersection.

## 1. The two commutator pairings

All group images are profinite, with closed commutator subgroups. Put $S=F_{p^\infty}\cap LA$. The modular law for normal subgroups gives $LA\cap F_{p^\infty}A=SA$. Indeed in the group of the compositum, the subgroup for the left side lies between the subgroup for $F_{p^\infty}A$ and the subgroup for $A$, so intersecting the two relevant normal subgroups and then taking their product gives the same subgroup. Equivalently this is the Galois correspondence between subextensions of $F_{p^\infty}A/A$ and those of $F_{p^\infty}/(F_{p^\infty}\cap A)$.

The image of $\operatorname{Gal}(LA/L)$ in $\operatorname{Gal}(S/\mathbf Q)$ has fixed field $L\cap F_{p^\infty}$, which is abelian by the quoted theorem. This image is central because $\operatorname{Gal}(LA/\mathbf Q)$ embeds in the product of the group of $L$ and the abelian group of $A$. It follows that $\operatorname{Gal}(S/\mathbf Q)$ has nilpotence class at most two. Its derived group $Z$ equals $\operatorname{Gal}(SA/A)$ and is pro-$\{2,3\}$, since the derived group of $LA/\mathbf Q$ embeds in the group of $L/\mathbf Q$. The commutator in the class-two quotient is biadditive. Consequently a pro-$p$ congruence kernel from the large-prime group pairs trivially with every element. The commutator pairing factors through the actual group on $E[p]$, whether or not the congruence kernel has an abelian image in $S$.

For the full mod-$p$ group the derived group $\mathrm{SL}_2(\mathbf F_p)$ is perfect. Thus $Z=1$. In the exceptional case the group is the full nonsplit normalizer $C\rtimes\langle w\rangle$, $C=\mathbf F_{p^2}^\times$, $w c w^{-1}=c^p$. Its second and third lower central groups are $C^{p-1}$ and $C^{(p-1)^2}$, whose index is two. If $Z\ne1$, it is therefore of order two. Identify this group with the additive $\mathbf F_2$ and write $\varepsilon$ for the actual Cartan quadratic character, $\lambda$ for the quadratic determinant modulo $p$. The pairing on $G_\mathbf Q$ is
$$
                              \varepsilon\wedge\lambda .           \tag{2}
$$
Here $(a\wedge b)(s,t)=a(s)b(t)+a(t)b(s)$. A generator of $C$ has nonsquare determinant, and $w$ is exterior. These determine the unique nonzero alternating pairing just computed. The input on the actual image is [R1](R1-exact-remaining-image.md).

The prime $p$ is unramified and inert in the Cartan field $K$. Choose a generator of the tame inertia quotient with nonsquare determinant. It pairs nontrivially with an exterior element in (2). At $p>3$ the good-reduction inertia order is $1,2,3,4$ or $6$ and the same finite geometric action is seen by the two small Tate modules. Unless that order is four, the cube of the inertia generator acts as a common scalar on those two modules. Any lift of a central element from $L$ to $LA$ is central, by the product embedding above. Cubing preserves a nonzero $\mathbf F_2$-value and therefore gives a contradiction. Thus the order is four, the supersingular invariant is $1728$, $p\equiv3\bmod4$, and $\lambda=\chi_{-p}$. The inertia generator squares to $-I$ on $T_2E$, so it is not identity modulo two, since $(1+2B)^2=1\bmod4$. Its reduction is a transposition. In particular the actual sign field $k=\mathbf Q(\sqrt{J-1728})$ ramifies at $p$. The actual mod-two group is $S_3$, as rational two-isogenies are excluded for these exceptional curves. We denote its sign by $\delta$.

## 2. The two-adic determinant lifts

We shall use the following elementary two-adic assertion. Suppose $G\subset\mathrm{GL}_2(\mathbf Z_2)$ is the image of an elliptic curve over $\mathbf Q$ with full mod-two image, and its mod-two sign field $k$ has an odd ramified prime. Then the maximal abelian subextension of $F_{2^\infty}$ is
$$
                   k\,\mathbf Q(\mu_{2^\infty}).                   \tag{3}
$$
Moreover all determinant values in the subgroup of trivial mod-two sign can be lifted into a *single abelian subgroup* of $G$, even with identity mod-two reduction.

Here are both integral arguments. Write $G_n$ for the mod-$2^n$ image and $W_n$ for the kernel $G_{n+1}\to G_n$, identified via $1+2^n B$ with a conjugation-stable subspace of $M_2(\mathbf F_2)$. At $n=1$ the abelian field is $k$. If at level $n$ the abelian field is $k\mathbf Q(\mu_{2^n})$, it does not contain $\mathbf Q(\mu_{2^{n+1}})$, because the quadratic field $k$ ramifies at an odd prime. The Weil pairing now gives an element of $W_n$ of nonzero trace. Averaging it over the order-three subgroup modulo two gives a matrix of the same trace in its centralizer $\mathbf F_4$. The reflection conjugates it to its field conjugate. These two trace-one elements span $\mathbf F_4$. The quotient $M_2(\mathbf F_2)/\mathbf F_4$ is irreducible already under $C_3$: on $\mathbf F_4\sigma$ in the decomposition $\operatorname{End}_{\mathbf F_2}(\mathbf F_4)=\mathbf F_4\oplus\mathbf F_4\sigma$ the generator acts by a nonidentity cube root. Thus $W_n$ is $\mathbf F_4$ or $M_2(\mathbf F_2)$. In either case its $S_3$-coinvariants have dimension one. For the first this is the Frobenius action, and for the second the trace pairing identifies the dual invariant space with the scalar centralizer of $S_3$. The extra abelian degree is therefore at most two and the determinant realizes it. Induction proves (3).

Let $U=\ker(G\to\mathrm{GL}_2(\mathbf F_2))$. The intersection of the first division field with $\mathbf Q(\mu_{2^\infty})$ is trivial: its only possible nontrivial abelian subextension is $k$. Hence $\det U=\mathbf Z_2^\times$. There is an actual element $c\in G$ of order three reducing to a generator modulo two, by the prime-to-two complement in its preimage, or by compactness applied to finite $2$-group extensions of $C_3$. At each finite level the fiber of any prescribed determinant modulo $2^n$ in the image of $U$ has two-power cardinality. Conjugation by $c$ preserves that fiber, so has a fixed point. Compactness gives, for each $d\in\mathbf Z_2^\times$, a lift of determinant $d$ in $U$ centralizing $c$. All these lifts commute since the centralizer of $c$ in $M_2(\mathbf Q_2)$ is a quadratic field. In fact, one can lift every fixed matrix of $W_n^{C_3}=\mathbf F_4$ by the same finite-fiber argument, though only commuting determinant lifts are needed here.

It follows that any continuous alternating commutator pairing on $G$ with values in $\mathbf F_2$ induced by a quotient of class at most two has form
$$
                 \delta\wedge\eta,\qquad
                 \eta\in\langle\chi_{-4},\chi_8\rangle.            \tag{4}
$$
Indeed (3) identifies $G^{\rm ab}/2$ with the mod-two sign coordinate and the two determinant square-class coordinates, independently. By the commuting lifts, the alternating form vanishes on the entire determinant plane. This proof uses neither full mod-four image nor full two-adic image.

## 3. The three-adic contribution and the actual fiber product

For the order-two pairing, one may replace $L$ by $F_{2^\infty}F_3$. The kernel on dropping the higher three levels is a subgroup of the pure pro-three congruence kernel with identity two-component, so its commutators have trivial image in $Z$. More precisely the derived group of $\operatorname{Gal}(LA/\mathbf Q)$ maps isomorphically onto that of $\operatorname{Gal}(L/\mathbf Q)$: it maps onto it and has trivial abelian coordinate in the product embedding. The same holds for the third lower central group. On projecting next to $\operatorname{Gal}(F_{2^\infty}F_3/\mathbf Q)$, the kernel on derived groups is pro-three. The functional to $Z$ thus factors through the second modulo third lower central quotient of this **actual joint image**. These facts avoid choosing independent automorphisms of two possibly intersecting division fields.

The full-three classification for an exceptional curve gives $G_3=\mathrm{GL}_2(\mathbf F_3)$ if $J$ is not a rational cube and $G_3=C_8\rtimes_3 C_2$ if it is one. This is the classification used in the [complete-six-tower proof](../notes/2026-12-07-abelian-intersection-of-the-complete-six-power-and-large-prime-division-towers.md). The quadratic determinant character in both cases is $\theta=\chi_{-3}$. In the normalizer write $\varepsilon_3$ for its Cartan quotient. These are the two independent quadratic characters of its abelianization. The small-prime classification uses the split and Borel exclusions of [Lemos, Theorems 1.3 and 1.4](https://doi.org/10.1007/s00209-018-2189-8) and the rational parameter $t^3=J$ of $X_{\rm ns}^+(3)$.

The field $M=\mathbf Q(\sqrt{-3})$ is absent from (3): using the $k$ factor introduces ramification at $p>3$, while the rest can ramify only at two. The common quotient $D$ defining the joint image in $G\times G_3$ is thus trivial in the full mod-three case. Indeed every nontrivial quotient of this solvable group has a nontrivial abelian quotient, and its abelianization is generated by the quadratic determinant. In the normalizer case $D$ is a two-group. Its abelianization has dimension at most one over $\mathbf F_2$, since dimension two would put $M$ in the intersection. A finite two-group with cyclic abelianization is cyclic, by the Frattini quotient. Thus $D$ is cyclic of order at most two here as well.

For a fiber product over a cyclic finite quotient the second lower central group is exactly the product of the two derived groups, and its third lower central group is also the product of the corresponding third groups. To see the first assertion, generate each factor by the kernel of the quotient and a lift of its generator. For any commutator $[u,h]$ with $u$ in that kernel, put $u$ in its factor alone and lift $h$ in the fiber product. The commutators so obtained normally generate the derived group of that factor alone. Taking commutators with the fiber product once again proves the second assertion, since both coordinate projections are surjective. Use closures throughout. A functional on the joint second modulo third quotient is therefore the sum of one functional from each factor.

The full $\mathrm{GL}_2(\mathbf F_3)$ makes no contribution since its abelianization is cyclic and every alternating form on that abelianization vanishes. For $C_8\rtimes_3 C_2$ the second and third groups are the square and fourth-power subgroups of $C_8$. Its possible nonzero pairing is $\varepsilon_3\wedge\theta$. Along with (2) and (4), equality on the **same** $G_\mathbf Q$ gives the following equation of continuous alternating functions:
$$
       \varepsilon\wedge\chi_{-p}
          =\delta\wedge\eta + b\,\varepsilon_3\wedge\chi_{-3},
       \qquad b\in\{0,1\}.                                      \tag{5}
$$
The entire last summand is omitted when the mod-three image is full. Equations of exterior products may equivalently be checked in the finite-dimensional span of the characters involved, because evaluation onto the dual of this span is surjective. All characters are written additively in (5).

## 4. Arithmetic exclusion

If $b=0$, the two-dimensional supports of the two nonzero exterior products agree. The only nonzero character in the right-hand plane unramified at $p$ is $\eta$, as $\delta$ is ramified at $p$. The analogous character on the left is $\varepsilon$. Thus $\varepsilon=\eta$, and the imaginary field $K$ must be $\mathbf Q(i)$ or $\mathbf Q(\sqrt{-2})$. Moreover $\delta=\chi_{-p}$ or $\varepsilon\chi_{-p}$, where character products here have the usual multiplicative convention. In the first case $\delta$ is odd with odd conductor and $\xi=\delta\varepsilon$ is even with even conductor. In the second case $\xi=\chi_{-p}$ is odd with odd conductor. Both satisfy the corresponding $\xi$ row of [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md), with the conductor after stripping $p$ at most eight. Therefore $J$ is integral and $1+h(J)\ll p\log^3(2p)$. For either of these two fixed original Cartan fields the [principal CM comparison](../notes/2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md) gives $1+h(J)\gg p^2$ on the same integral invariant. This is impossible for sufficiently large $p$.

Suppose $b=1$. Then $J$ is a rational cube. If $\eta\ne0$, fix any $q\nmid 6p$ and any $\sigma$ in inertia at $q$. Contracting (5) with $\sigma$ gives
$$
       \varepsilon(\sigma)\chi_{-p}
          =\delta(\sigma)\eta+\varepsilon_3(\sigma)\chi_{-3}.
$$
The three characters here are independent: $\eta$ is nontrivial and supported at two, $\chi_{-3}$ is ramified at three, and $\chi_{-p}$ is ramified at $p$. Thus $k$ is unramified at every such $q$. Fundamental quadratic discriminants have exponent at most three at two and at most one at odd primes. Hence $|\operatorname{disc}k|\le24p$. If $K\ne\mathbf Q(i)$ then $K\not\subset k(i)$: both quadratic subfields of $k(i)$ involving $k$ ramify at $p$ while $K$ does not and the third is $\mathbf Q(i)$. This contradicts [R1318, (AS.1)](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), which gives $|\operatorname{disc}k|\gg p^2/\log^4p$. If $K=\mathbf Q(i)$ the rational cube gives $U=1$ in [R1332, (GQ.2)](R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md), which gives $|\operatorname{disc}k|\gg p^{4+\epsilon_0}$ for an absolute $\epsilon_0>0$. Both estimates apply to every rational $J$. Alternatively $k\ne K$ and [R1325, (VL.1)](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) directly gives a contradiction at $U=1$.

Finally, if $b=1$ and $\eta=0$, equality of the two planes in (5) puts $\chi_{-3}$ in $\langle\varepsilon,\chi_{-p}\rangle$. The only nontrivial character in that plane unramified at $p$ is $\varepsilon$, so $K=M$. All original rational cubes in this original field have absolutely bounded exceptional prime by [R2055](R2055-an-absolute-prime-bound-for-all-original-eisenstein-rational-cubes.md), without an integrality or a cube-root height assumption. This exhausts the possible nontrivial $Z$ and proves (1).

## II. 任意多个大素塔的联合独立

以下源冻结于 9fb7239a7863b8e8041b0b6de30f756841260d28，blob 2fd81262a6216083b4793f6d0f806988eb86932e；[原稿](../notes/2026-12-07-joint-independence-of-all-large-division-towers-over-the-cyclotomic-closure.md)。root 独核了三部分在 $G_A$ 上的符号投影、二部分的相互分歧及二次互反律、纯坐标惯性和全部深核的 pro-Sylow 论证。下文所有首层关系都在同一原曲线的真实表示上。

### Frozen proof

Let $A=\mathbf Q^{\rm ab}$. There is an absolute constant $P$ such that for every non-CM elliptic curve $E/\mathbf Q$ and every finite set $T$ of primes $s>P$, the fields $A(E[s^\infty])$, $s\in T$, are jointly linearly disjoint over $A$. Equivalently,
$$
 \operatorname{Gal}\big(A(E[s^\infty]:s\in T)/A\big)
   =\prod_{s\in T}\operatorname{Gal}(A(E[s^\infty])/A).          \tag{1}
$$
The same product assertion for the infinite set of primes $s>P$ follows from its finite-coordinate projections. This statement makes no assertion that the exceptional primes of a single curve, or the set of primes exceptional for some curve, are absolutely bounded. The proof uses the arbitrary-support cubic independence in [R2059, §7](R2059-uniform-independence-of-original-rotation-fields-and-intersections-of-division-towers.md); it does not deduce many-factor independence from pairwise independence.

## 1. The first-layer linear rotations

We start with the exceptional primes in $T$. At each such prime $s$ the original mod-$s$ group is the full nonsplit normalizer $N_s=\langle x_s\rangle\rtimes\langle w_s\rangle$, with $|\langle x_s\rangle|=s^2-1$, $w_sx_sw_s^{-1}=x_s^s$. Its derived group is the **linear** norm-one group $\langle x_s^{s-1}\rangle=C_{s+1}$. It is exactly the image of $G_A=\overline{[G_\mathbf Q,G_\mathbf Q]}$ at that level. Put $\varepsilon_s=\chi_{K_s}$ for the actual Cartan quotient and $\lambda_s=\chi_{s^*}$ for the quadratic determinant, $s^*=(-1)^{(s-1)/2}s$.

For any prime $\ell\ge5$ dividing $s+1$, the entire $\ell$-part is already seen in the reduction of an element supported only at the $s$-coordinate of the **full** product of towers. Indeed choose an actual inertia element $g_s\in I_s$ generating the image of the cyclic Cartan inertia. Its index in the linear Cartan is exactly one or three by [R294, (294.5)–(294.6)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), for arbitrary original Cartan field. At $s>37$ the original curve is potentially good, and the finite inertia action on every prime-to-$s$ Tate module has order dividing twelve. Thus for any $h$ in the exterior coset at $s$, $[g_s^{12},h]$ acts trivially on *every* other integral Tate module and belongs to $G_A$. Its reduction on $E[s]$ is $g_s^{\pm12(s-1)}$. Relative to the generator $x_s^{s-1}$ this spans the full $\ell$-primary part for every $\ell\ge5$ dividing $s+1$. Neither an unspecified Frobenius choice nor an asserted independence of inertia components is needed.

For $\ell=3$, use the actual order-three quotient of the linear norm-one rotation wherever $3\mid s+1$. The character on $G_{K_s}$ from the rotation modulo cubes in R2059 restricts to this character of $G_A$ up to a unit, because $3\nmid s-1$. Put $K_*=\prod_{s\in T} K_s$ (field compositum). R2059 proves that these cubic characters on $G_{K_*}$ are independent for all sufficiently large selected primes, uniformly in the number of primes and in the fields. If a linear combination vanished on $G_A$, it would factor through $\operatorname{Gal}(A/K_*)$, on which conjugation by $G_\mathbf Q$ is trivial. But the summands for a given Cartan field transform by its nontrivial quadratic sign. Apply the separate sign projectors for the elementary two-group $\operatorname{Gal}(K_*/\mathbf Q)$ over $\mathbf F_3$. Each such summand of the combination must vanish on $G_{K_*}$, which contradicts independence there unless every coefficient vanishes. This proves full independence modulo three over $A$.

The two-primary issue cannot be resolved by these sign projectors. For $G_A\to C_{s+1}\to\mathbf F_2$ use the parity of the exponent of $x_s^{s-1}$. On commutators of $G_\mathbf Q$ its evaluation is $\varepsilon_s\wedge\lambda_s$: $x_s$ has nonsquare determinant, $w_s$ is exterior, and $[w_s,x_s]=x_s^{s-1}$. Suppose that a nonempty set $I\subset T$ gave a dependence of these quadratic rotation characters over $A$. On every pair of elements of $G_\mathbf Q$ we would then have
$$
                     \sum_{s\in I}\varepsilon_s\wedge\lambda_s=0. \tag{2}
$$
The $\lambda_s$ are independent by their respective ramified primes. In the finite-dimensional $\mathbf F_2$ space spanned by all characters in (2), extend them to a basis. The exterior coefficients involving a complementary basis element and a $\lambda_s$ show that each $\varepsilon_s=\sum_{t\in I}c_{st}\lambda_t$, and the pure $\lambda_s\wedge\lambda_t$ coefficients give $c_{st}=c_{ts}$. This comparison of abstract coefficients is legitimate since evaluation on $G_\mathbf Q$ surjects onto the dual of the span of the characters. Since $s$ is unramified in $K_s$, $c_{ss}=0$.

If $c_{st}=1$, then $s\ne t$ and the two distinct primes ramify in each other's actual Cartan field. The true inertia constraint [R15, (1.1)](R15-ramification-splitting-and-cube-numerator.md) yields
$$
                       \left(\frac{-s}{t}\right)
                      =\left(\frac{-t}{s}\right)=1 .
$$
By quadratic reciprocity their product is $(-1)^{u+v+uv}$ where $u=(s-1)/2\bmod2$ and $v=(t-1)/2\bmod2$. It is $+1$ only when *both* primes are $1\bmod4$. Thus every $\lambda_t$ appearing in any $\varepsilon_s$ is even. This contradicts oddness of the character of the imaginary field $K_s$, including when a row has no nonzero coefficient. No relation (2) exists.

It follows that the image of $G_A$ in the first layers is the full product $\prod_{s\in T} C_{s+1}$: a proper subgroup of this finite abelian product is killed by some nontrivial prime-order character, and the prime-order possibilities were just exhausted.

## 2. Separating the deep kernels

Write $P_s$ for the actual image of $G_A$ on $T_sE$ and $H\subset\prod P_s$ for the joint image. For each $s$, let $V_s$ be the subgroup of $P_s$ whose elements, supported on that single coordinate, lie in $H$. It is closed and normal because $H$ projects onto $P_s$. Moreover $\prod V_s\subset H$, and in the quotient $H/\prod V_s\subset\prod(P_s/V_s)$ there is no nonidentity element supported in just one coordinate. Such an element could be lifted and its other coordinates removed using the $V_t$.

The pure commutator constructed in §1 shows that the reduction of $V_s$ contains the full prime-to-six part of $C_{s+1}$. Hence $P_s/V_s$ is an extension of a cyclic $\{2,3\}$-group by a pro-$s$ group, the image of the principal congruence kernel in $P_s$. A pro-$s$ Sylow of the joint quotient maps onto a pro-$s$ Sylow at coordinate $s$, by finite Sylow lifting and passage to the inverse limit. Its other projections must be trivial since $s>37$ and $P_t/V_t$ has prime support contained in $\{2,3,t\}$. The absence of any nonidentity pure element in the joint quotient now forces the entire pro-$s$ kernel in $P_s/V_s$ to vanish. This applies to each $s$. All the remaining coordinate quotients are consequently quotients of the first-layer norm-one groups. Their full joint product was already obtained in §1, proving (1) for all exceptional coordinates. At no point is the full derived $s$-adic image assumed abelian.

## 3. The surjective residual primes

For $s>37$ with full residual image, the integral image is $\mathrm{GL}_2(\mathbf Z_s)$ and its derived group is $\mathrm{SL}_2(\mathbf Z_s)$. Here one uses the usual lifting lemma for $\mathrm{SL}_2$ at primes at least five, applied to the closed derived group, and the surjectivity of the cyclotomic determinant. The group $\mathrm{SL}_2(\mathbf Z_s)$ is perfect and its only finite simple quotient is $\mathrm{PSL}_2(\mathbf F_s)$: a nonabelian simple quotient kills the pro-$s$ congruence kernel and the assertion then follows from the center and simplicity of $\mathrm{PSL}_2(\mathbf F_s)$. The groups $\mathrm{PSL}_2(\mathbf F_s)$ are pairwise nonisomorphic for our different primes.

All finite quotients of an exceptional coordinate $P_t$ are solvable, since its reduction is cyclic and its principal congruence kernel is pro-$t$. Inductively adjoin the full residual primes to the direct product already obtained. Any nontrivial common profinite quotient with the next $\mathrm{SL}_2(\mathbf Z_s)$ has a finite simple quotient. A simple quotient of the existing finite product can only come from an individual coordinate, since the factors commute; none can give this $\mathrm{PSL}_2(\mathbf F_s)$. The profinite fiber-product criterion gives a direct product at this step. This proves (1).

The arithmetic ingredients specific to the original curve are the mutual odd-ramification obstruction R15, the arbitrary-support cubic independence R2059, and the common prime-to-$s$ good-reduction inertia action at $s$. No count, upper bound for the number of participating primes, or numerical probe enters the argument.