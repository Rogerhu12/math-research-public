# Separation across the powers of every two-root curve

Use [the joint odd-level theorem](R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md) and [the isogeny triangle theorem](R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md). Put $B=K\mathbf Q(E[2],\mu_3)$ and
$$
              A_{i,d}:\quad y^2=u(u-z_i^d)(u-z_{i+1}^d).
$$

**Theorem (proved).** For any fixed finite set $\mathcal D$ of distinct positive integers, for all sufficiently large exceptional primes $p$, all $3|\mathcal D|$ curves for **one** good unmodified profile are non-CM and pairwise geometrically nonisogenous. None has a geometric isogeny to a rational elliptic curve.

The joint odd-level theorem gives the full individual image $\mathrm{SL}_2(\mathbf Z_l)$ over $B\mathbf Q^{\rm ab}$ for each fixed $l\ge5$ (for all sufficiently large $p$ depending on $l$), and non-CM for each curve. The isogeny triangle theorem excludes geometric isogenies between different pairs for a fixed $d$, and excludes geometric isogenies to any elliptic curve over $\mathbf Q$.

For completeness even different powers on different pairs are geometrically nonisogenous for large $p$. Put $h_0=h(z_1/z_2)$, which tends uniformly to infinity by [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md). It is the same for every pair by transitivity and inversion. The degree-six formula for the Legendre invariant and the stable elliptic height comparison give
$$
      h(j(A_{i,d}))=6d h_0+O(1),\qquad
      h_F(A_{i,d})=d h_0/2+O_{\mathcal D}(\log(2+h_0)).
$$
For the latter comparison pass to semistable reduction. The finite terms of the stable height agree with those of $h(j)/12$, and the archimedean differences are $-\tfrac12\log\operatorname{Im}\tau+O(1)$ in a reduced fundamental domain, by the discriminant formula. Their average is $O(\log(2+h(j)))$ by concavity of the logarithm and $\operatorname{Im}\tau\ll1+\log^+|j|$.

If two curves were geometrically isogenous, a generator of their rank-one group of geometric homomorphisms would be defined over an extension of $B$ of degree at most two, by the action on this group. Thus the isogeny would be defined over a field of bounded absolute degree. By the elliptic isogeny theorem of Masser and Wüstholz in the explicit version of É. Gaudron and G. Rémond, [*Théorème des périodes et degrés minimaux d’isogénies* (2014), Theorem 1.4](https://ems.press/journals/cmh/articles/12625), there is then an isogeny of degree at most a fixed power of $2+h_0$ up to a fixed multiplicative constant. The stable isogeny inequality $|h_F(A)-h_F(A')|\le\tfrac12\log\deg\phi$ contradicts the two height estimates if the exponents differ.

Here the stable isogeny inequality follows directly over a common semistable field from the pullback on invariant differentials: its integral cokernel has nonnegative logarithmic size, while the archimedean change of the squared metric is the degree. The height difference is thus bounded on one side by half the logarithmic degree, and applying the dual gives the other side. In particular the argument includes cyclic binary label fields where an exchange of two labels fixing the third is unavailable.
