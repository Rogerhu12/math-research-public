# R2423 — The entire reduced primary group on all rectangles of a deep optimal tame pencil

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-entire-reduced-primary-group-on-all-rectangles-of-a-deep-optimal-tame-pencil.md)。以下保留全部证明正文。

# The entire reduced primary group on all rectangles of a deep optimal tame pencil

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $r$ be sufficiently large. Put $s=\dim\operatorname{Sel}_r(E/\mathbf Q)$ and $c=\operatorname{corank}_{\mathbf Z_r}\operatorname{Sel}_{r^\infty}(E/\mathbf Q)$. Write $e_1,\ldots,e_{s-c}$ for the positive elementary lengths of the finite reduced $\Sha(E/\mathbf Q)[r^\infty]/\mathrm{div}$. For $s\ge4$ and any prescribed $n$ choose two disjoint regular tame angular fields of order $r^n$ such that all their order-$r$ directions have invertible first obstruction. These exist by the [anisotropic trace pencil](../notes/2026-12-12-what-the-cyclic-subfields-see-inside-the-composite-of-independent-optimal-tame-extensions.md) and the single-prime prescription at arbitrary depth. Let $F$ be any intermediate Galois field over $K$ with
$$
            G=\operatorname{Gal}(F/K)\simeq C_{r^j}\times C_{r^i},
                         \qquad 0\le j\le i\le n.
$$
Put $L=F^{\rm ref}$ for a reflection field, $P(D)=\operatorname{Sel}_{r^\infty}(E/D)$ and $T(D)=\Sha(E/D)[r^\infty]/\mathrm{div}$. Then
$$
 \begin{split}
 T(L)\simeq {}&
 \bigoplus_{\alpha=1}^{s-c}\mathbf Z/r^{\,e_\alpha+i+j}\\
 &{}\oplus\bigoplus_{a=1}^j
 \left(\mathbf Z/r^{\,i+j-2a+1}\right)^{s(r-1)r^{a-1}},\\
 \dim\operatorname{Sel}_r(E/L)={}&s r^j,\qquad
        \operatorname{res}P(\mathbf Q)=r^{\,i+j}P(L).
 \end{split}                                                     \tag{1}
$$
For every cyclic subgroup $B$ of order $r^j$ such that $G/B$ is cyclic of order $r^i$, $\operatorname{Sel}_r(E/F)$ is free of rank $2s$ over $\mathbf F_r[B]$. Thus every original residual class is an actual full norm across $B$, at arbitrarily prescribed depth. These results determine the ordinary finite reduced group for each input $c$.

## The full relative augmentation at an arbitrary step

For a chosen decomposition write $\delta,\sigma$ for the generators of the shorter and longer factor, $H=\langle\sigma^{r^{i-1}}\rangle$ and $F'=F^H$, with $i\ge1$. Every nontrivial cyclic character of every intermediate field has optimal order-$r$ reduction, because that reduction belongs to the original anisotropic pencil. Hence all these cyclic fields have the original residual group, all new rational Selmer spaces have dimension zero, and all their primitive CM central factors are nonzero with exact toric valuation $s$, by [the cyclic theorem at all depths](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). On all inclusions restriction identifies divisible groups and is injective on full and reduced groups. Corestriction is onto on divisible groups by multiplication by the relative degree, and on reduced groups by Cassels–Tate duality. These assertions apply on the full groups over $K$ and after quadratic descent. Local norm surjectivity and invariant descent hold on every inclusion, since good regularity persists in $r$-power residue extensions.

Let $M=\ker(P(F)\to P(F'))$ for corestriction. It identifies with the primary group of the rank-zero relative augmentation variety, constructed over $K$ from the kernel of $\operatorname{Res}_{F/K}E\to\operatorname{Res}_{F'/K}E$. The connected norm kernel, local surjectivity on points, and vanishing of rational $r$-torsion give this identification as in [the composite norm calculation](../notes/2026-12-12-what-the-cyclic-subfields-see-inside-the-composite-of-independent-optimal-tame-extensions.md). The Tate–Shafarevich group is finite by the rank-zero CM BSD theorem and isogeny decomposition. Its exact primary length is
$$
                               \ell_r M=2s r^j.                   \tag{2}
$$
Here the rational cyclic character orbits nontrivial on $H$ correspond to the $r^j$ graph kernels $B_a=\langle\delta\sigma^{-a r^{i-j}}\rangle$; each normalized primitive product over $K$ contributes length $2s$ by the cyclic theorem. We give the integral comparison for their product. The relative augmentation lattice $J$ is the kernel of $\mathbf Z[G]\to\mathbf Z[G/H]$. Its determinant character is trivial since $G$ has odd order. Over the splitting field an integral lattice basis identifies the variety with $E^{\operatorname{rk}J}$ and its invariant volume with the product volume up to sign. The top exterior form descends by the determinant assertion and is minimal at $r$ by unramified base change. This applies also to each individual primitive lattice, whose ranks sum to $\operatorname{rk}J$. Thus the complex covolumes in the rank-zero BSD comparison produce no $r$-factor. At a ramified mark the torsion part of $H^1$ of inertia on its Tate lattice comes from the finite inertia image $I$: the remaining homomorphisms from the inertia kernel to the Tate lattice are torsion free. Good reduction splits this finite contribution as the unramified $T_rE$ tensored with $H^1(I,J\otimes\mathbf Z_r)$. Frobenius acts on the latter through the finite $r$-group $G$, since its conjugation action on $I$ is trivial. Its mod-$r$ eigenvalues are one, while Frobenius on $E[r]$ has no eigenvalue one at a regular mark. Thus the rational component contributes no $r$-factor, for the relative and the individual cyclic lattices. Elsewhere the finite component groups at bad primes stay of order prime to $r$ after unramified splitting; good unramified twists have good reduction. The varieties and their duals have no $r$-torsion over $K$, by splitting over $F$ and $E(F)[r]=0$. The rank-zero [CM BSD formula](https://arxiv.org/pdf/2206.09874), applied via isogeny invariance and these comparisons, gives (2). In particular the calculation takes place entirely on extensions unramified at the study prime.

Use $\mathcal O_i=\mathbf Z_r[\zeta_{r^i}]$ acting on $M$ via $\sigma$, and $\pi=\sigma-1$. The factorization of $\delta^{r^j}-1$ in [the generator argument](../notes/2026-12-12-factoring-the-native-generator-gives-exact-division-above-the-native-depth-and-a-uniform-bound-on-the-diagonal.md) applies verbatim: all the graph quotient fields are cyclic optimal. Hence $\pi^{r^j}M=0$. The $\pi$-socle is the original group of dimension $2s$. Indeed $\sigma$-invariants descend to the shorter cyclic field of degree $r^j$, and $H$ then acts trivially, so membership in the norm kernel is precisely the $r$-torsion condition there. Together with (2) this proves the integral equality
$$
                  M\simeq(\mathcal O_i/\pi^{r^j})^{2s}.           \tag{3}
$$
If $i>j$, the generator argument gives $N_H=r$ on $P(F)$, $\operatorname{res}P(F')=rP(F)$ and $M=P(F)[r]$. In particular the residual dimension is $2s r^j$ on every such rectangle. The assertion with $j=0$ also follows directly from the cyclic theorem.

## Induction through the equal-sided layers

We use the full groups over $K$ until the final descent. Their common divisible corank is $c_K=2c$. Denote the finite reduced group over a field by $T$ as above. Consider a square with $i=j=a\ge1$. Let $D=G[r]$ be its top bicyclic subgroup and $X=P(F)$, $X_0=P(F^D)$. The base has shape $(a-1,a-1)$. For each order-$r$ line $H\subset D$, put $X_H=P(F^H)$. This field has shape $(a-1,a)$ and the step from $F^D$ to $F^H$ is the top step on its longer axis. This follows in a basis completing a generator of $H$ in the square. The strict-rectangle result applies to every line. With $b=2s r^{a-1}$ we have
$$
         \operatorname{res}X_0=rX_H,\qquad N_{D/H}=r
              \text{ on }X_H,\qquad \dim X_H[r]=b.
$$
Inductively $\dim X_0[r]=b$, beginning with $a=1$, so $X_H[r]=\operatorname{res}X_0[r]$. The relative norm kernels from $F$ to $F^H$ have length $br$ by (2), and those from $F^H$ to $F^D$ have length $b$. By surjectivity their composite kernel has length $b(r+1)$. On divisible groups the trace to $F^D$ is multiplication by $r^2$, so for $Q=X/\operatorname{res}X_0$ we obtain $\ell_r Q=b(r+1)-2c_K$.

For precision, repeat the integral argument over this base. In $\mathbf Z[D]$ one has $r\,1=\sum_{H}N_H-N_D$. Multiplying by $r$ and using all the cyclic identities gives $r^2\,1=N_D$ on $X$, hence $r^2X=\operatorname{res}X_0$. Corestriction identifies each $X_H/\operatorname{res}X_0$ with $X_0/rX_0$, since it is onto and its kernel $X_H[r]$ is already in the base. Modulo the base all terms in $\sum_H N_H y$ are indexed by the single class $\operatorname{cor}_{F/F^D}y\bmod rX_0$. Hence $d=\dim rQ\le b-c_K$. The socle sequence and $\operatorname{res}X_0\subset rX$ give
$$
                       \dim X[r]=b(r+1)-c_K-d.
$$
But the $H$-invariants of $X[r]$ have dimension $b$, so its cyclic Jordan blocks give $\dim X[r]\le rb$. Equality follows and $d=b-c_K$. Thus $Q$ has $b-c_K$ factors of length two and $b(r-1)$ factors of length one. The group $r^2 T(F)$ is the injected $T(F^D)$, which has exactly $b-c_K$ positive elementary lengths. Consequently the square step increases each of those lengths by two and introduces $b(r-1)$ new length-one factors. It also gives $\dim X[r]=2s r^a$, closing the induction.

After the square $(j,j)$, every strict long-axis step has $rP(F)=\operatorname{res}P(F')$ and has the same residual dimension as the previous step. It therefore increases every positive length by one. Iterating the square and strict rules gives (1): the cohort first appearing at square $a$ gains $2(j-a)+(i-j)$ from subsequent steps. Quadratic descent halves each multiplicity and the residual dimension because $[\sqrt{-3}]$ exchanges the two reflection signs and is invertible at $r$. Each norm identity commutes with the reflection and passes to the fixed groups.

Finally, for the indicated cyclic $B$ of order $r^j$, the invariant subspace of $\operatorname{Sel}_r(E/F)$ is the residual group of its cyclic quotient field, of dimension $2s$. Its $2s$ cyclic Jordan blocks have total dimension $2s r^j$ by (1), hence each has length $r^j$. This proves the asserted freeness and genuine full norm lifting.