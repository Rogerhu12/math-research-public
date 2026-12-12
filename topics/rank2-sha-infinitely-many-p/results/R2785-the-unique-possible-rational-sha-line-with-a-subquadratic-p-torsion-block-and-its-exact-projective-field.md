# R2785 — The unique possible rational Sha line with a subquadratic p-torsion block and its exact projective field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-unique-possible-rational-sha-line-with-a-subquadratic-p-torsion-block-and-its-exact-projective-field.md)。以下保留全部证明正文。

# The unique possible rational Sha line with a subquadratic p-torsion block and its exact projective field

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $p$ a sufficiently large prime. Take $0\ne\xi\in\Sha(A/\mathbf Q)[p]$, and let $X$ be its torsor. On a degree-$d$ orbit on $X$ **over $K$**, write $b$ for the common size of the blocks of conjugates differing by torsion.

* At inert $p$, no orbit of degree $d<p^2$ has $p\mid b$.
* At split $p$, there is an explicitly defined subspace $L_p\subset\Sha(A/\mathbf Q)[p]$ of dimension **at most one**, independent of the torsor. There exists an orbit of degree $d<p^2$ with $p\mid b$ if and only if $\xi\in L_p$. Necessarily $d=p(p-1)$ and $b=p$. The block field is exactly the projective division field over $K$, and the block is a coset of a non-CM-stable order-$p$ subgroup of $A[p]$. When the line is nonzero a witness can be taken of the same degree over $\mathbf Q$.

Thus a nonzero $p$-divisible part always gives directions not admitting these torsion blocks, even in the exceptional degree and at split primes. Indeed for this curve the corank is even by the parity result used in R2421, and a positive corank gives at least two independent directions. This is a statement about the $p$-part of the block size. Blocks of size prime to $p$ are not being excluded.

## From orbit size to the projective field

The restriction of $\xi$ to $K$ has order $p$. Necessarily $p\mid d$, and if $p\mid b$ the block field $B$ has degree $e=d/b<p$ over $K$. Over $B$ the torsor still has period $p$. For the divisor $Z$ of one block take its $b$-covering $R\mapsto[bR-Z]$. The value at a member is torsion. Subtracting a torsion $b$-division gives a zero-fiber point, so over $F=B(A_{\rm tors})$ its orbit is a translate of the translation image of the zero-fiber cocycle. The $p$-part of this image comes from $A[p]$, since $p$ divides $b$ exactly once. The image order divides $b$ by normality over $B$.

At inert $p$ the residual Cartan remains irreducible since its index over $B$ divides $e<p+1$. The central scalars still include a nonidentity element modulo $p$ except possibly when $e=p-1$. Even then the whole Cartan image over $B$ is abelian of order at least $p+1$ modulo $p$, acting by field multiplications. Some element minus one is invertible on $A[p]$. Hence restriction of the $p$-component of the cocycle to $F$ is injective on cohomology by the central-element argument. Its image is nonzero, thus all of $A[p]$, which is impossible by the degree.

At split $p$ use $A[p]=V_1\oplus V_2$ with characters $\rho_1,\rho_2$ and the holomorphic slot first. Each component of the original torsor has order $p$ over $K$, by interchange under complex conjugation, and retains it over $B$. If $e<p-1$, both characters remain nontrivial and distinct over $B$ by full CM image. The central-element argument on each slot and semisimplicity then force a translation image of order at least $p^2$, as in [R2762](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md).

We must therefore have $e=p-1$, $b=p$. If either character becomes trivial or the two become equal, $B$ contains, and by degree equals, the field cut out over $K$ by $\rho_1$, $\rho_2$ or $\delta=\rho_1/\rho_2$, respectively. Otherwise the previous argument applies. In the first two cases $B\subset K(A_{\rm tors})$. For each slot the restricted zero-fiber cocycle must still have nonzero translation image over $F=K(A_{\rm tors})$. To see this even for the trivialized slot, corestrict that component of the cocycle to $K$. Its Weil–Châtelet image is $(p-1)$ times the corresponding nonzero component of $\xi_K$. Hence its restriction to $F$ is nonzero by the central-element argument **over $K$**. But on $G_F$ the corestriction is the sum of conjugates of the original restriction, so the latter cannot be zero. The two distinct characters over $B$ again force image order $p^2$.

Only the case
$$
                       B=K(\delta),\qquad \Delta=\operatorname{Gal}(B/K)
$$
remains. Here the common residual character over $B$ is nontrivial, so restriction to $F$ is injective on both slots. The translation image $H$ has order $p$ and projects isomorphically to both slots. It is a graph, and the entire block is its coset.

## The one possible line

Choose a linear isomorphism $j:V_2\to V_1$, using bases interchanged by complex conjugation $c$ so that $cjc=j^{-1}$. It is $G_B$-equivariant. On cohomology it changes $\Delta$-characters by multiplication by $\delta$. Let $W_1$ be the $\delta$-part of the first-slot Kummer image of $A(B)/p$ in $H^1(B,V_1)$. Then
$$
                         \dim_{\mathbf F_p}W_1=1.                    \tag{1}
$$

Here is the precise rank input. The group $\Delta$ has order $p-1$ and $A(B)[p]=0$, so integral character projection and reduction commute in the point lattice. In characteristic zero, with Teichmüller lift $\widetilde\delta$, the relevant character is $\Psi(A)\widetilde\delta^{-1}$. In the notation of [R2102](../notes/2026-12-11-one-residual-selmer-space-in-entire-families-of-finite-tate-shafarevich-groups-of-analytic-ranks-zero-and-one.md), $\Psi(A)=\Psi(E_1)\xi_0^{-1}$ for the sextic twist character $\xi_0$, and $\widetilde\delta=\eta_1\xi_0^{-2}$. Consequently the character is exactly $\Psi(E_{1/225})\eta_1^{-1}$. Its coefficient rank is one at this split prime by R2102 and [the point lattice calculation in R2106](../notes/2026-12-11-the-same-global-classes-on-one-fixed-elliptic-curve-in-all-angular-division-fields.md). The identification between the two realizations of this eigenspace can be made in the common compositum of the two character fields and the sextic twist field: the twist isomorphism changes the character by the indicated finite factor and invariants descend the points. This proves (1).

Now $j^{-1}W_1$ is invariant under $\Delta$, so it descends uniquely to a line in $H^1(K,V_2)$ by prime-to-$p$ descent. Map that line into the second slot of $H^1(K,A)[p]$. Define $L_p$ to be the inverse image of the resulting space under
$$
                  \Sha(A/\mathbf Q)[p]\to H^1(K,A)[p]_{2}.
$$
This map is injective by restriction and conjugation. Hence the claimed dimension bound follows. The definition permits the descended line to map to zero or to fail a local condition.

For necessity, let $y_1,y_2$ be the two components of the block zero-fiber class over $B$, taking the torsor sign consistently. Since its restriction is valued in a graph, $y_1=\lambda j y_2$ for some $\lambda\in\mathbf F_p^\times$ by restriction injectivity. The image in the Weil–Châtelet group is invariant. Thus the $\delta$-projection of $y_1$ belongs to $W_1$, and equals $\lambda j$ times the invariant projection of $y_2$. The latter projects to the second component of $\xi_B$, proving $\xi\in L_p$.

## Realization in the exceptional degree

Conversely, write $v$ for the restriction to $B$ of a class on the descended line mapping to the second component of $\xi_K$. Thus $jv$ is a point Kummer class, and $cv$ maps to the first component. Over $B$ put
$$
                 y_1=cv+jv,\qquad y_2=v+j^{-1}cv.
$$
These project to the two required torsor components because $j^{-1}cv=cjv$ is also Kummer. They form a class in the graph of $j$, invariant under $c$. This graph is defined over $B^+=B^{\langle c\rangle}$ and the class descends there by the order-two restriction isomorphism on $p$-groups. Its Weil–Châtelet image is $\xi_{B^+}$ by the same injectivity. The graph torsor therefore gives a degree-$p$ subscheme of $X_{B^+}$: extend the structure group to $A$ and use the canonical inclusion of the finite torsor into that extension. It is a single point of degree $p$ since the period is still $p$.

A member has degree at most $p(p-1)$ over $K$ and at most $p(p-1)$ over $\mathbf Q$. Over $B$ the entire graph coset occurs in its orbit by the period. Thus its $K$-block contains at least $p$ members, and the block size is divisible by $p$: the orbit of the member under $G_B$ is inside its block, and $[B:K]$ is prime to $p$, so the number of blocks divides $[B:K]$ (the subgroup preserves this block). The degree analysis forces equality over $K$ and hence over $\mathbf Q$. The construction handles every nonzero member of $L_p$. It supplies just one possible direction and does not show that all original classes admit such an orbit.
