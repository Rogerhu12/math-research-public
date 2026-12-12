# Residual valuation rank on good primes with no class-group term

Let $p$ be a sufficiently large actual exceptional prime of a non-CM $E/\mathbf Q$, with Cartan field $K$ and $H=h(j(E))$. Use the values $W_r$ of [the odd-gluing rank theorem](R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime.md) and the good primes of [the common twist](R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching.md), with $q>7$, $q\nmid fp$ split in $K$. Take one prime of $K$ over each such $q$ and use its normalized discrete valuation $v_q$.

**Theorem (proved).** For any fixed $\epsilon>0$, if
$$
                      H\le(2/3-\epsilon)p\log p,
$$
the matrix $(v_q(W_r))_{q,r}$ has rank at least $p^{1/2-o(1)}$ over $\mathbf F_p$. In particular this holds throughout $H=o(p\log p)$. It gives a matching of this size at good primes with valuations **nonzero modulo $p$**, and that many independent Kummer classes already over $K$. There is no loss to $\mathrm{Cl}(K)[p]$. The bound is in the integral range since any true pole alone costs at least $p\log(2p-1)$.

More generally, take any $M\ge p^\nu$ profiles for fixed $\nu>0$ and choose $0<\delta<\nu$. Besides the exclusions above, discard all $q\le p^{\nu-\delta}$ and any further set of at most $p^{\nu-\delta}$ rational primes. Let $R$ denote the remaining rational rank. For any odd prime $l$, writing $d_l$ for the rank modulo $l$ of this same matrix, one has
$$
 R\ge M p^{-o(1)},\qquad
 d_l\ge R\left(1-\frac{\log B_0}{\log l}\right),\qquad
 B_0=\max\left(1,\frac{3H/4+C\log p}{(\nu-\delta)\log p}\right) .    \tag{1}
$$
Here $C$ is absolute. In particular at every height, $l\ge B_0^{1+\epsilon}$ gives $d_l\ge\epsilon R/(1+\epsilon)$. One can exclude the prime $q=l$ itself in using this assertion by including it among the extra deletions.

## Proof

We first retain the constant in the height comparison. For each mark $m$ compare its values $D_{+,m}$ and $D_{-,m}$ from [the first-term calculation](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md). Over a common number field, at every archimedean place both have logarithmic positive part at most $2\log^+|j(E)|+O(\log p)$ by §3 there. At a true pole their valuations are at least $-2(-v_q(j(E)))$. At all other finite places their valuations are bounded below by $-C'v_q(2)$ with absolute $C'$. Thus taking the **maximum** over the pair and 1 at each place gives
$$
        h([1:D_{+,m}:D_{-,m}])\le2H+O(\log p).
$$
Omitting the first coordinate bounds the height of the quotient by this same number. Multiplying the three quotients gives
$$
                            h(W_r)\le6H+O(\log p).                  \tag{2}
$$

Since $W_r$ has norm one in an imaginary quadratic field, its archimedean absolute values are one. At a split prime the valuations are opposite and each local degree weight is $1/2$. Consequently on any set of rows under consideration,
$$
              \sum_q |v_q(W_r)|\log q\le 2h(W_r).
$$
By the common-twist theorem all entries there are divisible by 16. Dividing by 16 gives an integral matrix with the same rational and odd residual ranks. By (2), after the size cutoff its columns have $\ell^1$ norm at most $B_0$ with a suitable absolute $C$. The initial rational rank is at least $M p^{-o(1)}$ by that theorem, and the extra deletions cost at most $2p^{\nu-\delta}$ rows. This proves the first bound of (1).

Take a nonsingular $R$-rowed square minor of the divided matrix. Its determinant is divisible by $l^{R-d_l}$ by the Smith normal form, and has absolute value at most $B_0^R$ by the column norm bound and Hadamard's inequality. This gives (1).

For the stated height range take $\nu<1/2$ sufficiently close to $1/2$ and $\delta>0$ sufficiently small that $\nu-\delta>(3/4)(2/3-\epsilon)$. The full family has $M=p^{1/2+o(1)}$. Then $B_0\le(1-c_\epsilon)p$ for large $p$, giving $d_p\gg_\epsilon R/\log p$ by (1). A nonsingular residual minor gives the matching, and each independent column family gives independent classes in $K^\times/K^{\times p}$ since a $p$-th power has every discrete valuation divisible by $p$.
