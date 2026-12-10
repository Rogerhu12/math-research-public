# R1604 — Both exchanged local lines and alternating class group positions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-both-local-lines-at-the-exchanged-point-from-the-odd-and-even-positions-of-one-bare-class-group.md)。以下保留全部证明正文。

# Both local lines at the exchanged point from the odd and even positions of one bare class group

**Proved.** Take $C=E_{225}$ or $E_{5625}$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large $p\equiv\pm1\bmod360$. Put $r=p-\chi_K(p)$, $\theta=[\overline{\psi^c/\psi}]$, $\eta=\psi\theta$, writing $\psi=\psi_C$. Use the same marked coefficient place as in the [two-sign comparison](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md). Put $O=\mathcal O_{K,\mathfrak p}^{\wedge}$, $M_b=K(C[p^b])$, $G_b=\operatorname{Gal}(M_b/K)$ and
$$
 \beta=\psi\langle\psi/\psi^c\rangle^{-1}=\eta^c,\qquad
 J_b=(O/p^b)\otimes_{\mathbf Z_p[G_b],\,\beta}
                        (\operatorname{Cl}(M_b)\otimes\mathbf Z_p).
$$
All characters in the tensor are read modulo $p^b$. Write $\lambda_i(b)$ for the elementary exponents in decreasing order padded by zeros. They stabilize to a finite list $\lambda_i$ and $\lambda_i(b)=\min(b,\lambda_i)$.

For the *same* marked weight-two representation of $\eta$, let $B^+$ use the actual Bloch–Kato line if $p$ is inert, the other self-annihilating line if $p$ splits; let $B^-$ use the remaining line. Then
$$
 B^+\simeq\bigoplus_{i\ge1}(\mathbf Z/p^{\lambda_{2i-1}})^2,\qquad
 B^-\simeq \mathbf Q_p/\mathbf Z_p\oplus
                \bigoplus_{i\ge1}(\mathbf Z/p^{\lambda_{2i}})^2.       \tag{1}
$$
In particular the **entire finite quotient** of the ordinary rank-one companion is read in the even positions. Its local Mordell–Weil index in the [ordinary specialization](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md) is
$$
                  t=\sum_{i\ge1}(\lambda_{2i-1}-\lambda_{2i}).      \tag{2}
$$
For inert $p$ the very same sum measures the order exponent of the image of localization on the finite companion. The actual inert Heegner point index for the target in the [primitive reference comparison](../notes/2026-12-10-the-primitive-reference-heegner-point-and-the-first-tangent-of-the-inert-conductor-one-orbit.md) is $\sum_i\lambda_{2i-1}$ instead.

For either type, take any positive multiple $n$ of the progression $L$ of the [simultaneous theorem](../notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) and of $r$. Then
$$
 n\equiv-1\bmod p^{b-1}\ \Longrightarrow\
                 B_{C,n,p}[p^b]\simeq B^+[p^b].                     \tag{3}
$$
The finite subgroups agree inside global cohomology under the coefficient identification. For $b>\lambda_1$ this is an isomorphism of the **whole** finite groups. The assignment of the opposite local condition at a split prime is necessary in (3).

## The strict group and the two integral summands

Let $T$ be the marked $\mathbf Z_p$-lattice of the weight-two companion and $D=T[1/p]/T$. After scalar extension to $O$ the lattice is induced from $\beta$: inducing from $\eta^c$ gives the same representation, and reduction gives the absolutely irreducible original induction. For clarity, the finite coefficient comparison with a higher weight in (3) descends to $\mathbf Z/p^b$: over $O/p^b$ the characters $\psi(\psi/\psi^c)^n$ and $\beta$ agree modulo $p^b$. A matrix intertwining the inductions over $O/p^b$ is a linear combination, in a basis of $O$ over $\mathbf Z_p$, of intertwining matrices over $\mathbf Z/p^b$. At least one component is nonzero residually; by absolute irreducibility it is invertible. This also handles both markings at the unramified quadratic coefficient extension.

The proof by class field theory of [the bare division-field comparison](../notes/2026-12-10-all-the-higher-weight-and-original-selmer-types-from-the-same-bare-division-fields.md) applies to $\beta$ at every exponent. Indeed $\beta\bmod p^b$ factors through $G_b$, its residual character and all the relevant old and study inertia restrictions used there are unchanged. In particular an equivariant unramified restriction over $M_b$ has zero localization at $p$: local inertia acts on the coefficient with a nontrivial residual scalar in the inert case; at a split place on the étale branch use the nontrivial residual Frobenius, the full decomposition group acting trivially on the unramified quotient. Thus, writing $S$ for the strict Selmer subgroup in $H^1(\mathbf Q,D)$ with zero localization at $p$ and the same old conditions, $S[p^b]$ has exponents $\lambda_i(b)$. This uses absence of local and global residual invariants to commute kernel with truncation. We may compare the lists after unramified scalar extension without repeating their entries.

The strict group is finite. In the inert case it is contained in the finite usual companion group. In the split case the ordinary specialization proves that the usual group has corank one and its divisible summand localizes by a nonzero scalar of valuation $t$ to the local finite line, leaving only a finite kernel. This proves the stability and truncation assertions on $\lambda_i$.

By residual vanishing and local duality $H^1(\mathbf Q_p,T)$ is a free rank-two module with perfect symmetric form, and for $D$ the local group is its tensor with $\mathbf Q_p/\mathbf Z_p$. The actual saturated finite line is isotropic. Given its generator, complete to a hyperbolic basis by subtracting half the self-pairing from a dual vector in the direction of that generator. These are the only two isotropic summands, over $\mathbf Z_p$ and over each $\mathbf Z/p^b$: after rescaling a primitive vector with one unit coordinate, the isotropy equation is twice the other coordinate equal to zero. Each reduces to a different line over $\mathbf F_p$.

For each $b$ choose a positive $n$ as in (3), possible by the Chinese remainder theorem. The higher-weight group is finite with exponents in pairs and its mod-$p$ Selmer dimension even. At inert $p$ the usual companion has even residual dimension and at split $p$ it has odd residual dimension by the two-sign theorem. Two different lines give residual dimensions differing by one: the global relaxed image is a self-annihilating line by Poitou–Tate. Hence the higher-weight condition reduces to the designated plus line in both cases. The unique isotropic lift proves (3) at this $b$, with the residual and higher local conditions away from $p$ unchanged. In particular $B^+[p^b]$ has paired exponents at every $b$.

## Interlacing in both directions

The quotient $B^+[p^b]/S[p^b]$ is cyclic by localization, so each odd position of $S[p^b]$ equals the common exponent of the corresponding pair of $B^+[p^b]$, by interlacing. Since the former exponents are bounded independently of $b$, $B^+$ is finite with the asserted type. The bound on $b$ for full equality in (3) follows since a finite group with an exponent at least $b$ would still display that exponent truncated to $b$.

At level $b$ let $Y_b$ be the global relaxed image in the hyperbolic plane over $\mathbf Z/p^b$. It equals its orthogonal by Poitou–Tate. Its intersection with the minus line is the annihilator in that line of its projection to the plus line. Also it has length $b$. Consequently the two intersections have complementary lengths: indeed if the plus intersection has length $u$, the projection to the minus line has length $b-u$, and the projection to the plus line must equal the plus intersection. For the last assertion, take a vector whose plus coordinate generates the projected ideal $p^i$. Its minus coordinate lies in $p^{b-i}$ by isotropy, and $0\oplus p^{b-i}$ is exactly the minus intersection by self-annihilation. Subtract that coordinate. This argument also covers zero projection. Therefore
$$
 \begin{aligned}
 \operatorname{length}B^-[p^b]
  &=b+2\operatorname{length}S[p^b]-\operatorname{length}B^+[p^b]\\
  &=b+2\sum_{i\ge1}\min(b,\lambda_{2i}).
 \end{aligned}
$$
These lengths for all $b$ determine (1): the successive differences count cyclic summands reaching $b$, including one divisible summand. The groups are cofinitely generated since their residual groups are finite.

Finally the length of $B^+/S$ equals the sum in (2), proving the inert localization assertion. The localization of the divisible summand of $B^-$ surjects onto the whole minus local line, since it has finite kernel. The exact sequence
$$
 0\longrightarrow S\cap B^-_{\rm div}\longrightarrow S
    \longrightarrow B^-/B^-_{\rm div}\longrightarrow0
$$
then gives the same sum for the length of the kernel on that summand. In the split case this is precisely $t$, proving (2).

## Simultaneous full realization

There is an infinite set of study primes of either prescribed type, or containing infinitely many of each, on which (3) can be used simultaneously for any finite selection, **without the finite exponents on the companion side**. Inductively choose the next prime congruent to the desired sign modulo $360$, congruent to $2$ modulo every earlier prime, larger than every earlier $r$, and prime to $L$. Dirichlet's theorem applies since all earlier primes exceed five. Thus no selected prime divides any selected $r$. Given a finite selection, require a common $n$ divisible by $L$ and all its $r$'s, and impose the congruences of (3) with $b$ larger than the respective maximal exponents. At any other members of this same finite selection one may instead impose $n\equiv0\bmod p^{j-1}$ for a prescribed usual depth $j$. The Chinese remainder theorem provides a single positive weight with all these properties. Consequently one original-level motive realizes, at will on disjoint finite subsets, the *whole* finite plus groups and the original usual groups to the specified depths. This still varies the common weight with the selection.
