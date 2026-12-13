# R3170 — A finite-index subgroup of the rational Mordell–Weil group consists of actual norms from every mixed flag field at a positive density of ordinary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-finite-index-subgroup-of-the-rational-mordell-weil-group-consists-of-actual-norms-from-every-mixed-flag-field-at-a-positive-density-of-ordinary-primes.md)。以下保留全部证明正文。

# A finite-index subgroup of the rational Mordell–Weil group consists of actual norms from every mixed flag field at a positive density of ordinary primes

Fix $E:y^2=x^3+225$ over $\mathbf Q$, and put $K=\mathbf Q(\sqrt{-3})$. There exist a fixed number field $F$, a fixed non-CM elliptic curve $B/F$ with cyclic old marking, an integer $m>0$, and a set $\mathcal P$ of positive natural density among rational primes, all ordinary split primes of $E$, with the following property. For every $p\in\mathcal P$ choose any compatible ray of cyclic subgroups $C_{p^b}$ in $B[p^\infty]$. If $n=\prod p^{b_p}$ is supported on $\mathcal P$, set $C_n=\sum_{p\mid n}C_{p^{b_p}}$, and form the generally non-Galois union
$$
                 \mathcal F=\bigcup_{n} F(C_n).
$$
Then for **every** finite field $\mathbf Q\subset L\subset\mathcal F$ one has
$$
                       mE(\mathbf Q)\subseteq\operatorname{Tr}_{L/\mathbf Q} E(L).           \tag{1}
$$
The same $m$ works for all depths, sets of primes, directions and intermediate fields. These are traces of actual algebraic points. In particular two independent original rational point directions survive. For any $p\nmid m$, the rational Mordell–Weil Kummer classes modulo every $p^h$ are corestrictions of genuine point classes over every such $L$.

The [fixed native CM tower construction](../notes/2026-12-13-exponent-three-old-fields-with-common-integral-point-norms-at-every-split-study-prime-and-descent-to-all-real-reflection-fields.md) realizes simultaneous norms over an old field, with zero trace therefrom to $\mathbf Q$. Here the auxiliary isogeny tree comes from one non-CM elliptic curve, selected so that its initial modular images have prescribed rational traces. The [earlier projective Hecke-derivative argument](../notes/2026-12-12-primitive-first-hecke-derivatives-and-high-order-usual-selmer-classes-over-prime-to-study-degree-fields.md) uses non-CM primes and trace-zero derivatives for a fixed study characteristic. Formula (1) uses undifferentiated, integral points at the moving study primes.

## One starting point for the whole rational lattice

Choose $P_1,\ldots,P_r$ giving a basis modulo torsion of $E(\mathbf Q)$. Let $N$ be the conductor and $f:X_0(N)\to E$ a rational Hecke-equivariant modular parametrization normalized at infinity. Fix a prime $l\nmid N$ and take $X=X_0(Nl^{r-1})$. The $r$ old degeneracy maps followed by $f$ are denoted $f_1,\ldots,f_r$. All send infinity to zero. Their invariant differential pullbacks are nonzero multiples of $f_E(l^iz)d(l^iz)$, $0\le i<r$, where $f_E$ is the normalized newform. Their distinct leading Fourier powers imply independence. Thus $J_X\to E^r$ is surjective. Poincaré complete reducibility over $\mathbf Q$ gives a map $E^r\to J_X$ whose composition is multiplication by one integer $m>0$. We may multiply $m$ to kill $E(\mathbf Q)_{\rm tors}$. In particular some $Y\in J_X(\mathbf Q)$ maps to $(mP_1,\ldots,mP_r)$.

Since $X$ has its rational cusp, $Y$ is a rational degree-zero line-bundle class. For fixed $d\ge2g(X)+1$, consider the complete linear system of $Y+d[\infty]$. The universal hyperplane incidence family is geometrically integral (a projective bundle over $X$) and is generically finite separable of degree $d$ over that system. Hilbert irreducibility gives a rational hyperplane section which is a single reduced closed point $x$ of degree $d$. It may be chosen noncuspidal and non-CM: there are only finitely many CM $j$-invariants of bounded degree, by the imaginary quadratic class-number theorem and the order class-number formula, and $X\to X(1)$ is finite. Omit the finitely many proper linear conditions of passing through those points. Set $F=\mathbf Q(x)$, $Q_i=f_i(x)$. Linear equivalence of the section gives honest equalities
$$
                         \operatorname{Tr}_{F/\mathbf Q}Q_i=mP_i.                         \tag{2}
$$
Choose a model $B/F$ for the $j$-invariant of $x$. The old cyclic marking descends to this model: $j\ne0,1728$ and both possible automorphisms preserve each cyclic subgroup. Twisting the model acts on torsion by scalars and does not affect the fields of subgroups. By [Serre's open-image theorem](https://doi.org/10.1007/BF01405086), outside a fixed finite set of primes the full simultaneous action on their Tate modules is the product of the $\mathrm{GL}_2(\mathbf Z_p)$. Indeed an open adelic image contains a principal congruence subgroup. Exclude also the old level and the bad primes of $E$.

## Integral scalar for one prime and every depth

Write $a=a_p(E)$. The orbit at distance $b\ge1$ on the cyclic $p$-isogeny tree consists of all primitive cyclic groups of order $p^b$, so $[F(C_{p^b}):F]=d_b=(p+1)p^{b-1}$, and put $d_0=1$. The point $Q_{b,i}$ is the $f_i$-image of $B/C_{p^b}$ with the transported old marking, and $Q_{0,i}=Q_i$. On the sphere at radius $b$ its total trace is $S_bQ_i$, where
$$
 S_0=1,\quad S_1=a,\quad S_2=a^2-(p+1),\quad
 S_b=aS_{b-1}-pS_{b-2}\quad(b\ge3).                                      \tag{3}
$$
In fact the sum over all $p+1$ neighbors is multiplication by $a$. The normalized Hecke parametrization gives this identity on points because the correspondence sends the cusp at infinity to $(p+1)[\infty]$. At radius one the backward neighbor is the root, counted $p+1$ times when summing over that radius. At every subsequent step each inward sphere point occurs $p$ times. This proves (3), with the correct endpoint coefficient.

The traces from the fixed depth-$b$ field of points from the chosen path through its ancestors, including the root, are consequently the following multiples of $Q_i$:
$$
                        d_b,\quad p^{b-j} S_j\quad(1\le j\le b).                       \tag{4}
$$
Let $G_b$ be their positive integer gcd. Its prime-to-$p$ part is precisely $g_p=\gcd(a,p+1)$. The root and the first ancestor already give this upper bound away from $p$, and (3) proves $g_p\mid S_j$ for $j\ge1$. For primes $p\ge7$ of good reduction the full answer is
$$
 G_b=
 \begin{cases}
 g_p & p\nmid a,\ a\not\equiv\pm1\bmod p,\\
 1 & a=\pm1,\ b=1,\\
 p & a=\pm1,\ b\ge2,\\
 (p+1)p^{\lfloor(b-1)/2\rfloor} & a=0.
 \end{cases}                                                                  \tag{5}
$$
Hasse's bound ensures $p\mid a$ means $a=0$ and $a\equiv\pm1\bmod p$ means $a=\pm1$. In the first case, $S_b\equiv a^{b-2}(a^2-1)\bmod p$ for $b\ge2$, and $S_1=a$ is a unit. For $a=\pm1$ one has $S_2=-p$ and $S_3=-2ap$; the recurrence gives $S_b/p\equiv-2a^{b-2}\bmod p$ for $b\ge3$ (for the step $b=4$, $S_2\equiv0\bmod p$). This gives valuation one at all these depths. For $a=0$, all odd $S_j$ vanish and $S_{2k}=-(p+1)(-p)^{k-1}$ for $k\ge1$, giving the last line, including $b=1$. Thus (5) is exact for the coefficients (4), with no claim to exhaust traces of other points. Integral Bézout coefficients independent of $i$ yield $G_bQ_i$ as an actual trace to $F$.

## A positive-density set with scalar one at every depth

Let $\mathcal P$ comprise the ordinary split primes outside the fixed exclusions, with $\gcd(a_p,p+1)=1$ and $a_p\ne\pm1$. It has positive natural density. We give the tail argument because bare Chebotarev for each finite group does not justify the infinite sieve.

For split $p$ of good reduction the CM Frobenius is generated by an Eisenstein prime element $\pi$ with $\operatorname{Tr}_{K/\mathbf Q}\pi=a_p$ and $\mathrm N\pi=p$. For odd $\ell\ne3,p$, simultaneous divisibility $\ell\mid a_p,p+1$ says that $\pi$ has trace zero and norm $-1$ modulo $\ell$, hence square one. For inert $\ell$ this is impossible because $\pm1$ have nonzero trace. For split $\ell$ it requires exactly the two residues $(1,-1),(-1,1)$ in the two factors. The ramified $\ell=3$ cannot divide $p+1$. The prime $\ell=p$ never divides $p+1$.

The CM open image over $K$ in $(\widehat{\mathcal O}_K)^\times$ contains all factors jointly outside some fixed finite set $S$; enlarge $S$ to contain $2,3$ and all old exclusions. The finite avoidance conditions at $\ell\in S$ have positive relative density among split primes. To see this, require $p\equiv1\bmod \ell$ for each odd $\ell\in S$, and a nontrivial Frobenius on $E[2]$ over $K$. The 2-division field is $K(\sqrt[3]{15})$, a cyclic cubic extension of $K$ whose Galois group over $\mathbf Q$ is $S_3$. Its intersection with any cyclotomic field containing $K$ is precisely $K$, since the maximal abelian quotient over $\mathbf Q$ has order two. Thus these simultaneous conditions are possible by Chebotarev. The nontrivial 3-cycle has odd trace on $E[2]$. For every split $\ell\notin S$, independence of the full CM factors gives the conditional good proportion $1-2/(\ell-1)^2$. Their infinite product is positive. These residue conditions can be counted over $K$; primes above inert rational primes contribute zero density there and the two choices above split $p$ have the same goodness.

For clarity, the upper density lost to some $\ell>Y$ tends to zero. For $Y<\ell\le X^{1/4}$ the [Hinz–Lodemann ray-class Brun–Titchmarsh theorem, Theorem 4](https://doi.org/10.1007/BF01301691), in the class-number-one prime-element form of [Pollack, Lemma 2.5](https://www.pollack-math.net/titchmarsh-final.pdf), bounds the number of prime elements in each of the two required residue classes by
$$
                          \ll_K \frac{X}{(\ell-1)^2\log X}.
$$
Indeed the modulus has norm $\ell^2\le\sqrt X$. The restriction that the chosen generator be the CM Frobenius only decreases the bound. For $\ell>X^{1/4}$ use the lattice in the complex plane: each residue class contains $O_K(X/\ell^2+\sqrt X/\ell+1)$ elements of norm at most $X$. Since $a_p\ne0$ at a good split prime, every relevant $\ell$ is at most $2\sqrt X$. Summing even over integers here gives $O_K(X^{3/4}+\sqrt X\log X)=o(X/\log X)$. The small-modulus tail divided by $X/\log X$ is $O_K(\sum_{\ell>Y}(\ell-1)^{-2})$. Finally $\operatorname{Tr}\pi=\pm1$ gives two straight lines in the Eisenstein lattice, containing $O(\sqrt X)$ elements of norm at most $X$. This proves the claimed natural density and positivity.

## Mixed conductor and trace to every finite subfield

For fixed $n=\prod p^{b_p}$ as above the finite cyclic subgroups of distinct prime-power orders are independent under Galois over $F$. Consequently the conjugates of the tuple of cyclic groups constitute the Cartesian product of the respective spheres. For $0\le j_p\le b_p$, apply $f_i$ to the quotient of $B$ by $\sum_{p\mid n} C_{p^{j_p}}$, viewed in $E(F(C_n))$. Its trace to $F$ is
$$
        \left(\prod_{j_p=0}d_{b_p}\right)
        \left(\prod_{j_p>0}p^{b_p-j_p}S_{j_p}(a_p,p)\right)Q_i.                   \tag{6}
$$
Indeed quotient by the prime-power subgroups commutes. For each coordinate the sphere trace acts on the same Hecke eigenmap; summing one coordinate at a time proves the product. Multiplicities of earlier ancestors are exactly those in (4). This step uses the actual simultaneous Hecke images; coprimality of the field degrees $d_{b_p}$ is unnecessary and generally false.

For each $p\mid n$ take integral Bézout coefficients for (4), yielding 1 by (5) and the selection of $\mathcal P$. Expand the product of these identities against (6). It gives one integral combination of actual mixed quotient points with trace $Q_i$ to $F$. Equation (2) gives its trace $mP_i$ to $\mathbf Q$. Every finite subfield of the directed union lies in some $F(C_n)$, so transitivity gives (1) even when it does not contain $F$. The Kummer assertion follows from functoriality of corestriction and invertibility of $m$ modulo $p^h$.

The point preimages provided by (1) may vary with the finite field. The flag extensions over $F$ have open projective linear monodromy in their Galois closures, unlike the original anticyclotomic $\mathbf Z_p$-extensions. The argument gives no upper bound on the usual primary Tate–Shafarevich group.
