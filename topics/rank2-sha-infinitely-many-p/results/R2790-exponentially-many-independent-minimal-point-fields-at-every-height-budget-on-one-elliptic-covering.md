# R2790 — Exponentially many independent minimal point fields at every height budget on one elliptic covering

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exponentially-many-independent-minimal-point-fields-at-every-height-budget-on-one-elliptic-covering.md)。以下保留全部证明正文。

# Exponentially many independent minimal point fields at every height budget on one elliptic covering

Fix any elliptic curve $E/\mathbf Q$. Let $n$ be a sufficiently large odd integer and $\pi:X\to E$ any given rational locally soluble $n$-covering. For every $H\ge C_E n\log(2n)$ there is a collection of $N$ closed points $R$ of degree exactly $n$ on this one covering, in the same prescribed covering linear system, such that
$$
\hat h(\pi(R))\le H,\qquad
\operatorname{Tr}_{\mathbf Q(R)/\mathbf Q}\pi(R)=0,\qquad
\log N\ge(1-O(1/n))H-O_E(n\log(2n)). \tag{1}
$$
The normal closures are distinct $S_n$-extensions of $\mathbf Q$ and are jointly linearly disjoint $A_n$-extensions over $\mathbf Q^{\rm sol}$. Every nonzero multiple of $\pi(R)$ generates $\mathbf Q(R)$. When the usual class has order $n$, the displayed source degree is the minimum. In particular there are at least $\exp(H/3)$ such independent point fields as soon as $H\ge C'_E n\log(2n)$ and $n$ is sufficiently large, with constants uniform in the original covering. The result uses no endomorphism or rank hypothesis.

R2786 exhibited fields distinguished by a list of small Frobenius tests. For the larger number in (1) we use the full rational parameter space of short sections and bound the number of its distinct divisors supported in any one normal closure.

## Counting short sections in one local residue class

Use the three fixed good primes and residue conditions of R2778 forcing $S_n$. Their combined modulus $h_0$ depends only on $E$. In the integral rational section lattice $\Lambda$ that result supplies $n$ linearly independent sections $v_i$ of archimedean supremum norm at most $\exp(-B_0+C_E\log(2n))$, where $B_0$ is the reference-divisor constant in the exact height identity there. It also supplies one representative $s_*$ of the required residue conditions within $h_0 n$ times this radius. For any $B\ge2$ consider
$$
s=s_*+h_0\sum_{i=1}^n a_i v_i,\qquad 0\le a_i\le\lfloor B\rfloor.
$$
Keep $a_1$ fixed at either zero or one so the first coefficient in the rational basis is nonzero. The resulting at least $\lfloor B\rfloor^{n-1}$ sections are projectively distinct, as their first coefficient is the same nonzero number. They are integral everywhere, keep the designated reductions, and have archimedean supremum at most
$$
\exp\big(-B_0+C'_E\log(2n)+\log B\big).
$$
It follows from (3) of R2778 that each gives a single closed point with normal closure $S_n$, trace zero, and image height at most $n(C'_E\log(2n)+\log B)$. Distinct sections up to scalar give distinct divisors. Take $\log B=H/n-C'_E\log(2n)$, increasing $C_E$ in the minimum height budget so $B\ge2$. The logarithm of the count of divisors is at least
$$
(1-1/n)H-O_E(n\log(2n)). \tag{2}
$$

## A field-uniform elementary bound for collisions

For every number field $L$ of degree $n$ over $\mathbf Q$ and every $U\ge0$,
$$
\#\{z\in\mathbf P^1(L):h(z)\le U\}\le(q+1)^n
$$
whenever $q$ is a rational prime with $\log q>2U+\log 2$. Indeed reduce all points at all places over $q$, modulo the ideal $q\mathcal O_{L_w}$ including its full ramification multiplicity at each place. Properness supplies well-defined projective reductions. If two distinct points had identical reductions, choose homogeneous coordinates locally of maximum norm one. Their determinant would have absolute value at most $|q|_w$ at all $w\mid q$. At other finite places the normalized determinant is at most one, and at infinity at most two. The global product formula on the nonzero determinant would then imply $h(z_1)+h(z_2)\ge\log q-\log2$, a contradiction. The product of the local numbers of residue classes is
$$
\prod_{w\mid q} q^{e_wf_w}(1+q^{-f_w})\le(q+1)^n.
$$
This proof is independent of the discriminant of $L$.

Consider now one normal closure $M$ occurring in (2). All its degree-$n$ point stabilizers in these faithful $S_n$ actions are conjugate since $n\ge7$. Thus choose one fixed degree-$n$ field $L_0\subset M$ and, from each of the different orbits with this closure, a representative in $X(L_0)$. Fix one such representative $R_0$. For each other representative put $P=R-R_0\in E(L_0)$. These points $P$ are distinct. Since $nP=\pi(R)-\pi(R_0)$ and both image heights are at most $H$, the canonical height norm gives
$$
\hat h(P)\le 4H/n^2.
$$
For a fixed Weierstrass equation, $h(x(P))\le 2\hat h(P)+C_E$, including the point at infinity with its projective $x$-coordinate. Take $U=8H/n^2+C_E$ in the elementary bound. Bertrand's postulate supplies a $q$ satisfying its strict lower bound and $\log(q+1)\le 2U+O(1)$. Since the $x$ map has degree two, the logarithm of the number of these representatives, hence of the number of these orbits with the same $M$, is at most
$$
16H/n+O_E(n). \tag{3}
$$
Subtracting (3) from (2) proves (1). Retain one orbit per resulting field. The joint disjointness and the assertion for every nonzero multiple of the elliptic image are proved in R2786 by the simplicity of $A_n$ and the exclusion of an $S_n$-orbit with torsion differences.

The exponential count is already available for the trivial covering. A use in the usual-primary finiteness question would have to distinguish the common Kummer class carried by the points from the abundance of their low-height fields.

## Sources

- [R2778, full short rational section basis and the exact height identity](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md).
- [R2786, independent alternating normal closures and fields of all nonzero image multiples](../notes/2026-12-12-stretched-exponentially-many-independent-low-height-point-fields-on-the-same-elliptic-covering.md).
