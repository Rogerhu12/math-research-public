# The entire adelic Kummer defect is bounded by the actual Cartan depth

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM, $K/\mathbf Q$ quadratic and $B$ any quadratic twist of $E_K$ over $K$, including the trivial one. Write $K_\infty=K(B_{\mathrm{tors}})$. For $p>37$ let $e$ be the largest depth at which the original image over $\mathbf Q$ normalizes an unramified nonsplit Cartan modulo $p^e$ with sign field $K$, taking $e=0$ if no such level exists. It is finite by open image. Let $P_1,\ldots,P_m\in B(K)$ be independent modulo $p$. Write $T=T_p B$ and let
$$
           W\subseteq T^m
$$
be the joint Kummer image of $G_{K_\infty}$ from compatible $p$-division towers of these points. Then
$$
     p^e T^m\subset W,\qquad
          [T^m:W]\text{ is a square},\qquad
          [T^m:W]\le p^{2e\lfloor m/2\rfloor}.                     \tag{1}
$$
In fact $W$ is unchanged if one uses only $G_{K(B[p^\infty])}$ in its definition. For $m=2$ either $W=T^2$ or there is a unique $1\le r\le e$ and a unique linear map $a:T/p^r\to T/p^r$ such that
$$
                       W=\{(x,y):y\equiv ax\bmod p^r T\}.          \tag{2}
$$
Here $a$ belongs to the actual Cartan algebra modulo $p^r$ and is nonscalar on reduction. At level $p^j$ the degree over $K_\infty$ is $p^{4j-2\min(j,r)}$, with $r=0$ for full image.

## 1. The marginal integral algebra

Let $G$ be the image over $K$ on $T$. Twisting by signs does not change the generated integral algebra $\mathcal R$ or the projective image. For original full residual image at $p$, the mod-$p$ image over the extension trivializing the twist contains $\mathrm{SL}_2(\mathbf F_p)$ by the index at most four, using the elementary unipotents. Thus $\mathcal R=M_2(\mathbf Z_p)$ by reduction and Nakayama.

For an original exceptional $p>37$ use the usual nonsplit normalizer reduction and the [original graph and conductor calculation](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md). The rotation subgroup has projective order at least $(p+1)/3$, and intersection with the groups cutting out $K$ and the twist loses index at most four. In particular $G$ contains a lift of a regular nonsplit rotation. It generates a copy $\mathcal O$ of the unramified quadratic integer ring inside $\mathcal R$, by the separable irreducible characteristic polynomial modulo $p$. The module $T$ is free of rank one over $\mathcal O$. Write $\sigma$ for quadratic conjugation after choosing this basis. Then
$$
  \operatorname{End}_{\mathbf Z_p}T=\mathcal O\oplus\mathcal O\sigma,\qquad
           \mathcal R=\mathcal O\oplus p^b\mathcal O\sigma .       \tag{3}
$$
The first equality follows already modulo $p$ by the independence of $x$ and $x^p$ as functions over the residue field, and the second by subtracting the first summand and taking an ideal of $\mathcal O$. The exponent $b$ is finite by open image.

For $j\ge1$, $b\ge j$ means exactly that the original group over $K$ acts in the Cartan modulo $p^j$. Indeed its algebra there is the reduction of $\mathcal O$. The full rational group normalizes this algebra by normality of $G_K$. Its action is nontrivial already modulo $p$ since complex conjugation has distinct rational eigenvalues and cannot be in the nonsplit Cartan. Thus the sign field must be $K$. Conversely at any such true level, a Cartan containing the restricted group contains the reduction of $\mathcal O$ and equals it by order. Hence $b=e$. This proves $p^e M_2(\mathbf Z_p)\subset\mathcal R$ and also residual irreducibility for $G$.

In all cases $G$ contains a central scalar with residue different from one. For full residual image use the presence of $-I$ modulo $p$. In the exceptional case the determinant image of the original rotations has index at most two in $\mathbf F_p^\times$ by the cyclotomic determinant. For any rotation $z$ the scalar $z\bar z$ belongs to the original image by conjugation by a reflection. Restricting to the extension trivializing the twist costs at most index four, leaving a nonidentity scalar. To lift such a scalar from the residual image of $G$, take successive powers $p^j$ of any lift. They converge to the scalar Teichmüller lift since the remaining factor belongs to $1+pM_2(\mathbf Z_p)$.

## 2. Why adjoining all other torsion costs nothing

Put $K_p=K(B[p^\infty])$ and $D=\operatorname{Gal}(K_\infty/K_p)$. There is no nonzero continuous $G_K$-equivariant homomorphism
$$
                             D\longrightarrow B[p]               \tag{4}
$$
with conjugation on $D$. To prove this, a nonzero map would be surjective by irreducibility. It factors through a finite projection of $D$ on finitely many prime-power coordinates away from $p$. Use the filtration by successively killing those coordinates. Every subgroup of that filtration is normal under $G_K$. At a step where the image drops from the whole module to zero, $B[p]$ would be an equivariant quotient of a normal subgroup of the marginal image at one prime power $\ell^k$, $\ell\ne p$. The congruence kernel is an $\ell$-group, so this quotient factors through the residual projection.

If $\ell\le37$, the order of $\mathrm{GL}_2(\mathbf F_\ell)$ is prime to $p$. For $\ell>37$ and original full residual image the marginal contains $\mathrm{SL}_2(\mathbf F_\ell)$ by the same index argument. A normal subgroup either contains this perfect group or is scalar: intersect with $\mathrm{SL}_2$, use simplicity modulo its center, and in the central-intersection case the commutator with each fixed subgroup element defines a homomorphism from the perfect group into the center, hence is trivial. In the first case an abelian quotient factors through determinant and in the second it is central. Neither gives the irreducible two-dimensional target. For an original nonsplit-normalizer prime $\ell$ the marginal is in the normalizer also after twisting. Its intersection with the Cartan inside the normal subgroup has index at most two there, so must still surject in (4). Conjugation on that intersection factors through a group of order at most two, again impossible for an irreducible two-dimensional target at odd $p$. This proves (4).

Let $W_p$ be the Kummer image over $K_p$. If $W_p/W$ were nonzero, it would have a nonzero reduction modulo $p$ since it is a finitely generated $\mathbf Z_p$-module. The action of $\mathcal R$ stabilizes both lattices by conjugation. Any simple quotient of $W_p/(W+pW_p)$ as a $G_K$-module is isomorphic to $B[p]$: for the full matrix algebra this is immediate, and in (3) with $e\ge1$ the ideal $p^e\mathcal O\sigma$ modulo $p\mathcal R$ has square zero, with quotient $\mathbf F_{p^2}$. Thus the simple module is unique in both cases. The surjection from $D$ onto $W_p/W$ would contradict (4). Hence $W_p=W$.

## 3. The lattice bound and the graph

By the central scalar of §1, $H^1(G,B[p])=0$ by the scalar lemma. Inflation-restriction therefore preserves the independence of the Kummer classes upon restriction to $G_{K_p}$. Equivalently the reduction of $W$ in $(T/pT)^m$ is killed by no nonzero scalar linear combination of the coordinate projections. Its span under the full matrix algebra is consequently the entire space, by applying matrix units to individual rows. Nakayama now gives $M_2(\mathbf Z_p)W=T^m$, whence $p^e T^m\subset W$.

If $e=0$ this proves everything. Otherwise $W$ is an $\mathcal O$-submodule of $\mathcal O^m$, so the underlying integral index is a square. Write $d$ for the dimension of its image modulo $p$ over $\mathbf F_{p^2}$. The $m$ coordinate functionals there are independent over $\mathbf F_p$, so $2d\ge m$. The elementary divisors over $\mathcal O$ thus have at most $\lfloor m/2\rfloor$ positive exponents and each is at most $e$. This proves (1).

For two points the first projection is onto by irreducibility and Nakayama. The kernel on the second coordinate is an ideal $p^r\mathcal O$ with $r\le e$; the induced map from the first coordinate to the second modulo that ideal is multiplication by one element of $\mathcal O/p^r$. When $r>0$ its reduction cannot be scalar by independence. This proves (2), its uniqueness, and the finite-level degrees by counting the indicated images.

The estimate tracks the actual depth of the original representation, without bounding that depth uniformly as $E$ and $p$ vary.
