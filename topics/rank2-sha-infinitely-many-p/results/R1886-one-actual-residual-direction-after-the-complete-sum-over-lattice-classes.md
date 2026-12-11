# R1886 — One actual residual direction after the complete sum over lattice classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-actual-residual-direction-after-the-complete-sum-over-lattice-classes.md)。以下保留全部证明正文。

# One actual residual direction after the complete sum over lattice classes

Use one auxiliary prime $r$ in [the weight-three construction](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md). Set $N=24300$, $a_0=28N$, and take successively sufficiently large primes
$$
         p,r\equiv-1\bmod120,\qquad p,r\equiv1\bmod7,\qquad
                              r\equiv-1\bmod p .
$$
After choosing $p$ and **before** choosing $r$ take a sufficiently large prime $s\nmid 2a_0Np$ and put $a=a_0s^2$. Use $r\ne s$. The level is fixed as $r$ varies, but can depend on $p,s$. Use the old marking character and signs of [the complete transfer](../notes/2026-12-11-one-fixed-lattice-map-for-the-full-neighbor-trace-and-its-exact-overlap-at-every-index.md).

There are rational realizations of the contributing lattice classes in one common quadratic space, fixed independently of $r$, for which the following holds. For $u\ge1$ and an isotropic direction $S$ in the common reduction modulo $r$, let
$$
   D_{u,S}=
      \sum_{[M]}\frac1{|\mathrm O(M)|}
        \sum_{\substack{b\in M,\ Q(b)=ru\\ [b]_r=S}}
                             \eta(\nu_M(b))\,\mathcal A_M(S)(b).    \tag{1}
$$
The expression uses the complete marked fields and original weights, specified in Section 1. In particular the observation is just the **one actual projective direction of the vector**. There are no ideal continuation indices, chosen first edges, separate classes or further residual coordinates in a column. Zero reduction gives zero contribution. The row sum is exactly the original coefficient $G_u$ at parameter $a$.

**Theorem.** There is a constant $C_{p,s}$ independent of $r$ such that on the rows $1\le u\le C_{p,s}\sqrt r$, at least $\gg_{p,s} r^2$ columns of (1) have an entry supplied by just one pair $\{\pm b\}$ in the entire sum over lattice classes and that entry is nonzero. In particular
$$
                   \operatorname{rank}_k(D_{u,S})\gg_{\epsilon,p,s}
                                   r^{1/2-\epsilon}
                         \qquad(k=\overline{\mathbf F}_p).          \tag{2}
$$
All choices of the rational realizations are made once, after combining the isometric copies with their complete orientation factors.

## 1. Separating the prime-vector pairs by the unary square

At $a_0$ use the lattice $M_0$ and prime vectors of [the one-vector calculation, Section 1](../notes/2026-12-11-the-complete-prime-coefficient-at-one-explicit-quaternary-lattice-and-one-vector.md). For each pair $\{\pm e\}$ one has
$$
       Q(e)=a_0 p,\qquad B(e,M_0)\subset2a_0\mathbf Z,\qquad
                       n_e(b)=B(e,b)/(2a_0)
$$
where $B$ is the polar form. At the actual source $e=(0,p)$ and $n_e$ is the unary coordinate. Take the sublattice
$$
                    M=\{b\in M_0:s\mid n_e(b)\}.
$$
It is exactly the new lattice of parameter $a$ in the coordinates $(w,n)\mapsto(w,sn)$, choosing the roots at $p,r$ to be $s$ times the previous roots. This is the subseries identity of [the unary square calculation](../notes/2026-12-11-the-fixed-weight-three-form-under-hecke-trace-and-square-changes-of-the-unary-parameter.md). The form and every weight on this subseries are unchanged, including the marking, the linear polynomial and the line logarithm. At $p,r$ this inclusion identifies the full completions. The distinguished vector $e_s=s e$ has norm $ap$ and $B(e_s,M)\subset2a\mathbf Z$. Its orthogonal lattice $L=e^\perp\cap M_0$ is unchanged.

For every sufficiently large $s$ the only vectors of $M$ of norm $ap$ with this divisibility are $\pm e_s$. Indeed for another such vector its projection $v$ onto $L_\mathbf Q$ satisfies $B(v,L)\subset2a\mathbf Z$, so lies in $2aL^\vee$ for the polar dual. If nonzero, $Q(v)\gg_L a^2$, contradicting $Q(v)\le ap$. The list of $L$ is fixed at $p$. Also
$$
                           M_0=M+\mathbf Z(e_s/s)
$$
since $n_e(e)=p$ is a unit at $s$. Thus any isometry between two of the new lattices extends to an isometry of the old lattices carrying the corresponding pairs to one another. Conversely every such isometry restricts to the new lattices. In particular the new automorphism group is the old stabilizer of the pair. This argument uses only the sublattices actually arising from the old pairs and needs no converse local shell criterion at $s$.

Applying orbit-stabilizer to the old mass formula (4)–(5) of the complete transfer therefore gives precisely (1), with one representative of every resulting integral isometry class. Use $\nu_M$ induced from the old marking and
$$
  \mathcal A_M(S)=16\sum_{U\in C}
                 W(S,U)\big(J_U-J_U^{(p)}\big),                    \tag{3}
$$
where $C$ is the single circle perpendicular to $e_s$ and $W$ is zero on it. The two orientations, both signs and all endpoint changes have already been included. In particular the covector is the original one of the pair with the full normalization. The old congruence $pQ(b)\equiv-\nu_M(b)^2\bmod120$ holds by restriction. The masses are units at large $p$, uniformly even for the new lattices, since the finite automorphism groups embed into $\mathrm{GL}_4(\mathbf F_3)$ by the torsion-free principal congruence kernel. No varying-level Sturm estimate is needed.

## 2. Positive density of genuine nonzero directions

Fix one of the new lattices $M_1$ and a residue $b_p\in M_1/pM_1$ with unary coordinate nonzero modulo $p$. Such elements exist by the integral extension at $p$ or by the old lattice model. For all large $r$, the values
$$
                     d(U)=(J_U-J_U^{(p)})(b_p)
$$
are nonconstant and sum to zero. The sum is the full $r$-Hecke relation $a_r(E)=0$. For nonconstancy use the degree-$r$ morphism count of [the orientation calculation, Section 3](../notes/2026-12-11-circle-sums-separate-the-true-logarithms-after-summing-every-prime-vector-of-a-fixed-lattice.md). The nonzero Hodge residue allows all lower-left residues by radical conjugation at a target with nonzero derivative. The values of $J$ there run through $\mathbf F_{p^2}$, so their differences with their $p$-th powers are nonconstant. The lattice inclusion at $p$ is an isomorphism, so this uses exactly the old input.

We give a density bound for (3). Apply an $\mathbf F_p$-linear functional on the coefficient values giving nonconstant $d(U)$ in $\mathbf F_p$. Work in the rational chart $C=\mathbf P^1(\mathbf F_r)$ of [the logarithmic potential](../notes/2026-12-11-the-logarithmic-potential-on-the-quaternary-cone-and-its-tangent-correction.md). Off this circle the transformed value up to a nonzero scalar is
$$
                         \sum_{U\in C}d(U)\ell(\det(X_S,X_U))
$$
with the nonzero logarithm $\ell:\mathbf F_{r^2}^\times/\mathbf F_r^\times\to\mathbf F_p$. Subtract the most frequent value from all the $d(U)$. This changes nothing since the determinant classes as $U$ varies run once through the quotient and the sum of the logarithms is zero. The new coefficients still sum to zero since $r+1=0$ in the coefficient field. At most $(1-1/p)(r+1)$ of them are nonzero. Use a rational coordinate taking a zero coefficient to infinity.

Let $\chi(t)=\exp(2\pi i\ell(t)/p)$ and choose representatives $0\le m_U<p$ for the new coefficients at finite $U$. The multiplicative character sum of
$$
                             \chi\Big(\prod_U (z-U)^{m_U}\Big)
$$
over $\mathbf F_{r^2}$ has absolute value at most $(h-1)r$ by the Weil bound, where $h\le(1-1/p)(r+1)$ counts the nonzero exponents. The polynomial is not a $p$-th power because the coefficients are nonconstant. Omitting the rational arguments costs $O(r)$. Wherever the logarithmic sum vanishes the displayed character is one. Taking real parts gives
$$
         \#\{S:\mathcal A_{M_1}(S)(b_p)\ne0\}
                          \ge \frac{r^2}{2p}-O(r).                  \tag{4}
$$
This use of a single circle takes place after all isometries of each lattice have been accounted for.

## 3. A common coordinate system and short representatives

All the lattices in (1) lie in the old rational space $V$. Choose integral representatives there. At every prime outside a fixed finite set they agree locally. Choose one odd prime $t\nmid 60aNp$ of agreement and unimodularity. Take a rational vector $v$ integral and nonzero modulo $t$ with $Q(v)=0\bmod t$, using isotropy in dimension four. Apply the rational reflection
$$
                         b\longmapsto b-B(b,v)v/Q(v)
$$
to all representatives other than $M_1$, transporting their data along the isometry. Positivity ensures $Q(v)\ne0$ in $\mathbf Q$. Any $b\in M_1$ also in one of these other realized lattices satisfies $B(b,v)=0\bmod t$, since its reflection is integral at $t$. In particular prescribing $B(b,v)\ne0\bmod t$ excludes such intersections. All these choices are fixed independently of $r$, which we take outside the new finite set of denominators. They leave every summand and the original direction on each lattice intact under the chosen identifications. There is one common projective quadric of size $r^2+1$ at $r$.

For a fixed positive quaternary integral form the number of vectors of norm $m$ is $O(\sigma_1(m))$. Indeed its ordinary theta series has weight two on a fixed level. The Eisenstein coefficients are bounded by a fixed sum of twisted divisor sums in absolute value, including the usual level combinations in weight two. The cuspidal coefficients are $O(m)$ already by boundedness of $y|f(x+iy)|$ and taking $y=1/m$. We use this estimate also on fixed overlattices after a fixed integral scaling.

At a direction $S$ take the integral lattice
$$
       \mathscr L_S=\{b\in M_1:b\bmod r\in S\},
                    \qquad Q_S=Q/r .
$$
Its determinant is a fixed constant times $r^2$ since the lattice index is $r^3$. For any sufficiently small fixed $c>0$, the number of directions with a nonzero vector of $Q_S$-length $\sqrt{Q_S(b)}<c r^{1/4}$ is
$$
                O_{p,s}\left(\sum_{u\le c^2\sqrt r}\sigma_1(ru)\right)
                              \ll_{p,s} c^4 r^2.                    \tag{5}
$$
Indeed such a vector cannot be zero modulo $r$ and it determines its direction. Here $\sum_{u\le U}\sigma_1(u)\ll U^2$. Choose $c$ small enough that the bound in (5) removes at most half the lower bound (4) for large $r$. On the remaining directions the last successive minimum is $O_{p,s}(r^{1/4})$ by Minkowski's second theorem.

For each remaining direction in (4), choose $b\in\mathscr L_S$ with
$$
         b=b_p\bmod p,\qquad \nu_{M_1}(b)\in(\mathbf Z/60)^\times,
                           \qquad B(b,v)\ne0\bmod t .
$$
All three conditions are possible by the Chinese remainder theorem since $[\!M_1:\mathscr L_S\!]=r^3$, the old functional is surjective and the polar form is nonsingular at $t$. Reducing one such vector by $60pt$ times four independent vectors realizing the successive minima gives
$$
                             1\le Q_S(b)\le C_{p,s}\sqrt r          \tag{6}
$$
with all the congruences intact. It has nonzero reduction at $r$ for sufficiently large $r$ since the bound is less than $r$. The value in (1) from the two signs of this vector is nonzero by (4), oddness of $\eta$ and linearity. Its rational line cannot give a vector of that norm in a different class by the chosen condition at $t$.

## 4. All same-norm collisions up to the square-root range

We show that only $o(r^2)$ directions in the entire list of classes admit any **nonparallel** pair of the same norm $ru$ in the range (6). Take a fixed lattice containing every representative, for example their sum. Multiply its form by a fixed positive integer so the inner product is integral. The enlarged lattice will be denoted by $A$, with inner product $\langle\ ,\ \rangle$. Its reduction still agrees with all representatives as a module at all sufficiently large $r$. We can overcount by allowing all norms $rn$ in the scaled form for $1\le n\le U$, where $U$ is a fixed constant times $\sqrt r$.

For a nonparallel pair $b,b'$ reducing to the same projective line, put $\langle b,b'\rangle=r h$, with $|h|<n$, and use $b'=k b+r y$ with $0<k<r$. As in (5) of [the equal-length calculation](../notes/2026-12-11-large-rank-after-the-final-lattice-sum-on-equal-length-paths-with-one-actual-initial-edge.md),
$$
     n k^2-2h k+n=0\bmod r,\qquad
     T=\operatorname{Gram}(b,y)=
       \begin{pmatrix}
                    rn&h-kn\\ h-kn&(n-2kh+k^2n)/r
       \end{pmatrix}.
$$
Thus there are at most two choices of $k$ per $(n,h)$ and $d=\det T=n^2-h^2$. The content $g$ of $T$ divides $\gcd(n,h)$. Indeed $r$ cannot divide all entries because $0<d<r^2$, and any other common prime power divides $n$ and $h$.

We give two estimates for the number of representations of such a binary matrix $T$ by $A$, with constants allowed to depend on $A$. First it is $O_\epsilon(d^{1+\epsilon})$ by reducing the binary basis, since the product of the two reduced diagonal entries is $O(d)$ and we can count the two norm shells independently. Second it is
$$
                           O_\epsilon(g^9 d^{1/2+\epsilon}).        \tag{7}
$$
Here are the details for the content dependence, extending the cyclic-discriminant proof of Section 3 of the equal-length calculation.

The binary discriminant group has elementary divisors $g,d/g$. For each saturation index $j$ with $j^2\mid d$ there are $O(g^2)$ possible subgroups of order $j$. Indeed specify the intersection with the first cyclic summand, then the projection to the second, then a homomorphism from that projection to the quotient of the first. For the saturated lattice $K$ of determinant $d_1=d/j^2$, the content is at most $g$ since its integral pairings include the original ones. The binary complement has determinant $d_2\ll_A d_1$. In fact if the gluing subgroup has order $l$, the two projections are injective and $(d_1/l)(d_2/l)=\det A$ in the inner product convention. Both projected subgroups therefore have bounded index and there are boundedly many choices of them. The number of binary complement classes is $O_\epsilon(d^{1/2+\epsilon})$ by the reduction count in the equal-length calculation.

It remains to count identifications of the projected subgroups reversing their bilinear pairings. If one exists, the others differ by pairing-preserving automorphisms of the projected subgroup $H$ in the discriminant group of $K$. The radical of its pairing has bounded size, since its orthogonal subgroup in the full discriminant group has order $d_1/l$. Write $H=\langle x\rangle\oplus\langle y\rangle$ with orders $m_1,m_2$, $m_2\mid m_1$. Here $m_2\le g$ since the ambient discriminant group has smaller elementary divisor at most $g$ and $H$ is a subgroup. The self-pairing of $x$ has additive order at least $m_1/(C_A m_2)$. Indeed its pairing character on $H$ has order at least $m_1/C_A$ by the radical bound, and restriction to $\langle x\rangle$ loses at most a factor $m_2$. Under an automorphism carrying $x$ to $b_1 x+b_2 y$, preservation of the self-pairing of $m_2 x$ forces
$$
                     m_2^2(b_1^2-1)\langle x,x\rangle=0
                                               \quad\bmod\mathbf Z.
$$
Thus $b_1$ satisfies a square-root-of-one congruence at a divisor of $m_1$ of index $O_A(m_2^3)$, allowing $O_{\epsilon,A}(m_2^3d^\epsilon)$ possibilities modulo $m_1$. There are at most $m_2$ choices of $b_2$ and $m_2^2$ possible images of $y$. The remaining identification of a glued lattice with $A$ contributes at most $|\mathrm O(A)|$. Combining these bounds and absorbing divisor counts proves (7).

For $\gcd(n,h)\le U^{1/20}$ the total count from (7) is $O_\epsilon(U^{3+9/20+\epsilon})$. For larger gcd there are $O(U^{2-1/20})$ pairs $(n,h)$ by summing the counts of common divisors, including at $h=0$. The first estimate gives $O_\epsilon(U^{4-1/20+\epsilon})$ for their contribution. Both bounds are $o(r^2)$ on taking $\epsilon$ small. This proves the collision estimate at the full scale of (6).

## 5. The matrix and the full sum

Remove these directions from the positive-density set of Section 3. For each remaining direction its chosen row (6) has only the two signs of $b$ throughout (1). The actual entry is nonzero. Conversely a given row in this range has at most $O_{\epsilon,p,s}(r^{3/2+\epsilon})$ nonzero columns by the quaternary scalar estimate over the fixed list of classes. A row basis must cover every nonzero column in its union of supports. This proves (2).

The extraction of the two signs is for a fixed direction on one row. Other directions on the same row have their prescribed contributions. Adding them all is still required to prove nonvanishing of the original ordinary-primary test.
