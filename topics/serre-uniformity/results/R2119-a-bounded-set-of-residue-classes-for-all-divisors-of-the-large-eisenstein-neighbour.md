# A bounded set of residue classes for all divisors of the large Eisenstein neighbour

In the [four original CM reconstructions](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md), take $d=19,43,67,163$, $M_d:y^2=x^3+(3d)^3$, the distinguished free generator $G=G_d$, and primes $r>3,p>37$ with $B_r=Z^p>1$, where $B_r^2=\operatorname{den}x([r]G)$. Thus $p$ is inert in $k=\mathbf Q(\sqrt{-d})$ and the reconstructed $F_r[p]$ is identified with the fixed $A_d[p]$. Write $\mathcal O=\mathbf Z[\zeta]$, $\zeta^2+\zeta+1=0$, $\pi=1+2\zeta$. Use

$$
 \delta=\pm1,\quad \delta\equiv r\bmod3,\qquad
 \beta=(r-\delta\zeta)/\pi,\qquad V_r=N\beta=(r^2+\delta r+1)/3,\quad
 t=\operatorname{ord}(\bar G),\quad X=1+(r/p)^2 ,

$$
where $\bar G$ denotes reduction at a single fixed geometric place above $p$.

Work in the effective window $W=\exp(C_d X)$, $\log p>C'_dW^4$ of the [exact two-fibre descent](R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor.md). In particular the results hold for every sufficiently large genuine pair in each fixed range $r\le Dp$. Let $\alpha_s=(s-\delta\zeta)/\pi$ be its oriented entire factor of $\beta$ over primes $\le W$, and $h=\beta/\alpha_s$ its complementary factor. We recall the precise inputs:

$$
 1<N\alpha_s\le W,\quad |s|\ll W,\quad r-s\in6t\mathbf Z,\qquad
                [h]\bar G=[\bar h]\bar G=\bar G.                      \tag{1}

$$
When $p\to\infty$ in this window one has $Nh>1$: $r^2\gg_d p$ by $Z\ge2$ and the fixed-point height bound, while $N\alpha_s\le W$. All prime factors of $V_r$ are $1\bmod6$, each occurring at exactly one of the two primes above it since $(\beta,\bar\beta)=1$. Each prime ideal of $\mathcal O$ dividing $(\beta)$ will have its unique generator congruent to 1 modulo $2\pi$. Such a choice exists since $\mu_6\to(\mathcal O/(2\pi))^\times$ is an isomorphism. In particular $h$ already has this normalization, since $\beta-\alpha_s=(r-s)/\pi$ is a multiple of $2\pi$.

Put

$$
 J=\{a\in\mathcal O:[a]\bar G=0\},\qquad I=J\cap\bar J.

$$
A congruence mod $I$ reads both conjugate actions on the actual point. Choose any prime generator $\nu\mid\alpha_s$, and put $\ell=N\nu$, e.g. take the least prime factor of $V_s=N\alpha_s$. Let $K=72\ell$, or $K=24\ell$ when $p\equiv2\bmod3$. In $(\mathcal O/I)^\times$ the set $\mathscr S$ of the normalized divisors of $h$ has at most $K$ elements. In fact it is contained in the explicitly testable set of pairs cut out by (3) below. Let $H$ be its stabilizer for multiplication. Then

$$
 |H|\le K,\qquad
 \#\{\text{prime factors of }h\text{ outside }H,\text{ counted with multiplicity}\}
           \le \lfloor K/|H|\rfloor-1 .                              \tag{2}

$$
Thus the bound applies to all prime-ideal divisor products simultaneously, however many distinct large primes there are in $V_r$.

Two consequences concerning the sizes of the remaining factors are

$$
 \Omega(Nh)\le K\left(1+\frac{\log Nh}{2\log(t/\sqrt3-1)}\right),
 \qquad
             P^+(Nh)\ \ge\ (t/\sqrt3-1)^{2/K} ,

$$
for $t>2\sqrt3$, as holds for large $p$. Here $\Omega$ counts prime factors with multiplicity and $P^+$ denotes the largest prime factor. In particular, for fixed $D,\eta>0$, any original pair in $r\le Dp,\ t\ge p^\eta$ has only $O_{d,D,\eta}(1)$ prime factors in $V_r/V_s$, counted with multiplicity, and some such factor is $\gg_{d,D}p^{2\eta/K}$. These assertions concern the large part $V_r/V_s$ itself and do not assume any a priori bound on its support. The order condition in the last application is an independent test on the given $p$.

## The maps on the ordinate line

Let $c^2=(3d)^3$, $w(P)=(y(P)-c)/(y(P)+c)$ over $k\mathbf Q(\zeta)$. This map has degree three and identifies the quotient by the action of $\mu_3$ with $\mathbf P^1$. Its two special fibres $0,\infty$ are the nonzero points of $\ker[\pi]$; $w(O)=1$, and $w(-P)=1/w(P)$. On the good geometric special fibre at our $p$, any nonzero $\xi\in\mathcal O$ gives a rational map $F_\xi$ on this line by

$$
                   F_\xi(w(P))=w([\xi]P).

$$
The commutation with $\mu_3$ gives its well-definition. Its degree is $N\xi$, by comparing degrees of the two composed maps, and $F_\xi(1/z)=1/F_\xi(z)$ as rational functions. We only need degrees $N\nu=N\bar\nu=\ell<p$.

For an arbitrary normalized divisor $a\mid h$, both $a$ and $a\nu$ divide $\beta$. The [signed relative norm congruence](R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md) applies to both with the same rough multiplier $a$. If $P=[a]\bar G,\ Q=[\bar a]\bar G$, the two statements are

$$
 w(Q)=\sigma w(P),\qquad
     w([\nu]P)=\kappa w([\bar\nu]Q),\qquad
 \sigma\in\{\pm1\},\quad \kappa\in\{\pm R_\nu\}\bmod p,\qquad
 R_\nu=\frac{w([\nu]G)}{w([\bar\nu]G)}\in k^\times .                  \tag{3}

$$
Indeed $a\bmod\pi=1$, including $a=1$; an arbitrary unit choice would also allow the inverses of $R_\nu$.

Each of the ratios is legitimate as an evaluation of the indicated individual functions at this very place. By (1), $h\equiv1\bmod I$, so every divisor $a$ is a unit mod $I$. Thus the orders of both $P,Q$ are exactly $t$. The orders of $[\nu]P,[\bar\nu]Q$ are at least $t/\ell$ since $\ell=\nu\bar\nu$. One has $t\gg_d\sqrt{\log p}$ from $p\mid B_t$ and $\log B_t\ll_dt^2$, so $t/\ell>6$ by our window. This excludes all the special points at issue. Moreover $\kappa^2\ne1$ in the residue field. In characteristic zero $R_\nu=1$ would make $\nu=\zeta^i\bar\nu$ by nontorsion. If $R_\nu=-1$, the two normalized ordinates $y([\nu]G)/c,\,y([\bar\nu]G)/c$ would have product 1; both instead reduce to zero at $d$ because the odd endomorphisms take the good normalized reduction of $G$ to nonzero two-torsion. Finally $h(R_\nu)=O_d(1+\ell)$ by the fixed curve canonical height, and $R_\nu$ has bounded degree. Thus no new zero of $R_\nu^2-1$ above $p$ occurs when $\log p>C'_dW^4$.

Set $z=w(P)$. For each of the four choices of $\sigma,\kappa$ the equations imply

$$
                        F_\nu(z)=\kappa F_{\bar\nu}(\sigma z).

$$
This is not an identity. Otherwise inversion of the variable, the reciprocal symmetry of the maps and $\sigma^{-1}=\sigma$ would imply $\kappa^2=1$, since the maps are nonconstant. Clearing homogeneous denominators gives at most $2\ell$ geometric solutions on $\mathbf P^1$. For each one, $w(P)=z,\ w(Q)=\sigma z$ give at most nine ordered point pairs. This is the $72\ell$ bound. When $p\equiv2\bmod3$, on the original rational model the $p$-power Frobenius fixes $\bar G$ and conjugates the CM action, so necessarily $Q=\operatorname{Frob}_p(P)$. Each $z$ then gives at most three pairs. Finally the map $a\mapsto([a]\bar G,[\bar a]\bar G)$ identifies two residue classes exactly when their difference lies in $I$.

## Multiplicities and the largest factor

List all normalized prime factors $\lambda_i$ of $h$ with repetitions. Because each rational prime occurs on just one side in $\beta$, their norm list is the list of rational prime factors of $Nh$ with repetitions. The set of products of subsets of this list modulo $I$ is exactly $\mathscr S$, and the product of the full list equals $1\bmod I$. In the quotient of the finite abelian group $(\mathcal O/I)^\times$ by $H$, build the subset products successively starting from $\{1\}$. If multiplication by the next factor fixes the current set, it also fixes the final set, since further factors commute. The final set in the quotient has trivial stabilizer by the definition of $H$. Each factor with nonidentity image thus increases the number of quotient classes by at least one. There are $|\mathscr S|/|H|$ final classes; this proves (2).

For the metric estimates, $I=\bar I$ and $I\cap\mathbf Z=t\mathbf Z$. Factorization in $\mathcal O$ therefore gives $I=(t)$ or $I=(t/\pi)$, the second possibility arising when its ramified prime ideal exponent is odd. Indeed the exponents above each split rational prime agree, the inert primes are rational, and $(3)=(\pi^2)$ up to a unit. Consequently a nonunit integral divisor $b$ with $b\equiv1\bmod I$ satisfies

$$
                        \sqrt{Nb}=|b|\ge t/\sqrt3-1.                   \tag{4}

$$
Partition the list of prime factors, in any order, into blocks of $K$ and one possible shorter block. Inside a full block the $K+1$ initial products, including the empty product, are all divisor classes in $\mathscr S$. Two coincide, so the intervening nonempty product is $1\bmod I$. Its norm is bounded above by the norm of the block. Applying (4) to these disjoint blocks proves the asserted bound on $\Omega(Nh)$.

If a prime factor $\lambda$ belongs to $H$, then $\lambda^{|H|}\equiv1\bmod I$, so (4) gives $N\lambda\ge(t/\sqrt3-1)^{2/|H|}$. If no prime factor belongs to $H$, (2) gives at most $K-1$ factors, and (4) applies to their entire nonunit product $h$. Thus at least one prime factor in this case has norm at least $(t/\sqrt3-1)^{2/(K-1)}$. These alternatives yield the stated bound on $P^+$, including when the stabilizer is trivial.

## A divisor-count consequence when the reduction order is large

For any real number $0<Y<t^2/12$, there are at most $K$ positive divisors $v$ of $Nh$ with $v\le Y$. Indeed each such $v$ corresponds to a unique integral ideal divisor of $(h)$, since only one prime ideal above any rational prime occurs in $(h)$. Its unique primary generator $a$ has $Na=v$. If distinct such generators $a,b$ belonged to the same class modulo $I$, then

$$
 0<|a-b|\le |a|+|b|\le2\sqrt Y<t/\sqrt3.

$$
This contradicts $a-b\in I\subseteq(t/\pi)$, whose nonzero elements have absolute value at least $t/\sqrt3$. Thus these generators have different classes in $\mathscr S$, proving the assertion. Equivalently the strict inequality $v<t^2/12$ defines a set of at most $K$ divisors.

In particular, if the actual reduction order satisfies

$$
                      t>2\sqrt3\,(Nh)^{1/4},

$$
then all divisors $v\le\sqrt{Nh}$ are in this range. At least half the positive divisors of $Nh$ lie below or at $\sqrt{Nh}$, by pairing $v$ with $Nh/v$. Consequently

$$
                     \tau(Nh)\le2K,\qquad
                     \omega(Nh)\le\log_2(2K).

$$
Here $\tau$ is the number of positive divisors and $\omega$ the number of distinct prime factors. Multiplicities in $Nh$ are included in the divisor pairing; no squarefreeness assumption is used.

All bounds above are necessary conditions on the same original pair. The lower bound on $t$ in either application is a stated additional hypothesis; there is no claimed uniform upper bound on the index of $\bar G$ in $M(\mathbf F_p)$, and these bounds alone do not exclude the remaining isolated coefficient primes or the unbounded-ratio range.
