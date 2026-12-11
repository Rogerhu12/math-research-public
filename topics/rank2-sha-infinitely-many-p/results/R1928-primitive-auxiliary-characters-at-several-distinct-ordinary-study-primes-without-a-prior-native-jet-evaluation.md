# R1928 — Primitive auxiliary characters at several distinct ordinary study primes without a prior native jet evaluation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-primitive-auxiliary-characters-at-several-distinct-ordinary-study-primes-without-a-prior-native-jet-evaluation.md)。以下保留全部证明正文。

# Primitive auxiliary characters at several distinct ordinary study primes without a prior native jet evaluation

Let $q>5$ split in $K=\mathbf Q(\sqrt{-3})$, let $2\le j\le q-3$ be even with $q\mid\operatorname{num}(B_j)$, and suppose $q$ does not divide the class number of the maximal real $q$th cyclotomic field. Write $d=(j,q-1)$ and choose a study orientation. Use the complete old marked function $G$ for $E:y^2=x^3+225$ and its opposite integral Mellin series $F_q^-$ on the trivial tame character. Denote the derivative of order $j$ of the logarithm of the Weierstrass unit of this series at wild origin, modulo $q$, by $B(q,j)$. The statements below apply whatever the value of this residue.

Among split rational auxiliary primes $\ell\equiv1\bmod q$, there is a set of lower relative density at least
$$
            \frac{q-j+1}{q-1}\left(1-\frac{d^2}{q^2}\right)           \tag{1}
$$
for which at least one orientation at $\ell$ has the following property. Choose any character of **exact** order $q$ at that auxiliary prime. At every sufficiently high primitive wild study level, at least one original marked Fourier value in the primitive study orbit has a prime divisor outside any prescribed finite rational set. The unweighted old-curve derivative $B(q,j)$ has not been replaced by a derivative of a reference curve here. The finite-order auxiliary twist supplies a varying summand to precisely that physical residue.

## Nonzero reduction of the original transform

The reduced complete old function on the ordinary special fibre is nonconstant and has genuine poles: its marked residues are nonzero, and prime-to-$q$ old torsion specializes injectively. Let $L=\mathbf Q(\zeta_{q-1})$, fix its embedding in $\mathbf Q_q$ giving the Teichmüller roots, and take an integral $K$-basis of $\mathcal O_L$ (possible since $\mathcal O_K$ is principal). Write it as $\beta_1,\ldots,\beta_r$. In $E^r$ over $\overline{\mathbf F}_q$ consider the subgroup of points $([\beta_i]P)_i$ for $P$ on the $q$-primary étale axis, where each $\beta_i$ acts by its indicated $q$-adic value. Its Zariski closure is the full product. Indeed if its identity component were proper, Poincaré reducibility would give a nonzero map $E^r\to E$ with a scalar multiple vanishing on the whole closure. The endomorphism algebra of this ordinary CM reduction is $K$. Such a map would give an integral relation $\sum_i a_i\beta_i=0$ in $\mathbf Z_q$, because the étale points have unbounded order, with $a_i\in\mathcal O_K$ not all zero. This contradicts the $K$-basis property.

For every Teichmüller representative $u$ modulo the six rotations, write $u=\sum_i a_i(u)\beta_i$ and define the actual linear form $L_u:E^r\to E$ by these integral endomorphisms. For distinct representatives, $(L_u,L_v)$ is onto $E^2$, since $u/v$ is not a root of unity in $K$. The polar divisors of the distinct $G\circ L_u$ have no common components. Their sum is therefore a nonzero rational function on $E^r$. Restricted to the dense subgroup just considered, away from the poles and the origin, it is precisely the tame sum on a primitive study point of some order. No pole meets a nonzero primary point because the old order is prime to $q$. The set of these points remains dense after deleting any finite number of low levels (the closure is irreducible and positive-dimensional). It follows that some finite mass of the original $F_q^-$ is a unit. The normalization by the differential scalar of the study isogeny is also a unit at the opposite place. This proves that its Weierstrass unit is defined without dividing the whole measure by $q$. Frobenius acts on that unit by a marking monomial $X^c$; as $j\ge2$ its reduced logarithmic derivative lies in $\mathbf F_q$.

## The auxiliary Euler correction and its density

For any split $\ell\equiv1\bmod q$ away from the fixed primes, let $b_\ell$ denote the arithmetic CM generator for its chosen orientation. It permutes the old orbit. Write $A$ for its reduction in the differential embedding and $e$ for its principal exponent relative to $1+q$ in the étale embedding. The two residue coordinates are inverses. For an auxiliary character $\eta$ of order $q$, reduction at $q$ sends $\eta$ to one. The finite-level isogeny distribution over the nonzero auxiliary kernel, with all old marks retained, gives
$$
                \bar F_{q,\eta}^-=(AX^{-e}-1)\bar F_q^-
$$
up to nonzero constant and marking phase. This equality holds at all study levels. For $A\ne1$ the derivative of the logarithm of its Weierstrass unit is
$$
          B(q,j)+C_j(A)e^j,\qquad
          C_j(A)=-\frac{\sum_{k=1}^{q-1} k^{j-1}A^k}{1-A}.
$$
The identity is obtained from $D^j\log(1-AX)=-\sum_{k\ge1}k^{j-1}(AX)^k$ by grouping coefficients in characteristic $q$, with $D=X\partial_X$. The two orientations have the same $C_j$ since $C_j(A)=C_j(A^{-1})$ for even $j\ge2$.

The numerator has degree $q-1$, vanishes at zero and has exact multiplicity $q-j$ at one: its first $q-j-1$ positive Euler derivatives there and its value vanish, while the derivative of order $q-j$ equals $-1$. Thus at least $q-j$ among the $q-2$ residue coordinates outside $\{0,1\}$ give a nonzero correction coefficient. The coordinate $-1$ also vanishes, as $(2^j-1)B_j/j=0$ in the residue field. The nonzero coordinates occur in inverse pairs, and $q-j$ is odd, giving at least $q-j+1$. Fix one of these coordinates. Whatever the value of $B(q,j)$, at most $d$ of the $q$ possible $e$ make the complete derivative zero. In the two orientations the two principal coordinates are independent under the ray-class distribution: fixing $\ell\equiv1\bmod q$ restricts only their reductions modulo $q$, while their lifts modulo $q^2$ are separately free by the Chinese remainder theorem. This proves the lower bound in (1).

For the exterior assertion, form the product of the $q-1$ conjugate transforms $F_{q,\eta^c}^-$ over the nontrivial powers of $\eta$. All these factors reduce to the same series up to a marking scalar, hence the new unit derivative is $(q-1)(B(q,j)+C_j(A)e^j)$. The product has unramified coefficients and its Frobenius marking phase has logarithm zero at torsion arguments. Pair the product at inverse primitive wild characters and take its successive relative norms in $K\mathbf Q(\zeta_{q^m})^+$. If some finite set supported all its values along an unbounded sequence of levels, diagonal compactness would give compatible completed $S$-units at every fixed base. Valuations at $l\ne q$ vanish in this inverse limit by the unbounded local residue degrees. The nontrivial tame component $\psi=\omega^{-j}$ kills the two valuations above $q$. The completed ordinary global units descend from the real subfield, because the CM unit index is prime to $q$ and $K$ is disjoint from the full $q$-power cyclotomic tower. The explicit cyclotomic generator then forces the annular reading into the ideal of its Mellin series on the $\psi$ component; its augmentation modulo $q$ is $(1-q^{j-1})(a^j-1)B_j/j=0$. This contradicts the physical derivative just obtained. The norm-compatible circular generator, the polynomial correction and transfer back to each specified auxiliary character follow precisely as in [the full marked auxiliary norm calculation](../notes/2026-12-11-infinitely-many-primitive-auxiliary-tame-rays-inherit-the-nonzero-marked-67-obstruction.md); every occurrence of $58<67-1$ there only uses $2\le j\le q-3$ and the stated irregularity. All good-prime inputs are integral outside the fixed exceptions by the prime-to-old torsion separation, so the exterior valuations obtained are positive.

## Simultaneous distinct study primes

For any *fixed finite* set of distinct such study primes $q$, prescribe the old CM coordinate once and take the product of the ray-class distributions modulo $q^2$. Conditional on $\ell$ splitting in $K$ and $\ell\equiv1$ modulo their product, the pairs of residue and principal coordinates for the different $q$ are independent. For a single **common orientation** of the auxiliary prime, the proportion satisfying the test at every study prime is at least
$$
       \prod_{q}\frac{q-j_q+1}{q-1}
                      \left(1-\frac{\gcd(j_q,q-1)}q\right)>0.        \tag{2}
$$
The orientation initially ranges over degree-one prime ideals of $K$. Passing to rational primes where at least one common orientation works preserves this lower bound. At each $q$ the auxiliary character has order $q$ on this same axis; those characters are kept distinct as $q$ varies.

In particular $37$ and $103$ are additional ordinary study primes. The irregular pairs are $(37,32)$ and $(103,24)$, and the corresponding values of $d$ are $4$ and $6$. Miller's Theorem 1.1 gives $h(\mathbf Q(\zeta_q)^+)=1$ unconditionally for each. For $103$, (1) is at least $(80/102)(1-(6/103)^2)$; for $37$ it is at least $(6/36)(1-(4/37)^2)$. The construction can also include the previously evaluated $67$ on the same auxiliary prime ideals. [Kellner, Table A.3](https://www.ams.org/mcom/2007-76-257/S0025-5718-06-01887-4/S0025-5718-06-01887-4.pdf#page=39) [Miller, Theorem 1.1](https://arxiv.org/pdf/1407.2373#page=1)

These results prove moving exterior support for the primitive auxiliary values at the stated distinct study primes. They do not determine the unmodified native residues at $37$ or $103$, and the hypotheses on $q$ are not an infinitude theorem for the split study primes.
