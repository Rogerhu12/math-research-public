# Two independent coordinates in each Cartan-marked Kummer point

**Status.** Proved for all sufficiently large original exceptional primes. Every mark gives two independent points on the same explicitly specified quadratic twist over the actual division field modulo sign. Its quadratic field fits in a cyclic quartic extension. These are necessary rank and field conditions. They do not bound the exceptional prime.

Let $E/\mathbf Q$ be non-CM, let $p$ be exceptional and larger than the absolute threshold for the ordinary-node theorem and than $1.4\cdot10^7$, and let $K$ be the original Cartan sign field. We use the actual quotient $q_\alpha:E^2\to J_\alpha=\operatorname{Jac}C_\alpha$ by the graph of a nonscalar norm-minus-one element $\alpha$, over $K$, with $u_\alpha q_\alpha=[p]$. Write $D_\alpha=\ker u_\alpha$, identified with $E[p]$ by $t\mapsto q_\alpha(t,0)$. We use the following two established inputs. First, [Le Fourn–Lemos, *Algebra & Number Theory* 15 (2021), Theorem 1.2(a), p. 748](https://pure.mpg.de/rest/items/item_3326327_11/component/file_3402793/content#page=2) gives the full normalizer, so $G_K$ acts as the whole multiplicative Cartan $C^\times$. Second, the [marked-node theorem](2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion.md) gives a pair of nontorsion nodes $\{z,-z\}$ for every $\{\pm t\}\subset D_\alpha\setminus0$, and a uniform bound strictly less than $p$ on torsion differences in any packet of size at least three on $C_\alpha$. The [graph construction](../results/R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md) supplies the signed interchange on conjugate polarized quotients.

### Canonical doubled marks over the quadratic field

For each node put $Z=2z=(x,y)\in E^2$. The set of such points is defined over $K$ without adjoining a Weierstrass point. Indeed $2j_W(P)=[2P-K_C]$ for any Weierstrass basepoint $W$, functorially for curve isomorphisms. Distinct original nodes remain distinct modulo torsion. If $z-z'$ were torsion, take both distinct lifts of $z$ on $j_W(C_\alpha)$ and a lift of $z'$. Since $u_\alpha$ is an isogeny, the three would belong to the same torsion packet, which would contain the difference of order $p$ of the first two lifts. This contradicts the packet bound for $z'\ne z$. In particular the map $\{\pm z\}\mapsto\{\pm2z\}$ is injective. Its labelling by $\{\pm t\}$ is independent of $W$: changing $W$ translates both individual preimages in the Jacobian by the same two-torsion point, preserving their difference and the doubled image.

The resulting doubled Kummer marks form a single $G_K$-orbit. The field of definition over $K$ of each $\{\pm Z\}$ is
$$
 H=K(E[p])^{\{\pm I\}}.
$$
Indeed the action on $t$ is multiplication in $C$ and is transitive on all nonzero $t$. Only $\pm I$ fix its sign pair. This $H$ is normal over $\mathbf Q$ as the scalar subgroup is central in the full normalizer.

### The actual order-four action

Write $R(x,y)=(-y,x)$ on $E^2$. For any $\sigma\notin G_K$, the conjugate slope is $\alpha^p=-\alpha^{-1}$. The map $R$ takes its graph to the graph of $\alpha$ and preserves the product polarization. It gives a polarized isomorphism $J_{\alpha^p}\to J_\alpha$, compatible with the target $R$ under the corresponding maps $u$, by composing with $q_{\alpha^p}$. The induced genus-two isomorphism preserves $P\mapsto[2P-K_C]$. Consequently $R\sigma$ permutes the doubled sign pairs. Starting with any outer $\sigma$, transitivity over $K$ lets us multiply it on the left by an element of $G_K$ so that
$$
                         R\sigma Z=\pm Z.
$$
Here the Galois action commutes with $R$. Thus $\sigma Z=\pm R^{-1}Z$ and $\sigma^2Z=-Z$.

In particular
$$
                  \widehat h_E(x)=\widehat h_E(y)>0,\qquad
                  \langle x,y\rangle_E=0.
$$
Galois invariance gives equality of the two heights, and changes the sign of the cross term. Positivity follows because the pair is nontorsion. Therefore $x,y$ are independent modulo torsion. For the unique character $\delta:G_H\to\{\pm1\}$ with $\gamma Z=\delta(\gamma)Z$, both give independent points of $E^\delta(H)$. This holds for *each* mark.

One can identify the quartic extension without assuming that the two coordinates belong to the elliptic division field. On the actual label $t$, the composition $R\sigma$ acts as $-\alpha^{-1}\bar\rho_{E,p}(\sigma)$: applying $R$ to the conjugate representative $(\sigma t,0)$ gives $(0,\sigma t)$, congruent to $(-\alpha^{-1}\sigma t,0)$ modulo the graph of $\alpha$. Hence $\bar\rho_{E,p}(\sigma)t=\pm\alpha t$. An outer normalizer element acts semilinearly with the nontrivial involution on $C$, so its square on $t$ is $\alpha^p\alpha t=-t$. Its square is scalar and thus equals $-I$. Its trace is zero (a map $v\mapsto b v^p$ has trace zero in an $\mathbf F_p$-basis $1,\sqrt d$), whence its determinant is $1$ by Cayley–Hamilton. Therefore $\sigma$ acts on $H$ as a nontrivial involution $h$, fixes $\mu_p$ by the Weil pairing, and $\sigma^2\in G_H$.

Since $Z$ and $-Z$ differ, $\sigma^2Z=-Z$ proves $[H(Z):H]=2$ and $\delta$ is nontrivial. The extension $H(Z)$ is stable under $\sigma$ because $\sigma Z=\pm R^{-1}Z$. Its restriction has order four, since it squares to the nontrivial element over $H$ and its fourth power fixes $H$ and $Z$. Consequently $H(Z)/H^{h}$ is cyclic quartic, with intermediate field $H$ and $\mathbf Q(\mu_p)\subset H^h$. For comparison $K(E[p])/H^h$ is cyclic quartic as well, by the order-four matrix just computed. No equality of those two quartic fields is required.

The orthogonal pair lies on a twist over $H$ of degree $[H:\mathbf Q]=p^2-1$, and the smaller quartic base already contains $\mu_p$. Neither Merel's fixed-degree torsion bound nor a fixed-curve rank estimate supplies an absolute upper bound for these nontorsion pairs as $p$ varies.
