# R4324 — An upper bound for rank-zero transgression by relations among actual capitulation kernels and an exact test for growing mixed point directions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-upper-bound-for-rank-zero-transgression-by-relations-among-actual-capitulation-kernels-and-an-exact-test-for-growing-mixed-point-directions.md)。以下保留全部证明正文。

# An upper bound for rank-zero transgression by relations among actual capitulation kernels and an exact test for growing mixed point directions

Use the $389\mathrm a1$ biquadratic Heegner rectangle in [the two-direction theorem](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). In the notation of [the finite-direction saturation theorem](../notes/2026-12-14-only-the-integral-saturation-of-finitely-many-homogeneous-point-directions-can-support-unbounded-rank-zero-transgression.md), fix a sufficiently large eligible study prime $p$, write $N=p^n$, and let $G=G_n=\Gamma/N\Gamma$. Let $\mathcal S$ be the finite stable set of homogeneous point directions from that theorem, including the two Heegner directions. Write $t=|\mathcal S|$. For a direction $\ell$, let $D_{\ell,n}/L$ be its degree-$N$ extension. In the common usual primary over $L$ put
$$
 K_{\ell,n}=\ker\big(\Sha(B/L)[p^\infty]\longrightarrow
                  \Sha(B/D_{\ell,n})[p^\infty]\big),\qquad
 A_n=\ker\left(\bigoplus_{\ell\in\mathcal S}K_{\ell,n}
                   \xrightarrow{\ \sum\ }\Sha(B/L)[p^\infty]\right).
$$
Here the coefficient curve is the rank-zero twist $B=E^{\epsilon_1\epsilon_2}$. The whole base primary in this display identifies with the original $\Sha(E/\mathbf Q)[p^\infty]$: quadratic restriction has degree prime to $p$ and the three companion rational primaries are zero outside the fixed exclusions. In particular the kernels compare classes in one and the same group. If $e(H)=\log_p\exp H$ for a finite $p$-group, with $e(0)=0$, then
$$
 e\left(H^2(G_n,B(J_n)\otimes\mathbf Z_p)^\Delta\right)
       \ \le\ (t-1)e(A_n)+O_{p,\mathcal S}(1).                 \tag{1}
$$
The constant is independent of $n$. Thus arbitrarily large orders in the actual ambiguous rank-zero transgression require a nonzero divisible subgroup of *relations* among classes of the original usual primary which capitulate along these finitely many directions. For example, if the mixed directions have bounded capitulation and the two pure directions have no common divisible capitulating subgroup, the entire left side is bounded.

For each fixed mixed $\ell$, let $m_{\ell,j}$ be the multiplicity of $\mathbf Q_p(\mu_{p^j})$ in the rational new point space of $D_{\ell,j}$ over $D_{\ell,j-1}$. There is an additional equality
$$
 \operatorname{length}_{\mathbf Z_p}K_{\ell,n}
       =\sum_{j=1}^n m_{\ell,j}+ O_{p,\ell}(1).                  \tag{2}
$$
Consequently the point rank in a mixed cyclic tower is unbounded exactly when a nonzero divisible subgroup of the original primary capitulates in its union. This applies separately to each actual homogeneous mixed direction; a zero of a characteristic series unsupported by growing point rank supplies only bounded kernels in (1).

## The invariant part of the saturation quotient

Keep $W=B(J_n)\otimes\mathbf Z_p$, $V_\ell=B(D_{\ell,n})\otimes\mathbf Z_p$, $S=\sum V_\ell$, $T=W\cap(S\otimes\mathbf Q_p)$, $C=T/S$, and $W_0=B(L)\otimes\mathbf Z_p$. The lattices are torsion free at the eligible primes, and invariants of any subgroup on a completed point lattice are exactly the corresponding completed point group over its fixed field. Indeed completion here is flat tensor product on a finitely generated abelian group. Since $S^G=T^G=W_0$ and $(W/T)^G=0$ (use the rational representation and saturation),
$$
 C^G=\ker(H^1(G,S)\longrightarrow H^1(G,W)).                   \tag{3}
$$
There is a natural map $A_n\to C^G$ with uniformly bounded kernel and cokernel.

To prove this, the cyclic restriction kernel on the Weil–Châtelet group identifies by inflation–restriction with $H^1(\operatorname{Gal}(D_{\ell,n}/L),V_\ell)$. It is locally trivial, by the local norm surjectivity in the finite-direction theorem at these nonanomalous ordinary primes, and thus equals $K_{\ell,n}$. Inflating to $G$ with coefficients $V_\ell$ is an isomorphism, since the perpendicular cyclic factor acts trivially and has no homomorphism to the torsion-free lattice. The natural homomorphism from $\bigoplus H^1(G,V_\ell)$ to $H^1(G,W)$ is the sum of these embeddings in the same Weil–Châtelet group, by inflation–restriction for $J_n/L$. Together with (3) this gives the map.

Put $U=\ker(\bigoplus V_\ell\to S)$. As proved in the finite-direction theorem, $U$ stabilizes at a fixed finite layer since the pairwise intersections of different character lines are finite. Up to bounded kernel and cokernel in positive cohomological degrees it can be replaced by
$$
 U^G=\{(P_\ell): P_\ell\in W_0,\ \sum P_\ell=0\}.
$$
For example, the norm of the fixed finite quotient through which $U$ acts is multiplication by its order in cohomology (where each group element acts as the identity), and its image on $U$ is in $U^G$. The inclusion of the trivial summand splits up to the same scalar. All bounded-exponent errors here have bounded order, since the fixed lattice and its cohomology, computed from two cyclic resolutions in a fixed degree, have bounded numbers of generators. In particular $H^1(G,U)$ is bounded since $H^1(G,U^G)=0$.

It remains to bound the kernel of
$$
 H^2(G,U)\longrightarrow\bigoplus_\ell H^2(G,V_\ell).
$$
After the preceding bounded comparison an element is a tuple of homomorphisms $G\to W_0/NW_0$ with sum zero. This is the usual natural description of $H^2$ of a trivial free lattice by characters with values in the rational lattice modulo the integral lattice (identify its $N$-torsion with $W_0/NW_0$). Take an integral basis $(g,h)$ adapted to a line, $h$ its trivial direction. The two degree-two cyclic restrictions of the old class represented by $(P_\ell,Q_\ell)$ are its values modulo $N_g V_\ell$ and $N V_\ell$, respectively. Hence $Q_\ell=0\bmod NW_0$ by saturation, and $P_\ell$ is a point norm modulo $NW_0$. For a mixed line the two-direction theorem on **all four** base point directions bounds this norm group inside $p^{n-O_{p,\ell}(1)}W_0$. Thus a fixed scalar kills all mixed homomorphisms. Of the remaining pure homomorphisms one factors through the first coordinate and one through the second coordinate, and their sum is zero. Both vanish. This proves the uniform bound, with the fixed-layer comparison included. The cohomology sequence for $U\to\bigoplus V_\ell\to S$ now proves the assertion following (3). In the cokernel argument an element which lifts back to $\bigoplus H^1(G,V_\ell)$ after bounded multiplication automatically lifts to $A_n$ because its image in $H^1(G,W)$ is zero.

## Integral operators on the whole saturation quotient

Choose primitive perpendicular generators $h_i\in\Gamma$ indexed by the directions, $1\le i\le t$. On $C$ one has
$$
 \prod_{j\ne i}(h_j-1)=0\qquad(1\le i\le t).                    \tag{4}
$$
Indeed the indicated product kills all rational point constituents of $T$ from the other directions. Its value therefore lies in $W^{h_i}=V_i$, hence in $S$, integrally. Choose $b$ so large that $p^b\Gamma$ is in $\langle h_i,h_j\rangle$ for every pair of different directions (closed subgroups in $\Gamma$). Let $I_b$ be the closed ideal in $\Lambda=\mathbf Z_p[[\Gamma]]$ generated by the augmentation ideal of $p^b\Gamma$. For every pair,
$$
 I_b\subset (h_i-1,h_j-1).
$$
It follows that $I_b^{t-1}C=0$. In a product of $t-1$ elements, express the first using two distinct candidate indices, and in each resulting term express the next using two indices not yet used in that term. Before the last step at least two remain. Every term then has $t-1$ distinct factors and vanishes by (4).

For fixed generators $g_1,g_2$ of $\Gamma$ put
$$
 P=\prod_{i=1}^2\left(\sum_{a=0}^{p^b-1}g_i^a\right),\qquad C'=P^{t-1}C.
$$
With $I$ the full augmentation ideal, $IP\subset I_b$ and hence $I^{t-1}C'=0$. If $p^h$ kills $C^G$, then $p^{(t-1)h}$ kills $C'$. Start with $I^{t-2}C'$ which consists of invariants; successively multiplying by $p^h$ puts the preceding power of $I$ into the part already killed. The map $H^2(G,C)\to H^2(G,C)$ induced by $P^{t-1}$ factors through $H^2(G,C')$ and equals multiplication by $p^{2b(t-1)}$. This bounds $e(H^2(G,C))$ by $(t-1)e(C^G)+2b(t-1)$. By (3) one can replace $e(C^G)$ by $e(A_n)+O(1)$. The finite-direction saturation theorem bounds the complementary image from the actual sum $S$ and ensures a bounded multiple of every invariant class of $H^2(G,W)$ comes from $T$. These statements yield (1). The groups $K_{\ell,n}$, hence also their relation groups, increase with $n$. Their unions are subgroups of finite direct sums of the cofinitely generated usual primary and are themselves cofinitely generated over $\mathbf Z_p$ by duality. Therefore unbounded exponent entails a genuine nonzero divisible subgroup of the relation group.

## The arithmetic cost of a growing mixed direction

Write $V=V_\ell$, $H=\operatorname{Gal}(D_{\ell,n}/L)$ and recall $\operatorname{rank}W_0=4$. The cyclic Herbrand quotient gives the exact formula
$$
 \operatorname{length}(W_0/N_H V)-\operatorname{length}H^1(H,V)
            =4n-\sum_{j=1}^n m_{\ell,j}.
$$
Indeed the trivial rank-one summand contributes $n$ to this difference. An integral model $\mathbf Z_p[\mu_{p^j}]$ of one nontrivial rational orbit has zero invariants and cyclic $H^1$ of order $p$ by reduction modulo $\zeta_{p^j}-1$. The ratio is insensitive to integral changes of finite index since the two Tate cohomology groups of a finite cyclic-group module have equal order. The multiplicities at previous levels persist by rational Galois descent of the point groups. Since $p^nW_0\subset N_HV\subset p^{n-O_{p,\ell}(1)}W_0$ at each fixed mixed slope, the first length is $4n+O_{p,\ell}(1)$. Substitution of $K_{\ell,n}=H^1(H,V)$ proves (2). Each sum is unbounded precisely when infinitely many rational point orbits occur. Bounded-rank mixed directions can therefore be discarded from $A_n$ at the cost of bounded errors.

The estimate leaves room for actual capitulation relations. In particular conjugate mixed lines have the same base kernels, as the action of each reflection on the only surviving base primary is scalar $-1$. Their anti-diagonal relations occur with a definite reflection sign. Formula (1) includes these relations; it does not assert that every such relation contributes to rank-zero transgression. Nor does the boundedness of this transgression alone exclude the extra original divisible group in the universal-point case on a pure axis.
