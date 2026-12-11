# R1843 — Simultaneous full Selmer localization and the two marked Euler operators at an auxiliary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-full-selmer-localization-and-the-two-marked-euler-operators-at-an-auxiliary-prime.md)。以下保留全部证明正文。

# Simultaneous full Selmer localization and the two marked Euler operators at an auxiliary prime

Fix $E:y^2=x^3+225$ over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large study prime $p$ and $b=p^a$, $a\ge1$. Let $T=E[b]$, $S=\operatorname{Sel}_{b}(E/\mathbf Q)$, and let $\mathfrak m$ be a one-sided modulus away from $30p$ as in [the inert auxiliary realization](../notes/2026-12-11-actual-inert-auxiliary-primes-realizing-the-wild-difference-operators-at-two-marked-study-places.md). Write $G_{\mathfrak m}=(\mathcal O_K/\mathfrak m)^\times/\mu_6$. Fix a basis of $T$ and a complex conjugation $c$, as well as the orientations at the primes used for the power-residue characters. The identifications of the unramified local cohomology below are by evaluation on arithmetic Frobenius, with a prime above $q$ chosen in the corresponding governing field.

At **inert auxiliary primes**, let $g\in G_{\mathfrak m}$ and let
$$
                L:S\longrightarrow T/(c-1)T\simeq\mathbf Z/b
$$
be any module homomorphism. There are positive-density choices of inert $q$ with $v_p(q+1)=a$ such that the localization of every class in $S$ at $q$ is exactly $L$ and the native full transfer across $(q)$ is $1+q^{-1}[g]\equiv1-[g]\bmod b$. At ordinary study primes, independently prescribe the pair $(\zeta_b^h,\zeta_b^{-h})$ of Frobenii of $v,\bar v$ in the degree-$b$ quotient of the ray at $(q)$. At inert study primes its sole Frobenius there is trivial.

At **split auxiliary primes**, prescribe $g_1,g_2\in G_{\mathfrak m}$ and a homomorphism
$$
                                L:S\longrightarrow T.
$$
There are positive-density choices of oriented $q=\lambda\bar\lambda$ with $v_p(q-1)=a$, $\operatorname{Fr}_q=1$ on $T$, and localization $L$ at $q$. The two actual Euler factors, one for each removed prime, reduce respectively to $1-[g_1]$ and $1-[g_2]$ in the original lower group ring modulo $b$. At an ordinary study prime the two study Frobenius rows on the oriented degree-$b$ auxiliary quotients can simultaneously have exponents $(u,v)$ at $\lambda$ and $(-v,-u)$ at $\bar\lambda$, for any $u,v\in\mathbf Z/b$ in conjugate residue orientations. This split choice is anomalous for $E$ at $p$, as required by its full two-dimensional local evaluation. It does not satisfy the nonanomalous hypothesis in the quadratic primary-order test.

## The full translation group on the original Selmer group

Let $F=K(E[p^{a+1}])$. This is Galois over $\mathbf Q$ and contains $\mu_{p^{a+1}}$ by the Weil pairing. Over $K$ its group acts as the full Cartan $(\mathcal O_K/p^{a+1})^\times$. Indeed the CM character sends $(z)$ to $\epsilon(z)z$. Global generators $z\equiv1\bmod90$ can have any prescribed unit residue modulo $p^{a+1}$ by CRT. The Artin action on prime-to-conductor torsion gives the indicated Cartan, and complex conjugation acts semilinearly for its nontrivial involution.

Restriction of $S$ to $H^1(F,T)=\operatorname{Hom}(G_F,T)$ is injective. The kernel is contained in $H^1(\operatorname{Gal}(F/\mathbf Q),T)$ by inflation–restriction. The rational scalar $2$ in the Cartan is central in this group and $2-1$ acts as the identity on $T$, so Sah's lemma makes that cohomology group zero. Let $F_S/F$ be the joint translation field of the restricted classes and $H$ its Galois group. There is an inclusion
$$
                           H\ \subset\ \operatorname{Hom}(S,T).
$$
The field $F_S$ is Galois over $\mathbf Q$: the restricted homomorphisms are equivariant for the full image of the rational Tate representation since the original classes are rational. Conjugation on $H$ acts on the output $T$, leaving the index in $S$ fixed. The algebra generated on $T$ by the Cartan and $c$ is $\operatorname{End}_{\mathbf Z/b}(T)$. To verify this, identify $T$ with $\mathcal O_K/b$. Its units additively span this étale quadratic algebra, as can be seen separately in the split and unramified quadratic cases (or by writing each residue as a difference of two units for $p>3$). The semilinear involution differs from $z\mapsto\bar z$ by a Cartan unit. Every endomorphism has the form $z\mapsto A z+B\bar z$, since its values at $1,\sqrt{-3}$ recover $A+B$ and $A-B$, and $2\sqrt{-3}$ is invertible.

The full matrix units therefore show $H=T\otimes M$ for a submodule $M$ of $S^\vee=\operatorname{Hom}(S,\mathbf Z/b)$. If $M$ were proper, the perfect finite evaluation pairing $S\times S^\vee\to\frac1b\mathbf Z/\mathbf Z$ would give a nonzero element of $S$ annihilated by $H$. Its restriction to $F$ would be zero, contrary to injectivity. This proves
$$
                   \operatorname{Gal}(F_S/F)=\operatorname{Hom}(S,T). \tag{1}
$$
The proof works for arbitrary invariant factors of the finite group $S$. Both $F$ and $F_S$ are unramified away from $2,3,5,p$: at every other prime the usual local Kummer condition comes from the finite étale multiplication map on the good elliptic scheme and gives unramified classes.

At an ordinary study prime put $B=F(\pi^{1/b},\bar\pi^{1/b})$, where $\pi=\psi(v)$. Since $F/K$ is abelian, the same nonnormal-degree-$p$ argument as for $K(\mu_{p^{a+1}})$ in the cited inert auxiliary construction proves that its radical group is $(\mathbf Z/b)^2$. These two translations are also disjoint from (1) over $F$. Indeed over the scalar $2\in\operatorname{Gal}(F/K)$, conjugation multiplies (1) by $2$ and multiplies the radical group by $4$ through the Weil determinant. The intersection of the two extensions over $F$ is a common quotient on which these actions coincide. Multiplication by $4-2$ is invertible, so this quotient is zero. The two actions are independent simultaneously at precision $b$, including on classes in the usual finite Selmer group which have no Mordell–Weil lift. At inert study primes the extra field $B$ is not needed.

## Specifying the Frobenius and its evaluations

At an inert auxiliary take $g_0=cA\in\operatorname{Gal}(F/\mathbf Q)$ where the Cartan element $A\equiv1\bmod b$ has norm $1-b\bmod pb$. At a split auxiliary take $g_0=A$ with $A\equiv1\bmod b$ and norm $1+b\bmod pb$. Both choices exist: write $A=1+bz$ and prescribe the trace of $z\bmod p$, since the quadratic étale algebra has surjective trace. Thus at the inert prime the mod-$b$ Frobenius on $T$ is $c$ and the cyclotomic residue of $q$ is $-1+b\bmod pb$. At the split prime the action is the identity, with $q\equiv1+b\bmod pb$.

Take any lift of $g_0$ to $F_S$. Evaluation of all classes on this lift defines an initial homomorphism $S\to T/(g_0-1)T$: changing the cocycle representative adds a coboundary, killed in that quotient. Multiplying the lift on the left by an element of (1) adds its homomorphism followed by the quotient map. In the split case this target is $T$. In the inert case it is a free direct summand isomorphic to $T^{c=1}$ by the idempotent $(1+c)/2$. Accordingly any desired change $L-L_0$ has a homomorphic lift from $S$ to $T$, even for nonfree $S$. This fixes the exact requested evaluations.

Because of the disjointness over $F$, the choice of lift to $B$ can still be made independently over the same $g_0$. At ordinary study primes, extend the conjugating automorphism by swapping the two radical generators, or extend the $K$-linear one by fixing them. Over these lifts choose the two radical translations. On the order-$b$ roots of unity the actions are respectively $-1$ and $+1$. Squaring the inert lift gives exponents $(u-v,v-u)$ on the radicals, which yield (3) of the cited source at the prime of $K$ of residue degree two. The split lift gives the arbitrary exponents separately, with conjugate orientation giving $(-v,-u)$. The inert study Frobenius is rational and is trivial in the anticyclotomic auxiliary quotient, as in the same source.

## Keeping both lower prime-ideal labels

For inert $q$, prescribe the lower Artin class $g$ by a rational congruence modulo $N\mathfrak m$; the resulting cyclotomic extension is unramified outside the support of $\mathfrak m$ and is disjoint over $\mathbf Q$ from $F_SB$ by the discriminant bound. At split $q$ use the ray class field $K(\mathfrak m\bar{\mathfrak m})$. Since its modulus is conjugation-invariant it is Galois over $\mathbf Q$. Its intersection with $F_SB$ is abelian over $K$ and unramified over $K$ at all finite primes by disjoint ramification. The class number of $K$ is one, so the intersection is exactly $K$.

The one-sided condition gives $\gcd(\mathfrak m,\bar{\mathfrak m})=1$. Choose a residue $l$ modulo $\mathfrak m\bar{\mathfrak m}$ with $l\bmod\mathfrak m$ representing $g_1$ and $\bar l\bmod\mathfrak m$ representing $g_2$. This prescribes the Artin element at $\lambda$ in the combined ray. Projection of its conjugate at $\bar\lambda$ in the lower group gives precisely $g_2$, independent of $g_1$. The desired rational Frobenius fixes $K$ in the split case, so the prescription in this ray field is compatible with that in $F_SB$. Chebotarev and a choice of prime above the oriented $q$ realize all the prescribed data, outside any finite set. Finally $\psi(\lambda)$ and $\psi(\bar\lambda)$ are $1\bmod b$ in the coefficient ring because $g_0$ acts trivially on $E[b]$. The native coefficient of a removed Euler is $\bar\psi(\lambda)/N\lambda=1/\psi(\lambda)$, and likewise for its conjugate. The two exact lower Euler operators therefore have the asserted reductions. In the inert case the operator remains $1+q^{-1}[g]$.

This construction allows, at the very same marked Euler operators, any finite set of separately realized rows vanishing on the rational Mordell–Weil image, as well as rows probing that image. A comparison with an actual finite–singular derivative would have to retain its dependence on these rows before corestriction: the projected Euler is identical when the prescribed Selmer functional changes.