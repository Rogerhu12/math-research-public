# R2838 — Pure prime-power subfields of the adelic torsion field and a two-layer bound for Weil–Châtelet capitulation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-pure-prime-power-subfields-of-the-adelic-torsion-field-and-a-two-layer-bound-for-weil-chatelet-capitulation.md)。以下保留全部证明正文。

# Pure prime-power subfields of the adelic torsion field and a two-layer bound for Weil–Châtelet capitulation

Let $E/\mathbf Q$ be a fixed non-CM elliptic curve. Write $F=\mathbf Q(E_{\rm tors})$, $F(p)=\mathbf Q(E[p^\infty])$, and $Q_j(p)$ for the unique degree-$p^j$ field in the cyclotomic $\mathbf Z_p$-extension $Q_\infty(p)$ of $\mathbf Q$. The following assertions hold for every sufficiently large prime $p$, with a single excluded finite set depending on $E$.

1. Every subfield $L\subset F$ of degree a power of $p$ is abelian over $\mathbf Q$, even without assuming it Galois. Such subfields are precisely the $p$-power-degree subfields of $\mathbf Q^{\rm ab}$. Inside $F(p)$, there is exactly one subfield of each degree $p^j$, namely $Q_j(p)$. The same uniqueness holds if $F(p)$ is enlarged by the full division towers at any collection of primes $\ell\ne p$ satisfying $\ell\not\equiv1\bmod p$.
2. For the entire Weil–Châtelet group one has
$$
 \ker[H^1(\mathbf Q,E)[p^\infty]\longrightarrow H^1(Q_\infty(p),E)]
       =\ker[H^1(\mathbf Q,E)[p^\infty]\longrightarrow H^1(Q_2(p),E)].
                                                                    \tag{1}
$$
Consequently a class of order greater than $p^2$ cannot split over **any** $p$-power-degree subfield of the enlarged $F(p)$ in part 1. Intersecting (1) with the complete usual $\Sha$ preserves the equality.
3. If $\xi$ of order $p^m$ splits over any $p$-power-degree $L\subset F$, put $p^t=[L:L\cap Q_\infty(p)]$. Then
$$
               t\ge m-2,\qquad
               \sum_{\ell\ne p} a_\ell\ge m-2,                       \tag{2}
$$
where $p^{a_\ell}$ is the *actual* inertia order at $\ell$ in $L/\mathbf Q$. Every $a_\ell>0$ in this sum requires $\ell\equiv1\bmod p^{a_\ell}$. In particular even the part of the root discriminant away from $p$ is greater than $p^{(1-1/p)(m-2)}$ when $m>2$. These statements also apply to an arbitrary finite abelian splitting extension after taking its maximal $p$-subextension.

For any cyclic $p$-extension the proof gives a multiplicity bound for several simultaneous capitulating classes. In particular a single rank jump at a very high layer cannot principalize a class of large order. These assertions concern points on the underlying torsor and actual vanishing in $H^1$, with no requirement on the choice of finite-coefficient Selmer lift.

## The subfields of pure $p$-power degree

The adelic image is open by Serre's open image theorem. Choose a finite set $S$ including all small and exceptional primes such that it is
$$
                 G_S\times\prod_{\ell\notin S}\mathrm{GL}_2(\mathbf Z_\ell).
$$
Indeed an open subgroup contains an entire product of the factors away from $S$, which can then be divided out of its elements. The orders of the finite quotients of $G_S$ have prime divisors in a fixed finite set: its principal congruence kernel is contained in a product of pro-$\ell$ groups for $\ell\in S$, and the residual group is fixed. Exclude all these primes from the possible $p$, and take $p>13$.

Let $H$ be any open subgroup of index $p^a$ in the adelic image. For a normal subgroup $U$, the index $[U:H\cap U]=[UH:H]$ divides $p^a$. In particular $G_S\subset H$. Apply this to each normal factor $U_\ell=\mathrm{SL}_2(\mathbf Z_\ell)$ outside $S$.

If $\ell\ne p$, its pro-$\ell$ congruence kernel is normal in the adelic image and lies in $H$. A subgroup of $p$-power index in $\mathrm{SL}_2(\mathbf F_\ell)$ contains a Sylow $\ell$ subgroup, the full unipotent root group fixing one line. If it moves that line it contains a second full root group with different fixed line. In a basis formed by the two lines these are the two opposite root groups, which generate $\mathrm{SL}_2(\mathbf F_\ell)$ by elementary matrices. If it fixes the line, its index is divisible by the Borel index $\ell+1$, which is even. Thus $U_\ell\subset H$.

For $\ell=p$, a subgroup of $p$-power index in $\mathrm{SL}_2(\mathbf F_p)$ likewise has to be the whole group. Its central involution is included since the index is odd. A proper subgroup of $p$-power index in $\mathrm{PSL}_2(\mathbf F_p)$ would have index exactly $p$ by the order of the group. It would then have order $(p^2-1)/2$ prime to $p$. The classical finite prime-to-characteristic subgroups of the projective linear group are cyclic, dihedral, $A_4,S_4,A_5$. A semisimple projective element has order at most $p+1$, by the split and nonsplit tori. None of the listed groups has the required order for $p>13$. Equivalently one can read off this case in [R. Guralnick, *Subgroups of prime power index in a simple group*](https://doi.org/10.1016/0021-8693(83)90190-4). The image of $H\cap U_p$ thus surjects modulo $p$. The integral lifting lemma for $\mathrm{SL}_2(\mathbf Z_p)$, $p\ge5$, gives $H\cap U_p=U_p$.

For clarity the lifting lemma here can also be checked layer by layer. Lift a residual upper unipotent $u=1+e_{12}$ to $A$ in the closed subgroup. Modulo $p^2$, $A^p=1+p e_{12}$: in the linear correction term $p\sum_{i=0}^{p-1}u^i B u^{p-1-i}$, each entry is a polynomial of degree at most two in $i$ modulo $p$, whose sum vanishes for $p\ge5$. Conjugating by the residual $\mathrm{SL}_2$ gives all of $\mathfrak{sl}_2(\mathbf F_p)$ in the first congruence quotient, since the conjugates of $e_{12}$ span it. Taking $p$th powers propagates these three independent directions to each deeper quotient. Closedness now gives the assertion.

Since $H$ is closed it contains the product of these special linear factors. The quotient relevant to $H$ is abelian and given by determinants away from $S$. The determinants are cyclotomic characters by the Weil pairing, proving the first assertion. Conversely $\mathbf Q^{\rm ab}\subset F$ by the Weil pairing and Kronecker–Weber. In a subcollection of the division towers the same argument applies by inverse image of the subgroup in the full product. At any $\ell\ne p$ with $\ell\not\equiv1\bmod p$, $\mathbf Z_\ell^\times$ has no nontrivial $p$-group quotient. At $p$, its pro-$p$ part is procyclic, leaving just the single cyclotomic tower claimed. The group-theoretic argument uses the residual prime fields $\mathbf F_\ell$ and requires no assumption on the residue fields of a candidate splitting point.

## The fixed two layers

A character of exact order $p^i$ on the cyclotomic $\mathbf Z_p$-extension has conductor $p^{i+1}$. Chinta's nonvanishing theorem for large-order twists of prime-power conductor makes its central $L$-value nonzero for all $i\ge8$ and all sufficiently large $p$, uniformly in $i$. Indeed the ratio of $\varphi(p^{i+1})$ to its order is $p-1$. The divisor sum of this ratio is at most $p^{1+o(1)}$, so for any fixed $1/9<\delta<1/8$ it is at most $(p^{i+1})^\delta$ for all sufficiently large $p$. The remaining conductor threshold depends on the fixed curve and $\delta$. This is also the explicit conductor-$p^9$ corollary in Kim's paper. [G. Chinta, *Analytic ranks of elliptic curves over cyclotomic fields*, Theorem 3](https://doi.org/10.1515/crll.2002.021) · [D. Kim, *On the Tate–Shafarevich group of elliptic curves over $\mathbf Q$*, Section 5, Corollary 2](https://koreascience.or.kr/article/JAKO201208040010492.pdf)

For the remaining conductors $p^r$ with $4\le r\le8$, we prove nonvanishing below, uniformly as $p$ varies. Thus all primitive components with $i\ge3$ have nonzero central values.

By Kato's rank-zero theorem on the corresponding Dirichlet character component of the Mordell–Weil group, none of these nontrivial characters occurs in $E(Q_j(p))\otimes\overline{\mathbf Q}$. Hence the rank of $E(Q_j(p))$ is constant from $j=2$ onwards. This holds at ordinary and supersingular $p$. [K. Kato, *$p$-adic Hodge theory and values of zeta functions of modular forms*, Corollary 14.3](https://www.numdam.org/article/AST_2004__295__117_0.pdf)

There is no $p$-torsion in $E(Q_\infty(p))$, since the global residual representation is surjective and a nonzero torsion vector has orbit $p^2-1$, which cannot divide a $p$-power. For $j\ge2$ set $D=\operatorname{Gal}(Q_j(p)/Q_2(p))$ and $M=E(Q_j(p))\otimes\mathbf Z_p$. This finite free lattice has trivial $D$-action, by the rational rank equality just proved. Consequently
$$
          H^1(D,E(Q_j(p)))[p^\infty]=H^1(D,M)
                        =\operatorname{Hom}(D,M)=0.
$$
The first equality uses finite-group cohomology of finitely generated modules and flat scalar extension. Inflation-restriction makes the restriction on $p$-primary Weil–Châtelet groups from $Q_2(p)$ to $Q_j(p)$ injective. A point over the union is defined at some finite layer. This proves (1), and restriction–corestriction gives the exponent $p^2$.

Now let $L$ be as in (2). Over $L_0=L\cap Q_\infty(p)$ the class $p^t\xi$ vanishes by restriction–corestriction. Thus $p^{t+2}\xi=0$, proving the first inequality. The quotient of $\operatorname{Gal}(L/\mathbf Q)$ by the subgroup generated by the tame inertia groups away from $p$ corresponds to the maximal subfield unramified outside $p$. By Kronecker–Weber for this abelian $p$-extension that subfield is exactly $L_0$. The subgroup generated by these cyclic inertia groups therefore has order $p^t$, bounded by the product of their orders. Each such inertia order divides $\ell-1$. The tame contribution to the root discriminant at $\ell$ is $\ell^{1-p^{-a_\ell}}$, proving the discriminant assertion. If an arbitrary finite abelian field splits a $p$-primary class, its maximal $p$-subfield still splits the class because the remaining degree is prime to $p$.

## The five remaining primitive wild conductors

Fix a weight-two newform $f$ of level $N$ for $E$, with analytically normalized coefficients $\lambda_f$. We prove that for all sufficiently large $p\nmid N$ and $q=p^r$, $4\le r\le8$, every primitive character modulo $q$ of $p$-power order satisfies $L(f\otimes\chi,1/2)\ne0$. All such characters are a single Galois orbit; their order is $p^{r-1}$. We use Chinta's mollified central-value identity (Section 3, equations (7)–(8)), with the dyadic product-count argument for the first sum also used for prime moduli in [S. Shekhar, L. N. Singh and S. K. Singh, Section 2.1](https://arxiv.org/abs/2612.16888). The anticyclotomic wild-layer estimates in [R1582](R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md) concern ring class characters of the two specified CM curves. Here the family consists of Dirichlet twists on the rational cyclotomic tower of any fixed elliptic curve over the rationals. All estimates required for the prime powers here are supplied in what follows.

Put $b=1/1000$, $X=p^b$, and let $c_m$ be the Dirichlet coefficients of $1/L(f,s)$. Multiplying the central value by $\sum_{m\le X}c_m\chi(m)/\sqrt m$, then averaging over the primitive orbit, gives $1+o(1)+S_1+S_2$, where
$$
 S_1=\sum_{n>X}\frac{a_n A(n)}{\sqrt n}e^{-c n/(qY)},\qquad
 S_2=\sum_{m\le X}\sum_{n\ge1}
       \frac{c_m\lambda_f(n)F(n/m)}{\sqrt{mn}}e^{-c nY/(mq)}.
$$
Here $c=2\pi/\sqrt N$, $a_n=\sum_{m\mid n,\ m\le X}c_m\lambda_f(n/m)$, and the constant term is $e^{-c/(qY)}$. Equivalently one obtains the identity by multiplying the two pieces of the ordinary weight-two central-value functional equation by the individual mollifier term with splitting parameter $Y/m$, then combining the first pieces. The inverse Dirichlet series cancels all $1<n\le X$. The coefficients $a_n,c_m,\lambda_f(n)$ are $\ll_{\epsilon} n^\epsilon$ or $m^\epsilon$ as appropriate. Terms divisible by $p$ are omitted; $n/m$ in $F$ means $n m^{-1}\bmod q$. The functions $A(n)$ and $F(v)$ are the averages of $\chi(n)$ and $w_\chi\overline{\chi}(v)$ respectively, with $w_\chi$ the root number. Since $r$ ranges over a finite set, all factors from divisor bounds and logarithmic partitions may be absorbed in $p^\epsilon$, with arbitrarily small fixed $\epsilon$.

Write $H=\mu_{p-1}\subset(\mathbf Z/q)^\times$ for the Teichmüller subgroup, and $H'$ for its inverse image from modulus $p^{r-1}$. By character orthogonality
$$
      A=\frac{p}{p-1}1_H-\frac{1}{p-1}1_{H'},\qquad
      \sum_{u\bmod q}|A(u)|\ll p.                                  \tag{4}
$$
For any $p^b\le T\le p^{5/2}$ write $T=p^h$ and set $j=\lceil(5/2)/h\rceil$. The $j$-fold products of integers $\le2T$ whose classes lie in a subgroup $D$ of size $D_0$ lie in the same subgroup and are at most $(2T)^j$. Each such integer has $O_{b,\epsilon}(p^\epsilon)$ ordered factorizations, since $j$ is bounded in terms of $b$. Counting the integers by their residue classes gives
$$
 T^{-1/2}\sum_{T<n\le 2T}|A(n)|\ll_{b,\epsilon}
       p^\epsilon\big(p^{1/j-h/2}+p^{h/2-(r-1)/j}\big).
$$
Indeed first use $D=H$, then $D=H'$ with coefficient $1/(p-1)$, and take $j$th roots of $D_0(1+(2T)^j/q)$. Both exponents are bounded above by a fixed negative constant: $5/2\le jh\le5$, $r-1\ge3$, and $j$ stays bounded. For $p^{5/2}\le T\le q$ just use (4) on at most two periods and $T^{-1/2}\le p^{-5/4}$. Beyond $q$ sum over blocks of length $q$ with the exponential weight, obtaining $\ll p^\epsilon p\sqrt{Y/q}$. It follows that $S_1=o(1)$ whenever $p\sqrt{Y/q}$ tends to zero by a fixed power of $p$.

For the dual sum, the classical twist root-number formula is $w_\chi=w_f\chi(N)\tau(\chi)^2/q$, up to the harmless choice of the inverse character convention. All characters here are even. An imprimitive character has Gauss sum zero at the modulus $q$. We can therefore complete the average to **all** characters trivial on $H$ before expanding the two Gauss sums. Orthogonality gives, up to a fixed unit of absolute value one and a fixed unit multiplier $c_0\bmod q$ in the argument,
$$
    F(v)=\frac{p}{p-1}\frac1q \sum_{h\in H}S(1,c_0vh;q),\qquad
    S(1,u;q)=\sum_{x\bmod q}^{*}e_q(x+u/x).                        \tag{5}
$$
Here $e_q(x)=\exp(2\pi i x/q)$. The classical Kloosterman bound is $|S(1,u;q)|\le (r+1)\sqrt q$ for a unit $u$. Hence for $5\le r\le8$, take $Y=\sqrt q$. Summing $n^{-1/2}e^{-cnY/(mq)}\ll\sqrt{mq/Y}$ in (5) gives $S_2\ll p^\epsilon pX/\sqrt Y=o(1)$, and $S_1=o(1)$ by the preceding paragraph.

At $r=4$, put $\delta=1/100$ and $Y=p^{2-\delta}$. Then $S_1=o(1)$. Splitting $x$ modulo $p^2$ in the Kloosterman sum gives the exact formula
$$
                 S(1,u;p^4)=p^2\sum_{z^2=u\bmod p^4} e_{p^4}(2z).
$$
Indeed summing the shifts by multiples of $p^2$ kills each class except $x^2=u\bmod p^2$; at each of the surviving classes the phase equals twice its exact Hensel root. In (5), write $c_0v$ as its Teichmüller factor times its principal unit. The roots of all the $(c_0v)h$ together form one multiplicative coset $c'H$ where $c'$ is the square root of that principal unit. This permutes the cosets as $v$ varies, since squaring is an automorphism of the odd-order principal units. Consequently
$$
 \sum_{D\in(\mathbf Z/q)^\times/H}|F(D)|^4
     \ll \frac{1}{q^2(p-1)}
        \sum_{a\bmod q}\left|\sum_{h\in H}e_q(ah)\right|^4
     =\frac{E_+(H)}{q(p-1)}\,O(1),                                  \tag{6}
$$
where $E_+$ counts ordered additive quadruples modulo $q$. Multiplication of the argument by $2$ is harmless. Reduction identifies $H$ bijectively with the Heilbronn subgroup $\Gamma=\{x^p:1\le x<p\}$ modulo $p^2$. Every quadruple counted at $p^4$ yields one at $p^2$. Shkredov–Solodkova–Vyugin's estimate $E_+(\Gamma)\ll p^{32/13}(\log p)^{14/13}$ therefore gives (6) the upper bound $O_\epsilon(p^{-33/13+\epsilon})$. The strict gain $32/13<5/2$ is used below. [I. D. Shkredov, E. V. Solodkova and I. V. Vyugin, *Intersections of multiplicative subgroups and Heilbronn's exponential sum*, Theorem 24](https://arxiv.org/abs/1302.3839)

For $U<q$ let $B_D$ count positive $n\le U$, $(n,p)=1$, in a coset $D$ of $H$. We only need the elementary collision estimate
$$
                       \sum_D B_D^2\ll U\sqrt p+pU^2/q.              \tag{7}
$$
In fact remove the gcd $g$ of each pair. For coprime positive numerator and denominator bounded by $T=U/g$, the number of possible pairs with ratio in $H$ is $\ll\min(T^2,p(1+T^2/q))$. For one fixed ratio modulo $q$ the corresponding lattice has determinant $q$. If all pairs lie on one line there is at most one positive primitive pair. Otherwise the elementary two-dimensional lattice bound gives $O(T^2/q)$ points, since both successive minima are $O(T)$ and their product is comparable to $q$. Summing the displayed minimum over $g$ gives (7), splitting at $g=U/\sqrt p$ and summing $pU^2/(qg^2)$ separately.

Truncate the dual sum at $n\le p^\epsilon qX/Y$, with negligible tail. On any dyadic $n$-block of upper end $U$ in this range, Cauchy–Schwarz twice gives, uniformly in each $m$,
$$
 U^{-1/2}\sum_{n\le U}^{*}|F(n/m)|
     \le\left(\sum_D B_D^2\right)^{1/4}
         \left(\sum_D |F(D)|^4\right)^{1/4}.
$$
Multiplication by $m^{-1}$ permutes the cosets. Here $U\le p^{2+\delta+b+\epsilon}$, so (7) is $\ll U\sqrt p$. Summing $m^{-1/2}$ costs $O(X^{1/2})$. Equations (6) and (7) thus give
$$
                  S_2\ll_\epsilon
                  p^{(\delta+3b-1/26)/4+\epsilon}=o(1).
$$
This proves the nonzero mollified Galois average. At least one central value in the orbit is nonzero; by Shimura's algebraicity theorem the vanishing property is invariant under the coefficient-field Galois group. Thus the whole primitive wild orbit is nonzero. No computation at individual primes enters.

## Several classes and the primitive Mordell–Weil components

Let $L/k$ be any cyclic extension of degree $p^a$ with generator $\sigma$ and $E(L)[p]=0$. Write $r_i$ for the multiplicity of $\mathbf Q_p(\zeta_{p^i})$ in the rational $p$-adic Mordell–Weil representation of $\operatorname{Gal}(L/k)$, $1\le i\le a$. Let a subgroup of the $p$-primary Weil–Châtelet capitulation kernel have elementary-divisor exponents $e_1\ge e_2\ge\cdots$. For every $k_0\ge1$, padding by zeros if necessary,
$$
                     \sum_{j\le k_0}e_j\ \le\
                     \sum_{i=1}^a\min(k_0,r_i).                    \tag{3}
$$
In particular killing a class of order $p^m$ needs at least $m$ distinct levels carrying a nonzero primitive Mordell–Weil component.

For the proof put $M=E(L)\otimes\mathbf Z_p$ and $M_0=\ker(N:M\to M)$ with $N=\sum_g g$. Inflation-restriction and cyclic cohomology identify the full $p$-primary kernel with $M_0/(\sigma-1)M$, a quotient of $M_0/(\sigma-1)M_0$. Inside $M_0$ intersect the lattice successively with sums of its rational isotypic spaces. The successive lattices in this filtration have torsion-free quotients, each a stable full lattice in a single isotypic space. Such a quotient is free of rank $r_i$ over the discrete valuation ring $\mathbf Z_p[\zeta_{p^i}]$. Its quotient by $\sigma-1$ is $\mathbf F_p^{r_i}$. Since $\sigma-1$ has zero kernel on each of these lattices and their graded quotients, the snake lemma gives a filtration on $M_0/(\sigma-1)M_0$ with exactly those factors. Any further quotient has a filtration with factors of dimension at most $r_i$. The subgroup consisting of the largest $k_0$ cyclic factors in the specified kernel subgroup has at most $k_0$ generators, as does every one of its subgroups. Intersecting it with the filtration proves (3).

As a tame single-prime application, suppose $L$ is a $p$-power-degree subfield of $\mathbf Q(E[\ell^\infty])$ for a sufficiently large prime $\ell\ne p$. It is contained in the cyclic $p$-part of $\mathbf Q(\mu_\ell)$. For a fixed $\epsilon>0$, the theorem of Dasgupta and Khan excludes every primitive Mordell–Weil component of order greater than $\ell^{45/52+\epsilon}$ by the same Kato implication. Thus a class of order $p^m$ can split here only if $p^m\le\ell^{45/52+\epsilon}$, for all sufficiently large $\ell$. In fact (3) counts only the lower levels that really have a rank jump. [A. Dasgupta and R. Khan, *Upper bounds for analytic ranks of elliptic curves over cyclotomic fields*, Theorem 1.2](https://arxiv.org/abs/2502.19566)

The recent prime-conductor rank estimate of Shekhar–Singh–Singh sharpens this last necessary condition to $p^m\le\ell^{7/10+\epsilon}$. Indeed at least $m$ distinct primitive levels are active by (3), so some active level $i\ge m$ alone contributes $\varphi(p^i)\ge (1-1/p)p^m$ to the rational Mordell–Weil rank in $\mathbf Q(\mu_\ell)$. Absorb the constant in an arbitrarily small increase of the exponent. [S. Shekhar, L. N. Singh and S. K. Singh, *Power-saving bounds for analytic and Mordell-Weil ranks of elliptic curves over cyclotomic fields*](https://arxiv.org/abs/2612.16888)

The general rank lower bound for Galois splitting fields in R2200 applies without this torsion-field restriction. Here the classification of all pure-degree subfields, the two-layer equality, and the resulting tame ramification requirement are uniform in the original study prime and in the precision. Period equals index for everywhere locally soluble genus-one torsors, but that equality alone does not put their minimal-degree points in any one of the torsion fields above.
