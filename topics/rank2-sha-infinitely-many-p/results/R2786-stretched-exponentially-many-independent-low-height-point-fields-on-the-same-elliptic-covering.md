# R2786 — Stretched-exponentially many independent low-height point fields on the same elliptic covering

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-stretched-exponentially-many-independent-low-height-point-fields-on-the-same-elliptic-covering.md)。以下保留全部证明正文。

# Stretched-exponentially many independent low-height point fields on the same elliptic covering

Fix any elliptic curve $E/\mathbf Q$. For every sufficiently large odd $n$, on **each specified** rational locally soluble $n$-covering $\pi:X\to E$ there exist at least
$$
\exp\!\left(c\,\frac{\sqrt n\log n}{\log\log(3n)}\right) \tag{1}
$$
different degree-$n$ point fields $\mathbf Q(R)$, with a positive constant $c$ for the fixed curve, satisfying the following conclusions.

- All the normal closures have group $S_n$ over $\mathbf Q$. Over the fixed maximal solvable extension $\mathbf Q^{\rm sol}$ their groups are $A_n$, and they are jointly linearly disjoint there.
- The actual elliptic points $Y=\pi(R)$ have trace zero and $\hat h(Y)\ll_E n\log(2n)$, with a constant independent of the covering and the chosen field.
- For every integer $a\ne0$, one has $\mathbf Q([a]Y)=\mathbf Q(R)$. Thus these are low-degree non-torsion points on the fixed elliptic curve itself. For a usual class of exact period $n$, their source degree is the minimum possible.

In particular this applies at every sufficiently large prime on $389.a1$. It uses neither a CM endomorphism nor a rank assumption. A fixed finite set of totally split auxiliary places can also be retained with the quadratic upper bound of R2782, when its hypotheses hold.

## Many Frobenius types at each good place

Fix three good primes for the three cycle types forcing $S_n$ in R2778. At every further good prime $q\ge5$ we can prescribe at least $\exp(c_0\sqrt n)$ pairwise distinct partitions of $n$ for the Frobenius at $q$ in the same rational covering linear system. To see this take $k=\lfloor\sqrt n/8\rfloor$. For $1\le i\le k$, choose independently one of the following pairs of degrees:
$$
(4k+4i,\ 4k+4i+3),\qquad (4k+4i+1,\ 4k+4i+2).
$$
The two pairs have the same sum. Individual choices are distinguished in the resulting partition, since the degree intervals for different $i$ are disjoint. The sum of all selected degrees is $12k^2+7k$. Add the common remaining degree $n-12k^2-7k$, which exceeds all previous parts for sufficiently large $n$. All parts are distinct and tend to infinity uniformly. This gives $2^k$ types.

These types really occur in the reduction of the prescribed $|L|$. With any chosen finite-field origin, fix a group-trace target in $E(\mathbf F_q)$ for each degree so the total equals the group sum of the line bundle. A geometric point of exact degree $d$ with any such trace exists uniformly for $q\ge5$ and all $d$ large. The trace fiber has size $\#E(\mathbf F_{q^d})/\#E(\mathbf F_q)$, by the norm argument of R2774. The Weil bounds make this $\gg q^{d-1}$, whereas all proper subextensions together contribute $O(dq^{d/2})$, with absolute constants. Distinct degrees ensure distinct closed points. This realizes each partition by a squarefree divisor of the required linear equivalence class.

Take as additional primes the good primes $5\le q\le\log n$ other than the three fixed primes. By the prime number theorem there are $\gg \log n/\log\log(3n)$, and Chebyshev's bound gives $\sum_q\log q=O(\log n)$. Thus the simultaneous modulus including the three fixed primes is at most $n^{O(1)}$. R2778 realizes every independent choice of a partition at each of the additional primes on one global degree-$n$ divisor, with the asserted absolute height, trace and Galois group. The number of choices gives (1). If a fixed set of totally split places is prescribed, omit them among these primes and add their higher precision moduli separately as in R2782. The tagging moduli contribute only $O_E(n\log n)$ to that height bound.

## Distinguishing the normal closures

At $n\ge7$ the outer automorphism group of $S_n$ is trivial. In any one normal closure of group $S_n$, two faithful degree-$n$ actions identify it with the symmetric group in ways differing by conjugation. They therefore give the same Frobenius cycle partitions at every unramified prime. A distinct list of the imposed partitions gives a distinct normal field, not merely a different defining polynomial for one field.

A pair of distinct such normal fields intersects over $\mathbf Q$ in a solvable extension: its Galois group is a common proper quotient of $S_n$, or else both fields coincide. The Galois group of their compositum consequently contains $A_n\times A_n$. Because those two factors are perfect and the quotient is solvable, they remain linearly disjoint over $\mathbf Q^{\rm sol}$, each with group $A_n$. For any finite list this implies joint linear disjointness: the only epimorphisms from a product of the preceding nonabelian simple factors onto one $A_n$ factor through one coordinate, since distinct coordinate images commute and are normal. Induction proves the assertion for the collection.

## Exact fields of the elliptic images and their multiples

Write $R_1,\ldots,R_n$ for one of the orbits. Torsion difference on this orbit is a Galois-stable equivalence relation. The action is primitive, so if any distinct pair has torsion difference then all differences are torsion. In that case let $T$ be the finite abelian subgroup generated by all $R_i-R_j$ in $E$ of the normal closure. It has generator rank at most two. After choosing $R_1$, the faithful action on the orbit would give an embedding
$$
S_n\hookrightarrow T\rtimes\operatorname{Aut}(T).
$$
Indeed $g$ acts on all differences by its automorphism of $T$ and carries $R_1$ to $R_1+(gR_1-R_1)$, determining its action on every $R_i$. Restriction would inject $A_n$ into $\operatorname{Aut}(T)$, since the kernel from the translations is abelian. Some prime-power part $T_\ell$ would carry a faithful action of $A_n$, by simplicity. The kernel of the map $\operatorname{Aut}(T_\ell)\to\operatorname{Aut}(T_\ell/\ell T_\ell)$ is an $\ell$-group. This follows by filtering by the powers of $\ell$; every automorphism trivial on the first quotient is unipotent along this filtration. Thus $A_n$ would inject into $\mathrm{GL}_2(\mathbf F_\ell)$ (or a subgroup of smaller dimension). This is impossible: at $\ell=2$ this group has order six. At odd $\ell$ commuting involutions are simultaneously diagonalizable, so an elementary abelian two-group there has rank at most two; for $n\ge8$, $A_n$ contains one of rank three from the even products of four disjoint transpositions.

Every distinct pair of conjugates therefore has non-torsion difference. The equality $[a]\pi(R_i)=[a]\pi(R_j)$ would imply $[an](R_i-R_j)=0$ and hence $i=j$. Thus each nonzero multiple separates the entire orbit, proving the exact field assertion.

The Mordell–Weil shifts in R2766 produced independent fields by comparing different line bundles. Here all realizations can use the same specified line bundle. The conclusions also hold on the trivial covering, so the number and independence of these particular fields are compatible with a zero usual class.

## Sources

- [R2778, a full short rational basis on every elliptic Selmer covering](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md).
- [R2782, the optional simultaneous totally split local conditions](../notes/2026-12-12-quadratic-height-upper-and-lower-bounds-in-the-same-totally-split-minimal-point-fields.md).
- [R2766, comparison with point fields obtained through Mordell–Weil labels](../notes/2026-12-12-many-jointly-independent-minimal-splitting-points-on-one-rational-cm-torsor-at-one-prime.md).
