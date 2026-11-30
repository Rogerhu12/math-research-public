# Two fixed Kato systems give the primitive rank-zero line and the complete toric square at the dihedral node

**会话核验：2026-11-30。** 承接[三角通常 Selmer 全消](R1082-moving-cm-sha-vanishing-and-integral-four-corner-node.md)、[第二域完整周期](R1082-complete-unit-genus-period-on-the-second-inducing-field.md)和[实际单侧格](R1082-physical-one-sided-selmer-and-the-full-paired-reference-axis.md)。根实读 Kato 原 Theorem 12.5(1) p.221，核未平均的字符和、负 Betti 框及真实 twist 的微分方向；整性由已证 usual0 的 PT 推出，没有借用不适合 CM 的 12.5(4) 大像假设。

Use the $p$-progression and notation of (N1)–(R3). Put $n_1=137\cdot19,\ n_2=33n_1=137\cdot627$, $B_i=E_{n_i}$, $D_i=E_{pn_i}$. Thus both $B_i$ are fixed elliptic curves good at the varying prime; both $D_i$ have additive reduction there. Write $\omega_n=dx/(2y)$ and let $\Omega_n$ be the full real Néron period. All models here are minimal and $\Omega_n=\Omega_1/\sqrt n$. Set
$$
 A_i={L(D_i,1)\over\Omega_{pn_i}}\in\mathbf Z_{(p)}^\times .
$$
The inclusion is for all sufficiently large $p$ on the stated progression by (O1)–(O4). The local field $K_{\mathfrak p}$ for $K=\mathbf Q(\sqrt{-33})$ is identified with $\mathbf Q_p$ by the chosen embedding.

**S1. Fixed Betti normalization and full conductor-$p$ specialization.** For each fixed $B_i$, identify the rational weight-two newform motive and $H^1(B_i)$ by a rational modular parametrization. In this identification normalize the negative Betti datum for Kato by
$$
       \gamma_i^-=\operatorname{per}^-(\omega_{n_i})/(i\Omega_{n_i}).
 \tag{S1}
$$
This is a rational Betti vector. The endomorphism $[i]$ exchanges the real and anti-real period directions, and $\Omega_{n_i}$ is twice the positive generator of the real period lattice because there are two real components. In particular this convention is independent of $p$ and uses the full real period. The rational comparison absorbs any fixed modular parametrization factor once in (S1).

Let $\eta=(\,\cdot\,/p)=\chi_{-p}$ and $\tau=\sum_{a\bmod p}\eta(a)\zeta_p^a$ with the usual complex embedding $\zeta_p=\exp(2\pi i/p)$. Thus $\tau=i\sqrt p$ and $\tau^2=-p$. At the first cyclotomic layer take the **unnormalized** sum $\sum_{\sigma}\eta(\sigma)\sigma z_{i,p}$, where $z_{i,p}$ is the specialization of Kato's zeta element with Betti datum (S1). It differs from the averaged projector by exactly $p-1$. Use the standard weight-two self-dual elliptic identification. Kato's Theorem 12.5(1), printed p. 221, with $k=2,\ r=1,\ n=1$ and character $\eta$ gives
$$
 \exp^* \operatorname{loc}_p
        \left(\sum_\sigma\eta(\sigma)\sigma z_{i,p}\right)
   ={L(B_i,\eta,1)\over i\Omega_{n_i}}\omega_{n_i}
   ={A_i\over\tau}\omega_{n_i}.                             \tag{S2}
$$
The sign in the period projector is $(-1)^{k-r-1}\eta(-1)=-1$, the $(2\pi i)$-power is zero, and the removed local Euler factor of the primitive conductor-$p$ twist is one. The theorem permits any rational Betti vector. No hypothesis on a large Galois image is used in part (1).

Over $\mathbf Q(\zeta_p)$ the actual twist isomorphism $B_i\to D_i$ sends $(x,y)$ to $(-px,\tau^3 y)$ and pulls $\omega_{pn_i}$ back to $\tau^{-1}\omega_{n_i}$. Transporting the unnormalized sum via this isomorphism and descending its invariant class through the prime-to-$p$ group gives a rational cohomology class $z_i\in H^1(\mathbf Q,V_pD_i)$, relaxed at $p$ and finite elsewhere, satisfying
$$
              \exp^*\operatorname{loc}_p z_i=A_i\omega_{pn_i}.
 \tag{S3}
$$
For clarity about the direction of transport, the covariant map on Tate modules induces the pushforward $(\iota^{-1})^*$ on invariant differentials for an isomorphism $\iota$ of principally polarized elliptic curves. Thus (S2) goes to (S3). At the rational level away from $p$, $H^1(\mathbf Q_v,V_pD_i)=0$ for $v\ne p$ by self-duality, vanishing of $H^0$, and the local Euler characteristic.

**S2. Integral bottom layers with the physical lattices.** For large $p$, the model $D_i/\mathbf Q_p$ has additive reduction of potentially good type and Tamagawa number prime to $p$. Over the ramified quadratic extension it has good supersingular reduction. The residual fundamental characters of the good Gaussian curve have no invariants even after restriction to a subgroup of inertia of index two, so $D_i(\mathbf Q_p)[p]=0$. The formal logarithm is an isomorphism from $D_{i,1}(\mathbf Q_p)$ to $p\mathbf Z_p$ for the stated minimal differential, and $D_{i,0}/D_{i,1}\simeq\mathbf F_p^+$. The full local $p$-adic completion therefore has logarithm lattice exactly $\mathbf Z_p$. Its Kummer lattice is self-orthogonal and the singular lattice is its integral dual. By the adjointness of the formal logarithm and the dual exponential under local Tate duality, $\exp^*$ carries that singular lattice onto $\mathbf Z_p\omega_{pn_i}$. Here and below the Tate invariant and the two dual exponentials use the same sign convention.

For $T_i=T_pD_i$, the map from the relaxed-at-$p$ group with the actual finite conditions elsewhere to this singular lattice is an integral isomorphism. Indeed the finite $p^j$ usual Selmer groups and their duals vanish by (O4), and localization in Poitou–Tate is an isomorphism onto the local singular quotients at every $j$. Inverse limits give the integral assertion (the finite groups form Mittag–Leffler systems). Its local image is the unique opposite isotropic line in the hyperbolic plane as in (R2). The rationalized version has trivial kernel, so (S3) proves that the very class $z_i$ obtained from the fixed Kato system is in that integral relaxed group and is a generator. This establishes integrality and primitivity of these bottom layers without assuming the large-image condition of Kato Theorem 12.5(4) for a CM curve, and without assigning a $p$-unit modular degree to either moving curve.

**S3. Its literal ordinary-coset pairing.** Let $\delta=\sqrt{-33}$ for the chosen prime of $K$. The $K$-isomorphism $\iota:D_1\to D_2$, $(x,y)\mapsto(-33x,\delta^3 y)$, pulls $\omega_{pn_2}$ to $\delta^{-1}\omega_{pn_1}$. It identifies $T_pD_2$ over $\mathbf Q$ with $T_pD_1\otimes\chi_K$ when the quadratic character frame is included. Denote the transported second global class by $z_2'$. In local $D_1$ coordinates its dual exponential is $\delta^{-1}A_2\omega_{pn_1}$. In the two rational eigenlines of $\operatorname{Ind}_K^\mathbf Q(T_pD_1|_{G_K})$ take the single global class
$$
        Z=A_2 z_1(1,1)+\delta A_1 z_2'(1,-1).
 \tag{S4}
$$
Coefficients may be taken in $\mathbf Z_p$: $\delta$ is the fixed chosen local image, a unit. Both terms before the coset vectors have the same singular value $A_1A_2\omega_{pn_1}$. Their full local classes are equal, not solely their singular quotients, because each is in the same unique complementary isotropic line. Therefore localization of $Z$ vanishes at the second prime and at the first has dual exponential
$$
       2 A_1 A_2\,\omega_{pn_1}
            = 2 c_{K,h} S(p)^2\,\omega_{pn_1},\qquad
 c_{K,h}={A_1(p_0)A_2(p_0)\over S(p_0)^2}\in\mathbf Q^\times .
 \tag{S5}
$$
The last equality is the complete normalized toric identity (P3), whose conductor factor cancels the two Néron periods. Exchange of the two inducing cosets exchanges the designated primes and the sign on the second term. For every sufficiently large prime on the ray $Z$ is a primitive generator of the actual paired rank-zero line of the four-character center. By (R2) of the preceding proof it has a primitive lift on the entire $K$ auxiliary axis, for example by prescribing its singular value on the chosen identity sheet and zero on the others before applying the unique integral graph.

This result identifies two fixed original Kato systems and their complete cyclotomic quadratic specializations. Equality to a full mixed diagonal class attached to $E$ and the two dihedral inductions would require a further reciprocity or specialization theorem. In particular (S5) does not remove the factor $L(E,1)$ from an independent triple product factorization.

Source for (S2): K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), Theorem 12.5(1), p. 221, together with the period maps of §6.3, https://www.numdam.org/article/AST_2004__295__117_0.pdf . For comparison, the two Kato terms with cosets $(1,1),(1,-1)$ and the de Rham twist scale occur in Bertolini–Darmon–Venerucci, *Heegner points and Beilinson–Kato elements*, §4.2 (24), §4.3 preceding (26). Their Beilinson–Flach comparison under their hypotheses is not needed in (S1)–(S5): https://www.math.mcgill.ca/darmon/pub/Articles/Research/77.BDV/bdv-advances.pdf .


## Accessible primary edition

Kato's complete original statement, including the unnormalized sum over the finite cyclotomic Galois group and its period sign, is also available in the [Numdam archive](https://archive.numdam.org/item/AST_2004__295__117_0.pdf), printed p.221. The character in the present specialization is quadratic, so the inverse-character convention in an eigenprojection has no effect.
