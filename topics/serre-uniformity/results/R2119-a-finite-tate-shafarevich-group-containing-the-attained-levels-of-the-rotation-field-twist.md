# A finite Tate–Shafarevich group containing the attained levels of the rotation-field twist

Let $E/\mathbf Q$ be non-CM, let $D=\operatorname{den}j(E)$, and fix an imaginary rotation field $K$ that occurs for $E$. Write $S=\{p>37:K_p=K\}$, $P_p=p^{a_p}$ for the highest attained nonsplit Cartan-normalizer level at $p$, and $N=\prod_{p\in S}P_p$. Fix a twist $C$ from the two-point Mestre construction and put $B=C^{(\chi_K)}$. In addition to the original congruences on the parameter, one may impose the finite conditions in §4. Write $S_2$ for the primes of $S$ at which $B$ has good supersingular reduction, together with the primes at which both transported classes are locally zero. Set $N_2=\prod_{p\in S_2}P_p$.

There are finite cyclic fields $F\subset L$ in the compositum of the cyclotomic $\mathbf Z_p$-extensions for $p\in S$, and an explicitly specified abelian variety over $\mathbf Q$,

$$
 A=\ker\left(\operatorname{Tr}_{L/F}:
       \operatorname{Res}_{L/\mathbf Q} B\longrightarrow
       \operatorname{Res}_{F/\mathbf Q} B\right).

$$
For any generator $\tau$ of $\operatorname{Gal}(L/\mathbf Q)$, write $\lambda=1-\tau$ on $A$. Then $L(A,1)\ne0$, $A(\mathbf Q)$ and $\Sha(A/\mathbf Q)$ are finite, and

$$
   \mathbf Z/N\ \oplus\ \mathbf Z/N_2
                  \ \lhook\joinrel\longrightarrow\
            \Sha(A/\mathbf Q)[\lambda].                                      \tag{1}

$$
One can take $F$ to be any sufficiently high rectangular level depending on $B,S$. The length of the succeeding interval in each cyclotomic direction can then be prescribed without reference to $F$. Take $b_p=2a_p-1$ at good supersingular primes and $b_p=a_p$ elsewhere; at a prime where both transported classes are strict one may always take $b_p=a_p$. Set $T=\prod_{p\in S}p^{b_p}=[L:F]$. More generally every choice $b_p\ge a_p$ retains the first summand of (1), and its second factor at a good supersingular prime has order at least $p^{\min(a_p,\lceil b_p/2\rceil)}$. A strict pair retains both full factors without enlarging the interval. Thus the minimal choice $T=N$ still retains a second factor of order $p^{\lceil a_p/2\rceil}$ at each good supersingular prime, together with the full second factor at each strict pair. Neither the rational rank of $B$ nor a basic Heegner trace occurs as a hypothesis.

## 1. The two input classes and the integral kernel

For the fixed original curve the [two-point construction](R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md) gives two rational points of $C$ spanning a subgroup saturated at every $p\in S$. At an attained level $P=P_p$, multiplication by an integral trace-zero Cartan unit, followed by the rotation-field twist identification, gives the actual $G_{\mathbf Q}$-isomorphism $C[P]\simeq B[P]$. Transport the two Kummer classes by this isomorphism. The [local comparison](R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md) identifies finite local conditions at each prime outside $D$, including the coefficient prime. Both input classes vanish at the primes dividing $D$. This gives a specified subgroup $V_p\simeq(\mathbf Z/P)^2$ of $\mathrm{Sel}_P(B/\mathbf Q)$, strict at all true poles. The coefficient-prime classification in the local comparison gives a nonidentity inertia element acting as a nonsplit-Cartan multiplication on $B[p]$. In fact potentially good reduction is attained with ramification index at most six at $p>37$, and the resulting niveau-two inertia has projective order greater than two; a scalar quadratic twist cannot remove all nonidentity Cartan multiplications. Multiplication by a nonidentity element of $\mathbf F_{p^2}^{\times}$ has no fixed nonzero vector. Hence $B(\mathbf Q_p)[p]=0$. The local group $B(\mathbf Q_p)/P$ is therefore cyclic of order $P$, also at additive primes, by the one-dimensional formal group and the structure of compact abelian $p$-adic Lie groups. The kernel of $V_p\to B(\mathbf Q_p)/P$ contains a direct summand isomorphic to $\mathbf Z/P$: a row over $\mathbf Z/p^a$ is equivalent to $(p^i,0)$, with the zero row allowed.

Take cyclotomic $\mathbf Z_p$-levels $m_p,m_p+b_p$ for $F,L$, respectively. Their degrees in distinct directions are coprime, so both fields are cyclic over $\mathbf Q$. Over $\overline{\mathbf Q}$ write the restriction from $L$ in coordinates indexed by $G=\operatorname{Gal}(L/\mathbf Q)$. Relative trace sums the coordinates in each coset of $\operatorname{Gal}(L/F)$. On each block its kernel is isomorphic to $B^{T-1}$ by solving for the final coordinate. Thus $A$ is geometrically connected. A $\tau$-invariant tuple has all its entries equal. The block-sum condition on its common value $Z$ is precisely $[T]Z=0$. The diagonal identification

$$
                              A[\lambda]=B[T]                                \tag{2}

$$
respects the full Galois action and is integral. In particular $\lambda$ is an isogeny. For $p\in S$ the inclusion $B[P]\to B[T]$ induces an injection of global $H^1$ on the $p$-primary classes in question. Indeed $B[p^b]/B[P]\simeq B[p^{b-a}]$ has no rational fixed point by the residual assertion, and the other primary summands are direct. This retains the full orders of both transported classes. No division of a projection by the degree of the cyclotomic extension enters (2).

## 2. Local passage to the isogeny Selmer group

At a place $v$, let $X\in B(\mathbf Q_v)$ represent a transported local $P$-Kummer class. Under inclusion in $B[T]$ its cocycle is the $T$-Kummer cocycle of $[T/P]X$. A sufficient condition for its image under (2) to be in the local $\lambda$-Kummer subgroup is that the diagonal $[T/P]X$ in $(\operatorname{Res}_{F/\mathbf Q}B)(\mathbf Q_v)$ be a relative norm from $(\operatorname{Res}_{L/\mathbf Q}B)(\mathbf Q_v)$. Indeed choose a norm witness $Z$, and choose $[P]Q=X$ over $\overline{\mathbf Q}_v$. Then $U=\Delta Q-Z$ has zero block sums, and $\lambda U=-\lambda Z$ is rational over $\mathbf Q_v$; the coboundary of $U$ is the required diagonal cocycle. A prime-to-$p$ multiple of a $p$-primary class suffices by Bézout.

At every $q\mid D$ the actual classes vanish. At each $q\ne p$ outside $D$, $B$ is potentially good. Over a finite extension of $\mathbf Q_q$ of degree prime to $p$ one can arrange good reduction of $B$ and make the finite cyclotomic algebra for $L$ unramified. For the first assertion the field of the full $3$-torsion for $q\ne3$, or full $4$-torsion for $q=3$, has degree dividing $48$ or $96$ and kills this inertia, since its congruence kernel has no torsion. For the second assertion only the $q$-cyclotomic direction, if present, ramifies at $q$; adjoining that finite $q$-power layer costs degree prime to $p$. After this base change the Weil restrictions and their norm kernel have good reduction, by unramified descent of the product and its connected block kernel. The transported $P$-Kummer classes are unramified there, since $q\ne p$ and $[P]$ on the good model is étale. Their images in $H^1(\mathbf Q_q,A)$ vanish after that base change. Indeed over a good local model unramified $p$-primary torsors are trivial: for an unramified splitting field reduce to the finite-field group, where Lang's theorem gives the vanishing, and use that multiplication by $p$ is invertible on the formal kernel. Equivalently finite étale Kummer classes extend over the valuation ring and $H^1$ of the smooth abelian scheme there is zero by Lang and Hensel. Restriction and corestriction and the prime-to-$p$ extension degree give the assertion at the original $q$. This also covers other coefficient primes, where $T$ itself need not be prime to $q$. Archimedean $H^1$ is killed by two. At $v=p$ the strict line in §1 has zero image, so all local conditions for that line have been verified.

Suppose now that $B$ has good supersingular reduction at $p$. Its trace at $p>3$ is zero. Let $k_j$ be the degree $p^j$ layer of the local cyclotomic $\mathbf Z_p$-extension, and take $m=m_p\ge2$. For every $b\ge1$,

$$
  \operatorname{Tr}_{k_{m+b}/k_m}B(k_{m+b})
                      \supset [p^{\lfloor b/2\rfloor}]B(\mathbf Q_p).
                                                                         \tag{3}

$$
To check integrality, use [Kobayashi, *Iwasawa theory for elliptic curves at supersingular primes*, Invent. Math. 152 (2003), 1–36](https://doi.org/10.1007/s00222-002-0265-4), in the notation of [the author's preprint, Lemma 4.4.1 and Proposition 4.4.5, printed pp. 27–29](https://www.ms.u-tokyo.ac.jp/preprint/pdf/2002-4.pdf#page=29). On the full local cyclotomic tower its norm subgroups $C_j$ are generated over $\mathbf Z_p$ by the conjugates of $c_j$, with $\operatorname{Tr}_{j/j-1}c_j=-c_{j-2}$. Consecutive $C_j$ intersect in the entire base formal group. The one-step trace on $C_j$ maps onto $C_{j-2}$, viewed in level $j-1$. A second trace multiplies that image by $p$. Iteration therefore gives, in the full-tower indices,

$$
 \operatorname{Tr}_{m+b/m}C_{m+b}
   =(-1)^{\lceil b/2\rceil}
           [p^{\lfloor b/2\rfloor}]C_{m-(b\bmod2)} .

$$
Both norm subgroups on the right contain the base formal group. Apply the integral idempotent $(p-1)^{-1}\sum_{\delta\in\Delta}\delta$ to descend to the $\mathbf Z_p$-tower, with its one-level indexing shift. Base formal points are fixed by $\Delta$, so (3) follows on $B_1(\mathbf Q_p)$. The quotient $B(\mathbf F_p)$ has order $p+1$; its prime-to-$p$ torsion lifts to $B(\mathbf Q_p)$. Multiplication by the trace degree $p^b$ is invertible on these lifted points, which are themselves traces. This proves (3) for the full group.

Here is the resulting depth calculation, including shorter intervals. Write $a=a_p$, $b=b_p\ge a$, and

$$
 h=\min(a,\lceil b/2\rceil),\qquad j=a-h
       =\max(0,a-\lceil b/2\rceil).

$$
Choose a primitive strict line $L_p$ in $V_p$ as in §1 and an $R=\mathbf Z/p^a$ complement $U_p$. For an element of $U_p$, choose a representing local point $X_0$; then choose $X=[p^j]X_0$ to represent its multiple in $[p^j]U_p$. Relative to $X_0$, its $T$-Kummer representative has $p$-power multiplier $p^{b-a+j}$. The inequality
$b-a+j\ge\lfloor b/2\rfloor$
makes (3) applicable. Thus

$$
                  L_p\oplus[p^j]U_p
                    \simeq \mathbf Z/p^a\oplus\mathbf Z/p^h

$$
is admissible at the coefficient prime. All other local conditions have already been checked.

For completeness this norm is on the actual local algebra for $L/F$. At a place of $F$ above $p$, a completion of $L$ is the compositum of the indicated cyclotomic $p$-layer and a finite unramified extension of degree prime to $p$. Its relative degree has $p$-part $p^b$, with prime-to-$p$ factor $d$ dividing $T/p^b$. A witness in (3) for $[p^{\lfloor b/2\rfloor}]X_0$ can be multiplied by $p^{b-a+j-\lfloor b/2\rfloor}$ and viewed in that completion. Multiplying it also by the integer $(T/p^b)/d$, and taking the full norm, gives exactly the required diagonal $[T/P]X$. Put zero in the other components above this place, and repeat for every place of $F$ above $p$. The first paragraph of this section then gives the local $\lambda$-Kummer class over $\mathbf Q_p$.

In particular $b=2a-1$ retains both full order-$p^a$ factors, while $b=a$ retains the strict order-$p^a$ factor and another of order $p^{\lceil a/2\rceil}$. If the entire $V_p$ is strict, both full factors are admissible regardless of reduction type, with $b=a$. Global injectivity was proved in §1, so no further loss of order occurs in passing from these subgroups to $H^1(\mathbf Q,A[\lambda])$.

## 3. Nonvanishing, rank zero and full finiteness

For this fixed $B$, Rohrlich's nonvanishing theorem for Dirichlet twists supported on a *fixed finite prime set* shows that only finitely many characters in the product tower have vanishing central value. This is [Kato, Astérisque 295 (2004), Theorem 13.5(2), printed p. 227](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=112). The formulation removes Euler factors at $S$; at the elliptic central point their reciprocal polynomials are nonzero by the good and bad local bounds, so the usual central values have the same vanishing. Choose $F$ containing the fields cut out by all exceptional characters in this tower. Theorem 14.4 of the same paper also allows $F$ to contain generators of $B$ over this entire tower, since $B/\mathbf Q$ is modular. With that choice $B(L)=B(F)$, and trace on rational points is $[T]$. Thus $A(\mathbf Q)$ is finite. Alternatively the rank assertion follows together with full finiteness below. The $L$-function of $A$ is the product of the twists $L(B,\chi,s)$ with $\chi$ nontrivial on $\operatorname{Gal}(L/F)$, because its rational Tate module is the indicated direct summand of the permutation representation tensored with the Tate module of $B$. Every factor is nonzero at 1 by the choice of $F$.

To establish the finiteness of the *whole* $\Sha(A/\mathbf Q)$, use [Kato, Corollary 14.3, the integral definition preceding it, and the parts/quotients discussion, printed pp. 235–236](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120). Write $\mathcal S(X)$ for the full usual Selmer group with all primary parts, and $R=\operatorname{Res}_{L/\mathbf Q}B$. Shapiro, including its local versions and Kummer images, identifies $\mathcal S(R)$ with $\mathcal S(B/L)$. For every rational character orbit of the product describing $A$, let $e_\chi\in\mathbf Q[G]$ be its idempotent. Then $|G|e_\chi\in\mathbf Z[G]$ and its image in $\mathcal S(R)$ lies in the subgroup killed by the integral kernel $I_\chi$ of character evaluation. Corollary 14.3 says this subgroup is finite, for the entire Selmer group, as the corresponding central value is nonzero. Let $\iota:A\to R$ be inclusion. On $A$, $\sum_\chi |G|e_\chi$ over these orbits acts as $[|G|]$, by the exact description of the kernel on rational Tate modules and torsion-freeness of the endomorphism ring. Consequently $[|G|]\iota_*\mathcal S(A)$ is finite. The bounded-torsion subgroup $\mathcal S(R)[|G|]$ is finite by finite descent. The kernel of $\iota_*$ is finite as well: the map $R\to A$ defined by $[T]-\mathrm{incl}_{F,L}\operatorname{Tr}_{L/F}$ restricts to $[T]$ on $A$, and $\mathcal S(A)[T]$ is finite. This proves $\mathcal S(A)$ and hence $\Sha(A/\mathbf Q)$ finite, including at primes dividing $|G|$. It avoids treating the integral group ring as a product at those primes.

By (2), $A(\mathbf Q)[\lambda]=B[T](\mathbf Q)=0$. Its finite rational point group thus has bijective $\lambda$. The ordinary isogeny descent sequence now identifies $\mathrm{Sel}_\lambda(A/\mathbf Q)$ with $\Sha(A/\mathbf Q)[\lambda]$. Combining the strict line at each $p$ and the full local result whenever $p\in S_2$ proves (1) by primary decomposition. For any proposed fixed finite interval, simultaneous nonvanishing of its finitely many character values suffices in place of a proven universal threshold for $m_p$.

## 4. Choices of the two-point family and scope

If $p\nmid j(E)(j(E)-1728)$ in the sense that both are $p$-units, the original fixed model used in the construction, $y^2=x^3+bx+b^2$, $b=4(1728-j(E))/(27j(E))$, is good at $p$. Its quadratic twist $C$ has multiplier $g=f(X_1)$, where $X_1=-b(t^4+t^2+1)/(t^2(1+t^2))$ and $X_2=t^2X_1$. Exclude the residue classes at $p$ that are zeros or poles of $g$ or the denominators of $X_i$: away from $t(t^2+1)=0$ the squareclass is represented by the degree-14 polynomial of the two-point construction, whose displayed leading factors are nonzero modulo $p$. Fewer than $p$ residues are excluded. The rotation-field quadratic character is unramified at $p$, so $B$ is then good, and supersingular by the actual nonsplit inertia. This makes all such primes eligible for the second summand.

There is a further option for *any* actual $p\equiv1\bmod4$, including potentially good additive types: take $t$ arbitrarily close to a root of $t^2+1=0$ in $\mathbf Q_p$, distinct from that root. Both abscissas then have valuations tending to minus infinity, since $t^4+t^2+1$ is a unit there. Over the at most quadratic field of $\sqrt g$, the points belong to the fixed curve $y^2=x^3+bx+b^2$; after a fixed change to an integral local equation, both approach its identity in the formal group. There are only finitely many quadratic local extensions. On each, a sufficiently small open neighborhood of the identity lies in its $P$-multiples, by the formal logarithm on a smaller disk. The two points are therefore locally $P$-divisible on the twist over the quadratic extension, hence over $\mathbf Q_p$ by the point norm and the coprime extension degree. Their transported classes are zero. One can choose this option at the $1\bmod4$ primes and the good-model option at the remaining unit primes, simultaneously with all pole congruences, by the parameter construction and the Chinese remainder theorem. A prescribed finite $p$-adic neighborhood at the coefficient primes only increases the fixed congruence modulus, preserving the lower count $\gg_{E,K} X^{1/7}/\log X$ of distinct twists up to $X$. The [version with a nonsplit-multiplicative companion at every pole](R2119-tamagawa-unit-companions-with-two-explicit-points-and-large-sha-or-analytic-rank.md) is equally available.

[R1971](R1971-original-Sha-and-exact-anticyclotomic-wild-layer-Selmer-alternation.md) gives an exact alternating calculation for connected prime-step kernels attached to a fixed CM curve in the anticyclotomic tower, including a lower bound from strict classes and finiteness on the indicated layers. Here the curve $B$ is the non-CM rotation-field companion of two specified rational sections. The field tower is cyclotomic over $\mathbf Q$, the block kernel contains the diagonal $B[T]$, and (1) retains every simultaneously attained prime power even in one isogeny kernel. At good supersingular primes the norm calculation transports both global classes, including a line with nonzero localization. General growth of the elliptic Tate–Shafarevich group over the cyclotomic tower does not determine the integral subgroup in (2). The result provides a finite, rank-zero target whose exponent must accommodate each attained level. Its size and its conductor depend on the constructed companion and the interval; it does not bound all original primes.

The product principal polarization of $\operatorname{Res}_{L/\mathbf Q}B$ restricts to a polarization $\alpha$ of $A$. Geometrically, the orthogonal complement of the block-sum kernel consists of tuples constant on each block. Intersecting with $A$ gives one copy of $B[T]$ per block, hence $A[\lambda]\subseteq\ker\alpha$ by the full diagonal description. Thus $\alpha$ factors through $\lambda$. The pairing on $\Sha(A)$ obtained by composing Cassels–Tate duality with $\alpha$ kills $\Sha(A)[\lambda]$ in its polarized argument, even though the Rosati involution sends $\lambda$ to $1-\tau^{-1}=-\tau^{-1}\lambda$. This particular pairing supplies no upper bound for (1). The dimension is $[F:\mathbf Q](T-1)$.
