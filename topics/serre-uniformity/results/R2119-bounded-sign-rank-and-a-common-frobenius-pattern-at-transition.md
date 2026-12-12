# Bounded rank and a common Frobenius pattern on all short three-cycle primes

Retain the notation $M,G',W',V,T,P$ of [the forced Eisenstein sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md). In particular $J$ is a noncube and $G'$ uses all the actual fields other than $M$.

**Theorem (proved).** There are absolute $b,c>0$ and $C$ such that whenever $P$ is sufficiently large and $VT\le P^{2+b}$, all the following hold.

1. The **total** number of distinct actual fields, including $M$ if selected, is at most $C$. At least four different fields of class number greater than one each have $P_K\ge P^c$.
2. There is an odd subset of those fields with $P_K\ge P^c$ whose product sign is $\chi_M$. One can take its size at least three. Here and below the threshold $c$ may be decreased uniformly.
3. Every prime $q\nmid6VTP$ split in $M$ with nontrivial cubic partition character, away from true poles and with $q\le T^{6/7+c}$, splits in **every** selected field. More generally this conclusion for primes in the same range away from $6VTP$ and poles holds whenever the trace on a degree-one good model is nonzero.

## 1. Triviality of short signs

Choose $b$ small enough for the forced sign theorem. If a prime as in part 3 gives a nonidentity element $g$ of $G'$, then the genuine nonzero trace on the same good model satisfies
$$
              T^{3/7+a}\le W'(g)\le |a_q|\le2\sqrt q ,
$$
where $a>0$ is the gain in that theorem. The first inequality is uniform, and the others are the simultaneous normalizer trace test of [the octahedral theorem, §3](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md). Since $T\ge P^a$, this is impossible for $c\le a$ and large $P$. The field $M$ is already contained in the compositum defining $G'$. The specified partition condition gives the requisite nonzero trace since the three-cycle has nonzero trace modulo three.

## 2. From prime mass to rank

Apply [the interior mass theorem](R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) over $M$ to the cubic character of $M(\sqrt[3]J)/M$ and the norm pullback of the Gaussian quadratic sign, with parameter $C_0T$ for a sufficiently large absolute constant $C_0$. This gives primes with the partition condition in
$$
                         (C_0T)^\eta<q<(C_0T)^{1/2-\eta}
$$
of reciprocal mass at least $\eta$, for some absolute $\eta>0$. All lie in $P^\alpha<q<P^2$ for a fixed small $\alpha>0$, since $P^a\le T\le P^{2+b}$. Delete $6VTP$ at cost $o(1)$. Delete all true poles at cost $P^{-1/2+o(1)}$ by their congruences $P\mid q^2-1$. Part 3 therefore gives reciprocal mass at least $\eta/2$ of primes splitting in every field.

Take a fixed integer $k>3/\alpha$. Products of $k$ distinct such primes have reciprocal mass $\gg1$ in $[P^3,P^{2k}]$ after division by $k!$. Indeed repeated primes cost $o(1)$ by the lower cutoff and bounded sum of reciprocals on the original interval. They all have sign the identity and no prime divisor below $z=P^\zeta$, where $0<\zeta<\min(\alpha,1/100)$ is fixed.

Use the nonnegative upper sieve of [the moving field theorem, §3](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md) with $B=6V$ and **all** primes $q\le z$ not dividing $B$ forbidden. For its weight $U(n)$ put
$$
          \mathcal H(\psi)=
             \sum_{P^3\le n\le P^{2k},\,(n,B)=1}U(n)\psi(n)/n .
$$
Here $\mathcal H(1)\ll1$ by exactly the block main-term bound there. Indeed the full deleted density is at most $\prod_{q\le z}(1-1/q)\ll1/\log P$ and the harmonic interval costs $O_k(\log P)$. The upper truncations increase the product by a bounded factor, and the total endpoint error is $\ll P^{8\zeta-3+o(1)}$ by the support $d\le z^8$ and Möbius inversion at $B$.

For a nonidentity character of $G'$ even periodicity suffices. Choose $b<1/4$. After expanding $U$ and the coprimality restriction, the primitive character has conductor $\ll V\le P^{2+b}$. For each divisibility $de\mid n$ with $d\le z^8$, $e\mid\operatorname{rad}(B)$, the initial unweighted sum over multiples is $O(V)$ by complete periods. Partial summation therefore gives
$$
                        |\mathcal H(\psi)|\ll P^{8\zeta+2+b-3+o(1)}
                                                 =o(1)
$$
uniformly. Orthogonality and nonnegativity imply
$$
                1\ll \frac1{|G'|}\sum_{\psi\in\widehat{G'}}\mathcal H(\psi)
                       \ll |G'|^{-1}+o(1).
$$
This proves the absolute bound on $|G'|$, hence on the number of fields.

## 3. Retaining only substantial fields

On a sequence with $VT=P^{2+o(1)}$ pass to a subsequence with fixed field count and convergent ordered weights $\log_P P_K$. The fields themselves may move. Retain just those of positive limiting weight. By bounded count the new product is $P^{1-o(1)}$. All retained fields have class number greater than one by the class-number-one theorem in the forced sign proof. Apply that proof's theorem to the retained selection. At least four fields remain and their span contains $\chi_M$ as an odd product. This proves parts 1 and 2 with uniform exponents by contradiction, taking simultaneous diagonal sequences $b,c\downarrow0$ and using the octahedral lower bound as before.
