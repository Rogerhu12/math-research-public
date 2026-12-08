# Torsion throughout a rational geometric isogeny class over the field of all singular moduli

**状态：已证明。** 无条件增长上界与两种可能指数均已给出完整论证；尚未证明排除指数2所需的严格次二次上界，因此Serre一致性仍开放。

Let $H$ be the field generated over $\mathbb Q$ by all singular moduli. It is Galois and equals the compositum of the ring class fields of all orders in all imaginary quadratic fields. We use the fixed-field result for the actual nonsplit Cartan layers. In particular the projective $r$-division field of any exceptional non-CM $E/\mathbb Q$, $r>37$, is contained in $H$. The complementary possibility at such a prime is the full group $\mathrm{GL}_2(\mathbb F_r)$.

The sharp degree bounds and the two possible growth exponents are proved in §4. In particular every geometric isogeny class has $\exp C(L)_{\rm tors}\ll_\epsilon D^{1+\epsilon}$ and $|C(L)_{\rm tors}|\ll_\epsilon D^{2+\epsilon}$ uniformly here. The size of this torsion as the class varies distinguishes the two alternatives in Serre's question.

**Integral divisibilities and first bounds.** Fix $\epsilon>0$. For every non-CM elliptic curve $E/\mathbb Q$, every finite extension $L/H$ of relative degree $D$, and every elliptic curve $C/L$ geometrically isogenous to $E$, the torsion subgroup of $C(L)$ is finite. Its exponent $n$ and cardinality satisfy

$$
                n\ll_\epsilon D^{2+\epsilon},\qquad
                |C(L)_{\rm tors}|\ll_\epsilon D^{3+\epsilon}.           \tag{1}

$$
The constants are absolute apart from $\epsilon$. The field $L$ may vary and need not be Galois. There is no bound assumed for the geometric isogeny degree, the height or the conductor. More precisely, there is one $D'\in\{D,2D\}$ for which

$$
    n/\operatorname{rad}(n)\mid 288D',\qquad
    \left(\prod_{r\mid R}\frac{r-1}{(4,r-1)}\right)
              \prod_{\ell\mid S}(\ell^2-1)\mid D'.                     \tag{2}

$$
Here $R$ and $S$ are the coprime squarefree products of the primes $>37$ dividing $n$ at which $E$ has exceptional and full image respectively. Every prime power $r^a\parallel n$, $r>37$, satisfies $r^{a-1}(r-1)/(4,r-1)\mid D'$, including primes of full image. These divisibilities also hold for the order of an arbitrary single torsion point.

## 1. Cyclotomic subfields and an integral scalar

Fix a complex conjugation $c$. For every ring class field of an imaginary quadratic field, its Galois group over $\mathbb Q$ is generalized dihedral. In each such quotient $g^2$ is a rotation and $c$ acts on rotations by inversion. With $[x,y]=xyx^{-1}y^{-1}$, it follows that

$$
                         [c,g^2]g^4\in G_H                             \tag{3}

$$
for every $g\in G_{\mathbb Q}$, simultaneously in all the ring class fields. In particular every abelian quotient of $\operatorname{Gal}(H/\mathbb Q)$ has exponent dividing four. Also this group is metabelian, since it embeds in the product of its generalized dihedral quotients.

Put $U_m=(\mathbb Z/m\mathbb Z)^\times$. The Galois group of $H\cap\mathbb Q(\mu_m)$ is an exponent-four quotient of $U_m$. Thus

$$
  |U_m^4|\mid [H(\mu_m):H],\qquad
  [H(\mu_m):H]\ge\frac{\varphi(m)}{2\cdot4^{\omega(m)}}.              \tag{4}

$$
The factor two allows for the extra cyclic factor at the prime two. For odd $m$ the denominator is at most $\prod_{r\mid m}(4,r-1)$. If $\mu_m\subset H$, the exponent of $U_m$ divides four. This gives $m\mid240$ by checking the prime powers $2^a,3^b,5^c$. We only need containment of the roots of unity in this finite group.

The geometric module $\operatorname{Hom}(E,C)$ is free of rank one, by non-CM and the existence of an isogeny. The sign action of $G_L$ on this module is killed by a field $L'/L$ of degree one or two. Take $D'=[L':H]$. A nonzero isogeny defined over $L'$ identifies the rational Tate modules for $G_{L'}$ for every prime, even at primes dividing its degree. In particular the characteristic polynomials on the two integral Tate modules agree, and a scalar on one acts by precisely that scalar on the other.

Lombardo and Tronto, Theorem 3.16, give the following single-prime input for non-CM $E/\mathbb Q$. For $r>37$ the image on $T_rE$ contains every scalar in $\mathbb Z_r^\times$. At $2$ it contains $1+2^4\mathbb Z_2$, at $3$ it contains $1+3^3\mathbb Z_3$, and for $5\le r\le37$ it contains at least $1+r\mathbb Z_r$. Their proof covers $19$ as well. For each scalar $\lambda$ in the guaranteed subgroup choose a lift $g$ to $G_{\mathbb Q}$ for this one prime. Formula (3) has image $\lambda^4$ on $T_rE$. Consequently the image $A_r$ of $G_H$ contains a central subgroup $Z_r$ consisting of the fourth powers of the guaranteed scalars.

Write $B_r$ for the image of $G_{L'}$ on $T_rE$. Since $Z_r$ is central, the index $[Z_r:Z_r\cap B_r]$ divides $[A_r:B_r]$, which divides $D'$. If $C(L)$ contains a point of exact order $r^a$, every scalar in $Z_r\cap B_r$ is $1\bmod r^a$, by the isogeny and the primitivity of the point. For $r>37$ this proves $r^{a-1}(r-1)/(4,r-1)\mid D'$. For the three fixed-small ranges use the fourth power on the principal units. Its image contains $1+2^6\mathbb Z_2$ at 2, $1+3^3\mathbb Z_3$ at 3, and $1+r\mathbb Z_r$ at $5\le r\le37$. It follows that $r^{a-1}\mid D'$ for all $r\ge5$, that $3^{\max(0,a-3)}\mid D'$, and that $2^{\max(0,a-6)}\mid D'$. Taking the coprime primary parts of $D'$ gives the first assertion of (2). This step does not multiply the possibly overlapping factors $r-1$ from different primes.

Finiteness already follows. Every prime $r>37$ occurring satisfies $r-1\le4D'$, and at each possible prime the exponent is bounded in terms of $D'$. The whole group lies in the torsion of a fixed finite level. In particular it has an element of order equal to its exponent.

## 2. The cost of the distinct residual primes

Choose $P\in C(L)$ of order $n$. For $r\mid R$, the fixed-field theorem puts $\mathbb Q(\mathbb P E[r])$ inside $H$, so every element of $G_{L'}$ acts on $E[r]$ as a scalar $\lambda$. On $C[r]$ its characteristic polynomial has the root 1 because it fixes the point of order $r$ obtained from $P$. The same polynomial on $E[r]$ is $(X-\lambda)^2$, hence $\lambda=1$. Thus $E[r]$ itself is rational over $L'$. In particular $H(\mu_R)\subset L'$, and its relative degree is a multiple of the first product in the second part of (2), by (4).

For $\ell\mid S$ consider the simultaneous residual images at all such primes. The closed second derived subgroup $G_{\mathbb Q}''$ fixes $H(\mu_R)$. Its projection at each $\ell\mid S$ is $\mathrm{SL}_2(\mathbb F_\ell)$, since the commutator of the full group is this perfect subgroup. Its simultaneous image is precisely

$$
                    \mathcal S=\prod_{\ell\mid S}\mathrm{SL}_2(\mathbb F_\ell).

$$
Indeed each factor is perfect and its only nontrivial simple quotient is $\mathrm{PSL}_2(\mathbb F_\ell)$. Their orders are distinct. Goursat's lemma applied inductively rules out every proper subdirect product, since every nontrivial common finite quotient has a simple quotient and a nonabelian simple quotient of a direct product factors through one factor. The group $\mathcal S$ is normal in the ambient product of general linear groups. In particular it is normal in the image $A$ of $G_{H(\mu_R)}$.

Let $B$ be the simultaneous image of $G_{L'}$, and $U=\mathcal S\cap B$. Each element in the projection of $U$ at $\ell$ has determinant one and has eigenvalue one by the characteristic-polynomial comparison with $C[\ell]$. Thus every such element is unipotent. The projection is an $\ell$-group by Cauchy's theorem, of order dividing $\ell$ by the order of $\mathrm{SL}_2(\mathbb F_\ell)$. Hence $|U|$ divides $\prod_{\ell\mid S}\ell$. Therefore $[\mathcal S:U]$ is a multiple of $\prod_{\ell\mid S}(\ell^2-1)$. Normality of $\mathcal S$ implies this index divides $[A:B]$, which divides $[L':H(\mu_R)]$. Multiplying this relative cost by the preceding cyclotomic degree proves the second assertion of (2).

For each $0<\eta<1$, the elementary product bound

$$
            \varphi(m)/(2\cdot4^{\omega(m)})\gg_\eta m^{1-\eta}

$$
follows because $q^\eta(1-1/q)\ge4$ away from a fixed finite set of primes. Also $\prod_{\ell\mid S}(\ell^2-1)\ge S^2/\zeta(2)$. Consequently (2) gives $D'\gg_\eta R^{1-\eta}S^2$. Multiplying $RS$ by at most the product of the primes up to 37 bounds $\operatorname{rad}(n)$. Taking $\eta$ small in terms of $\epsilon$ gives $\operatorname{rad}(n)\ll_\epsilon D^{1+\epsilon}$, hence the asserted exponent bound. Write $C(L)_{\rm tors}\cong\mathbb Z/m\oplus\mathbb Z/n$ with $m\mid n$. The full $m$-torsion is defined over $L$, so the Weil pairing gives $\mu_m\subset L$. Formula (4) gives $m\ll_\epsilon D^{1+\epsilon}$. Dividing the requested $\epsilon$ between the two bounds proves (1).

For example over $H$ itself no such $C$ has a torsion prime $>37$, $m\mid240$, and

$$
                      n\mid 2^7\,3^3\!\!\prod_{5\le\ell\le37,\ \ell\ {\rm prime}}\ell .

$$
These are uniform upper divisibilities. They are not asserted to be sharp.

## 3. The degree of a generator of an actual cyclic kernel

Let $N$ have only prime divisors $>37$, and suppose each of its prime-power levels is an actual nonsplit Cartan layer of $E/\mathbb Q$. The full projective division extension at each of these levels lies in $H$, by the ring class field theorem for the original levels. Therefore $G_H$ acts as scalars on $E[N]$, prime by prime and hence modulo $N$. For a primitive point $Q$ of order $N$, a scalar fixing $Q$ is the identity, so

$$
    H(Q)=H(E[N]),\qquad
    \prod_{r^a\parallel N}\frac{r^{a-1}(r-1)}{(4,r-1)}
                            \ \mid\ [H(Q):H].                          \tag{5}

$$
Here the second assertion follows from the Weil pairing and (4), with the exact fourth-power order in the odd unit group. Every cyclic line at this level is already stable over $H$. The lower bound (5) applies to the choice of a generator. It explains precisely how arbitrarily large stable levels, if they occur, are compatible with (1). A bound for these stable levels as $E$ varies remains open.


## 4. The sharp growth alternative

Write $T(d)$ for the supremum of $|C(L)_{\rm tors}|$ under the hypotheses of the theorem with $[L:H]\le d$. The supremum is a finite integer by (1). One has unconditionally

$$
       \exp C(L)_{\rm tors}\ll_\epsilon D^{1+\epsilon},\qquad
       T(d)\ll_\epsilon d^{2+\epsilon}.                                \tag{6}

$$
There are precisely two possibilities for the upper growth exponent:

$$
  \limsup_{d\to\infty}\frac{\log T(d)}{\log d}
    =
    \begin{cases}
      1/2,&\text{if the exceptional primes of all non-CM rational curves are bounded},\\
      2,&\text{if those primes are unbounded}.
    \end{cases}                                                         \tag{7}

$$
Thus any uniform bound $T(d)\ll d^{2-\delta}$ with fixed $\delta>0$ would imply Serre uniformity over $\mathbb Q$. The unconditional estimate (6) and the two attainable end exponents have different inputs. We give their details.

### 4.1. A pure principal scalar at an exceptional prime

Let $p>37$ be exceptional for $E$. At $p$, $E$ is potentially good. Indeed in the potentially multiplicative case the Tate curve description gives inertial eigenvalues $\varepsilon \bar\chi_p,\varepsilon$, with $\varepsilon$ quadratic and $\bar\chi_p$ surjective on inertia. Choosing $\bar\chi_p\ne\pm1$ gives distinct split eigenvalues and nonzero trace. Such a matrix is neither in a nonsplit Cartan nor in its exterior coset, whose matrices have trace zero. Because $E$ is potentially good, inertia on each $T_\ell E$, $\ell\ne p$, acts through the finite automorphism group of the good special fiber, of order dividing 24. Hence wild inertia at $p$ acts trivially at every such slot. At its own residual slot the image has order prime to $p$, since it is contained in the nonsplit normalizer.

Choose an element of wild inertia whose cyclotomic character is $1+p$, possible by total wild ramification of the principal cyclotomic tower after its tame first layer. Its adelic image $u$ is supported only at $p$, has determinant $1+p$ there, and is congruent to $I+pA\bmod p^2$ with $\operatorname{tr}A=1$ in $\mathbb F_p$. Let $U$ be the closed normal subgroup generated by all its conjugates in the adelic image. This is a pro-$p$ group supported only at $p$ and contained in the first principal congruence group. Its grade modulo $p^2$ is a vector space stable under the residual image $\Gamma$.

The centralizer of $\Gamma$ in $\operatorname{Mat}_2(\mathbb F_p)$ is the scalar algebra. Complex conjugation is a genuine exterior element, having distinct eigenvalues $1,-1$, and there is a nonscalar rotation. Otherwise the image would be generated by scalars and one involution, contradicting irreducibility at $p>37$. A nonscalar rotation generates the unramified quadratic algebra modulo $p$, and the exterior element acts on it by its nontrivial automorphism. Averaging all conjugates of $A$ over the prime-to-$p$ group $\Gamma$ therefore gives the scalar $I/2$. This scalar belongs to the actual first grade of $U$.

In the $p$-adic image, lift $\Gamma$ to a finite subgroup $\Sigma$ by Schur–Zassenhaus for a normal pro-$p$ kernel and a finite prime-to-$p$ quotient. This follows also by applying finite Schur–Zassenhaus in the successive finite congruence quotients and compactness. The $p$-adic projection identifies $U$ with a subgroup normalized by $\Sigma$, since $U$ has no other nontrivial component. The $\Sigma$-fixed subgroup of $U$ maps onto the fixed subgroup in its first grade: given an invariant coset modulo the next congruence kernel $V$, conjugating $\Sigma$ by a representative gives another complement to $V$ in $V\rtimes\Sigma$. Such complements are conjugate by $V$, first in each finite congruence quotient and then by compactness. The coset thus contains a $\Sigma$-fixed representative. Any integral matrix commuting with $\Sigma$ is scalar, by reducing modulo $p$, subtracting a scalar and dividing by $p$ repeatedly. We have found a genuine scalar in $U$ with first coefficient $1/2$; it topologically generates the principal scalar group $1+p\mathbb Z_p$. All its other adelic components are the identity. Applying (3) to lifts of these scalar elements puts their fourth powers in $G_H$, retaining every principal scalar as $p$ is odd. They also fix $\mu_R$ for every squarefree $R$, by their adelic determinants. Consequently $G_{H(\mu_R)}$ contains in its adelic image an independent pure principal scalar group for every exceptional $p\mid R$. Here and below $R$ in (2) is squarefree.

### 4.2. Independent integral special-linear groups

Fix a cutoff $B\ge37$, and call all primes at most $B$ small in this paragraph. Among primes $s>B$ choose any finite set of full residual primes. If $\Omega$ is the compositum of $H$ and any cyclotomic field, then on the product of these and the small Tate modules the image of $G_\Omega$ contains the product of $\mathrm{SL}_2(\mathbb Z_s)$ at the chosen full primes and principal special-linear congruence subgroups $K_\ell(b_\ell)$ at the small primes. The integers $b_\ell$ depend only on $B$; the tuple of curves and the chosen full primes are unrestricted. Here $K_\ell(b)$ denotes determinant one matrices congruent to the identity modulo $\ell^b$.

To see this, use the closed second derived group $G_{\mathbb Q}''$, which fixes $\Omega$. At every full prime $s>B$ its image modulo $s$ is $\mathrm{SL}_2(\mathbb F_s)$. A closed subgroup of $\mathrm{SL}_2(\mathbb Z_s)$ surjecting modulo $s\ge5$ is the full group. For completeness a lift of $I+N$, $N=E_{12}$, raised to $s$ gives $I+sN\bmod s^2$. In the expansion of the error term for a lift $I+N+sA$, the sums of the powers $i^j,\ 0\le j\le2$, over $\mathbb F_s$ vanish. Conjugating $N$ by the residual group spans $\mathfrak{sl}_2(\mathbb F_s)$, and $s$-th powers carry a full grade to the next full grade. Successive lifting proves the claim. It also proves that $\mathrm{SL}_2(\mathbb Z_s)$ is topologically perfect. Its only nontrivial finite simple quotient is $\mathrm{PSL}_2(\mathbb F_s)$, since the first congruence kernel is pro-$s$. Thus the full slots form a direct product by the same common-quotient argument as in §2, applied to finite continuous quotients.

For each fixed small $\ell$ Arai's uniform open-image theorem supplies some principal general-linear congruence subgroup in the $\ell$-adic image, uniformly in non-CM $E/\mathbb Q$. In particular the second derived image contains a principal special-linear congruence subgroup uniformly. Here are explicit group steps establishing this last implication, also in residue characteristic two. Write $U(x)$, $V(x)$ for upper and lower elementary unipotents. Starting with the principal general-linear group of depth $t\ge2$, commutators of $\operatorname{diag}(1+\ell^t,1)$ with $U(x),V(x)$, $x\in\ell^t\mathbb Z_\ell$, yield all upper and lower unipotents of depth $2t$ in the first derived group. A group containing both unipotent subgroups of depth $e$ contains every diagonal $\operatorname{diag}(v,v^{-1})$ with $v\in1+\ell^{2e}\mathbb Z_\ell$, by the Gauss decomposition of $U(x)V(y)$ with $v=1+xy$. It also contains $K_\ell(2e)$ by Gauss decomposition at a unit upper-left entry. Commuting $\operatorname{diag}(1+\ell^{2e},(1+\ell^{2e})^{-1})$ with the two unipotent subgroups now gives both unipotent subgroups of depth $3e+v_\ell(2)$, using $e\ge2$. The same decomposition again gives a fixed principal special-linear group in the second derived image.

Intersect $G_{\mathbb Q}''$ with the common kernels of the small residual representations. The quotient has order dividing the fixed integer $\prod_{\ell\le B}|\mathrm{GL}_2(\mathbb F_\ell)|$, whose prime divisors are all at most $B$. Its loss at small slots is bounded uniformly: taking powers by that integer of the two fixed-depth unipotent subgroups just constructed preserves two fixed-depth unipotent subgroups in the restricted images, and the preceding Gauss decomposition yields $K_\ell(b_\ell)$. At the chosen large slots the images remain the full product, since a proper normal subgroup of finite index there gives a nontrivial finite simple quotient divisible by some $s>B$. The remaining joint small image is a subgroup of a product of pro-$\ell$ groups for distinct $\ell$, hence is the product of its projections by coprime finite-quotient orders. It has no common nontrivial finite quotient with the large perfect product. Goursat and passage to finite quotients again give independence of the small and large portions. This proves the assertion about the projection of $G_\Omega$; no independence with the exceptional slots is assumed.

### 4.3. The index on an arbitrary isogenous lattice

In a local rational Tate space identify the source lattice with $\Lambda=\mathbb Z_s^2$. The image of the target Tate lattice under the rational isogeny identification can be any commensurable lattice. If the prescribed target torsion has invariant factors $s^b,s^a$, $0\le b\le a,\ a\ge1$, a rational change of basis $g\in\mathrm{GL}_2(\mathbb Q_s)$ identifies its stabilizer in determinant one, preserving the lattice and fixing this finite group pointwise, with $gK'g^{-1}$. Here $K'\subset K=\mathrm{SL}_2(\mathbb Z_s)$ is the analogous stabilizer in standard elementary-divisor coordinates. Its index in $K$ is

$$
                          [K:K']=(1-s^{-2})s^{2a+b}.                  \tag{8}

$$
There are $(1-s^{-2})s^{2a}$ primitive vectors modulo $s^a$, forming one orbit. After fixing the first such vector $e_1$, the remaining action modulo $s^a$ is all upper unipotents. Fixing $s^{a-b}e_2$ requires their upper parameter to vanish modulo $s^b$, which gives the extra factor $s^b$. Smith normal form also covers $b=0$.

Conjugation by $g$ preserves Haar measure on $\mathrm{SL}_2(\mathbb Q_s)$. For example, conjugation has determinant one on the trace-zero tangent space, as follows on a diagonal matrix from the two inverse root weights, or on all matrices by cancellation of the scalar summand. The invariant differential gives the same measure. With $K$ of measure one, $K\cap gK'g^{-1}$ has measure at most $[K:K']^{-1}$. Intersecting a fixed $K_s(b_s)$ instead of $K$ loses at most the constant $[K:K_s(b_s)]$. Thus (8), multiplied over the full and small slots of §4.2, bounds below the index required to preserve all the target lattices and fix their prescribed points. Over the full primes the factors $1-s^{-2}$ have product at least $1/\zeta(2)$.

### 4.4. Assembling the degree and proving both alternatives

Unconditionally use $B=37$, set $R$ as in (2), and take $\Omega=H(\mu_R)\subset L'$. Write $n_0,m_0$ for the parts of $n,m$ away from $R$, and $n_R=n/n_0$. In the finite product of Tate slots under consideration let $A,B'$ be the images of $G_\Omega,G_{L'}$. The product $P_R$ of the pure principal scalar subgroups at $r\mid R$ is a central subgroup of $A$, by §4.1. Fixing an $r^{a_r}$-point on the target forces its scalar to be $1\bmod r^{a_r}$. Hence $[P_R:P_R\cap B']\ge\prod_{r\mid R}r^{a_r-1}$. The quotient cost $[A:P_RB']$ is at least the index after projecting to the remaining small and full slots, since $P_R$ is trivial on those slots. By §§4.2–4.3 that index is $\gg n_0^2m_0$. Multiplication and the cyclotomic degree (4) give

$$
 D'\gg n_0^2m_0\prod_{r^{a_r}\parallel n_R}
               \frac{r^{a_r-1}(r-1)}{(4,r-1)}
       \gg_\eta n_0^2m_0\,n_R^{\,1-\eta} .

$$
Empty sets contribute one. This proves $n\ll_\epsilon D^{1+\epsilon}$. Using $m\le n$ and reducing $\epsilon$ gives (6).

If the exceptional primes are uniformly bounded, choose a fixed $B$ above their bound. In this case all primes above $B$ occurring in $n$ are full. Take $\Omega=H(\mu_m)$, contained in $L$ by the Weil pairing. The arguments of §§4.2–4.3 now give

$$
         2D\ \ge D'\gg_B n^2m\,[H(\mu_m):H]
              \gg_{B,\eta} n^2m^{2-\eta}\ \ge (nm)^{2-\eta}.

$$
Consequently $T(d)\ll_\epsilon d^{1/2+\epsilon}$, with constants allowed to depend on the uniform cutoff in this implication. In the other direction take any fixed non-CM $E/\mathbb Q$ and $L=H(E[t])$. Its relative degree is at most $|\mathrm{GL}_2(\mathbb Z/t)|\le t^4$, and $|E(L)_{\rm tors}|\ge t^2$. Thus the upper exponent is always at least $1/2$.

If the exceptional primes are unbounded, for each such $p$ choose a witnessing $E$. By the projective field theorem $G_H$ acts as scalars on $E[p]$, so $[H(E[p]):H]\le p-1$. Taking $C=E$ gives $T(p-1)\ge p^2$ for an unbounded sequence. This proves the second line of (7) and completes the dichotomy. The growth estimate which would select between the two lines has not been proved.

The fixed-prime uniform result used in §4.2 is Keisuke Arai, *On uniform lower bound of the Galois images associated to elliptic curves*, Journal de Théorie des Nombres de Bordeaux 20 (2008), Theorems 1.2–1.3. It is applied to the source curves over $\mathbb Q$. [Arai (2008)](https://www.numdam.org/articles/10.5802/jtnb.614/)

## Sources and scope

Daniels, Lozano-Robledo, Najman and Sutherland, *Torsion subgroups of rational elliptic curves over the compositum of all cubic fields*, Mathematics of Computation 87 (2018), Theorem 4.1, prove uniformity for curves defined over $\mathbb Q$ over one possibly infinite Galois extension having finitely many roots of unity. It already applies to $E(H)$ by (4). Here the model $C$ can be any geometric isogeny target defined over $L$; the estimates control its torsion in terms of relative degree over the infinite field $H$. [Theorem 4.1 and proof](https://arxiv.org/pdf/1509.00528#page=8)

Lombardo and Tronto, *Some uniform bounds for elliptic curves over $\mathbb Q$*, Pacific Journal of Mathematics 320 (2022), Theorem 3.16 and its proof, supply the uniform local scalar subgroups. [Published article](https://doi.org/10.2140/pjm.2022.320.133); [author preprint, Theorem 3.16 and proof](https://arxiv.org/pdf/2106.09950#page=12)

For the inclusion of each full projective Cartan layer in $H$, use the original fixed-field theorem in this project, [R2119, whole Hecke orbits and singular moduli](R2119-the-whole-hecke-orbit-in-the-field-generated-by-all-singular-moduli.md), initially published at commit d18dc4942d59a406f95cc09ac8c89b4ed13b291a. The degrees in (1) are measured over $H$. Results for isogeny classes over finite absolute-degree number fields use a different degree parameter.
