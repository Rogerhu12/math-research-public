# R1591 — Ordinary derivatives of the fixed Rankin product

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md)。以下保留全部证明正文。

# The cyclotomic second derivatives of the fixed Rankin product at the ordinary study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\ell=89$. Fix the three conductors in the [three-conductor theorem](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). Use its characters $\chi_1,\chi_2$ of exact order $\ell^b$, $b\ge2$, and write $\xi=\chi_1\chi_2$, $\eta^2=\xi$, $\pi=\mathrm{AI}_{K/\mathbf Q}(\psi\eta)$. Take the third cyclic group $G$ of order $\ell^j$, with $1\le j<b$. All these choices, including $\pi$, are fixed before the ordinary study prime varies. For each character $\theta$ below write $f_\theta=\mathrm{AI}_{K/\mathbf Q}(\psi\theta)$, so $f_1$ is the weight-two form of $E$. Use the unit-root cyclotomic $p$-adic $L$-function of each newform, with the central point written $s=1$. Its period can be fixed by modular symbols over its Hecke field. Multiplication by a nonzero period scalar does not change orders.

Suppose $p>5$ is of good reduction for all these forms, is split in $K$ and generates $(\mathbf Z/\ell^b)^\times$. There are infinitely many such $p$, with relative density $\varphi(\varphi(\ell^b))/\varphi(\ell^b)$ among primes split in $K$. Indeed $K$ and $\mathbf Q(\mu_{\ell^b})$ are disjoint and only finitely many bad primes are removed. For **every** such $p$ and **every** nontrivial $\chi\in\widehat G$ we prove
$$
 \operatorname{ord}_{s=1} L_p(f_{\xi\chi},s)
 =\operatorname{ord}_{s=1} L_p(f_{\chi^{-1}},s)=1.                 \tag{1}
$$
In particular the following primitive cyclotomic product for the original fixed $\pi$ has exact order two at each of these characters:
$$
 \mathcal D_{\chi,p}(s)=L_p(f_{\xi\chi},s)L_p(f_{\chi^{-1}},s),
 \qquad
 \mathcal D_{\chi,p}''(1)=
       2L_p'(f_{\xi\chi},1)L_p'(f_{\chi^{-1}},1)\ne0.                \tag{2}
$$
At the trivial character one has instead
$$
 \mathcal D_{1,p}''(1)=L_p(f_\xi,1)L_p''(E,1),\qquad
                   L_p(f_\xi,1)\ne0.                                 \tag{3}
$$
Thus every nontrivial Fourier component has a nonzero cyclotomic second derivative at the study prime itself. In the remaining component the factor still to be determined is exactly the ordinary cyclotomic second derivative of $E$.

## The rational abelian variety and its one-sided height

We prove the following criterion for the two factors in (1). Let $\theta$ be a nontrivial anticyclotomic character of order $d=\ell^a\mid\ell^b$ occurring in (1). Its field $D/K$ is cyclic of degree $d$ and $D/\mathbf Q$ is dihedral. Write $D^+$ for the fixed field of our chosen complex conjugation $c$ and $D_0$ for the index-$\ell$ subfield of $D/K$. The corresponding fixed field under $c$ in $D_0$ is $D_0^+$. In $\operatorname{Res}_{D^+/\mathbf Q}E$ let $B$ denote the connected trace kernel to $\operatorname{Res}_{D_0^+/\mathbf Q}E$. These are restriction-of-scalars varieties of the original $E$. In the isogeny category $B$ is the exact-order factor. It has dimension $\varphi(d)$.

In fact $B$ is isogenous **over $\mathbf Q$** to the modular variety of $f_\theta$. To see this, the rational permutation representation on the $d$ cosets of the reflection decomposes over the algebraic closure as the trivial line and one copy of $\mathrm{Ind}_{G_K}^{G_\mathbf Q}\omega$ for each unordered pair $\{\omega,\omega^{-1}\}$ of nontrivial characters of $\operatorname{Gal}(D/K)$. Remove the characters factoring through $D_0$. Tensoring each remaining summand with the Tate module of $E$, itself induced from $\psi$, gives the two inductions from $\psi\omega$ and $\psi\omega^{-1}$, using the same Tate realization throughout. One obtains every $\mathrm{Ind}(\psi\theta^u)$, $(u,d)=1$, exactly once. The Hecke field of $f_\theta$ is
$$
                   M=(K(\mu_d))^{\langle c\rangle}.                  \tag{4}
$$
Indeed $\psi$ takes values in $K$. An automorphism of $K(\mu_d)$ preserving the coefficients of the induced form either preserves its inducing character or interchanges it with its conjugate on ideals. On $K$ these alternatives are distinguished by the two different infinity types. They force respectively the identity or simultaneous conjugation on $K$ and $\mu_d$. Thus $[M:\mathbf Q]=\varphi(d)$, and the list of induced representations is the full Tate module of the modular variety. The isogeny theorem proves the claimed rational isogeny. This description also gives $\operatorname{End}^0_{\mathbf Q} B=M$ since the absolutely irreducible constituents are distinct and the Hecke action has the full commutant dimension.

The rank-one theorem used here applies to the **specified** characters. It gives $\operatorname{ord}_{s=1}L(f_\theta,s)=1$ for $\theta=\xi\chi$ by the three-conductor theorem, and for $\theta=\chi^{-1}$ by the [one-conductor theorem](../notes/2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). It applies also to all their conjugates. The Gross–Zagier and Kolyvagin–Logachev theorem for modular varieties of $\mathrm{GL}_2$ type therefore gives $M$-dimension one for $B(\mathbf Q)_{\mathbf Q}$. Equivalently the characteristic-zero Selmer upper bound at $89$ already proved in these cases and the non-torsion Heegner trace give these same dimensions. Fix a nontorsion rational point of $B$, regarded as a point $P\in E(D^+)\subset E(D)$; denominators from an isogeny can be cleared by a fixed integer.

We use both the cyclotomic and the one-sided CM height, with their ordinary unit-root splittings. The two-dimensional height over $D$ is formed using the two $\mathbf Z_p$-directions of $K$ by composition with the idele norm; the choice of finite $D$ does not require it to lie in a $p$-extension. In characteristic zero scaling a direction by a nonzero rational changes none of the following tests. The one-sided height attached to the extension unramified off the marked $\mathfrak p$ is nonzero on $P$. This is [Bertrand's theorem, as stated by Rubin in Agboola–Howard, Appendix, Theorem A.1](https://web.math.ucsb.edu/~agboola/papers/cm1-final.pdf#page=33), for an algebraic nontorsion point of a CM elliptic curve over a number field. The anticyclotomic height of $P$ is zero. Its defining idele character changes sign under $c$, the ordinary splittings are transported to each other by $c$, the polarized height is symmetric, and $cP=P$. For the vector-valued height, the cyclotomic and anticyclotomic directions span its space; the one-sided direction is a linear combination of them, as in Lemma A.2 of the same appendix. It follows that $h_{D,\mathrm{cyc}}(P,P)\ne0$.

Give the restriction of scalars the product polarization after base change and restrict it to $B$. Its cyclotomic height at our point of $B(\mathbf Q)$ is nonzero. In fact after base change to $D$ its coordinates are the $d$ conjugates of $P$. The height for the product polarization is the sum of their cyclotomic heights, which are all equal by invariance. Base change back to $\mathbf Q$ introduces just the nonzero degree factor according to the normalization of heights. The unit-root splitting commutes with the product and isogenies. This argument compares actual polarized heights on the rational factor.

The hypothesis on $p$ now matters. The local Hecke algebra $M\otimes\mathbf Q_p$ is a **field**: at a split $p$ of $K$, (4) identifies its Frobenius with $p\bmod d$ in $(\mathbf Z/d)^\times$. Denote the resulting unramified field by $M_p$. The Rosati involution on the totally real field $M$ is the identity. The scalar cyclotomic pairing on $B$ is the field trace of its $M_p$-valued pairing. Explicitly one uniquely recovers an $M_p$-valued pairing $H$ by requiring
$$
             \operatorname{Tr}_{M_p/\mathbf Q_p}(aH(x,y))
                           =h_{\rm cyc}(a x,y)\qquad(a\in M_p).
$$
The adjunction for the Rosati involution gives $M_p$-bilinearity. The nonzero scalar height just proved implies $H(P,P)\ne0$. Since $B(\mathbf Q)\otimes\mathbf Q_p$ is one-dimensional over the field $M_p$, the pairing is nonzero on every pair of nonzero vectors on this line, also after each embedding of $M_p$. An isogeny transports this assertion to the modular variety and its dual. Changing the polarization corresponds to a nonzero element of $M$ and preserves nonvanishing. Without the condition making $M_p$ a field, a nonzero scalar trace would give only a nonzero component among the factors of $M\otimes\mathbf Q_p$.

## Passing from a Heegner trace to the ordinary cyclotomic derivative

For $f=f_\theta$ choose an auxiliary imaginary quadratic field $S$ satisfying the Heegner hypothesis, split at $p$, with $L(f\otimes\epsilon_S,1)\ne0$. This choice can be made separately for each $f,p$. The [Friedberg–Hoffstein nonvanishing theorem with prescribed local characters](https://annals.math.princeton.edu/1995/142-2/p04) applies with the negative real discriminant and with trivial local quadratic characters at $p$ and all primes of the level. The required positive sign of the companion is realized by any negative fundamental discriminant prime to the level with all level primes split: twisting the negative sign of $f$ multiplies it by $\epsilon_S(-N_f)=-1$. This is also the auxiliary-field construction used at [Burungale–Kobayashi–Ota, proof of Theorem A.6](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34). Here the subsequent Gross–Zagier formula used at $p$ is the ordinary one.

For a test pair giving a nontorsion Heegner point and its polar dual, the trivial ring-character Heegner traces over $S$ belong, up to torsion, to the rational lines. Indeed the minus quadratic companion has analytic rank zero and hence no nontorsion point in its modular factor. The classical Gross–Zagier formula for $L'(f,1)L(f\otimes\epsilon_S,1)$ supplies the nonzero traces. The preceding paragraph on $H$ proves that the ordinary $p$-adic height of these traces in the embedding belonging to $f$ is nonzero. The [ordinary $p$-adic Gross–Zagier formula, Disegni, Theorem B and Remark 1.3.2](https://arxiv.org/pdf/1510.02114#page=9), implies that the cyclotomic derivative of the base-change $p$-adic $L$-function over $S$ is nonzero. The hypotheses are good ordinary reduction, split $p$ in $S$, sign minus and a nonexceptional local character. For the latter, the ordinary root has complex absolute value $\sqrt p$ and hence is not $1$. All local trace and test factors involved here are taken at the original levels of $f$.

On the cyclotomic line this base-change function is, up to nonzero period normalization, the product of the primitive ordinary functions for $f$ and $f\otimes\epsilon_S$. This follows from their interpolation at ramified cyclotomic characters: the two Gauss sums and both unit-root denominators occur on both sides since $p$ is split in $S$. A change of additive character translates a measure by a group element, which is a unit at $s=1$. Removing fixed imprimitive Euler factors also preserves the order here: the local factors of these weight-two motives at the central point have no pole (the unramified roots have complex absolute value $\sqrt v$, and a special root in the arithmetic normalization has absolute value $1$). The comparison on finite characters determines the bounded cyclotomic measures. At the central point the ordinary companion value is nonzero by interpolation, with Euler factor $(1-\alpha^{-1})^2$ since $\epsilon_S(p)=1$. The first factor vanishes by $L(f,1)=0$. Thus $L_p'(f,1)\ne0$, proving (1).

## The actual product and the rational rank test

All primitive complex Euler factors for $\pi_K\otimes\eta\chi$ split as those of $f_{\xi\chi}$ and $f_{\chi^{-1}}$, also after a Dirichlet character is pulled back by the norm. For the ordinary cyclotomic realization use the product measures in (2). Both ordinary roots are the ones prescribed by this factorization: if $\mathfrak u$ is the prime over $p$ giving the unit value of $\psi$, the root of $\pi$ is $\alpha_\pi=\psi(\mathfrak u)\eta(\mathfrak u)$. Its two local twists by $\eta\chi$ have roots
$$
      \alpha_\pi(\eta\chi)(\mathfrak u)
             =\psi(\mathfrak u)(\xi\chi)(\mathfrak u),\qquad
      \alpha_\pi(\eta\chi)(\bar{\mathfrak u})
             =\psi(\mathfrak u)\chi^{-1}(\mathfrak u).
$$
In particular their product is $\alpha_\pi^2$ for each ramified cyclotomic interpolation, and both copies of the Gauss factor are retained. Thus (2) gives the second derivative for the two actual primitive constituents of the fixed representation along a common cyclotomic variable. The previous theorem gives $L(f_\xi,1)\ne0$, so $L_p(f_\xi,1)\ne0$ by interpolation. For $E$ the central value vanishes; the positive sign in its ordinary cyclotomic functional equation makes the linear term zero as well. The conductor and period factors in that equation are units at the central point. This proves (3).

Here is a scalar-rank consequence that keeps track of the coefficient field. Set $M_b'=K(\mu_{\ell^b})_{\mathfrak P}$ for a place above $p$. With the algebraic modular-symbol normalization all derivatives are in $M_b'$ (using the same $p$-adic cyclotomic coordinate for all entries). Form
$$
        B_p=\sum_{\chi\in\widehat G}\mathcal D_{\chi,p}''(1)e_\chi
                   \in M_b'[G],\qquad
        e_\chi=|G|^{-1}\sum_{g\in G}\chi(g)^{-1}g .
$$
The product $\prod_{\sigma\in\operatorname{Gal}(M_b'/\mathbf Q_p)}\sigma(B_p)$ is an actual element of $\mathbf Q_p[G]$. At every nontrivial character its evaluation is a product of conjugates of nontrivial-character readings, all nonzero by (2). Its action on the rational augmentation ideal therefore has rank $|G|-1$. On the full group its rank is $|G|-1$ if $L_p''(E,1)=0$, and $|G|$ otherwise, by (3). We take a product of coefficient conjugates before asserting a rational group-ring result; an individual Hecke value need not lie in $\mathbf Q_p$. The norm preserves vanishing without fixing the absolute period of a nonzero reading. Since $|G|$ is prime to $p$, the rational augmentation summand splits off the trivial idempotent. Its full rank does not determine the final scalar $L_p''(E,1)$ or the finiteness of the original usual $p$-primary group for infinitely many $p$.
