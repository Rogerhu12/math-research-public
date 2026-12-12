# A single trace-zero point on every deep line, including the solvable two and three towers

Let $p>73$, $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}(X)$ and $P\in X(\mathbf Q)$ an actual non-CM point on $E/\mathbf Q$. Fix any prime $r\ne p$, including $2$ or $3$. Use the targets $P_A$ with transported marking for cyclic subgroups $A$ of $E$. For a cyclic subgroup $A$ of order $r^k$ write $L_k=\mathbf Q(A)$ and $L_{k-1}=\mathbf Q(rA)$, using the compatible chain inside $A$. Let $m=m(r)\ge1$ be such that the $r$-adic image contains $1+r^m M_2(\mathbf Z_r)$. This may be taken independent of $E$ by K. Arai, [*On uniform lower bound of the Galois images associated to elliptic curves*](https://arxiv.org/pdf/math/0703686) (2007), Theorem 1.2.

**Theorem (proved).** Suppose
$$
                            r^{k-1-m}>4p(p-1).
$$
The single degree-zero class
$$
       D_A=\left[rP_A-\sum_{\substack{B\text{ cyclic of order }r^k\\rB=rA}}P_B\right]
                                              \in J(L_k)
$$
has trace zero to $L_{k-1}$ and is a faithful generator for the good Hecke action in the following sense. The homomorphism
$$
    \mathbb T_J\longrightarrow J(L_k)/{\rm tors},\qquad
                            T\longmapsto T D_A
$$
is injective for the integral good Hecke algebra $\mathbb T_J$ acting on $J$. In particular the rational rank gain at every such step is at least $g(X)$, on **every** line. If $k_0$ is the first depth satisfying this inequality, then $k_0=2\log_r p+O_r(1)$ and for every $n\ge k_0$
$$
   \operatorname{rank}J(L_n)-\operatorname{rank}J(L_{k_0-1})
                          \ \ge\ (n-k_0+1)g(X).
$$
For $r=2,3$ even the Galois closures of these fields are solvable. The assertion concerns individual fields without replacing them by the Galois closures.

## 1. Orbits and the trace

A depth-$j$ line is a point of $\mathbf P^1(\mathbf Z/r^j)$. If $j\ge m$, all lifts of its reduction modulo $r^m$ are conjugate by the principal congruence subgroup. In an affine chart this follows by translations by $r^m c$ and the subgroup is normal under a change of chart. Thus the orbit of the parent $rA$ has size $H\ge r^{k-1-m}$, and the stabilizer of each parent acts transitively on its $r$ children by the translations at depth $k-1$. In particular $[L_k:L_{k-1}]=r$. The centering sum is defined over $L_{k-1}$ and is the trace of $P_A$ as a divisor, proving the assertion for $D_A$.

If $T D_A$ is torsion, the same is true after replacing $A$ by every child of every parent in this orbit, since $T$ is rational. Subtract two such classes over the same parent and divide after applying the abelian logarithm. Then
$$
               dT\big(\log_J[P_B-P_{B'}]\big)=0
$$
for all children $B,B'$ of every one of the $H$ parents, at any fixed place over $p$.

## 2. Counting on just this orbit

For $r\ge3$ apply the disk and integral argument of [the full logarithm theorem](R2119-the-entire-lie-algebra-from-one-primitive-division-layer.md), now counting only these $H$ parents. A nonzero covector annihilating all the differences would give $6Hr(r-1)$ zeros by the ordered outgoing lines and Legendre markings. The bound for all zeros on the relevant disks is $8p(p-1)r(r+1)$, smaller by the assumed inequality. Consequently the logarithms of these differences span the entire Lie algebra.

For $r=2$, an ordered pair of distinct outgoing lines itself gives a Legendre marking, by the two nonzero two-torsion points generating the two lines. Use the curve $Z$ adding only this marking to $X$. It has degree $3p(p-1)$ over the $j$-line. The nonvanishing of $\alpha^*\omega-\beta^*\omega$ for the two quotient maps is exactly the trace argument in §1 there, with $2\sqrt2<3$. There are two allowed ordered pairs at each parent, giving $2H$ distinct zeros since the parent curves are non-CM. The Legendre disks of §2 there already carry the two lines, so their number is at most $(p-1)/2$ with the same larger radius; no other prime-to-$p$ marking is needed. The derivative zero count is at most $2g(Z)-2\le3p(p-1)$. The bound $2N+4p$ per disk with $N$ derivative zeros therefore gives at most
$$
                      6p(p-1)+2p(p-1)=8p(p-1)
$$
zeros in total. This is less than $2H$, giving the same span.

Thus $dT=0$ and $T=0$ by faithfulness of the differential in characteristic zero. The rank of the good Hecke algebra is $g(X)$ by multiplicity one as in the linked proof. The trace kills this entire orbit of $D_A$ and is multiplication by $r$ on points from the preceding field. This proves the relative rank assertion and its sum along any chain. Finally the projective Galois group at depth $n$ has an $r$-group as kernel over its image modulo $r$, and $\mathrm{PGL}_2(\mathbf F_r)$ is $S_3$ or $S_4$ for $r=2,3$ respectively. This proves solvability.
