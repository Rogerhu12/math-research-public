# Small and large prime factors of the sixth-power comparison resultant

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

The [exact archimedean comparison](2026-12-05-the-exact-archimedean-comparison-for-the-positive-projective-minor.md) contains the following explicit positive integer in the original $B=6$ case. Let $d$ count the labels in each block.

For $B=6$ set $H_d=\prod_{i,j\le d}(j^6+27i^6)$. Then
$$
 \log H_d=6d^2\log d+O(d^2),\qquad
 \sum_{q\le d} v_q(H_d)\log q=3d^2\log d+O(d^2).
$$
The first equality follows from $j^6+27i^6\asymp\max(i,j)^6$ and summation. Factor each term as
$$
 (j^2+3i^2)(j^2+3ij+3i^2)(j^2-3ij+3i^2).
$$
The factors are the three conjugate-pair norms of the forms $j-\beta i$ where $\beta\in\sqrt{-3}\mu_6$, one from each pair. Each map $\mathbf Z^2\to\mathcal O_K$, $(i,j)\mapsto j-\beta i$, has fixed nonzero determinant and image of fixed finite index. For split $q$ outside the finitely many prime divisors of these indices, divisibility by a prime ideal $\mathfrak q^l$ pulls back to a lattice of index $q^l$. Its shortest nonzero vector has length $\gg q^{l/2}$ because the norm of a nonzero multiple of $\mathfrak q^l$ is at least $q^l$. Thus it has a basis of length $O(q^{l/2})$ by two-dimensional lattice reduction and the covolume formula. Counting fundamental domains in the box of side $d$ gives $d^2/q^l+O(d/q^{l/2}+1)$. Only $q^l\ll d^2$ can occur. There are six prime-ideal contributions across the three norms, counting both primes above each split $q$. The sum over $q\le d$ and $l\ge1$ of lattice errors, weighted by $\log q$, is $O(d^2)$: the $d/q^{l/2}$ sum is $O(d^{3/2})$ at $l=1$, $O(d\log d)$ at $l=2$, and $O(d)$ for $l\ge3$. The $1$'s contribute $O(d)$ by Chebyshev. Extending the geometric main sum beyond $q^l\ll d^2$ costs $O(d)$. For inert $q$ outside the indices, divisibility requires $q\mid i,j$, with total weighted contribution $O(d^2)\sum_q\log q/q^2$. The finite exceptional primes also cost $O(d^2)$: the fixed-index images and the same shortest-vector argument give $O(d^2/N\mathfrak q^l+d/(N\mathfrak q^l)^{1/2}+1)$ for each level. The fixed-progression prime number theorem now gives the second equality via $6d^2\sum_{q\le d,\ {\rm split}}\log q/(q-1)$. Since $\sum_{q\le d,\,{\rm split}}\log q/(q-1)=\frac12\log d+O(1)$ by the progression estimate proved in the cited projective-minor note, primes above $d$ carry the remaining $3d^2\log d+O(d^2)$, all split for $d$ sufficiently large. Each belongs to a positive quadratic value $O(d^2)$. The factorization concerns the explicit comparison expression. Divisibility of the original determinant by these large prime factors requires a separate argument.
