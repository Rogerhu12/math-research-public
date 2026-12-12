# The fixed degree twenty-five cycles and a uniform isogeny-class criterion

**Theorem (proved).** In the [quadratic form set](R2119-all-quadratic-forms-of-the-fixed-base-jacobians-and-uniform-bounds-for-unpolarized-twists.md) of level $n>1$ let two vertices be adjacent if their unique principal polarizations admit an $F$-isogeny of multiplier $5$. Then the simple undirected graph is a disjoint union of cycles, all of the **same** length
$$
 \ell(n)=\min\{r>0:n\mid a_r\ \text{or}\ n\mid b_r\},
     \qquad a_r+i b_r=(2+i)^r,\qquad \ell(n)>2\log_5 n .               \tag{1}
$$
A succession of $r$ edges in one orientation has geometric kernel $(\mathbf Z/5^r)^2$, including when it has gone all the way around the cycle. All edges have degree $25$. The vertices are distinct even as unpolarized abelian varieties over $F$ and become isomorphic without polarizations over the same quadratic extension.

The following are equivalent.

1. Serre uniformity over $\mathbf Q$.
2. There is an absolute upper bound on the lengths of simple cycles of $(5,5)$-isogenies on simple genus-two Jacobians over the two fixed fields $F=\mathbf Q(i),\mathbf Q(\sqrt{-2})$ geometrically isogenous to the square of a non-CM rational elliptic curve. Count vertices up to unpolarized $F$-isomorphism. One may restrict to cycles becoming a single unpolarized isomorphism class over a quadratic extension of $F$.
3. For every fixed $g,d$, the number of unpolarized $F$-isomorphism classes in **the entire $F$-isogeny class** of an abelian variety $A/F$ is bounded in terms of $g,d$ when $[F:\mathbf Q]\le d$ and $A$ is geometrically isogenous to $E^g$ for some rational non-CM elliptic curve $E$.

## Exact edges and their periods

Use the graph coordinates and the canonical column bases of the [principally polarized classification](R2119-the-entire-large-prime-principally-polarized-isogeny-class-over-two-fixed-fields.md). Every $F$-homomorphism between two level-$n$ vertices induces an integral matrix on the two Hom lattices. Since their Galois actions are $J^\lambda$, this matrix has the form $x+yJ$ for $x,y\in\mathbf Z$. The map on source products carries the first graph into the second by naturality of evaluation. Conversely that containment gives the descended homomorphism. Both pullback polarizations on the common source are $n$ times the product one. Hence the multiplier is $x^2+y^2$.

For multiplier five the only choices up to Gaussian units are $2+i$ and $2-i$. They act invertibly on the level and transport the whole graph by the fractional linear actions already computed in the classification. They act on the class torsor by mutually inverse permutations since $5$ is a scalar. The order of the first permutation is the order in
$$
            (\mathbf Z[i]/n)^\times/
                        ((\mathbf Z/n)^\times\mathbf Z[i]^\times).
$$
This gives the equality in (1). Neither coordinate of $(2+i)^r$ vanishes for $r>0$, since the prime ideals of $2+i$ and $2-i$ are different and conjugate. Both coordinates therefore have absolute value strictly less than $5^{r/2}$. The first time one is divisible by $n$ gives (1), and in particular the two neighbors are distinct and neither is the starting vertex. This identifies the whole graph. Representatives for an oriented path can be chosen successively by the action of $2+i$ on parameters. An endpoint unit change is an isomorphism. The integral matrix of $(2+i)^r$ has relatively prime entries, since no rational prime divides the Gaussian number and its two coordinates simultaneously. Its Smith factors are $1,5^r$. The graph quotients have degree prime to five, so the same calculation on the five-adic lattices proves the kernel statement.

For every exceptional $p>37$ one may take $n=p$, using the second fixed base if its sign field is $\mathbf Q(i)$. Thus 2 implies 1. Clearly 3 implies 2.

## Bounding the entire class assuming uniformity

Assume 1. Fix $A/F,E$ as in 3. The action of $G_F$ on $\operatorname{Hom}_{\overline F}(E,A)$ is trivialized by a Galois extension $F_0/F$ of degree at most $|\mathrm{GL}_g(\mathbf F_3)|$, by torsion-freeness of the level-three kernel. Every $F$-isogenous $B$ has exactly the same kernel of action on its Hom lattice: the rational representations are isomorphic by an $F$-isogeny, and triviality on a lattice is equivalent to triviality on its rational span. In particular the **one field** $F_0$ works for the entire class.

By §2 of the quadratic form theorem under 1, evaluation from $E^g$ to each $B$ has kernel killed by a common integer $M=M(g,d)$, and a basis giving this isogeny is defined over $F_0$. The number of $F_0$-isomorphism classes is therefore at most the number of subgroups of $(\mathbf Z/M)^{2g}$: equal kernels for the chosen evaluations give an isomorphism over $F_0$. For each such class that occurs, fix one representative over $F$. All others in the class lie in its unpolarized form set for $F_0/F$, bounded uniformly by §3 of that theorem. Multiplying the two bounds proves 3.

The degree of an individual edge in (1) does not grow with the exceptional prime. The new bound required for 2 concerns the length before closure.
