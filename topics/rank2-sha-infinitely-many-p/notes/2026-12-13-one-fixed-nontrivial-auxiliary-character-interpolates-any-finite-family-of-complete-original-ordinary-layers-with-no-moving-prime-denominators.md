# One fixed nontrivial auxiliary character interpolates any finite family of complete original ordinary layers with no moving prime denominators

Fix a split prime ideal $(\lambda)$ prime to $90$ in $K=\mathbf Q(\sqrt{-3})$, of norm $l$. On the original elliptic curve $E:y^2=x^3+225$ fix any nontrivial additive character $\eta:E[\lambda]\to\mu_l$ and a fixed number field $F$ defining its labels and values. There is a fixed finite set $S$ of finite primes of $F$ with the following simultaneous property. Choose any finite family of marked ordinary prime powers $\alpha_i=\pi_i^{b_i}$ prime to $S$, with any positive jet multiplicities $r_i$, and put
$$
                 Z=\sum_i r_i E[\alpha_i],\qquad
                       N=\deg Z=\sum_i r_i N\alpha_i.
$$
There is a single function $H$ over $F$ with only simple poles on the fixed tower $E[2\lambda^\infty]$ and
$$
   H(X+T)=\eta(T)H(X)\quad(T\in E[\lambda]),\qquad
   H|_Z=G|_Z,\qquad
   \deg\operatorname{div}_\infty H\ll_l N.                             \tag{1}
$$
It is an integral section with this pole bound on the entire smooth integral model over $\mathcal O_{F,S}$. In particular there are no moving finite-prime denominators. The equality on the full relative divisor includes the nonreduced connected study fibers. The integral Amice differences at $\pi_i$ are multiples of $((1+u)^{p_i^{b_i}}-1)^{r_i}$, giving the same finite Mellin tables and $r_ib_i$-digit comparison as the [explicit jet construction](2026-12-13-the-complete-native-jets-on-each-connected-layer-from-one-fixed-auxiliary-prime-tower-with-no-original-poles.md). No residue order condition on $\lambda$ at the different study primes is needed.

## Disjoint components on the integral model

Take $S$ to contain the primes dividing $90l$ and the fixed finitely many places needed for the smooth model and the original $G$. Its pole divisor is supported on primitive ninety-division points. These points have nonzero two-primary part, whereas the order of all the points in $Z+T$ is odd. These sets are disjoint on every geometric fiber over the base: old two-torsion is étale and the order ideals of the new labels are odd. Moreover $Z+T$ and $Z+T'$ are disjoint for $T\ne T'$ in $E[\lambda]$. Their difference would identify a nonzero $\lambda$-division point with a point annihilated by a product of the $\alpha_i$. The latter ideal is prime to $(\lambda)$, and all $\lambda$-division points remain distinct over the base. This also handles fibers over one of the study primes. We retain all multiplicities in $Z$, even where different study divisors meet at $O$.

For $k\ge1$ use the reduced relative divisor
$$
                    D_k=[\lambda^k]^*(E[2]\setminus\{O\}).
$$
It is finite étale of degree $3l^k$ and invariant under translation by $E[\lambda]$. Its support has nonzero two-primary part and is disjoint from all $Z+T$. Its intersection with the original primitive poles is also empty, because it has no five-primary part. Choose the least $k\ge1$ with $3l^k>l N$, so $3l^k\ll_l N$. Let $Z'=\sum_{T\in E[\lambda]}(Z+T)$; it has degree $lN$ on each fiber.

## Integral interpolation and the character

The exact restriction sequence for the two Cartier divisors has kernel $\mathcal O_E(D_k-Z')$. On every geometric fiber its degree is strictly positive, so $H^1$ vanishes by genus-one duality. The curve is proper and smooth over the localized integers. Cohomology and base change gives vanishing of $R^1$ for the kernel, hence surjectivity onto the relative restrictions. The base is affine, yielding surjectivity for global sections over $\mathcal O_{F,S}$ itself. On $Z'$ prescribe the original integral restriction $G|_Z$ on the component $Z$ and zero on every other component $Z+T$. Disjointness of these components makes this a single integral restriction. Let $g$ be an integral lift in $\mathcal O_E(D_k)$, using the canonical rational-function interpretation of that sheaf. Define
$$
                         H(X)=\sum_{T\in E[\lambda]}\eta(-T)g(X+T).
$$
Translation invariance of $D_k$ keeps every term in the same integral section space. Reindexing proves the character law in (1). Only $T=0$ contributes upon restriction to $Z$, as a scheme-theoretic identity, giving the prescribed jets. In particular $I_\lambda H=0$ already after one trace. No normalization by the order of the auxiliary group is required.

At a study completion the connected divisor $E[\alpha_i]$ has equation $(1+u)^{p_i^{b_i}}-1$ in an ordinary multiplicative coordinate. Both functions are integral germs there. Restriction to $Z$ consequently gives the stated ideal divisibility before any specialization. For a finite tame or wild character of conductor dividing $p_i^{b_i}$, testing against degree $<r_i$ yields exact equality, and testing against any integral Mellin weight yields precision $r_i b_i$ by the finite-difference calculation of the linked construction.

The pole budget has the correct order for an individual layer: the nonzero rational difference $H-G$ has at least $\deg Z$ zeros counted with multiplicities, while its pole degree is at most $\deg D_k+\deg\operatorname{div}_\infty G$. The same inequality applies to the full simultaneous divisor in (1). The fixed-character lift controls every finite denominator outside $S$ and the pole degree. The argument gives no archimedean size bound for the chosen section, and a nonzero member of the auxiliary character space can still have zero original central derivative.
