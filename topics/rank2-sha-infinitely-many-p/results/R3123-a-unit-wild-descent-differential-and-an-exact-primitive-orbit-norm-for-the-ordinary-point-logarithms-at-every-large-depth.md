# R3123 — A unit wild descent differential and an exact primitive-orbit norm for the ordinary point logarithms at every large depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-unit-wild-descent-differential-and-an-exact-primitive-orbit-norm-for-the-ordinary-point-logarithms-at-every-large-depth.md)。以下保留全部证明正文。

# A unit wild descent differential and an exact primitive-orbit norm for the ordinary point logarithms at every large depth

Use the strong split primes of $A=E_{225}$ and the Hecke-normalized single-conductor CM logarithm of [the one-prime formula](../notes/2026-12-13-one-tame-level-cm-divisor-with-a-unit-euler-factor-realizes-the-nonzero-inverse-weight-value-and-its-exact-valuation.md). Let $\chi$ be a wild character of exact order $p^h$, $h\ge1$, extended trivially on the tame units. Put $\eta=\omega_p\chi$, of conductor $p^{h+1}$, $\gamma=1+p$, and $z_\chi=\gamma^{-1}\chi(\gamma)-1$. The primitive modular form is $f_\chi=\theta(\Omega^{-1}((\beta))\beta\eta(\bar\beta))$ with point-generator model of $\Gamma_1$ level. Write $S_\chi$ for the sum of actual marked CM point logarithms in its Hecke-normalized differential $\omega_{f_\chi}$, including the old degree weights. Thus $J_B(z_\chi,0)=(1-1/\bar\pi)S_\chi$.

Let $I$ be the completed unramified integer ring including the old data and write $F_h=\operatorname{Frac}(I)(\mu_{p^h})$, $d_h=\varphi(p^h)$. The differential can be descended to $F_h$ by a **unit**. More precisely choose compatible roots and an integer $j_\chi$ modulo $p$ such that
$$
                \chi(1+p^h)=\zeta_p^{\,j_\chi}.
$$
Then $\zeta_{p^{h+1}}^{j_\chi}\omega_{f_\chi}$ is defined over $F_h$. Its logarithm sum has exactly the same valuation as $S_\chi$. The classical Gauss sum also gives descent but has valuation $(h+1)/2$; the unit choice removes that entire difference. This contrasts with the tame trivial-wild edge, where descent to the unramified field requires valuation $1/(p-1)$ modulo integers, as in [the tame Gauss formula](../notes/2026-12-13-the-tame-gauss-descent-of-the-one-level-heegner-differential-and-the-exact-fractional-valuation-of-its-original-cm-logarithm.md).

Put $\lambda_p=\lambda(\mathcal K_A^-)/2$ for the genuine half anticyclotomic Katz invariant in the [integral square comparison](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Whenever $d_h>\lambda_p$, every unit-descended logarithm above has valuation exactly $\lambda_p/d_h$. The primitive-orbit norm of the original actual logarithm sums therefore has
$$
              v_p\!\left(\prod_{\operatorname{ord}\chi=p^h}S_\chi\right)
                                 =\lambda_p .                            \tag{1}
$$
The product is the norm from $F_h$ to the unramified field of any one representative, in the original Hecke normalization. Thus its exact unramified exponent is independent of the wild depth once above the threshold. The unit descents can be chosen in inverse-character pairs to give the same product even before taking its valuation.

## Descent and the classical finite Gauss normalization

All Fourier coefficients at the multiplicative generator cusp belong to $F_h$. For $\sigma$ fixing $F_h$ and carrying $\zeta_{p^{h+1}}$ to its $(1+p^h)$-th power, the conjugate differential at the original cusp has factor $\eta(1+p^h)^{-1}=\zeta_p^{-j_\chi}$. The extension $F_{h+1}/F_h$ has cyclic degree $p$ and this $\sigma$ is a generator. Since $\sigma(\zeta_{p^{h+1}}^{j_\chi})/\zeta_{p^{h+1}}^{j_\chi}=\zeta_p^{j_\chi}$, the product differential descends. This follows on the abelian quotient by injectivity of pullback. Changing the lift of $j_\chi\bmod p$ multiplies the descended form by an $F_h$-unit.

For comparison define $\tau(\eta^{-1})=\sum_{a\bmod p^{h+1}}\eta(a)^{-1}\zeta_{p^{h+1}}^a$ with the sum over units. It transforms under $\sigma$ by the same direct character, since $\sigma$ fixes the character values. Its valuation can be obtained without a choice of local epsilon convention. Write $b=h+1$. If $b=2m$, group the sum into classes $x\bmod p^m$ and write $a=x(1+p^m t)$. On this subgroup $\eta(1+p^m t)=\zeta_{p^m}^{ct}$ for some unit $c$. Summing over $t\bmod p^m$ retains only $x\equiv c\bmod p^m$ and gives $p^m$ times a root of unity. If $b=2m+1$, $m\ge1$, group first according to $x\bmod p^{m+1}$ and sum the subgroup $1+p^{m+1}\mathbf Z_p$. Again this contributes $p^m$ and retains one class modulo $p^m$. There are $p$ remaining lifts. On $1+p^m t$, the character is given by the additive logarithm, and modulo $p^{2m+1}$ its logarithm is $p^m t-p^{2m}t^2/2$. Here $p\ge5$ and higher terms vanish at this precision. The linear contribution from $\zeta^a$ cancels modulo $p^m$ at the retained class; the remaining $p$ phases form a quadratic Gauss sum over $\mathbf F_p$ with nonzero quadratic coefficient. Its valuation is $1/2$ by the square formula for the quadratic Gauss sum. Thus in both cases $v_p\tau(\eta^{-1})=b/2$. In particular $\tau(\eta^{-1})/\zeta_{p^{h+1}}^{j_\chi}$ is an element of $F_h$ of exactly that valuation.

## The actual orbit

The integral square comparison gives $v_pJ_B(z_\chi,0)=\lambda_p/d_h$ once $d_h>\lambda_p$. The Euler factor in the single-conductor logarithm formula is a unit independent of $\chi$, so it gives the same valuation on $S_\chi$. The dependence on $\chi$ of these scalar sums agrees exactly with that of the bounded unramified series at $z_\chi$, hence $\operatorname{Gal}(F_h/\operatorname{Frac}(I))$ permutes the values through the full orbit of primitive characters. This proves the norm assertion (1). Choosing the lifts so $j_{\chi^{-1}}=-j_\chi$ makes the product of the new descent multipliers one. This deals with the product of the *actual* logarithms; no product of renormalized complex periods is used.

One can also choose the good integral holomorphic CM quotient at $\pi$, as in the tame formula, since the finite twist of the inducing character is unramified there. Over the coefficient field $F_h$ its primitive integral eigen-differential for a chosen modular map differs from the unit-descended form by a factor of nonnegative valuation: on the smooth multiplicative Tate cusp over the full marking extension, a negative valuation would contradict the unit first expansion coefficient of the descended form. The same good-reduction and Néron extension argument as at the tame edge applies. Formula (1) uses the unit-descended or original Hecke differential and so introduces no unknown integral modular index. It gives an exact deep exponent without bounding the size of $\lambda_p$ across study primes.
