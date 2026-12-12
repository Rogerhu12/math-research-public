# R2675 — A single cubed-conductor sign selects the positive mixed branch that retains the original first derivative

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-cubed-conductor-sign-selects-the-positive-mixed-branch-that-retains-the-original-first-derivative.md)。以下保留全部证明正文。

# A single cubed-conductor sign selects the positive mixed branch that retains the original first derivative

Use the [two positive mixed spectra](../notes/2026-12-12-two-nonnegative-integral-mixed-spectra-and-their-unequal-orders-at-the-actual-ordinary-center.md) for $A:y^2=x^3+225$, $B:y^2=x^3+5625$ and the [unsquared physical group ring](../notes/2026-12-12-a-denominator-free-rational-integer-from-the-unsquared-theta-sections-recovers-the-full-first-derivative-valuation.md) of their actual degree-$90$ target $C$ and reference $V$. Take the common multiplicative marking, the common primitive Robert marks, and the compatible Gross representatives used there. Let $p$ be sufficiently large and split ordinary. Write $X_\eta=-J^2c_{\eta,A}c_{\eta^{-1},B}/p^{i+1}$, $P_E(\eta)$ for the genuine integer-vector toric sum of $E$ at wild order $p^i$, and $B_{p,i}(\eta)$ for evaluation of the unsquared group ring. The positive rational $r$ is the square root of the product of the two fixed toric comparison constants.

For **any** one $\eta$ of order $p^2$, define
$$
 \varepsilon_p=
 \frac{rP_A(\eta)P_B(\eta)\,B_{p,2}(\eta)}
      {X_\eta\,B_{p,2}(\eta^{-1})}.                                \tag{1}
$$
Every factor is nonzero. The result is $+1$ or $-1$ and is independent of the character used. Use this one sign at every native depth. Of the nonnegative spectra
$$
             X_\eta+X_{\eta^{-1}}\ \pm\
                  2\varepsilon_p rP_A(\eta)P_B(\eta),               \tag{2}
$$
the plus sign gives **identically zero mass after division by the positive spectral denominator** $k_\eta=2-\eta(g)-\eta(g)^{-1}$. The minus sign always gives mass of valuation $2v_p(U_C'(0))$, including the case in which the original derivative vanishes exactly. No decision about that derivative enters (1).

In particular form $D^-_{p,i}$ by summing the minus choice in (2) divided by $k_\eta$ at wild order $p^i$. These numbers belong to $p^{i-1}\mathbf Z_{\ge0}$. With $b_{p,j}$ the positive rational integer Frobenius traces on $H^2$ of $E_9\times E_9$, as in [the fixed abelian surface](../notes/2026-12-12-one-fixed-abelian-surface-supplies-positive-integral-frobenius-weights-for-the-unshifted-ordinary-derivative-at-every-split-prime.md), one gets
$$
 \min\left(n,v_p\left(\sum_{i=1}^n b_{p,n+1-i}D^-_{p,i}\right)\right)
                       =\min(n,2v_p(U_C'(0))).                     \tag{3}
$$
The same positive convolution with the plus choice is divisible by $p^n$ at every depth.

## Cancellation of the translations

Let $T^\iota=(1+T)^{-1}-1$ and $Z=U_C U_V^*$, where star denotes $T\mapsto T^\iota$. The [mixed primitive formula](../notes/2026-12-12-denominator-free-positive-integer-traces-of-the-mixed-robert-product-recover-the-original-ordinary-central-derivative.md) is $X_\eta=\beta^{i+1}F(\eta)$ with $\beta=\alpha_A\alpha_B$. With the displayed common marks, it gives the following more precise identity with a **constant** unit $c_p$:
$$
                        F=c_p Z^2.                                  \tag{4}
$$
To check constancy, use [the exact ordinary convolution, (2)](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) on the two actual Katz branches. Their point masses are both $[90]$ in this degree-$90$ chart. In the product at $\eta,\eta^{-1}$ they cancel. The primitive [CRT comparison, (4)](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md) has no residual angular factor: the scalar and the smoothing depend only on the fixed row, and both curves use the same conductor $90$. The two ramified Katz interpolation factors use the same additive character; the unit-argument phases cancel for the inverse angular characters and their unramified factors give exactly $\beta^{i+1}$ in the mixed formula. The old places are all inert or ramified and contribute no varying angular character. This leaves a scalar independent of conductor and character. Bounded uniqueness gives (4). Its unit property is the one in the mixed primitive formula.

Put $G=r\vartheta_A\vartheta_B$ using the two ordinary stabilized definite toric measures. The positive-spectrum identity gives $G^2=FF^*$, so the integral-domain property in characteristic zero now gives
$$
                     G=\varepsilon_p c_p ZZ^*                      \tag{5}
$$
for a single sign at this prime. To read it without taking a formal square root, evaluate (5) divided by (4) at a nonzero primitive character. The individual primitive specializations satisfy
$$
 G(\eta)=r\beta^{-(i+1)}P_A(\eta)P_B(\eta),\qquad
 \frac{Z(\eta)}{Z(\eta^{-1})}
      =\frac{B_{p,i}(\eta)}{B_{p,i}(\eta^{-1})}.
$$
The second equality uses the same nonzero scalar in the full finite group ring at both arguments. These equalities give (1); nonvanishing of both twists at conductor $p^3$ follows from the [cubed-conductor theorem](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md), (4) and the reference unit. The sign can also be read at any other nonzero primitive layer.

At each such layer $X_\eta/B_{p,i}(\eta)^2=d_{p,i}$ is independent of $\eta$: by (4) and the unsquared group-ring formula it equals $\beta^{i+1}c_p/\lambda_{p,i+1}^{\,2}$ in the marked completion. In fact $d_{p,i}\in K^\times$. Both algebraic inputs on the left lie in $K(\mu_{p^i})$, and their matched Galois conjugates give the same local scalar. Thus (4) provides a common algebraic normalization of the genuine signed unsquared amplitudes over each entire primitive orbit. The assertion for a vanishing orbit is its undivided identity.

## The even and odd physical components

Equations (4)–(5) give both factorizations before any evaluation,
$$
              F+F^*\pm2\varepsilon_pG=c_p(Z\pm Z^*)^2.             \tag{6}
$$
Since $U_C(0)=0$ and $U_V(0)$ is a unit, $Z(0)=0$ and $v_p(Z'(0))=v_p(U_C'(0))$. The linear coefficient of $Z+Z^*$ is zero, while that of $Z-Z^*$ is $2Z'(0)$. The series $K_0=2-(1+T)-(1+T)^{-1}$ has leading term $-T^2$. Thus the mass of the plus choice after division by $K_0$ is zero. For the minus choice the mass is exactly $-4c_pZ'(0)^2$. The positivity, integral trace divisibility and Frobenius convolution follow from the two cited mixed spectral theorems. This proves (3).

More generally put $e=\operatorname{ord}_T U_C$ and $\lambda=\operatorname{ord}_T(U_C\bmod p)$; both are finite here. In characteristic zero the choice in (6) which retains the leading order $2e$ is plus for even $e$ and minus for odd $e$. The other has higher order or is identically zero. In the reduction the corresponding sign is governed by the parity of $\lambda$: the unit reference does not change its first nonzero degree and $T^\iota=-T+O(T^2)$ also modulo $p$. Consequently the sign that retains the leading order changes between the center and the residual series exactly when $\lambda-e$ is odd. This comparison uses the calibrated physical signs, independently of whether the linear coefficient is a unit. A nonzero value of the calibrated mass at infinitely many study primes remains open.
