# R2200 — The sharp sum of all elementary-divisor costs by mixed orbit polytopes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-sharp-sum-of-all-elementary-divisor-costs-by-mixed-orbit-polytopes.md)。以下保留全部证明正文。

# The sharp sum of all elementary-divisor costs by mixed orbit polytopes

The orbit argument for [one projected vector](../notes/2026-12-12-orbit-polytopes-and-the-exponential-dimension-cost-of-visibility-in-geometric-powers.md) has a simultaneous form. In particular it removes the elementary-abelian and number-of-generators restrictions of [the separate rank cost](../notes/2026-12-11-the-separate-rank-cost-of-every-elementary-divisor-of-a-tate-shafarevich-capitulation-kernel.md). The first theorem holds also at $p=2$.

## Integral lattices and every independent cohomology class

Let a finite group $G$ act on a finite-rank free abelian group $M$. Take a subgroup of $H^1(G,M)$ isomorphic to
$$
                     \bigoplus_{i=1}^s\mathbf Z/p^{m_i} ,
                     \qquad m_i\ge1 .
$$
Then
$$
      \boxed{\qquad \sum_i(p^{m_i}-1)\le
       \operatorname{rank} M-\operatorname{rank}M^P,\qquad}             \tag{1}
$$
where $P$ is any Sylow $p$-subgroup of $G$. In fact one may replace the right side by the dimension of the span of the values of the restricted cocycles representing the given generators. The assertion applies to every subpacket as well.

By restriction and corestriction our classes are still independent with the same orders over $P$. Let $c_i:P\to M$ be representing cocycles, with $c_i(hg)=c_i(h)+h c_i(g)$. Form the lattice polytopes
$$
                  Q_i=\operatorname{conv}\{c_i(g):g\in P\}
                            \subset M_{\mathbf R}.
$$
They contain zero. Each value belongs to the kernel of the averaging projector, since its projection as a function of $g$ would be a homomorphism from a finite group to a rational vector space. The dimension of $\sum_i Q_i$ is the dimension of the indicated span.

For nonnegative integers $k_i$ count
$$
 F(k_1,\ldots,k_s)=\#\left(M\cap\sum_i k_i Q_i\right).
$$
This is a polynomial of total degree at most $\dim(\sum_i Q_i)$, including on the coordinate faces, by the Bernstein–McMullen multivariate Ehrhart theorem (see [Theorem 2.1 of Haase, Juhnke-Kubitzke, Sanyal and Theobald](https://www.math.uni-frankfurt.de/~theobald/publications/mixedehrhart1.pdf)). On the counted set there is an action of $P$ by
$$
                       y\longmapsto h y+\sum_i k_i c_i(h)
                              \quad (h\in P).
$$
Indeed it permutes the vertices in each original orbit under the corresponding affine action and respects Minkowski sums. A lattice fixed point would make $\sum_i k_i c_i$ a coboundary. Therefore throughout the integer box $0\le k_i<p^{m_i}$, except for the origin, all orbits have size divisible by $p$. At the origin the count is one. Apply the mixed forward difference at zero with orders $p^{m_i}-1$ in the respective variables. It is $\pm1\bmod p$, since only the origin contributes. Every polynomial of total degree below $\sum_i(p^{m_i}-1)$ has this mixed difference zero. This proves (1).

The bound is sharp for arbitrary lists: use a product of cyclic groups of orders $p^{m_i}$ and the direct sum of the augmentation ideals of their respective integral regular representations, inflated to the product. On each such ideal the augmentation exact sequence gives a class of order $p^{m_i}$ since the invariant regular sums have augmentation divisible by that order. Inflation is injective. Equality in (1) also implies that the sum of the cocycle polytopes spans the whole nonfixed real space and the top mixed difference for those orders is a $p$-unit.

## Consequences for the original usual groups

Let $A$ be an abelian variety over a number field $k$ and $F/k$ finite Galois with $A(F)[p]=0$. Suppose a subgroup
$$
     C\simeq\bigoplus_i\mathbf Z/p^{m_i}
          \subset\ker\big(H^1(k,A)\longrightarrow H^1(F,A)\big)
$$
is given. Then, for a Sylow $p$-subgroup $P\subset\operatorname{Gal}(F/k)$,
$$
     \operatorname{rank}A(F)-\operatorname{rank}A(F^P)
                               \ge \sum_i(p^{m_i}-1).                \tag{2}
$$
Inflation-restriction identifies the restriction kernel with $H^1(\operatorname{Gal}(F/k),A(F))$. Passage to the Mordell–Weil lattice modulo torsion is injective on its $p$-part since the torsion group has order prime to $p$. The rank of the invariant lattice is the indicated point rank by exactness of averaging over $\mathbf Q$. Thus (2) follows. The condition on torsion is important for this proof.

Now let $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $p$ any sufficiently large good prime, and let $U/K$ be finite Galois with $U/\mathbf Q$ Galois and $E(U)[p]=0$. Let $c$ be a complex conjugation and $B=U^{\langle c\rangle}$. Take **any** subgroup with the displayed elementary divisors of the original rational Weil–Châtelet kernel over $B$. Then
$$
               \operatorname{rank}E(B)-2\ge \sum_i(p^{m_i}-1).         \tag{3}
$$
Indeed restriction to $K$ is injective on the $p$-part and its image is in the positive conjugation eigenspace. Multiplication by $\sqrt{-3}$ gives an isomorphic negative packet, also killed in $U$ since all CM endomorphisms are defined over $K$. The union is direct since $p$ is odd. Apply (2) over $K$ to the doubled packet, using $\operatorname{rank}E(U^P)\ge\operatorname{rank}E(K)=4$. The rank over $U$ is twice the rank over $B$ by the same CM exchange of signs. This proves (3) at **both** prime types. If $U/K$ is a $p$-extension the torsion condition is automatic: a nonzero $p$-torsion subspace over $U$ would give nonzero fixed points for the $p$-group, contradicting $E(K)[p]=0$.

More locally suppose $H$ is normal in $\operatorname{Gal}(U/K)$ and normalized by $c$. Put $j=v_p(|H|)$. The subfield $U^H$ is Galois over $\mathbf Q$ and transfer from $U$ to $U^H$ shows that the given packet multiplied by $p^j$ vanishes there. The same multiple thus dies over $(U^H)^{\langle c\rangle}$ by quadratic transfer. Hence
$$
             \operatorname{rank}E((U^H)^{\langle c\rangle})-2
                  \ge\sum_i (p^{(m_i-j)_+}-1).                       \tag{4}
$$
The statement (4) uses normality over $K$.

For a large split $p$ and a prescribed positive even number of independent usual classes of order $p^m$, [the actual two-generator construction](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md) realizes (3) with equality. It therefore minimizes the new point rank among **all** such Galois reflection fields without $p$-torsion. For a mixed packet its construction with two largest orders $P>L$ and all others equal to $L$ likewise realizes the separate lower bound. These statements concern actual rational classes and the whole point lattice. In particular if the usual divisible corank is positive, killing its $p^m$-torsion at once in any field covered by (3) requires at least $2(p^m-1)$ new ranks by even parity.

## Exact visibility dimension also at inert primes

Here is an additional consequence for the [orbit projection comparison](../notes/2026-12-12-orbit-polytopes-and-the-exponential-dimension-cost-of-visibility-in-geometric-powers.md). The factor $f$ in its two bounds (1)–(2) can be replaced by $1$ also at inert primes. In particular if the central CM order acts integrally on the geometric Tate lattice at $p$, the least dimension in the geometric power class making a given usual class of order $p^m$ vanish is $p^m$ at both prime types.

Only its finite averaging lemma needs improvement. At an inert prime keep its $g$-dimensional $K$-space $W$ and its Sylow $p$-group $P$ acting $K$-linearly with a fixed line. Let $T$ be the prescribed $\mathcal O_{K,p}$-lattice, $e$ the normalized $P$-average and $M$ a $P$-stable integral lattice in the underlying rational space completing to $T$ as constructed there. Set $M_0=M\cap\ker e$. Then there is an injection
$$
              eM/M^P\ \hookrightarrow H^1(P,M_0),\qquad
              ev\longmapsto [h\mapsto hv-v].
$$
Indeed changing $v$ by an element in $M_0$ adds a coboundary. If the class is zero, $v$ differs from a fixed vector in $M$ by an element of $M_0$. The source is finite $p$-primary, so it is unchanged by completion and identifies with $eT/T^P$. This is a module over the unramified quadratic integer ring. In particular a cyclic factor over that ring of order ideal $(p^b)$ supplies **two** independent additive generators of order $p^b$. Equation (1) now gives
$$
              2(p^b-1)\le\operatorname{rank}M_0\le2(g-1).
$$
Thus the integral projection cost is at most $\lfloor\log_p g\rfloor$, exactly as in the split case. Passing from $P$ to the finite image by coset summation and carrying out the two-slot argument gives the claimed refinement, with the same upper construction by a closed point of degree $p^m$.

The rank and dimension bounds give necessary costs for a hypothetical positive corank. The full original question still requires an upper construction beating a necessary cost, or a different input controlling unboundedly many primes.
