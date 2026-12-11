# R1866 — Unbounded Hecke degree on the second direction even at one receiving vector

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-unbounded-hecke-degree-on-the-second-direction-even-at-one-receiving-vector.md)。以下保留全部证明正文。

# Unbounded Hecke degree on the second direction even at one receiving vector

Use $p,q,r,a$ and the oriented edge convention of [the first incoming trace](../notes/2026-12-11-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md). Fix sufficiently large $p$ and then sufficiently large $q$ depending on $p$. We let $r$ tend to infinity in the stated progressions. All fields below are functions of the remaining $r$-direction, with values in the reduced covectors of their receiving lattices.

Write $T$ for the **unnormalized** $q$-neighbor adjacency, acting by the sum over all $q^2+1$ individual neighbors with the $r,p$ completions and old functional transported unchanged. Put
$$
            V_0(M,S)=\sum_{P\in X_q(M)} A_{M_P}(P^*,S)
                     =(q\eta(q))^{-1} B_{q\to r}(M,S).
$$
Use the actual double-logarithm field $A$ of (1) there. For every receiving lattice $M$ and every $0\ne b\in M/pM$, the functions on $X_r(M)$ given by
$$
                        (T^j V_0)(M,\,\cdot\,)(b)
                         \qquad(0\le j<L)
$$
are linearly independent over $\overline{\mathbf F}_p$ provided
$$
                 \boxed{\qquad
                  1\le L\le\frac{\log\log r}{2\log q}-C_{p,q}.
                   \qquad}                                          \tag{1}
$$
Here $C_{p,q}$ is fixed. Thus even scalar observation at one receiving lattice and one nonzero vector permits no recurrence of bounded degree in this adjacency before the final $r$-sum. In fact each individual line weight on every nonbacktracking path of the indicated lengths can be recovered on the active prime vectors.

## Unique rational normals for all lengths together

Define $V_j(M,S)$ as the sum over nonbacktracking paths of length $j+1$ ending at $M$ of the initial $A$ evaluated on the first outgoing edge and the transported $r$-direction $S$. A path is taken in the actual neighbor construction in the rational quadratic space, before dividing by isometry groups. This gives
$$
                V_1=T V_0,\qquad V_j=T V_{j-1}-q^2 V_{j-2}
                                             \quad(j\ge2).          \tag{2}
$$
For the first identity the excluded reversals sum to the outgoing row sum at $M$, zero in the $q$-direction. Indeed the sum of the logarithmic transform over all arguments at $q$ is zero for each fixed second direction, just as for one logarithm. For the next identities an excluded reversal can be inserted at the end in $q^2$ ways once the previous nonempty path is fixed. Both $p$-adic and $r$-adic data return unchanged.

Consider an actual path
$$
            M_0\longrightarrow M_1\longrightarrow\cdots
                                     \longrightarrow M_d=M
$$
of positive length $d$. Choose a prime-vector pair $\{\pm e\}$ on $M_0$ for which the first outgoing weight is supported. The vectors
$$
                   h_i=q^i e\in M_i,\qquad 1\le i\le d,
$$
are primitive at $q$, and $[h_i]_q$ is exactly the reverse direction to $M_{i-1}$. For the first step this is the nonzero-root condition and the neighbor bijection of the first incoming trace. At the next step the chosen direction is different from $[h_i]_q$. In the nonsplit four-dimensional space a nonzero isotropic line has no other isotropic line perpendicular to it, by Witt index one. Therefore $h_i\notin M_{i+1}$, while $q h_i\in M_{i+1}$ reduces to the reverse line there. This proves the assertion by induction.

The terminal vector $h=q^d e$ has norm $apq^{2d}$. No two retained labels, including labels from different lengths, determine the same rational line in the terminal space. Indeed proportionality would force the ratio $\pm q^{d-d'}$ by the norms, hence $d=d'$ by primitivity at $q$. The final reverse direction is determined by $h$, then division by $q$ recovers the preceding vector in the unique preceding neighbor. This reverses the entire path and recovers the initial pair of signs.

## Recovery from the remaining direction

At the second prime the normal line for the corresponding circle is that of $h$. For fixed $L$ the preceding distinct rational lines therefore give distinct pairwise nontangent circles for all sufficiently large $r$. On every such label the transported coefficient on the circle is (6) of the first incoming trace, with the appropriate initial decoration. A line weight at the first edge may be any element of its sum-zero line space modulo constants. If it is nonzero and $B(h,b)\ne0\bmod p$, the coefficient takes two different values on at least $c_{p,q}r$ points each, by the two simultaneous transport calculation there. The constant $c_{p,q}>0$ is independent of the path lengths. Indeed the $p$ and $q$ data used in the count are the fixed finite marked sources, the classes modulo $p$, and matrices of a prescribed determinant class modulo $q$. The argument only tests the nonzero Hodge residue of the input. There are no further congruences whose sizes grow with the path.

For each length $1\le d\le L$ there exists an active label at the given $M,b$. To see this take any terminal subpath of length $d-1$, and prepend one incoming edge at its starting lattice. The first incoming trace proves that a proportion at least $1-(p+1)/(p^2+1)+O_p(1/q)$ of all initial labels there are active. Transport $b$ unchanged on the $p$ completions. For $d>1$ exclude the one edge which would reverse the next step. That edge has $O_{\mathcal G}(p)$ labels out of $\gg_{\mathcal G}pq^2$, by the same shell estimate. There is still an active one, and the remaining factor $q^{d-1}$ in the normal is a unit at $p$.

Apply the separating-circle argument to the simultaneous list of all labels for lengths one through $L$. If the total field at $b$ vanishes, its individual coefficients must be constant on the points of each circle not shared by the others. The two different values above contradict this conclusion for every nonzero active assignment. This proves simultaneous recovery on the active labels. For any nonzero linear combination of the $V_j$ select a length with nonzero coefficient and the active label just constructed. Its actual first line logarithm is nonzero modulo constants, so the combination cannot vanish. The monic triangular relations (2) give the result for the powers of $T$.

We include quantitative details to justify (1) for varying lengths. The number $m$ of labels is at most $C'_{p,q}q^{2L}$ by the fixed prime-shell bound and path count. Nonzero pair Gram determinants have absolute value at most $4a^2p^2q^{4L}$, so taking $r$ larger suffices for transversality. On a selected circle there are at most $2(m-1)$ shared points. Given one simple point the second point exclusions in [the separating-circle proof, Section 2](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md) number $O(m^2)$, by counting the common tangents of pairs. For any allowed pair, directions avoiding every other circle number $2^{1-m}(r+1)+O(m\sqrt r)$, and the corresponding count for any one direction logarithm is $2^{1-m}(r+1)/p+O_p(m\sqrt r)$. Indeed each product in the character expansion has at most $2m$ roots before the degree-$p$ pullback, and at most $2mp$ afterwards. The $2^{m-1}$ terms carry the normalizing factor $2^{1-m}$, and the discarded roots are covered by the error. Hence the comparison only requires $2^{m}m\ll_p\sqrt r$ with a sufficiently small implied constant and $m^2=o(r)$. Inequality (1) with a sufficiently large $C_{p,q}$ ensures all those conditions.

## Where the fixed-level recurrence enters

For a covector field $F$ on this second direction with the same marking convention, write
$$
      \Lambda(F)_u=
          \sum_{[M]}\frac1{|\mathrm O(M)|}
             \sum_{Q_M(b)=ru}
                       \eta(\nu_M(b))F(M,[b]_r)(b)
$$
with zero input at zero reduction. Let $\psi=\chi_a\eta$ be the weight-three character. Set $\alpha=q^2\psi(q)=-q^2\eta(q)$, and let $T_q$ on sequences be $c_u\mapsto c_{qu}+\alpha c_{u/q}$, with nonintegral indices read as zero. Then
$$
                q\eta(q)\Lambda(TF)=(T_q^2-2\alpha)\Lambda(F).      \tag{3}
$$
In fact reverse the edges with the same stabilizer masses as in (4) of the first incoming trace. Write $c=\Lambda(F)$. The vectors on a neighbor outside the original lattice contribute $c_{q^2u}/(q\eta(q))-c_u$, by multiplying the vector by $q$ and excluding multiples of $q$. Those in the original lattice occur $q+1$ times for anisotropic reduction, once for nonzero isotropic reduction, and $q^2+1$ times for zero reduction. These add
$$
             c_u+q\mathbf1_{q\nmid u}c_u
                             +q^3\eta(q)c_{u/q^2}.
$$
Multiplication by $q\eta(q)$ and the displayed sign of $\alpha$ give (3). The $r$-direction was unchanged by the neighbor passage and by unit scaling at $r$.

Now $q\eta(q)\Lambda(V_0)=T_qG$ by the first incoming trace. Equations (2) and (3) imply
$$
             (q\eta(q))^{j+1}\Lambda(V_j)=T_{q^{2j+1}}G             \tag{4}
$$
by the Hecke recursion. In detail, its first odd step is $T_{q^3}=(T_q^2-2\alpha)T_q$, and the recurrence in odd powers has coefficients $T_q^2-2\alpha$ and $-\alpha^2$. Thus after applying $\Lambda$ the sequence lies in the fixed weight-three space of dimension $D$ independent of $r$. In particular the span of these $L$ fields loses at least $L-D$ dimensions under this final linear map. The independence in (1) alone does not show that its image is nonzero.