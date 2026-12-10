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


## 补证：Two bounded signed factors at every inert study prime

完整补证原稿见 [来源笔记](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md)。以下保留全部证明正文。

# Two bounded cyclotomic factors and the Heegner logarithm product at every inert study prime

Use the original $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and the fixed $\pi,\xi,\eta,G$ of [the ordinary cyclotomic comparison](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md). Thus $\xi$ has order $89^b$, $\eta^2=\xi$, $\pi=\mathrm{AI}(\psi\eta)$ and $G$ has order $89^j$ with $1\le j<b$. For $\chi\in\widehat G$ the two weight-two constituents of the primitive product are
$$
                   f=f_{\xi\chi},\qquad g=f_{\chi^{-1}},
       \qquad f_\theta=\mathrm{AI}_{K/\mathbf Q}(\psi\theta).
$$
Take any good inert study prime $p>5$ outside the fixed conductors and $89$. Both forms have $a_p=0$, trivial nebentypus and roots $\alpha,-\alpha$ with $\alpha^2=-p$. Their Hecke fields are unramified at $p$, including when $p$ splits into several primes in the Hecke field. Fix one coefficient embedding, a modular-symbol normalization and a topological generator $\gamma$ of the cyclotomic $\mathbf Z_p$-extension, identified with its cyclotomic value in $1+p\mathbf Z_p$. Set $1+T=\gamma^{s-1}$. A prime on a function of $s$ denotes the $s$ derivative, and $[T^n]$ uses the indicated group coordinate.

Use Pollack's weight-two bounded functions $L_h^+(T),L_h^-(T)$ attached to any one of these forms $h$, always on the trivial Teichmüller component. Define the **same bounded combination for both constituents**
$$
            J_h(T)=2L_h^+(T)+(1-p)L_h^-(T),\qquad U_h(T)=J_h(T)/T .
                                                                    \tag{1}
$$
Then $U_h$ is bounded, including for the rank-zero reference. For every $\chi\ne1$ both $U_f(0)$ and $U_g(0)$ are nonzero. Their product has an exact Heegner logarithm formula
$$
 U_f(0)U_g(0)=
 \frac{(p+1)^4}{(\log_p\gamma)^2}
 \prod_{h\in\{f,g\}}
 \frac{c_{P_h}\,\lambda_h(P_h)^2}{[\omega_h,\varphi\omega_h]}
 \ne 0.                                                            \tag{2}
$$
Here $\lambda_h$ is the actual logarithm belonging to the $h$-differential, $\varphi$ is the crystalline Frobenius in the normalization of the formula below, and $P_h,c_{P_h}$ use the corresponding Gross–Zagier normalization. The right side is in the unramified coefficient field, without adjoining $\sqrt{-p}$. The expression has one factor for each occurrence of a constituent.

For $\chi=1$ write $V_\xi=L(f_\xi,1)/\Omega_{f_\xi}^+$ in the same central interpolation normalization. Then
$$
             U_{f_\xi}(0)=\frac{(p-1)^2}{p+1}V_\xi\ne0,
                    \qquad U_E(0)=0.                               \tag{3}
$$
Thus the group-ring element with Fourier values $U_f(0)U_g(0)$ has kernel precisely the trivial line and has rank $|G|-1$. More generally the **whole** trivial-character series $U_{f_\xi}(T)U_E(T)$ is a unit times $U_E(T)$ in the local analytic ring at $T=0$. This precise unit is supplied by the rank-zero original factor; the formulas do not assert an integral unit at primes dividing $V_\xi$.

## The two refinements and the universal zero

Write $L_{h,a}=L_{p,a}(h,s)$ for the cyclotomic function of the individual refinement $a\in\{\alpha,-\alpha\}$. In the normalization of [Pollack, Lemma 4.1, Corollary 4.3 and Theorem 5.1](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf),
$$
      L_{h,a}=l_+L_h^+ + a l_- L_h^-,
    \quad l_\pm(0)=1/p,\quad
      l_+(T)l_-(T)=\frac{\log_p(1+T)}{p^2 T}.                       \tag{4}
$$
The plus product uses the even positive indices of the normalized cyclotomic polynomials $\Phi_{p^n}(1+T)/p$ and the minus product uses the odd indices. Each starts with an extra $1/p$. The bounded functions have coefficients in the completed Hecke field after clearing the period normalization. The nontrivial automorphism of the ramified quadratic coefficient extension sends $L_{h,\alpha}$ to $L_{h,-\alpha}$, while fixing both bounded functions.

Put $u_a=(1-a^{-1})^{-2}$ and form
$$
  D_h(s)=\frac{u_\alpha L_{h,\alpha}-u_{-\alpha}L_{h,-\alpha}}{-2\alpha}
    =\frac{p}{(p+1)^2}
           \big(2l_+L_h^+ +(1-p)l_-L_h^-\big).                     \tag{5}
$$
The second equality follows from $\alpha^2=-p$. At the central character $u_aL_{h,a}(1)=V_h=L(h,1)/\Omega_h^+$ for both choices of $a$. These equalities imply
$$
          D_h(1)=0,\qquad L_h^+(0)=(p-1)V_h,\qquad L_h^-(0)=2V_h .
                                                                    \tag{6}
$$
In particular $J_h(0)=0$, proving boundedness of the quotient in (1). At every central zero of $h$, the two signed constant terms in (6) vanish separately, and
$$
                 [T]J_h=\frac{(p+1)^2}{\log_p\gamma}D_h'(1).
                                                                    \tag{7}
$$

For a positive sign form $h$ on the even component the functional equation of each finite-slope cyclotomic function is $L_{h,a}(1+s)=v(s)L_{h,a}(1-s)$, where $v(0)=1$ and the conductor character factor $v$ is the same for the two refinements. This is the usual modular-symbol functional equation (see Pollack, loc. cit., §5.3 for its use); it also follows by comparing both sides at characters of positive conductor using the complex functional equation and Gauss sums, then using uniqueness in growth $1/2<1$. Hence $D_h'(1)=0$ by $D_h(1)=0$. Taking the derivative in (5) must include the two half-logarithms if $V_h\ne0$. In the $T$ coordinate their logarithmic derivatives at zero are
$$
 \frac{l_+'(0)}{l_+(0)}=
 \frac{p-1}{2}\sum_{k\ge1}p^{2k-1}=-\frac{p}{2(p+1)},
 \qquad
 \frac{l_-'(0)}{l_-(0)}=
 \frac{p-1}{2}\sum_{k\ge1}p^{2k-2}=-\frac{1}{2(p+1)} .
$$
Indeed the first derivative of each normalized cyclotomic polynomial is $(p-1)p^{n-1}/2$, and the products converge on closed subdiscs. Substituting (6) into $[T]D_h=0$ now gives $[T]J_h=(p-1)^2V_h/(p+1)$, including zero when $V_h=0$. The positive signs of $f_\xi$ and $E$, their respective central nonvanishing and vanishing, give (3).

## The nontrivial angular characters

For $\chi\ne1$ the [fixed three-conductor theorem, (1) and (8)](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md) gives exact analytic rank one for both $f,g$. For each $h$ the [nonordinary $p$-adic Gross–Zagier formula of Burungale–Kobayashi–Ota, Appendix A, Theorem A.6 and Corollaries A.3–A.4](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/7F847A218FE1F6DBB390CC0279089C34) states in these normalizations
$$
       D'_h(1)=c_{P_h}\,\frac{\lambda_h(P_h)^2}
                                     {[\omega_h,\varphi\omega_h]}.
                                                                    \tag{8}
$$
Here $c_{P_h}\ne0$, and $P_h$ is a nontorsion Heegner point in the modular abelian variety's rational $h$-component. The de Rham denominator is nonzero by the supersingular calculation in their Corollary A.4. The logarithm component is nonzero for every embedding. One may also see this directly for a rational Heegner generator: in the rational modular variety $A_h$ its Galois-invariant cyclic subgroup has Zariski closure with connected component defined over $\mathbf Q$. By $\mathbf Q$-simplicity that closure is $A_h$. The algebraic-point analytic subgroup theorem over $\mathbf C_p$ excludes any nonzero algebraic differential annihilating the logarithm of this point; the subgroup it supplies would contain a positive multiple and hence the Zariski closure. An algebraic $h$-eigenprojection on the rank-one Hecke line multiplies the corresponding logarithm by a nonzero coefficient. This also follows by identifying the factor with the exact-order orbit in the restriction of scalars as in the ordinary comparison. Equations (7) and (8) give (2).

For clarity, every individual half-slope derivative $L_{p,\alpha}'(h,1)$ and $L_{p,-\alpha}'(h,1)$ is nonzero here. If either were zero, the ramified coefficient conjugation would give zero for the other, contradicting (8). Consequently all four products $L_{f,a}L_{g,b}$ with $a,b=\pm\alpha$ have exact order two. The four Euler-normalized second derivatives satisfy
$$
 \frac{1}{2(-2\alpha)^2}
   \sum_{\epsilon,\epsilon'=\pm1}\epsilon\epsilon'\,
    u_{\epsilon\alpha}u_{\epsilon'\alpha}
      (L_{f,\epsilon\alpha}L_{g,\epsilon'\alpha})''(1)
       =D'_f(1)D'_g(1).
                                                                    \tag{9}
$$
The cyclic convolution on $G$ defined by the Fourier coefficients (2)–(3) is therefore invertible on the augmentation ideal and zero on the trivial line. Its product over coefficient conjugates descends to $\mathbf Q_p[G]$ with the same kernel, as all conjugates permute nontrivial characters. Equations (1)–(3) describe the actual series before this coefficient descent as well.

There is a distinction about finite-character interpolation at this prime. The unnormalized same-root products $L_{f,\alpha}L_{g,\alpha}$ and $L_{f,-\alpha}L_{g,-\alpha}$ agree at **every nontrivial finite cyclotomic character**, since their two unit-normalization denominators there are $\alpha^{2n}=(-\alpha)^{2n}$ for conductor $p^n$. In the open disc their precise difference, by (4), is
$$
  2\alpha\,\frac{\log_p(1+T)}{p^2T}
     \big(L_f^+L_g^-+L_f^-L_g^+\big).                               \tag{10}
$$
The product growth is critical for weight two. Thus the four Hessians in (9) use the canonically specified individual finite-slope modular-symbol functions. Identifying two order-one distributions from agreement of their finite nontrivial values would discard the term (10). The signed functions and logarithms in this proof are cyclotomic. To infer nonvanishing of the original supersingular anticyclotomic Rubin coefficient, or finiteness of the original usual $p$-primary group for infinitely many primes, requires a further comparison in the trivial character.


## 补证：All ordinary height directions of the original plane and Heegner packets

完整补证原稿见 [来源笔记](../notes/2026-12-10-independent-ordinary-heights-on-the-original-mordell-weil-plane-and-on-each-rank-one-heegner-packet.md)。以下保留全部证明正文。

# Independent ordinary heights on the original Mordell–Weil plane and on each rank-one Heegner packet

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $\omega=(-1+\delta)/2$. Fix a good ordinary prime $p>5$ and a marking $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. All ordinary heights below use the unit-root splitting and the cyclotomic logarithm normalized by $\log_p p=0$. We use the scalar height in logarithmic units, so a change between degree-normalized and unnormalized heights is rational. Put
$$
  \mathcal L=\overline{\mathbf Q}+
          \operatorname{span}_{\overline{\mathbf Q}}
          \{\log_p u:u\in\overline{\mathbf Q}^{\,\times}\}
                      \subset\mathbf C_p .
$$
Only finite linear combinations occur. We show the following two statements.

* If $P,Q\in E(\mathbf Q)$ are independent modulo torsion, then $h_p(P),b_p(P,Q),h_p(Q)$ are linearly independent over $\overline{\mathbf Q}$ in $\mathbf C_p/\mathcal L$, where $b_p$ is the symmetric polarization of the cyclotomic height.
* Every nontrivial branch in the [fixed three-conductor Rankin product](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md) has exact cyclotomic $p$-adic order two for **every good ordinary study prime** $p\nmid89q_1q_2q_3$. This extends the [single-place argument](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md), which assumed $p$ generated the group of units modulo $89^b$. The new statement comes from independence of all embedded cyclotomic heights of the true Heegner line when the Hecke field has several places over $p$.

## An independence assertion for several geometric theta functions

We first give the common argument. Let $B$ be an abelian subvariety of a power of $E$ over $\overline{\mathbf Q}$, stable under simultaneous coordinatewise multiplication by $\omega$. Let $x\in B(\overline{\mathbf Q})$ generate a Zariski-dense cyclic subgroup. For $1\le i\le t$ take finite lists of nonzero homomorphisms $v_{ik}:B\longrightarrow E$ commuting with $\omega$ and define
$$
  D_0=[(0,15)]+[(0,-15)],\quad D_i=\sum_k v_{ik}^*D_0,\quad
  \Theta_i(z)=\prod_k \theta_0(dv_{ik}(z)),\qquad
                   \theta_0(s)=x_E(s)\sigma(s)^2 .
$$
Here $s$ is the additive coordinate for $dx_E/(2y_E)$, and $\sigma$ is the normalized sigma germ. It is the ordinary sigma in this coordinate: the quadratic correction is zero for the cubic CM action, as in [the original mixed-height theorem](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). The germ $\theta_0$ has value one at zero, and is invariant under $s\mapsto-s,\omega s$. Choose a common positive multiple of $x$ small enough for every evaluation below, call this point $x_0$, and set $z=\log_Bx_0$. Zariski density implies that each $v_{ik}(x_0)$ is nontorsion. Thus the rational functions used below can be evaluated away from their zeros and poles after making the multiple small enough. Define
$$
  e_i=-\phi_{D_i}(x_0)\in B^\vee(\overline{\mathbf Q}),
   \qquad h_i=\log_p\Theta_i(z).
$$
If the $2t$ classes
$$
                 e_1,\ldots,e_t,\ [\omega]^*e_1,\ldots,[\omega]^*e_t
                                                                     \tag{1}
$$
are independent in $B^\vee(\overline{\mathbf Q})\otimes_\mathbf Z\mathbf Q$, then the $h_i$ are $\overline{\mathbf Q}$-linearly independent modulo $\mathcal L$.

Here are details for several classes and one arbitrary linear relation. Form the extension $G\longrightarrow B$ by $\mathbf G_m^t$, the fiber product over $B$ of the extensions of classes $e_i$. Use for coordinate $i$ the rational section of the dual of $T_{x_0}^*\mathcal O(D_i)\otimes\mathcal O(-D_i)$, with its rigidification at the origin. The normalized cube expression gives the rational multiplication factor
$$
 \mathcal C_i(a,v,w)=
 \frac{\Theta_i(a+v+w)\Theta_i(a)\Theta_i(v)\Theta_i(w)}
      {\Theta_i(a+v)\Theta_i(a+w)\Theta_i(v+w)} .
$$
It is a product of the corresponding normalized cube functions pulled back from $E$; rationality over $\overline{\mathbf Q}$ follows from the theorem of the cube with the specified divisors and rigidifications, as in the mixed-height proof. On the common formal neighborhood an analytic group splitting has coordinates $\Theta_i(z+v)/(\Theta_i(z)\Theta_i(v))$ over $\exp_B(v)$. Let $v_0$ be the logarithm of its value at $v=z$. The value of its logarithm at $v=\omega z$ is $\omega v_0$ by linearity; the differential of $[\omega]$ on $B$ is scalar multiplication by the marked $\omega$.

The quantities $r_i=\Theta_i(2z)/\Theta_i(z)^4$ are algebraic. For an elliptic factor this is the rational value $x_E([2]S)(2y_E(S))^2/x_E(S)^4$ at $S=v_{ik}(x_0)$. Also $1+\omega=-\omega^2$ and both symmetries of $\Theta_i$ give the analytic splitting value $\Theta_i(z)^{-1}$ at $\omega z$. In the same algebraic sections take the two algebraic points
$$
               a=(x_0,(r_i)_i),\qquad b=([\omega]x_0,(1)_i).
$$
They are in the logarithm domain, since they differ from their analytic lifts by principal units in the kernels after the chosen shrinking. With $e_{T,i}$ the standard algebraic torus tangents, their logarithms satisfy
$$
              \log_G b-\omega\log_G a
                          =\delta\sum_i h_i e_{T,i}.                 \tag{2}
$$
Indeed the respective logarithms are $v_0-2\sum_i h_i e_{T,i}$ and $\omega v_0+\sum_i h_i e_{T,i}$.

Assume $\sum_i c_i h_i=b_0+\sum_j b_j\log_p u_j$ is a relation with algebraic coefficients and some $c_i\ne0$. Divide each algebraic $u_j$ by an algebraic rational power of $p$ to make it a $p$-adic unit without changing its logarithm. In $G^2\times\mathbf G_m^r\times\mathbf G_a$ take the point $(a,b,(u_j),1)$. Fix an algebraic linear form $\ell$ on $\operatorname{Lie}G$ whose restriction to the torus has coefficients $c_i$, and let $\pi_B$ denote projection to $\operatorname{Lie}B$. By (2) the logarithm of this point belongs to the algebraic linear space given by
$$
 \pi_B(v_2-\omega v_1)=0,\qquad
        \ell(v_2-\omega v_1)=\delta(b_0t_0+\sum_j b_jt_j).
$$
It is nonzero by its projection $z$. Apply the [algebraic-point $p$-adic analytic subgroup theorem, Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768). The identity component $H$ of the provided subgroup contains a positive multiple of the algebraic point and has its Lie algebra in this linear space. The image in $B^2$ lies in the graph of $[\omega]$ by the first equation and connectedness. It is all that graph because $x_0$ generates a dense cyclic subgroup.

Pull the ambient group back to the graph. Its torus is $\mathbf G_m^{2t+r}$, and its additive factor is split. The classes of the first $2t$ torus coordinates are precisely (1). Let $S$ be the torus in the connected affine kernel of $H\to B$. For every integer character of the full torus killing $S$, extension by zero across the additive group makes its pushout class torsion: the character kills the entire connected affine kernel, and the image of $H$ in the pushout gives a splitting after pulling back along the isogeny $H/H_{\rm aff}\to B$. Pullback on $\operatorname{Pic}^0$ by an isogeny has finite kernel. By (1) every such character has zero first $2t$ entries. The character lattice then forces $S$ to contain the complete first $2t$ coordinate tori. For an $i$ with $c_i\ne0$, the tangent with $v_2=e_{T,i}$ alone violates the displayed Lie relation. This proves the asserted independence.

## The three original height entries

Take $B=E^2$, with $x=(P,Q)$. Independence over $\mathbf Z$ of the two rational points implies independence over $K$: apply complex conjugation to any cleared relation and use that the real and imaginary parts on rational points are rational relations after scaling by elements of $K^\times$. This gives Zariski density of $x$. Use the three single maps $v_1(X,Y)=X$, $v_2(X,Y)=Y$, $v_3(X,Y)=X+Y$. Under the product principal polarization, their divisor homomorphisms are twice the matrices
$$
   \begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
   \begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
   \begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$
These matrices are independent over $K$. On the dual, $[\omega]^*$ is coordinatewise $\bar\omega$. Thus a rational relation in (1) would give a $K$-matrix of this span killing a multiple of $x$, hence the zero matrix by density. This verifies (1).

For a rational point $S$ taken into the small formal neighborhood, the ordinary cyclotomic height equals a nonzero rational multiple of $\log_p\sigma(\log_ES)$ plus logarithms of algebraic numbers in the same logarithmic normalization. This is the Mazur–Stein–Tate formula, also given in its number-field form in [Balakrishnan–Çiperiani–Stein, §4.1, (4.1)](https://web.ma.utexas.edu/users/mirela/HeightsRegulators.pdf#page=16). Multiply all points by the same integer to satisfy the local component conditions, and divide all heights by its square. Multiplication by $2$ converts the sigma term to $\log_p\theta_0$ up to $\log_p x_E(S)$. The coefficient is common to the three terms. We obtain independence of $h_p(P),h_p(Q),h_p(P+Q)$ modulo $\mathcal L$, and polarization gives the first assertion. In particular no substitution of a nonzero algebraic slope can express one of these three entries in terms of the other two and algebraic logarithms. The condition $\det(h_p(P_i,P_j))=0$ would be a quadratic relation, which this conclusion does not exclude.

## Height components in the original Heegner packets

For each actual rank-one constituent $f_\theta$ of a nontrivial third character, retain the notation of the ordinary comparison. Its cyclic field $D/K$ is dihedral over $\mathbf Q$, $D^+$ denotes the fixed field of one reflection, $d=\operatorname{ord}\theta$, and $B$ is the rational exact-order factor of $\operatorname{Res}_{D^+/\mathbf Q}E$. The Hecke field is $M=(K(\mu_d))^+$, $B$ is $\mathbf Q$-simple and $B(\mathbf Q)_\mathbf Q$ is a line over $M$. Choose an actual rational nontorsion Heegner generator $P$ after a rational isogeny and clearing denominators. Its positive multiples are Zariski dense in $B$: the identity component of the closure of the rational cyclic subgroup is defined over $\mathbf Q$ and is nonzero. Over $\overline{\mathbf Q}$ the variety $B$ embeds in the product of $d$ copies of $E$, with coordinate maps $v_\tau$ indexed by embeddings $\tau:D^+\hookrightarrow\overline{\mathbf Q}$. Simultaneous multiplication by $\omega$ preserves $B$ since it preserves the trace kernel. It commutes with the Hecke action, being central in the endomorphism algebra of the ambient power over $\overline{\mathbf Q}$ and on its isotypic subfactors.

Choose $u_1,\ldots,u_t\in M$, $t=[M:\mathbf Q]$, whose squares form a rational basis of $M$. Squares span $M$ since $4u=(u+1)^2-(u-1)^2$. A common integer clears endomorphism denominators. In the general assertion use the list $(v_\tau u_i)_\tau$ for each $i$; all coordinate maps are nonzero on the exact-order factor, and each $u_i$ is an isogeny. If $\lambda_B$ is the restriction of the product principal polarization, then
$$
                    \phi_{D_i}=2\lambda_B u_i^2 .
$$
This uses the trivial Rosati involution on the totally real rational endomorphism field $M$. Under $\lambda_B$ the dual action of $\omega$ is multiplication by $\bar\omega$. The two commuting fields $K,M$ embed as their compositum in $\operatorname{End}^0_{\overline{\mathbf Q}}B$: their tensor product is a field since $M$ is totally real and $K$ imaginary quadratic, and the multiplication map is unital. Hence the $u_i^2$ are independent over $K$. Any relation in (1) would force $\lambda_B$ times a nonzero isogeny in this field to send $x_0$ to torsion. This proves (1).

The height transfer here includes all embeddings of the point field. Indeed, apply the same number-field formula (4.1) to the point $u_iP$ on the original $E$ over $D^+$, or over its Galois closure and divide out the common repetition. The term at $p$ is the logarithm of the product of all the $\sigma_p(\tau u_iP)$, with every $\tau$ occurring once. Grouping the embeddings above a place gives precisely the corresponding local norm. The terms away from $p$ are rational multiples of logarithms of residue cardinalities, and multiplying by the $x_E(\tau u_iP)$ in passing to $\theta_0$ contributes only algebraic logarithms. One common multiple meets the nonsingular reduction conditions at all bad places and the smallness conditions above $p$. Local changes of Weierstrass coordinates or differentials for minimal models have algebraic scaling and away-from-$p$ corrections of the same allowed kind. At the good ordinary places use the original rational differential. Equivalently on the restriction of scalars the product polarization gives the sum of the conjugate cyclotomic heights. Consequently the $t$ rational scalar heights $h_{\rm cyc}(u_iP)$ are independent modulo $\mathcal L$; there is no complete-splitting requirement on $p$ in the point field.

Write $H_\sigma$ for the embedded components of the $M\otimes\mathbf Q_p$-valued height of $(P,P)$, as $\sigma:M\hookrightarrow\overline{\mathbf Q}_p$ ranges over all embeddings, including all places over $p$. The trace construction for this pairing, using Rosati adjunction, gives
$$
                h_{\rm cyc}(u_iP)=\sum_\sigma \sigma(u_i^2)H_\sigma.
$$
The matrix of embeddings of a rational basis is nonsingular, with entries algebraic in the fixed marking. Its inverse proves that the $H_\sigma$ themselves are independent modulo $\mathcal L$, hence every individual component is nonzero. The ordinary Gross–Zagier argument in the [cyclotomic comparison](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md) now applies in each completion separately: an auxiliary quadratic field split at $p$ has nonvanishing rank-zero twist, and its two true Heegner traces span the rational rank-one lines; the local unit-root factors are nonexceptional. It follows that $L_p'(f_{\xi\chi},1)$ and $L_p'(f_{\chi^{-1}},1)$ are both nonzero for each nontrivial $\chi$, with the primitive cyclotomic product and the exact trivial branch as in that comparison. This establishes the second assertion at every indicated ordinary prime. The trivial Fourier coefficient still contains $L_p''(E,1)$. No nonzero height determinant on the original Mordell–Weil plane, or infinitude of study primes with finite usual primary group, is inferred from linear independence of its height entries.


## 补证：Integral inversion for both signs and fixed Heegner reductions

完整补证原稿见 [来源笔记](../notes/2026-12-10-integral-recovery-of-both-cyclotomic-signs-and-the-formal-reductions-of-the-fixed-heegner-points.md)。以下保留全部证明正文。

# Integral recovery of both cyclotomic signs and the formal reductions of the fixed Heegner points

Take $E:y^2=x^3+225$ and the [fixed Rankin product](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). Write $G$ for its fixed group of order $89^j$ and $h=f_{\xi\chi}, f_{\chi^{-1}}$ for its actual weight-two constituents as $\chi$ varies in $\widehat G$. Throughout $p>5$ is inert in $\mathbf Q(\sqrt{-3})$, prime to all fixed levels and to $89$. Write $L$ for the unramified $p$-adic coefficient field in which the indicated Hecke and angular embeddings live, $\Lambda=\mathcal O_L[[T]]$, $1+T=\gamma^{s-1}$ for a topological generator $\gamma\in1+p\mathbf Z_p$. Enlarge $L$ by an unramified extension as necessary. We work on the trivial cyclotomic Teichmüller branch. Use the actual signed functions of each constituent with one common modular-symbol normalization. The [inert comparison](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md), (1)–(8), gives
$$
 L_{h,\alpha}=l_+L_h^+ +\alpha l_-L_h^-,\qquad
 \alpha^2=-p,\quad l_\pm(0)=p^{-1},\qquad
 U_h=\frac{2L_h^++(1-p)L_h^-}{T}.
$$
In particular $U_h$ is bounded. We give integral operators recovering both signed functions from this one series. We then compute the loss at every nontrivial angular character in terms of the first formal neighborhoods of fixed rational Heegner points.

## Inverting the reflected pair over the Iwasawa algebra

Let $\iota T=(1+T)^{-1}-1$. Use the central modular-symbol functional equation in the form $L_{h,\alpha}(\iota T)=v_h(T)L_{h,\alpha}(T)$, for each of $\alpha,-\alpha$. Here $v_h(0)=\epsilon_h$ is the complex sign. The conductor factor is a power of $1+T$ with exponent in $\mathbf Z_p$, times the fixed sign, so $v_h\in\Lambda^\times$ and $v_h(\iota T)v_h(T)=1$. This is the individual cyclotomic functional equation recalled in the inert comparison, with the orientation fixing $v_h$ by this identity. It follows either from the Fricke action on the modular symbol or from the primitive-character functional equation and uniqueness at distribution order $1/2<1$.

In [Pollack's normalization, §§4–5](https://rpollack9974.github.io/web/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf), the even and odd positive factors in the two products $l_\pm$ satisfy
$$
 \frac{l_\pm(\iota T)}{l_\pm(T)}=(1+T)^{s_\pm},\qquad
 s_+=\frac p{p+1},\qquad s_-=\frac1{p+1}.
$$
Indeed $\Phi_{p^n}(X^{-1})=X^{-\varphi(p^n)}\Phi_{p^n}(X)$ and the sums of $-\varphi(p^n)$ over the positive even and odd indices, respectively, converge to these exponents in $\mathbf Z_p$. Comparing the two refinements now gives $L_h^\pm(\iota T)=v_h(T) r_\pm(T)L_h^\pm(T)$, with $r_\pm=(1+T)^{-s_\pm}$. Put
$$
 d(T)=\frac{r_-(T)-r_+(T)}T,\qquad
 B_h(T)=v_h(T)^{-1}\frac{\iota T}T\,U_h(\iota T).
$$
The constant $d(0)=(p-1)/(p+1)$ is a unit. The original combination and its reflection form a two by two system. Cancelling their common factor $T$ gives
$$
 L_h^+=\frac{r_-U_h-B_h}{2d(T)},\qquad
 L_h^-=\frac{B_h-r_+U_h}{(1-p)d(T)}.                               \tag{1}
$$
All operators on the right preserve $\Lambda$. In particular they preserve the same scalar multiple of $\Lambda$ if the chosen periods require denominators. The coefficient of degree $n$ in each signed function uses only the coefficients of degrees at most $n$ of $U_h$. In reverse, computing $U_h$ through degree $n$ from both signed functions uses their coefficients through degree $n+1$. On integral representatives the equality of ideals is
$$
        (L_h^+,L_h^-)=(T U_h,\ r_- U_h-B_h).                         \tag{2}
$$
The difference of the two numerators in (1), with their indicated signs, adds to $Td(T)U_h$. This proves (2), including its integrality.

Write $m_h=\operatorname{ord}_T U_h$, and $r_h=\operatorname{ord}_T L_{h,\alpha}$. For these forms the zeros have finite order, by nonvanishing of sufficiently highly ramified complex cyclotomic twists and the finite-character interpolation formula (also see Pollack, §§3–5, above). Alternatively the following order calculation applies to any nonzero individual function in the indicated class. The two conjugate nonzero refinements have the same order. This order equals $\min(\operatorname{ord}_T L_h^+,\operatorname{ord}_T L_h^-)$: at the lower order the two leading terms belong to $L$ and $\alpha L$, respectively, since $l_\pm(0)=p^{-1}$ and $\alpha\notin L$. Hence (1) and the definition of $U_h$ give
$$
        m_h\le r_h\le m_h+1,\qquad (-1)^{r_h}=\epsilon_h.             \tag{3}
$$
The parity follows by taking the leading coefficient in the individual functional equation. Thus the pair of signed data is recovered even in the case where the linear combination in the definition of $U_h$ cancels its leading terms.

## The unramified coefficient of a fixed rational Heegner point

For a rank-one constituent $h$ let $A_h/\mathbf Q$ be its fixed modular abelian variety, $M$ the coefficient field and $Z$ a rational point generating its Mordell–Weil space over $M$. Let $Z_h$ denote its projection to the marked $h$-line in $A_h(\mathbf Q)\otimes_{\mathbf Z}\overline{\mathbf Q}$. All choices here are made in characteristic zero, with fixed coefficients. Write $\omega_h$ for the fixed eigen-differential, $\lambda_h$ for its abelian logarithm and $[\ ,\ ]$ for the alternating pairing of the de Rham realization $M_h$ used in [Burungale–Kobayashi–Ota, Appendix A](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34). Here the crystalline $\varphi$ has characteristic polynomial $X^2+p$. This uses $M_h$ directly, before the Tate twist in their Appendix B.

By Theorem A.6 of that paper and (7) of the inert comparison,
$$
 U_h(0)=\frac{ c_{Z_h}\lambda_h([p+1] Z_h)^2}
                  {(\log_p\gamma)[\omega_h,\varphi\omega_h]}.         \tag{4}
$$
To justify the fixed point as $p$ varies, choose once and for all an algebraic period normalization of the modular symbols and the differential. The rank-one eigenspace is generated by $Z_h$, so an auxiliary projected Heegner point $P$ in that theorem equals $b Z_h$ for some nonzero algebraic Hecke scalar. Its algebraic constant has the prescription $c_P=L'(h,1)/(\Omega_h\langle P,P\rangle_\infty)$. The Néron–Tate pairing on this eigenspace is its bilinear scalar extension. Consequently $c_P\lambda_h(P)^2=c_{Z_h}\lambda_h(Z_h)^2$ with $c_{Z_h}=c_P b^2$ fixed, algebraic and nonzero. This argument uses the fixed eigenspace even when the auxiliary quadratic field producing $P$ varies. Equation (4) absorbs the factor $(p+1)^2$ using linearity of the logarithm.

Remove the finitely many primes dividing the levels, isogenies, discriminants of coefficient orders, denominators of the projectors and the fixed polarizations, differentials or constants. In the integral rank-two de Rham summand, choose a basis $\omega_h,\eta$ with $[\omega_h,\eta]$ a unit. Such a basis exists after the fixed exclusions: the de Rham lattice and pairing come from the fixed abelian variety with its polarization, the Hecke idempotent splits at every unramified localization and $\omega_h$ spans the filtration as a primitive vector there. The good reduction strongly divisible lattice has $\varphi\omega_h\in pD$. This is the lattice used in the proof of Corollary A.4 of Burungale–Kobayashi–Ota. Relative to the indicated basis, trace zero and determinant $p$ give
$$
 \varphi=\begin{pmatrix}pa&c\\pb&-pa\end{pmatrix},\qquad
                   -pa^2-bc=1.
$$
Here crystalline Frobenius is linear on the coefficient factor because the base variety is over $\mathbf Q_p$. It follows that $b$ is a unit and $[\omega_h,\varphi\omega_h]/p=b[\omega_h,\eta]$ is a unit.

On the reduction of $A_h$ the square of arithmetic Frobenius is $[-p]$. Indeed each Hecke summand of a prime-to-$p$ Tate module satisfies $X^2+p$, and together they exhaust that Tate module. Faithfulness of its endomorphism representation gives the claimed identity. Thus $[p+1]Z$ reduces to zero, and its integral formal logarithm belongs to $p\operatorname{Lie}A_h(\mathbf Z_p)$ for the above good primes. Applying the integral eigenprojection and differential gives
$$
  e_{h,p}=\frac{\lambda_h([p+1]Z_h)}p\in\mathcal O_L,\qquad
  U_h(0)=u_{h,p} e_{h,p}^2,\qquad
  u_{h,p}=c_{Z_h}\left(\frac{\log_p\gamma}{p}\right)^{-1}
                   \left(\frac{[\omega_h,\varphi\omega_h]}p\right)^{-1}
                   \in\mathcal O_L^\times .                         \tag{5}
$$
The element $e_{h,p}$ is nonzero. For example the nonvanishing of its marked logarithm follows from the algebraic-point analytic subgroup theorem and the Zariski density of a rational generator in the $\mathbf Q$-simple factor, as in the inert comparison. Reduction of $e_{h,p}$ modulo $p$ is the corresponding tangent coordinate of $[p+1]Z$ in the first formal quotient modulo $p^2$. Formula (5) permits a positive valuation for that coordinate and gives its whole valuation loss exactly.

## The primitive group determinant and the usual Selmer group

In one common splitting coefficient field let
$$
 \mathscr D(T)=\prod_{\chi\in\widehat G}
                  U_{f_{\xi\chi}}(T) U_{f_{\chi^{-1}}}(T).
$$
This is the determinant of the corresponding Fourier-diagonal multiplication operator on the regular representation of the fixed angular group. The trivial product contributes $U_{f_\xi}U_E$. The positive rank-zero reference satisfies $U_{f_\xi}(0)=(p-1)^2 V_\xi/(p+1)$ with fixed algebraic $V_\xi\ne0$ in the chosen period units. The other factors have constants given by (4), all nonzero. Hence $\mathscr D/U_E$ is an analytic unit at zero and, outside a fixed finite set of inert primes,
$$
 v_p\big((\mathscr D/U_E)(0)\big)
    =2\sum_{\chi\ne1}
         \big(v_p(e_{f_{\xi\chi},p})+v_p(e_{f_{\chi^{-1}},p})\big).   \tag{6}
$$
Each factor and angular embedding is counted with its actual multiplicity. This computes the whole constant multiplier of the trivial line in valuation for the split-coefficient determinant. A further field norm would sum these valuations over the coefficient embeddings.

Since the complex sign of $E$ is positive and $U_E(0)=0$, (3) gives
$$
 \operatorname{ord}_{s=1}L_{p,\alpha}(E,s)=2
  \quad\Longleftrightarrow\quad
         ([T]\mathscr D,[T^2]\mathscr D)\ne(0,0).                     \tag{7}
$$
The left side implies that the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. In fact [Pollack–Rubin, Theorem 7.3 and Lemma 8.3](https://arxiv.org/pdf/math/0509604) identify the characteristic ideals of the two signed cyclotomic Selmer duals with $(L_E^\pm)$ and identify the bottom invariants with the actual usual Selmer group. Localization at $(T)$ gives for either sign
$$
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
                    \le \operatorname{ord}_T L_E^\pm.
$$
This is the inequality between the dimension of a module's residue space and its length over the discrete valuation ring at $(T)$. Taking the smaller of the two orders and using (7) and the two independent rational points proves the assertion by the Kummer exact sequence. Equations (1) and (6) keep the complete signed functions and their arithmetic multipliers. They do not prove that the two target coefficients in (7) are nonzero for infinitely many study primes.


## 补证：Normal bases from the same fixed Rankin second derivative

完整补证原稿见 [来源笔记](../notes/2026-12-10-normal-bases-from-the-coefficient-conjugates-of-one-fixed-rankin-second-derivative.md)。以下保留全部证明正文。

# Normal bases from the coefficient conjugates of one fixed Rankin second derivative

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\ell=89$, the fixed $\pi=\mathrm{AI}(\psi\eta)$, $\xi=\eta^2$ of order $\ell^b$, and the third character group $\widehat G$ in [the three-conductor theorem](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). Fix one nontrivial $\chi\in\widehat G$, of order $\ell^e$ with $1\le e<b$. The two weight-two factors are
$$
             f=f_{\xi\chi},\qquad g=f_{\chi^{-1}},
                    \qquad f_\theta=\mathrm{AI}(\psi\theta).
$$
Write $M_t=(K(\mu_{\ell^t}))^+$ for the maximal real subfield. As proved in (4) of [the ordinary comparison](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md), the Hecke fields of $f,g$ are $M_b,M_e$. For any $a\in(\mathbf Z/\ell^b)^\times$ with $a\equiv1\bmod\ell^e$, apply the coefficient automorphism lifting to the identity on $K$ and the $a$th power map on $\mu_{\ell^b}$. It fixes $g$ and takes $f$ to
$$
                        f_a=f_{\xi^a\chi}.
$$
These are different conjugate embeddings of the same primitive Hecke eigensystem. No new conductor or study prime is introduced. Choose coherent periods by choosing a modular eigen-symbol over its Hecke field and all its coefficient conjugates. Such symbols define the usual primitive cyclotomic functions up to nonzero algebraic period scalars. This choice makes local coefficient conjugation act on the functions themselves.

At a good ordinary study prime set $Y_a=L_p'(f_a,1)L_p'(g,1)$, using the unit-root functions and derivative in the complex-weight coordinate $s$ at $1$. Thus $2Y_a$ is the ordinary cyclotomic second derivative of the actual product. Then the $Y_a$ are linearly independent over $\overline{\mathbf Q}$ inside the marked $\mathbf C_p$. At a good inert study prime use instead
$$
                         Y_a=U_{f_a}(0)U_g(0),
$$
where $U$ is the fixed bounded function in [the nonordinary formula](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md). These $Y_a$ are the actual unramified-coefficient combinations of the four refined cyclotomic derivatives in (9) there, including its common change of coordinate. The $\sqrt{Y_a}$, with any choice of the signs, are linearly independent over $\overline{\mathbf Q}$. In both reduction types $Y_a/Y_{a'}$ is transcendental over $\overline{\mathbf Q}$ whenever $a\ne a'$.

Let $L_b/L_e$ be the extension of the two completed Hecke fields at the study marking and $D=[L_b:L_e]$. For ordinary $p$ the $D$ local conjugates of $Y_1$ form a normal basis of $L_b/L_e$. For all sufficiently large inert $p$, $Y_1$ generates $L_b$ over $L_e$. Its square root belongs to the unramified quadratic extension $L'/L_b$; the first $D$ local conjugates of this root form an $L_e$-basis for one of the two eigenspaces of $\operatorname{Gal}(L'/L_b)$ in $L'$. These bases give $D$ independent local trace functionals at the study prime. Both ordinary and inert sets of primes where $D=\ell^{b-e}$ have positive natural density.

## Ordinary coefficient embeddings

Let $B$ be the exact-order component of $\operatorname{Res}_{D_0^+/\mathbf Q}E$ belonging to the orbit of $f$, where $D_0/K$ denotes the cyclic field cut out by $\xi\chi$ and $D_0^+$ is its reflection-fixed subfield. Use a rational nontorsion point $Z\in B(\mathbf Q)$ generating the rank-one $M_b$-space and the fixed product polarization. Write $H_a$ for the component of its $M_b\otimes\mathbf Q_p$-valued unit-root cyclotomic height in the embedding labelled by $a$. The [ordinary independence theorem](../notes/2026-12-10-independent-ordinary-heights-on-the-original-mordell-weil-plane-and-on-each-rank-one-heegner-packet.md) proves that the $H_a$ are linearly independent even modulo the algebraic span of $1$ and logarithms of algebraic numbers. We need the comparison with individual cyclotomic derivatives to preserve algebraic coefficients.

Here is the period check. One can fix the same auxiliary imaginary quadratic field $S$ for every $f_a$ in the orbit at the given $p$. Require $p$ and all level primes split and $L(f\otimes\epsilon_S,1)\ne0$, using Friedberg–Hoffstein as in the ordinary comparison. The nonzero algebraic central value, with modular-symbol periods, stays nonzero under every coefficient conjugate. Classical Gross–Zagier gives nonzero Heegner traces and the rank-zero minus component over $S$ makes these traces rational up to torsion. The traces and their duals, projected to the $a$-component and compared to $Z$ and its polarization, differ by nonzero algebraic Hecke scalars. Changing the rational polarization on the $\mathbf Q$-simple modular factor adds another such Hecke scalar.

In [Disegni's ordinary formula, Theorem B and (5.4.1)](https://arxiv.org/pdf/1510.02114), specialize the vector-valued height to the cyclotomic logarithm. The finite test factors are algebraic: the local test-vector integrals are normalized by the displayed Euler factors and the measures giving rational volumes to compact open subgroups, and the ordinary roots and finite Hecke parameters are algebraic. At the trivial character the local factors at the split primes above $p$ are nonexceptional. The archimedean quadratic-character factor in the formula is algebraic after the indicated powers of $\pi$ and the discriminant, by the imaginary quadratic class-number formula. To compare cyclotomic period normalizations, on the cyclotomic line the Rankin measure for the base change to $S$ factors as the two primitive measures for $f_a$ and $f_a\otimes\epsilon_S$, up to a constant period ratio and algebraic finite Euler factors and group translations. The ratio of the two archimedean periods is independent of the finite cyclotomic twist. This follows from the interpolations as in the ordinary comparison, where the two local Gauss sums and ordinary factors are matched. It is important here that this constant is algebraic: choose a sufficiently highly ramified finite cyclotomic character where both complex twists have nonzero central value, by cyclotomic nonvanishing. The values of the three measures there are algebraic by their respective interpolation formulas and algebraicity of normalized critical values. The Gauss, Euler and translation multipliers there are nonzero algebraic numbers, determining the period constant up to a nonzero algebraic number as claimed. The central ordinary value of the rank-zero quadratic companion is also algebraic and nonzero. Since $L_p(f_a,1)=0$, the product rule involves no derivative of the normalizing factors or companion.

Consequently $L_p'(f_a,1)$ is a nonzero algebraic multiple of $H_a$, with the same scalar weight differentiation convention for all $a$. Equivalently converting between group-coordinate and logarithmic derivatives introduces only a common power of $\log_p\gamma$. Multiplication by $L_p'(g,1)\ne0$ preserves linear independence. This proves the assertion about the $Y_a$.

## The common crystalline period at an inert prime

For $E$ write $\omega_E=dx/(2y)$ and let $\eta_E$ be the de Rham class of $x\omega_E$. The action of $[\omega]$ with $\omega=(-1+\sqrt{-3})/2$ gives the two different eigenvalues $\omega,\bar\omega$ on these lines. For good inert $p$ the crystalline Frobenius on $H^1_{\mathrm{dR}}(E/\mathbf Q_p)$ interchanges the two CM lines. Indeed after extension of the base to the unramified quadratic $K_p$, Frobenius commutes with the CM morphisms as a semilinear map and takes the scalar $\omega$ to $\bar\omega$. Thus
$$
                        \varphi_E\omega_E=t_p\eta_E,\qquad t_p\ne0.       \tag{1}
$$
We use the same $t_p$ for every constituent. There is a finite set of nonzero algebraic numbers, depending only on the fixed forms, markings and polarizations, such that
$$
              [\omega_h,\varphi_h\omega_h]=t_p c_{h,p}, \qquad
                        c_{h,p}\ \text{belongs to this set},             \tag{2}
$$
for $h=g$ and all $f_a$. The assertion is about (untwisted) degree-one de Rham cohomology of these fixed modular abelian varieties.

To see (2) take a fixed finite Galois field over which the restriction of scalars and its rational modular factor are realized in products of $E$ and the relevant isogenies and projectors are defined. Enlarge it to contain $K$ and remove its finitely many ramified primes. In the present construction one can take the normal closures of the conductor fields and fields of definition of finitely many fixed comparison maps. The first assertion about all good inert primes may equivalently be read with primes of ramification of those maps excluded. More directly the restriction-of-scalars comparison and its rational isogeny are already defined over the conductor fields and $\mathbf Q$, respectively, which are unramified at the indicated good study primes. The Hodge differential of each $h$ maps to a vector of multiples of $\omega_E$ on a fixed power of $E$. All entries are algebraic. Keep the geometric field and the coefficient field as separate tensor factors. At an unramified marked place the Frobenius on this base-changed realization applies the geometric Frobenius lift on the geometric coefficients (using the $p$-power lift on residues) and fixes the Hecke coefficient factor. Geometric descent through the fixed isogenies is compatible with crystalline Frobenius at good places. Applying (1) to each entry therefore gives $t_p$ times a vector of algebraic multiples of $\eta_E$, drawn from finitely many lists, one for each Frobenius action on the fixed geometric field. The pairing on the modular factor is transported from its fixed algebraic polarization; on the ambient de Rham space its coefficients and the algebraic idempotents are fixed. This proves (2). None of the actual coefficients in (2) vanish, by the nonvanishing of the bracket in [Burungale–Kobayashi–Ota, Corollary A.4](https://www.cambridge.org/core/journals/journal-of-the-institute-of-mathematics-of-jussieu/article/padic-lfunctions-and-rational-points-on-cm-elliptic-curves-at-inert-primes/7F847A218FE1F6DBB390CC0279089C34). Treating Frobenius on a Hecke coefficient embedding as a second application of the geometric field automorphism would give the wrong formula.

In (4) of [the signed inversion and formal reduction formula](../notes/2026-12-10-integral-recovery-of-both-cyclotomic-signs-and-the-formal-reductions-of-the-fixed-heegner-points.md) use $Z_h$ from fixed rational generators. Formula (2) implies
$$
                \sqrt{U_h(0)}
                 =\frac{p+1}{\sqrt{t_p\log_p\gamma}}\,
                               d_{h,p}\lambda_h(Z_h),                   \tag{3}
$$
with $d_{h,p}$ algebraic and nonzero. Signs can be absorbed into $d_{h,p}$. We only require the algebraicity of the individual factors, not a common algebraic value. The vector of logarithms $\lambda_{f_a}(Z_{f_a})$ is linearly independent over $\overline{\mathbf Q}$. Indeed these are, up to nonzero algebraic factors, the evaluations at $\log_B Z$ of the distinct eigen-differentials. A nonzero algebraic linear combination gives a nonzero differential on $B$ since the eigen-differentials belong to distinct summands. The algebraic-point analytic subgroup theorem would put a multiple of $Z$ in a proper connected algebraic subgroup of $B$ if this differential annihilated its logarithm. The Zariski closure of a positive multiple of $Z$ is all of $B$: its connected component is defined over $\mathbf Q$, and the rational abelian variety is $\mathbf Q$-simple. This supplies joint independence, strengthening the separate nonvanishings (compare [Burungale–Skinner–Wan, Theorem 1.1](https://arxiv.org/pdf/2603.20886)). Multiplying the roots in (3) by the common nonzero $\sqrt{U_g(0)}$ proves independence of the $\sqrt{Y_a}$. An algebraic ratio of two $Y_a$ would give an algebraic ratio of their roots, so the ratio assertion follows.

## Local trace functionals

Let $\sigma$ generate $\operatorname{Gal}(L_b/L_e)$ and write $Y=Y_1$. Coherent eigen-symbol periods and the $M_e$-rationality of the second factor identify the $\sigma^iY$ with a subset of the $Y_a$ above. In the ordinary case, one may take the derivatives in the group coordinate, which divides every $Y_a$ by the same $(\log_p\gamma)^2\in\mathbf Q_p^\times$ and leaves the basis conclusion unchanged. On a cyclic Galois extension an element is a normal basis generator if its character resolvents are all nonzero. Indeed after scalar extension the regular representation has one copy of each character, and the corresponding idempotent is its character sum divided by $D$. Every such resolvent of $Y$ is nonzero by the algebraic linear independence already proved: its coefficients are roots of unity. This gives the ordinary normal basis, which in turn gives independent functionals $x\mapsto\operatorname{Tr}_{L_b/L_e}(\sigma^iY\,x)$ by separability.

In the inert case the ratios of distinct $\sigma^iY$ are transcendental; thus the stabilizer of $Y$ is trivial and $L_e(Y)=L_b$. Moreover (5) of the signed inversion formula gives even valuation for $Y$ outside a fixed finite set. An element of even valuation in an unramified $p$-adic field, $p$ odd, acquires a square root in its unramified quadratic extension. Pick a root $z$ in $L'$ and a lift $\sigma$ generating $\operatorname{Gal}(L'/L_e)$ with restriction a generator on $L_b$. Write $\sigma^D z=\varepsilon z$, $\varepsilon=\pm1$. The first $D$ conjugates of $z$ are independent over $\overline{\mathbf Q}$ by (3). For each character $\nu$ of the cyclic group of order $2D$ with $\nu(\sigma)^D=\varepsilon$, the $\nu$-resolvent has two equal halves and is nonzero: its half-sum is a linear combination of these $D$ conjugates with nonzero algebraic root-of-unity coefficients. These are precisely the $D$ characters occurring in the $\varepsilon$-eigenspace for $\sigma^D$. Thus $z$ generates the entire eigenspace, and its first $D$ translates form a basis over $L_e$. The trace pairing of $L'/L_e$ restricts nondegenerately to this eigenspace, since its two eigenspaces are orthogonal and $p$ is odd. It again gives $D$ independent local dual functionals.

To check the sizes, the Frobenius in $\operatorname{Gal}(M_b/\mathbf Q)\simeq(\mathbf Z/\ell^b)^\times$ is $p$ for split study primes and $-p$ for inert ones. This uses the simultaneous complex conjugation on $K$ and on $\mu_{\ell^b}$ dividing out the full cyclotomic group. Consequently $D$ is the ratio of the orders of this unit modulo $\ell^b$ and $\ell^e$. Prescribe it to be primitive modulo $\ell^b$ and prescribe the splitting type in $K$. The two congruences are compatible and Dirichlet's theorem gives positive density, with $D=\ell^{b-e}$.

On the trivial angular character the underlying second derivative still contains the original rank-two factor. Its first possible nonzero coefficient is a common target scalar times the various algebraic rank-zero interpolation values; in the bounded inert series the constant multiplier is $(p-1)^2V_{\xi^a}/(p+1)$. Thus the independent local trace functionals above concern the nontrivial angles and do not supply the missing nonzero coefficient at the trivial angle.


## 补证：The true common elliptic summand and vanishing of the diagonal

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-original-elliptic-motive-in-the-three-weight-two-factors-and-the-projection-of-the-diagonal-cycle.md)。以下保留全部证明正文。

# The original elliptic motive in the three weight-two factors and the projection of the diagonal cycle

Fix the original $E:y^2=x^3+225$, the CM field $K=\mathbf Q(\sqrt{-3})$ and its Hecke character $\psi$. Take $\xi$ supported at the first two inert conductor primes $q_1,q_2$ and $\chi$ on the third group $G$ as in the [three-conductor Rankin theorem](../notes/2026-12-10-three-inert-conductors-and-a-fixed-rankin-function-of-exact-order-two-through-the-trivial-character.md). The characters defining $\xi$ have order $89^b$ at both primes, whereas $\chi$ has order dividing $89^j$ with $j<b$. The allowed third group includes its trivial character. Put $f_\theta=\mathrm{AI}(\psi\theta)$ and $V_\theta=V(f_\theta)$, using the Tate-module realization with determinant the cyclotomic character. The third, fixed reference is $f_\xi$, whose primitive complex central value is nonzero.

There is an algebraic correspondence projecting the triple of weight-two motives
$$
                    V_{\xi\chi}\otimes V_{\chi^{-1}}\otimes V_\xi(-1)
$$
onto $V_1=V(E)$ for every $\chi$. For $\chi\ne1$ its multiplicity is one. The projection uses a common weight-three CM modular motive from the first two factors. For this precise triple, the rational Chow class of the Shimura-curve diagonal projected to the three Hecke components is zero at every level. This applies to all test vectors on all indefinite quaternion algebras admitting the three transfers. We give the correspondence, primitive factorization and root-number computation.

## The two successive tensor decompositions

Write $N=\psi\psi^c$ for the norm Hecke character, identified in the Tate realization with the restriction of the cyclotomic character. With coefficient fields enlarged algebraically, the index-two tensor rule gives
$$
 V_{\xi\chi}\otimes V_{\chi^{-1}}
   =\operatorname{Ind}_{K}^{\mathbf Q}(\psi^2\xi)
       \ \oplus\ \mathbf Q_p(1)\otimes
              \operatorname{Ind}_{K}^{\mathbf Q}(\xi\chi^2).
$$
Indeed the products of the two marked inducing lines and of the first line with the conjugate second line have these characters. The first direct summand is fixed as $\chi$ varies and contains the tensor of the two marked holomorphic directions in the dual de Rham description. It is the common location of the two logarithm factors in the [inert Heegner formula](../notes/2026-12-10-two-bounded-cyclotomic-factors-and-the-heegner-logarithm-product-at-every-inert-study-prime.md) before squaring. These logarithms are scalar evaluations of the two differentials, rather than an assertion that their product is a global cohomology class in the summand.

Applying the same rule with the actual $V_\xi(-1)$ gives
$$
 \begin{split}
 V_{\xi\chi}\otimes V_{\chi^{-1}}\otimes V_\xi(-1)
    \simeq {}& V_1\ \oplus\
          \operatorname{Ind}_{K}^{\mathbf Q}(\psi^3\xi^2/N)\\
        & {}\oplus\ V_{\xi^2\chi^2}\ \oplus\ V_{\chi^{-2}}.           \tag{1}
 \end{split}
$$
The return to $V_1$ comes from the first summand of the two-factor formula and the conjugate inducing line of the reference: $(\psi^2\xi)(\psi^c\xi^{-1})/N=\psi$. For $\chi\ne1$ neither of the last two factors is $V_1$, by its nontrivial inertia at one of the conductors. The higher infinity type distinguishes the remaining factor. At $\chi=1$ the last summand supplies a second copy of $V_1$. The first identified copy still exists separately, coming from the same fixed two-factor summand.

We spell out the algebraic nature of this projection. Each modular abelian factor is rationally isogenous to its exact-order part in a restriction of scalars of $E$, as in (4) of [the ordinary comparison](../notes/2026-12-10-the-cyclotomic-second-derivatives-of-the-fixed-rankin-product-at-the-ordinary-study-primes.md). Over a fixed finite Galois field containing all the conductor fields and $K$, these restrictions of scalars are products of $E$. On their $h^1$ one has the two algebraic CM projectors obtained by interpolating the endomorphism $[\omega]$ at its two eigenvalues $\omega,\bar\omega$. Permutations of the factors, rational linear combinations of the coordinate inclusions and projections, and these idempotents separate the tensor patterns and all copies, with algebraic coefficients. In a pattern with two $\psi$ lines and one $\psi^c$ line, pair the third with a $\psi$ line by the polarization correspondence, leaving the other $\psi$ line. This gives a nonzero map to the corresponding line of $h^1(E)$ with the indicated Tate twist. The conjugate construction handles the reversed pattern. For example the nonzero pairing follows at once from the fact that the two CM lines are distinct isotropic lines in the nondegenerate alternating plane. These maps span the linear maps from either such tensor pattern in the split geometric realization to its required output line. There is no other pattern giving that character there: $\psi/\psi^c$ has infinite order by infinity type. Thus the invariant map (1), first formed on the induced representations, is a linear combination of these geometric realizations. Averaging that combination over the finite Galois field descends an algebraic correspondence without changing its invariant realization. In cohomological conventions it sends $h^1\otimes h^1\otimes h^1$ to $h^1(E)(-1)$, so on homologically trivial cycles its indicated codimension-two input can give a divisor class in $\operatorname{Pic}^0(E)$. The assertion needs rational Chow correspondences with the Hecke coefficients, without claiming an integral projector at $89$.

## Root number of the common higher-weight factor

In arithmetic normalization the primitive degree-eight $L$-function in (1) has the four factors displayed there. This is the tensor of three Galois representations. The two-factor *product* of weight-two $L$-functions whose Hessians occur in the [cyclotomic comparison](../notes/2026-12-10-normal-bases-from-the-coefficient-conjugates-of-one-fixed-rankin-second-derivative.md) is a different $L$-function.

We first compute the sign of $\operatorname{Ind}(\psi^3\xi^2/N)$. Without $\xi^2$ its shifted $L$-function is the weight-four CM form $\eta(3z)^8$, evaluated at its own center $2$. Indeed $E$ is a cubic twist of $y^2=x^3+1$, so cubing the CM character removes this twist. The cube for the coefficient-one curve is the primitive weight-four character of conductor $(\sqrt{-3})$ (the identification and its Mellin calculation also occur in [the first angular moment theorem](../notes/2026-12-09-a-nonzero-first-angular-moment-in-the-split-ordinary-table-and-its-derivatives-along-the-quinary-apartment.md)). Its character on units is the one required by infinity type three. The theta newform has level nine and agrees with $\eta(3z)^8$. The Mellin integral at the center is positive since $\eta(3iy)>0$ for $y>0$, giving sign $+1$ for the untwisted factor.

The finite twist $\xi^2$ is ramified at precisely $q_1,q_2$, to exponent one. At the old prime above three its unramified value on the prime ideal is one: that ideal is fixed by conjugation while the odd-order character is inverted by conjugation. At each $q_i$ the unramified unitary value of $\psi^3/N$ on the rational uniformizer is $-1$, since the original $\psi((q_i))=-q_i$ and $N((q_i))=q_i^2$. For the nontrivial tame character on $\mathbf F_{q_i^2}^\times$ trivial on $\mathbf F_{q_i}^\times$, the epsilon factor for the trace additive character has normalized Gauss sum the value of that multiplicative character or its inverse on the trace-zero line. To see this, the inner additive sum on each scalar line but the trace-zero line is $-1$, and on the trace-zero line it is $q_i-1$. The line has order two in the quotient by scalars, so an odd-order character is one there. With tame conductor exponent one the twist of the original unramified unitary character therefore changes the local sign by $-1$. The induction lambda factor cancels in this comparison over the same quadratic extension. There are two such changes, and all remaining places contribute their old signs. This gives global sign $+1$ for the higher factor. We do not require its twisted central value to be nonzero.

For $\chi\ne1$ the factors $V_{\xi^2\chi^2}$ and $V_{\chi^{-2}}$ have analytic rank one by the three-conductor and one-conductor results: squaring preserves exact orders and all the prescribed nontrivial inert markings. For $\chi=1$ the same two factors have ranks zero and two. The first factor $V_1$ has analytic rank two. Thus the global triple-product sign is $+1$ in every case. Its primitive complex order is four plus the order of the common higher factor. The designation of the original summand and the signs here concerns the same coherent coefficient embedding of all three forms; changing them independently need not preserve the indicated summand.

## The actual Shimura-curve diagonal

For weight two at the real place the local triple-product sign is $-1$. At a finite place $v$, the trilinear dichotomy for three irreducible $\mathrm{GL}_2$ representations with product of central characters one says that the diagonal invariant functional on the Jacquet–Langlands transfers to $B_v^\times$ can be nonzero only when $\epsilon_v=\epsilon(B_v)$, with $\epsilon(B_v)=+1$ on the split algebra and $-1$ on the division algebra. The three present forms have trivial central character. Any quaternion algebra over $\mathbf Q$ giving a Shimura curve is split at the real place, hence has an even number of ramified finite places. The finite triple-product signs here have product $-1$. There is therefore a finite place with no invariant functional, or one of the three local transfers does not exist.

For completeness, the projection of the diagonal to the three $h^1$ components at finite level is the value of a diagonally invariant multilinear map on the three finite-adelic test representations, with target a rational Chow group with scalar extension. This is the vanishing criterion of [Qiu–Zhang, Corollary 3.8 and Proposition 3.13](https://arxiv.org/pdf/2310.19707#page=16). It also follows for the returned divisor by writing it with three modular parametrizations, pulling back to common levels, and using push-pull divided by the cover degree to identify simultaneous right translations. If this map had a nonzero value, a scalar linear functional on its image nonzero on that value would give a diagonally invariant trilinear functional, contradicting the finite-place calculation. Hence the diagonal has zero projection. The lower-factor corrections of the modified diagonal are killed by the three $h^1$ projectors, with the standard degree-one base class in the Chow construction. In particular no choice of old vector at a deeper finite level produces a nonzero rational return from this diagonal.

The two rank-one point classes alone also do not provide the indicated codimension-two input: the exterior product of two degree-zero point divisors on elliptic factors followed by the full third elliptic curve is killed by the third $h^1$ projection, and an exterior product of three point divisors has codimension three. The fixed algebraic map (1) thus identifies a target for a different cycle or a genuinely derived construction. The nonzero cyclotomic Hessians on the other angular characters do not themselves construct such a class on $E$.
