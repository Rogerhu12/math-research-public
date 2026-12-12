# R2655 — Denominator-free positive integer traces of the mixed Robert product recover the original ordinary central derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md)。以下保留全部证明正文。

# Denominator-free positive integer traces of the mixed Robert product recover the original ordinary central derivative

Let $p$ be a sufficiently large split good ordinary prime for $A:y^2=x^3+225$ and its rank-zero reference $B:y^2=x^3+5625$. Choose compatible generators $g$ of the original pure wild angular quotients and the common Robert markings and pure imaginary complex period frames. Let $U_A,U_B$ be the physical trivial-tame unary series. Use the fixed rational integer $J>0$ clearing the denominators of both native Robert derivatives. At exact wild order $p^i$ write $h=i+1$ for the conductor exponent, $c_{\eta,E}$ for the primitive Robert Fourier coefficient and $k_\eta=2-\eta(g)-\eta(g)^{-1}$. Define the actual mixed primitive trace
$$
 D_i=\sum_{\operatorname{ord}(\eta)=p^i}
          \frac{-J^2 c_{\eta,A}c_{\eta^{-1},B}}{p^{i+1}k_\eta}.
                                                                    \tag{1}
$$
The numerator uses the inverse angular character on the reference curve. This product removes the exterior denominators of the [positive quotient traces](../notes/2026-12-12-strictly-positive-rational-spectral-sums-recover-the-valuation-of-the-actual-unshifted-ordinary-derivative-at-every-precision.md).

Let $\mathfrak p$ be the ordinary CM place in the Katz interpolation convention with $v_p(\psi_E(\mathfrak p))=1$. The unit root $\alpha_E=p/\psi_E(\mathfrak p)$ of $E$ belongs to $K=\mathbf Q(\sqrt{-3})$ and is a unit at this marking. Put $\beta=\alpha_A\alpha_B$. At depth $n$ let $b_{n,i}$ be the least positive rational integer congruent to $\beta^{-(i+1)}$ modulo $p^{n-i+1}$ at the marked place. Then
$$
 D_i\in p^{i-1}\mathbf Z_{\ge0},\qquad D_i>0\ (i\ge2),\qquad
 C_{p,n}=\sum_{i=1}^n b_{n,i}D_i\in\mathbf Z_{\ge0}.                \tag{2}
$$
The integers $C_{p,n}$ strictly increase from $n-1$ to $n$ for $n\ge2$. Put $t=v_p(U_A'(0))$, including $t=\infty$. At every depth there is the exact truncated valuation
$$
                    \min\{v_p(C_{p,n}),n\}=\min\{2t,n\}.            \tag{3}
$$
Thus some depth at which $p^n\nmid C_{p,n}$ is equivalent to finiteness of the full usual $\Sha(A/\mathbf Q)[p^\infty]$, including when the original nonzero derivative is a nonunit.

## The mixed ramified factors

Write $T=\eta(g)-1$, $T^\iota=(1+T)^{-1}-1$, and let $\mathcal M_E$ denote the bounded ordinary Katz angular branch normalized as in the [convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md). Up to fixed units and angular group-like units, $\mathcal M_E$ is the physical unary square; the reference is invertible and the target has mass zero. The mixed interpolating identity takes the form
$$
 \frac{-J^2c_{\eta,A}c_{\eta^{-1},B}}{p^h}
     =\beta^h F(T),\qquad
 F(T)=u(T)\mathcal M_A(T)\mathcal M_B(T^\iota),                     \tag{4}
$$
where $u$ is a bounded unit with unit mass. A common angular inversion on both branches changes none of the conclusions.

Here is the normalization of the conductor power in (4). In the [primitive Robert formula](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) the central value at exponent $h$ is multiplied by $p^h$ and a fixed comparison constant. To compare with the central value at zero in Katz interpolation, the local unramified character is $\theta_E=(\bar\psi_E|\cdot|)_{\mathfrak p}=(\psi_E^{-1})_{\mathfrak p}$, so $\theta_E(p)=1/\psi_E(\mathfrak p)$ in the ideal-character convention. In [Burungale–Disegni, §2.4.3, formula (2.9)](https://www.numdam.org/item/10.5802/aif.3381.pdf) the ramified multiplier of the central value is $1/\epsilon(0,\theta_E\nu)$ since both local Euler factors are one. Thus in expressing $c_{\eta,E}$ by the Katz value one multiplies by $p^h\epsilon(0,\theta_E\nu)$. Here $\nu$ is the finite ramified character coming from the chosen angular test, inverted simultaneously under the opposite reciprocity convention.

Use an additive character of conductor $\mathbf Z_p$ and self-dual measure. The primitive Tate sum at zero is $(\theta_E(p)\nu(p))^h$ times the unnormalized sum $\tau(\nu^{-1})$ over $(\mathbf Z/p^h)^\times$ with this additive character. Pairing with the inverse angular character cancels the two uniformizer values of $\nu$. Moreover $\tau(\nu^{-1})\tau(\nu)=\nu(-1)p^h=p^h$ because the angular character has odd order. A fixed change of additive character on the two factors gives cancelling finite-character terms and an $h$-independent scalar. In the product of the two Robert comparisons, divided by $p^h$ as in (4), the combined conductor multiplier is consequently
$$
        p^h\,[\theta_A(p)\theta_B(p)]^h\,p^h
                      =(\alpha_A\alpha_B)^h .
$$
The complex periods, ordinary differential periods and fixed Robert smoothing are handled with the same frames as in the [central norm comparison](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md); the old characters and their primitive conductors are fixed. Excluding their finitely many bad study primes, the common factors left in $u$ are units. Equivalently the unit assertion follows by first taking the product for $B,B$: the actual paired reference coefficient divided by $p^h$ has valuation zero by the exact individual reference valuation $h/2$. Both the Katz reference factors and $\alpha_B$ are units. Passing to the mixed pair changes the fixed comparison by a unit by the [glued reference comparison](../notes/2026-12-12-one-original-robert-value-in-the-glued-reference-lattice-and-the-entire-ordinary-central-derivative.md). This also verifies the unit normalization at the trivial character.

## Integrality at every finite place

In (4), $F$ is divisible in the bounded integral algebra by $K(T)=2-(1+T)-(1+T)^{-1}=-T^2/(1+T)$. The quotient $H=F/K$ satisfies $v_p(H(0))=2t$ by the square formula and the unit mass of the reference. Therefore each summand in (1) is integral at the marked study place. At the other finite primes away from $p$, the two $Jc$ are algebraic integers and $k_\eta$ is a unit. Wild translations have inverse eigencharacters in the two factors and cancel. Consequently each mixed product belongs to $K(\mu_{p^i})$, and summing over the primitive orbit gives an element of $K$. Its marked complex value is real: in the common frames both Robert coefficients are the same-sign purely imaginary fixed multiples of nonnegative real central values times $p^h$. This uses [the explicit pure imaginary normalization](../notes/2026-12-12-the-totally-positive-cyclotomic-integer-of-the-cubed-conductor-and-three-integral-correlation-moments-deciding-first-wild-nonvanishing.md) on the two positive sextic twists with the same old conductor and smoothing. Thus $D_i\in\mathbf Q$, and integrality at the marked place and away from $p$ proves $D_i\in\mathbf Z$. Each summand in the marked embedding is nonnegative by [Lapid and Rallis](https://annals.math.princeton.edu/2003/157-3/p05), with strictly positive numerator at all $i\ge2$ by the primitive nonvanishing in the central norm comparison.

Finally finite Fourier orthogonality for the bounded integral measure $\mu_H$ gives
$$
 H(0)+\sum_{i=1}^n\beta^{-(i+1)}D_i=p^n\mu_H(p^n\mathbf Z_p).       \tag{5}
$$
Subtracting the identity at depth $i-1$ from the one at depth $i$, including depth zero, proves $p^{i-1}\mid D_i$. Replacing the coefficients in (5) by the positive representatives $b_{n,i}$ leaves its residue modulo $p^n$ unchanged, giving (3). The representatives at a fixed layer are nondecreasing as the depth grows, and the new layer contributes strictly positively from depth two on. This proves the growth assertion and the finiteness equivalence by the [ordinary derivative comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md).

In particular the positive integer digits $d_i=D_i/p^{i-1}$ give a convergent identity at the marked place
$$
       \sum_{i\ge1}d_i(p/\beta)^{i-1}=-\beta^2 H(0).
$$
The ratio $p/\beta$ has complex absolute value one and marked $p$-adic valuation one. The digits are strictly positive for $i\ge2$, with $d_1$ allowed to vanish. A bound forcing the nonvanishing of this mixed series at infinitely many distinct study primes is still missing.
