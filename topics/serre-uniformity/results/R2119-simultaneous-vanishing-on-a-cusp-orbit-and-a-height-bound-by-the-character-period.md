# Simultaneous vanishing on a cusp orbit and a height bound by the character period

**Theorem (proved).** Use any nonzero split direction in [the maximal odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md), including its version for arbitrary real markings. Let $d$ be the least common multiple of the orders of the characters used in this direction, and let $\epsilon_v$ be its signs on the real place and the actual poles. For $0<\delta\le 1/4$,
$$
 \boxed{\qquad
       \left|\sum_v\epsilon_v H_v\right|>\delta H
                 \quad\Longrightarrow\quad H\ll \delta^{-2}d p^3 .
       \qquad}                                                         \tag{1}
$$
Here $J=A/B^p$, $H=h(J)$ and $H_v=\log^+|J|_v$. The constant is absolute and effective. Thus for integral $J$ one may take the **least** such period, obtaining $H\ll dp^3$, in particular $H\ll p^4$ whenever there is a split direction. If a subspace of dimension $r\ge1$ uses characters of order dividing $d$ and misses a label, then $H\ll4^r dp^3$.

## 1. Several places with the same sign

Write $s=(p-1)/2$, $G=\operatorname{Gal}(F/\mathbf Q)$ for $F=\mathbf Q(\zeta_p)^+$, and $U$ for its subgroup of index $d$. Put $n=|U|=s/d$. Use the notation of the maximal odd quotient theorem. Take the binary representatives of the adjacent exponents, repeated over all the fibers. These exponents are $U$-invariant. Indeed the nontrivial components used for the half products have period dividing $d$, and inversion of the adjacent difference on the odd augmentation space preserves periodicity. The square relabeling there preserves the subgroup. The binary lift preserves the resulting literal equality of entries.

Consequently $W=\prod R_i^{b_i}$ is defined over $T_d=F^U$, by Galois permutation of the adjacent ratios. The leading coefficient $\lambda$ at the selected real cusp $c$ also belongs to $T_d$. To see this in the sine formula in §1 of the maximal odd quotient theorem, the exponent on distinguished opposite pairs is invariant under multiplication by $U$ and has sum zero. Indeed the color shift from scaling a pair is a square shift in $U$. A fixed multiplier in $U$ permutes representatives within each coset up to sign, and the product of these signs is independent of the coset, by transporting the representatives by a scalar. Thus the signs cancel over the cosets. The remaining overall sign in the real formula is rational. One may equivalently apply the argument to $\lambda^p$ since the real field has no nontrivial $p$-th root of unity.

Moreover $Z(P)=\sqrt{W(P)/\lambda}$ belongs to $T_d$. Squareness in the odd subfield $T=F^{G_2}$ is already proved, and $[T:T_d]$ is odd. Thus for
$$
                  Y:\quad Z^2=W/\lambda
$$
the point above $P$ and the coordinate $Z$ are defined over $T_d$. For a sum of directions the convention of taking the product and removing the square gives these same roots up to a global choice of sign, by the normalized square-factor rule in [the mass argument](R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md).

At every cusp $c'\in Uc$, use the transported parameter $w^p=Q$ with $Q$ the Tate parameter. The orders of $W$ there are equal and even and its leading coefficient is $\lambda$. Take the branch with the same leading sign at every such cusp. For each pole $q$ the $n$ places of $F$ visiting $Uc$ all have the same branch sign, since they are permuted by $U$ and the point above $P$ is fixed. The same holds over the real place, using the embeddings above the distinguished embedding of $T_d$. Hence when a place contributes to the selected sign it gives the full saving at $n$ places in the sum over $F$. We use both lifts to $\mathcal K=\mathbf Q(\zeta_p)$ with local degree weights as in the mass argument.

## 2. The linear system at fixed radius

Use the scaled integral basis $g_i$ of §4 of the maximal odd quotient theorem, with $1\le i\le ps$. Take $0<\eta\le1/10$ and
$$
   A_1=\lceil C p/\eta\rceil,\qquad M=p A_1,\qquad
   E_{c'}=p^2+|\operatorname{ord}_{c'} W|.
$$
There $\sum E_{c'}\ll sp^2$, so take $C$ large enough that this sum is at most $\eta s M$. In particular every $E_{c'}\le\eta dM$ since $W$ is defined over $T_d$ and $E$ is constant on every $U$-orbit of size $n$. With the independent monomials $j^a g_i Z^b$, $0\le a\le A_1$, $b=0,1$, impose vanishing on the selected branch at every cusp in $Uc$ to order
$$
                        L=\lfloor(2-4\eta)dM\rfloor-M.
$$
The number of equations is at most $n(M+E_c+L)\le(2-3\eta)sM$. There are at least $2sM$ variables.

We give finer size estimates than those needed in [the forced-zero argument](R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative.md). In $w$ a sufficiently small **constant** radius $\rho>0$ works at every cusp in every embedding. After taking off $w^{-p^2}$ from the pole bound for $g_i$, its supremum on this disk is at most a fixed power of $p$. In fact in [the basis formulas](R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md) the discriminant product units and their inverses at arguments of modulus at most $\rho$ are absolutely bounded, and the torsion terms away from the constant denominators have geometrically summable tails. The constant denominators use $|1-\zeta_p^i|^{-1}\ll p$ for $p\nmid i$. All summations and scaling introduce only polynomial factors. The normalized powers of $j$ cost $O(A_1)$ in logarithm.

The normalized series for $W$ is a product of $1-\zeta_p^i w^l$ with integral powers by §1 of the forced-zero argument. At each $l\ge1$ the sum of absolute exponents is $O(p^2)$, by counting the $O(p)$ ratios each using $O(p)$ pairs, each pair contributing a bounded number of factors at that index. Thus the absolute logarithmic cost on the disk is $O(p^2\sum_{l\ge1}\rho^l/(1-\rho^l))=O(p^2)$, also for its normalized square root with either sign. At all cusps the leading coefficient of $Z$ before the monomial is removed costs at most $O(p\log p)$ in absolute logarithm by the sine products. At the imposed branches it is a sign. The coefficients through normalized index $k$ there have common denominator dividing $4^k$ by the binomial formula for the square root of an integral series with constant one. Indeed $\binom{1/2}{i}$ is integral away from two and $v_2(i!)\le i$.

The equations require indices $O(dM)$ by the bound on $E_c$. Cauchy's estimate on the constant circle and the common denominator therefore cost $O(dM)$ in logarithm. The cyclotomic integer box argument of [the polynomial bound](R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits.md) gives a nonzero $f$ with integral coefficients of logarithmic sizes
$$
                              O(\eta^{-1}d M)                           \tag{2}
$$
in every embedding. The logarithm of the number of variables and that of the field degree are absorbed in $O(dM)$.

## 3. Derivatives and the norm

Set $f_h=(2pj(j-1728)d/dj)^h f$, $0\le h\le p$. All integrality assertions and the loss $hp$ in each Laurent order hold as in §1 of the forced-zero argument. The logarithmic errors at infinity on the branch of a cusp $c'$ are now
$$
                       O(\eta^{-1}dM+E_{c'}).                           \tag{3}
$$
Indeed on nested annuli of fixed positive radii in $w^{1/2}$ the coefficient of the derivation costs $O(p)$ in logarithm, and a margin of order $1/p$ per differentiation adds $O(\log p)$. The cost of $p$ derivatives is thus $O(p^2)$. The order cutoff on an intermediate circle costs $O(M+E_{c'}+hp)$, plus $O(L)$ on the selected branches. All of these fit (3).

For the compact part where $H_\infty\le C_0p$, use the maximum principle on each component over the disk bounded by $|j|=\exp(C_1p)$ with $C_1$ sufficiently large. On this circle the parameter moduli are between two fixed positive constants within the chosen inner radius. Each $E_{c'}\le\eta dM$ by the period bound in §2. Thus (3) there, including the Laurent poles on the circle, is $O(\eta^{-1}dM)$ for every branch. The same bound holds in the compact part by regularity away from the cusps. Omitting the small real saving there costs at most $O(ndM)=O(sM)$ in local logarithms.

Choose the sign of greater mass, so $H_+>(1+\delta)H/2$. If some $f_h$ does not vanish at the lift, summing as in (4) of the forced-zero argument gives
$$
       n(M+L)H_+\le (sM+\sum E_{c'}+s hp)H
                                 + O(sp\eta^{-1}dM).
$$
With $\eta=\delta/100$ this gives $H\ll\delta^{-2}dp$. Otherwise $f$ has multiplicity at least $p+1$ at the lift. Its nonzero integral polynomial norm to $\mathcal K(j)$ has logarithmic coefficient sizes $O(p^2\eta^{-1}dM)$ by evaluating on $|j|=\exp(C_1p)$ and summing (3) at $h=0$ over the $2p$ sheets per cusp, using $\sum E_{c'}\ll sp^2$. The root multiplicity inequality of §3 of the forced-zero argument now gives (1). The missing-label assertion follows by Fourier inversion with $\delta=2^{-r-1}$.

Even the bounded-period estimate allows heights well above the linear lower bound. The sign alternative still permits a distribution with balanced masses at many true poles.
