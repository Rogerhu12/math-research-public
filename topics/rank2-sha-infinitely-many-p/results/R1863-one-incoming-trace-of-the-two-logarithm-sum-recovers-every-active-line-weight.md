# R1863 — One incoming trace of the two-logarithm sum recovers every active line weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-incoming-trace-of-the-two-logarithm-sum-recovers-every-active-line-weight.md)。以下保留全部证明正文。

# One incoming trace of the two-logarithm sum recovers every active line weight

Use $N=24300$, $a=28N$ and the lattice genus of [the explicit receiving lattice](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md). Take distinct primes $p,q,r$ with
$$
 p,q,r\equiv-1\bmod120,\qquad p,q,r\equiv1\bmod7,\qquad
                    q,r\equiv-1\bmod p .
$$
Take $p$ sufficiently large, then $q$ sufficiently large depending on $p$, then $r$ sufficiently large depending on $p,q$. Write $k=\overline{\mathbf F}_p$. In the [fixed-level weight-three test](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md) take $f=qr$ and the compatible marking signs. Let $G_m$ denote the reduced coefficient at index $m$.

We sum **all** incoming $q$-edges and all prime vectors on their sources, keeping the outgoing $r$ direction. At every fixed receiving lattice $M$ this partial trace is nonzero on $\gg_{p,q}r$ directions after evaluation at **any** prescribed nonzero $b\in M/pM$. More precisely the partial trace as a function of that direction determines the logarithm weights on every active $q$-line set, independently, up to additive constants. The number of independent line coordinates recovered on $M$ before scalar evaluation is $\gg p q^3$.

This rules out simultaneous harmonicity in the two directions already at the first incoming trace. The next weighted lattice sum, which is required for the usual-primary conclusion, is retained in (4) below.

## The mixed coefficients and the change of receiving lattice

Write $X_i(M)$ for the isotropic lines on $M/iM$ at $i=q,r$. Use $Q_M$ and its polar form $B$, and
$$
        R_M(p)=\{e\in M:Q_M(e)=ap,\ B(e,M)\subset 2a\mathbf Z\}.
$$
At each pair $\{\pm e\}$ take the fixed marking normalization and a ternary orientation as in [the full neighbor transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md). The circles $C_{e,i}\subset X_i(M)$ are the sections perpendicular to $e$. Their points are the $i$-lines on the marked elliptic curve attached to $e$. Denote the covector obtained by transporting $P_e z$ to the joint quotient by the two lines $U,V$ by $J_{e,U,V}(z)$, using the reduced linear polynomial of [the two-logarithm construction](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md). Here $P_e$ denotes orthogonal projection onto the ternary space, identified with the original trace-zero space. Set
$$
       j_{e,U,V}=J_{e,U,V}+J_{e,U,V}^{(p)}
$$
using the coefficientwise $p$-power. It has sum zero in $U$ for each fixed $V$, and in $V$ for each fixed $U$. Indeed the degree-$q$ and degree-$r$ quotients commute, so either sum is the full Hecke sum with eigenvalue zero, first on classes of nonzero Hodge residue by the logarithm formula and then on all classes by linearity.

For $P\in X_q(M), S\in X_r(M)$ define
$$
  A_M(P,S)=16\sum_{\{\pm e\}}
         \sum_{U\in C_{e,q},\ V\in C_{e,r}}
                    W_{e,q}(P,U)W_{e,r}(S,V)\,j_{e,U,V}.           \tag{1}
$$
The weights vanish when the corresponding argument lies on the circle. As in the one-logarithm transfer the zero vector gives zero weight. The plus sign in $j$ is important. Under the opposite ternary orientation the input is negated after Frobenius transport, the marking character changes sign, both line logarithms change sign up to constants, and the polynomial becomes $-J^{(p)}$. Their contribution is thus $+J^{(p)}$ with the original weights. The endpoint changes and simultaneous negation of the input give the same factor $16$ as in [the orientation calculation, Section 4](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). Hence the sum in question is
$$
 G_m=\sum_{[M]}\frac1{|\mathrm O(M)|}
             \sum_{Q_M(z)=qrm}
                  \eta(\nu_M(z))\, A_M([z]_q,[z]_r)(z).            \tag{2}
$$
Here $[z]_i$ is the projective reduction, with the stated zero convention, and $\nu_M$ is the common old marking functional.

For $P\in X_q(M)$ use the neighbor $M_P$ and reverse line $P^*$ of the full transfer. Carry the old marking normalization through the unchanged completions. The $r$ completions are unchanged as well, hence all remaining arguments lie on the same $X_r(M)$. Put
$$
                  B_{q\to r}(M,S)=
                      q\eta(q)\sum_{P\in X_q(M)} A_{M_P}(P^*,S).
                                                                         \tag{3}
$$
Then for all $u\ge1$, with a nonintegral index read as zero,
$$
  G_{qu}+q\eta(q)G_{u/q}=
        \sum_{[M]}\frac1{|\mathrm O(M)|}
               \sum_{Q_M(b)=ru}
                    \eta(\nu_M(b))\,B_{q\to r}(M,[b]_r)(b).          \tag{4}
$$

For a check, reverse the directed $q$-neighbors with their stabilizer masses as in the full transfer. At $b\in M_P\setminus M$ use $z=qb$. Its nonzero reduction specifies exactly $P$, and the $r$-line weight is invariant under simultaneous scaling. This gives $G_{qu}$. When $b\in M\cap M_P$ the directions to be counted are those perpendicular to $b$. A zero $q$-residue gives zero by the full row sum. A nonzero isotropic residue gives just its own line and hence the second term on the left. For an anisotropic residue the perpendicular circle contributes zero unless it has two intersections with the circle of the prime vector. In that case its sum gives a scalar times a difference at the two $q$-eigenlines by the circle calculation. The scalar is constant at fixed unary integer, ternary norm and old marking, because the ordered split matrices are conjugate and the direction logarithm is unchanged by the adapted change of chart. The two horizontal Artin permutations on the old orbits still cancel. They transport the $r$-weight up to a constant, killed by the full $r$-Hecke sum. This proves (4), including the imprimitive cases.

## Distinct normals after the first trace

For a fixed receiving lattice $M$ let
$$
      \mathcal I_M=\{(P,\{\pm e\}):P\in X_q(M),\
                              e\in R_{M_P}(p),\ e\notin M\}.
$$
These are exactly the pairs in (3) allowed by the nonzero-root condition at $q$. They identify with the pairs of signs of
$$
     h\in M'=\{z\in M:B(z,M)\subset 2a\mathbf Z\},\qquad
             Q_M(h)/a=pq^2,\qquad h\notin qM ,
                  \qquad h=qe .                                    \tag{5}
$$
Indeed $[h]_q=P$ is nonzero, and conversely the vector $h$ itself can be used as the local lift defining $M_P$. The old conditions transport since $q\nmid 2a$. The complement $e\in M$ gives precisely $B(e,P^*)=0$ at the source. This is the neighbor bijection of [the integral shell](../notes/2026-12-11-one-integral-quaternary-shell-at-p-times-q-squared-and-the-exact-number-at-every-direction.md) before selecting an affine direction.

In particular different pairs in $\mathcal I_M$ give distinct rational normal lines. Their $r$-circles on $X_r(M)$ have normals $h$ and are distinct and pairwise nontangent for large $r$. To see this, avoid the finitely many prime divisors of the nonzero Gram determinants of pairs in the positive definite shell (5). For fixed $p,q$ all these exclusions are finite. Triple intersections are allowed here.

For each index $i=(P,\{\pm e\})$ choose the fixed decoration at the source $M_P$ and put
$$
       W_i=\{\lambda\in k^{C_{e,q}}:\sum_U\lambda(U)=0\}/k\mathbf1 .
$$
The coefficients in (3) may now be allowed to vary separately. Replace the original $W_{e,q}(P^*,U)$ by any $\lambda_i(U)$ in $W_i$. Denote the resulting field of covectors by $\mathcal B(\lambda)(S)$. It is well defined since $j$ has sum zero on the $q$-lines. For $b\in M/pM$ write
$$
                I(b)=\{i\in\mathcal I_M:B(h_i,b)\ne0\bmod p\}.
$$
The active condition says precisely that $P_e b$ has nonzero Hodge residue. In the local model this residue is $\kappa n$ with $n=B(e,b)/(2a)$ and $h_i=qe$.

## Every nonzero line assignment varies on the second circle

Fix $i\in I(b)$, a nonzero $\lambda_i\in W_i$, and the marked source $x$ determined by $i$. Write $w=P_e b$ in the local trace-zero lattice modulo $p$. On the circle for this index the coefficient to be transformed at $r$ is
$$
                        d_i(V)=\sum_U\lambda_i(U) j_{e,U,V}(b).
                                                                         \tag{6}
$$
There are at least two distinct values of (6), each on $\gg_{p,q}r$ of the lines $V$. We give the details to ensure that the two transports used in this assertion can be prescribed at once.

For every marked target $y$ consider the lattice of marking-preserving morphisms from $x$ to $y$ with degree as norm. Prescribe simultaneously a class modulo $p$ of degree $-1$ and a class modulo $q$ of degree $r\bmod q$. In particular the second class is an isomorphism on $q$-torsion. The number of degree-$r$ morphisms for every such triple of target and classes is
$$
                       \frac{2(r+1)}{H}+O_{p,q}(\sqrt r),          \tag{7}
$$
where $H$ counts all the triples at this residue. This is the coset theta argument in Section 3 of the orientation calculation with $pq$ in place of $p$. At $p$ the local isometry uses multiplication by a unit in division coordinates, first adjusting the degree in $1+p\mathbf Z_p$. At $q$ the morphism lattice is the matrix lattice and two invertible residue classes of the same degree are taken to each other by determinant-preserving multiplication after matching the exact degrees with a congruence unit. All other completions are as before. The coset theta differences therefore have zero constants after every slash by local isometry, and are weight-two cusp forms on a common fixed level for $p,q$. Their prime coefficients are $O_{p,q}(\sqrt r)$ by the Ramanujan bound. Summing all counts gives $2(r+1)$ by the two scalar marked automorphisms. There are only finitely many possible residues of $r$ at the fixed primes.

Fix $y$ and one such $p$-class of the transport. On $y[q]$ form the vector of the $q+1$ values of $J+J^{(p)}$ on the transported $w$ after the further quotient by a line. This vector has sum zero and is nonconstant for large $q$ depending on $p$. Indeed the $p$-class transport preserves the nonzero Hodge residue. The single-prime coset count (4) of the orientation calculation, applied to this marked $y$ and degree $q$, gives all $\mathbf F_{p^2}$ values of $J$ on passage to a target with nonzero $h_1$. The lower-left coordinate there runs over the whole residue field by the radical conjugations at fixed degree. In particular its trace to $\mathbf F_p$ takes distinct values. All sources and $p$-classes in this check form a finite list depending only on $p$.

The permutation quotient of sum-zero functions on $\mathbf P^1(\mathbf F_q)$ by constants is simple even under $\mathrm{PSL}_2(\mathbf F_q)$. It is simple under $\mathrm{PGL}_2$ by the affine translation argument of [the finite Weil calculation](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md). If it had a proper nonzero $\mathrm{PSL}_2$-submodule, its conjugate by a nonsplit torus generator would form a direct complement. Indeed the generator has nonsquare determinant and the sum and intersection would be invariant under the full group. That generator would interchange the summands and have trace zero. But its permutation trace is zero because it has no fixed lines, hence the trace on the quotient is $-2$, a contradiction. The dot product on the quotient is nondegenerate.

The projective transports of the chosen $q$-degree class, as the matrix varies, form a full coset of $\mathrm{PSL}_2$. The differences of the orbit of the nonconstant vector span the whole simple quotient, since otherwise the orbit would be a single fixed vector. Thus pairing with any nonzero $\lambda_i$ takes at least two distinct values on that coset. By (7) each occurs on $\gg_{p,q} r$ lines $V$. This proves the assertion on (6). No independence hypothesis on the two successive quotient curves is used.

## Recovery and the number of active labels

Suppose $\mathcal B(\lambda)(S)(b)$ is zero for every $S$. At $r$ it is a sum of the circle transforms of the functions (6), with the same expression also on the inactive labels. The separating-circle argument of Section 2 of the orientation calculation forces each such function to be constant off the finitely many intersections with the other circles. More explicitly, one can compare any two simple points via a common partner using circles that meet this one at the prescribed pair and miss all the others. The construction needs pairwise nontangency and the fixed finite list, as verified after (5). This contradicts (6) for any nonzero active $\lambda_i$. Consequently
$$
       \boxed{\quad \mathcal B(\lambda)(\,\cdot\,)(b)=0
                \quad\Longrightarrow\quad
                 \lambda_i=0\quad(i\in I(b)).\quad}                 \tag{8}
$$
All active coordinates are recovered, even with arbitrary other coordinates. Varying $b$ recovers every coordinate since $h_i$ has nonzero residue modulo $p$ by its norm. In particular the rank of the covector-valued map is $(q-1)\#\mathcal I_M$.

The same comparison gives a quantitative statement. If one active assignment is nonzero, there are $\gg_{p,q}r^2$ ordered pairs of simple points on its circle with distinct values and satisfying the tangent exclusions in the separation argument. For each such pair $\gg_{p,q}r$ separating circles have nonzero sum even after deleting the two points. This uses the equal main terms for the direction logarithm values in that argument, since deleting the two fixed values only shifts the test by a constant. Each resulting circle arises from at most two orderings of the pair. Each point lies on $r(r+1)$ circles. Hence $\mathcal B(\lambda)(S)(b)$ is nonzero on $\gg_{p,q}r$ points outside the whole union of the circles.

Finally
$$
       \#\mathcal I_M=(q^2+1)
                \left(\tfrac12 C_{\mathcal G}(p-1)
                                      +O_{\mathcal G}(\sqrt p)\right)
$$
by the uniform prime shell count of the integral shell calculation. The vectors omitted on each edge belong to the norm-$p$ shell also on the receiving lattice and are perpendicular to the direction. Their number is bounded as in the binary-plane argument there. This proves the asserted rank lower bound.

For completeness the active count is uniform in every nonzero $b$. The vectors (5) reduce to nonzero isotropic vectors modulo $p$ since the normalized norm is $pq^2$. In $M'$ each of the nonzero isotropic classes occurs equally often up to $O_p(q)$. Indeed at $p$ the lattice is unimodular and the integral isometry group is transitive on the nonzero isotropic reductions by Witt extension over $\mathbf F_p$ and lifting an orthogonal matrix at odd $p$. The coset theta differences at the fixed modulus $p$ are thus weight-two cusp forms. Their coefficients at $pq^2$ are $O_p(q)$ by the same bound, now at a fixed factor times a prime square. The removed multiples of $q$ number $O_p(1)$. Since $M'$ agrees with $M$ locally at $p$, the projective quadric there has $p^2+1$ points, and a nonzero $b$ is perpendicular to either one or $p+1$ of them. Therefore
$$
            \frac{\# I(b)}{\#\mathcal I_M}
                 =1-\frac{d_b}{p^2+1}+O_p(1/q),
              \qquad d_b\in\{1,p+1\}.
$$
Every actual logarithm assignment in (3) is nonzero in its quotient because the root is supported and the logarithm surjective. This proves the stated nonvanishing at every nonzero scalar test $b$ before (4). The argument keeps $S$ free on the receiving lattice. It does not force a nonzero coefficient after the norm and lattice summations in (4).