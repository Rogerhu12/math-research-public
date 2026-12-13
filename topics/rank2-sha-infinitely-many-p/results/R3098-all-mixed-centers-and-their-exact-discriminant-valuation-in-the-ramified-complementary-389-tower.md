# R3098 — All mixed centers and their exact discriminant valuation in the ramified complementary 389 tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-all-mixed-centers-and-their-exact-discriminant-valuation-in-the-ramified-complementary-389-tower.md)。以下保留全部证明正文。

# All mixed centers and their exact discriminant valuation in the ramified complementary 389 tower

Let $A=389{\rm a}1$, take primes $p,q$ of opposite colors in [the complementary twist construction](../notes/2026-12-13-two-complementary-prime-twist-classes-for-389a1-with-a-clean-ramified-axis-and-opposite-parities-of-all-local-breaks.md), and put
$$
 K=\mathbf Q(\sqrt{-p}),\qquad B=A^{-q},\qquad
 G=\operatorname{Gal}(K^{\rm ab}_{\{p\}}/K)=\mathbf Z_p^2 .
$$
Here the superscript denotes the maximal abelian pro-$p$ extension unramified outside $p$. Take $p$ sufficiently large, ordinary, $a_p(A)\not\equiv\pm1\bmod p$. Assume both rational centers for $B$ and $B^{-p}=A^{pq}$ are normalized $p$-units, as in the [simultaneous clean ranges](../notes/2026-12-13-a-square-root-bound-for-all-large-primary-factors-of-the-complementary-twists-and-growing-families-of-clean-study-prime-axes.md). Define
$$
 J_q=(q-1)(q+1-a_q(A))(q+1+a_q(A)).
$$
If $p\nmid J_q$, **every** finite character $\xi$ of $G$ satisfies
$$
 L(B/K,\xi,1)\ne0,\qquad
 v_p\left(\frac{L(B/K,\xi,1)}{\Omega_B^+|\Omega_B^-|}\right)
       =-\frac{s(\xi)+1}{2}.                                      \tag{1}
$$
Here $\mathfrak p^{s(\xi)}$ is its conductor over $K$, with $s(1)=0$, and $\Omega_B^\pm$ are the periods of primitive signed integral cycles for a minimal differential. All valuations are normalized by $v_p(p)=1$. Absolute value of the imaginary period means its positive real amplitude. Multiplying by $i$ or changing signs leaves these valuations unchanged. We fix compatible complex and $p$-adic embeddings of the algebraic numbers.

For any finite $K\subset H\subset K^{\rm ab}_{\{p\}}$, writing $d=[H:K]$, this gives
$$
 v_p\left(\frac{\sqrt{|D_H|}\, L(B/H,1)}
                 {(\Omega_B^+|\Omega_B^-|)^d}\right)=0.             \tag{2}
$$
In particular the analytic and arithmetic rank-zero $p$-parts of the BSD formula agree in every such $H$. The earlier [genus period and Bianchi argument](../notes/2026-12-13-a-unit-genus-period-on-the-fixed-389-brandt-set-and-finitely-many-mixed-central-zeros-over-the-ramified-quadratic-field.md) proves finiteness of the set of mixed zeros under the unit-center hypothesis without the restriction on $J_q$. The additional input here is the integral Rankin convolution at the rational Petersson normalization, together with control of this normalization as $q$ varies.

For either fixed $q$, all sufficiently large ordinary nonanomalous primes of the opposite color satisfy the hypotheses after the density-zero exclusions already specified in the complementary construction. For every allowed sufficiently large study prime $p$, all opposite-color $q$ with $q+1+2\sqrt q<p$ satisfy them simultaneously. Indeed the earlier clean range includes $q\le p$, and all three positive factors of $J_q$ are then strictly less than $p$ under the indicated inequality. For larger $q$ in the earlier clean ranges the precise additional test is $p\nmid J_q$.

## The Petersson period of the varying rational twist

Write $f$ for the normalized newform of $A$ and $g=f\otimes\chi_{-q}$ for that of $B$. The twist is unramified at $2$ and at $389$ and introduces conductor $q^2$. With the unnormalized Petersson area on the respective $\Gamma_0$ groups one has
$$
 \frac{(g,g)_{389q^2}}{(f,f)_{389}}=\frac{J_q}{q}.                 \tag{3}
$$
Indeed the Rankin unfolding identifies the residue of $\sum |a_n(f)|^2 n^{-s}$ at $s=2$ with an absolute fixed multiple of the norm divided by the hyperbolic area. The level index is $q(q+1)$. Twisting deletes the $q$-factor and fixes all other absolute squares. From the good Hecke recursion its factor is
$$
 \sum_{j\ge0}a_{q^j}(f)^2 X^j
  =\frac{1+qX}{(1-qX)((1+qX)^2-a_q(f)^2X)} .
$$
At $X=q^{-2}$ the inverse factor times the index gives (3).

The complex period area of $B$ is that of $A$ divided by $q$ up to factors which are $p$-units. For this assertion at $p$, the quadratic-twist isomorphism scales the differential by a square root of $-q$ times a rational number which is a $p$-unit. Both curves have good reduction at $p$ and the twisting extension there is unramified or split, so that minimal invariant differentials remain generators. Signed cycles have index at most two in the period lattice. The modular parametrization of the single fixed $A$ identifies $8\pi^2(f,f)_{389}/(\Omega_A^+|\Omega_A^-|)$ with a nonzero fixed rational number. Consequently, off a fixed finite set depending only on $A$,
$$
 v_p\left(\frac{8\pi^2(g,g)_{389q^2}}{\Omega_B^+|\Omega_B^-|}\right)
       =v_p(J_q).                                                    \tag{4}
$$
This is why the elementary test on $J_q$ suffices uniformly for the Petersson period used here.

## An integral two-variable measure with unit augmentation

Use the smoothed Rankin measure $\mu_g^C$ in [Van Order, Theorems 1.2 and 2.9, Proposition 2.8](https://arxiv.org/abs/1110.6197), published in [Journal of Algebra 350 (2012), 273–299](https://doi.org/10.1016/j.jalgebra.2011.10.031). The theorem assumes $p\ge5$, $g$ ordinary, and its tame level prime to $D_K$. Here $p\nmid389q$, $D_K=-p$, the tame level is $389q^2$, and there is a single prime $\mathfrak p$ over $p$. The root $\alpha$ of the good Euler polynomial of $B$ is ordinary with $\alpha\not\equiv\pm1\bmod p$. We can use $C=2$ throughout: the levels are odd and $\chi_{-p}(2)=1$. The smoothing factor at any $\xi$ is congruent to $1-2=-1$ in the residue field. The ordinary denominators $1-\alpha^{-2}$ and $1+p\alpha^{-2}$ are units. If $\xi$ is ramified at $\mathfrak p$ its two interpolation Euler factors there are $1$. At the trivial character they are units because $1-\alpha^{-1}$ is. Every nontrivial $\xi$ ramifies at $\mathfrak p$ since the class number of $\mathbf Q(\sqrt{-p})$ is $O(\sqrt p\log p)<p$ for large $p$.

At the trivial character the inducing theta series is the weight-one Eisenstein series with Artin representation $1\oplus\chi_{-p}$, of conductor $p$. The formula of Theorem 2.9, including its square root of that conductor, gives up to a $p$-unit
$$
 \mu_g^2(1)=u\,
       \frac{\sqrt p\, L(B,1)L(B^{-p},1)}
                 {8\pi^2(g,g)_{389q^2}},\qquad v_p(u)=0.             \tag{5}
$$
Here the superscript $2$ is the smoothing integer. The quantity $\sqrt p\,\Omega_{B^{-p}}^+/|\Omega_B^-|$ is a $p$-unit. At $p$ the ramified twist of the good curve has a minimal twist equation with discriminant valuation six for $p\ge5$; scaling to a global minimal model changes the differential by a $p$-unit. Over $\mathbf C$ the twist interchanges the signed periods, with the scalar $1/\sqrt p$ and at most a power of two from components. Thus (4), (5) and the two rational $p$-unit center formulas give $v_p(\mu_g^2(1))=0$.

The cited convolution is integral on the pro-$p$ group at this normalization. Equivalently one may keep the ordinary congruence denominator in the rational projector in its construction. Under $p\nmid J_q$ that denominator is a unit here: [Maksoud, Theorem 1](https://doi.org/10.1007/s40687-026-00598-y) identifies its generator at the ordinary weight-two specialization with the Petersson pairing divided by the product of its canonical periods and multiplied by ordinary unit factors. Explicitly the stabilization factors are $1-p/\alpha^2$ and $1-1/\alpha^2$. [Greenberg–Vatsal, Proposition 3.1 and Lemma 3.6](https://arxiv.org/abs/math/9906215) identify the canonical periods, including the ordinary stabilization, with the signed Néron periods up to $p$-units. The residual representation is absolutely irreducible and $p$-distinguished, since it is an unramified-at-$p$ quadratic twist of the ordinary large-image representation of $A$. Any isogeny in this rational isogeny class can be taken with degree prime to $p$. The $\Gamma_1(389q^2)$ and $\Gamma_0(389q^2)$ areas differ by a $p$-unit since $p\nmid(q-1)$ and $p$ is outside a fixed finite set. Formula (4) therefore verifies the unit test in this version as well.

An integral measure on $G$ with unit augmentation is a unit in $\mathbf Z_p[[G]]$. In particular every $\mu_g^2(\xi)$ is a unit. More precisely, if $\xi/\xi'$ has order $p^b>1$, then in the common coefficient field
$$
 v_p\big(\mu_g^2(\xi)-\mu_g^2(\xi')\big)\ \ge\ 1/\varphi(p^b).
$$
This follows by integration of the pointwise congruence, and applies between characters of different conductors.

## The exact valuation at every mixed character

The theta series for $\bar\xi$ has Artin conductor
$$
 \Delta(\bar\xi)=|D_K|\,N_{K/\mathbf Q}\operatorname{cond}(\xi)
                 =p^{s(\xi)+1}.
$$
This is the induction conductor formula, including the extra discriminant even at $\xi=1$. The Rankin $L$-value in the interpolation formula is $L(B/K,\bar\xi,1)$ by automorphic induction. At each tame bad prime of $g$ the theta representation is unramified, and at $p$ the rational curve is good. Thus the primitive factors are the stated ones, with ordinary interpolation corrections already accounted for. The power of $\alpha$ in interpolation has valuation zero at every conductor.

The normalized Artin root number $\tau(\xi)$ in that formula is a $p$-unit, including for a character with both angular and cyclotomic parts. Indeed $\xi$ has $p$-power values and is unramified outside $\mathfrak p$. The finite Gauss sum for its primitive local character uses roots of unity of $p$-power order, since the additive quotient is a finite $p$-group. The class different is supported at $\mathfrak p$, so any conductor or uniformizer character values are $p$-power roots, and the archimedean and quadratic normalizations can contribute fourth roots of unity. The nonnormalized primitive Gauss sum has product with its complex conjugate equal to $p^{s(\xi)}$. Complex conjugation preserves the unique prime over $p$ in the $p$-power cyclotomic field and therefore its valuation is exactly $s(\xi)/2$. Dividing by the positive square root of the conductor norm gives a unit. Equivalently one may use the induced Artin root number: the quadratic induction constant is also a unit. Taking valuations in the interpolation formula leaves only $\Delta(\xi)^{1/2}$, the ratio of periods in (4), and the $L$-value. The unit specialization proves (1).

For clarity, if the angular part has order $p^a$ and the cyclotomic part has order $p^b$, the exponent $s(\xi)$ is the larger of $2a$ (when $a>0$) and $2b+1$ (when $b>0$), with missing terms set to zero. In local logarithm coordinates for the odd ramified quadratic field the angular line first appears at valuation one and the rational logarithm line at valuation two. Increasing the $p$-power order raises the last detectable valuation by two. The last detectable filtrations of the two parts have opposite parities, so their product cannot cancel at the larger conductor. This distinguishes mixed characters of equal order on the two axes.

## Finite fields and the BSD quotient

Artin factorization over $K$ gives the product of the factors in (1) for all characters of $\operatorname{Gal}(H/K)$. The conductor–discriminant formula gives
$$
 |D_H|=p^{d+\sum_{\xi}s(\xi)} .
$$
Multiplication proves (2), including for a subgroup not preserved by complex conjugation over $\mathbf Q$. Every archimedean place of $H$ is complex, with its standard period area equal up to a power of two to $\Omega_B^+|\Omega_B^-|$. The rational minimal differential remains minimal in $H$: at the places above $p$ this follows from good reduction, and everywhere else the extension of local fields over $\mathbf Q$ is unramified. At primes above $389$ the discriminant valuation is one, at primes above $q$ the quadratic twist of good reduction has geometric component group of order four, and all other finite places have good reduction. The Tamagawa product is therefore a $p$-unit. The residual representation over $K$ has no invariants, also after a pro-$p$ extension, and the complementary result cited above gives $\operatorname{Sel}_{p^\infty}(B/H)=0$. This gives rank zero, no $p$-torsion, and zero $p$-primary part of the usual Tate–Shafarevich group. These compute each $p$-part in the rank-zero formula. The finite-field product concerns the complementary curve $B$. The corresponding untwisted rational curve $A$ has vanishing augmentation and the argument gives no unit there.
