# The entire large-prime principally polarized isogeny class over two fixed fields

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM. Choose **any** imaginary quadratic field $K$ and form the distinct imaginary quadratic field $F$ and cyclic quartic twist $W/F$ of $E^2$ as in the [cyclic quartic construction](R2119-a-cyclic-quartic-criterion-over-two-fixed-bases-and-one-descended-division-field.md), with $L=FK$. Thus $F$ is one of $\mathbf Q(i),\mathbf Q(\sqrt{-2})$, the descent action is $J^\lambda g$ with $J(X,Y)=(-Y,X)$, and $\lambda$ is a surjective quartic character with quadratic subfield $L$. We allow any such lift. Let $N_K$ be the product of all actual nonsplit Cartan normalizer powers above $37$ for $E$ with sign field $K$, with empty product one.

Consider all principally polarized surfaces over $F$ admitting an $F$-isogeny from $W$ of degree with no prime factors $\le37$. There is **no** hypothesis that the isogeny is polarized. Their $F$-isomorphism classes consist exactly of

* the original $W$ with its descended product polarization, and
* for each $1<n\mid N_K$, a principal homogeneous space under
$$
                   \operatorname{Pic}(\mathbf Z+n i\mathbf Z),
$$
  of cardinality
$$
              \frac12\prod_{p^r\parallel n}p^{r-1}
                                     \left(p-\left(\frac{-1}p\right)\right).
                                                               \tag{1}
$$

Each surface in the $n$-th set is simple over $F$, has endomorphism ring over $F$ equal to $\mathbf Z+n i\mathbf Z$ inside $\mathbf Q(i)$, and has a unique principal polarization over $F$ as a polarization homomorphism. It is a Jacobian of a smooth genus-two curve over $F$. Every geometric elliptic subvariety has polarization degree at least $n$, attained by the two coordinate curves. The classification counts unpolarized $F$-isomorphism classes as well among these principally polarizable surfaces.

In particular Serre uniformity is equivalent to an absolute bound for the **prime divisors** of the conductors of these $F$-endomorphism rings, for the two fixed bases and the indicated sources. One need only test the smooth Jacobians. The twisting character and the original rational elliptic curve are allowed to vary.

## 1. Removing the Gaussian factors

In product coordinates the geometric rational endomorphism algebra of $W$ is $M_2(\mathbf Q)$. The original factors are rational without CM. Descent therefore cuts out the centralizer of $J$, giving
$$
     \operatorname{End}_F(W)=\mathbf Z[J],\qquad
     \operatorname{End}^0_F(W)=\mathbf Q(i).
$$
The product Rosati involution on this field is complex conjugation. In particular $W$ and its $F$-isogeny class are $F$-simple by the idempotent criterion. The space of rational symmetric homomorphisms to the dual defined over $F$ has dimension one, preserved by isogeny. Two principal polarizations there coincide: they differ by a positive rational scalar whose fourth power is one.

Take an indicated isogeny $f:W\to A$ and a principal polarization on $A$. Its pullback is $k$ times the product polarization with $k$ a positive integer by $\operatorname{End}_F(W)=\mathbf Z[J]$. Thus $\deg f=k^2$, and its kernel is maximal isotropic in $W[k]$ for the product pairing. If it contains $W[p]$ for some $p\mid k$, factor off $[p]:W\to W$, dividing $k$ by $p^2$. This is possible over $F$ and the new isogeny has the same target. Repeat as needed.

Suppose $p^r\parallel k$ and the kernel no longer contains $W[p]$. The primary kernel $H_p$ has order $p^{2r}$ by maximal isotropy at each prime. It contains an element of order $p^r$, since otherwise it lies in $W[p^{r-1}]$ and its orthogonal complement, equal to itself in $W[p^r]$, contains $W[p]$. One coordinate of this element has order $p^r$. On $G_L$ the descent matrices on the two factors are simultaneous scalar signs. The original residual action over $L$ is irreducible: the index is at most four in the rational image, so in the full case it contains $\mathrm{SL}_2$ by the unipotents, and in the nonsplit case there remain nonscalar rotations by the projective order at least $(p+1)/3$. Thus this coordinate projection is onto by Nakayama. Its kernel is zero by cardinality. The other projection is also onto since a Galois element acting by an odd power of $J$ exchanges the factors up to signs. Consequently
$$
             H_p=\{(x,a_px):x\in E[p^r]\},\qquad \det a_p=-1
                                                               \tag{2}
$$
by isotropy. Here $a_p$ commutes with the original action of $G_L$.

If $a_p$ is scalar modulo $p$, say $c$, then $c^2=-1$ and $p$ splits in $\mathbf Z[i]$. The primary kernel contains the graph of $c$ on $E[p]$. This is the kernel of one of the two Gaussian endomorphisms of norm $p$ on $W$: in $\mathbf Z[i]/p$ the homomorphism $J\mapsto-c$ cuts out a prime of norm $p$, whose generator acts by zero on this graph. Its degree is $p^2$, so equality follows. Factor this endomorphism off $f$, dividing $k$ by $p$ since its Rosati norm is $p$. Restart the reductions. Descent of the remaining isogeny follows from the universal property of the quotient each time. They terminate with either an isomorphism or (2) nonscalar modulo every remaining prime. Call the final multiplier $n$.

## 2. Why the sign field must be exactly the chosen one

Fix a remaining $p^r\parallel n$. Full residual image is impossible since $a_p$ commutes with $G_L$ and is nonscalar modulo $p$. In the other case a lift from $G_L$ of a nonscalar residual rotation generates an unramified quadratic algebra $\mathcal O$ over $\mathbf Z/p^r$. Its centralizer is $\mathcal O$, as follows using a cyclic vector lifting one modulo $p$. Hence $a_p\in\mathcal O$ and itself generates $\mathcal O$ by nonscalarity. The group over $L$ then acts through $\mathcal O^\times$. By normality of $G_L$ in $G_{\mathbf Q}$ the entire rational image normalizes this algebra, since the algebra generated by the restricted image is exactly $\mathcal O$. Complex conjugation cannot be a rotation modulo $p$ by its two distinct rational eigenvalues. Thus there is an actual imaginary sign field contained in the biquadratic $L$.

The only imaginary possibilities are $F$ and $K$. For $g\in G_F$ outside $G_L$, graph stability under the twisted action says
$$
                        g a_p g^{-1}=-a_p^{-1}                   \tag{3}
$$
in original torsion coordinates. If the sign field were $F$, then $a_p^2=-1$. In the residue quadratic field a nonscalar such element has norm $1$, contradicting (2). So the sign is $K$, and (3) holds automatically by norm $-1$. This proves $n\mid N_K$. Conversely every tuple of nonscalar-residue norm $-1$ elements at a divisor $n>1$ gives a descended graph by (3). Its quotient $A_a$ is principally polarized and is the asserted Jacobian, with elliptic minimum $n$, by the [geometric graph argument](R2119-simultaneous-attainment-of-every-prescribed-positive-division-depth-over-all-torsion.md). In particular it is geometrically distinct from the product.

## 3. Integral endomorphisms and identifications

Write $\pi_a:W\to A_a$ for this quotient. Over the algebraic closure
$$
                 \operatorname{Hom}(E,A_a)=\pi_a\mathbf Z^2 .
$$
Indeed every elliptic image is that of a primitive column in $E^2$ by isogeny and absence of CM. On such a column $\pi_a$ has trivial kernel: a nonzero intersection with the graph would give a residual scalar eigenvector of $a_p$ for some $p\mid n$. So the column maps isomorphically onto its image, and every map to this image is an integral multiple. In particular an isomorphism $A_a\to A_b$ over $F$ induces an integral invertible map on these column lattices. In rational product coordinates it commutes with $J$ and is therefore a Gaussian unit. Conversely a unit mapping one graph to the other descends to an isomorphism. The only parameter identifications are $a\sim\bar a$ by the action of $J$. Different levels cannot be identified since their geometric elliptic minima differ.

Similarly any $F$-endomorphism of $A_a$ lifts in rational coordinates to an integral Gaussian matrix $x+yJ$. The sole further requirement is preservation of the graph, or $y(1+a_p^2)=0\bmod p^r$ for all $p^r\parallel n$. Each factor $1+a_p^2$ is a unit by the norm argument in §2. Thus $n\mid y$, proving the ring assertion.

## 4. The class action

Let $U_n=(\mathbf Z[i]/n)^\times/(\mathbf Z/n)^\times$. It acts on the parameter tuples by
$$
                   a\longmapsto (y+xa)/(x-ya)
                  \qquad(x+iy\text{ a unit modulo }n).
$$
The denominator is invertible since the pair is locally primitive and $a$ has nonscalar residue. The formula preserves the norm equation by multiplication with the conjugate, and preserves nonscalarity by invertibility of the fractional linear map. Stabilizing $a$ requires $y(1+a^2)=0$, hence triviality in $U_n$. The action is transitive by counting: the norm fibre has $(p+1)p^{r-1}$ elements locally, with precisely $2p^{r-1}$ excluded if $-1$ is a square modulo $p$ and none otherwise. Here the lift counts follow from the surjectivity of the residual trace on successive norm kernels. The resulting product equals $|U_n|$ by counting units in the split or inert Gaussian algebra. Passing to isomorphism classes divides by the action of $i$, of order two in $U_n$. The standard ideal extension sequence for quadratic orders identifies $U_n/\langle i\rangle$ with $\operatorname{Pic}(\mathbf Z+n i\mathbf Z)$ since $\mathbf Z[i]$ is principal. Equivalently extend an invertible ideal prime to the conductor, choose a Gaussian generator and reduce it modulo $n$ up to rational units and Gaussian units. Conversely every such residue is obtained by contracting the principal ideal of a lift prime to $n$, and a scalar residue after a unit adjustment gives a principal ideal of the order. This proves (1).

Finally the construction applies already at $n=p$ for every actual exceptional $p>37$, and §2 shows that each prime in any of the listed conductors is actual for the original rational curve. This proves the equivalence without bounding the class numbers or the conductors uniformly.
