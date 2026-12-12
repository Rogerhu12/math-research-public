# Half-power rank at every actual curve, with independent matched classes of both real signs at integral points

Let $E/\mathbf Q$ be non-CM with sufficiently large exceptional prime $p$ and actual Cartan character $\varepsilon$. Use the [exact single graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md). For each ordinary rational bitangent put $\chi=\tau_C\rho$ for its Torelli and contact permutation characters multiplied together, and $\delta=\chi\varepsilon$. Let $F$ be the compositum of the fields of all such $\chi,\delta$. Write $J=j(E)$, $H=h(J)$.

Let $D=[U-V]$ be the ordered difference on the rational bitangent, taken as a rational point on $A^\chi$. With $f'$ from the [rational contact calculation](R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md), take
$$
                    S=[2]f'(D)\in E^\delta(\mathbf Q).
$$

**Theorem (proved).** For every such exceptional pair, with no hypothesis on $J$ or on the Cartan field,
$$
         \operatorname{rank}\langle S\rangle_{E(F)}
                     \ \ge\ p^{1/2-o(1)}.                         \tag{1}
$$
The exponent means $\gg_\eta p^{1/2-\eta}$ for each fixed $\eta>0$. For integral $J$ there are $p^{1/2-o(1)}$ of these actual contacts with the following simultaneous properties.

* Their vertical points $S$ are independent in $E(F)/pE(F)$.
* Each has a horizontal point $X$ on $E^\chi(\mathbf Q)$ from the **same** contact. Its $p$-Kummer class maps to that of $S$ under twice the actual trace-zero Cartan isomorphism $\Theta$ after twisting.
* The two lists together are independent in $E(F)/pE(F)$. In $E(F)$ one entire list belongs to the plus space and the other to the minus space for complex conjugation. In particular each real sign has rank at least $p^{1/2-o(1)}$.

For nonintegral $J$ the first two list assertions hold if $\omega(\operatorname{den}J)\le p^{3/2-\epsilon}$ for fixed $\epsilon>0$. In the general nonintegral case the precise alternative to positive proportional residual rank is the [pole-mass inequality](R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts.md).

## 1. Independence in the archimedean case

First suppose $J$ integral. Then $H=\log|J|_\infty\gg p$ by the [all-height estimate](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md). Apply the [first archimedean term theorem](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md). The number of polarizations is $p^{1/2+o(1)}$ by the exact spectrum, the class number formula and Siegel. Only $p^{o(1)}$ were excluded. The number giving any fixed depth
$$
                    b=\min\{(n+1)/2,l_1,l_2\}
$$
is $p^{o(1)}$. Indeed one of the three integers $2n+1,2l_1,2l_2$ must be $4b-1$ or $2b$, so the fixed-entry factorization in §2 of that theorem applies. Keep one point per depth. Choose a most frequent residue of $2b$ modulo $2M$, where $M=\lceil(\log p)^2\rceil$. We still have $m=p^{1/2+o(1)}$ points, with consecutive depths separated by at least $M$, all depths at least $M/2$.

For these points take the small complex logarithms $\xi=\log u$ of the vertical representatives in one fixed uniformization of $E(\mathbf C)$ after untwisting. Changing the elliptic isomorphism changes at most the sign, since $E$ has no CM. By the first term theorem,
$$
       \log|\xi|=-Lb+O(L+\log p),\qquad
                       L=p^{-1}\log|Q|^{-1}\gg1 .
$$
Put $N=\lfloor\exp((\log p)^{3/2})\rfloor$. The largest magnitude is $<N^{-3}$ and each successive one is less than $N^{-3}$ times the preceding one for sufficiently large $p$. Hence no nontrivial relation with integer coefficients of absolute value below $N$ can hold. Indeed the first nonzero term dominates the sum of all later ones, while the whole sum has absolute value below one and so cannot equal a nonzero element of $2\pi i\mathbf Z+(\log Q)\mathbf Z$. This also gives $N^{m_\delta}$ distinct sums with coefficients $0,\ldots,N-1$ within each group of $m_\delta$ equal characters.

For any nonzero $P\in E^\delta(\mathbf Q)$ one has $\widehat h(P)\gg H$. Here the rational torsion is trivial on every twist, by Lemos as in the first term theorem. To see the height estimate, the finite local heights are nonnegative since $J$ is integral. At infinity choose a multiple $1\le j\le 20$ with its normalized imaginary coordinate within $1/20$ of zero. The [local Bernoulli estimate](R2119-thirteen-lifted-bitangents-force-the-pole-mass-to-split-in-both-actual-fields.md) gives $j^2\widehat h(P)\gg H$ for large $H$. Conversely $\widehat h(S)\ll pH$ by the [uniform contact height](R2119-nonzero-graph-isogeny-boundaries-at-the-actual-contacts-and-two-matched-rational-points.md) and the coefficient $2p$ on the third factor of the original product.

In the Euclidean norm $\sqrt{\widehat h/H}$, packing with fixed minimum distance in the span of rank $r_\delta$ gives
$$
         N^{m_\delta}\le(1+C m_\delta N\sqrt p)^{r_\delta}.
$$
Thus $r_\delta\ge(1-o(1))m_\delta$ uniformly. Take $r=r_\delta$ independent points in the group. Their span as a lattice has covolume $\le(C\sqrt p)^r$ by Hadamard, and its saturation in $E^\delta(\mathbf Q)$ has covolume $\ge(c/\sqrt r)^r$ by packing, using a cube in the ball of fixed radius. If their residual dimension is $d_\delta$, the index of the span in its saturation is divisible by $p^{r-d_\delta}$ by elementary divisors. Therefore
$$
              d_\delta\ge r\left(1-
                 \frac{\log(C'\sqrt{pr})}{\log p}\right)
                         \ge (1/4-o(1))r .
$$
Sum and take independent subsets. This proves the desired bounds in the direct sum of the vertical twists.

## 2. Matching points and passing to the common field

For nonintegral $J$ use the [finite-pole rank theorem](R2119-rank-at-least-a-half-power-across-the-specified-rational-contact-twists-at-arbitrary-pole-count.md) to obtain (1), and the pole-mass inequality cited above for the residual statement. Both arguments work with the same vertical points.

In either case write $\pi:E^2\times E^\varepsilon\to A$ for the original quotient. With the $\chi$ twist understood take a geometric lift $P=(P_1,P_2,P_3)$ of $D$. Then
$$
              X=[2p]P_2,\qquad S=[4p]P_3 .
$$
Both are rational on their stated twists because the kernel is the graph on $2p$-torsion. For a Galois element $\sigma$ the second and third components of $\sigma P-P$ are $(v,Uv)$ in the notation of the exact graph. Thus the Kummer cocycles obtained by dividing the displayed points by $p$ are $2v$ and $4Uv=2\Theta(2v)$ respectively, since doubling kills the two-primary part. The map $2\Theta$ is an isomorphism of the twisted residual modules. Injectivity of the Kummer map proves independence for the horizontal list in its direct sum whenever the vertical list is independent in its own. Here $\delta\mapsto\chi=\delta\varepsilon$ is a bijection between their sets of characters.

The degree of $F$ is a power of two. Restriction from each rational twist into $E(F)$ after untwisting is injective on reduction modulo $p$, by the trace and $p\nmid[F:\mathbf Q]$. Distinct characters give independent subspaces both on reduction and after tensoring with $\mathbf Q$, by the character projectors. This proves (1) and the separate list assertions. For integral $J$ the [real sign theorem](R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families.md) puts all $\chi$ on one real sign and all $\delta$ on the other. This gives the joint assertion.

The result does not bound the degree of $F$. The existence of free matched pairs on arbitrarily chosen auxiliary twists would not by itself restrict exceptional primes. Here the points belong to the particular bitangent and polarization construction and have the local first terms of that construction.
