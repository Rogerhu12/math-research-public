# Ordinary class towers of quadratic fields are disjoint from the full original division field

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。全文处理同一条原曲线的完整挠点域及任意二次数域，保留全部实际坐标间相容；类群大小仍可变化。

Let $E/\mathbf Q$ be a non-CM original curve in the setting of the uniformity problem, and suppose it has an actual nonsplit-normalizer prime $p_0>37$. Set $T=\mathbf Q(E_{\rm tors})$. For a quadratic field $F$ of either signature let $C(F)$ denote its ordinary ideal class group and $C(F)_{>37}$ its direct factor supported on primes greater than 37. Write $H_F^>$ for the corresponding part of the ordinary Hilbert class field. All quadratic fields belong to $T$ by the cyclotomic determinant. Then

$$
              T\cap H_F^>=F .                                      \tag{1}

$$
The intersection with the maximal everywhere unramified pro-$r$ extension over $F$ is likewise just $F$, for each $r>37$. More generally this holds for the tower formed by iterating the ordinary class-field steps with abelian Galois groups supported on primes $>37$. In particular the statement still applies when $r$ is itself an attained prime, $F$ is its actual Cartan field, and the original mod-$r^2$ representation has already left the normalizer.

For finitely many pairwise distinct quadratic fields $F_1,\ldots,F_s$, the canonical map is an isomorphism

$$
     \operatorname{Gal}(T H_{F_1}^>\cdots H_{F_s}^>/T)
                  \ \xrightarrow{\ \sim\ }\ \prod_{i=1}^s C(F_i)_{>37}.       \tag{2}

$$
For every finite number field $L\subset T$ containing all the $F_i$, the **single joint ideal norm** followed by the indicated primary projections is onto:

$$
               C(L)\longrightarrow\prod_i C(F_i)_{>37}.                \tag{3}

$$
The degree of $L$ may be divisible by every target prime. This includes all sufficiently divisible finite original division layers. It applies in particular to the genuine signed pole class of order $b$ and, when their fields are distinct, the multiple quadratic classes on the same original denominator. A prescribed tuple of these classes has one simultaneous lift under (3). This is an ideal norm assertion; extension of a specified ideal to $L$ is a different map.

The [whole-torsion pole theorem](../results/R2119-the-whole-original-division-field-and-its-first-abelian-step.md) excludes ramification at a specific pole for a specific anti-quotient, and the [residual smooth-neighbor theorem](../results/R2119-residual-cm-containment-forces-a-37-smooth-pole-neighbor.md) compares a prescribed ramified CM character with wild inertia at its own coefficient. Here the target is unramified at every finite place of an arbitrary quadratic field. This allows every residual Cartan constituent at characteristic different from the class prime to be eliminated at its own residue characteristic, regardless of the other coordinates. We prove the entanglement and simultaneous norm assertions below.

## 1. A finite-coordinate reduction for anti-invariant class characters

Fix a prime $r>37$. Suppose (1) fails at $r$. The Hilbert class field is Galois over $\mathbf Q$, and the nonidentity automorphism of $F/\mathbf Q$ acts by inversion on the ordinary ideal class group, since $\mathfrak a\bar{\mathfrak a}=(N\mathfrak a)$ for every ideal. Every subgroup of this abelian group is consequently stable under the rational Galois group. Any nontrivial $r$-primary intersection supplies a Galois extension $D/\mathbf Q$ inside $T$, with $F\subset D$, such that $D/F$ is unramified cyclic of order $r$ and the nonidentity automorphism of $F$ acts by inversion. Its rational group is the dihedral group of order $2r$ (for example an order-two Sylow subgroup is a complement). Write $\eta$ for the character of its rotation group as a $\mathbf F_r$-line with rational action; thus $\eta=\chi_F$ is nontrivial. Denote the resulting additive character on $G_F$ by $\theta$. It vanishes on all inertia over $F$.

The finite field $D$ and $F$ lie in $\mathbf Q(E[N])$ for one integer $N$. Enumerate the distinct coefficient primes of $N$ in any order. In $G=G_{\mathbf Q}$ let $U_i$ be the kernel on the first $i$ original prime-power coordinates, $U_0=G$, so $U_i$ is normal in $G$. The characters on $U_0\cap G_F$ and $U_{\rm last}\cap G_F$ are respectively nonzero and zero. Take an adjacent step from nonzero to zero, with new coordinate at $\ell^a$. Then $\theta$ induces a nonzero additive map

$$
             \theta_B:B\longrightarrow\mathbf F_r(\chi_F),\qquad
             B=\rho_{\ell^a}(U_{i-1}\cap G_F).
                                                                    \tag{4}

$$
Indeed the kernel of this coordinate on the displayed source lies in $U_i\cap G_F$. The subgroup $B$ is normal in the full original image at $\ell^a$. The map is equivariant under conjugation by all of $G$ with target action $\chi_F$. A pure inertia element that is trivial in all earlier coordinates and belongs to $G_F$ is in the source defining $B$, and is killed by (4) if it belongs to inertia over $F$. This reduction never asserts that $G$ has independent torsion coordinates.

At every $\ell>37$ the original residual classification used in this project gives either full $\mathrm{GL}_2(\mathbf F_\ell)$ or the actual nonsplit normalizer. The estimates below only need the actual residual rotations of projective order $>2$ with the known inertia in the second case; they do not infer eigenvalues from an abstract Cartan unrelated to $E$. For $\ell\le37$, all prime divisors of $|\mathrm{GL}_2(\mathbf Z/\ell^a)|$ are at most 37 (they divide $\ell(\ell-1)(\ell+1)$). Consequently (4) cannot come from these coordinates.

## 2. Coordinates away from the class prime

If $\ell\ne r$ the congruence kernel is an $\ell$-group. The map in (4) kills its intersection with $B$, and descends to the normal residual subgroup $\bar B$. First suppose the residual image is full. A normal subgroup of $\mathrm{GL}_2(\mathbf F_\ell)$, $\ell>37$, either is scalar or contains $\mathrm{SL}_2(\mathbf F_\ell)$. For a short verification, any noncentral commuting defect with $\mathrm{SL}_2$ gives a noncentral element of $\bar B\cap\mathrm{SL}_2$: otherwise a noncentral $b$ commutes projectively with every element of $\mathrm{SL}_2$, with scalar commutator a character of this perfect group. The character is trivial and the centralizer of $\mathrm{SL}_2$ is scalar. Simplicity of $\mathrm{PSL}_2$ then forces $\bar B\cap\mathrm{SL}_2$ to surject onto $\mathrm{PSL}_2$; it equals $\mathrm{SL}_2$ since the latter is perfect and its center has order two. In the scalar case conjugation is trivial. In the second case every additive character kills the perfect subgroup and factors through the determinant, on which conjugation is also trivial. Both contradict the nontrivial target sign of (4).

Now let $\ell\ne r$ be an actual nonsplit coefficient. The residual Cartan is cyclic; its index in the normalizer is two, so it contains the unique residual $r$-Sylow if $r$ divides the image order. [R294, (294.5)–(294.6)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives residual inertia at $\ell$ inside the nonsplit Cartan with index at most three in it. Thus its $r$-part contains the full residual $r$-Sylow. A pro-$r$ Sylow subgroup of inertia at $\ell$ maps onto this Sylow, using surjectivity to the finite inertia image. All its elements belong to $G_F$, since $r$ is odd. At every other original Tate coordinate they act trivially: $E$ is potentially good at this $\ell>37$, with good reduction after a tame extension of ramification degree dividing 12, so its finite inertia on every other prime-adic lattice has order prime to $r$. In particular the pro-$r$ elements are in $U_{i-1}$, with no assumption on $N$ or its other factors. Being inertia in $G_F$, they have zero $\theta$. The residual map therefore kills an entire $r$-Sylow subgroup, which is contained in $\bar B$; it cannot be nonzero on $\bar B$. This rules out this coordinate even if $F$ is its actual Cartan field and $r\mid\ell+1$.

## 3. The coordinate of the class prime, including an original exceptional coefficient

It remains to exclude (4) at $\ell=r$. Write $B_j=B\cap(1+r^j M_2(\mathbf Z/r^a))$ for $j\ge1$, ending with the trivial group. The residual quotient $\bar B$ cannot by itself provide (4). In the full-image case the preceding normal-subgroup argument applies in characteristic $r$ as well, and for a nonsplit normalizer its order is prime to $r$. If (4) were nonzero on $B_1$, choose the **largest** $j\ge1$ with $\theta_B(B_j)\ne0$. On the leading matrices of $B_j/B_{j+1}$ it induces a nonzero equivariant linear functional into $\mathbf F_r(\chi_F)$. These leading matrices form a subspace of $M_2(\mathbf F_r)$ stable under the full residual Galois action.

For full $\mathrm{GL}_2(\mathbf F_r)$, the adjoint module is the direct sum of its scalar line and $\mathfrak{sl}_2(\mathbf F_r)$. The latter is irreducible: conjugation by a diagonal generator separates the two elementary off-diagonal lines and the traceless diagonal line, and conjugation by the unipotents generates all of them from any nonzero stable subspace. The trace separates the invariant summands since $r$ is odd. This is a direct sum of simple modules even in characteristic $r$; every submodule is semisimple. The only line quotient has trivial action, whereas $\chi_F$ is nontrivial.

For a true nonsplit original $r$, fix a residual marking on $\mathbf F_{r^2}$ with Cartan field $K_r$. Write the adjoint module as

$$
 \mathbf F_r I\ \oplus\ A\ \oplus\ W,\quad
 A=\{x\mapsto t x:\bar t=-t\},\qquad
 W=\{x\mapsto b\bar x:b\in\mathbf F_{r^2}\}.

$$
Conjugation multiplies $b$ under a rotation by the norm-one ratio of its two embeddings; a rotation of projective order $>2$ acts irreducibly on $W$. Inner elements fix $A$ and the outside coset negates it. These irreducible constituents are pairwise distinct and the residual group order is prime to $r$, so a nontrivial quadratic line quotient forces $F=K_r$, and every such functional on a stable subspace is a nonzero scalar times projection to $A$. The character $\chi_F$ is considered on the full rational Galois group here: if it did not factor through the residual group it could not be an isomorphic constituent at all.

We exclude the possible line $A$ using the **actual doubled local character** [R2118, full statement and finite-flat proof](../results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). Even when the normalizer containment is known only modulo $r$, over $G_{K_r}$ a lift to level $r^2$ is $x\mapsto a_g x+b_g\bar x$, with $b_g=0\bmod r$; its diagonal coefficient on wild inertia at $r$ equals the unramified-quadratic Lubin–Tate character modulo $r^2$. The possible Teichmüller factor has order dividing 12 and disappears there. Since $r$ is inert in $K_r$, the wild diagonal coefficients cover $1+r\mathcal O\bmod r^2$. Choose a wild element $v$ with the grade-one trace-zero toral component nonzero; its residual matrix is one since the normalizer has order prime to $r$. As $E$ has potentially good reduction at $r$ after tame extension, this wild inertia acts trivially at every other original coordinate. It lies in $G_F$ since $F=K_r$ is unramified at $r$, and $\theta(v)=0$ by the ordinary unramifiedness. If a positive grade $j$ was selected, necessarily $a\ge2$, so $v$ has the stated grade in the coordinate of (4).

Choose a rational outside element $c$, for instance complex conjugation since $K_r$ is imaginary. The element $v'=[v,c]$ lies in $U_{i-1}\cap G_F$; its $\theta$-value is zero by the same conjugation equivariance. Its residual grade-one matrix $X$ has nonzero $A$-component, namely twice the chosen one, since it is $(1-\mathrm{Ad}(\bar c))$ applied to the grade of $v$. It may have a $W$-component. Now $v'^{r^{j-1}}$ has leading term $1+r^jX\bmod r^{j+1}$, by the odd-prime binomial formula on each successive layer. It belongs to $B_j$ in the new coordinate and is still killed by $\theta_B$. But the nonzero functional at the selected grade kills $W$ and the scalar line and is nonzero on this $A$-component. This contradicts its vanishing on that element. The proof eliminates every coordinate in (4), proving (1).

## 4. All the quadratic fields and all finite original division layers

First consider one quadratic $F$. Its maximal ordinary unramified pro-$r$ extension is Galois over $\mathbf Q$, by the defining universal property. If its intersection with $T$ over $F$ were nontrivial, that Galois pro-$r$ extension of $F$ would contain a cyclic degree-$r$ extension of $F$. Such an extension is ordinary unramified, hence belongs to $H_F^>$, contradicting (1). For the iterated class-field tower use the same reasoning: every finite stage is solvable and normal over $\mathbf Q$, all the relative degrees over $F$ are supported on primes $>37$, and a nontrivial finite solvable quotient has a nontrivial cyclic prime quotient. No restriction on the length of this tower is needed.

For (2), the compositum over $T$ has abelian Galois group $A$ embedded as a subdirect product of the $C(F_i)_{>37}$: each separate projection is onto by (1). Conjugation by rational Galois on the $i$-th slot is its quadratic character $\chi_i$, by inversion over the nontrivial automorphism of $F_i$. This action factors on the product through the finite elementary abelian 2-group $G_0=\operatorname{Gal}(\prod F_i/\mathbf Q)$. Over $\mathbf Z/m$, where $m$ is the odd exponent of the product of class groups, $1/|G_0|$ is a unit. Thus the character idempotent

$$
       |G_0|^{-1}\sum_{g\in G_0}\chi_i(g)\, g

$$
projects $A$ into its $i$-th coordinate, killing every other coordinate since the quadratic fields are distinct. Together with surjectivity of each projection this gives all of the direct product. Relations among the characters do not create further equal slots. This proves (2).

For a finite $L$ as in (3), let $M=L\prod H_{F_i}^>$. The restriction group over $L$ is a subgroup of the same direct product and contains the full image from $T$, so is that entire product. The extension $M/L$ is everywhere ordinary unramified: for each $i$ it is a base change of an everywhere ordinary unramified extension, and the finite compositum has the same property. Global Artin reciprocity identifies the map $C(L)\twoheadrightarrow\operatorname{Gal}(M/L)$ with the tuple of ideal norms to $F_i$ followed by the projections. This proves (3). In particular one may prescribe an arbitrary tuple and take its preimage in the direct factor $C(L)_{>37}$; the other primary components map trivially.

For the original positive-interval pole class, [the pole-class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) gives an actual marked $[\mathfrak b]\in C(F)$ of order $b\mid P$. When an actual coefficient $r^h$ enters $b$, the whole $r$-part of this class is now a true norm from each finite number field $L\subset T$ containing $F$, including layers divisible by $r$. If a family of distinct quadratic fields carries separate marked classes of the same order $D$ supported on primes $>37$, then $C(L)$ surjects onto a product of cyclic groups of total order at least $D^s$: select one cyclic invariant factor of order multiple of $D$ in each target, or equivalently use a character extending a faithful character of each marked cyclic subgroup. By taking quotients one obtains $(\mathbf Z/D)^s$, and (3) separately asserts simultaneous marked norms. This includes the four distinct fields of the squareclass construction when its order $D>1$. The theorem supplies global class quotients throughout the original tower even when the global $r$-th root of $u$ does not exist in the quadratic field. The sizes of these variable ideal class groups are not uniformly bounded by the argument.
