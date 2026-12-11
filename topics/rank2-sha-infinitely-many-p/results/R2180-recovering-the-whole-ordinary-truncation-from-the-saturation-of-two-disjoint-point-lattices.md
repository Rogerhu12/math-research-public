# R2180 — Recovering the whole ordinary truncation from the saturation of two disjoint point lattices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-recovering-the-whole-ordinary-truncation-from-the-saturation-of-two-disjoint-point-lattices.md)。以下保留全部证明正文。

# Recovering the whole ordinary truncation from the saturation of two disjoint point lattices

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p$ sufficiently large, split and good. Write $\Sha_0=\Sha(E/\mathbf Q)[p^\infty]$ for the ordinary primary group and assume $n=\dim_{\mathbf F_p}\Sha_0[p]>0$. For every $m\ge1$ there are two anticyclotomic planes $U_1,U_2/K$ of group $(\mathbf Z/p^m)^2$, with disjoint tame conductor supports, split over $p$ and the fixed bad places, such that their composite $W$ has the following integral property. Write $B_i=U_i^{\langle c\rangle}$ and $B=W^{\langle c\rangle}$ for a common reflection. Inside $E(B)\otimes\mathbf Z_p$ put
$$
 L_i=E(B_i)\otimes\mathbf Z_p,\qquad L=L_1+L_2,\qquad
 L^{\rm sat}=(L\otimes_{\mathbf Z_p}\mathbf Q_p)
                      \cap(E(B)\otimes\mathbf Z_p).
$$
Then there is an isomorphism, up to the ordering of the two fields,
$$
                         L^{\rm sat}/L\simeq\Sha_0[p^m].            \tag{1}
$$
The same formula holds for either single CM slot of the point groups over $K$. The full pair over the CM fields has two such factors. This calculation uses all *actual* points of the composite lying in the indicated rational subspace, with no assumption on new points in its other rational character components.

More generally choose as many of these planes as desired with pairwise disjoint supports and possibly different precisions $p^{m_i}$. In their common reflection field the saturation defect is canonically the group of relations
$$
 \frac{(\sum_i L_i)^{\rm sat}}{\sum_i L_i}
      \simeq
 \ker\left(\bigoplus_i \Sha_0[p^{m_i}]
                         \xrightarrow{\ \sum\ }\Sha_0\right).      \tag{2}
$$
If $m_1\le\cdots\le m_k$, projection to the first $k-1$ factors identifies this group with $\bigoplus_{i<k}\Sha_0[p^{m_i}]$. Only the final factor is used to cancel the sum. In particular for fixed $p$ the original primary is finite if and only if the indices in (1) are bounded in $m$. A finite witness is equality of the indices at two consecutive precisions. Such equality occurs if and only if the original primary is finite and has already reached its exponent at the smaller precision. Index one at the first precision gives the trivial primary.

## A general integral relation for a product Galois group

Let $F$ be a number field, $A/F$ an abelian variety, and $V_i/F$, $1\le i\le k$, finite Galois $p$-extensions which are **jointly** linearly disjoint. Write $V$ for the composite, $G=\prod_iG_i$ with $G_i=\operatorname{Gal}(V_i/F)$. Assume $A(V)[p]=0$. For the present calculation put
$$
 M=A(V)\otimes\mathbf Z_p,\quad M_i=A(V_i)\otimes\mathbf Z_p,\quad
 C_i=\ker\big(H^1(F,A)\longrightarrow H^1(V_i,A)\big).
$$
Then, canonically,
$$
 \frac{(\sum M_i\otimes\mathbf Q_p)\cap M}{\sum M_i}
       \ \simeq\
       \ker\left(\bigoplus_i C_i
                             \xrightarrow{\ \sum\ }H^1(F,A)\right). \tag{3}
$$
The numerator on the left is the saturation of the **sum**. Each individual $M_i$ is already saturated, being a fixed sublattice of the torsion-free lattice $M$. Everything also holds after applying a $G$-commuting integral idempotent coming from endomorphisms of $A$ over $F$.

Here is the map and its inverse. Flatness identifies $M_i$ with the invariants under all factors except $G_i$, and $M_0=M^G$ with the completed old points. By inflation-restriction $C_i=H^1(G_i,A(V_i))$. These finite groups are $p$-primary, and cohomology after tensoring by the flat $\mathbf Z_p$ identifies them with $H^1(G_i,M_i)$. The same statements hold for the full group $G$; all the inflation and inclusion maps agree with the actual elliptic restriction-kernel embeddings in $H^1(F,A)$.

For $t$ in the numerator, decompose $t=\sum_i x_i$ in the rational point space with $x_i\in M_i\otimes\mathbf Q_p$. For $g\in G_i$ define
$$
                      d_i(g)=(g-1)x_i=(g-1)t .
$$
Its value belongs to $M$ and is fixed by all other factors, hence belongs to $M_i$. These classes are independent of the rational decomposition. Indeed if $\sum x'_i=\sum x_i$, applying $g-1$ kills all terms except the $i$th, so $x'_i-x_i$ is old rational. Each $d_i$ is a cocycle, and their inflations sum to the coboundary of $t$ for $G$. Thus $([d_i])_i$ belongs to the relation group in (3). Replacing $t$ by $t+\sum m_i$ changes only individual coboundaries. If all the classes vanish, write $d_i=(g-1)y_i$ with $y_i\in M_i$. Then $t-\sum y_i\in M^G=M_0$, which is contained in $\sum M_i$. This proves injectivity.

Conversely suppose cocycles $d_i$ represent a relation. Their inflated sum is a coboundary $(g-1)t$ for some $t\in M$: this follows because $H^1(G,M)$ identifies with the actual full relative kernel, hence embeds in $H^1(F,A)$. The finite individual groups have zero first cohomology on $M_i\otimes\mathbf Q_p$ by averaging. Obtain $x_i\in M_i\otimes\mathbf Q_p$ with $d_i=(g-1)x_i$. The element $t-\sum x_i$ is old rational, so $t$ lies in the rational sum and maps to the given relation. This proves (3). For $k=2$ the relation group identifies with $C_1\cap C_2$ through $a\mapsto(a,-a)$. The product hypothesis in (3) requires joint linear disjointness of the whole finite family.

## Applying the integral identity to the ordinary primary group

At each precision $p^{m_i}$ apply [R2176](../notes/2026-12-11-arbitrary-depth-simultaneous-capitulation-of-prescribed-original-classes-in-two-generator-tame-fields.md) to an elementary-divisor basis of the full truncated original group. At each choice all earlier conductor primes can be avoided. These square planes $U_i/K$ are jointly linearly disjoint: their successive intersections with the preceding composite are everywhere unramified abelian $p$-extensions, trivial by the class number of $K$. At $p$ and fixed bad places everything is split over $K$. The residual CM character in each slot has nontrivial order prime to $p$, persisting over the $p$-extension $W/K$. Hence $E(W)[p]=0$ as required in (3). The Galois group $G$ of $W/K$ is the product, and reflection acts on all factors by inversion.

For $C_i$ now taken in either CM slot over $K$, every class is locally trivial off the $i$th tame conductor support. At the excluded places this follows from splitting, and at any unramified good place from the zero local Weil–Châtelet restriction kernel in an unramified extension by local duality and the surjectivity of the norm for good reduction. As the supports are disjoint, a relation $\sum c_i=0$ in the global group forces every $c_i$ to be locally trivial everywhere: at a place in the $i$th support all the other summands are zero. Conversely a relation among their actual Tate–Shafarevich classes is certainly a Weil–Châtelet relation. R2176 gives
$$
             C_i\cap e\Sha(E/K)=e\Sha(E/K)[p^{m_i}]
$$
for either split slot. One can check this directly by effecting rational quadratic descent: the invariant pair obtained from any element in one slot and its conjugate in the other vanishes over $U_i$ if and only if its rational preimage vanishes over $B_i$. Likewise such a pair is locally trivial if and only if its rational preimage is locally trivial, by quadratic transfer at every place. Thus each single-slot group on the right identifies with $\Sha_0[p^{m_i}]$ and formulas (1)–(2) follow over $K$.

On the full lattice pair reflection exchanges the slots and preserves each $U_i$. Taking its invariants at odd $p$ is exact, agrees with completed rational reflection points, and commutes with rational sums and saturation. The maps in (3) are equivariant under reflection by their construction. Equivalently the full rational-reflection lattice projects isomorphically on either slot. This proves the claimed actual point-lattice formulas over the reflection fields, including the signs in the two-field comparison.

Finally write $\Sha_0\simeq(\mathbf Q_p/\mathbf Z_p)^r\oplus\bigoplus_\nu\mathbf Z/p^{b_\nu}$ noncanonically and denote by $I_m$ the index in (1), putting $I_0=1$. Then
$$
 \log_p I_m=rm+\sum_\nu\min(m,b_\nu),\qquad
 \log_p(I_m/I_{m-1})=r+\#\{\nu:b_\nu\ge m\}.                     \tag{4}
$$
This yields the finiteness criteria in the statement, and shows that all sufficiently late consecutive differences give exactly the old divisible corank. The planes can change with $m$ and with the choice of disjoint supports. Their point-lattice indices in (1) are independent of those choices. No uniform bound for these indices as $m$ or the study prime varies is known from the construction.

[R2129](../notes/2026-12-11-across-every-cyclic-order-the-compatible-classes-principalized-over-the-cubic-angular-tower-are-exactly-the-point-evaluations.md) and [R2131](../notes/2026-12-11-the-exact-loss-from-a-nearly-cm-cyclic-line-and-arbitrarily-slow-separation-at-ordinary-primes.md) study compatible classes and cyclic isogenies on an auxiliary elliptic curve over angular division fields. Formula (3) concerns integral points on the original abelian variety over jointly disjoint field extensions and identifies a saturation quotient with relations in actual restriction kernels.
