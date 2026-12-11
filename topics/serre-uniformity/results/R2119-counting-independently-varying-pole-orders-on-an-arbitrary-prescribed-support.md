# Counting independently varying pole orders on an arbitrary prescribed support

Fix a sufficiently large prime $p$ in any class, $s=(p-1)/2$ and $L=\lfloor(\log_2 p)/8\rfloor$. Let $S$ be a nonempty set of $n$ distinct rational primes. We consider actual non-CM nonsplit-normalizer invariants $J$ at $p$ with
$$
             \operatorname{den}J=\prod_{q\in S}q^{p d_q(J)},\qquad
            2\le d_q(J)\le D,\qquad
                    \log^+|J|+\log^2p\le H_* .
$$
No common base raised to different powers is assumed. Use the first-label tuples of [the oriented uniqueness theorem](R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime.md), normalizing at one prime in $S$. Fix one such tuple. The integer vectors $d(J)$ in it may vary freely subject to these bounds.

**Theorem.** Suppose $k>n$ and $R\ge1$ are integers satisfying
$$
                   (R+1)^k>(1+kDR)^n,\qquad
                   k\le L\quad\text{or}\quad R=1 .                  \tag{1}
$$
At any chosen $q\in S$, the number of distinct values of $d_q(J)$ satisfying
$$
                  d_q(J)\log q > C p^3 kR H_*/L                     \tag{2}
$$
is at most $k-1$. The absolute effective $C$ can be chosen uniformly in every parameter. This is a bound on the whole projection to that coordinate with no lower bound required at the other poles beyond the displayed initial range.

In particular when (2) holds at all $q\in S$, across **all** first-label tuples there are at most
$$
                                s^{n-1}(k-1)^n                      \tag{3}
$$
distinct invariants. Here are two regimes.

* If $3n\le L$, a sufficient lower bound in (2) is $C' p^3 n^{3/2}\sqrt D H_*/L$ and (3) holds with $k=3n$. In particular, in the box $D/2\le d_q\le D$ the count is independent of $D$ once $\sqrt D\min_{q\in S}\log q$ exceeds $2C' p^3 n^{3/2} H_*/L$.
* For arbitrary $n$, use $k=\lceil 8n\log_2(2nD)\rceil$ and $R=1$. This gives a count polynomial in $\log D$ for fixed $p,S$, with the exponent precisely the support size in this bound. The required lower bound on the individual logarithmic pole masses $d_q\log q$ is $O(p^3 n H_*\log(2nD)/L)$.

In fact the first-label tuple may be dropped in the projection statement if the exponent $n$ on the right of (1) is replaced by $1+(n-1)s$ and $k$ exceeds that number. In this case (3) still includes the factor for potentially different first-label tuples at the **same** denominator.

## 1. A relation adapted to one coordinate

Choose $k$ points with distinct values at a given pole $q$. Index them by $i$ and put $d_{i,r}=d_r(J_i)$. The $(R+1)^k$ choices of integers $0\le b_i\le R$ give at most $(1+kDR)^n$ different vectors $\sum_i b_i d(J_i)$. Take the difference $c$ of two choices with equal sum. This gives
$$
             0\ne c\in\mathbf Z^k,\qquad \|c\|_\infty\le R,\qquad
                          \sum_i c_i d_{i,r}=0\quad(r\in S).         \tag{4}
$$
If the first-label tuples are allowed to vary, first renormalize each point at $q$ so that its first label there is the identity. For every other $r$ replace the coordinate $d_{i,r}$ by $s$ coordinates, placing it in the position of the corresponding first label and setting all other positions zero. With $1+(n-1)s$ coordinates the same argument now gives (4) separately in each label at each $r$.

Take the common weights $w_l$ for $1\le l\le\lfloor3L/2\rfloor$ of [the two auxiliary colors theorem](R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths.md), with $\epsilon=1/16$. In the fixed-tuple case use the common embedding over $q$ with first label one. As in [the comparison of several depths](R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths.md) set
$$
                 Z_l=\prod_{i,j}V_{i,j}^{c_i(w_l)_j},\qquad
                 R_l=\prod_i(\sigma_{a_i}G(w_l))^{c_i},
$$
where $a_i$ are the second labels at **this one pole** and $V_{i,j}$ are the sign products at exponent twelve. These are global units in the real cyclotomic field $F$. Indeed the valuations of $Z_l$ above any $r$ cancel by (4), using the common first label or the separate equations in each label. This works in every embedding by translation of the order vector. The place over $p$ uses the zero weight sum, and the leading products are units by the choice of weights.

## 2. A failure at large depth

Let $a=\min_i d_{i,q}$. For each $l$ the expansion gives $v_q(Z_l-R_l)\ge la$ in the selected embedding. If $Z_l=R_l$ as algebraic numbers, then the minimum of
$$
                     l d_{i,q}+v_q(c_i),\qquad i\text{ with }c_i\ne0
$$
is attained more than once. Indeed the logarithms have exactly the displayed valuations plus the same $v_q(\Delta)$, by (2) of the two auxiliary colors theorem since $d_{i,q}\ge2$. If $R=1$ no equality can occur. For general $k\le L$, at most $k-1$ of the levels give equality by the distinct-slope argument of the comparison of several depths.

In particular, in either regime we may choose an integer $l$ in $[L/2,3L/2]$ for which $Z_l\ne R_l$. Since $\|w_l\|_1\ll p^{3/2}$, the same norm estimate as in §2 of that comparison gives
$$
         a(L/2)\log q
             \le \log|\mathrm N_{F/\mathbf Q}(Z_l-R_l)|
             \ll p^{3/2}\|w_l\|_1\sum_i |c_i| H_*
             \ll p^3 kR H_* .
$$
This contradicts (2). No matching of the other second labels was used.

## 3. Counting the invariants

For a fixed tuple apply the projection assertion at each coordinate. Their Cartesian product contains all the possible exponent vectors, hence there are at most $(k-1)^n$ denominators. For each denominator $N$, (2) at even one pole gives
$$
          \log N\gg p^4 H_*/L.
$$
This is greater for sufficiently large $p$ than the threshold $C_1(\log p)^{A_1}(p^{5/2}H_*+p^3)$ of [the four-translate theorem](R2119-four-translated-order-relations-and-simultaneous-elimination-of-both-finite-labels.md). Thus each denominator gives at most one invariant for this tuple. The number of tuples is at most $s^{n-1}$ by the normalization. This proves (3).

For $k=3n$ take $R=\lceil\sqrt{2kD}\rceil$, so $(R+1)^3>1+kDR$. For the second regime put $T=2nD\ge4$. Then
$$
             1+kD\le 1+9nD\log_2 T<T^8\le 2^{k/n}.
$$
These choices verify (1) and yield the stated consequences.
