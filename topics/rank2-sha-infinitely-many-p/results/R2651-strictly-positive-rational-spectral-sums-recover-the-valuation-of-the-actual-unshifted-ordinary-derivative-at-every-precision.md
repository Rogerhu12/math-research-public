# R2651 — Strictly positive rational spectral sums recover the valuation of the actual unshifted ordinary derivative at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-strictly-positive-rational-spectral-sums-recover-the-valuation-of-the-actual-unshifted-ordinary-derivative-at-every-precision.md)。以下保留全部证明正文。

# Strictly positive rational spectral sums recover the valuation of the actual unshifted ordinary derivative at every precision

Fix a sufficiently large split ordinary prime $p$ for $A:y^2=x^3+225$ and its rank-zero reference $A_0:y^2=x^3+5625$. Choose a compatible generator $g$ of the pro-$p$ angular group and use $T=\eta(g)-1$ on the physical trivial-tame branch. Write $t_p=v_p(U_A'(0))$, allowing infinity. At wild order $p^i$ use the actual Robert Fourier coefficients of the two curves in common real period frames, and put
$$
 R_\eta=\frac{c_{\eta,A}}{c_{\eta,A_0}},\qquad
 k_\eta=2-\eta(g)-\eta(g)^{-1},\qquad
 L_i=\sum_{\operatorname{ord}(\eta)=p^i}\frac{R_\eta}{k_\eta}.
$$
The reference central value never vanishes. Let $\xi\in\mu_3(\mathbf Z_p)$ be the fixed unramified cubic phase of [the glued reference lattice, formula (4)](../notes/2026-12-12-one-original-robert-value-in-the-glued-reference-lattice-and-the-entire-ordinary-central-derivative.md). In particular $\xi$ is determined by the two actual primitive layers of orders $p^3,p^4$ even without specifying a uniformizer convention.

For $1\le i\le n$, take the least positive rational integer $b_{n,i}$ congruent to $\xi^{-(i+1)}$ modulo $p^{n-i+1}$. Then
$$
 P_{p,n}=\sum_{i=1}^n b_{n,i}L_i\in\mathbf Z_{(p)}.                \tag{1}
$$
These numbers are positive for $n\ge2$ and strictly increase at each step from $n-1$ to $n$ for $n\ge2$. For every such ordinary prime they satisfy
$$
 \begin{aligned}
 t_p<\infty&\implies v_p(P_{p,n})=2t_p \quad(n>2t_p),\\
 t_p=\infty&\implies v_p(P_{p,n})\ge n\quad(n\ge1).
 \end{aligned}                                                       \tag{2}
$$
In particular a single $n$ with $v_p(P_{p,n})<n$ is equivalent to finiteness of the full usual $\Sha(A/\mathbf Q)[p^\infty]$ by the [ordinary simple-zero comparison](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md). The construction includes nonunit simple derivatives. A specified positive $p$-unit integer below clears the denominators.

## The bounded quotient and the primitive increments

The [glued reference comparison](../notes/2026-12-12-one-original-robert-value-in-the-glued-reference-lattice-and-the-entire-ordinary-central-derivative.md) gives a bounded integral series $F$ on the angular group, over the completed unramified integers, such that
$$
    R_\eta=\xi^{i+1}F(\eta(g)-1),\qquad
    F(0)=F'(0)=0,\qquad v_p([T^2]F)=2t_p .
$$
A common inversion of the angular coordinate can be made throughout. The phase comes from the unramified cubic twist between the two local CM characters, raised to the conductor exponent $i+1$. The quotient remaining after this calibration is the [original angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) divided by the invertible reference square, up to a fixed unit and a common angular coordinate. This identifies its second Taylor coefficient at zero, including exact vanishing.

Put $K(T)=2-(1+T)-(1+T)^{-1}=-T^2/(1+T)$ and $H=F/K$. The quotient $H$ belongs to the bounded integral Iwasawa algebra. It evaluates to $\xi^{-(i+1)}R_\eta/k_\eta$ at every primitive test and $v_p(H(0))=2t_p$. Write $\mu$ for its measure in additive exponent coordinates. Finite Fourier orthogonality gives
$$
 H(0)+\sum_{i=1}^n\xi^{-(i+1)}L_i=p^n\mu(p^n\mathbf Z_p).          \tag{3}
$$
Taking the difference with level $n-1$, including level zero, gives
$$
 v_p(L_n)\ge n-1.                                                   \tag{4}
$$
Consequently the precision $p^{n-i+1}$ in the definition of $b_{n,i}$ suffices separately at each layer. Thus $P_{p,n}\equiv-H(0)\pmod {p^n}$, proving (2) and also $v_p(P_{p,n})\ge\min(n,2t_p)$ at every depth.

## Rationality, strict positivity and clearing denominators

The native angular translations of the target and reference Fourier coefficients cancel in $R_\eta$. Thus $R_\eta\in K(\mu_{p^i})$, where $K=\mathbf Q(\sqrt{-3})$. Cyclotomic conjugacy over $K$ permutes the terms of $L_i$, so their sum belongs to $K$. The common primitive central-value formula makes each ratio real and nonnegative in the marked complex embedding. Indeed both central values are nonnegative by [Lapid and Rallis](https://annals.math.princeton.edu/2003/157-3/p05), their relative fixed period factor is positive in the common real frames, and the denominator is positive. For these normalizations and nonvanishing of all target layers $i\ge2$, see [the native central norm](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). Since $k_\eta=|1-\eta(g)|^2>0$, we obtain $L_i\in\mathbf Q_{\ge0}$ and $L_i>0$ for $i\ge2$. Formula (4) puts $L_i$ in $\mathbf Z_{(p)}$. For each fixed $i$, least positive residues $b_{n,i}$ are nondecreasing in $n$. The new layer has positive contribution at every $n\ge2$, proving the claimed strict growth.

For the fixed common denominator $J$ of the two Robert logarithmic derivatives, define
$$
 M_{p,h}^{\rm ref}
 =N_{K/\mathbf Q}\left(p^{-h\varphi(p^{h-1})/2}
       \prod_{\operatorname{ord}(\eta)=p^{h-1}} Jc_{\eta,A_0}\right).
$$
These are nonzero integers prime to $p$ by the [exact reference valuation](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md). At every finite prime away from $p$ the product of the integral reference coefficients contains each individual denominator $Jc_{\eta,A_0}$. Its rational norm preserves this divisibility, and $k_\eta$ has no prime divisors there. Hence multiplication by the positive $p$-unit $\prod_{h=2}^{n+1}|M_{p,h}^{\rm ref}|$ makes (1) an integer without changing (2).

If $\xi=1$, all weights in (1) equal one. This holds in particular when $5$ is a cube in $\mathbf Q_p^\times$, since $1/\sqrt[3]{5}$ gives the local scaling from $A_0$ to $A$. For a second version requiring no choice of phase at any split $p$, one may use $H^3$: the primitive evaluations are exactly $R_\eta^3/k_\eta^3$ since $\xi^3=1$. Their unweighted sum through depth $n$ thus approximates $-H(0)^3$ modulo $p^n$. It detects $6t_p$ beyond that precision and is cleared by the cube of the same reference product.

For a primitive $\xi$ the individual positive-integer calibration has a cost. With $n\ge3$, even allowing one common $p$-unit integral multiplier, the first three positive integer weights must reduce to three different cube-root multiples modulo $p^{n-2}$. Their sum is a positive multiple of $p^{n-2}$, so the largest is at least $p^{n-2}/3$. This bound concerns the separate phase congruences. Infinitude of the study primes with some $v_p(P_{p,n})<n$ remains open.
