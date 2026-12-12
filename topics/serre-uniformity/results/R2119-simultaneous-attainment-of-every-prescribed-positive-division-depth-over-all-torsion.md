# Simultaneous attainment of every prescribed positive division depth over all torsion

**Theorem (proved).** Fix a non-CM $E/\mathbf Q$ and a quadratic field $K$. Let $e_p$ for $p>37$ be the true depths with this sign field as in the [adelic Kummer bound](R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md), and write
$$
                         N_K=\prod_{p>37} p^{e_p}.
$$
This product is finite for each fixed $E$. Suppose $1<n\mid N_K$. Thus $K$ is imaginary. For each $p^r\parallel n$ prescribe any element $a_p$ of the actual Cartan algebra at that level, of norm $-1$ and nonscalar modulo $p$. Let $S$ be any finite set of primes $>37$ containing the divisors of $n$.

There is a separable sextic $f$ over $K$ and a nonempty collection of simultaneous open residue conditions at finitely many finite places of $K$ such that the following assertion holds for every $t\in K$ satisfying them. Put $B=E^{f(t)}$ and $K_\infty=K(B_{\rm tors})$. There are two points $P,Q\in B(K)$ independent modulo each $p\in S$. Over $K_\infty$ their simultaneous division image at these primes is the direct product of
$$
  W_p=\begin{cases}
       \{(x,y)\in T_p B^2:y\equiv a_p x\bmod p^r\},&p^r\parallel n,\\
       T_p B^2,&p\in S,\ p\nmid n .
       \end{cases}                                                \tag{1}
$$
Here $T_p B^2$ denotes two copies of the Tate module. In particular the index in the full product is exactly $n^2$, even when $S$ includes all other exceptional primes. Taking $n=N_K>1$ attains the upper bound at every exceptional prime with that sign simultaneously. Each primitive local linear combination has full one-point image.

One can take $\gg_{E,n,S}X^{1/3}/(\log X)^7$ different quadratic twists with relative discriminant norm at most $X$ and the dihedral and square-class independence properties of the [binary sextic count](R2119-many-independent-dihedral-quadratic-twists-with-the-same-division-field-defect.md). This arithmetic assertion concerns a single pair of points on each twist, with no requirement that the original invariant be integral.

## 1. One principally polarized surface at the prescribed levels

The true algebra at each level is an unramified quadratic ring. The prescribed elements exist: choose a nonscalar point of the residual norm fibre of size $p+1$ and lift successively by the surjectivity of the residue trace on the successive norm kernels. Put $a=(a_p)_p$ by the Chinese remainder theorem on $E[n]$, and take
$$
             \pi:E_K^2\longrightarrow A=E_K^2/\{(v,av):v\in E[n]\}.
$$
The graph is defined over $K$. Norm minus one at every level is the Weil-pairing condition, so $n$ times the product polarization descends to a principal polarization. This is the same isotropic quotient as in the [single-surface argument](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md), now at composite level. Every primitive elliptic column $(b,c)$ has trivial intersection with the graph. A nontrivial intersection would have a point of order $p\mid n$ and give a kernel of $c-ba_p$ modulo $p$, which is impossible since $a_p$ is nonscalar and $b,c$ do not both vanish. By non-CM all elliptic subvarieties arise this way after taking the connected inverse image. Their polarization degrees are $n(b^2+c^2)\ge n$. Hence $A$ is a genus-two polarized Jacobian over $K$.

Use its canonical pencil $C:y^2=f(t)$ and the sign-changing map $D(R)=[R-\iota R]$ as in the [equal division-field theorem](R2119-equality-of-all-p-division-fields-in-a-plane-of-actual-points-and-an-all-height-equivalence.md). Let $\pi^\dagger$ denote the polarized adjoint. We have $\pi^\dagger\pi=[n]$ and $\pi\pi^\dagger=[n]$.

## 2. Prescribing full translations before applying the adjoint

For each $p\in S$, use the cover of $C$ obtained by pulling back $[p]:A\to A$ by $D$. This cover is geometrically connected because $D$ induces twice the Abel isomorphism on integral homology. Its translation group is the **entire** $A[p]$ of dimension four. Choose a basis $h_{p,1},\ldots,h_{p,4}$ of it.

For each of these finitely many basis elements use a different sufficiently large good place of $K$ splitting in $K(A[p],E[p])$. At that place, exactly as in §2 of the equal division-field theorem, the twist of the reduced cover by the specified translation has a rational point away from the branch locus and infinity of the pencil. The genus of the cover is $1+p^4$ and the number of excluded geometric points is at most $8p^4$, so the Weil bound suffices. Require the parameter to lie in its integral residue ball. The conditions at all places are compatible by weak approximation.

For any such $t$ let $\eta$ be the twisting character of $f(t)$ and $D_t\in A^\eta(K)$ the point obtained from the difference map, using either global choice of sign. At the places selected for $p$ the twist is trivial and the torsion is rational. Its Kummer homomorphism restricted to $G_{K(A^\eta[p])}$ therefore contains every specified basis vector up to sign, and surjects onto $A^\eta[p]$.

Put $K_p=K(B[p^\infty])=K(A^\eta[p^\infty])$, the equality following from the isogeny on rational Tate modules. The same Kummer homomorphism restricted to $G_{K_p}$ is still surjective modulo $p$. Indeed let $I$ denote its image there. Modulo $I$ the surjection just obtained factors through
$$
              \operatorname{Gal}(K_p/K(A^\eta[p]))\to A^\eta[p]/I .
$$
It is equivariant for the conjugation action of $\operatorname{Gal}(K_p/K)$, by the cocycle identity and the trivial action of the source group on $A^\eta[p]$. By §1 of the adelic Kummer bound that larger group contains a central scalar $\lambda$ with $\lambda-1$ a $p$-unit on $T_p B$. This scalar acts on $T_p A^\eta$ as the same scalar since the rational Tate modules are isogenous. It acts trivially on the source by conjugation. Thus the displayed map is zero and $I=A^\eta[p]$. Nakayama gives the full $T_p A^\eta$ as the Kummer image of $D_t$ over $K_p$.

## 3. Exact depth, with no accidental extra layer

Set $(P,Q)=(\pi^\dagger)^\eta(D_t)$. By functoriality the joint translation lattice over $K_p$ is the image of $T_p(\pi^\dagger)^\eta$. If $p\nmid n$ this is the whole lattice. If $p^r\parallel n$, it contains $p^r T_p B^2$ by the composite formula. Modulo $p^r$ its image is contained in the graph of $a_p$ since composing with $\pi^\eta$ kills that reduction. Its image there has exactly $p^{2r}$ elements: the domain has order $p^{4r}$ and the kernel is the $p$-part of the kernel of the adjoint, of order $p^{2r}$ and killed by $p^r$. Thus the lattice is exactly the one in (1).

At every indicated prime no nonzero combination modulo $p$ kills this image, proving independence of the points and surjectivity for every primitive linear combination. The adelic Kummer bound shows that replacing $K_p$ by $K_\infty$ costs nothing. The joint subgroup projects onto every $W_p$, hence equals the full product by coprimality on finite quotients, followed by inverse limit. Finally the binary sextic count applies verbatim to the finitely many residue conditions combined by the Chinese remainder theorem. The graph has odd degree and the same two-torsion description used there. One may avoid the ramified primes of any fixed finite auxiliary extension in selecting the separate valuations. This proves the count and the theorem.

The depth already belongs to the original curve. This construction attains it in the division fields and does not provide an absolute upper bound for it.
