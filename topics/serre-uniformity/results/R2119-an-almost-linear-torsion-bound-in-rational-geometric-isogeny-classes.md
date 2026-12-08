# A uniform almost-linear torsion bound in rational geometric isogeny classes over number fields

**状态：已证明。** 本条是有限绝对次数的统一界；未证明 Serre 一致性所需的严格次线性改进。

For every $\epsilon>0$ there is a constant $c_\epsilon$ such that for every number field $F$ and every elliptic curve $C/F$ geometrically isogenous to an elliptic curve defined over $\mathbb Q$,

$$
                       |C(F)_{\rm tors}|\le c_\epsilon[F:\mathbb Q]^{1+\epsilon}.       \tag{1}

$$
The constant is independent of both curves, the field, and their geometric isogeny degree. For non-CM curves there is a corresponding sharp alternative for the absolute degree growth. Let $T_{\mathbb Q}^{\rm nc}(d)$ be the maximum of these torsion cardinalities over non-CM rational geometric isogeny classes and fields of degree at most $d$. Then

$$
 \limsup_{d\to\infty}\frac{\log T_{\mathbb Q}^{\rm nc}(d)}{\log d}
   = \begin{cases}
        1/2,&\text{if Serre uniformity over $\mathbb Q$ holds},\\
        1,&\text{if there are non-CM rational elliptic curves with arbitrarily large exceptional primes}.
      \end{cases}                                                        \tag{2}

$$
In the first line one has $T_{\mathbb Q}^{\rm nc}(d)\ll\sqrt{d\log\log(3d)}$. In particular a uniform sublinear power bound over finite absolute degree for these non-CM curves would suffice for Serre uniformity. The unconditional almost-linear bound (1) holds in either case.

The input concerning the original rational curve is the established dichotomy above 37 between full residual image and containment in the nonsplit normalizer. Below, each exceptional prime is charged by its own inertia acting on a target lattice reconstructed over the field cut out by its stabilizer. This handles arbitrary geometric isogenies at the same prime that divides the isogeny degree. All other slots are charged simultaneously using special-linear groups.

## 1. A local inequality for an isogenous lattice with prescribed points

Let $E/\mathbb Q$ be non-CM and let $p>37$ be exceptional. We first describe a local field $K/\mathbb Q_p$ of bounded ramification over which $E$ has good supersingular reduction. The curve is potentially good: in the potentially multiplicative case inertia on $E[p]$ would have eigenvalues $\epsilon\bar\chi_p,\epsilon$ for a quadratic $\epsilon$, giving a split regular element of nonzero trace by choosing $\bar\chi_p\ne\pm1$. Such an element is absent in a nonsplit normalizer, since the exterior elements have trace zero. Hence $v_p(j(E))\ge0$. In a short integral Weierstrass model with discriminant $\Delta$ we have $3v_p(c_4)\ge v_p(\Delta)$ and $2v_p(c_6)\ge v_p(\Delta)$. Adjoin $p^{1/12}$ and scale by $(p^{1/12})^{v_p(\Delta)}$ in weights $4,6,12$. Since $p>3$ the resulting model is integral with unit discriminant. We may take $e(K/\mathbb Q_p)=12$. If reduction were ordinary over $K$, the étale part and the determinant give inertia eigenvalues $1,\bar\chi_p$ on $E[p]$. The order of $\bar\chi_p(I_K)$ is at least $(p-1)/12>2$, producing the same forbidden element. Thus reduction is supersingular.

Let $\Lambda=T_pE$, $V=\Lambda\otimes\mathbb Q_p$. Fix any lattice $\Lambda'\subset V$ and any finite subgroup $W\subset V/\Lambda'$ of type $\mathbb Z/p^a\oplus\mathbb Z/p^b$, $a\ge1,\ 0\le b\le a$. Use a fixed decomposition group at $p$ in $G_{\mathbb Q}$. Let $J$ be the subgroup of $I_K$ preserving $\Lambda'$ and fixing every element of $W$. Its index $u$ is finite. We claim

$$
               e(K/\mathbb Q_p)\,u \ \ge\
               \begin{cases}
                  (1-p^{-1})p^{a+b},& b<a,\\
                  (1-p^{-2})p^{2a},& b=a .
               \end{cases}                                                \tag{3}

$$

Indeed let $K^{\rm nr}$ be the maximal unramified extension of $K$ in the chosen algebraic closure. The fixed field $K'$ of $J$ is a finite extension of $K^{\rm nr}$ of degree $u$. Its residue field is algebraically closed and the absolute ramification index is at most $e(K/\mathbb Q_p)u$ by the fundamental inequality. This upper bound suffices; the completion has the same value group. A scalar homothety of $V$ lets us suppose $\Lambda\subset\Lambda'$ while carrying $W$ along and preserving the stabilizer. The finite subgroup $\Lambda'/\Lambda\subset V/\Lambda=E[p^\infty]$ is $G_{K'}$-stable. Its quotient defines the genuine elliptic curve $C'=E/(\Lambda'/\Lambda)$ over $K'$. Identifying rational Tate spaces by the quotient isogeny gives $T_pC'=\Lambda'$: in the direct description of torsion the map $V/\Lambda\longrightarrow V/\Lambda'$ has precisely this isogeny kernel. In particular $C'(K')$ contains the specified $W$ pointwise, also after completion.

The curve $C'$ has good supersingular reduction. One may take the finite flat closure of the kernel in the $p^k$-torsion of the good elliptic scheme, with $p^k$ killing the kernel. Over the valuation DVR the schematic closure is finite and torsion-free, hence flat. Quotienting the abelian scheme by this finite flat subgroup gives its good quotient. The special fiber is isogenous to the supersingular fiber of $E$, and so is supersingular. Equivalently one can use the good-reduction criterion on a prime-to-$p$ Tate module and specialize the isogeny and its dual. The latter compositions remain multiplication by their degree.

Use the integral valuation $v$ on the complete DVR, and write $e'=v(p)\le e(K/\mathbb Q_p)u$. All geometric $p$-power torsion of $C'$ reduces to the origin and belongs to its one-dimensional formal group. In an integral formal parameter $X$, the height-two multiplication series $[p^j](X)/X$ has first unit coefficient in degree $p^{2j}-1$ and constant coefficient $p^j$. By Weierstrass preparation its distinguished polynomial has degree $p^{2j}-1$ and constant term of valuation $j e'$. Its roots are exactly the formal parameters of the nonzero points killed by $p^j$, with multiplicity one in characteristic zero. Hence their valuations sum to $j e'$. Subtracting the corresponding identity for $j=a-1$ shows that the sum over geometric torsion points of *exact* order $p^a$ is $e'$, independently of $a$. For $a=1$ the lower sum is empty. The subgroup $W$ has $(1-p^{-1})p^{a+b}$ such points when $b<a$, and $(1-p^{-2})p^{2a}$ when $a=b$. Each of those rational points contributes a positive integer to the sum. This proves (3).

## 2. Joint use of all the exceptional and full slots

Write $F'/F$ for an extension of degree at most two defining an isogeny from the rational non-CM curve $E$ to $C$; this exists since the geometric Hom module is free of rank one. Pulling back rational Tate spaces identifies the target lattices inside those of $E$ tensored with $\mathbb Q_s$. Write $C(F)_{\rm tors}\cong\mathbb Z/m\oplus\mathbb Z/n$, $m\mid n$. For $s\mid n$ put $a_s=v_s(n), b_s=v_s(m)$.

Let $A$ be the simultaneous image of $G_\mathbb Q$ at the finitely many Tate slots dividing $n$, and $B$ the image of $G_{F'}$. Then $[A:B]\mid [F':\mathbb Q]$, and $B$ preserves each target lattice and fixes its specified subgroup. Let $R$ be the product of exceptional $p>37$ dividing $n$ and let $\pi$ project to the complementary slots. For each $p\mid R$, choose the good field $K$ from §1. Its inertia acts trivially on every $T_\ell E,\ \ell\ne p$, by good reduction. Thus its image $I^{(p)}$ is supported in the single $p$-slot and lies in $\ker\pi$. This is an assertion about the adelic representation of the original rational curve. It holds simultaneously for embeddings of all the finitely many decomposition groups, without any disjointness hypothesis on division fields. Their projected product is an actual direct product in $\ker\pi$.

The index $[\ker\pi:\ker\pi\cap B]$ is at least the index of the intersection with $B$ inside $\prod_{p\mid R} I^{(p)}$. Every component of this last intersection must preserve the corresponding lattice and fix its $W$, since an element of $B$ does. Thus (3) and $e(K)=12$ give

$$
         [\ker\pi:\ker\pi\cap B]\ \ge\
                  \prod_{p\mid R}\frac{(1-p^{-1})p^{a_p+b_p}}{12}.      \tag{4}

$$
Here an inequality of indices suffices for the possibly nonnormal pure inertia groups.

For the complementary slots, the independent special-linear group result in §4.2 of [the torsion growth proof over all singular moduli](R2119-the-torsion-growth-gap-over-all-singular-moduli.md) applies to $G_{\mathbb Q}''$. More explicitly its projection contains the product of the full $\mathrm{SL}_2(\mathbb Z_s)$ at the surjective primes $s>37$ and fixed-depth special-linear congruence subgroups at the finitely many primes $s\le37$. At the large primes one lifts residual $\mathrm{SL}_2$ by the unipotent-power argument and uses its distinct nonabelian simple quotients. At fixed small primes one uses Arai and kills all the small residual groups jointly; their pro-$s$ kernels then split as a product. The large perfect factors have no finite simple quotient in common with this small group. All these groups lie in $\pi A$. On a target lattice obtained by any element of $\mathrm{GL}_2(\mathbb Q_s)$, fixing the marked subgroup of type $(p^{a_p},p^{b_p})$, with $p=s$, costs in this special-linear group an index at least $(1-s^{-2})s^{2a_s+b_s}$ up to a fixed small-prime factor. Indeed the pointwise stabilizer on the standard lattice has that index by counting primitive vectors and then upper unipotents. Its conjugate has the same $\mathrm{SL}_2(\mathbb Q_s)$-Haar volume, and intersecting it with the source compact subgroup cannot increase this volume. These product indices give

$$
                   [\pi A:\pi B]\gg n_0^2m_0,                           \tag{5}

$$
where the subscript 0 denotes the part supported away from $R$. The product $\prod_s(1-s^{-2})$ has an absolute positive lower bound.

The exact index identity for $\pi$ multiplies (4) by (5). Since $n_0^2m_0\ge n_0m_0$, it follows that

$$
  2[F:\mathbb Q]\ \gg\ \frac{mn}{12^{\omega(R)}}\prod_{p\mid R}(1-p^{-1}).             \tag{6}

$$
For every $\eta>0$, $\prod_{p\mid R}12/(1-p^{-1})\ll_\eta R^\eta$ by comparing prime by prime outside a fixed finite set; $R\le mn$. Taking $\eta$ sufficiently small proves (1) for non-CM curves. For CM curves the bound follows directly from the stronger $\ll d\log\log(3d)$ theorem of Clark and Pollack. Thus (1) applies to the entire family $\mathcal I_\mathbb Q$.

## 3. The precise remaining growth test

Suppose first that every exceptional prime for every non-CM rational curve is bounded by a fixed $B_0\ge37$. Use the special-linear product from (5) with this fixed cutoff at every prime level of $n$. Its proof uses $G_{\mathbb Q}''$, which fixes $\mathbb Q(\mu_m)$. As $\mu_m\subset F$ by the Weil pairing, the same estimate gives

$$
              2[F:\mathbb Q]\gg_{B_0}\varphi(m)n^2m.

$$
The standard totient lower bound $\varphi(m)\gg m/\log\log(3m)$ and $\varphi(m)\le [F:\mathbb Q]$ give $|C(F)_{\rm tors}|\ll_{B_0}\sqrt{[F:\mathbb Q]\log\log(3[F:\mathbb Q])}$. The logarithms may be changed by absolute constants for the smallest degrees. A lower growth exponent of $1/2$ is already obtained from any fixed non-CM rational $E$ by taking $F=\mathbb Q(E[t])$, $[F:\mathbb Q]\le t^4$ and $|E(F)_{\rm tors}|\ge t^2$.

If there are arbitrarily large exceptional primes $p$, choose for each one a witnessing rational $E$. The nonsplit normalizer has order $2(p^2-1)$; over $F=\mathbb Q(E[p])$ there are $p^2$ points of $p$-torsion and $[F:\mathbb Q]\le2(p^2-1)$. This yields lower growth exponent at least one, and (1) gives the matching upper exponent. This proves (2).

In the previous relative-degree theorem the base is the infinite compositum $H$ of all ring class fields, and the two upper exponents are $1/2$ and 2. Here the degree is absolute and the exponents are $1/2$ and 1. The local ramification estimate (3) charges the original good-reduction inertia at each exceptional prime. The full ring class field already contains nontrivial ramified projective layers at such a prime, so (3) on this absolute pure inertia does not give the same bound in relative degree over $H$.

Bourdon and Genao, *Uniform polynomial bounds on torsion from rational geometric isogeny classes*, arXiv:2409.08214v2, Theorems 1 and 2, give respectively $d^{3+\epsilon}$ for torsion size in the whole family and $d^{3/2+\epsilon}$ for rational $j$, with exponent bounds $d^{2+\epsilon}$ and $d^{1+\epsilon}$. Their Theorem 7 studies high-prime orders on a rational source. The simultaneous inertia computation above applies directly on every target lattice. [Primary source, v2 (2025)](https://arxiv.org/html/2409.08214v2)

Bourdon's more recent *On the Finiteness of Isolated $j$-invariants for $X_1(N)$*, arXiv:2608.19354v1 (2026), Theorem 4, already proves the cardinality bound $d^{1+\epsilon}$ and the stronger single-point bound $d^{1/2+\epsilon}$ for non-CM curves with rational $j$. That rational-$j$ cardinality case is therefore an existing input, not a new conclusion here. The assertion of (1) extends the almost-linear cardinality bound to arbitrary target curves throughout the rational geometric isogeny classes. Her Theorem 12 explains the implication from a sufficiently strong uniform single-point bound over all number fields to generalized Serre uniformity; it does not establish such a bound. [Primary source](https://arxiv.org/html/2608.19354v1).

Clark and Pollack, *The truth about torsion in the CM case*, C. R. Math. Acad. Sci. Paris 353 (2015), Theorem 1. [Primary source](https://www.pollack-math.net/truthaboutCM.pdf)

The good-reduction and formal-group arguments use the good model, specialization of isogenies, and the Weierstrass preparation theorem for a height-two one-dimensional formal group. The fixed-prime uniform openness on the rational sources in (5) is Arai, *On uniform lower bound of the Galois images associated to elliptic curves*, Theorem 1.2 (2008). [Primary source](https://www.numdam.org/articles/10.5802/jtnb.614/)