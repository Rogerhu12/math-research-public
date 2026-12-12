# Nearly quadratic compulsory singular multiplicity at every small three-part level

**Theorem (proved).** Write $L_1=\log p$, $L_{i+1}=\log L_i$. In the two actual settings of [the stacked pairing theorem](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md) retain the low-place hypotheses and assume all conductor primes away from $6p$ have local unit character of order three. Make **no** Frobenius hypothesis on them. Use the same $N,d,g$. There are absolute constants $c,b,C>0$ such that at every sufficiently large inert $p$ with
$$
                   g\le\exp(cL_3L_4),\qquad H=\exp(b L_2 L_3),
$$
the following necessary condition holds. Fix a joint place above three, a primitive character $\xi$ of $\mathbf F_p^\times$ and the family of the actual marking. For $s\bmod p-1$ with $\gcd(s,p-1)\le H$, let $e_s$ count complex eigenlines in the invariant model for $\xi^s$ at which **some** prime of the stated conductor fails (2) of [the inversion theorem](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md). Count each line once per $s$, even when many primes fail. Then
$$
                          \sum_s e_s \ge p^2\exp(-C L_2 L_3).         \tag{1}
$$
In particular this is $p^{2-o(1)}$ required incidences, out of $O(p^2)$ possible ones, for every bounded three-part of $p+1$. The logarithmic indices are iterations, not bases.

## 1. An economical cyclic quotient

We detail the parameters since simply paying for $\tau(p-1)$ in the stacked argument would lose the assertion for individual levels. Put $R=\lambda(d)$. For an absolute $c_0>0$,
$$
                              \log R\ge c_0 L_2 L_3 .
$$
Indeed every prime $r\mid d$ has $r-1\mid R$, and every exact prime power in $d$ is at most $4R$ from the prime-power formula for the Carmichael function. So $d\le(4R)^{\tau(R)}$. Here $\log d\sim L_1$. If $\log R\le c_0 L_2 L_3$, the elementary bound $\log\tau(R)\ll\log(3R)/\log\log(9R)$ gives $\log\tau(R)<L_2/2$ for small enough $c_0$ and large $p$, contradicting this inequality.

Put $W=\exp(c_0 L_2 L_3/3)$. The cyclic quotient of order $R$ has either a cyclic quotient of order $R'\in[W,W^2]$ or one of prime order $R'>W^2$: multiply prime factors until first reaching $W$ if none exceeds $W$. Use the constants $M,l,D$ of §2 of the stacked proof and now $\theta=1/(32l)$. In this new quotient there is a set $Z$ of density at least $W^{-2\theta}$ whose product with **any** subgroup of order $<W^{1/2}$ has density at most $W^{-\theta/2+o(1)}$. For $R'\le W^2$ this is (4) of that proof. Otherwise all such subgroups are trivial and a subset of size $\lceil R' W^{-\theta}\rceil$ works.

For each $s$ of index at most $H$ the genuine good-system count is $O(\log p)$ as in §1 there, independently of inversion. For the small stabilizers use threshold $W^{1/2}$ and take the forbidden projected cosets for the at most $H$ possible indices, including the two signs. There are $O(H\log^2 p)$ of them. Choose $b>0$ sufficiently small that $H\le W^{\theta/8}$. Thus the translates of $Z$ still cost a proportion at most $W^{-\theta/4}$ after multiplication by all the forbidden cosets, for sufficiently large $p$.

We use the sharper elementary start count $d L_2^{-C_1}$ in §2 there. Indeed $\sum_{r\mid d}1/r\le\log\log\log p+O(1)$ over prime divisors, by Mertens up to $\log p$ and the bound $O(\log p)$ on the number of larger primes. Apply this to the same product $\prod_{r\mid d,\ r>l}(1-l/r)$. As before independent translates of $Z$ give sets $U,V$ avoiding the required ratios, with progression-start densities
$$
                       \rho\ge W^{-1/16} L_2^{-C_1},\qquad
                       \sigma\ge \tfrac12 L_2^{-C_1}.
$$
Use only the $l$ positions of these progressions as rows and columns. In particular the number of angular rows per radial index is at most $l\rho d$.

## 2. Dropping large indices at their actual rank cost

For uniform $s\bmod p-1$ one has
$$
             \Pr(\gcd(s,p-1)>H)\le\exp(-c_b L_3 L_4).                \tag{2}
$$
To see this put $u=b L_3$, $t=(\log u)/(4L_2)$. The logarithm of the $t$-moment of the gcd is at most
$$
                 \sum_{r\mid p-1}\frac{r^t-1}{r-r^t}
$$
over primes, by the independent geometric valuation tails truncated at the prime exponents. For $r\le L_1^2$ use $r^t-1\le t(\log r)\sqrt u$ and $\sum_{r\le x}(\log r)/r\ll\log x$, giving $O(\sqrt u\log u)$. Larger primes contribute $o(1)$ by their number and $t=o(1)$. Now $t\log H=u\log u/4$, proving (2).

Sample independent uniform radial lists with lengths $k_1,k_2$ as in [the sampling theorem](R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md). We have
$$
                  k_1k_2\ll_M g^2 W^{1/16}L_2^{2C_1}\le W^{1/8}.
$$
The initial formula (1) there defines all blocks even when a principal type would not be regular; use only the off-normalizer graph formula for this formal extension. With probability at least $3/4$ the stack has rank at least $N/(4l)$ by §3 of that proof. For a sum index $s$ outside the cutoff pay the entire block rank, at most $l\rho d$. By (2) the **expected sum** of these costs is at most
$$
        k_1k_2\, l\rho d\,e^{-c_b L_3L_4}
                  \ll_M N g L_2^{C_1}e^{-c_b L_3L_4}=o(N)
$$
by taking $c<c_b/2$. This cancellation of the thin left density is why one can work with every level.

## 3. Charging the remaining blocks

For each admissible $s$, decompose the genuine reduced invariant lattices into simultaneous good-prime Hecke primary summands as in [partial inversion, §§1–2](R2119-preserving-the-two-pairing-exclusions-through-nearly-linearly-many-cubic-primes-at-every-level.md). The total dimension on the left of the summands failing at some actual conductor prime equals $e_s$. Indeed the primary idempotents lift in the finite commutative algebra over a complete valuation ring after a finite coefficient extension, by lifting idempotents modulo the maximal ideal. One can use the reduction of the algebra itself: the kernel of its map to the reduced operator algebra is nilpotent modulo the maximal ideal, since operators mapping the lattice into its maximal-ideal multiple have topologically nilpotent products in the finite algebra. Equivalently the intersection of its fraction space with integral matrices differs from this algebra by a bounded denominator, so sufficiently long products are in the maximal-ideal multiple of the algebra. The lifted direct summand is free of the same rank before and after reduction, and in characteristic zero counts exactly the eigenlines reducing to those systems. Dual primary components are orthogonal across different characters.

Discarding them from the initial block costs rank at most $e_s$. On the others the inverse polynomials recover the projected initial columns from the genuine ones without enlarging spectral support. Thus the residual initial block has rank at most
$$
                       e_s+O(N\log p/W^{1/2})
$$
by the incidence bound with our threshold. This argument applies to the marked Hurwitz lattice as well: projection is at the actual marked level, and the polynomial at three is only used to evaluate the whole initial pairing.

The rank of the stack is bounded by the sum of the block ranks. Its expected value is therefore at most
$$
                    o(N)+\frac{k_1 k_2}{p-1}\sum_s e_s ,
$$
where the uniform error term from the small common supports is negligible by $k_1k_2\le W^{1/8}$. Comparison with the positive-probability lower bound in §2 proves (1).
