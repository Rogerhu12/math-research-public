# R2971 — The exact supersingular pole of the original wild weight-one derivative at every large ordinary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-supersingular-pole-of-the-original-wild-weight-one-derivative-at-every-large-ordinary-prime.md)。以下保留全部证明正文。

# The exact supersingular pole of the original wild weight-one derivative at every large ordinary prime

Let $p>3$ be a sufficiently large split study prime. Use $K=\mathbf Q(\sqrt{-3})$, $g=\theta(\Omega)$ for the fixed cubic Artin character, and the weight-one logarithmic form $D_p$ of [the genuine wild center](../notes/2026-12-13-the-original-wild-central-order-in-one-overconvergent-weight-one-cm-reading-at-the-study-prime-itself.md). Thus its fixed old CM evaluation is the original scalar wild first reading. Work on a fixed fine modular curve of level prime to $p$, containing the old level. Put $\alpha=\Omega(\mathfrak p)$, $\beta=\Omega(\bar{\mathfrak p})$, and write $A$ for the Hasse invariant and $\Theta$ for the Katz operator in characteristic $p$.

The reduction of $D_p$ extends meromorphically on this fixed curve. Its maximum pole order is **exactly $p+2$ if $\alpha\ne\beta$ and exactly $p+1$ if $\alpha=\beta$**. In the nonscalar case its coefficient on the highest Hasse pole is the following explicit section on the reduced supersingular divisor:
$$
                  (A^{p+2}D_p)|_{A=0}
                        =-(\beta-\alpha) E_{p+1}^{p-1}g^p|_{A=0}.          \tag{1}
$$
Here $E_{p+1}$ is the reduction of the normalized Eisenstein series. Thus the highest pole occurs at each supersingular point where $g$ does not vanish. The conclusions concern the original wild logarithm itself; the finite prime-to-$p$ angular functions have different pole orders.

## An old divided form and a full rational expression

With the fixed old CM eigenforms $G_n^\pm$ of [the divided congruence](../notes/2026-12-13-one-fixed-old-cm-weight-sequence-and-the-divided-congruence-for-the-original-wild-derivative.md), put
$$
              H=\frac{G_{p-1}^+-G_{p-1}^--(\beta-\alpha)g^p}{p}.
$$
This is an integral weight-$p$ cusp form at $\mathfrak p$ on the fixed old level. Indeed modulo $p$ the unit powers in $G_{p-1}^+$ delete just the marked ideal factor, giving $Ag-\alpha g^p$, since $g$ has rational coefficients and $g(Q)^p=g(Q^p)$ in characteristic $p$. Likewise $G_{p-1}^-\equiv Ag-\beta g^p$. The expansion principle gives the claim at the good old level. All nebentypus characters match, as $\chi_K^p=\chi_K$.

On the ordinary open there is the identity
$$
       D_p=-\,\frac{\Theta^{p-1}H+
              (\beta-\alpha)\Theta^{p-2}(g^{p-1}\Theta g)}
                         {A^{p+2}}\quad\bmod p.                           \tag{2}
$$
Both numerator terms have weight $p^2+p-1$. To check the expansions write $\mathcal D=Q\,d/dQ$. For indices prime to $p$, the coefficient of $D_p$ is minus the coefficient of $(G_{p-1}^+-G_{p-1}^-)/p$ modulo $p$ by the first Fermat-quotient approximation to the two logarithms. This uses $(p-1)\log_p(1+p)/p\equiv-1\bmod p$. At indices divisible by $p$ the logarithmic form has coefficient zero. The first term in (2) reduces the coefficient of $H$ multiplied by the index to the power $p-1$. For the other term use the exact integral Fourier identity
$$
                   g^{p-1}\mathcal Dg=\mathcal D(g^p)/p .
$$
After applying $\mathcal D^{p-2}$ it supplies the multiplier $m^{p-1}/p$ on the coefficient of $Q^m$ of $g^p$. At $p\mid m$ both terms vanish modulo $p$, and at $p\nmid m$ the coefficient of $g^p$ is divisible by $p$. The Hasse expansion is one. This proves (2), including its sign.

## The nonscalar highest term

For a weight-$k$ form $f$ on the old curve one has
$$
                  \Theta f\equiv (k/12)\,E_{p+1}f \pmod A .
$$
Indeed the Serre derivative $\mathcal Df-k E_2f/12$ is a form of weight $k+2$. Multiply it by $A$, use $E_{p+1}\equiv E_2$ on expansions, and apply the expansion principle. This applies to reduced cusp forms here, or to arbitrary Katz forms using the Serre connection furnished by the same level-one quasimodular connection at $p>3$. The restriction of $E_{p+1}$ to the supersingular divisor is nowhere zero. For example apply the Serre derivative to a lift of $A$: modulo $p$ it is $E_{p+1}/12$ by its expansion, and at a zero of $A$ it is the ordinary derivative under Kodaira–Spencer, nonzero since the zero is simple. See Katz, [*A result on modular forms in characteristic p*](https://doi.org/10.1007/BFb0063944), for the geometric theta operator and filtration.

As $H$ has weight $p$, $\Theta H$ is divisible by $A$, and $\Theta A=0$ preserves this divisibility under further differentiation. The restriction of $g^{p-1}\Theta g$ to $A=0$ is $E_{p+1}g^p/12$. Its weight is $2p+1$; the next $p-2$ applications multiply the restriction by $E_{p+1}/12$ times the successive residues $1,\ldots,p-2$. By Wilson's theorem $(p-2)!\equiv1\bmod p$ and $12^{p-1}=1$. This proves (1). The weight-one form $g$ is nonzero and cannot be divisible by a section of weight $p-1$, so it is nonzero at some supersingular point. This proves the stated maximum when $\alpha\ne\beta$.

## The scalar prime

Here $\alpha=\beta=1$. We show $\Theta H$ is divisible by $A$ exactly once. At a split good prime $\ell=(z)(\bar z)$ away from $p$ and the old level, let $\lambda_\pm$ be the two weight-$p$ Hecke eigenvalues of $G_{p-1}^\pm$. They have the same reduction $a_\ell(g)$ and
$$
    (\lambda_+-\lambda_-)/p
       =(\Omega((z))-\Omega((z))^{-1})(z^{p-1}-\bar z^{p-1})/p .
$$
There is such an $\ell$ for which the right side is a unit in the Lie embedding. Prescribe a nontrivial old cubic value, and independently residues of $z$ at the two prime-square factors over $p$ giving different Fermat quotients, for example $1+p$ and $1$ in the compatible split coordinates. The Chinese remainder theorem and degree-one primes in the resulting ray class give the assertion. The powered conditions are unaffected by changing generators by global units. Applying $T_\ell-\lambda_+$ to $H=(G_{p-1}^+-G_{p-1}^-)/p$ therefore gives modulo $p$ a unit multiple of $Ag-g^p$.

At good $\ell$ the Fourier identity $T_\ell\Theta=\ell\Theta T_\ell$ holds with the corresponding weights. Consequently a good Hecke operator minus a scalar, applied to $\Theta H$, gives a unit multiple of $A\Theta g$. The latter is divisible by $A$ exactly once, since the weight-one $g$ is nonzero somewhere on the supersingular divisor and $\Theta g$ is then nonzero there by the preceding restriction formula. Divisibility by $A^2$ is preserved by the prime-to-$p$ Hecke operator: Hasse is compatible with prime-to-$p$ isogenies, or use its expansion and the agreement of the Hecke weights modulo $p-1$. Thus $\Theta H$ cannot be divisible by $A^2$.

Put $L=\Theta H/A$, of weight $p+2$. It is nonzero somewhere on the supersingular divisor. During $p-2$ further theta applications its weights are congruent to $2,3,\ldots,p-1$ in the successive restriction factors. None vanishes, so $\Theta^{p-2}L$ is still nonzero there. As $\Theta A=0$, the numerator of (2) is now divisible by $A$ exactly once, giving the pole order $p+1$. This also proves nonvanishing of the scalar-prime reduction without assuming any regularity of a weight-one point on an eigencurve.

The original CM points used for the first reading are ordinary at these split primes. Formula (2) computes that reading there, while (1) and the scalar-prime argument prove sharpness on a different divisor. Controlling cancellation in the designated finite CM sum remains necessary for a nonvanishing conclusion about the original wild center.
