# R3200 — Short global diamond lifts realize the exact ordinary primary index as the content of one point logarithm in the undifferenced reference lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-short-global-diamond-lifts-realize-the-exact-ordinary-primary-index-as-the-content-of-one-point-logarithm-in-the-undifferenced-reference-lattice.md)。以下保留全部证明正文。

# Short global diamond lifts realize the exact ordinary primary index as the content of one point logarithm in the undifferenced reference lattice

Use the [top-orbit comparison](../notes/2026-12-13-a-single-top-tame-orbit-gives-the-exact-relative-heegner-logarithm-test-at-linear-height-in-the-depth.md) and the [individual ring class descent](../notes/2026-12-13-each-actual-ordinary-modular-image-descends-after-cm-splitting-to-the-ring-class-conductor-of-its-single-horizontal-translation.md). At a sufficiently large ordinary prime on the strong old ray let $L=\mathbf Q(\mu_{p-1})$, $g=[L:\mathbf Q]=\varphi(p-1)$, and let $\lambda\mid p$ be the coefficient embedding of the marked differential. Use a depth $b\ge1$, $m=p^{b-1}$, $\gamma=1+p$, and $R_b=O[s]/(s^m-1)$ as in the top-orbit comparison. Write
$$
   \mathcal M_b=R_b L_{C,b},\qquad T_b=s/\gamma-1,\qquad
   t_p=v_p((U_A/U_C)'(0)),
$$
allowing $t_p=\infty$. The module $\mathcal M_b$ is free of rank one over $R_b$ on the stated generator. Take the prime-to-$p$ cusp correction on both rows, or equivalently multiply both displayed orbit generators by $p-1$. This has no effect on the content.

There exists a genuine nontorsion point tuple $W_b$ in the split original Artin row over the exact marked ring class field $F_b/H_0$ of order $\varphi(p^b)$. Its fixed marked logarithm $w_b$ belongs to $\mathcal M_b$ and satisfies
$$
 \min\!\left(2b,\ \max\{h:w_b\in p^h\mathcal M_b\}\right)
                             = b+\min(b,t_p).                           \tag{1}
$$
The capped content at $w_b=0$ is understood to be $2b$. The points can be chosen with nonzero marked logarithm and with
$$
                \widehat h(W_b)\ll_p (1+b\log p)
                                      p^{b-1+4b/g},                     \tag{2}
$$
for the product canonical height on the genuine fixed CM elliptic curve $E_1$ after splitting. In particular if $g>4$, for every sufficiently large $b$ the actual tuple $W_b$ cannot be divided by either $\pi^{2b}$ or $\bar\pi^{2b}$ in $E_1(K^{\rm ab})$ coordinatewise even modulo torsion. If $t_p=\infty$, its marked logarithm is nevertheless in $p^{2b}\mathcal M_b$ at every depth. Both conclusions concern the same point. Formula (1) still tests the original entire usual primary by the existence of $b$ with capped content strictly below $2b$.

## Clearing the two copies of the original difference

Put
$$
    d_b=\gamma^m-1,\qquad D_b=\sum_{i=0}^{m-1}\gamma^{m-1-i}s^i .
$$
Then $D_b T_b=-d_b/\gamma$ in $R_b$, and $v_p(d_b)=b$. Moreover $D_b\notin pR_b$ by its coefficient of $s^{m-1}$. Up to a unit constant, the original logarithm equals
$$
        L_{B,b}=(U_A/U_C)(T_b)L_{C,b}
                   =(\eta\,T_b+T_b^2 V(T_b))L_{C,b},
             \qquad v_p(\eta)=t_p,\quad V\in O[[T]] .
$$
The sign and old comparison scale can be absorbed in both coefficients. Evaluation of the integral series is defined since $s-1$ is topologically nilpotent. Therefore
$$
 D_b^2 L_{B,b}
     =\left(-\frac{d_b}{\gamma}\eta D_b
               +\frac{d_b^2}{\gamma^2}V(T_b)\right)L_{C,b}.            \tag{3}
$$
The first term has exact content $b+t_p$ if $\eta\ne0$, and the second has content at least $2b$. This proves (1) for (3). Replacing the coefficient of each $s^i$ in $D_b^2$ by an actual $\alpha_i\in\mathcal O_L$ congruent to that coefficient modulo $\lambda^{2b}$ preserves (1). Indeed the marked image of $\lambda^{2b}$ lies in $p^{2b}O$, and $L_{B,b}\in\mathcal M_b$.

The $\alpha_i$ act by genuine diamond endomorphisms of the original quotient. Let $P_b$ be its integral top tuple with the common cusp correction. Apply $\sum_i[\alpha_i]s^i$ to its orbit, and apply the fixed geometric splitting map to obtain $W_b$. One may choose lifts of the wild shifts which act trivially on the tame splitting field: the wild ratio direction is pro-$p$ and the $p$-part of that splitting field has conductor just $p$ with group of order prime to $p$ over the old field. Equivalently work on the split tuple using the transported diamond action and its wild orbit. The individual ring class descent gives the claimed field of definition. Formula (3) gives the marked logarithm congruence directly.

## Small representatives at one coefficient prime

For a positive integer $k$, Minkowski's theorem gives $0\ne x_0\in\lambda^k$ with
$$
           \max_\sigma|\sigma x_0|\ll
                      |\mathrm{disc}(L)|^{1/(2g)}p^{k/g}
                       \le\sqrt{p-1}\,C p^{k/g}.
$$
As in the [short ideal lemma](../notes/2026-12-13-both-ordinary-heegner-rows-admit-prime-to-p-isogenies-over-one-fixed-old-field-with-polynomial-normalized-degree.md), the $g$ elements $\zeta_{p-1}^j x_0$, $0\le j<g$, form a real basis of $L\otimes\mathbf R$. For every prescribed class in $\mathcal O_L/\lambda^k$ there is a probability distribution on its integral representatives $\alpha$ with
$$
  \mathbf E\alpha=0\text{ in }L\otimes\mathbf R,\qquad
  \max_\sigma|\sigma\alpha|\le C g\sqrt{p-1}\,p^{k/g}.                  \tag{4}
$$
Indeed choose any integral representative $a$, expand it in that real basis, and round each coefficient to the two nearest bounding integers with expectation equal to the coefficient. Subtract the resulting integral combination from $a$. Every result is in the prescribed class, and its coefficients in that basis have absolute value at most one.

Apply (4) independently to the $m$ classes for $k=2b$. Use a diamond-invariant canonical height on the modular product, defined over the ground field. With its associated bilinear height pairing, the cross terms of $\widehat h(\sum_i[\alpha_i]s^iP_b)$ have zero expectation. This follows by real bilinearity of the action on the finite-dimensional real span and the independence and zero means in (4). Rosati sends each diamond root of unity to its inverse. Hence $\widehat h([\alpha]P)\le\max_\sigma|\sigma\alpha|^2\,\widehat h(P)$, by the positive Hermitian decomposition of this height under the finite diamond action. All wild conjugates have equal height. It follows that some choice has height at most
$$
                C^2 m g^2(p-1)p^{4b/g}\widehat h(P_b).
$$
Under the fixed splitting isogeny, passage to the product height on $E_1$ costs a constant independent of $b$ at fixed $p$, by comparison of ample canonical heights. The top tuple has height $O_p(1+b\log p)$, and its cusp correction costs only $(p-1)^2$ at this fixed $p$. This proves (2).

One can simultaneously keep the faithful primitive character of the marked point tensor. In that component the polynomial $\sum\alpha_i s^i$ acts by a scalar, with the marked embedding on the diamond coefficients. If this scalar is zero, add $x_0$ to $\alpha_0$. Its character scalar then changes by a nonzero algebraic number. The additional point has height $O_p(p^{4b/g}\widehat h(P_b))$, preserving (2) by the triangle inequality for the height seminorm. The original primitive component is nonzero by the [exact tensor field theorem](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md). That component is faithful, so the point tuple has exact field $F_b$ over $H_0$. Injectivity of the elliptic logarithm on the corresponding algebraic point tensors gives a nonzero marked logarithm.

Finally if $W_b=[\alpha]S+\mathrm{torsion}$ in the entire abelian point group, the fixed elliptic Bogomolov lower bound of [Baker](https://arxiv.org/abs/math/0212132) gives $\mathrm N(\alpha)\ll_p (1+b\log p)p^{b-1+4b/g}$, since there is a nontorsion coordinate. For $g>4$ and large $b$ this is strictly below $p^{2b}$. It excludes either indicated single-sided global division irrespective of the value of $t_p$.
