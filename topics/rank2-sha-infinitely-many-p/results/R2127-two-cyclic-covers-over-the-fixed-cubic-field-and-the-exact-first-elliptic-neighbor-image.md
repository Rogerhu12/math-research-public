# R2127 — Two cyclic covers over the fixed cubic field and the exact first elliptic neighbor image

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-cyclic-covers-over-the-fixed-cubic-field-and-the-exact-first-elliptic-neighbor-image.md)。以下保留全部证明正文。

# Two cyclic covers over the fixed cubic field and the exact first elliptic neighbor image

Take $K=\mathbf Q(\sqrt{-3})$, $D=E_1$, $E=E_{225}$ and $C=E_{1/225}$. Use the original $u_n$, angular fields $F=L_m$ and $n=p^m$ from [the actual K3 lattice](../notes/2026-12-11-the-fixed-modular-k3-surface-its-degree-eight-correspondence-and-the-original-angular-brauer-lattice.md), with $p$ a sufficiently large inert prime. Put $F'=F(b)$ for the fixed $b^3=15$. Under the two cubic scalings the source and target are $D$ over $F'$ and $u_n$ is the involution $c$ on $D[n]$ induced by complex conjugation of the real model. Because $\psi=\bar\psi\bmod n$ over $F$, the arithmetic action on $D[n]$ over $F$ is by rational scalars. In particular $c$ on these coefficients and both of its cyclic lines $H_+,H_-$ are defined already over $F$. Write $q_\pm:D\to N_\pm=D/H_\pm$. We use $c_*$ on finite-coefficient cohomology, without extending it as an endomorphism of the elliptic Weil–Châtelet group.

## An actual cyclic construction and the role of the cubic field

For $x\in H^1(F,E[n])$, restrict to $F'$ and use the source scaling to write its class as $v\in H^1(F',D[n])$. The actual two elliptic torsors over $F'$ have classes $\alpha=[v]$ and $\beta=[c_*v]$. Put $v_\pm=(v\pm c_*v)/2$; these are classes with coefficients in $H_\pm$. Consequently
$$
    2[v_+]=\alpha+\beta,\qquad 2[v_-]=\alpha-\beta,\qquad
             q_{+*}\beta=-q_{+*}\alpha.                               \tag{1}
$$
Each $[v_\pm]$ is principalized by one geometrically connected cyclic étale cover of a genus-two base, of degree exactly $n$. Twist $q_\pm:D\to N_\pm$ by translations through $v_\pm$ to obtain a cover of $N_\pm$ whose source is the elliptic torsor of class $[v_\pm]$. On a short Weierstrass model of $N_\pm$ take the smooth projective curve given by adjoining $\sqrt{x_{N_\pm}-a}$, with $a\in F$ avoiding the branch values of the $x$-coordinate. Its quadratic map to $N_\pm$ is branched precisely at the two simple zeroes, with the pole at the origin of even order. The genus is two by Riemann–Hurwitz. Pull the twisted isogeny back to this curve. The fiber product is geometrically connected since the two geometric function field degrees are $2$ and $p^m$, and the isogeny cover is geometrically Galois. It is étale and has the desired map to the elliptic torsor. In particular the genus-two bases can be chosen before $x$.

The product of these two independent curve function fields over $F'$ therefore principalizes both original classes. When $\alpha=0$, either sign by itself principalizes $\beta$, by (1). This applies in particular to the actual Brauer evaluations at rational points of $E$. More generally, vanishing of $q_{+*}\beta$ is exactly the condition for lifting $\beta$ from $H^1(F',H_+)$ and thus realizing this particular cyclic isogeny construction directly for $\beta$.

The fixed degree-three extension has minimal possible degree among changes of constants of degree prime to $p$ which can make a nonzero $p$-primary class over $F$ principalizable by a product of geometrically cyclic étale $p$-covers of genus-two curves. Indeed if $[T:F]$ is prime to $3p$, restriction preserves nonzero $p$-primary classes. At some place of $T$ above a chosen old place of $F$ the local ramification degree is prime to three, since the sum of the local degrees is $[T:F]$. There the old cubic inertia on $C$ still acts nontrivially. The inert injectivity proof [for every cyclic cover](../notes/2026-12-11-what-every-cyclic-etale-cover-of-every-genus-two-base-can-principalize-on-the-inverse-cm-curve.md) needs only one such old place: its nontrivial inertia makes $C[p]$ irreducible there. The determinant argument and the cyclic induction then apply over $T$, and the product still preserves the class. At $F'$ the explicit two covers above achieve the bound for every nonzero class arising as the original $\beta$. This degree statement does not assert anything about changes of constants having degree divisible by $p$.

## Exactly which original classes are killed by the one elliptic neighbor

Let $U_E,U_C\subset H^1(F',D[n])$ denote the Kummer images of $E(F)/n$ and $C(F)/n$ under their two fixed scalings. For the class $v$ above the exact criterion is
$$
        q_{+*}\beta=0\quad\Longleftrightarrow\quad
                      v\in U_E+c_* U_C.                               \tag{2}
$$
To see this, act by $S=\operatorname{Gal}(F'/F)$ in the fixed $D$ coordinates. The extension is cubic by ramification at five. For a generator $\sigma$ the source and target scalings identify the original restrictions with the two complementary old eigenspaces $V_E,V_C$ having eigenvalues $\epsilon,\bar\epsilon$ in $\mathcal O_K/n$, with $\epsilon$ a primitive cube root. The projectors exist integrally since $3$ is prime to $p$. This is descent along a prime-to-$p$ extension; the complementary old point Kummer modules are exactly $U_E,U_C$. Indeed after descent with the two cubic scalings the corresponding fixed point groups give $E(F), C(F)$, and reduction mod $n$ and taking their eigenspaces commute by the degree-three norm projector. The map $c_*$ interchanges $V_E,V_C$ and commutes with the arithmetic action of $\sigma$ on the underlying $D$-cohomology.

The augmentation part for $S$ of $H^1(F',H_+)$ inside $H^1(F',D[n])$ is exactly
$$
                    \{w+c_*w:w\in V_E\}.                             \tag{3}
$$
In fact its inclusion is split by the coefficient projector $(1+c)/2$. Its fixed-vector equation $c_*h=h$ relates the two old components as in (3). The $S$-augmentation projector $1-(1+\sigma+\sigma^2)/3$ has rational scalars, so it preserves both the cyclic-line cohomology and the point Kummer subgroup. Now $q_{+*}\alpha=0$ precisely when $v$ is the sum of a point Kummer class and a cohomology class with coefficients in $H_+$. Applying the augmentation projector and using (3) says $(v,0)=(w,c_*w)+(P_E,P_C)$ with $P_E\in U_E$, $P_C\in U_C$. This is equivalent to the right side of (2). Equation (1) gives the assertion for $\beta$.

For $m=1$ this gives a direct geometric map with exactly the two original Mordell–Weil dimensions as its kernel. With $k=\mathcal O_K/p$ one obtains an additive injection
$$
     \Sha(E/\mathbf Q)[p]\otimes_{\mathbf F_p} k
                   \lhook\joinrel\longrightarrow
                  \Sha(N_+/F')[\widehat q_+].                         \tag{4}
$$
Here $\widehat q_+:N_+\to D$ is the dual of the actual cyclic $p$-isogeny. The image is the restriction and $q_+$-pushforward of the actual finite moving eigenspace $Z_1$ from [the exact length computation](../notes/2026-12-11-the-exact-original-primary-length-in-the-moving-eigencharacter-on-one-fixed-curve.md). Scalar action on the displayed image may be read using the old cubic operator $\sigma$, as explained below; no maximal order action on $N_+$ is being assumed.

For details take the original $\operatorname{Sel}_p(E/\mathbf Q)\otimes k$ in its Shapiro orientation over $K$. On restricting to $F=L_1$ its $E$-coefficient class is invariant under the tame angular group $\Delta=\operatorname{Gal}(F/K)$, of order prime to $p$. Under $u_p$ its transform has the original angular character $\vartheta\bmod p$. Restriction on finite coefficients is injective here by prime-to-$p$ degree, including the further cubic extension. At inert $p$ one has $b_1=0$ and the true locally soluble comparison identifies this whole Selmer module with $Z_1$: the local condition $V_1$ is the ordinary finite condition $B_1$, the point kernel has length $b_1=0$, and the comparison is onto by [the norm calculation](../notes/2026-12-11-universal-norms-and-capitulation-in-the-actual-finite-moving-eigenspaces.md). Hence every image in (4) is locally soluble. Also $\widehat q_+q_+=[p]$, which places it in the indicated cyclic-isogeny kernel.

To compute the kernel in (2), work after returning $V_E$ to the $E$ coordinates over $F$. Both point submodules in its sum are stable under $\Delta$: for $c_*U_C$ this follows from Galois equivariance up to the angular scalar of $u_p$ and CM stability of the point subgroup. Averaging over $\Delta$ therefore commutes with this sum. On its first summand the invariant point image is precisely the restriction of $E(K)/p$ in this orientation, by the tame norm projector. This is the original Mordell–Weil subspace of dimension two over $k$: the $+$-part under complex conjugation gives the rational points, and the CM unit at $p$, $\sqrt{-3}$, interchanges the $+$- and $-$-parts with square $-3$. On its second summand invariance means exactly the angular eigencharacter on the $C$ point Kummer subgroup. The point length there is $b_1=0$, by the same point-lattice computation. This proves that precisely the original Mordell–Weil classes are killed. The ordinary Kummer sequence proves (4).

## Crossing all primitive directions at a given depth

Let $H\subset D[n]$ be any primitive cyclic subgroup, and $q_H:D\to N_H=D/H$. All are defined over $F$. For any original $\beta$ under discussion the order of $q_{H*}\beta$ is **independent of $H$**. Indeed the primitive lines in the unramified quadratic rank-one CM module $D[n]$ are transitive under $(\mathcal O_K/n)^\times$: any primitive cyclic generator is an $\mathcal O_K/n$-basis vector. If $H'=aH$, lift $a$ to an element of $\mathcal O_K$ of norm prime to $p$. It induces a prime-to-$p$ isogeny $a_N:N_H\to N_{H'}$ and
$$
                  (a_N)_*q_{H*}\beta=q_{H'*}(a\beta).               \tag{5}
$$
On $\beta$ the old cubic $\sigma$ acts by $\bar\epsilon$. Thus $a\beta=(A+B\sigma)\beta$ for suitable rational integers $A,B$ with $A+B\bar\epsilon\equiv a\pmod n$. The quotient maps are defined over $F$ and commute with $\sigma$. Moreover $1+\sigma+\sigma^2$ kills the image classes. The operator $A+B\sigma$ on this augmentation module is invertible modulo $n$, since $a$ is a unit and $\mathbf Z[\sigma]/(1+\sigma+\sigma^2)\simeq\mathcal O_K$. Both sides of (5) therefore have the orders claimed. In particular meeting every one of the $p+1$ first-level kernels tests exactly the same classes as the single neighbor in (4). This applies without independently assuming any cyclic-isogeny BSD formula.

The image in (4) gives a finite cyclic-isogeny target for the missing upper bound. In particular a bound of one on its $k$-dimension at infinitely many inert primes would give vanishing of the original $p$-torsion there by the evenness of $\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$ for this curve. The calculation achieves the single-cover principalization of the known evaluations and identifies the entire residual obstruction; it does not establish that bound on the neighbor images.
