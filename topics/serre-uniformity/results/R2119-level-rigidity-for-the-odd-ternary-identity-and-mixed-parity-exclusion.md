# Level rigidity for the odd ternary identity and exclusion in mixed parity

Keep the notation of [the odd ternary identity theorem](R2119-integrality-and-height-on-the-odd-ternary-identity.md). In particular the original invariant is a cube, $f$ is its ternary rotation character, $\epsilon=\chi_{-3}$, and $r,s>37$ are distinct nonsurjective primes with distinct rotation characters $\chi_r,\chi_s$, $r\equiv3\bmod4$. Write $\lambda=\chi_r\chi_s$, $\delta_r=(\cdot/r)$, $n=rs$. Write $P$ for the product of **all** attained nonsplit-normalizer prime powers above 37, taking maximal depths. We use $o(1)$ along any sequence with $n\to\infty$.

**Theorem (proved).** If $f=\lambda\delta_r$, then
$$
                 J\in\mathbf Z,\qquad
                 h(J)\le n^{1+o(1)},\qquad P/n\le n^{o(1)}
$$
for sufficiently large $n$. Moreover if $s\equiv1\bmod4$,
$$
               h(J)\le r^{1+o(1)},\qquad P/r\le r^{o(1)}.           \tag{1}
$$
In particular in mixed parity the ternary discriminant exceeds every fixed power of $B$ on the degenerating sequences in [the central ternary twist theorem](R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md), including the critical threshold $W\ge B^{1/4-o(1)}$ with any enlarged selection.

**Proof.** In [the height bound for ramified products](R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters.md) take the two primes, and
$$
                      \Xi=R_3\chi_r\chi_s=\epsilon\delta_r.
$$
The stripped conductor is three. This gives the asserted integrality and height. By [R1838 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md),
$$
                  P\ll 2^{\omega(P)}(1+h(J)+\log P),
$$
and $2^{\omega(P)}=P^{o(1)}$ gives the first product bound.

Now suppose $s\equiv1\bmod4$. After integrality the actual two-division sign $\delta$ satisfies $\delta\chi_s\in\{1,\chi_{-4}\}$ by [R1927 (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), with unit denominator. Apply the same height theorem **only at $r$** with
$$
                    \Xi=\delta R_3\chi_r
                       =(\delta\chi_s)\epsilon\delta_r .
$$
It ramifies at $r$ and has stripped conductor at most twelve. Here $r$ tends to infinity: bounded $r$ gives at most finitely many non-CM invariants and then bounded exceptional primes by the fixed-level Faltings and Serre argument in the central ternary twist theorem. This proves (1) by the same period estimate.

Finally suppose $B\to\infty$, $W\ge B^\nu$ for fixed $\nu>0$, with the degenerating character as in that theorem. A polynomial ternary discriminant on a subsequence forces exactly the identity above, since $r$ is the only three-modulo-four prime of this pair. Choose an element positive on $\chi_r$ and negative on $\chi_s$, possible by their independence. Its sign on $\lambda$ is negative, and its negative product is at most $P/r$ even with the enlargement. Thus $W\le P/r\le r^{o(1)}\le B^{o(1)}$, a contradiction. $\square$
